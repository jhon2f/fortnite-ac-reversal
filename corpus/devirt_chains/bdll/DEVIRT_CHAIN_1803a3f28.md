# Devirtualized pseudocode — chain bdll_1803a3f28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a3f28` |
| seed | `0xba3c6284ec90e3ad` |
| insns_emulated | `10000` |
| expected_insns | `2259` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180032c71` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 9452 |
| raw mem_writes | 13659 |
| stmts after lifting | 23111 |
| constant-only writes before fold | 18040 |
| constant-only writes after fold  | 18040 |
| byte-stores coalesced | 1496 |
| stmts killed by DCE | 8480 |
| CSE duplicate RHS avoided | 1121 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.56 |

## Final register state (meta.final_regs)

```
   rax = 0x22c1c49b56872999
   rcx = 0x3dbae1582e830625
   rdx = 0x0
   r12 = 0x180185f38
   r13 = 0x0
   rsp = 0x7fff001fb3f8
   rip = 0x180032ba6
```

## CSE common sub-expressions

```
    t1 = (v2877 - v2792)
    t2 = (v2963 + v2889)
    t3 = (v2963 - v3770)
    t4 = (v3428 + v3772)
    t5 = (v3822 + v3766)
    t6 = (v3830 - v3282)
    t7 = (v3930 + v3770)
    t8 = (v3932 + v2811)
    t9 = (v3772 + v2053)
   t10 = (v3282 + v3940)
   t11 = (v4314 + v3770)
   t12 = (v4339 + v4323)
   t13 = (v4096 - v4331)
   t14 = (v4627 + v4156)
   t15 = (v4635 - v4362)
   t16 = (v4651 + v4643)
   t17 = (v4653 + v4688)
   t18 = (v4700 + v4331)
   t19 = (v4362 + v4702)
   t20 = (v5134 - v5142)
   t21 = (v5144 - v5128)
   t22 = (v5128 + v4702)
   t23 = (v5206 + v5198)
   t24 = (v5198 - v5142)
   t25 = (v5302 + v5283)
   t26 = (v5310 - v5216)
   t27 = (v5322 + v5318)
   t28 = (v5189 + v5142)
   t29 = (v5338 + v5216)
   t30 = (v7619 - v7617)
   t31 = (v7638 - v7610)
   t32 = (v7640 + v7659)
   t33 = (v7659 - v7663)
   t34 = (v7693 - v7610)
   t35 = (v7617 + v7667)
   t36 = -(v7733)
   t37 = (v7621 - v7667)
   t38 = (v7803 + v7667)
   t39 = (v7685 + v7640)
   t40 = (v7663 + v7610)
   t41 = (v7973 + v7965)
   t42 = (v8160 + v4111)
   t43 = (v8162 + v8156)
   t44 = (v8200 * v2792)
   t45 = (v8202 - v2811)
   t46 = (v8214 + v8206)
   t47 = (v8265 + v8261)
   t48 = (v9286 - v9207)
   t49 = (v9301 + v9279)
   t50 = (v9325 + v9317)
   t51 = (v9699 + v9288)
   t52 = (v9706 - v9676)
   t53 = (v9770 + v9722)
   t54 = (v10645 * v9422)
   t55 = (v10647 - v10266)
   t56 = (v10662 - v9848)
   t57 = (v10678 + v10670)
   t58 = (v10700 ^ v10696)
   t59 = (v10702 * v10696)
   t60 = (v10713 >> 0x3c)
   t61 = (v10722 >> 0x20)
   t62 = (v10724 >> (zext<64>(extract<7:0>(v10715)) & 0x3f))
   t63 = (v10731 ^ v10709)
   t64 = (v10757 * v10696)
   t65 = (v10770 ^ v10768)
   t66 = (v10774 * v10768)
   t67 = (v10785 >> 0x3c)
   t68 = (v10794 >> 0x20)
   t69 = (v10796 >> (zext<64>(extract<7:0>(v10787)) & 0x3f))
   t70 = (v10803 ^ v10781)
   t71 = (v10819 ^ v10817)
   t72 = (v10821 * v10817)
   t73 = (v10832 >> 0x3c)
   t74 = (v10841 >> 0x20)
   t75 = (v10843 >> (zext<64>(extract<7:0>(v10834)) & 0x3f))
   t76 = (v10810 * v10768)
   t77 = (v10850 ^ v10828)
   t78 = (v10861 * v10817)
   t79 = (v10868 ^ v10764)
   t80 = (v10881 ^ v10879)
   t81 = (v10883 * v10879)
   t82 = (v10894 >> 0x3c)
   t83 = (v10903 >> 0x20)
   t84 = (v10905 >> (zext<64>(extract<7:0>(v10896)) & 0x3f))
   t85 = (v10919 ^ v10872)
   t86 = (v10912 ^ v10890)
   t87 = (v10928 * v10879)
   t88 = (v10935 ^ v10764)
   t89 = (v10946 ^ v10939)
   t90 = (v10857 ^ v10764)
   t91 = (v11006 + v10988)
   t92 = (v10948 | v10921)
   t93 = concat(0x0, ((v11028 == 1) ? 0x1 : 0x0))
   t94 = (v11034 ^ v11032)
   t95 = (v11036 * v11032)
   t96 = (v11047 >> 0x3c)
   t97 = (v11056 >> 0x20)
   t98 = (v11058 >> (zext<64>(extract<7:0>(v11049)) & 0x3f))
   t99 = (v11065 ^ v11043)
  t100 = (v11072 * v11032)
  t101 = (v11079 ^ v10764)
  t102 = concat(0x0, ((v11098 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v11104)
  t104 = (v11008 * v11112)
  t105 = (v11222 - v11194)
  t106 = (v11244 - v11236)
  t107 = (v11254 + v11246)
  t108 = (v11290 ^ v11286)
  t109 = (v11292 * v11286)
  t110 = (v11303 >> 0x3c)
  t111 = (v11312 >> 0x20)
  t112 = (v11314 >> (zext<64>(extract<7:0>(v11305)) & 0x3f))
  t113 = (v11321 ^ v11299)
  t114 = (v11336 * v11286)
  t115 = (v11349 ^ v11347)
  t116 = (v11351 * v11347)
  t117 = (v11362 >> 0x3c)
  t118 = (v11371 >> 0x20)
  t119 = (v11373 >> (zext<64>(extract<7:0>(v11364)) & 0x3f))
  t120 = (v11380 ^ v11358)
  t121 = (v11387 * v11347)
  t122 = (v11343 ^ v11394)
  t123 = (v11405 ^ v11398)
  t124 = (v11429 ^ v11427)
  t125 = (v11431 * v11427)
  t126 = (v11442 >> 0x3c)
  t127 = (v11451 >> 0x20)
  t128 = (v11453 >> (zext<64>(extract<7:0>(v11444)) & 0x3f))
  t129 = (v11460 ^ v11438)
  t130 = (v11467 * v11427)
  t131 = (v11474 ^ v11394)
  t132 = (v11487 ^ v11485)
  t133 = (v11489 * v11485)
  t134 = (v11500 >> 0x3c)
  t135 = (v11509 >> 0x20)
  t136 = (v11511 >> (zext<64>(extract<7:0>(v11502)) & 0x3f))
  t137 = (v11525 ^ v11478)
  t138 = (v11518 ^ v11496)
  t139 = (v11547 * v11485)
  t140 = (v11554 ^ v11394)
  t141 = (v11565 ^ v11558)
  t142 = (v11609 - v11328)
  t143 = (v11636 | v11414)
  t144 = (v11638 | v11574)
  t145 = concat(0x0, ((v11657 == 1) ? 0x1 : 0x0))
  t146 = (v11663 ^ v11661)
  t147 = (v11665 * v11661)
  t148 = (v11676 >> 0x3c)
  t149 = (v11685 >> 0x20)
  t150 = (v11687 >> (zext<64>(extract<7:0>(v11678)) & 0x3f))
  t151 = (v11694 ^ v11672)
  t152 = (v11701 * v11661)
  t153 = (v11708 ^ v11394)
  t154 = (v11730 - v11328)
  t155 = (v11759 + v11751)
  t156 = (v12001 - v11993)
  t157 = (v12215 - v11328)
  t158 = (v12254 + v12246)
  t159 = (v11993 + v9137)
  t160 = (v12280 + v12272)
  t161 = -(v12592)
  t162 = (v12633 * v12635)
  t163 = (v12637 + v12643)
  t164 = (v12635 + v12643)
  t165 = (v12798 * v12800)
  t166 = (v12826 * v12800)
  t167 = (v12918 | v11407)
  t168 = (v12920 | v11527)
  t169 = concat(extract<63:8>(v12614), ((v12945 == 0) ? 0x1 : 0x0))
  t170 = (v12997 * v9422)
  t171 = concat(extract<63:8>(v12614), (((v12945 == 0) ? 0x1 : 0x0) | 0x1))
  t172 = concat(extract<63:8>(v12614), ((((v12945 == 0) ? 0x1 : 0x0) | 0x1) & 0x61))
  t173 = zext<?>(v13018)
  t174 = (v12999 * v13021)
  t175 = (v13028 + v10647)
  t176 = (v13051 * v13021)
  t177 = (v13057 + v13053)
  t178 = (v13059 * v9435)
  t179 = (v13377 & 0xffffffffffffff00)
  t180 = (v13386 | v13379)
  t181 = (v13435 * v13388)
  t182 = (v13525 | v13379)
  t183 = (v13534 * v13527)
  t184 = (v13437 - v13375)
  t185 = (v13536 - v13554)
  t186 = (v14054 + v11712)
  t187 = (v14092 + v14084)
  t188 = (v14211 - v14213)
  t189 = (v14213 + v14022)
  t190 = (v14233 + v14231)
  t191 = (v14266 * v14268)
  t192 = (v14274 * v14268)
  t193 = (v14280 + v14276)
  t194 = (v14302 + v14294)
  t195 = (v14324 + v14316)
  t196 = (v14346 + v14338)
  t197 = (v14368 + v14360)
  t198 = (v14390 + v14382)
  t199 = (v14270 + v9356)
  t200 = (v14460 + v14452)
  t201 = (v14462 + v12305)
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
  t286 = extract<63:56>(v2792)
  t287 = extract<55:48>(v2792)
  t288 = extract<47:40>(v2792)
  t289 = extract<39:32>(v2792)
  t290 = extract<31:24>(v2792)
  t291 = extract<23:16>(v2792)
  t292 = extract<15:8>(v2792)
  t293 = extract<63:56>(v2881)
  t294 = extract<55:48>(v2881)
  t295 = extract<47:40>(v2881)
  t296 = extract<39:32>(v2881)
  t297 = extract<31:24>(v2881)
  t298 = extract<23:16>(v2881)
  t299 = extract<15:8>(v2881)
  t300 = extract<63:56>(v3940)
  t301 = extract<55:48>(v3940)
  t302 = extract<47:40>(v3940)
  t303 = extract<39:32>(v3940)
  t304 = extract<31:24>(v3940)
  t305 = extract<23:16>(v3940)
  t306 = extract<15:8>(v3940)
  t307 = extract<63:56>(v4004)
  t308 = extract<55:48>(v4004)
  t309 = extract<47:40>(v4004)
  t310 = extract<39:32>(v4004)
  t311 = extract<31:24>(v4004)
  t312 = extract<23:16>(v4004)
  t313 = extract<15:8>(v4004)
  t314 = extract<63:56>(v4044)
  t315 = extract<55:48>(v4044)
  t316 = extract<47:40>(v4044)
  t317 = extract<39:32>(v4044)
  t318 = extract<31:24>(v4044)
  t319 = extract<23:16>(v4044)
  t320 = extract<15:8>(v4044)
  t321 = extract<63:56>(v4070)
  t322 = extract<55:48>(v4070)
  t323 = extract<47:40>(v4070)
  t324 = extract<39:32>(v4070)
  t325 = extract<31:24>(v4070)
  t326 = extract<23:16>(v4070)
  t327 = extract<15:8>(v4070)
  t328 = extract<63:56>(v4083)
  t329 = extract<55:48>(v4083)
  t330 = extract<47:40>(v4083)
  t331 = extract<39:32>(v4083)
  t332 = extract<31:24>(v4083)
  t333 = extract<23:16>(v4083)
  t334 = extract<15:8>(v4083)
  t335 = extract<63:56>(v4098)
  t336 = extract<55:48>(v4098)
  t337 = extract<47:40>(v4098)
  t338 = extract<39:32>(v4098)
  t339 = extract<31:24>(v4098)
  t340 = extract<23:16>(v4098)
  t341 = extract<15:8>(v4098)
  t342 = extract<63:56>(v4111)
  t343 = extract<55:48>(v4111)
  t344 = extract<47:40>(v4111)
  t345 = extract<39:32>(v4111)
  t346 = extract<31:24>(v4111)
  t347 = extract<23:16>(v4111)
  t348 = extract<15:8>(v4111)
  t349 = extract<63:56>(v4341)
  t350 = extract<55:48>(v4341)
  t351 = extract<47:40>(v4341)
  t352 = extract<39:32>(v4341)
  t353 = extract<31:24>(v4341)
  t354 = extract<23:16>(v4341)
  t355 = extract<15:8>(v4341)
  t356 = extract<63:56>(v7589)
  t357 = extract<55:48>(v7589)
  t358 = extract<47:40>(v7589)
  t359 = extract<39:32>(v7589)
  t360 = extract<31:24>(v7589)
  t361 = extract<23:16>(v7589)
  t362 = extract<15:8>(v7589)
  t363 = extract<63:56>(v7640)
  t364 = extract<55:48>(v7640)
  t365 = extract<47:40>(v7640)
  t366 = extract<39:32>(v7640)
  t367 = extract<31:24>(v7640)
  t368 = extract<23:16>(v7640)
  t369 = extract<15:8>(v7640)
  t370 = extract<63:56>(v8324)
  t371 = extract<55:48>(v8324)
  t372 = extract<47:40>(v8324)
  t373 = extract<39:32>(v8324)
  t374 = extract<31:24>(v8324)
  t375 = extract<23:16>(v8324)
  t376 = extract<15:8>(v8324)
  t377 = extract<63:56>(v7863)
  t378 = extract<55:48>(v7863)
  t379 = extract<47:40>(v7863)
  t380 = extract<39:32>(v7863)
  t381 = extract<31:24>(v7863)
  t382 = extract<23:16>(v7863)
  t383 = extract<15:8>(v7863)
  t384 = extract<63:56>(v7987)
  t385 = extract<55:48>(v7987)
  t386 = extract<47:40>(v7987)
  t387 = extract<39:32>(v7987)
  t388 = extract<31:24>(v7987)
  t389 = extract<23:16>(v7987)
  t390 = extract<15:8>(v7987)
  t391 = extract<63:56>(v8047)
  t392 = extract<55:48>(v8047)
  t393 = extract<47:40>(v8047)
  t394 = extract<39:32>(v8047)
  t395 = extract<31:24>(v8047)
  t396 = extract<23:16>(v8047)
  t397 = extract<15:8>(v8047)
  t398 = extract<63:56>(v8273)
  t399 = extract<55:48>(v8273)
  t400 = extract<47:40>(v8273)
  t401 = extract<39:32>(v8273)
  t402 = extract<31:24>(v8273)
  t403 = extract<23:16>(v8273)
  t404 = extract<15:8>(v8273)
  t405 = extract<63:56>(v9110)
  t406 = extract<55:48>(v9110)
  t407 = extract<47:40>(v9110)
  t408 = extract<39:32>(v9110)
  t409 = extract<31:24>(v9110)
  t410 = extract<23:16>(v9110)
  t411 = extract<15:8>(v9110)
  t412 = extract<63:56>(v9275)
  t413 = extract<55:48>(v9275)
  t414 = extract<47:40>(v9275)
  t415 = extract<39:32>(v9275)
  t416 = extract<31:24>(v9275)
  t417 = extract<23:16>(v9275)
  t418 = extract<15:8>(v9275)
  t419 = extract<63:56>(v9335)
  t420 = extract<55:48>(v9335)
  t421 = extract<47:40>(v9335)
  t422 = extract<39:32>(v9335)
  t423 = extract<31:24>(v9335)
  t424 = extract<23:16>(v9335)
  t425 = extract<15:8>(v9335)
  t426 = extract<63:56>(v9394)
  t427 = extract<55:48>(v9394)
  t428 = extract<47:40>(v9394)
  t429 = extract<39:32>(v9394)
  t430 = extract<31:24>(v9394)
  t431 = extract<23:16>(v9394)
  t432 = extract<15:8>(v9394)
  t433 = extract<63:56>(v9409)
  t434 = extract<55:48>(v9409)
  t435 = extract<47:40>(v9409)
  t436 = extract<39:32>(v9409)
  t437 = extract<31:24>(v9409)
  t438 = extract<23:16>(v9409)
  t439 = extract<15:8>(v9409)
  t440 = extract<63:56>(v9422)
  t441 = extract<55:48>(v9422)
  t442 = extract<47:40>(v9422)
  t443 = extract<39:32>(v9422)
  t444 = extract<31:24>(v9422)
  t445 = extract<23:16>(v9422)
  t446 = extract<15:8>(v9422)
  t447 = extract<63:56>(v9435)
  t448 = extract<55:48>(v9435)
  t449 = extract<47:40>(v9435)
  t450 = extract<39:32>(v9435)
  t451 = extract<31:24>(v9435)
  t452 = extract<23:16>(v9435)
  t453 = extract<15:8>(v9435)
  t454 = extract<63:56>(v9474)
  t455 = extract<55:48>(v9474)
  t456 = extract<47:40>(v9474)
  t457 = extract<39:32>(v9474)
  t458 = extract<31:24>(v9474)
  t459 = extract<23:16>(v9474)
  t460 = extract<15:8>(v9474)
  t461 = extract<63:56>(v10647)
  t462 = extract<55:48>(v10647)
  t463 = extract<47:40>(v10647)
  t464 = extract<39:32>(v10647)
  t465 = extract<31:24>(v10647)
  t466 = extract<23:16>(v10647)
  t467 = extract<15:8>(v10647)
  t468 = extract<63:56>(v10988)
  t469 = extract<55:48>(v10988)
  t470 = extract<47:40>(v10988)
  t471 = extract<39:32>(v10988)
  t472 = extract<31:24>(v10988)
  t473 = extract<23:16>(v10988)
  t474 = extract<15:8>(v10988)
  t475 = (v11083 - v11090)
  t476 = (extract<31:0>(v11102) & extract<31:0>(v11030))
  t477 = extract<63:56>(v11105)
  t478 = extract<55:48>(v11105)
  t479 = extract<47:40>(v11105)
  t480 = extract<39:32>(v11105)
  t481 = extract<31:24>(v11104)
  t482 = extract<23:16>(v11104)
  t483 = extract<15:8>(v11104)
  t484 = extract<63:56>(v11407)
  t485 = extract<55:48>(v11407)
  t486 = extract<47:40>(v11407)
  t487 = extract<39:32>(v11407)
  t488 = extract<31:24>(v11407)
  t489 = extract<23:16>(v11407)
  t490 = extract<15:8>(v11407)
  t491 = extract<63:56>(v11527)
  t492 = extract<55:48>(v11527)
  t493 = extract<47:40>(v11527)
  t494 = extract<39:32>(v11527)
  t495 = extract<31:24>(v11527)
  t496 = extract<23:16>(v11527)
  t497 = extract<15:8>(v11527)
  t498 = extract<63:56>(v11567)
  t499 = extract<55:48>(v11567)
  t500 = extract<47:40>(v11567)
  t501 = extract<39:32>(v11567)
  t502 = extract<31:24>(v11567)
  t503 = extract<23:16>(v11567)
  t504 = extract<15:8>(v11567)
  t505 = extract<63:56>(v11712)
  t506 = extract<55:48>(v11712)
  t507 = extract<47:40>(v11712)
  t508 = extract<39:32>(v11712)
  t509 = extract<31:24>(v11712)
  t510 = extract<23:16>(v11712)
  t511 = extract<15:8>(v11712)
  t512 = extract<63:56>(v11328)
  t513 = extract<55:48>(v11328)
  t514 = extract<47:40>(v11328)
  t515 = extract<39:32>(v11328)
  t516 = extract<31:24>(v11328)
  t517 = extract<23:16>(v11328)
  t518 = extract<15:8>(v11328)
  t519 = extract<63:56>(v12305)
  t520 = extract<55:48>(v12305)
  t521 = extract<47:40>(v12305)
  t522 = extract<39:32>(v12305)
  t523 = extract<31:24>(v12305)
  t524 = extract<23:16>(v12305)
  t525 = extract<15:8>(v12305)
  t526 = extract<63:56>(v12949)
  t527 = extract<55:48>(v12949)
  t528 = extract<47:40>(v12949)
  t529 = extract<39:32>(v12949)
  t530 = extract<31:24>(v12949)
  t531 = extract<23:16>(v12949)
  t532 = extract<15:8>(v12949)
  t533 = extract<63:56>(v12614)
  t534 = extract<55:48>(v12614)
  t535 = extract<47:40>(v12614)
  t536 = extract<39:32>(v12614)
  t537 = extract<31:24>(v12614)
  t538 = extract<23:16>(v12614)
  t539 = extract<15:8>(v12614)
  t540 = ((((v12945 == 0) ? 0x1 : 0x0) | 0x1) & 0x61)
  t541 = zext<?>(v13017)
  t542 = extract<63:56>(v13032)
  t543 = extract<55:48>(v13032)
  t544 = extract<47:40>(v13032)
  t545 = extract<39:32>(v13032)
  t546 = extract<31:24>(v13032)
  t547 = extract<23:16>(v13032)
  t548 = extract<15:8>(v13032)
  t549 = extract<63:56>(v13067)
  t550 = extract<55:48>(v13067)
  t551 = extract<47:40>(v13067)
  t552 = extract<39:32>(v13067)
  t553 = extract<31:24>(v13067)
  t554 = extract<23:16>(v13067)
  t555 = extract<15:8>(v13067)
  t556 = extract<63:56>(v13622)
  t557 = extract<55:48>(v13622)
  t558 = extract<47:40>(v13622)
  t559 = extract<39:32>(v13622)
  t560 = extract<31:24>(v13622)
  t561 = extract<23:16>(v13622)
  t562 = extract<15:8>(v13622)
  t563 = extract<63:56>(v14247)
  t564 = extract<55:48>(v14247)
  t565 = extract<47:40>(v14247)
  t566 = extract<39:32>(v14247)
  t567 = extract<31:24>(v14247)
  t568 = extract<23:16>(v14247)
  t569 = extract<15:8>(v14247)
  t570 = extract<63:56>(v14526)
  t571 = extract<55:48>(v14526)
  t572 = extract<47:40>(v14526)
  t573 = extract<39:32>(v14526)
  t574 = extract<31:24>(v14526)
  t575 = extract<23:16>(v14526)
  t576 = extract<15:8>(v14526)
  t577 = extract<63:56>(v14530)
  t578 = extract<55:48>(v14530)
  t579 = extract<47:40>(v14530)
  t580 = extract<39:32>(v14530)
  t581 = extract<31:24>(v14530)
  t582 = extract<23:16>(v14530)
  t583 = extract<15:8>(v14530)
  t584 = extract<63:56>(v14550)
  t585 = extract<55:48>(v14550)
  t586 = extract<47:40>(v14550)
  t587 = extract<39:32>(v14550)
  t588 = extract<31:24>(v14550)
  t589 = extract<23:16>(v14550)
  t590 = extract<15:8>(v14550)
  t591 = extract<63:56>(v14504)
  t592 = extract<55:48>(v14504)
  t593 = extract<47:40>(v14504)
  t594 = extract<39:32>(v14504)
  t595 = extract<31:24>(v14504)
  t596 = extract<23:16>(v14504)
  t597 = extract<15:8>(v14504)
  t598 = extract<63:56>(v14538)
  t599 = extract<55:48>(v14538)
  t600 = extract<47:40>(v14538)
  t601 = extract<39:32>(v14538)
  t602 = extract<31:24>(v14538)
  t603 = extract<23:16>(v14538)
  t604 = extract<15:8>(v14538)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180021ef3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d5812f: mov rbp, rsp
    rbp = v2770;

    // 0x180d58139: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180d58148: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180d58150: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180d58165: mov r8, rax
    r8 = v2811;

    // 0x180d58184: mov rdx, rcx
    rdx = v2833;

    // 0x180d58187: mov rbx, rcx
    rbx = v2833;

    // 0x180d5818a: xor rdx, rax
    rdx = v2835;

    // 0x180d58191: mov rcx, rdx
    rcx = v2848;

    // 0x180d58198: mov rsi, rdx
    rsi = v2848;

    // 0x180d581a2: mov rcx, r10
    rcx = v2831;

    // 0x180d581a5: mov r14, r10
    r14 = v2831;

    // 0x180d581a8: sub rcx, r11
    rcx = t1;

    // 0x180d581ab: mov r13, rcx
    r13 = v2881;

    // 0x180d581c3: mov rdx, rbx
    rdx = v2839;

    // 0x180d581c6: xor rdx, rax
    rdx = v2913;

    // 0x180d581cd: mov rcx, rdx
    rcx = v2924;

    // 0x180d581d4: mov r10, rdx
    r10 = v2924;

    // 0x180d581eb: mov r15, rcx
    r15 = v2955;

    // 0x180d581f8: mov r11, r10
    r11 = v2972;

    // 0x180d58223: mov rsi, rbx
    rsi = v2839;

    // 0x180d58226: mov r8, rbx
    r8 = v2839;

    // 0x180d5822d: xor rsi, rax
    rsi = v3024;

    // 0x180d58234: mov rcx, rsi
    rcx = v3048;

    // 0x180d5823b: mov r10, rsi
    r10 = v3048;

    // 0x180d5827e: mov rsi, r8
    rsi = v3028;

    // 0x180d58281: xor rsi, rax
    rsi = v3147;

    // 0x180d58288: mov rcx, rsi
    rcx = v3158;

    // 0x180d5828f: mov r10, rsi
    r10 = v3158;

    // 0x180d582da: lea rdx, [r15 + r13]
    rdx = t2;

    // 0x180d582de: imul rdx, rax
    rdx = v3280;

    // 0x180d5830f: mov rcx, rdi
    rcx = v2805;

    // 0x180d58312: mov rsi, rdi
    rsi = v2805;

    // 0x180d5833f: mov rbx, rcx
    rbx = v3341;

    // 0x180d58342: mov rdi, rcx
    rdi = v3341;

    // 0x180d58345: xor rbx, r11
    rbx = v3386;

    // 0x180d5834c: mov rcx, rbx
    rcx = v3399;

    // 0x180d58353: mov r9, rbx
    r9 = v3399;

    // 0x180d5835d: or rsi, rax
    rsi = v3356;

    // 0x180d58371: mov r11, rdi
    r11 = v3390;

    // 0x180d58374: mov r10, rdi
    r10 = v3390;

    // 0x180d58377: xor r11, rax
    r11 = v3446;

    // 0x180d5837e: mov rcx, r11
    rcx = v3459;

    // 0x180d58385: mov rbx, r11
    rbx = v3459;

    // 0x180d58396: mov r11, r14
    r11 = v2879;

    // 0x180d583c3: mov rbx, r10
    rbx = v3450;

    // 0x180d583c6: mov r13, r10
    r13 = v3450;

    // 0x180d583d0: xor rbx, rax
    rbx = v3544;

    // 0x180d583d7: mov rcx, rbx
    rcx = v3568;

    // 0x180d583de: mov r14, rbx
    r14 = v3568;

    // 0x180d58408: mov r10, rcx
    r10 = v3643;

    // 0x180d5841c: mov rbx, r13
    rbx = v3548;

    // 0x180d5841f: xor rbx, rax
    rbx = v3658;

    // 0x180d58426: mov rcx, rbx
    rcx = v3669;

    // 0x180d5842d: mov r14, rbx
    r14 = v3669;

    // 0x180d5846b: imul r11, rax
    r11 = v3501;

    // 0x180d5846f: mov r13, qword ptr [rbp - 0x90]
    r13 = v2792;

    // 0x180d58476: sub r15, r13
    r15 = t3;

    // 0x180d58483: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2839;

    // 0x180d58487: mov r14, rdi
    r14 = v3782;

    // 0x180d5848a: xor r14, rbx
    r14 = v3780;

    // 0x180d58491: mov rcx, r14
    rcx = v3793;

    // 0x180d58498: mov rax, r14
    rax = v3793;

    // 0x180d584a2: add rsi, r15
    rsi = t4;

    // 0x180d584a5: add rsi, r11
    rsi = t5;

    // 0x180d584b9: mov rbx, rdi
    rbx = v3782;

    // 0x180d584bc: xor rbx, r11
    rbx = v3849;

    // 0x180d584c3: mov rcx, rbx
    rcx = v3860;

    // 0x180d584ca: mov rdi, rbx
    rdi = v3860;

    // 0x180d584e5: sub rsi, rdx
    rsi = t6;

    // 0x180d584f6: add rax, r13
    rax = t7;

    // 0x180d584f9: add rax, qword ptr [rbp - 0xd0]
    rax = t8;

    // 0x180d58538: add r15, qword ptr [r12 + 0x138]
    r15 = t9;

    // 0x180d58547: add rdx, rax
    rdx = t10;

    // 0x180d5854a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d58555: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d58561: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d5856d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d58579: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d58588: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180d58590: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d5859f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d585da: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2807;

    // 0x180d58608: mov r11, r10
    r11 = v4150;

    // 0x180d5860b: xor r11, rax
    r11 = v4199;

    // 0x180d58612: mov rcx, r11
    rcx = v4210;

    // 0x180d58620: mov r12, r11
    r12 = v4210;

    // 0x180d58637: mov rbx, r10
    rbx = v4150;

    // 0x180d5863a: xor rbx, r11
    rbx = v4257;

    // 0x180d58641: mov rcx, rbx
    rcx = v4268;

    // 0x180d58648: mov rdx, rbx
    rdx = v4268;

    // 0x180d58677: add r15, r13
    r15 = t11;

    // 0x180d5867a: mov rax, qword ptr [rbp - 0x18]
    rax = v2881;

    // 0x180d5867e: add rax, r11
    rax = t12;

    // 0x180d58685: mov r13, qword ptr [rbp - 0x20]
    r13 = v3262;

    // 0x180d58689: imul r13, rax
    r13 = v4341;

    // 0x180d58690: mov rsi, rdx
    rsi = v4308;

    // 0x180d586be: mov rax, r10
    rax = v4150;

    // 0x180d586c1: xor rax, rdx
    rax = v4413;

    // 0x180d586c8: mov rcx, rax
    rcx = v4424;

    // 0x180d586cf: mov r12, rax
    r12 = v4424;

    // 0x180d586d6: shr r12, cl
    r12 = v4439;

    // 0x180d58711: mov rdx, r10
    rdx = v4150;

    // 0x180d58714: xor rdx, rdi
    rdx = v4522;

    // 0x180d5871b: mov rcx, rdx
    rcx = v4533;

    // 0x180d58722: mov r12, rdx
    r12 = v4533;

    // 0x180d5875b: sub r14, r15
    r14 = t13;

    // 0x180d5875e: add r14, r9
    r14 = t14;

    // 0x180d58761: sub r14, r13
    r14 = t15;

    // 0x180d5876e: add rax, r14
    rax = t16;

    // 0x180d58771: mov r12, rdx
    r12 = v4575;

    // 0x180d5877f: imul r8, r12
    r8 = v4191;

    // 0x180d58783: add rax, r8
    rax = t17;

    // 0x180d58790: add rsi, r15
    rsi = t18;

    // 0x180d58793: mov r9, qword ptr [rbp - 0x48]
    r9 = v3328;

    // 0x180d5879b: add r13, rsi
    r13 = t19;

    // 0x180d587a2: mov rax, r8
    rax = v4724;

    // 0x180d587b5: mov rcx, r10
    rcx = v4150;

    // 0x180d587b8: sub rcx, r8
    rcx = v4745;

    // 0x180d587bb: mov rbx, r10
    rbx = v4150;

    // 0x180d587c2: mov rdi, r8
    rdi = v4724;

    // 0x180d587e1: or rdx, rcx
    rdx = v4773;

    // 0x180d587ee: mov rdi, rdx
    rdi = v4829;

    // 0x180d587f1: xor rdi, rax
    rdi = v4836;

    // 0x180d587f8: mov rcx, rdi
    rcx = v4847;

    // 0x180d587ff: mov r13, rdi
    r13 = v4847;

    // 0x180d5881a: mov r15, rdx
    r15 = v4829;

    // 0x180d5881d: xor r15, rdi
    r15 = v4887;

    // 0x180d58824: mov rcx, r15
    rcx = v4898;

    // 0x180d5882b: mov rax, r15
    rax = v4898;

    // 0x180d58849: mov r14, rdx
    r14 = v4829;

    // 0x180d5884c: xor r14, rdi
    r14 = v4945;

    // 0x180d58853: mov rcx, r14
    rcx = v4956;

    // 0x180d5885a: mov r15, r14
    r15 = v4956;

    // 0x180d5888a: or rdi, rcx
    rdi = v4987;

    // 0x180d5889a: xor rdx, rdi
    rdx = v5037;

    // 0x180d588a1: mov rcx, rdx
    rcx = v5046;

    // 0x180d588a8: mov r14, rdx
    r14 = v5046;

    // 0x180d588d0: mov rax, qword ptr [rbp - 0x20]
    rax = v3262;

    // 0x180d588d6: imul rdx, qword ptr [rbp - 0x28]
    rdx = v4341;

    // 0x180d588e5: mov r13, qword ptr [rbp - 0x90]
    r13 = v2792;

    // 0x180d588ec: sub r11, r13
    r11 = t20;

    // 0x180d588ef: sub r11, rdx
    r11 = t21;

    // 0x180d588f2: add rdx, rsi
    rdx = t22;

    // 0x180d588f5: mov rdi, r9
    rdi = v4710;

    // 0x180d58900: mov r9, r10
    r9 = v4150;

    // 0x180d5891e: mov r11, qword ptr [rbp - 0x18]
    r11 = v2881;

    // 0x180d58922: add r11, rsi
    r11 = t23;

    // 0x180d58925: imul r11, rax
    r11 = v5208;

    // 0x180d58929: mov r10, r8
    r10 = v4724;

    // 0x180d58933: mov rax, r8
    rax = v4724;

    // 0x180d58959: or r10, rdx
    r10 = v5246;

    // 0x180d58963: mov rax, r14
    rax = v5290;

    // 0x180d58969: sub rsi, r13
    rsi = t24;

    // 0x180d5896c: add rsi, r10
    rsi = t25;

    // 0x180d5896f: imul rax, r12
    rax = v5294;

    // 0x180d58973: sub rsi, r11
    rsi = t26;

    // 0x180d58976: add rsi, rax
    rsi = t27;

    // 0x180d58979: add rcx, r13
    rcx = t28;

    // 0x180d5897c: add rcx, r11
    rcx = t29;

    // 0x180d58983: add rcx, rsi
    rcx = v5346;

    // 0x180d58990: mov rsi, qword ptr [rax + rcx]
    rsi = v4150;

    // 0x180d5899b: mov rcx, rsi
    rcx = v5368;

    // 0x180d589ad: or rcx, rax
    rcx = v5372;

    // 0x180d589b3: imul r14, r12
    r14 = v5418;

    // 0x180d589c1: mov r12, rdi
    r12 = v5168;

    // 0x180d589c8: mov rcx, rsi
    rcx = v5368;

    // 0x180d589cf: mov rax, rsi
    rax = v5368;

    // 0x180d589e6: mov rdx, r9
    rdx = v5185;

    // 0x180d589ef: sub rsi, r9
    rsi = v5368;

    // 0x180d589f2: mov r10, rsi
    r10 = v5511;

    // 0x180d58a15: add rsi, rax
    rsi = v5569;

    // 0x180d58a44: or rdx, r10
    rdx = v5521;

    // 0x180d58a51: mov r8, rdx
    r8 = v5671;

    // 0x180d58a54: xor r8, r9
    r8 = v5678;

    // 0x180d58a5b: mov rcx, r8
    rcx = v5689;

    // 0x180d58a62: mov r10, r8
    r10 = v5689;

    // 0x180d58a79: mov rbx, rdx
    rbx = v5671;

    // 0x180d58a7c: xor rbx, r8
    rbx = v5725;

    // 0x180d58a83: mov rcx, rbx
    rcx = v5736;

    // 0x180d58a8a: mov r11, rbx
    r11 = v5736;

    // 0x180d58aac: mov r9, rdx
    r9 = v5671;

    // 0x180d58aaf: xor r9, r8
    r9 = v5787;

    // 0x180d58ab6: mov rcx, r9
    rcx = v5798;

    // 0x180d58abd: mov rbx, r9
    rbx = v5798;

    // 0x180d58af8: xor rdx, r9
    rdx = v5870;

    // 0x180d58aff: mov rcx, rdx
    rcx = v5879;

    // 0x180d58b06: mov r11, rdx
    r11 = v5879;

    // 0x180d58b4b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2839;

    // 0x180d58b4f: xor rdx, rax
    rdx = v5971;

    // 0x180d58b56: mov rcx, rdx
    rcx = v5982;

    // 0x180d58b5d: mov rsi, rdx
    rsi = v5982;

    // 0x180d58b6a: mov rdi, rsi
    rdi = v6011;

    // 0x180d58b77: mov rsi, r10
    rsi = v5942;

    // 0x180d58b7a: xor rsi, rdx
    rsi = v6020;

    // 0x180d58b81: mov rcx, rsi
    rcx = v6031;

    // 0x180d58b88: mov r8, rsi
    r8 = v6031;

    // 0x180d58bb2: mov rdx, r10
    rdx = v5942;

    // 0x180d58bb5: xor rdx, rax
    rdx = v6093;

    // 0x180d58bbc: mov rcx, rdx
    rcx = v6104;

    // 0x180d58bc3: mov rsi, rdx
    rsi = v6104;

    // 0x180d58be9: mov r14, rax
    r14 = v6151;

    // 0x180d58c13: add r13, rdx
    r13 = v6190;

    // 0x180d58c16: imul r13, qword ptr [rbp - 0x20]
    r13 = v6198;

    // 0x180d58c1b: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x180d58c65: mov r8, r10
    r8 = v5942;

    // 0x180d58c68: xor r8, rdi
    r8 = v6301;

    // 0x180d58c6f: mov rcx, r8
    rcx = v6312;

    // 0x180d58c76: mov rbx, r8
    rbx = v6312;

    // 0x180d58c7d: shr rbx, cl
    rbx = v6327;

    // 0x180d58cae: mov rbx, r10
    rbx = v5942;

    // 0x180d58cb1: xor rbx, r8
    rbx = v6388;

    // 0x180d58cb8: mov rcx, rbx
    rcx = v6399;

    // 0x180d58cbf: mov r15, rbx
    r15 = v6399;

    // 0x180d58cf6: mov r9, rcx
    r9 = v6484;

    // 0x180d58d07: xor r10, rax
    r10 = v6504;

    // 0x180d58d0e: mov rcx, r10
    rcx = v6513;

    // 0x180d58d15: mov rdi, r10
    rdi = v6513;

    // 0x180d58d34: sub rax, r11
    rax = v6571;

    // 0x180d58d41: mov r12, qword ptr [rbp - 0x80]
    r12 = v5368;

    // 0x180d58d45: mov r10, r12
    r10 = v6583;

    // 0x180d58d48: xor r10, r8
    r10 = v6581;

    // 0x180d58d4f: mov rcx, r10
    rcx = v6594;

    // 0x180d58d56: mov rdi, r10
    rdi = v6594;

    // 0x180d58d7e: mov r8, r12
    r8 = v6583;

    // 0x180d58d81: xor r8, rax
    r8 = v6644;

    // 0x180d58d88: mov rcx, r8
    rcx = v6655;

    // 0x180d58d8f: mov r10, r8
    r10 = v6655;

    // 0x180d58dc0: mov rbx, rax
    rbx = v6733;

    // 0x180d58dd4: mov r8, r12
    r8 = v6583;

    // 0x180d58dd7: xor r8, rax
    r8 = v6748;

    // 0x180d58dde: mov rcx, r8
    rcx = v6759;

    // 0x180d58de5: mov r10, r8
    r10 = v6759;

    // 0x180d58e22: mov r8, r12
    r8 = v6583;

    // 0x180d58e25: xor r8, rax
    r8 = v6844;

    // 0x180d58e2c: mov rcx, r8
    rcx = v6855;

    // 0x180d58e33: mov r10, r8
    r10 = v6855;

    // 0x180d58e49: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3328;

    // 0x180d58e79: mov r10, r12
    r10 = v6583;

    // 0x180d58e7c: xor r10, rax
    r10 = v6947;

    // 0x180d58e83: mov rcx, r10
    rcx = v6958;

    // 0x180d58e8a: mov r15, r10
    r15 = v6958;

    // 0x180d58ea1: sub r15, r11
    r15 = v7005;

    // 0x180d58ea4: sub r15, rsi
    r15 = v7013;

    // 0x180d58ebe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5185;

    // 0x180d58ec5: xor r10, rdi
    r10 = v7039;

    // 0x180d58ecc: mov rcx, r10
    rcx = v7050;

    // 0x180d58ed3: mov r15, r10
    r15 = v7050;

    // 0x180d58f01: sub rcx, r11
    rcx = v7132;

    // 0x180d58f04: sub rcx, rsi
    rcx = v7134;

    // 0x180d58f07: sub rcx, rax
    rcx = v7142;

    // 0x180d58f21: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3450;

    // 0x180d58f28: xor r10, rdi
    r10 = v7168;

    // 0x180d58f2f: mov rcx, r10
    rcx = v7179;

    // 0x180d58f36: mov r15, r10
    r15 = v7179;

    // 0x180d58f52: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4663;

    // 0x180d58f56: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3328;

    // 0x180d58f60: mov r9, rcx
    r9 = v7241;

    // 0x180d58f6a: sub rdx, r11
    rdx = v7265;

    // 0x180d58f6d: sub rdx, rsi
    rdx = v7273;

    // 0x180d58f70: sub rdx, rax
    rdx = v7281;

    // 0x180d58f73: sub rdx, rbx
    rdx = v7289;

    // 0x180d58f83: add r14, qword ptr [rbp - 0xe0]
    r14 = v4031;

    // 0x180d58f8d: add r14, r11
    r14 = v7323;

    // 0x180d58f90: add r14, rsi
    r14 = v7331;

    // 0x180d58f93: add r14, rax
    r14 = v7339;

    // 0x180d58f96: add r14, rbx
    r14 = v7347;

    // 0x180d58fa6: mov rax, qword ptr [rbp - 0x60]
    rax = v3748;

    // 0x180d58fb0: mov rsi, rax
    rsi = v7375;

    // 0x180d58fb7: add rdx, rcx
    rdx = v7365;

    // 0x180d58fc2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4044;

    // 0x180d58fc9: sub rdx, r12
    rdx = v7425;

    // 0x180d58fcc: mov rax, r9
    rax = v7252;

    // 0x180d58fcf: or rax, rsi
    rax = v7386;

    // 0x180d58fd2: mov r9, rax
    r9 = v7437;

    // 0x180d58fe6: mov rdi, rax
    rdi = v7468;

    // 0x180d58ffe: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6455;

    // 0x180d59005: or rsi, qword ptr [rbp - 0x78]
    rsi = v6281;

    // 0x180d5901a: or rsi, qword ptr [rbp - 0x110]
    rsi = v6368;

    // 0x180d5902f: or r8, r9
    r8 = v7571;

    // 0x180d59032: imul r8, rdx
    r8 = v7427;

    // 0x180d59036: add r8, r12
    r8 = v7585;

    // 0x180d5904b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4111;

    // 0x180d59052: mov r10, qword ptr [rbp - 0x148]
    r10 = v4070;

    // 0x180d59059: sub r10, r9
    r10 = t30;

    // 0x180d5905c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6151;

    // 0x180d59060: or rdi, qword ptr [rbp - 0x20]
    rdi = v3262;

    // 0x180d59064: mov rax, qword ptr [rbp - 0x98]
    rax = v4083;

    // 0x180d5906b: sub rax, r14
    rax = t31;

    // 0x180d5907f: lea r13, [rax + rcx]
    r13 = t32;

    // 0x180d59083: imul r13, rdi
    r13 = v7661;

    // 0x180d59087: imul rdi, r10
    rdi = v7621;

    // 0x180d59095: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4724;

    // 0x180d590ae: sub rcx, r13
    rcx = t33;

    // 0x180d590b1: mov r11, rcx
    r11 = v7685;

    // 0x180d590b4: sub r11, r14
    r11 = t34;

    // 0x180d590b7: add rsi, r11
    rsi = v7695;

    // 0x180d590c8: add rdx, r11
    rdx = v7695;

    // 0x180d590cb: add r11, rbx
    r11 = v7695;

    // 0x180d590ce: lea r8, [r9 + rdi]
    r8 = t35;

    // 0x180d590d2: sub rbx, r8
    rbx = t36;

    // 0x180d590d5: sub rax, r8
    rax = t36;

    // 0x180d590d8: mov r8, rbx
    r8 = v7735;

    // 0x180d590db: mov r15, qword ptr [rbp - 0x18]
    r15 = v6225;

    // 0x180d590e3: sub rax, r8
    rax = v7743;

    // 0x180d590eb: sub rbx, r8
    rbx = v7735;

    // 0x180d590ee: sub rbx, rax
    rbx = v7771;

    // 0x180d590f1: sub r10, rdi
    r10 = t37;

    // 0x180d590f4: sub r10, r8
    r10 = v7787;

    // 0x180d590f7: add r8, r9
    r8 = v7617;

    // 0x180d590fa: add r8, rdi
    r8 = t38;

    // 0x180d590fd: mov r12, qword ptr [rbp - 0x30]
    r12 = v7110;

    // 0x180d59105: sub r10, rbx
    r10 = v7795;

    // 0x180d59108: sub r10, rax
    r10 = v7825;

    // 0x180d5910b: add r8, rax
    r8 = v7811;

    // 0x180d5910e: add r8, rbx
    r8 = v7841;

    // 0x180d59111: mov r9, qword ptr [rbp - 0x38]
    r9 = v7437;

    // 0x180d59119: add r8, r10
    r8 = v7849;

    // 0x180d5911c: add rcx, qword ptr [rbp - 0x98]
    rcx = t39;

    // 0x180d59123: add r13, r14
    r13 = t40;

    // 0x180d5912a: sub rdx, rsi
    rdx = v7717;

    // 0x180d5912d: sub r11, rsi
    r11 = v7725;

    // 0x180d59130: sub rcx, rsi
    rcx = v7871;

    // 0x180d59133: add r13, rsi
    r13 = v7879;

    // 0x180d59136: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6484;

    // 0x180d5913e: sub r11, rdx
    r11 = v7899;

    // 0x180d59141: sub rcx, rdx
    rcx = v7907;

    // 0x180d59144: add r13, rdx
    r13 = v7915;

    // 0x180d5914b: sub rcx, r11
    rcx = v7937;

    // 0x180d5914e: add r13, r11
    r13 = v7945;

    // 0x180d5915b: add rsi, r13
    rsi = t41;

    // 0x180d59162: add rsi, rcx
    rsi = v7975;

    // 0x180d59165: mov r13, r12
    r13 = v7819;

    // 0x180d59168: mov r10, qword ptr [rbp - 0x60]
    r10 = v7375;

    // 0x180d5916c: or r13, r10
    r13 = v7997;

    // 0x180d5916f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7241;

    // 0x180d59173: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7485;

    // 0x180d59177: or rcx, rdx
    rcx = v8008;

    // 0x180d5917a: or rcx, r13
    rcx = v8010;

    // 0x180d5917d: or rcx, rbx
    rcx = v8017;

    // 0x180d5918a: imul rax, rcx
    rax = v8031;

    // 0x180d5919b: imul r9, qword ptr [rbp - 0x158]
    r9 = v4098;

    // 0x180d591d3: mov rax, rdx
    rax = v8006;

    // 0x180d591d6: or rax, r15
    rax = v7753;

    // 0x180d591d9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3130;

    // 0x180d591e0: or rdx, qword ptr [rbp - 0xe8]
    rdx = v3236;

    // 0x180d591e7: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v3009;

    // 0x180d591ee: or rdx, r12
    rdx = v8095;

    // 0x180d591f1: or rdx, rax
    rdx = v8079;

    // 0x180d591f4: or rdx, r13
    rdx = v7999;

    // 0x180d591f7: mov r15, rbx
    r15 = v7923;

    // 0x180d591fa: or rdx, rbx
    rdx = v7923;

    // 0x180d59201: add r11, rcx
    r11 = v8127;

    // 0x180d5923b: add r14, qword ptr [rbp - 0xc8]
    r14 = t42;

    // 0x180d59242: add r14, rbx
    r14 = t43;

    // 0x180d59256: add rcx, r14
    rcx = v8184;

    // 0x180d59263: imul rdi, qword ptr [rbp - 0x90]
    rdi = t44;

    // 0x180d5926b: sub rdi, qword ptr [rbp - 0xd0]
    rdi = t45;

    // 0x180d5927c: add rdx, rdi
    rdx = t46;

    // 0x180d5927f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3262;

    // 0x180d59283: or rax, r14
    rax = v8224;

    // 0x180d59286: or rax, r13
    rax = v8226;

    // 0x180d5928e: or rax, r15
    rax = v8233;

    // 0x180d59291: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4004;

    // 0x180d59298: sub rdi, rdx
    rdi = v8251;

    // 0x180d5929b: imul rdi, rax
    rdi = v8253;

    // 0x180d5929f: add rdx, qword ptr [rbp - 0x1a0]
    rdx = v3940;

    // 0x180d592a6: add rdx, rdi
    rdx = t47;

    // 0x180d592a9: mov rax, qword ptr [rbp - 0x150]
    rax = v4598;

    // 0x180d592b0: or rax, qword ptr [rbp - 0x178]
    rax = v4384;

    // 0x180d592b7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3450;

    // 0x180d592be: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5185;

    // 0x180d592c5: sub rdi, rbx
    rdi = v8290;

    // 0x180d592c8: or rax, qword ptr [rbp - 0x160]
    rax = v4491;

    // 0x180d592cf: mov rax, qword ptr [rbp - 0x190]
    rax = v2673;

    // 0x180d592d6: mov r13, qword ptr [rbp - 0x28]
    r13 = v7399;

    // 0x180d592dd: mov r13, qword ptr [rbp - 0x80]
    r13 = v7589;

    // 0x180d5930c: mov r8, rax
    r8 = v8309;

    // 0x180d59312: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7468;

    // 0x180d5933a: add rax, rbx
    rax = v8292;

    // 0x180d59344: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6733;

    // 0x180d59351: mov rax, qword ptr [rbp - 0x48]
    rax = v3328;

    // 0x180d5935f: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4509;

    // 0x180d59376: mov rsi, rdx
    rsi = v8528;

    // 0x180d59381: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3643;

    // 0x180d59390: mov rdx, rax
    rdx = v8555;

    // 0x180d59393: mov rax, r12
    rax = v8095;

    // 0x180d59396: or rax, qword ptr [rbp - 0xe8]
    rax = v3236;

    // 0x180d5939d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3130;

    // 0x180d593a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v6225;

    // 0x180d593a8: or rcx, r11
    rcx = v8575;

    // 0x180d593ab: or rax, rcx
    rax = v8577;

    // 0x180d593ae: or rax, rdx
    rax = v8562;

    // 0x180d593b1: or rax, rsi
    rax = v8535;

    // 0x180d593b4: or rax, rdi
    rax = v8503;

    // 0x180d593b7: or rax, r15
    rax = v8118;

    // 0x180d593d5: mov rcx, rax
    rcx = v8627;

    // 0x180d593d8: add rdx, rsi
    rdx = v8621;

    // 0x180d593e5: add rcx, rax
    rcx = v8642;

    // 0x180d593f2: adc rsi, rdx
    rsi = v8652;

    // 0x180d593f5: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4137;

    // 0x180d59400: mov rax, rcx
    rax = v8644;

    // 0x180d59406: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4124;

    // 0x180d59411: add rdx, rdi
    rdx = v8677;

    // 0x180d59414: add rdx, rsi
    rdx = v8664;

    // 0x180d59436: imul rcx, r14
    rcx = v8721;

    // 0x180d5944b: add rax, rcx
    rax = v8729;

    // 0x180d5944e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6553;

    // 0x180d59469: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7090;

    // 0x180d59473: sub rdx, rcx
    rdx = v8781;

    // 0x180d59476: mov rsi, rdx
    rsi = v8789;

    // 0x180d5948b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7219;

    // 0x180d59495: sub rsi, rcx
    rsi = v8815;

    // 0x180d59498: sub rsi, rdx
    rsi = v8823;

    // 0x180d5949b: mov r9, rsi
    r9 = v8831;

    // 0x180d594b6: add rax, rcx
    rax = v8855;

    // 0x180d594b9: add rax, rdx
    rax = v8863;

    // 0x180d594c9: add rcx, rsi
    rcx = v8881;

    // 0x180d594dd: mov rax, qword ptr [rbp - 0x10]
    rax = v6151;

    // 0x180d594e5: add r10, qword ptr [rbp - 0x1c0]
    r10 = v4057;

    // 0x180d5950c: add rax, r9
    rax = v8940;

    // 0x180d5950f: imul rax, r14
    rax = v8942;

    // 0x180d59527: sub r9, rcx
    r9 = v8954;

    // 0x180d5953b: sub r9, rdx
    r9 = v8976;

    // 0x180d59550: sub r9, rsi
    r9 = v8998;

    // 0x180d59568: add rax, rcx
    rax = v9042;

    // 0x180d5956b: add rax, rdx
    rax = v9050;

    // 0x180d5956e: add rax, rsi
    rax = v9058;

    // 0x180d59571: add rax, rdi
    rax = v9066;

    // 0x180d59585: mov r12, r8
    r12 = v8403;

    // 0x180d5958f: pop rbp
    rbp = v2057;

    // 0x180ea655a: mov rbp, rsp
    rbp = v9115;

    // 0x180ea6564: mov rax, qword ptr [r12]
    rax = v8311;

    // 0x180ea656c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180ea6578: mov r8, qword ptr [r12 + 0x198]
    r8 = v8889;

    // 0x180ea65bb: mov rdx, rcx
    rdx = v9215;

    // 0x180ea65be: mov r14, rcx
    r14 = v9215;

    // 0x180ea65d5: mov rbx, rsi
    rbx = v9205;

    // 0x180ea65ef: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180ea6604: mov rdi, r9
    rdi = v9275;

    // 0x180ea6607: mov r11, r9
    r11 = v9275;

    // 0x180ea660e: sub rdi, rax
    rdi = t48;

    // 0x180ea6611: add rdi, rdx
    rdi = t49;

    // 0x180ea6614: sub rdi, rcx
    rdi = v9309;

    // 0x180ea6621: add rdx, rdi
    rdx = t50;

    // 0x180ea6624: mov rdi, qword ptr [r12 + 0x38]
    rdi = v8324;

    // 0x180ea6630: add rcx, rax
    rcx = v9207;

    // 0x180ea6633: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ea6643: mov rdi, rsi
    rdi = v9273;

    // 0x180ea664a: add rcx, rdx
    rcx = v9348;

    // 0x180ea664d: mov rax, qword ptr [r12 + 0x78]
    rax = v7863;

    // 0x180ea6662: mov rax, qword ptr [r12 + 0x80]
    rax = v7987;

    // 0x180ea666e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ea667a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ea6689: mov rax, qword ptr [r12 + 0xf8]
    rax = v8131;

    // 0x180ea6698: mov rax, qword ptr [r12 + 0x120]
    rax = v8192;

    // 0x180ea66a7: mov rax, qword ptr [r12 + 0x138]
    rax = v8273;

    // 0x180ea66b6: mov r13, qword ptr [r12 + 0x170]
    r13 = v8464;

    // 0x180ea66be: mov rax, qword ptr [r12 + 0x188]
    rax = v8689;

    // 0x180ea66cd: mov rax, qword ptr [r12 + 0x180]
    rax = v8670;

    // 0x180ea66fa: mov rdx, rcx
    rdx = v9517;

    // 0x180ea66fd: mov r10, rcx
    r10 = v9517;

    // 0x180ea6721: or r9, rax
    r9 = v9532;

    // 0x180ea6726: mov rax, r10
    rax = v9541;

    // 0x180ea674c: or r9, rax
    r9 = v9669;

    // 0x180ea674f: mov r10, r14
    r10 = v9219;

    // 0x180ea6766: add rax, r11
    rax = t51;

    // 0x180ea6769: sub rax, r9
    rax = t52;

    // 0x180ea676c: sub rax, r10
    rax = v9714;

    // 0x180ea6779: mov r14, r13
    r14 = v9487;

    // 0x180ea677c: xor r14, rdx
    r14 = v9730;

    // 0x180ea6783: mov rcx, r14
    rcx = v9741;

    // 0x180ea678a: mov r15, r14
    r15 = v9741;

    // 0x180ea679e: add r11, rax
    r11 = t53;

    // 0x180ea67b2: mov rsi, r13
    rsi = v9487;

    // 0x180ea67b5: xor rsi, rax
    rsi = v9791;

    // 0x180ea67bc: mov rcx, rsi
    rcx = v9802;

    // 0x180ea67c3: mov rdx, rsi
    rdx = v9802;

    // 0x180ea6832: mov r12, r13
    r12 = v9487;

    // 0x180ea6839: mov rdx, r13
    rdx = v9487;

    // 0x180ea683c: xor rdx, rsi
    rdx = v9949;

    // 0x180ea6843: mov rcx, rdx
    rcx = v9973;

    // 0x180ea684a: mov rax, rdx
    rax = v9973;

    // 0x180ea6883: mov rdx, r12
    rdx = v9951;

    // 0x180ea6886: xor rdx, rax
    rdx = v10050;

    // 0x180ea688d: mov rcx, rdx
    rcx = v10061;

    // 0x180ea6894: mov rsi, rdx
    rsi = v10061;

    // 0x180ea68b8: lea rax, [r10 + r9]
    rax = v9676;

    // 0x180ea68ca: imul rbx, r13
    rbx = v9908;

    // 0x180ea68f1: mov rdi, rdx
    rdi = v10180;

    // 0x180ea6906: mov rcx, r12
    rcx = v10197;

    // 0x180ea690c: mov rax, rcx
    rax = v10201;

    // 0x180ea690f: mov r10, rcx
    r10 = v10201;

    // 0x180ea6922: imul rax, rcx
    rax = v10213;

    // 0x180ea6937: mov r11, qword ptr [rbp - 0x18]
    r11 = v9150;

    // 0x180ea693b: mov rax, r11
    rax = v10266;

    // 0x180ea6972: imul rsi, r13
    rsi = v10288;

    // 0x180ea6976: mov rdx, r10
    rdx = v10211;

    // 0x180ea697f: imul rdx, rcx
    rdx = v10332;

    // 0x180ea69a4: imul rsi, r13
    rsi = v10382;

    // 0x180ea69ab: imul r10, rcx
    r10 = v10394;

    // 0x180ea6a06: imul rax, r13
    rax = v10485;

    // 0x180ea6a17: mov r8, qword ptr [rbp - 0x58]
    r8 = v9487;

    // 0x180ea6a30: mov rdx, rsi
    rdx = v10536;

    // 0x180ea6a3d: mov r14, qword ptr [rbp - 0x70]
    r14 = v9205;

    // 0x180ea6a45: mov rcx, rsi
    rcx = v10536;

    // 0x180ea6a59: add rbx, rcx
    rbx = v10602;

    // 0x180ea6a5c: sub rbx, rax
    rbx = v10617;

    // 0x180ea6a63: add rbx, rax
    rbx = v10573;

    // 0x180ea6a70: imul rax, qword ptr [rbp - 0x80]
    rax = t54;

    // 0x180ea6a7c: sub rax, r11
    rax = t55;

    // 0x180ea6a7f: sub rax, qword ptr [rbp - 0x30]
    rax = t56;

    // 0x180ea6a8d: add rcx, rax
    rcx = t57;

    // 0x180ea6a94: mov r9, rcx
    r9 = v10688;

    // 0x180ea6a97: mov r12, rdi
    r12 = v10182;

    // 0x180ea6aa4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9409;

    // 0x180ea6aa8: mov rdx, rdi
    rdx = v10698;

    // 0x180ea6aab: xor rdx, rax
    rdx = t58;

    // 0x180ea6aae: imul rdx, rax
    rdx = t59;

    // 0x180ea6ab2: mov rcx, rdx
    rcx = v10709;

    // 0x180ea6ab5: shr rcx, 0x3c
    rcx = t60;

    // 0x180ea6ab9: mov rsi, rdx
    rsi = v10709;

    // 0x180ea6abc: shr rsi, 0x20
    rsi = t61;

    // 0x180ea6ac0: shr rsi, cl
    rsi = t62;

    // 0x180ea6ac3: add r9, qword ptr [rbp - 0x38]
    r9 = v9887;

    // 0x180ea6ace: xor rsi, rdx
    rsi = t63;

    // 0x180ea6ad1: imul rsi, rax
    rsi = t64;

    // 0x180ea6adf: mov rdx, rdi
    rdx = v10698;

    // 0x180ea6ae2: mov r11, rdi
    r11 = v10698;

    // 0x180ea6ae5: xor rdx, rax
    rdx = t65;

    // 0x180ea6ae8: imul rdx, rax
    rdx = t66;

    // 0x180ea6aec: mov rcx, rdx
    rcx = v10781;

    // 0x180ea6aef: shr rcx, 0x3c
    rcx = t67;

    // 0x180ea6af3: mov rdi, rdx
    rdi = v10781;

    // 0x180ea6af6: shr rdi, 0x20
    rdi = t68;

    // 0x180ea6afa: shr rdi, cl
    rdi = t69;

    // 0x180ea6afd: xor rdi, rdx
    rdi = t70;

    // 0x180ea6b0a: mov r10, r11
    r10 = v10772;

    // 0x180ea6b0d: xor r10, r9
    r10 = t71;

    // 0x180ea6b10: imul r10, r9
    r10 = t72;

    // 0x180ea6b14: mov rcx, r10
    rcx = v10828;

    // 0x180ea6b17: shr rcx, 0x3c
    rcx = t73;

    // 0x180ea6b1b: mov rdx, r10
    rdx = v10828;

    // 0x180ea6b1e: shr rdx, 0x20
    rdx = t74;

    // 0x180ea6b22: shr rdx, cl
    rdx = t75;

    // 0x180ea6b25: imul rdi, rax
    rdi = t76;

    // 0x180ea6b29: xor rdx, r10
    rdx = t77;

    // 0x180ea6b2c: imul rdx, r9
    rdx = t78;

    // 0x180ea6b30: xor rdx, rsi
    rdx = t79;

    // 0x180ea6b3d: mov r9, r11
    r9 = v10772;

    // 0x180ea6b40: xor r9, rax
    r9 = t80;

    // 0x180ea6b43: imul r9, rax
    r9 = t81;

    // 0x180ea6b47: mov rcx, r9
    rcx = v10890;

    // 0x180ea6b4a: shr rcx, 0x3c
    rcx = t82;

    // 0x180ea6b4e: mov r10, r9
    r10 = v10890;

    // 0x180ea6b51: shr r10, 0x20
    r10 = t83;

    // 0x180ea6b55: shr r10, cl
    r10 = t84;

    // 0x180ea6b62: xor rcx, rdx
    rcx = t85;

    // 0x180ea6b65: xor r10, r9
    r10 = t86;

    // 0x180ea6b68: imul r10, rax
    r10 = t87;

    // 0x180ea6b6c: xor r10, rsi
    r10 = t88;

    // 0x180ea6b79: xor r9, r10
    r9 = t89;

    // 0x180ea6b7c: lea rax, [rbx + rbp]
    rax = v9127;

    // 0x180ea6b95: xor rdi, rsi
    rdi = t90;

    // 0x180ea6ba9: add rax, rdi
    rax = t91;

    // 0x180ea6bae: or r9, rcx
    r9 = t92;

    // 0x180ea6bb1: sete dl
    rdx = t93;

    // 0x180ea6bbe: mov r10, r11
    r10 = v10772;

    // 0x180ea6bc1: xor r10, r9
    r10 = t94;

    // 0x180ea6bc4: imul r10, r9
    r10 = t95;

    // 0x180ea6bc8: mov rcx, r10
    rcx = v11043;

    // 0x180ea6bcb: shr rcx, 0x3c
    rcx = t96;

    // 0x180ea6bcf: mov r11, r10
    r11 = v11043;

    // 0x180ea6bd2: shr r11, 0x20
    r11 = t97;

    // 0x180ea6bd6: shr r11, cl
    r11 = t98;

    // 0x180ea6bd9: xor r11, r10
    r11 = t99;

    // 0x180ea6bdc: imul r11, r9
    r11 = t100;

    // 0x180ea6be0: xor r11, rsi
    r11 = t101;

    // 0x180ea6bf5: sete cl
    rcx = t102;

    // 0x180ea6bf8: and ecx, edx
    rcx = t103;

    // 0x180ea6bfa: mov rdi, rcx
    rdi = v11105;

    // 0x180ea6c0e: mov rsi, r8
    rsi = v10534;

    // 0x180ea6c11: xor rsi, rdx
    rsi = v11125;

    // 0x180ea6c18: mov rcx, rsi
    rcx = v11136;

    // 0x180ea6c1f: mov r8, rsi
    r8 = v11136;

    // 0x180ea6c3a: imul rax, rdi
    rax = t104;

    // 0x180ea6c3e: mov r11, qword ptr [rbp - 0x20]
    r11 = v9163;

    // 0x180ea6c45: mov rcx, r14
    rcx = v10571;

    // 0x180ea6c5b: sub rdx, rax
    rdx = t105;

    // 0x180ea6c62: add rdx, rax
    rdx = v11194;

    // 0x180ea6c65: mov rax, r8
    rax = v11176;

    // 0x180ea6c68: sub rax, rdx
    rax = t106;

    // 0x180ea6c75: add r14, rax
    r14 = t107;

    // 0x180ea6c8d: mov r10, qword ptr [rbp - 0x28]
    r10 = v9275;

    // 0x180ea6c91: mov rdi, r10
    rdi = v11288;

    // 0x180ea6c94: xor rdi, rax
    rdi = t108;

    // 0x180ea6c97: imul rdi, rax
    rdi = t109;

    // 0x180ea6c9b: mov rcx, rdi
    rcx = v11299;

    // 0x180ea6c9e: shr rcx, 0x3c
    rcx = t110;

    // 0x180ea6ca2: mov rsi, rdi
    rsi = v11299;

    // 0x180ea6ca5: shr rsi, 0x20
    rsi = t111;

    // 0x180ea6ca9: shr rsi, cl
    rsi = t112;

    // 0x180ea6cac: add r14, rdx
    r14 = v11236;

    // 0x180ea6caf: xor rsi, rdi
    rsi = t113;

    // 0x180ea6cb2: imul rsi, rax
    rsi = t114;

    // 0x180ea6cc0: mov rdi, r10
    rdi = v11288;

    // 0x180ea6cc3: xor rdi, rdx
    rdi = t115;

    // 0x180ea6cc6: imul rdi, rdx
    rdi = t116;

    // 0x180ea6cca: mov rcx, rdi
    rcx = v11358;

    // 0x180ea6ccd: shr rcx, 0x3c
    rcx = t117;

    // 0x180ea6cd1: mov rax, rdi
    rax = v11358;

    // 0x180ea6cd4: shr rax, 0x20
    rax = t118;

    // 0x180ea6cd8: shr rax, cl
    rax = t119;

    // 0x180ea6cdb: xor rax, rdi
    rax = t120;

    // 0x180ea6cde: imul rax, rdx
    rax = t121;

    // 0x180ea6ce2: xor rsi, rax
    rsi = t122;

    // 0x180ea6cef: xor rcx, rsi
    rcx = t123;

    // 0x180ea6cf2: mov r8, rcx
    r8 = v11407;

    // 0x180ea6d06: mov rdi, r10
    rdi = v11288;

    // 0x180ea6d09: xor rdi, rsi
    rdi = t124;

    // 0x180ea6d0c: imul rdi, rsi
    rdi = t125;

    // 0x180ea6d10: mov rcx, rdi
    rcx = v11438;

    // 0x180ea6d13: shr rcx, 0x3c
    rcx = t126;

    // 0x180ea6d17: mov rdx, rdi
    rdx = v11438;

    // 0x180ea6d1a: shr rdx, 0x20
    rdx = t127;

    // 0x180ea6d1e: shr rdx, cl
    rdx = t128;

    // 0x180ea6d21: xor rdx, rdi
    rdx = t129;

    // 0x180ea6d24: imul rdx, rsi
    rdx = t130;

    // 0x180ea6d28: xor rdx, rax
    rdx = t131;

    // 0x180ea6d35: mov rdi, r10
    rdi = v11288;

    // 0x180ea6d38: xor rdi, rsi
    rdi = t132;

    // 0x180ea6d3b: imul rdi, rsi
    rdi = t133;

    // 0x180ea6d3f: mov rcx, rdi
    rcx = v11496;

    // 0x180ea6d42: shr rcx, 0x3c
    rcx = t134;

    // 0x180ea6d46: mov r9, rdi
    r9 = v11496;

    // 0x180ea6d49: shr r9, 0x20
    r9 = t135;

    // 0x180ea6d4d: shr r9, cl
    r9 = t136;

    // 0x180ea6d5a: xor rcx, rdx
    rcx = t137;

    // 0x180ea6d5d: mov rdx, rcx
    rdx = v11527;

    // 0x180ea6d67: xor r9, rdi
    r9 = t138;

    // 0x180ea6d6a: imul r9, rsi
    r9 = t139;

    // 0x180ea6d6e: xor r9, rax
    r9 = t140;

    // 0x180ea6d7b: xor rcx, r9
    rcx = t141;

    // 0x180ea6d7e: mov rsi, rcx
    rsi = v11567;

    // 0x180ea6d8b: mov r9, r12
    r9 = v10694;

    // 0x180ea6da2: sub r11, r14
    r11 = t142;

    // 0x180ea6db0: mov rcx, rdx
    rcx = v11534;

    // 0x180ea6db3: or rcx, r8
    rcx = t143;

    // 0x180ea6db9: or rcx, rsi
    rcx = t144;

    // 0x180ea6dbc: sete r8b
    r8 = t145;

    // 0x180ea6dca: mov rdi, r10
    rdi = v11288;

    // 0x180ea6dcd: xor rdi, rdx
    rdi = t146;

    // 0x180ea6dd0: imul rdi, rdx
    rdi = t147;

    // 0x180ea6dd4: mov rcx, rdi
    rcx = v11672;

    // 0x180ea6dd7: shr rcx, 0x3c
    rcx = t148;

    // 0x180ea6ddb: mov rsi, rdi
    rsi = v11672;

    // 0x180ea6dde: shr rsi, 0x20
    rsi = t149;

    // 0x180ea6de2: shr rsi, cl
    rsi = t150;

    // 0x180ea6de5: xor rsi, rdi
    rsi = t151;

    // 0x180ea6de8: imul rsi, rdx
    rsi = t152;

    // 0x180ea6dec: xor rsi, rax
    rsi = t153;

    // 0x180ea6df6: mov rax, rsi
    rax = v11712;

    // 0x180ea6df9: sub rax, r14
    rax = t154;

    // 0x180ea6e03: sub rax, r11
    rax = v11732;

    // 0x180ea6e10: add r13, rax
    r13 = t155;

    // 0x180ea6e1d: mov r12, qword ptr [rbp - 0x40]
    r12 = v9517;

    // 0x180ea6e21: mov rsi, r12
    rsi = v11771;

    // 0x180ea6e24: xor rsi, r10
    rsi = v11769;

    // 0x180ea6e2b: mov rcx, rsi
    rcx = v11782;

    // 0x180ea6e32: mov rdx, rsi
    rdx = v11782;

    // 0x180ea6e46: mov rax, r12
    rax = v11771;

    // 0x180ea6e49: xor rax, rdi
    rax = v11811;

    // 0x180ea6e50: mov rcx, rax
    rcx = v11822;

    // 0x180ea6e57: mov r15, rax
    r15 = v11822;

    // 0x180ea6e89: mov rsi, r12
    rsi = v11771;

    // 0x180ea6e8c: xor rsi, rax
    rsi = v11889;

    // 0x180ea6e93: mov rcx, rsi
    rcx = v11900;

    // 0x180ea6e9a: mov r10, rsi
    r10 = v11900;

    // 0x180ea6ec6: mov rax, qword ptr [rbp - 0x20]
    rax = v9163;

    // 0x180ea6ecd: mov r8, qword ptr [rbp - 0x50]
    r8 = v9273;

    // 0x180ea6ed8: add rsi, r14
    rsi = v11328;

    // 0x180ea6ee5: sub r9, rsi
    r9 = t156;

    // 0x180ea6f05: mov rax, r12
    rax = v11771;

    // 0x180ea6f08: xor rax, r10
    rax = v12037;

    // 0x180ea6f0f: mov rcx, rax
    rcx = v12048;

    // 0x180ea6f16: mov r15, rax
    r15 = v12048;

    // 0x180ea6f20: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10402;

    // 0x180ea6f24: mov r12, qword ptr [rbp - 0x48]
    r12 = v10447;

    // 0x180ea6f28: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10493;

    // 0x180ea6f33: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10738;

    // 0x180ea6f3a: mov r14, qword ptr [rbp - 0x98]
    r14 = v10957;

    // 0x180ea6f77: mov r15, qword ptr [rbp - 0x40]
    r15 = v9517;

    // 0x180ea6f7b: mov rdi, r15
    rdi = v12164;

    // 0x180ea6f7e: xor rdi, rax
    rdi = v12162;

    // 0x180ea6f85: mov rcx, rdi
    rcx = v12175;

    // 0x180ea6f8c: mov rbx, rdi
    rbx = v12175;

    // 0x180ea6fa0: sub rbx, qword ptr [rbp - 0x90]
    rbx = t157;

    // 0x180ea6fa7: sub rbx, r11
    rbx = v12222;

    // 0x180ea6faa: sub rbx, r13
    rbx = v12230;

    // 0x180ea6fad: sub rbx, r9
    rbx = v12238;

    // 0x180ea6fba: add rax, rbx
    rax = t158;

    // 0x180ea6fbd: add rsi, qword ptr [rbp - 0x78]
    rsi = t159;

    // 0x180ea6fc1: add rsi, r9
    rsi = v12264;

    // 0x180ea6fce: add rdx, rsi
    rdx = t160;

    // 0x180ea6fd9: add rdx, rax
    rdx = v12282;

    // 0x180ea6fe0: or r14, qword ptr [rbp - 0x18]
    r14 = v12011;

    // 0x180ea6fe4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10184;

    // 0x180ea6ff8: mov rdx, r15
    rdx = v12164;

    // 0x180ea7003: mov r9, r11
    r9 = v12331;

    // 0x180ea7028: mov rax, qword ptr [rbp - 0xf0]
    rax = v9554;

    // 0x180ea703f: or rcx, r9
    rcx = v12461;

    // 0x180ea7044: mov r9, r11
    r9 = v12331;

    // 0x180ea7093: mov rax, qword ptr [rbp - 0x110]
    rax = v9335;

    // 0x180ea709a: sub rcx, rax
    rcx = t161;

    // 0x180ea709d: add rcx, rdx
    rcx = v12594;

    // 0x180ea70a4: add rcx, rax
    rcx = v12592;

    // 0x180ea70b1: mov r12, qword ptr [rbp - 0x20]
    r12 = v9163;

    // 0x180ea70c2: mov rax, qword ptr [rbp - 0x118]
    rax = v9394;

    // 0x180ea70c9: imul rsi, rax
    rsi = t162;

    // 0x180ea70da: add rsi, r8
    rsi = t163;

    // 0x180ea70dd: mov r13, qword ptr [rbp - 0xc0]
    r13 = v11204;

    // 0x180ea70e8: add rdx, rsi
    rdx = v12626;

    // 0x180ea70eb: add rax, r8
    rax = t164;

    // 0x180ea70ee: sub rax, rsi
    rax = v12673;

    // 0x180ea70f1: add r8, qword ptr [rbp - 0x58]
    r8 = v12643;

    // 0x180ea70f5: sub r8, rsi
    r8 = v12689;

    // 0x180ea7105: mov r10, qword ptr [rbp - 0x38]
    r10 = v11264;

    // 0x180ea710d: sub rax, rdi
    rax = v12681;

    // 0x180ea7110: sub r8, rdi
    r8 = v12697;

    // 0x180ea7113: add rdi, rdx
    rdi = v12665;

    // 0x180ea7116: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11956;

    // 0x180ea711a: mov r15, qword ptr [rbp - 0x30]
    r15 = v11619;

    // 0x180ea711e: or rdx, r15
    rdx = v12747;

    // 0x180ea7125: sub r8, rax
    r8 = v12729;

    // 0x180ea7128: add rdi, rax
    rdi = v12737;

    // 0x180ea713c: add rsi, r8
    rsi = v12778;

    // 0x180ea7149: mov r9, qword ptr [rbp - 0x68]
    r9 = v9409;

    // 0x180ea714d: imul r8, r9
    r8 = t165;

    // 0x180ea7151: sub r8, r11
    r8 = v12802;

    // 0x180ea7158: add r8, r11
    r8 = v12331;

    // 0x180ea7165: imul rdi, r9
    rdi = t166;

    // 0x180ea7169: sub r9, r8
    r9 = v12800;

    // 0x180ea7170: sub rdi, r8
    rdi = v12828;

    // 0x180ea7173: mov r11, qword ptr [rbp - 0x40]
    r11 = v9517;

    // 0x180ea7177: sub r11, r8
    r11 = v12852;

    // 0x180ea717a: add r8, r9
    r8 = v12840;

    // 0x180ea717d: sub rdi, r9
    rdi = v12844;

    // 0x180ea7180: sub r11, r9
    r11 = v12854;

    // 0x180ea7187: add r8, rdi
    r8 = v12886;

    // 0x180ea718a: sub r11, rdi
    r11 = v12878;

    // 0x180ea7191: add r11, r8
    r11 = v12890;

    // 0x180ea7194: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11567;

    // 0x180ea719b: or rdi, qword ptr [rbp - 0xa8]
    rdi = t167;

    // 0x180ea71ac: or rdi, qword ptr [rbp - 0xb0]
    rdi = t168;

    // 0x180ea71b3: mov r12, qword ptr [rbp - 0x108]
    r12 = v9100;

    // 0x180ea71ba: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12305;

    // 0x180ea71d4: setne cl
    rcx = t169;

    // 0x180ea71e1: imul rsi, qword ptr [rbp - 0x80]
    rsi = t170;

    // 0x180ea71e6: or cl, al
    rcx = t171;

    // 0x180ea71e8: and cl, bl
    rcx = t172;

    // 0x180ea71ea: movzx ecx, cl
    rcx = t173;

    // 0x180ea71ed: or rcx, r14
    rcx = v13019;

    // 0x180ea71f0: imul rsi, rcx
    rsi = t174;

    // 0x180ea71f4: add rsi, qword ptr [rbp - 0xe0]
    rsi = t175;

    // 0x180ea720d: imul rsi, rcx
    rsi = t176;

    // 0x180ea721b: add rcx, rsi
    rcx = t177;

    // 0x180ea721e: imul rcx, qword ptr [rbp - 0x140]
    rcx = t178;

    // 0x180ea723c: mov rax, qword ptr [rbp - 0x148]
    rax = v9448;

    // 0x180ea7247: mov rcx, r10
    rcx = v12715;

    // 0x180ea724a: or rcx, r13
    rcx = v12659;

    // 0x180ea724d: mov r8, rcx
    r8 = v13094;

    // 0x180ea725e: mov rsi, r8
    rsi = v13103;

    // 0x180ea7265: add rsi, r11
    rsi = v13088;

    // 0x180ea727a: add rdi, r8
    rdi = v13123;

    // 0x180ea727d: mov rbx, r15
    rbx = v12747;

    // 0x180ea7284: add rsi, rdi
    rsi = v13143;

    // 0x180ea7287: sub r8, rdi
    r8 = v13123;

    // 0x180ea729c: add rdi, r8
    rdi = v13155;

    // 0x180ea729f: add rax, r8
    rax = v13155;

    // 0x180ea72a2: mov r15, qword ptr [rbp - 0x28]
    r15 = v11956;

    // 0x180ea72aa: add rsi, rdi
    rsi = v13191;

    // 0x180ea72ad: sub rax, rdi
    rax = v13181;

    // 0x180ea72b0: mov r10, r14
    r10 = v12324;

    // 0x180ea72b7: add rax, rsi
    rax = v13195;

    // 0x180ea72d0: mov rax, qword ptr [rbp - 0x150]
    rax = v9461;

    // 0x180ea72db: or rcx, rbx
    rcx = v13141;

    // 0x180ea72f4: add rsi, r8
    rsi = v13242;

    // 0x180ea730d: add rdi, rcx
    rdi = v13279;

    // 0x180ea7310: mov r14, qword ptr [rbp - 0x58]
    r14 = v9487;

    // 0x180ea7314: add rax, r14
    rax = v13283;

    // 0x180ea7317: add rax, rcx
    rax = v13297;

    // 0x180ea731e: add rsi, rdi
    rsi = v13265;

    // 0x180ea7321: sub rax, rdi
    rax = v13305;

    // 0x180ea7328: add rax, rsi
    rax = v13317;

    // 0x180ea7333: mov rax, qword ptr [rbp - 0x20]
    rax = v9163;

    // 0x180ea733f: mov rax, qword ptr [rbp - 0x160]
    rax = v9474;

    // 0x180ea7346: mov rsi, rax
    rsi = v13375;

    // 0x180ea7349: and rsi, 0xffffffffffffff00
    rsi = t179;

    // 0x180ea7353: or rdi, rsi
    rdi = t180;

    // 0x180ea7360: mov r11, r14
    r11 = v13295;

    // 0x180ea7363: xor r11, r9
    r11 = v13395;

    // 0x180ea736a: mov rcx, r11
    rcx = v13406;

    // 0x180ea7371: mov rbx, r11
    rbx = v13406;

    // 0x180ea7385: imul r8, rdi
    r8 = t181;

    // 0x180ea7390: mov rdi, r14
    rdi = v13295;

    // 0x180ea739d: xor rdi, r11
    rdi = v13454;

    // 0x180ea73a4: mov rcx, rdi
    rcx = v13463;

    // 0x180ea73ab: mov rbx, rdi
    rbx = v13463;

    // 0x180ea73b2: shr rbx, cl
    rbx = v13478;

    // 0x180ea73ca: or rcx, rsi
    rcx = t182;

    // 0x180ea73d7: imul rsi, rcx
    rsi = t183;

    // 0x180ea73db: sub r8, rax
    r8 = t184;

    // 0x180ea73de: mov r11, r13
    r11 = v12659;

    // 0x180ea73e5: add rax, r8
    rax = v13375;

    // 0x180ea73e8: sub rsi, rax
    rsi = t185;

    // 0x180ea73eb: mov r9, qword ptr [rbp - 0x38]
    r9 = v11264;

    // 0x180ea73f3: add rax, rsi
    rax = v13554;

    // 0x180ea73f6: add rsi, r8
    rsi = v13550;

    // 0x180ea73f9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12011;

    // 0x180ea73fd: or rdx, rbx
    rdx = v13592;

    // 0x180ea7400: mov r13, qword ptr [rbp - 0x48]
    r13 = v12155;

    // 0x180ea7404: or rdx, r13
    rdx = v13601;

    // 0x180ea740e: add rsi, rax
    rsi = v13576;

    // 0x180ea7423: mov rcx, r14
    rcx = v13295;

    // 0x180ea742a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9517;

    // 0x180ea742e: sub rcx, rdi
    rcx = v13643;

    // 0x180ea7431: mov rsi, r11
    rsi = v13548;

    // 0x180ea7434: mov r14, r11
    r14 = v13548;

    // 0x180ea743b: add rdi, rsi
    rdi = v13663;

    // 0x180ea743e: mov rax, qword ptr [rbp - 0x138]
    rax = v10307;

    // 0x180ea7445: sub rax, rdi
    rax = v13675;

    // 0x180ea744c: sub rdx, rdi
    rdx = v13645;

    // 0x180ea744f: mov r8, qword ptr [rbp - 0x128]
    r8 = v10536;

    // 0x180ea7456: sub r8, rdi
    r8 = v13697;

    // 0x180ea7459: add rdi, rax
    rdi = v13685;

    // 0x180ea745c: sub rdx, rax
    rdx = v13689;

    // 0x180ea745f: sub r8, rax
    r8 = v13699;

    // 0x180ea7462: add rax, rsi
    rax = v13663;

    // 0x180ea7465: sub rcx, rax
    rcx = v13651;

    // 0x180ea7468: mov r11, qword ptr [rbp - 0x30]
    r11 = v11619;

    // 0x180ea7470: add rdi, rdx
    rdi = v13749;

    // 0x180ea7473: mov rax, r8
    rax = v13723;

    // 0x180ea7476: sub rax, rdx
    rax = v13761;

    // 0x180ea7479: sub rcx, rdx
    rcx = v13739;

    // 0x180ea7480: add rdi, rax
    rdi = v13779;

    // 0x180ea7483: sub rcx, rax
    rcx = v13771;

    // 0x180ea748a: add rcx, rdi
    rcx = v13783;

    // 0x180ea748d: mov rax, qword ptr [rbp - 0x20]
    rax = v9163;

    // 0x180ea7494: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10694;

    // 0x180ea749d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9273;

    // 0x180ea74a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9205;

    // 0x180ea74b2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10037;

    // 0x180ea74d4: mov rax, rdi
    rax = v13900;

    // 0x180ea74e4: add rdx, rsi
    rdx = v13909;

    // 0x180ea74f1: add rax, rsi
    rax = v13930;

    // 0x180ea74fe: adc rsi, rdx
    rsi = v13940;

    // 0x180ea7509: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9502;

    // 0x180ea7514: mov rcx, qword ptr [rbp - 0x170]
    rcx = v9489;

    // 0x180ea7522: add rdx, rcx
    rdx = v13969;

    // 0x180ea7525: add rdx, rsi
    rdx = v13963;

    // 0x180ea7546: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9137;

    // 0x180ea754a: add rcx, rdi
    rcx = v14022;

    // 0x180ea7565: sub rcx, rax
    rcx = v14024;

    // 0x180ea7575: add rcx, qword ptr [rbp - 0xe8]
    rcx = t186;

    // 0x180ea7580: sub rcx, rdx
    rcx = v14072;

    // 0x180ea758d: add rsi, rcx
    rsi = t187;

    // 0x180ea759e: add rax, rcx
    rax = v14104;

    // 0x180ea75a1: add rax, rdx
    rax = v14080;

    // 0x180ea75ae: add rcx, rax
    rcx = v14124;

    // 0x180ea75b5: add rcx, rsi
    rcx = v14126;

    // 0x180ea75d8: add rcx, rax
    rcx = v14163;

    // 0x180ea75fb: add rcx, rax
    rcx = v14190;

    // 0x180ea7610: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10988;

    // 0x180ea7617: sub rax, rcx
    rax = t188;

    // 0x180ea761a: add rcx, rdi
    rcx = t189;

    // 0x180ea761d: mov rdx, rcx
    rdx = v14223;

    // 0x180ea762a: add rcx, rdx
    rcx = t190;

    // 0x180ea7631: add rcx, rax
    rcx = v14235;

    // 0x180ea7646: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11105;

    // 0x180ea764d: imul rax, rcx
    rax = t191;

    // 0x180ea765b: imul rdx, rcx
    rdx = t192;

    // 0x180ea7669: add rcx, rdx
    rcx = t193;

    // 0x180ea7670: sub rdx, rcx
    rdx = v14276;

    // 0x180ea767d: add rsi, rdx
    rsi = t194;

    // 0x180ea7684: sub rdx, rsi
    rdx = v14294;

    // 0x180ea7691: add r8, rdx
    r8 = t195;

    // 0x180ea7698: sub rdx, r8
    rdx = v14316;

    // 0x180ea76a5: add rdi, rdx
    rdi = t196;

    // 0x180ea76ac: sub rdx, rdi
    rdx = v14338;

    // 0x180ea76b9: add r9, rdx
    r9 = t197;

    // 0x180ea76c0: sub rdx, r9
    rdx = v14360;

    // 0x180ea76cd: add r11, rdx
    r11 = t198;

    // 0x180ea76d4: add rax, qword ptr [rbp - 0x88]
    rax = t199;

    // 0x180ea76db: add rax, rcx
    rax = v14404;

    // 0x180ea76de: add rax, rsi
    rax = v14412;

    // 0x180ea76e1: add rax, r8
    rax = v14420;

    // 0x180ea76e4: add rax, rdi
    rax = v14428;

    // 0x180ea76e7: add rax, r9
    rax = v14436;

    // 0x180ea76ea: add rax, r11
    rax = v14444;

    // 0x180ea76f7: add rcx, rax
    rcx = t200;

    // 0x180ea76fa: add rcx, qword ptr [rbp - 0x10]
    rcx = t201;

    // 0x180ea7705: pop rbp
    rbp = v9110;

    // 0x1804064b0: mov rsp, r12
    rsp = v12947;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12614;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12790;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12910;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13032;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8047;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13067;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13217;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13337;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13622;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13803;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180032bb5: mov rsi, rcx
    rsi = v14518;

    // 0x180032bc2: mov r10, rcx
    r10 = v14518;

    // 0x180032bc9: mov r8, r10
    r8 = v14680;

    // 0x180032bd0: mov rcx, r10
    rcx = v14680;

    // 0x180032bd7: mov rax, r8
    rax = v14686;

    // 0x180032be7: mov rdi, rdx
    rdi = v14520;

    // 0x180032c6e: mov rcx, rsi
    rcx = v14674;

    // 0x180032bb5: mov rsi, rcx
    rsi = v14836;

    // 0x180032bc2: mov r10, rcx
    r10 = v14836;

    // 0x180032bc9: mov r8, r10
    r8 = v14948;

    // 0x180032bd0: mov rcx, r10
    rcx = v14948;

    // 0x180032bd7: mov rax, r8
    rax = v14954;

    // 0x180032be7: mov rdi, rdx
    rdi = v14834;

    // 0x180032c6e: mov rcx, rsi
    rcx = v14942;

    // 0x180032bb5: mov rsi, rcx
    rsi = v15104;

    // 0x180032bc2: mov r10, rcx
    r10 = v15104;

    // 0x180032bc9: mov r8, r10
    r8 = v15216;

    // 0x180032bd0: mov rcx, r10
    rcx = v15216;

    // 0x180032bd7: mov rax, r8
    rax = v15222;

    // 0x180032be7: mov rdi, rdx
    rdi = v15102;

    // 0x180032c6e: mov rcx, rsi
    rcx = v15210;

    // 0x180032bb5: mov rsi, rcx
    rsi = v15372;

    // 0x180032bc2: mov r10, rcx
    r10 = v15372;

    // 0x180032bc9: mov r8, r10
    r8 = v15484;

    // 0x180032bd0: mov rcx, r10
    rcx = v15484;

    // 0x180032bd7: mov rax, r8
    rax = v15490;

    // 0x180032be7: mov rdi, rdx
    rdi = v15370;

    // 0x180032c6e: mov rcx, rsi
    rcx = v15478;

    // 0x180032bb5: mov rsi, rcx
    rsi = v15640;

    // 0x180032bc2: mov r10, rcx
    r10 = v15640;

    // 0x180032bc9: mov r8, r10
    r8 = v15752;

    // 0x180032bd0: mov rcx, r10
    rcx = v15752;

    // 0x180032bd7: mov rax, r8
    rax = v15758;

    // 0x180032be7: mov rdi, rdx
    rdi = v15638;

    // 0x180032c6e: mov rcx, rsi
    rcx = v15746;

    // 0x180032bb5: mov rsi, rcx
    rsi = v15908;

    // 0x180032bc2: mov r10, rcx
    r10 = v15908;

    // 0x180032bc9: mov r8, r10
    r8 = v16020;

    // 0x180032bd0: mov rcx, r10
    rcx = v16020;

    // 0x180032bd7: mov rax, r8
    rax = v16026;

    // 0x180032be7: mov rdi, rdx
    rdi = v15906;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16014;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16176;

    // 0x180032bc2: mov r10, rcx
    r10 = v16176;

    // 0x180032bc9: mov r8, r10
    r8 = v16288;

    // 0x180032bd0: mov rcx, r10
    rcx = v16288;

    // 0x180032bd7: mov rax, r8
    rax = v16294;

    // 0x180032be7: mov rdi, rdx
    rdi = v16174;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16282;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16444;

    // 0x180032bc2: mov r10, rcx
    r10 = v16444;

    // 0x180032bc9: mov r8, r10
    r8 = v16556;

    // 0x180032bd0: mov rcx, r10
    rcx = v16556;

    // 0x180032bd7: mov rax, r8
    rax = v16562;

    // 0x180032be7: mov rdi, rdx
    rdi = v16442;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16550;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16712;

    // 0x180032bc2: mov r10, rcx
    r10 = v16712;

    // 0x180032bc9: mov r8, r10
    r8 = v16824;

    // 0x180032bd0: mov rcx, r10
    rcx = v16824;

    // 0x180032bd7: mov rax, r8
    rax = v16830;

    // 0x180032be7: mov rdi, rdx
    rdi = v16710;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16818;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16980;

    // 0x180032bc2: mov r10, rcx
    r10 = v16980;

    // 0x180032bc9: mov r8, r10
    r8 = v17092;

    // 0x180032bd0: mov rcx, r10
    rcx = v17092;

    // 0x180032bd7: mov rax, r8
    rax = v17098;

    // 0x180032be7: mov rdi, rdx
    rdi = v16978;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17086;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17248;

    // 0x180032bc2: mov r10, rcx
    r10 = v17248;

    // 0x180032bc9: mov r8, r10
    r8 = v17360;

    // 0x180032bd0: mov rcx, r10
    rcx = v17360;

    // 0x180032bd7: mov rax, r8
    rax = v17366;

    // 0x180032be7: mov rdi, rdx
    rdi = v17246;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17354;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17516;

    // 0x180032bc2: mov r10, rcx
    r10 = v17516;

    // 0x180032bc9: mov r8, r10
    r8 = v17628;

    // 0x180032bd0: mov rcx, r10
    rcx = v17628;

    // 0x180032bd7: mov rax, r8
    rax = v17634;

    // 0x180032be7: mov rdi, rdx
    rdi = v17514;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17622;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17784;

    // 0x180032bc2: mov r10, rcx
    r10 = v17784;

    // 0x180032bc9: mov r8, r10
    r8 = v17896;

    // 0x180032bd0: mov rcx, r10
    rcx = v17896;

    // 0x180032bd7: mov rax, r8
    rax = v17902;

    // 0x180032be7: mov rdi, rdx
    rdi = v17782;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17890;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18052;

    // 0x180032bc2: mov r10, rcx
    r10 = v18052;

    // 0x180032bc9: mov r8, r10
    r8 = v18164;

    // 0x180032bd0: mov rcx, r10
    rcx = v18164;

    // 0x180032bd7: mov rax, r8
    rax = v18170;

    // 0x180032be7: mov rdi, rdx
    rdi = v18050;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18158;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18320;

    // 0x180032bc2: mov r10, rcx
    r10 = v18320;

    // 0x180032bc9: mov r8, r10
    r8 = v18432;

    // 0x180032bd0: mov rcx, r10
    rcx = v18432;

    // 0x180032bd7: mov rax, r8
    rax = v18438;

    // 0x180032be7: mov rdi, rdx
    rdi = v18318;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18426;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18588;

    // 0x180032bc2: mov r10, rcx
    r10 = v18588;

    // 0x180032bc9: mov r8, r10
    r8 = v18700;

    // 0x180032bd0: mov rcx, r10
    rcx = v18700;

    // 0x180032bd7: mov rax, r8
    rax = v18706;

    // 0x180032be7: mov rdi, rdx
    rdi = v18586;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18694;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18856;

    // 0x180032bc2: mov r10, rcx
    r10 = v18856;

    // 0x180032bc9: mov r8, r10
    r8 = v18968;

    // 0x180032bd0: mov rcx, r10
    rcx = v18968;

    // 0x180032bd7: mov rax, r8
    rax = v18974;

    // 0x180032be7: mov rdi, rdx
    rdi = v18854;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18962;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19124;

    // 0x180032bc2: mov r10, rcx
    r10 = v19124;

    // 0x180032bc9: mov r8, r10
    r8 = v19236;

    // 0x180032bd0: mov rcx, r10
    rcx = v19236;

    // 0x180032bd7: mov rax, r8
    rax = v19242;

    // 0x180032be7: mov rdi, rdx
    rdi = v19122;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19230;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19392;

    // 0x180032bc2: mov r10, rcx
    r10 = v19392;

    // 0x180032bc9: mov r8, r10
    r8 = v19504;

    // 0x180032bd0: mov rcx, r10
    rcx = v19504;

    // 0x180032bd7: mov rax, r8
    rax = v19510;

    // 0x180032be7: mov rdi, rdx
    rdi = v19390;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19498;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19660;

    // 0x180032bc2: mov r10, rcx
    r10 = v19660;

    // 0x180032bc9: mov r8, r10
    r8 = v19772;

    // 0x180032bd0: mov rcx, r10
    rcx = v19772;

    // 0x180032bd7: mov rax, r8
    rax = v19778;

    // 0x180032be7: mov rdi, rdx
    rdi = v19658;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19766;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19928;

    // 0x180032bc2: mov r10, rcx
    r10 = v19928;

    // 0x180032bc9: mov r8, r10
    r8 = v20040;

    // 0x180032bd0: mov rcx, r10
    rcx = v20040;

    // 0x180032bd7: mov rax, r8
    rax = v20046;

    // 0x180032be7: mov rdi, rdx
    rdi = v19926;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20034;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20196;

    // 0x180032bc2: mov r10, rcx
    r10 = v20196;

    // 0x180032bc9: mov r8, r10
    r8 = v20308;

    // 0x180032bd0: mov rcx, r10
    rcx = v20308;

    // 0x180032bd7: mov rax, r8
    rax = v20314;

    // 0x180032be7: mov rdi, rdx
    rdi = v20194;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20302;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20464;

    // 0x180032bc2: mov r10, rcx
    r10 = v20464;

    // 0x180032bc9: mov r8, r10
    r8 = v20576;

    // 0x180032bd0: mov rcx, r10
    rcx = v20576;

    // 0x180032bd7: mov rax, r8
    rax = v20582;

    // 0x180032be7: mov rdi, rdx
    rdi = v20462;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20570;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20732;

    // 0x180032bc2: mov r10, rcx
    r10 = v20732;

    // 0x180032bc9: mov r8, r10
    r8 = v20844;

    // 0x180032bd0: mov rcx, r10
    rcx = v20844;

    // 0x180032bd7: mov rax, r8
    rax = v20850;

    // 0x180032be7: mov rdi, rdx
    rdi = v20730;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20838;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21000;

    // 0x180032bc2: mov r10, rcx
    r10 = v21000;

    // 0x180032bc9: mov r8, r10
    r8 = v21112;

    // 0x180032bd0: mov rcx, r10
    rcx = v21112;

    // 0x180032bd7: mov rax, r8
    rax = v21118;

    // 0x180032be7: mov rdi, rdx
    rdi = v20998;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21106;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21268;

    // 0x180032bc2: mov r10, rcx
    r10 = v21268;

    // 0x180032bc9: mov r8, r10
    r8 = v21380;

    // 0x180032bd0: mov rcx, r10
    rcx = v21380;

    // 0x180032bd7: mov rax, r8
    rax = v21386;

    // 0x180032be7: mov rdi, rdx
    rdi = v21266;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21374;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21536;

    // 0x180032bc2: mov r10, rcx
    r10 = v21536;

    // 0x180032bc9: mov r8, r10
    r8 = v21648;

    // 0x180032bd0: mov rcx, r10
    rcx = v21648;

    // 0x180032bd7: mov rax, r8
    rax = v21654;

    // 0x180032be7: mov rdi, rdx
    rdi = v21534;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21642;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21804;

    // 0x180032bc2: mov r10, rcx
    r10 = v21804;

    // 0x180032bc9: mov r8, r10
    r8 = v21916;

    // 0x180032bd0: mov rcx, r10
    rcx = v21916;

    // 0x180032bd7: mov rax, r8
    rax = v21922;

    // 0x180032be7: mov rdi, rdx
    rdi = v21802;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21910;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22072;

    // 0x180032bc2: mov r10, rcx
    r10 = v22072;

    // 0x180032bc9: mov r8, r10
    r8 = v22184;

    // 0x180032bd0: mov rcx, r10
    rcx = v22184;

    // 0x180032bd7: mov rax, r8
    rax = v22190;

    // 0x180032be7: mov rdi, rdx
    rdi = v22070;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22178;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22340;

    // 0x180032bc2: mov r10, rcx
    r10 = v22340;

    // 0x180032bc9: mov r8, r10
    r8 = v22452;

    // 0x180032bd0: mov rcx, r10
    rcx = v22452;

    // 0x180032bd7: mov rax, r8
    rax = v22458;

    // 0x180032be7: mov rdi, rdx
    rdi = v22338;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22446;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22608;

    // 0x180032bc2: mov r10, rcx
    r10 = v22608;

    // 0x180032bc9: mov r8, r10
    r8 = v22720;

    // 0x180032bd0: mov rcx, r10
    rcx = v22720;

    // 0x180032bd7: mov rax, r8
    rax = v22726;

    // 0x180032be7: mov rdi, rdx
    rdi = v22606;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22714;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22876;

    // 0x180032bc2: mov r10, rcx
    r10 = v22876;

    // 0x180032bc9: mov r8, r10
    r8 = v22988;

    // 0x180032bd0: mov rcx, r10
    rcx = v22988;

    // 0x180032bd7: mov rax, r8
    rax = v22994;

    // 0x180032be7: mov rdi, rdx
    rdi = v22874;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22982;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23144;

    // 0x180032bc2: mov r10, rcx
    r10 = v23144;

    // 0x180032bc9: mov r8, r10
    r8 = v23256;

    // 0x180032bd0: mov rcx, r10
    rcx = v23256;

    // 0x180032bd7: mov rax, r8
    rax = v23262;

    // 0x180032be7: mov rdi, rdx
    rdi = v23142;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23250;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23412;

    // 0x180032bc2: mov r10, rcx
    r10 = v23412;

    // 0x180032bc9: mov r8, r10
    r8 = v23524;

    // 0x180032bd0: mov rcx, r10
    rcx = v23524;

    // 0x180032bd7: mov rax, r8
    rax = v23530;

    // 0x180032be7: mov rdi, rdx
    rdi = v23410;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23518;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23680;

    // 0x180032bc2: mov r10, rcx
    r10 = v23680;

    // 0x180032bc9: mov r8, r10
    r8 = v23792;

    // 0x180032bd0: mov rcx, r10
    rcx = v23792;

    // 0x180032bd7: mov rax, r8
    rax = v23798;

    // 0x180032be7: mov rdi, rdx
    rdi = v23678;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23786;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23948;

    // 0x180032bc2: mov r10, rcx
    r10 = v23948;

    // 0x180032bc9: mov r8, r10
    r8 = v24060;

    // 0x180032bd0: mov rcx, r10
    rcx = v24060;

    // 0x180032bd7: mov rax, r8
    rax = v24066;

    // 0x180032be7: mov rdi, rdx
    rdi = v23946;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24054;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24216;

    // 0x180032bc2: mov r10, rcx
    r10 = v24216;

    // 0x180032bc9: mov r8, r10
    r8 = v24328;

    // 0x180032bd0: mov rcx, r10
    rcx = v24328;

    // 0x180032bd7: mov rax, r8
    rax = v24334;

    // 0x180032be7: mov rdi, rdx
    rdi = v24214;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24322;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24484;

    // 0x180032bc2: mov r10, rcx
    r10 = v24484;

    // 0x180032bc9: mov r8, r10
    r8 = v24596;

    // 0x180032bd0: mov rcx, r10
    rcx = v24596;

    // 0x180032bd7: mov rax, r8
    rax = v24602;

    // 0x180032be7: mov rdi, rdx
    rdi = v24482;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24590;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24752;

    // 0x180032bc2: mov r10, rcx
    r10 = v24752;

    // 0x180032bc9: mov r8, r10
    r8 = v24864;

    // 0x180032bd0: mov rcx, r10
    rcx = v24864;

    // 0x180032bd7: mov rax, r8
    rax = v24870;

    // 0x180032be7: mov rdi, rdx
    rdi = v24750;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24858;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25020;

    // 0x180032bc2: mov r10, rcx
    r10 = v25020;

    // 0x180032bc9: mov r8, r10
    r8 = v25132;

    // 0x180032bd0: mov rcx, r10
    rcx = v25132;

    // 0x180032bd7: mov rax, r8
    rax = v25138;

    // 0x180032be7: mov rdi, rdx
    rdi = v25018;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25126;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25288;

    // 0x180032bc2: mov r10, rcx
    r10 = v25288;

    // 0x180032bc9: mov r8, r10
    r8 = v25400;

    // 0x180032bd0: mov rcx, r10
    rcx = v25400;

    // 0x180032bd7: mov rax, r8
    rax = v25406;

    // 0x180032be7: mov rdi, rdx
    rdi = v25286;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25394;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25556;

    // 0x180032bc2: mov r10, rcx
    r10 = v25556;

    // 0x180032bc9: mov r8, r10
    r8 = v25668;

    // 0x180032bd0: mov rcx, r10
    rcx = v25668;

    // 0x180032bd7: mov rax, r8
    rax = v25674;

    // 0x180032be7: mov rdi, rdx
    rdi = v25554;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25662;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25824;

    // 0x180032bc2: mov r10, rcx
    r10 = v25824;

    // 0x180032bc9: mov r8, r10
    r8 = v25936;

    // 0x180032bd0: mov rcx, r10
    rcx = v25936;

    // 0x180032bd7: mov rax, r8
    rax = v25942;

    // 0x180032be7: mov rdi, rdx
    rdi = v25822;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25930;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26092;

    // 0x180032bc2: mov r10, rcx
    r10 = v26092;

    // 0x180032bc9: mov r8, r10
    r8 = v26204;

    // 0x180032bd0: mov rcx, r10
    rcx = v26204;

    // 0x180032bd7: mov rax, r8
    rax = v26210;

    // 0x180032be7: mov rdi, rdx
    rdi = v26090;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26198;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26360;

    // 0x180032bc2: mov r10, rcx
    r10 = v26360;

    // 0x180032bc9: mov r8, r10
    r8 = v26472;

    // 0x180032bd0: mov rcx, r10
    rcx = v26472;

    // 0x180032bd7: mov rax, r8
    rax = v26478;

    // 0x180032be7: mov rdi, rdx
    rdi = v26358;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26466;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26628;

    // 0x180032bc2: mov r10, rcx
    r10 = v26628;

    // 0x180032bc9: mov r8, r10
    r8 = v26740;

    // 0x180032bd0: mov rcx, r10
    rcx = v26740;

    // 0x180032bd7: mov rax, r8
    rax = v26746;

    // 0x180032be7: mov rdi, rdx
    rdi = v26626;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26734;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26896;

    // 0x180032bc2: mov r10, rcx
    r10 = v26896;

    // 0x180032bc9: mov r8, r10
    r8 = v27008;

    // 0x180032bd0: mov rcx, r10
    rcx = v27008;

    // 0x180032bd7: mov rax, r8
    rax = v27014;

    // 0x180032be7: mov rdi, rdx
    rdi = v26894;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27002;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27164;

    // 0x180032bc2: mov r10, rcx
    r10 = v27164;

    // 0x180032bc9: mov r8, r10
    r8 = v27276;

    // 0x180032bd0: mov rcx, r10
    rcx = v27276;

    // 0x180032bd7: mov rax, r8
    rax = v27282;

    // 0x180032be7: mov rdi, rdx
    rdi = v27162;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27270;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27432;

    // 0x180032bc2: mov r10, rcx
    r10 = v27432;

    // 0x180032bc9: mov r8, r10
    r8 = v27544;

    // 0x180032bd0: mov rcx, r10
    rcx = v27544;

    // 0x180032bd7: mov rax, r8
    rax = v27550;

    // 0x180032be7: mov rdi, rdx
    rdi = v27430;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27538;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27700;

    // 0x180032bc2: mov r10, rcx
    r10 = v27700;

    // 0x180032bc9: mov r8, r10
    r8 = v27812;

    // 0x180032bd0: mov rcx, r10
    rcx = v27812;

    // 0x180032bd7: mov rax, r8
    rax = v27818;

    // 0x180032be7: mov rdi, rdx
    rdi = v27698;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27806;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27968;

    // 0x180032bc2: mov r10, rcx
    r10 = v27968;

    // 0x180032bc9: mov r8, r10
    r8 = v28080;

    // 0x180032bd0: mov rcx, r10
    rcx = v28080;

    // 0x180032bd7: mov rax, r8
    rax = v28086;

    // 0x180032be7: mov rdi, rdx
    rdi = v27966;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28074;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28236;

    // 0x180032bc2: mov r10, rcx
    r10 = v28236;

    // 0x180032bc9: mov r8, r10
    r8 = v28348;

    // 0x180032bd0: mov rcx, r10
    rcx = v28348;

    // 0x180032bd7: mov rax, r8
    rax = v28354;

    // 0x180032be7: mov rdi, rdx
    rdi = v28234;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28342;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28504;

    // 0x180032bc2: mov r10, rcx
    r10 = v28504;

    // 0x180032bc9: mov r8, r10
    r8 = v28616;

    // 0x180032bd0: mov rcx, r10
    rcx = v28616;

    // 0x180032bd7: mov rax, r8
    rax = v28622;

    // 0x180032be7: mov rdi, rdx
    rdi = v28502;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28610;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28772;

    // 0x180032bc2: mov r10, rcx
    r10 = v28772;

    // 0x180032bc9: mov r8, r10
    r8 = v28884;

    // 0x180032bd0: mov rcx, r10
    rcx = v28884;

    // 0x180032bd7: mov rax, r8
    rax = v28890;

    // 0x180032be7: mov rdi, rdx
    rdi = v28770;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28878;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29040;

    // 0x180032bc2: mov r10, rcx
    r10 = v29040;

    // 0x180032bc9: mov r8, r10
    r8 = v29152;

    // 0x180032bd0: mov rcx, r10
    rcx = v29152;

    // 0x180032bd7: mov rax, r8
    rax = v29158;

    // 0x180032be7: mov rdi, rdx
    rdi = v29038;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29146;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29308;

    // 0x180032bc2: mov r10, rcx
    r10 = v29308;

    // 0x180032bc9: mov r8, r10
    r8 = v29420;

    // 0x180032bd0: mov rcx, r10
    rcx = v29420;

    // 0x180032bd7: mov rax, r8
    rax = v29426;

    // 0x180032be7: mov rdi, rdx
    rdi = v29306;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29414;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29576;

    // 0x180032bc2: mov r10, rcx
    r10 = v29576;

    // 0x180032bc9: mov r8, r10
    r8 = v29688;

    // 0x180032bd0: mov rcx, r10
    rcx = v29688;

    // 0x180032bd7: mov rax, r8
    rax = v29694;

    // 0x180032be7: mov rdi, rdx
    rdi = v29574;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29682;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29844;

    // 0x180032bc2: mov r10, rcx
    r10 = v29844;

    // 0x180032bc9: mov r8, r10
    r8 = v29956;

    // 0x180032bd0: mov rcx, r10
    rcx = v29956;

    // 0x180032bd7: mov rax, r8
    rax = v29962;

    // 0x180032be7: mov rdi, rdx
    rdi = v29842;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29950;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30112;

    // 0x180032bc2: mov r10, rcx
    r10 = v30112;

    // 0x180032bc9: mov r8, r10
    r8 = v30224;

    // 0x180032bd0: mov rcx, r10
    rcx = v30224;

    // 0x180032bd7: mov rax, r8
    rax = v30230;

    // 0x180032be7: mov rdi, rdx
    rdi = v30110;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30218;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30380;

    // 0x180032bc2: mov r10, rcx
    r10 = v30380;

    // 0x180032bc9: mov r8, r10
    r8 = v30492;

    // 0x180032bd0: mov rcx, r10
    rcx = v30492;

    // 0x180032bd7: mov rax, r8
    rax = v30498;

    // 0x180032be7: mov rdi, rdx
    rdi = v30378;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30486;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30648;

    // 0x180032bc2: mov r10, rcx
    r10 = v30648;

    // 0x180032bc9: mov r8, r10
    r8 = v30760;

    // 0x180032bd0: mov rcx, r10
    rcx = v30760;

    // 0x180032bd7: mov rax, r8
    rax = v30766;

    // 0x180032be7: mov rdi, rdx
    rdi = v30646;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30754;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30916;

    // 0x180032bc2: mov r10, rcx
    r10 = v30916;

    // 0x180032bc9: mov r8, r10
    r8 = v31028;

    // 0x180032bd0: mov rcx, r10
    rcx = v31028;

    // 0x180032bd7: mov rax, r8
    rax = v31034;

    // 0x180032be7: mov rdi, rdx
    rdi = v30914;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31022;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31184;

    // 0x180032bc2: mov r10, rcx
    r10 = v31184;

    // 0x180032bc9: mov r8, r10
    r8 = v31296;

    // 0x180032bd0: mov rcx, r10
    rcx = v31296;

    // 0x180032bd7: mov rax, r8
    rax = v31302;

    // 0x180032be7: mov rdi, rdx
    rdi = v31182;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31290;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31452;

    // 0x180032bc2: mov r10, rcx
    r10 = v31452;

    // 0x180032bc9: mov r8, r10
    r8 = v31564;

    // 0x180032bd0: mov rcx, r10
    rcx = v31564;

    // 0x180032bd7: mov rax, r8
    rax = v31570;

    // 0x180032be7: mov rdi, rdx
    rdi = v31450;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31558;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31720;

    // 0x180032bc2: mov r10, rcx
    r10 = v31720;

    // 0x180032bc9: mov r8, r10
    r8 = v31832;

    // 0x180032bd0: mov rcx, r10
    rcx = v31832;

    // 0x180032bd7: mov rax, r8
    rax = v31838;

    // 0x180032be7: mov rdi, rdx
    rdi = v31718;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31826;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31988;

    // 0x180032bc2: mov r10, rcx
    r10 = v31988;

    // 0x180032bc9: mov r8, r10
    r8 = v32100;

    // 0x180032bd0: mov rcx, r10
    rcx = v32100;

    // 0x180032bd7: mov rax, r8
    rax = v32106;

    // 0x180032be7: mov rdi, rdx
    rdi = v31986;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32094;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32256;

    // 0x180032bc2: mov r10, rcx
    r10 = v32256;

    // 0x180032bc9: mov r8, r10
    r8 = v32368;

    // 0x180032bd0: mov rcx, r10
    rcx = v32368;

    // 0x180032bd7: mov rax, r8
    rax = v32374;

    // 0x180032be7: mov rdi, rdx
    rdi = v32254;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32362;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32524;

    // 0x180032bc2: mov r10, rcx
    r10 = v32524;

    // 0x180032bc9: mov r8, r10
    r8 = v32636;

    // 0x180032bd0: mov rcx, r10
    rcx = v32636;

    // 0x180032bd7: mov rax, r8
    rax = v32642;

    // 0x180032be7: mov rdi, rdx
    rdi = v32522;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32630;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32792;

    // 0x180032bc2: mov r10, rcx
    r10 = v32792;

    // 0x180032bc9: mov r8, r10
    r8 = v32904;

    // 0x180032bd0: mov rcx, r10
    rcx = v32904;

    // 0x180032bd7: mov rax, r8
    rax = v32910;

    // 0x180032be7: mov rdi, rdx
    rdi = v32790;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32898;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33060;

    // 0x180032bc2: mov r10, rcx
    r10 = v33060;

    // 0x180032bc9: mov r8, r10
    r8 = v33172;

    // 0x180032bd0: mov rcx, r10
    rcx = v33172;

    // 0x180032bd7: mov rax, r8
    rax = v33178;

    // 0x180032be7: mov rdi, rdx
    rdi = v33058;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33166;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33328;

    // 0x180032bc2: mov r10, rcx
    r10 = v33328;

    // 0x180032bc9: mov r8, r10
    r8 = v33440;

    // 0x180032bd0: mov rcx, r10
    rcx = v33440;

    // 0x180032bd7: mov rax, r8
    rax = v33446;

    // 0x180032be7: mov rdi, rdx
    rdi = v33326;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33434;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33596;

    // 0x180032bc2: mov r10, rcx
    r10 = v33596;

    // 0x180032bc9: mov r8, r10
    r8 = v33708;

    // 0x180032bd0: mov rcx, r10
    rcx = v33708;

    // 0x180032bd7: mov rax, r8
    rax = v33714;

    // 0x180032be7: mov rdi, rdx
    rdi = v33594;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33702;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33864;

    // 0x180032bc2: mov r10, rcx
    r10 = v33864;

    // 0x180032bc9: mov r8, r10
    r8 = v33976;

    // 0x180032bd0: mov rcx, r10
    rcx = v33976;

    // 0x180032bd7: mov rax, r8
    rax = v33982;

    // 0x180032be7: mov rdi, rdx
    rdi = v33862;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33970;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34132;

    // 0x180032bc2: mov r10, rcx
    r10 = v34132;

    // 0x180032bc9: mov r8, r10
    r8 = v34244;

    // 0x180032bd0: mov rcx, r10
    rcx = v34244;

    // 0x180032bd7: mov rax, r8
    rax = v34250;

    // 0x180032be7: mov rdi, rdx
    rdi = v34130;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34238;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34400;

    // 0x180032bc2: mov r10, rcx
    r10 = v34400;

    // 0x180032bc9: mov r8, r10
    r8 = v34512;

    // 0x180032bd0: mov rcx, r10
    rcx = v34512;

    // 0x180032bd7: mov rax, r8
    rax = v34518;

    // 0x180032be7: mov rdi, rdx
    rdi = v34398;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34506;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34668;

    // 0x180032bc2: mov r10, rcx
    r10 = v34668;

    // 0x180032bc9: mov r8, r10
    r8 = v34780;

    // 0x180032bd0: mov rcx, r10
    rcx = v34780;

    // 0x180032bd7: mov rax, r8
    rax = v34786;

    // 0x180032be7: mov rdi, rdx
    rdi = v34666;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34774;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34936;

    // 0x180032bc2: mov r10, rcx
    r10 = v34936;

    // 0x180032bc9: mov r8, r10
    r8 = v35048;

    // 0x180032bd0: mov rcx, r10
    rcx = v35048;

    // 0x180032bd7: mov rax, r8
    rax = v35054;

    // 0x180032be7: mov rdi, rdx
    rdi = v34934;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35042;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35204;

    // 0x180032bc2: mov r10, rcx
    r10 = v35204;

    // 0x180032bc9: mov r8, r10
    r8 = v35316;

    // 0x180032bd0: mov rcx, r10
    rcx = v35316;

    // 0x180032bd7: mov rax, r8
    rax = v35322;

    // 0x180032be7: mov rdi, rdx
    rdi = v35202;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35310;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35472;

    // 0x180032bc2: mov r10, rcx
    r10 = v35472;

    // 0x180032bc9: mov r8, r10
    r8 = v35584;

    // 0x180032bd0: mov rcx, r10
    rcx = v35584;

    // 0x180032bd7: mov rax, r8
    rax = v35590;

    // 0x180032be7: mov rdi, rdx
    rdi = v35470;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35578;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35740;

    // 0x180032bc2: mov r10, rcx
    r10 = v35740;

    // 0x180032bc9: mov r8, r10
    r8 = v35852;

    // 0x180032bd0: mov rcx, r10
    rcx = v35852;

    // 0x180032bd7: mov rax, r8
    rax = v35858;

    // 0x180032be7: mov rdi, rdx
    rdi = v35738;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35846;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36008;

    // 0x180032bc2: mov r10, rcx
    r10 = v36008;

    // 0x180032bc9: mov r8, r10
    r8 = v36120;

    // 0x180032bd0: mov rcx, r10
    rcx = v36120;

    // 0x180032bd7: mov rax, r8
    rax = v36126;

    // 0x180032be7: mov rdi, rdx
    rdi = v36006;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36114;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36276;

    // 0x180032bc2: mov r10, rcx
    r10 = v36276;

    // 0x180032bc9: mov r8, r10
    r8 = v36388;

    // 0x180032bd0: mov rcx, r10
    rcx = v36388;

    // 0x180032bd7: mov rax, r8
    rax = v36394;

    // 0x180032be7: mov rdi, rdx
    rdi = v36274;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36382;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36544;

    // 0x180032bc2: mov r10, rcx
    r10 = v36544;

    // 0x180032bc9: mov r8, r10
    r8 = v36656;

    // 0x180032bd0: mov rcx, r10
    rcx = v36656;

    // 0x180032bd7: mov rax, r8
    rax = v36662;

    // 0x180032be7: mov rdi, rdx
    rdi = v36542;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36650;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36812;

    // 0x180032bc2: mov r10, rcx
    r10 = v36812;

    // 0x180032bc9: mov r8, r10
    r8 = v36924;

    // 0x180032bd0: mov rcx, r10
    rcx = v36924;

    // 0x180032bd7: mov rax, r8
    rax = v36930;

    // 0x180032be7: mov rdi, rdx
    rdi = v36810;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36918;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37080;

    // 0x180032bc2: mov r10, rcx
    r10 = v37080;

    // 0x180032bc9: mov r8, r10
    r8 = v37192;

    // 0x180032bd0: mov rcx, r10
    rcx = v37192;

    // 0x180032bd7: mov rax, r8
    rax = v37198;

    // 0x180032be7: mov rdi, rdx
    rdi = v37078;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37186;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37348;

    // 0x180032bc2: mov r10, rcx
    r10 = v37348;

    // 0x180032bc9: mov r8, r10
    r8 = v37460;

    // 0x180032bd0: mov rcx, r10
    rcx = v37460;

    // 0x180032bd7: mov rax, r8
    rax = v37466;

    // 0x180032be7: mov rdi, rdx
    rdi = v37346;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37454;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37616;

    // 0x180032bc2: mov r10, rcx
    r10 = v37616;

    // 0x180032bc9: mov r8, r10
    r8 = v37728;

    // 0x180032bd0: mov rcx, r10
    rcx = v37728;

    // 0x180032bd7: mov rax, r8
    rax = v37734;

    // 0x180032be7: mov rdi, rdx
    rdi = v37614;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37722;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37884;

    // 0x180032bc2: mov r10, rcx
    r10 = v37884;

    // 0x180032bc9: mov r8, r10
    r8 = v37996;

    // 0x180032bd0: mov rcx, r10
    rcx = v37996;

    // 0x180032bd7: mov rax, r8
    rax = v38002;

    // 0x180032be7: mov rdi, rdx
    rdi = v37882;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37990;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38152;

    // 0x180032bc2: mov r10, rcx
    r10 = v38152;

    // 0x180032bc9: mov r8, r10
    r8 = v38264;

    // 0x180032bd0: mov rcx, r10
    rcx = v38264;

    // 0x180032bd7: mov rax, r8
    rax = v38270;

    // 0x180032be7: mov rdi, rdx
    rdi = v38150;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38258;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38420;

    // 0x180032bc2: mov r10, rcx
    r10 = v38420;

    // 0x180032bc9: mov r8, r10
    r8 = v38532;

    // 0x180032bd0: mov rcx, r10
    rcx = v38532;

    // 0x180032bd7: mov rax, r8
    rax = v38538;

    // 0x180032be7: mov rdi, rdx
    rdi = v38418;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38526;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38688;

    // 0x180032bc2: mov r10, rcx
    r10 = v38688;

    // 0x180032bc9: mov r8, r10
    r8 = v38800;

    // 0x180032bd0: mov rcx, r10
    rcx = v38800;

    // 0x180032bd7: mov rax, r8
    rax = v38806;

    // 0x180032be7: mov rdi, rdx
    rdi = v38686;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38794;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38956;

    // 0x180032bc2: mov r10, rcx
    r10 = v38956;

    // 0x180032bc9: mov r8, r10
    r8 = v39068;

    // 0x180032bd0: mov rcx, r10
    rcx = v39068;

    // 0x180032bd7: mov rax, r8
    rax = v39074;

    // 0x180032be7: mov rdi, rdx
    rdi = v38954;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39062;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39224;

    // 0x180032bc2: mov r10, rcx
    r10 = v39224;

    // 0x180032bc9: mov r8, r10
    r8 = v39336;

    // 0x180032bd0: mov rcx, r10
    rcx = v39336;

    // 0x180032bd7: mov rax, r8
    rax = v39342;

    // 0x180032be7: mov rdi, rdx
    rdi = v39222;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39330;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39492;

    // 0x180032bc2: mov r10, rcx
    r10 = v39492;

    // 0x180032bc9: mov r8, r10
    r8 = v39604;

    // 0x180032bd0: mov rcx, r10
    rcx = v39604;

    // 0x180032bd7: mov rax, r8
    rax = v39610;

    // 0x180032be7: mov rdi, rdx
    rdi = v39490;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39598;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39760;

    // 0x180032bc2: mov r10, rcx
    r10 = v39760;

    // 0x180032bc9: mov r8, r10
    r8 = v39872;

    // 0x180032bd0: mov rcx, r10
    rcx = v39872;

    // 0x180032bd7: mov rax, r8
    rax = v39878;

    // 0x180032be7: mov rdi, rdx
    rdi = v39758;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39866;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40028;

    // 0x180032bc2: mov r10, rcx
    r10 = v40028;

    // 0x180032bc9: mov r8, r10
    r8 = v40140;

    // 0x180032bd0: mov rcx, r10
    rcx = v40140;

    // 0x180032bd7: mov rax, r8
    rax = v40146;

    // 0x180032be7: mov rdi, rdx
    rdi = v40026;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40134;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40296;

    // 0x180032bc2: mov r10, rcx
    r10 = v40296;

    // 0x180032bc9: mov r8, r10
    r8 = v40408;

    // 0x180032bd0: mov rcx, r10
    rcx = v40408;

    // 0x180032bd7: mov rax, r8
    rax = v40414;

    // 0x180032be7: mov rdi, rdx
    rdi = v40294;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40402;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40564;

    // 0x180032bc2: mov r10, rcx
    r10 = v40564;

    // 0x180032bc9: mov r8, r10
    r8 = v40676;

    // 0x180032bd0: mov rcx, r10
    rcx = v40676;

    // 0x180032bd7: mov rax, r8
    rax = v40682;

    // 0x180032be7: mov rdi, rdx
    rdi = v40562;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40670;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40832;

    // 0x180032bc2: mov r10, rcx
    r10 = v40832;

    // 0x180032bc9: mov r8, r10
    r8 = v40944;

    // 0x180032bd0: mov rcx, r10
    rcx = v40944;

    // 0x180032bd7: mov rax, r8
    rax = v40950;

    // 0x180032be7: mov rdi, rdx
    rdi = v40830;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40938;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41100;

    // 0x180032bc2: mov r10, rcx
    r10 = v41100;

    // 0x180032bc9: mov r8, r10
    r8 = v41212;

    // 0x180032bd0: mov rcx, r10
    rcx = v41212;

    // 0x180032bd7: mov rax, r8
    rax = v41218;

    // 0x180032be7: mov rdi, rdx
    rdi = v41098;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41206;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41368;

    // 0x180032bc2: mov r10, rcx
    r10 = v41368;

    // 0x180032bc9: mov r8, r10
    r8 = v41480;

    // 0x180032bd0: mov rcx, r10
    rcx = v41480;

    // 0x180032bd7: mov rax, r8
    rax = v41486;

    // 0x180032be7: mov rdi, rdx
    rdi = v41366;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41474;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41636;

    // 0x180032bc2: mov r10, rcx
    r10 = v41636;

    // 0x180032bc9: mov r8, r10
    r8 = v41748;

    // 0x180032bd0: mov rcx, r10
    rcx = v41748;

    // 0x180032bd7: mov rax, r8
    rax = v41754;

    // 0x180032be7: mov rdi, rdx
    rdi = v41634;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41742;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41904;

    // 0x180032bc2: mov r10, rcx
    r10 = v41904;

    // 0x180032bc9: mov r8, r10
    r8 = v42016;

    // 0x180032bd0: mov rcx, r10
    rcx = v42016;

    // 0x180032bd7: mov rax, r8
    rax = v42022;

    // 0x180032be7: mov rdi, rdx
    rdi = v41902;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42010;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42172;

    // 0x180032bc2: mov r10, rcx
    r10 = v42172;

    // 0x180032bc9: mov r8, r10
    r8 = v42284;

    // 0x180032bd0: mov rcx, r10
    rcx = v42284;

    // 0x180032bd7: mov rax, r8
    rax = v42290;

    // 0x180032be7: mov rdi, rdx
    rdi = v42170;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42278;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42440;

    // 0x180032bc2: mov r10, rcx
    r10 = v42440;

    // 0x180032bc9: mov r8, r10
    r8 = v42552;

    // 0x180032bd0: mov rcx, r10
    rcx = v42552;

    // 0x180032bd7: mov rax, r8
    rax = v42558;

    // 0x180032be7: mov rdi, rdx
    rdi = v42438;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42546;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42708;

    // 0x180032bc2: mov r10, rcx
    r10 = v42708;

    // 0x180032bc9: mov r8, r10
    r8 = v42820;

    // 0x180032bd0: mov rcx, r10
    rcx = v42820;

    // 0x180032bd7: mov rax, r8
    rax = v42826;

    // 0x180032be7: mov rdi, rdx
    rdi = v42706;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42814;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42976;

    // 0x180032bc2: mov r10, rcx
    r10 = v42976;

    // 0x180032bc9: mov r8, r10
    r8 = v43088;

    // 0x180032bd0: mov rcx, r10
    rcx = v43088;

    // 0x180032bd7: mov rax, r8
    rax = v43094;

    // 0x180032be7: mov rdi, rdx
    rdi = v42974;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43082;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43244;

    // 0x180032bc2: mov r10, rcx
    r10 = v43244;

    // 0x180032bc9: mov r8, r10
    r8 = v43356;

    // 0x180032bd0: mov rcx, r10
    rcx = v43356;

    // 0x180032bd7: mov rax, r8
    rax = v43362;

    // 0x180032be7: mov rdi, rdx
    rdi = v43242;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43350;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43512;

    // 0x180032bc2: mov r10, rcx
    r10 = v43512;

    // 0x180032bc9: mov r8, r10
    r8 = v43624;

    // 0x180032bd0: mov rcx, r10
    rcx = v43624;

    // 0x180032bd7: mov rax, r8
    rax = v43630;

    // 0x180032be7: mov rdi, rdx
    rdi = v43510;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43618;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43780;

    // 0x180032bc2: mov r10, rcx
    r10 = v43780;

    // 0x180032bc9: mov r8, r10
    r8 = v43892;

    // 0x180032bd0: mov rcx, r10
    rcx = v43892;

    // 0x180032bd7: mov rax, r8
    rax = v43898;

    // 0x180032be7: mov rdi, rdx
    rdi = v43778;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43886;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44048;

    // 0x180032bc2: mov r10, rcx
    r10 = v44048;

    // 0x180032bc9: mov r8, r10
    r8 = v44160;

    // 0x180032bd0: mov rcx, r10
    rcx = v44160;

    // 0x180032bd7: mov rax, r8
    rax = v44166;

    // 0x180032be7: mov rdi, rdx
    rdi = v44046;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44154;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44316;

    // 0x180032bc2: mov r10, rcx
    r10 = v44316;

    // 0x180032bc9: mov r8, r10
    r8 = v44428;

    // 0x180032bd0: mov rcx, r10
    rcx = v44428;

    // 0x180032bd7: mov rax, r8
    rax = v44434;

    // 0x180032be7: mov rdi, rdx
    rdi = v44314;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44422;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44584;

    // 0x180032bc2: mov r10, rcx
    r10 = v44584;

    // 0x180032bc9: mov r8, r10
    r8 = v44696;

    // 0x180032bd0: mov rcx, r10
    rcx = v44696;

    // 0x180032bd7: mov rax, r8
    rax = v44702;

    // 0x180032be7: mov rdi, rdx
    rdi = v44582;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44690;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44852;

    // 0x180032bc2: mov r10, rcx
    r10 = v44852;

    // 0x180032bc9: mov r8, r10
    r8 = v44964;

    // 0x180032bd0: mov rcx, r10
    rcx = v44964;

    // 0x180032bd7: mov rax, r8
    rax = v44970;

    // 0x180032be7: mov rdi, rdx
    rdi = v44850;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44958;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45120;

    // 0x180032bc2: mov r10, rcx
    r10 = v45120;

    // 0x180032bc9: mov r8, r10
    r8 = v45232;

    // 0x180032bd0: mov rcx, r10
    rcx = v45232;

    // 0x180032bd7: mov rax, r8
    rax = v45238;

    // 0x180032be7: mov rdi, rdx
    rdi = v45118;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45226;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45388;

    // 0x180032bc2: mov r10, rcx
    r10 = v45388;

    // 0x180032bc9: mov r8, r10
    r8 = v45500;

    // 0x180032bd0: mov rcx, r10
    rcx = v45500;

    // 0x180032bd7: mov rax, r8
    rax = v45506;

    // 0x180032be7: mov rdi, rdx
    rdi = v45386;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45494;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45656;

    // 0x180032bc2: mov r10, rcx
    r10 = v45656;

    // 0x180032bc9: mov r8, r10
    r8 = v45768;

    // 0x180032bd0: mov rcx, r10
    rcx = v45768;

    // 0x180032bd7: mov rax, r8
    rax = v45774;

    // 0x180032be7: mov rdi, rdx
    rdi = v45654;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45762;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45924;

    // 0x180032bc2: mov r10, rcx
    r10 = v45924;

    // 0x180032bc9: mov r8, r10
    r8 = v46036;

    // 0x180032bd0: mov rcx, r10
    rcx = v46036;

    // 0x180032bd7: mov rax, r8
    rax = v46042;

    // 0x180032be7: mov rdi, rdx
    rdi = v45922;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46030;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46192;

    // 0x180032bc2: mov r10, rcx
    r10 = v46192;

    // 0x180032bc9: mov r8, r10
    r8 = v46304;

    // 0x180032bd0: mov rcx, r10
    rcx = v46304;

    // 0x180032bd7: mov rax, r8
    rax = v46310;

    // 0x180032be7: mov rdi, rdx
    rdi = v46190;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46298;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46460;

    // 0x180032bc2: mov r10, rcx
    r10 = v46460;

    // 0x180032bc9: mov r8, r10
    r8 = v46572;

    // 0x180032bd0: mov rcx, r10
    rcx = v46572;

    // 0x180032bd7: mov rax, r8
    rax = v46578;

    // 0x180032be7: mov rdi, rdx
    rdi = v46458;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46566;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46728;

    // 0x180032bc2: mov r10, rcx
    r10 = v46728;

    // 0x180032bc9: mov r8, r10
    r8 = v46840;

    // 0x180032bd0: mov rcx, r10
    rcx = v46840;

    // 0x180032bd7: mov rax, r8
    rax = v46846;

    // 0x180032be7: mov rdi, rdx
    rdi = v46726;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46834;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46996;

    // 0x180032bc2: mov r10, rcx
    r10 = v46996;

    // 0x180032bc9: mov r8, r10
    r8 = v47108;

    // 0x180032bd0: mov rcx, r10
    rcx = v47108;

    // 0x180032bd7: mov rax, r8
    rax = v47114;

    // 0x180032be7: mov rdi, rdx
    rdi = v46994;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47102;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47264;

    // 0x180032bc2: mov r10, rcx
    r10 = v47264;

    // 0x180032bc9: mov r8, r10
    r8 = v47376;

    // 0x180032bd0: mov rcx, r10
    rcx = v47376;

    // 0x180032bd7: mov rax, r8
    rax = v47382;

    // 0x180032be7: mov rdi, rdx
    rdi = v47262;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47370;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47532;

    // 0x180032bc2: mov r10, rcx
    r10 = v47532;

    // 0x180032bc9: mov r8, r10
    r8 = v47644;

    // 0x180032bd0: mov rcx, r10
    rcx = v47644;

    // 0x180032bd7: mov rax, r8
    rax = v47650;

    // 0x180032be7: mov rdi, rdx
    rdi = v47530;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47638;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47800;

    // 0x180032bc2: mov r10, rcx
    r10 = v47800;

    // 0x180032bc9: mov r8, r10
    r8 = v47912;

    // 0x180032bd0: mov rcx, r10
    rcx = v47912;

    // 0x180032bd7: mov rax, r8
    rax = v47918;

    // 0x180032be7: mov rdi, rdx
    rdi = v47798;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47906;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48068;

    // 0x180032bc2: mov r10, rcx
    r10 = v48068;

    // 0x180032bc9: mov r8, r10
    r8 = v48180;

    // 0x180032bd0: mov rcx, r10
    rcx = v48180;

    // 0x180032bd7: mov rax, r8
    rax = v48186;

    // 0x180032be7: mov rdi, rdx
    rdi = v48066;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48174;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48336;

    // 0x180032bc2: mov r10, rcx
    r10 = v48336;

    // 0x180032bc9: mov r8, r10
    r8 = v48448;

    // 0x180032bd0: mov rcx, r10
    rcx = v48448;

    // 0x180032bd7: mov rax, r8
    rax = v48454;

    // 0x180032be7: mov rdi, rdx
    rdi = v48334;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48442;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48604;

    // 0x180032bc2: mov r10, rcx
    r10 = v48604;

    // 0x180032bc9: mov r8, r10
    r8 = v48716;

    // 0x180032bd0: mov rcx, r10
    rcx = v48716;

    // 0x180032bd7: mov rax, r8
    rax = v48722;

    // 0x180032be7: mov rdi, rdx
    rdi = v48602;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48710;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48872;

    // 0x180032bc2: mov r10, rcx
    r10 = v48872;

    // 0x180032bc9: mov r8, r10
    r8 = v48984;

    // 0x180032bd0: mov rcx, r10
    rcx = v48984;

    // 0x180032bd7: mov rax, r8
    rax = v48990;

    // 0x180032be7: mov rdi, rdx
    rdi = v48870;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48978;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49140;

    // 0x180032bc2: mov r10, rcx
    r10 = v49140;

    // 0x180032bc9: mov r8, r10
    r8 = v49252;

    // 0x180032bd0: mov rcx, r10
    rcx = v49252;

    // 0x180032bd7: mov rax, r8
    rax = v49258;

    // 0x180032be7: mov rdi, rdx
    rdi = v49138;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49246;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49408;

    // 0x180032bc2: mov r10, rcx
    r10 = v49408;

    // 0x180032bc9: mov r8, r10
    r8 = v49520;

    // 0x180032bd0: mov rcx, r10
    rcx = v49520;

    // 0x180032bd7: mov rax, r8
    rax = v49526;

    // 0x180032be7: mov rdi, rdx
    rdi = v49406;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49514;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49676;

    // 0x180032bc2: mov r10, rcx
    r10 = v49676;

    // 0x180032bc9: mov r8, r10
    r8 = v49788;

    // 0x180032bd0: mov rcx, r10
    rcx = v49788;

    // 0x180032bd7: mov rax, r8
    rax = v49794;

    // 0x180032be7: mov rdi, rdx
    rdi = v49674;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49782;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49944;

    // 0x180032bc2: mov r10, rcx
    r10 = v49944;

    // 0x180032bc9: mov r8, r10
    r8 = v50056;

    // 0x180032bd0: mov rcx, r10
    rcx = v50056;

    // 0x180032bd7: mov rax, r8
    rax = v50062;

    // 0x180032be7: mov rdi, rdx
    rdi = v49942;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50050;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50212;

    // 0x180032bc2: mov r10, rcx
    r10 = v50212;

    // 0x180032bc9: mov r8, r10
    r8 = v50324;

    // 0x180032bd0: mov rcx, r10
    rcx = v50324;

    // 0x180032bd7: mov rax, r8
    rax = v50330;

    // 0x180032be7: mov rdi, rdx
    rdi = v50210;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50318;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50480;

    // 0x180032bc2: mov r10, rcx
    r10 = v50480;

    // 0x180032bc9: mov r8, r10
    r8 = v50592;

    // 0x180032bd0: mov rcx, r10
    rcx = v50592;

    // 0x180032bd7: mov rax, r8
    rax = v50598;

    // 0x180032be7: mov rdi, rdx
    rdi = v50478;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50586;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50748;

    // 0x180032bc2: mov r10, rcx
    r10 = v50748;

    // 0x180032bc9: mov r8, r10
    r8 = v50860;

    // 0x180032bd0: mov rcx, r10
    rcx = v50860;

    // 0x180032bd7: mov rax, r8
    rax = v50866;

    // 0x180032be7: mov rdi, rdx
    rdi = v50746;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50854;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51016;

    // 0x180032bc2: mov r10, rcx
    r10 = v51016;

    // 0x180032bc9: mov r8, r10
    r8 = v51128;

    // 0x180032bd0: mov rcx, r10
    rcx = v51128;

    // 0x180032bd7: mov rax, r8
    rax = v51134;

    // 0x180032be7: mov rdi, rdx
    rdi = v51014;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51122;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51284;

    // 0x180032bc2: mov r10, rcx
    r10 = v51284;

    // 0x180032bc9: mov r8, r10
    r8 = v51396;

    // 0x180032bd0: mov rcx, r10
    rcx = v51396;

    // 0x180032bd7: mov rax, r8
    rax = v51402;

    // 0x180032be7: mov rdi, rdx
    rdi = v51282;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51390;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51552;

    // 0x180032bc2: mov r10, rcx
    r10 = v51552;

    // 0x180032bc9: mov r8, r10
    r8 = v51664;

    // 0x180032bd0: mov rcx, r10
    rcx = v51664;

    // 0x180032bd7: mov rax, r8
    rax = v51670;

    // 0x180032be7: mov rdi, rdx
    rdi = v51550;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51658;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51820;

    // 0x180032bc2: mov r10, rcx
    r10 = v51820;

    // 0x180032bc9: mov r8, r10
    r8 = v51932;

    // 0x180032bd0: mov rcx, r10
    rcx = v51932;

    // 0x180032bd7: mov rax, r8
    rax = v51938;

    // 0x180032be7: mov rdi, rdx
    rdi = v51818;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51926;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52088;

    // 0x180032bc2: mov r10, rcx
    r10 = v52088;

    // 0x180032bc9: mov r8, r10
    r8 = v52200;

    // 0x180032bd0: mov rcx, r10
    rcx = v52200;

    // 0x180032bd7: mov rax, r8
    rax = v52206;

    // 0x180032be7: mov rdi, rdx
    rdi = v52086;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52194;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52356;

    // 0x180032bc2: mov r10, rcx
    r10 = v52356;

    // 0x180032bc9: mov r8, r10
    r8 = v52468;

    // 0x180032bd0: mov rcx, r10
    rcx = v52468;

    // 0x180032bd7: mov rax, r8
    rax = v52474;

    // 0x180032be7: mov rdi, rdx
    rdi = v52354;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52462;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52624;

    // 0x180032bc2: mov r10, rcx
    r10 = v52624;

    // 0x180032bc9: mov r8, r10
    r8 = v52736;

    // 0x180032bd0: mov rcx, r10
    rcx = v52736;

    // 0x180032bd7: mov rax, r8
    rax = v52742;

    // 0x180032be7: mov rdi, rdx
    rdi = v52622;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52730;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52892;

    // 0x180032bc2: mov r10, rcx
    r10 = v52892;

    // 0x180032bc9: mov r8, r10
    r8 = v53004;

    // 0x180032bd0: mov rcx, r10
    rcx = v53004;

    // 0x180032bd7: mov rax, r8
    rax = v53010;

    // 0x180032be7: mov rdi, rdx
    rdi = v52890;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52998;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53160;

    // 0x180032bc2: mov r10, rcx
    r10 = v53160;

    // 0x180032bc9: mov r8, r10
    r8 = v53272;

    // 0x180032bd0: mov rcx, r10
    rcx = v53272;

    // 0x180032bd7: mov rax, r8
    rax = v53278;

    // 0x180032be7: mov rdi, rdx
    rdi = v53158;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53266;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53428;

    // 0x180032bc2: mov r10, rcx
    r10 = v53428;

    // 0x180032bc9: mov r8, r10
    r8 = v53540;

    // 0x180032bd0: mov rcx, r10
    rcx = v53540;

    // 0x180032bd7: mov rax, r8
    rax = v53546;

    // 0x180032be7: mov rdi, rdx
    rdi = v53426;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53534;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53696;

    // 0x180032bc2: mov r10, rcx
    r10 = v53696;

    // 0x180032bc9: mov r8, r10
    r8 = v53808;

    // 0x180032bd0: mov rcx, r10
    rcx = v53808;

    // 0x180032bd7: mov rax, r8
    rax = v53814;

    // 0x180032be7: mov rdi, rdx
    rdi = v53694;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53802;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53964;

    // 0x180032bc2: mov r10, rcx
    r10 = v53964;

    // 0x180032bc9: mov r8, r10
    r8 = v54076;

    // 0x180032bd0: mov rcx, r10
    rcx = v54076;

    // 0x180032bd7: mov rax, r8
    rax = v54082;

    // 0x180032be7: mov rdi, rdx
    rdi = v53962;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54070;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54232;

    // 0x180032bc2: mov r10, rcx
    r10 = v54232;

    // 0x180032bc9: mov r8, r10
    r8 = v54344;

    // 0x180032bd0: mov rcx, r10
    rcx = v54344;

    // 0x180032bd7: mov rax, r8
    rax = v54350;

    // 0x180032be7: mov rdi, rdx
    rdi = v54230;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54338;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54500;

    // 0x180032bc2: mov r10, rcx
    r10 = v54500;

    // 0x180032bc9: mov r8, r10
    r8 = v54612;

    // 0x180032bd0: mov rcx, r10
    rcx = v54612;

    // 0x180032bd7: mov rax, r8
    rax = v54618;

    // 0x180032be7: mov rdi, rdx
    rdi = v54498;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54606;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54768;

    // 0x180032bc2: mov r10, rcx
    r10 = v54768;

    // 0x180032bc9: mov r8, r10
    r8 = v54880;

    // 0x180032bd0: mov rcx, r10
    rcx = v54880;

    // 0x180032bd7: mov rax, r8
    rax = v54886;

    // 0x180032be7: mov rdi, rdx
    rdi = v54766;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54874;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55036;

    // 0x180032bc2: mov r10, rcx
    r10 = v55036;

    // 0x180032bc9: mov r8, r10
    r8 = v55148;

    // 0x180032bd0: mov rcx, r10
    rcx = v55148;

    // 0x180032bd7: mov rax, r8
    rax = v55154;

    // 0x180032be7: mov rdi, rdx
    rdi = v55034;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55142;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55304;

    // 0x180032bc2: mov r10, rcx
    r10 = v55304;

    // 0x180032bc9: mov r8, r10
    r8 = v55416;

    // 0x180032bd0: mov rcx, r10
    rcx = v55416;

    // 0x180032bd7: mov rax, r8
    rax = v55422;

    // 0x180032be7: mov rdi, rdx
    rdi = v55302;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55410;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55572;

    // 0x180032bc2: mov r10, rcx
    r10 = v55572;

    // 0x180032bc9: mov r8, r10
    r8 = v55684;

    // 0x180032bd0: mov rcx, r10
    rcx = v55684;

    // 0x180032bd7: mov rax, r8
    rax = v55690;

    // 0x180032be7: mov rdi, rdx
    rdi = v55570;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55678;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55840;

    // 0x180032bc2: mov r10, rcx
    r10 = v55840;

    // 0x180032bc9: mov r8, r10
    r8 = v55952;

    // 0x180032bd0: mov rcx, r10
    rcx = v55952;

    // 0x180032bd7: mov rax, r8
    rax = v55958;

    // 0x180032be7: mov rdi, rdx
    rdi = v55838;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55946;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56108;

    // 0x180032bc2: mov r10, rcx
    r10 = v56108;

    // 0x180032bc9: mov r8, r10
    r8 = v56220;

    // 0x180032bd0: mov rcx, r10
    rcx = v56220;

    // 0x180032bd7: mov rax, r8
    rax = v56226;

    // 0x180032be7: mov rdi, rdx
    rdi = v56106;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56214;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56376;

    // 0x180032bc2: mov r10, rcx
    r10 = v56376;

    // 0x180032bc9: mov r8, r10
    r8 = v56488;

    // 0x180032bd0: mov rcx, r10
    rcx = v56488;

    // 0x180032bd7: mov rax, r8
    rax = v56494;

    // 0x180032be7: mov rdi, rdx
    rdi = v56374;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56482;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56644;

    // 0x180032bc2: mov r10, rcx
    r10 = v56644;

    // 0x180032bc9: mov r8, r10
    r8 = v56756;

    // 0x180032bd0: mov rcx, r10
    rcx = v56756;

    // 0x180032bd7: mov rax, r8
    rax = v56762;

    // 0x180032be7: mov rdi, rdx
    rdi = v56642;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56750;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56912;

    // 0x180032bc2: mov r10, rcx
    r10 = v56912;

    // 0x180032bc9: mov r8, r10
    r8 = v57024;

    // 0x180032bd0: mov rcx, r10
    rcx = v57024;

    // 0x180032bd7: mov rax, r8
    rax = v57030;

    // 0x180032be7: mov rdi, rdx
    rdi = v56910;

    // 0x180032c6e: mov rcx, rsi
    rcx = v57018;

    // 0x180032bb5: mov rsi, rcx
    rsi = v57180;

    // 0x180032bb8: movabs r9, 0x94d049bb133111eb
    r9 = 0x94d049bb133111eb;

    // 0x180032bc2: mov r10, rcx
    r10 = v57180;

    // 0x180032bc5: imul r10, r9
    r10 = 0x795e619951c418f7;

    // 0x180032bc9: mov r8, r10
    r8 = v57292;

    // 0x180032bd0: mov rcx, r10
    rcx = v57292;

    // 0x180032bd7: mov rax, r8
    rax = v57298;

    // 0x180032be7: mov rdi, rdx
    rdi = v57178;

    // 0x180032bf1: xor rax, rsi
    rax = 0x22c1c49b56872999;

    // 0x180032bfe: xor r8, rsi
    r8 = 0x22c1c49b56872999;

    // 0x180032c1c: xor rbx, rcx
    rbx = 0x81af6dbf49214690;

    // 0x180032c37: xor r14, rcx
    r14 = 0x30;

    // 0x180032c4f: sub r15, rcx
    r15 = 0x180032ba6;

    // 0x180032c67: sub r12, rcx
    r12 = 0x180185f38;

    // 0x180032c6a: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x180032c6e: mov rcx, rsi
    rcx = v57286;

    // 0x180032c71: call r15
    rsp = 0x7fff001fb3f8;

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
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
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
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803a3f3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021f04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180021f15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d5812e: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d58141: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t286;
    *(uint8_t*)0x7fff001feda6 = t287;
    *(uint8_t*)0x7fff001feda5 = t288;
    *(uint8_t*)0x7fff001feda4 = t289;
    *(uint8_t*)0x7fff001feda3 = t290;
    *(uint8_t*)0x7fff001feda2 = t291;
    *(uint8_t*)0x7fff001feda1 = t292;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180d58168: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2811;

    // 0x180d581ae: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t293;
    *(uint8_t*)0x7fff001fee1e = t294;
    *(uint8_t*)0x7fff001fee1d = t295;
    *(uint8_t*)0x7fff001fee1c = t296;
    *(uint8_t*)0x7fff001fee1b = t297;
    *(uint8_t*)0x7fff001fee1a = t298;
    *(uint8_t*)0x7fff001fee19 = t299;
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x180d58209: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d5820f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v3009;

    // 0x180d58229: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x180d5824f: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2983;

    // 0x180d58261: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d58267: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3130;

    // 0x180d5829b: mov dword ptr [rbp - 0xb8], ebx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x180d582b7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d582bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3236;

    // 0x180d582cc: mov dword ptr [rbp - 0xb4], ecx
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x180d582d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3262;

    // 0x180d582ec: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x180d582f0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb89b1a77ed7bcb93;

    // 0x180d58304: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb89b1a77ed7bcb94;

    // 0x180d5830b: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3328;

    // 0x180d5832a: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d583ab: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d583b3: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x180d583c9: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v3450;

    // 0x180d583f2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3442;

    // 0x180d58402: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d5840b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3643;

    // 0x180d58451: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d5845c: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x180d58467: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3748;

    // 0x180d584de: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xa3;
    *(uint8_t*)0x7fff001fecae = 0xb;
    *(uint8_t*)0x7fff001fecad = 0xe7;
    *(uint8_t*)0x7fff001fecac = 0x6;
    *(uint8_t*)0x7fff001fecab = 0x56;
    *(uint8_t*)0x7fff001fecaa = 0x91;
    *(uint8_t*)0x7fff001feca9 = 0xdd;
    *(uint64_t*)0x7fff001feca8 = v3900;

    // 0x180d58500: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t300;
    *(uint8_t*)0x7fff001fec96 = t301;
    *(uint8_t*)0x7fff001fec95 = t302;
    *(uint8_t*)0x7fff001fec94 = t303;
    *(uint8_t*)0x7fff001fec93 = t304;
    *(uint8_t*)0x7fff001fec92 = t305;
    *(uint8_t*)0x7fff001fec91 = t306;
    *(uint64_t*)0x7fff001fec90 = v3940;

    // 0x180d58514: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3961;

    // 0x180d58531: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v3985;

    // 0x180d58540: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = t307;
    *(uint8_t*)0x7fff001fec9e = t308;
    *(uint8_t*)0x7fff001fec9d = t309;
    *(uint8_t*)0x7fff001fec9c = t310;
    *(uint8_t*)0x7fff001fec9b = t311;
    *(uint8_t*)0x7fff001fec9a = t312;
    *(uint8_t*)0x7fff001fec99 = t313;
    *(uint64_t*)0x7fff001fec98 = v4004;

    // 0x180d5854e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4031;

    // 0x180d5855a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t314;
    *(uint8_t*)0x7fff001fedae = t315;
    *(uint8_t*)0x7fff001fedad = t316;
    *(uint8_t*)0x7fff001fedac = t317;
    *(uint8_t*)0x7fff001fedab = t318;
    *(uint8_t*)0x7fff001fedaa = t319;
    *(uint8_t*)0x7fff001feda9 = t320;
    *(uint64_t*)0x7fff001feda8 = v4044;

    // 0x180d58566: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v4057;

    // 0x180d58572: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t321;
    *(uint8_t*)0x7fff001fecee = t322;
    *(uint8_t*)0x7fff001feced = t323;
    *(uint8_t*)0x7fff001fecec = t324;
    *(uint8_t*)0x7fff001feceb = t325;
    *(uint8_t*)0x7fff001fecea = t326;
    *(uint8_t*)0x7fff001fece9 = t327;
    *(uint64_t*)0x7fff001fece8 = v4070;

    // 0x180d58581: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t328;
    *(uint8_t*)0x7fff001fed9e = t329;
    *(uint8_t*)0x7fff001fed9d = t330;
    *(uint8_t*)0x7fff001fed9c = t331;
    *(uint8_t*)0x7fff001fed9b = t332;
    *(uint8_t*)0x7fff001fed9a = t333;
    *(uint8_t*)0x7fff001fed99 = t334;
    *(uint64_t*)0x7fff001fed98 = v4083;

    // 0x180d58598: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t335;
    *(uint8_t*)0x7fff001fecde = t336;
    *(uint8_t*)0x7fff001fecdd = t337;
    *(uint8_t*)0x7fff001fecdc = t338;
    *(uint8_t*)0x7fff001fecdb = t339;
    *(uint8_t*)0x7fff001fecda = t340;
    *(uint8_t*)0x7fff001fecd9 = t341;
    *(uint64_t*)0x7fff001fecd8 = v4098;

    // 0x180d585a7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t342;
    *(uint8_t*)0x7fff001fed6e = t343;
    *(uint8_t*)0x7fff001fed6d = t344;
    *(uint8_t*)0x7fff001fed6c = t345;
    *(uint8_t*)0x7fff001fed6b = t346;
    *(uint8_t*)0x7fff001fed6a = t347;
    *(uint8_t*)0x7fff001fed69 = t348;
    *(uint64_t*)0x7fff001fed68 = v4111;

    // 0x180d585b6: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v4124;

    // 0x180d585c5: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4137;

    // 0x180d58619: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x180d58681: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v4341;

    // 0x180d586a2: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4384;

    // 0x180d586ae: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x180d586e3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4373;

    // 0x180d586f6: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4491;

    // 0x180d58700: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v4509;

    // 0x180d58749: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4598;

    // 0x180d58755: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x180d58777: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4663;

    // 0x180d587cc: cmp rcx, rax
    *(bytes<0>*)<sym> = v4773;

    // 0x180d587d4: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d588c8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d588fc: mov qword ptr [r11 + rdx], r10
    *(uint64_t*)0x7fff001fed38 = v4150;

    // 0x180d5892c: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v4724;

    // 0x180d5894e: cmp rdx, rax
    *(bytes<0>*)<sym> = v5246;

    // 0x180d589a2: cmp rax, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d589c4: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5368;

    // 0x180d589df: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v5185;

    // 0x180d589fb: cmp rax, r10
    *(bytes<0>*)<sym> = v5476;

    // 0x180d58a02: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d58a1b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d58b9a: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v6064;

    // 0x180d58bdb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6151;

    // 0x180d58c2a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6225;

    // 0x180d58c54: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6281;

    // 0x180d58c99: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v6368;

    // 0x180d58ce3: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6455;

    // 0x180d58cf9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6484;

    // 0x180d58d29: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v6553;

    // 0x180d58db6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6715;

    // 0x180d58dc3: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6733;

    // 0x180d58e08: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6815;

    // 0x180d58e12: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180d58e68: mov dword ptr [rbp - 0x9c], r9d
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180d58ee8: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v7090;

    // 0x180d58ef5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7110;

    // 0x180d58f4b: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v7219;

    // 0x180d58f63: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7241;

    // 0x180d58fb3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7375;

    // 0x180d58fba: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7399;

    // 0x180d58fd5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7437;

    // 0x180d58fe9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7468;

    // 0x180d58ff0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7485;

    // 0x180d5900e: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x180d59029: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x180d59039: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v7589;

    // 0x180d5906e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t363;
    *(uint8_t*)0x7fff001fed9e = t364;
    *(uint8_t*)0x7fff001fed9d = t365;
    *(uint8_t*)0x7fff001fed9c = t366;
    *(uint8_t*)0x7fff001fed9b = t367;
    *(uint8_t*)0x7fff001fed9a = t368;
    *(uint8_t*)0x7fff001fed99 = t369;
    *(uint64_t*)0x7fff001fed98 = v7640;

    // 0x180d592da: mov qword ptr [rax], r13
    *(uint64_t*)0x7fff001fee40 = v8311;

    // 0x180d592e1: mov qword ptr [rax + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t370;
    *(uint8_t*)0x7fff001fee7e = t371;
    *(uint8_t*)0x7fff001fee7d = t372;
    *(uint8_t*)0x7fff001fee7c = t373;
    *(uint8_t*)0x7fff001fee7b = t374;
    *(uint8_t*)0x7fff001fee7a = t375;
    *(uint8_t*)0x7fff001fee79 = t376;
    *(uint64_t*)0x7fff001fee78 = v8324;

    // 0x180d592e5: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t377;
    *(uint8_t*)0x7fff001feebe = t378;
    *(uint8_t*)0x7fff001feebd = t379;
    *(uint8_t*)0x7fff001feebc = t380;
    *(uint8_t*)0x7fff001feebb = t381;
    *(uint8_t*)0x7fff001feeba = t382;
    *(uint8_t*)0x7fff001feeb9 = t383;
    *(uint64_t*)0x7fff001feeb8 = v7863;

    // 0x180d592e9: mov qword ptr [rax + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
    *(uint64_t*)0x7fff001feec0 = v7987;

    // 0x180d592f0: mov qword ptr [rax + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t391;
    *(uint8_t*)0x7fff001fef0e = t392;
    *(uint8_t*)0x7fff001fef0d = t393;
    *(uint8_t*)0x7fff001fef0c = t394;
    *(uint8_t*)0x7fff001fef0b = t395;
    *(uint8_t*)0x7fff001fef0a = t396;
    *(uint8_t*)0x7fff001fef09 = t397;
    *(uint64_t*)0x7fff001fef08 = v8047;

    // 0x180d592f7: mov qword ptr [rax + 0xf8], r11
    *(uint64_t*)0x7fff001fef38 = v8131;

    // 0x180d592fe: mov qword ptr [rax + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v8192;

    // 0x180d59305: mov qword ptr [rax + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
    *(uint64_t*)0x7fff001fef78 = v8273;

    // 0x180d5933d: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8464;

    // 0x180d59417: mov qword ptr [r8 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8670;

    // 0x180d5941e: mov qword ptr [r8 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8689;

    // 0x180d594cc: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8889;

    // 0x180ea6559: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v9110;

    // 0x180ea6568: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9137;

    // 0x180ea6574: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9150;

    // 0x180ea6597: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd209b163b3700a1;

    // 0x180ea65aa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd209b163b3700a2;

    // 0x180ea65d8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9205;

    // 0x180ea65e8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x9dafb57464423874;

    // 0x180ea660a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t412;
    *(uint8_t*)0x7fff001fee0e = t413;
    *(uint8_t*)0x7fff001fee0d = t414;
    *(uint8_t*)0x7fff001fee0c = t415;
    *(uint8_t*)0x7fff001fee0b = t416;
    *(uint8_t*)0x7fff001fee0a = t417;
    *(uint8_t*)0x7fff001fee09 = t418;
    *(uint64_t*)0x7fff001fee08 = v9275;

    // 0x180ea6629: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t419;
    *(uint8_t*)0x7fff001fed26 = t420;
    *(uint8_t*)0x7fff001fed25 = t421;
    *(uint8_t*)0x7fff001fed24 = t422;
    *(uint8_t*)0x7fff001fed23 = t423;
    *(uint8_t*)0x7fff001fed22 = t424;
    *(uint8_t*)0x7fff001fed21 = t425;
    *(uint64_t*)0x7fff001fed20 = v9335;

    // 0x180ea6638: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9356;

    // 0x180ea6646: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9273;

    // 0x180ea6652: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t426;
    *(uint8_t*)0x7fff001fed1e = t427;
    *(uint8_t*)0x7fff001fed1d = t428;
    *(uint8_t*)0x7fff001fed1c = t429;
    *(uint8_t*)0x7fff001fed1b = t430;
    *(uint8_t*)0x7fff001fed1a = t431;
    *(uint8_t*)0x7fff001fed19 = t432;
    *(uint64_t*)0x7fff001fed18 = v9394;

    // 0x180ea666a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v9409;

    // 0x180ea6676: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v9422;

    // 0x180ea6682: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t447;
    *(uint8_t*)0x7fff001fecf6 = t448;
    *(uint8_t*)0x7fff001fecf5 = t449;
    *(uint8_t*)0x7fff001fecf4 = t450;
    *(uint8_t*)0x7fff001fecf3 = t451;
    *(uint8_t*)0x7fff001fecf2 = t452;
    *(uint8_t*)0x7fff001fecf1 = t453;
    *(uint64_t*)0x7fff001fecf0 = v9435;

    // 0x180ea6691: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v9448;

    // 0x180ea66a0: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9461;

    // 0x180ea66af: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t454;
    *(uint8_t*)0x7fff001fecd6 = t455;
    *(uint8_t*)0x7fff001fecd5 = t456;
    *(uint8_t*)0x7fff001fecd4 = t457;
    *(uint8_t*)0x7fff001fecd3 = t458;
    *(uint8_t*)0x7fff001fecd2 = t459;
    *(uint8_t*)0x7fff001fecd1 = t460;
    *(uint64_t*)0x7fff001fecd0 = v9474;

    // 0x180ea66c6: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v9489;

    // 0x180ea66d5: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v9502;

    // 0x180ea6700: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9517;

    // 0x180ea6708: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v9554;

    // 0x180ea6713: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ea672d: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v9624;

    // 0x180ea6734: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea67e5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9848;

    // 0x180ea67e9: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v9100;

    // 0x180ea6801: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v9887;

    // 0x180ea681e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea6825: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x180ea6835: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9487;

    // 0x180ea686b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea6872: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v10037;

    // 0x180ea68b5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea68c4: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x180ea68d8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa5de2b9f9b9c16a9;

    // 0x180ea68db: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ea68eb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa5de2b9f9b9c16aa;

    // 0x180ea68f8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10184;

    // 0x180ea6926: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180ea696b: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v10307;

    // 0x180ea6983: mov qword ptr [rdx + rsi], r9
    *(uint64_t*)0x7fff001fecb0 = v10307;

    // 0x180ea69af: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v10402;

    // 0x180ea69bd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9163;

    // 0x180ea69d8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10447;

    // 0x180ea69fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x69;
    *(uint8_t*)0x7fff001fed6e = 0x34;
    *(uint8_t*)0x7fff001fed6d = 0xbd;
    *(uint8_t*)0x7fff001fed6c = 0x13;
    *(uint8_t*)0x7fff001fed6b = 0x89;
    *(uint8_t*)0x7fff001fed6a = 0xa8;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v10493;

    // 0x180ea6a1f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10536;

    // 0x180ea6a4c: cmp rbx, rdx
    *(bytes<0>*)<sym> = v10564;

    // 0x180ea6a75: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t461;
    *(uint8_t*)0x7fff001fed56 = t462;
    *(uint8_t*)0x7fff001fed55 = t463;
    *(uint8_t*)0x7fff001fed54 = t464;
    *(uint8_t*)0x7fff001fed53 = t465;
    *(uint8_t*)0x7fff001fed52 = t466;
    *(uint8_t*)0x7fff001fed51 = t467;
    *(uint64_t*)0x7fff001fed50 = v10647;

    // 0x180ea6ac7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xa2;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0x92;
    *(uint8_t*)0x7fff001fed7b = 0x92;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v10738;

    // 0x180ea6b86: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10957;

    // 0x180ea6b98: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t468;
    *(uint8_t*)0x7fff001fed06 = t469;
    *(uint8_t*)0x7fff001fed05 = t470;
    *(uint8_t*)0x7fff001fed04 = t471;
    *(uint8_t*)0x7fff001fed03 = t472;
    *(uint8_t*)0x7fff001fed02 = t473;
    *(uint8_t*)0x7fff001fed01 = t474;
    *(uint64_t*)0x7fff001fed00 = v10988;

    // 0x180ea6bed: cmp r11, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x180ea6bf8: and ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x180ea6bfd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t477;
    *(uint8_t*)0x7fff001fed16 = t478;
    *(uint8_t*)0x7fff001fed15 = t479;
    *(uint8_t*)0x7fff001fed14 = t480;
    *(uint8_t*)0x7fff001fed13 = t481;
    *(uint8_t*)0x7fff001fed12 = t482;
    *(uint8_t*)0x7fff001fed11 = t483;
    *(uint64_t*)0x7fff001fed10 = v11105;

    // 0x180ea6c33: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v11176;

    // 0x180ea6c4a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11204;

    // 0x180ea6c7b: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v11264;

    // 0x180ea6cf5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t484;
    *(uint8_t*)0x7fff001fed8e = t485;
    *(uint8_t*)0x7fff001fed8d = t486;
    *(uint8_t*)0x7fff001fed8c = t487;
    *(uint8_t*)0x7fff001fed8b = t488;
    *(uint8_t*)0x7fff001fed8a = t489;
    *(uint8_t*)0x7fff001fed89 = t490;
    *(uint64_t*)0x7fff001fed88 = v11407;

    // 0x180ea6d60: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v11527;

    // 0x180ea6d81: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t498;
    *(uint8_t*)0x7fff001fed96 = t499;
    *(uint8_t*)0x7fff001fed95 = t500;
    *(uint8_t*)0x7fff001fed94 = t501;
    *(uint8_t*)0x7fff001fed93 = t502;
    *(uint8_t*)0x7fff001fed92 = t503;
    *(uint8_t*)0x7fff001fed91 = t504;
    *(uint64_t*)0x7fff001fed90 = v11567;

    // 0x180ea6d8e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10694;

    // 0x180ea6da8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11619;

    // 0x180ea6def: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t505;
    *(uint8_t*)0x7fff001fed4e = t506;
    *(uint8_t*)0x7fff001fed4d = t507;
    *(uint8_t*)0x7fff001fed4c = t508;
    *(uint8_t*)0x7fff001fed4b = t509;
    *(uint8_t*)0x7fff001fed4a = t510;
    *(uint8_t*)0x7fff001fed49 = t511;
    *(uint64_t*)0x7fff001fed48 = v11712;

    // 0x180ea6dfc: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t512;
    *(uint8_t*)0x7fff001feda6 = t513;
    *(uint8_t*)0x7fff001feda5 = t514;
    *(uint8_t*)0x7fff001feda4 = t515;
    *(uint8_t*)0x7fff001feda3 = t516;
    *(uint8_t*)0x7fff001feda2 = t517;
    *(uint8_t*)0x7fff001feda1 = t518;
    *(uint64_t*)0x7fff001feda0 = v11328;

    // 0x180ea6ebe: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11956;

    // 0x180ea6eec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12011;

    // 0x180ea6f2f: mov qword ptr [rcx + r14], r12
    *(uint64_t*)0x7fff001fecb0 = v12079;

    // 0x180ea6f41: mov qword ptr [rbx + r14], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xa2;
    *(uint8_t*)0x7fff001fecb6 = 0xf4;
    *(uint8_t*)0x7fff001fecb5 = 0x4a;
    *(uint8_t*)0x7fff001fecb4 = 0x92;
    *(uint8_t*)0x7fff001fecb3 = 0x92;
    *(uint8_t*)0x7fff001fecb2 = 0x78;
    *(uint8_t*)0x7fff001fecb1 = 0x40;
    *(uint64_t*)0x7fff001fecb0 = v12094;

    // 0x180ea6f5f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3fad9eb2da06452d;

    // 0x180ea6fd1: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v12155;

    // 0x180ea6fdc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v12305;

    // 0x180ea7017: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea701e: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea704b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea7051: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea7060: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea71be: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v12949;

    // 0x180ea71c2: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t533;
    *(uint8_t*)0x7fff001fee7e = t534;
    *(uint8_t*)0x7fff001fee7d = t535;
    *(uint8_t*)0x7fff001fee7c = t536;
    *(uint8_t*)0x7fff001fee7b = t537;
    *(uint8_t*)0x7fff001fee7a = t538;
    *(uint8_t*)0x7fff001fee79 = t539;
    *(uint64_t*)0x7fff001fee78 = v12614;

    // 0x180ea71c7: mov qword ptr [r12 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v12790;

    // 0x180ea71cc: mov qword ptr [r12 + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v12910;

    // 0x180ea71ea: movzx ecx, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x180ea71fb: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t542;
    *(uint8_t*)0x7fff001feefe = t543;
    *(uint8_t*)0x7fff001feefd = t544;
    *(uint8_t*)0x7fff001feefc = t545;
    *(uint8_t*)0x7fff001feefb = t546;
    *(uint8_t*)0x7fff001feefa = t547;
    *(uint8_t*)0x7fff001feef9 = t548;
    *(uint64_t*)0x7fff001feef8 = v13032;

    // 0x180ea7226: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v13067;

    // 0x180ea72ba: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v13217;

    // 0x180ea732b: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v13337;

    // 0x180ea7411: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t556;
    *(uint8_t*)0x7fff001fef7e = t557;
    *(uint8_t*)0x7fff001fef7d = t558;
    *(uint8_t*)0x7fff001fef7c = t559;
    *(uint8_t*)0x7fff001fef7b = t560;
    *(uint8_t*)0x7fff001fef7a = t561;
    *(uint8_t*)0x7fff001fef79 = t562;
    *(uint64_t*)0x7fff001fef78 = v13622;

    // 0x180ea7501: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13803;

    // 0x180ea7528: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v13986;

    // 0x180ea7530: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v13973;

    // 0x180ea75b8: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14138;

    // 0x180ea75db: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14165;

    // 0x180ea75fe: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14192;

    // 0x180ea7634: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t563;
    *(uint8_t*)0x7fff001feff6 = t564;
    *(uint8_t*)0x7fff001feff5 = t565;
    *(uint8_t*)0x7fff001feff4 = t566;
    *(uint8_t*)0x7fff001feff3 = t567;
    *(uint8_t*)0x7fff001feff2 = t568;
    *(uint8_t*)0x7fff001feff1 = t569;
    *(uint64_t*)0x7fff001feff0 = v14247;

    // 0x1804064b3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1804064b8;

    // 0x1804064c0: call 0x180032ba6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1804064c5;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v14526;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v14530;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14540;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x61;
    *(uint8_t*)0x7fff001fefd6 = 0x9;
    *(uint8_t*)0x7fff001fefd5 = 0xf0;
    *(uint8_t*)0x7fff001fefd4 = 0xcd;
    *(uint8_t*)0x7fff001fefd3 = 0x39;
    *(uint8_t*)0x7fff001fefd2 = 0x87;
    *(uint8_t*)0x7fff001fefd1 = 0x42;
    *(uint64_t*)0x7fff001fefd0 = v14546;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fefcf = t591;
    *(uint8_t*)0x7fff001fefce = t592;
    *(uint8_t*)0x7fff001fefcd = t593;
    *(uint8_t*)0x7fff001fefcc = t594;
    *(uint8_t*)0x7fff001fefcb = t595;
    *(uint8_t*)0x7fff001fefca = t596;
    *(uint8_t*)0x7fff001fefc9 = t597;
    *(uint64_t*)0x7fff001fefc8 = v14504;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fefc7 = t598;
    *(uint8_t*)0x7fff001fefc6 = t599;
    *(uint8_t*)0x7fff001fefc5 = t600;
    *(uint8_t*)0x7fff001fefc4 = t601;
    *(uint8_t*)0x7fff001fefc3 = t602;
    *(uint8_t*)0x7fff001fefc2 = t603;
    *(uint8_t*)0x7fff001fefc1 = t604;
    *(uint64_t*)0x7fff001fefc0 = v14538;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x3;
    *(uint8_t*)0x7fff001fef99 = 0x2c;
    *(uint64_t*)0x7fff001fef98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x80;
    *(uint8_t*)0x7fff001fef92 = 0x3;
    *(uint8_t*)0x7fff001fef91 = 0x2b;
    *(uint64_t*)0x7fff001fef90 = v14810;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14795;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fef87 = t584;
    *(uint8_t*)0x7fff001fef86 = t585;
    *(uint8_t*)0x7fff001fef85 = t586;
    *(uint8_t*)0x7fff001fef84 = t587;
    *(uint8_t*)0x7fff001fef83 = t588;
    *(uint8_t*)0x7fff001fef82 = t589;
    *(uint8_t*)0x7fff001fef81 = t590;
    *(uint64_t*)0x7fff001fef80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x18;
    *(uint8_t*)0x7fff001fef79 = 0x5f;
    *(uint64_t*)0x7fff001fef78 = v14826;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fef77 = 0x3d;
    *(uint8_t*)0x7fff001fef76 = 0xba;
    *(uint8_t*)0x7fff001fef75 = 0xe1;
    *(uint8_t*)0x7fff001fef74 = 0x58;
    *(uint8_t*)0x7fff001fef73 = 0x2e;
    *(uint8_t*)0x7fff001fef72 = 0x83;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint64_t*)0x7fff001fef70 = v14674;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14720;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fef67 = 0x81;
    *(uint8_t*)0x7fff001fef66 = 0xaf;
    *(uint8_t*)0x7fff001fef65 = 0x6d;
    *(uint8_t*)0x7fff001fef64 = 0xbf;
    *(uint8_t*)0x7fff001fef63 = 0x49;
    *(uint8_t*)0x7fff001fef62 = 0x21;
    *(uint8_t*)0x7fff001fef61 = 0x46;
    *(uint64_t*)0x7fff001fef60 = v14780;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0x2c;
    *(uint64_t*)0x7fff001fef38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x3;
    *(uint8_t*)0x7fff001fef31 = 0x2b;
    *(uint64_t*)0x7fff001fef30 = v15078;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v15063;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fef27 = t584;
    *(uint8_t*)0x7fff001fef26 = t585;
    *(uint8_t*)0x7fff001fef25 = t586;
    *(uint8_t*)0x7fff001fef24 = t587;
    *(uint8_t*)0x7fff001fef23 = t588;
    *(uint8_t*)0x7fff001fef22 = t589;
    *(uint8_t*)0x7fff001fef21 = t590;
    *(uint64_t*)0x7fff001fef20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x18;
    *(uint8_t*)0x7fff001fef19 = 0x5f;
    *(uint64_t*)0x7fff001fef18 = v15094;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fef17 = 0x3d;
    *(uint8_t*)0x7fff001fef16 = 0xba;
    *(uint8_t*)0x7fff001fef15 = 0xe1;
    *(uint8_t*)0x7fff001fef14 = 0x58;
    *(uint8_t*)0x7fff001fef13 = 0x2e;
    *(uint8_t*)0x7fff001fef12 = 0x83;
    *(uint8_t*)0x7fff001fef11 = 0x6;
    *(uint64_t*)0x7fff001fef10 = v14942;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14988;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fef07 = 0x81;
    *(uint8_t*)0x7fff001fef06 = 0xaf;
    *(uint8_t*)0x7fff001fef05 = 0x6d;
    *(uint8_t*)0x7fff001fef04 = 0xbf;
    *(uint8_t*)0x7fff001fef03 = 0x49;
    *(uint8_t*)0x7fff001fef02 = 0x21;
    *(uint8_t*)0x7fff001fef01 = 0x46;
    *(uint64_t*)0x7fff001fef00 = v15048;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x80;
    *(uint8_t*)0x7fff001feeda = 0x3;
    *(uint8_t*)0x7fff001feed9 = 0x2c;
    *(uint64_t*)0x7fff001feed8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x3;
    *(uint8_t*)0x7fff001feed1 = 0x2b;
    *(uint64_t*)0x7fff001feed0 = v15346;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15331;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feec7 = t584;
    *(uint8_t*)0x7fff001feec6 = t585;
    *(uint8_t*)0x7fff001feec5 = t586;
    *(uint8_t*)0x7fff001feec4 = t587;
    *(uint8_t*)0x7fff001feec3 = t588;
    *(uint8_t*)0x7fff001feec2 = t589;
    *(uint8_t*)0x7fff001feec1 = t590;
    *(uint64_t*)0x7fff001feec0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x18;
    *(uint8_t*)0x7fff001feeb9 = 0x5f;
    *(uint64_t*)0x7fff001feeb8 = v15362;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feeb7 = 0x3d;
    *(uint8_t*)0x7fff001feeb6 = 0xba;
    *(uint8_t*)0x7fff001feeb5 = 0xe1;
    *(uint8_t*)0x7fff001feeb4 = 0x58;
    *(uint8_t*)0x7fff001feeb3 = 0x2e;
    *(uint8_t*)0x7fff001feeb2 = 0x83;
    *(uint8_t*)0x7fff001feeb1 = 0x6;
    *(uint64_t*)0x7fff001feeb0 = v15210;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v15256;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feea7 = 0x81;
    *(uint8_t*)0x7fff001feea6 = 0xaf;
    *(uint8_t*)0x7fff001feea5 = 0x6d;
    *(uint8_t*)0x7fff001feea4 = 0xbf;
    *(uint8_t*)0x7fff001feea3 = 0x49;
    *(uint8_t*)0x7fff001feea2 = 0x21;
    *(uint8_t*)0x7fff001feea1 = 0x46;
    *(uint64_t*)0x7fff001feea0 = v15316;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x3;
    *(uint8_t*)0x7fff001fee79 = 0x2c;
    *(uint64_t*)0x7fff001fee78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3;
    *(uint8_t*)0x7fff001fee71 = 0x2b;
    *(uint64_t*)0x7fff001fee70 = v15614;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v15599;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fee67 = t584;
    *(uint8_t*)0x7fff001fee66 = t585;
    *(uint8_t*)0x7fff001fee65 = t586;
    *(uint8_t*)0x7fff001fee64 = t587;
    *(uint8_t*)0x7fff001fee63 = t588;
    *(uint8_t*)0x7fff001fee62 = t589;
    *(uint8_t*)0x7fff001fee61 = t590;
    *(uint64_t*)0x7fff001fee60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x80;
    *(uint8_t*)0x7fff001fee5a = 0x18;
    *(uint8_t*)0x7fff001fee59 = 0x5f;
    *(uint64_t*)0x7fff001fee58 = v15630;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fee57 = 0x3d;
    *(uint8_t*)0x7fff001fee56 = 0xba;
    *(uint8_t*)0x7fff001fee55 = 0xe1;
    *(uint8_t*)0x7fff001fee54 = 0x58;
    *(uint8_t*)0x7fff001fee53 = 0x2e;
    *(uint8_t*)0x7fff001fee52 = 0x83;
    *(uint8_t*)0x7fff001fee51 = 0x6;
    *(uint64_t*)0x7fff001fee50 = v15478;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15524;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0xaf;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0x46;
    *(uint64_t*)0x7fff001fee40 = v15584;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0x3;
    *(uint8_t*)0x7fff001fee19 = 0x2c;
    *(uint64_t*)0x7fff001fee18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x80;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v15882;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15867;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0x5f;
    *(uint64_t*)0x7fff001fedf8 = v15898;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fedf7 = 0x3d;
    *(uint8_t*)0x7fff001fedf6 = 0xba;
    *(uint8_t*)0x7fff001fedf5 = 0xe1;
    *(uint8_t*)0x7fff001fedf4 = 0x58;
    *(uint8_t*)0x7fff001fedf3 = 0x2e;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x6;
    *(uint64_t*)0x7fff001fedf0 = v15746;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15792;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fede7 = 0x81;
    *(uint8_t*)0x7fff001fede6 = 0xaf;
    *(uint8_t*)0x7fff001fede5 = 0x6d;
    *(uint8_t*)0x7fff001fede4 = 0xbf;
    *(uint8_t*)0x7fff001fede3 = 0x49;
    *(uint8_t*)0x7fff001fede2 = 0x21;
    *(uint8_t*)0x7fff001fede1 = 0x46;
    *(uint64_t*)0x7fff001fede0 = v15852;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0x3;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x3;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v16150;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16135;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feda7 = t584;
    *(uint8_t*)0x7fff001feda6 = t585;
    *(uint8_t*)0x7fff001feda5 = t586;
    *(uint8_t*)0x7fff001feda4 = t587;
    *(uint8_t*)0x7fff001feda3 = t588;
    *(uint8_t*)0x7fff001feda2 = t589;
    *(uint8_t*)0x7fff001feda1 = t590;
    *(uint64_t*)0x7fff001feda0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x18;
    *(uint8_t*)0x7fff001fed99 = 0x5f;
    *(uint64_t*)0x7fff001fed98 = v16166;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fed97 = 0x3d;
    *(uint8_t*)0x7fff001fed96 = 0xba;
    *(uint8_t*)0x7fff001fed95 = 0xe1;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0x2e;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x6;
    *(uint64_t*)0x7fff001fed90 = v16014;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16060;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fed87 = 0x81;
    *(uint8_t*)0x7fff001fed86 = 0xaf;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0x49;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v16120;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x3;
    *(uint8_t*)0x7fff001fed59 = 0x2c;
    *(uint64_t*)0x7fff001fed58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0x2b;
    *(uint64_t*)0x7fff001fed50 = v16418;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16403;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fed47 = t584;
    *(uint8_t*)0x7fff001fed46 = t585;
    *(uint8_t*)0x7fff001fed45 = t586;
    *(uint8_t*)0x7fff001fed44 = t587;
    *(uint8_t*)0x7fff001fed43 = t588;
    *(uint8_t*)0x7fff001fed42 = t589;
    *(uint8_t*)0x7fff001fed41 = t590;
    *(uint64_t*)0x7fff001fed40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x5f;
    *(uint64_t*)0x7fff001fed38 = v16434;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fed37 = 0x3d;
    *(uint8_t*)0x7fff001fed36 = 0xba;
    *(uint8_t*)0x7fff001fed35 = 0xe1;
    *(uint8_t*)0x7fff001fed34 = 0x58;
    *(uint8_t*)0x7fff001fed33 = 0x2e;
    *(uint8_t*)0x7fff001fed32 = 0x83;
    *(uint8_t*)0x7fff001fed31 = 0x6;
    *(uint64_t*)0x7fff001fed30 = v16282;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16328;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fed27 = 0x81;
    *(uint8_t*)0x7fff001fed26 = 0xaf;
    *(uint8_t*)0x7fff001fed25 = 0x6d;
    *(uint8_t*)0x7fff001fed24 = 0xbf;
    *(uint8_t*)0x7fff001fed23 = 0x49;
    *(uint8_t*)0x7fff001fed22 = 0x21;
    *(uint8_t*)0x7fff001fed21 = 0x46;
    *(uint64_t*)0x7fff001fed20 = v16388;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x80;
    *(uint8_t*)0x7fff001fecfa = 0x3;
    *(uint8_t*)0x7fff001fecf9 = 0x2c;
    *(uint64_t*)0x7fff001fecf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x80;
    *(uint8_t*)0x7fff001fecf2 = 0x3;
    *(uint8_t*)0x7fff001fecf1 = 0x2b;
    *(uint64_t*)0x7fff001fecf0 = v16686;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16671;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fece7 = t584;
    *(uint8_t*)0x7fff001fece6 = t585;
    *(uint8_t*)0x7fff001fece5 = t586;
    *(uint8_t*)0x7fff001fece4 = t587;
    *(uint8_t*)0x7fff001fece3 = t588;
    *(uint8_t*)0x7fff001fece2 = t589;
    *(uint8_t*)0x7fff001fece1 = t590;
    *(uint64_t*)0x7fff001fece0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x18;
    *(uint8_t*)0x7fff001fecd9 = 0x5f;
    *(uint64_t*)0x7fff001fecd8 = v16702;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fecd7 = 0x3d;
    *(uint8_t*)0x7fff001fecd6 = 0xba;
    *(uint8_t*)0x7fff001fecd5 = 0xe1;
    *(uint8_t*)0x7fff001fecd4 = 0x58;
    *(uint8_t*)0x7fff001fecd3 = 0x2e;
    *(uint8_t*)0x7fff001fecd2 = 0x83;
    *(uint8_t*)0x7fff001fecd1 = 0x6;
    *(uint64_t*)0x7fff001fecd0 = v16550;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16596;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fecc7 = 0x81;
    *(uint8_t*)0x7fff001fecc6 = 0xaf;
    *(uint8_t*)0x7fff001fecc5 = 0x6d;
    *(uint8_t*)0x7fff001fecc4 = 0xbf;
    *(uint8_t*)0x7fff001fecc3 = 0x49;
    *(uint8_t*)0x7fff001fecc2 = 0x21;
    *(uint8_t*)0x7fff001fecc1 = 0x46;
    *(uint64_t*)0x7fff001fecc0 = v16656;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x80;
    *(uint8_t*)0x7fff001fec9a = 0x3;
    *(uint8_t*)0x7fff001fec99 = 0x2c;
    *(uint64_t*)0x7fff001fec98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x80;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0x2b;
    *(uint64_t*)0x7fff001fec90 = v16954;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16939;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fec87 = t584;
    *(uint8_t*)0x7fff001fec86 = t585;
    *(uint8_t*)0x7fff001fec85 = t586;
    *(uint8_t*)0x7fff001fec84 = t587;
    *(uint8_t*)0x7fff001fec83 = t588;
    *(uint8_t*)0x7fff001fec82 = t589;
    *(uint8_t*)0x7fff001fec81 = t590;
    *(uint64_t*)0x7fff001fec80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x80;
    *(uint8_t*)0x7fff001fec7a = 0x18;
    *(uint8_t*)0x7fff001fec79 = 0x5f;
    *(uint64_t*)0x7fff001fec78 = v16970;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fec77 = 0x3d;
    *(uint8_t*)0x7fff001fec76 = 0xba;
    *(uint8_t*)0x7fff001fec75 = 0xe1;
    *(uint8_t*)0x7fff001fec74 = 0x58;
    *(uint8_t*)0x7fff001fec73 = 0x2e;
    *(uint8_t*)0x7fff001fec72 = 0x83;
    *(uint8_t*)0x7fff001fec71 = 0x6;
    *(uint64_t*)0x7fff001fec70 = v16818;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16864;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fec67 = 0x81;
    *(uint8_t*)0x7fff001fec66 = 0xaf;
    *(uint8_t*)0x7fff001fec65 = 0x6d;
    *(uint8_t*)0x7fff001fec64 = 0xbf;
    *(uint8_t*)0x7fff001fec63 = 0x49;
    *(uint8_t*)0x7fff001fec62 = 0x21;
    *(uint8_t*)0x7fff001fec61 = 0x46;
    *(uint64_t*)0x7fff001fec60 = v16924;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x80;
    *(uint8_t*)0x7fff001fec3a = 0x3;
    *(uint8_t*)0x7fff001fec39 = 0x2c;
    *(uint64_t*)0x7fff001fec38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x80;
    *(uint8_t*)0x7fff001fec32 = 0x3;
    *(uint8_t*)0x7fff001fec31 = 0x2b;
    *(uint64_t*)0x7fff001fec30 = v17222;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17207;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fec27 = t584;
    *(uint8_t*)0x7fff001fec26 = t585;
    *(uint8_t*)0x7fff001fec25 = t586;
    *(uint8_t*)0x7fff001fec24 = t587;
    *(uint8_t*)0x7fff001fec23 = t588;
    *(uint8_t*)0x7fff001fec22 = t589;
    *(uint8_t*)0x7fff001fec21 = t590;
    *(uint64_t*)0x7fff001fec20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x80;
    *(uint8_t*)0x7fff001fec1a = 0x18;
    *(uint8_t*)0x7fff001fec19 = 0x5f;
    *(uint64_t*)0x7fff001fec18 = v17238;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fec17 = 0x3d;
    *(uint8_t*)0x7fff001fec16 = 0xba;
    *(uint8_t*)0x7fff001fec15 = 0xe1;
    *(uint8_t*)0x7fff001fec14 = 0x58;
    *(uint8_t*)0x7fff001fec13 = 0x2e;
    *(uint8_t*)0x7fff001fec12 = 0x83;
    *(uint8_t*)0x7fff001fec11 = 0x6;
    *(uint64_t*)0x7fff001fec10 = v17086;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v17132;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fec07 = 0x81;
    *(uint8_t*)0x7fff001fec06 = 0xaf;
    *(uint8_t*)0x7fff001fec05 = 0x6d;
    *(uint8_t*)0x7fff001fec04 = 0xbf;
    *(uint8_t*)0x7fff001fec03 = 0x49;
    *(uint8_t*)0x7fff001fec02 = 0x21;
    *(uint8_t*)0x7fff001fec01 = 0x46;
    *(uint64_t*)0x7fff001fec00 = v17192;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x80;
    *(uint8_t*)0x7fff001febda = 0x3;
    *(uint8_t*)0x7fff001febd9 = 0x2c;
    *(uint64_t*)0x7fff001febd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x80;
    *(uint8_t*)0x7fff001febd2 = 0x3;
    *(uint8_t*)0x7fff001febd1 = 0x2b;
    *(uint64_t*)0x7fff001febd0 = v17490;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v17475;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001febc7 = t584;
    *(uint8_t*)0x7fff001febc6 = t585;
    *(uint8_t*)0x7fff001febc5 = t586;
    *(uint8_t*)0x7fff001febc4 = t587;
    *(uint8_t*)0x7fff001febc3 = t588;
    *(uint8_t*)0x7fff001febc2 = t589;
    *(uint8_t*)0x7fff001febc1 = t590;
    *(uint64_t*)0x7fff001febc0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint8_t*)0x7fff001febbb = 0x80;
    *(uint8_t*)0x7fff001febba = 0x18;
    *(uint8_t*)0x7fff001febb9 = 0x5f;
    *(uint64_t*)0x7fff001febb8 = v17506;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001febb7 = 0x3d;
    *(uint8_t*)0x7fff001febb6 = 0xba;
    *(uint8_t*)0x7fff001febb5 = 0xe1;
    *(uint8_t*)0x7fff001febb4 = 0x58;
    *(uint8_t*)0x7fff001febb3 = 0x2e;
    *(uint8_t*)0x7fff001febb2 = 0x83;
    *(uint8_t*)0x7fff001febb1 = 0x6;
    *(uint64_t*)0x7fff001febb0 = v17354;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v17400;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feba7 = 0x81;
    *(uint8_t*)0x7fff001feba6 = 0xaf;
    *(uint8_t*)0x7fff001feba5 = 0x6d;
    *(uint8_t*)0x7fff001feba4 = 0xbf;
    *(uint8_t*)0x7fff001feba3 = 0x49;
    *(uint8_t*)0x7fff001feba2 = 0x21;
    *(uint8_t*)0x7fff001feba1 = 0x46;
    *(uint64_t*)0x7fff001feba0 = v17460;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint8_t*)0x7fff001feb7b = 0x80;
    *(uint8_t*)0x7fff001feb7a = 0x3;
    *(uint8_t*)0x7fff001feb79 = 0x2c;
    *(uint64_t*)0x7fff001feb78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x1;
    *(uint8_t*)0x7fff001feb73 = 0x80;
    *(uint8_t*)0x7fff001feb72 = 0x3;
    *(uint8_t*)0x7fff001feb71 = 0x2b;
    *(uint64_t*)0x7fff001feb70 = v17758;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v17743;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feb67 = t584;
    *(uint8_t*)0x7fff001feb66 = t585;
    *(uint8_t*)0x7fff001feb65 = t586;
    *(uint8_t*)0x7fff001feb64 = t587;
    *(uint8_t*)0x7fff001feb63 = t588;
    *(uint8_t*)0x7fff001feb62 = t589;
    *(uint8_t*)0x7fff001feb61 = t590;
    *(uint64_t*)0x7fff001feb60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x80;
    *(uint8_t*)0x7fff001feb5a = 0x18;
    *(uint8_t*)0x7fff001feb59 = 0x5f;
    *(uint64_t*)0x7fff001feb58 = v17774;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feb57 = 0x3d;
    *(uint8_t*)0x7fff001feb56 = 0xba;
    *(uint8_t*)0x7fff001feb55 = 0xe1;
    *(uint8_t*)0x7fff001feb54 = 0x58;
    *(uint8_t*)0x7fff001feb53 = 0x2e;
    *(uint8_t*)0x7fff001feb52 = 0x83;
    *(uint8_t*)0x7fff001feb51 = 0x6;
    *(uint64_t*)0x7fff001feb50 = v17622;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v17668;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feb47 = 0x81;
    *(uint8_t*)0x7fff001feb46 = 0xaf;
    *(uint8_t*)0x7fff001feb45 = 0x6d;
    *(uint8_t*)0x7fff001feb44 = 0xbf;
    *(uint8_t*)0x7fff001feb43 = 0x49;
    *(uint8_t*)0x7fff001feb42 = 0x21;
    *(uint8_t*)0x7fff001feb41 = 0x46;
    *(uint64_t*)0x7fff001feb40 = v17728;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x1;
    *(uint8_t*)0x7fff001feb1b = 0x80;
    *(uint8_t*)0x7fff001feb1a = 0x3;
    *(uint8_t*)0x7fff001feb19 = 0x2c;
    *(uint64_t*)0x7fff001feb18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint8_t*)0x7fff001feb13 = 0x80;
    *(uint8_t*)0x7fff001feb12 = 0x3;
    *(uint8_t*)0x7fff001feb11 = 0x2b;
    *(uint64_t*)0x7fff001feb10 = v18026;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v18011;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feb07 = t584;
    *(uint8_t*)0x7fff001feb06 = t585;
    *(uint8_t*)0x7fff001feb05 = t586;
    *(uint8_t*)0x7fff001feb04 = t587;
    *(uint8_t*)0x7fff001feb03 = t588;
    *(uint8_t*)0x7fff001feb02 = t589;
    *(uint8_t*)0x7fff001feb01 = t590;
    *(uint64_t*)0x7fff001feb00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint8_t*)0x7fff001feafb = 0x80;
    *(uint8_t*)0x7fff001feafa = 0x18;
    *(uint8_t*)0x7fff001feaf9 = 0x5f;
    *(uint64_t*)0x7fff001feaf8 = v18042;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feaf7 = 0x3d;
    *(uint8_t*)0x7fff001feaf6 = 0xba;
    *(uint8_t*)0x7fff001feaf5 = 0xe1;
    *(uint8_t*)0x7fff001feaf4 = 0x58;
    *(uint8_t*)0x7fff001feaf3 = 0x2e;
    *(uint8_t*)0x7fff001feaf2 = 0x83;
    *(uint8_t*)0x7fff001feaf1 = 0x6;
    *(uint64_t*)0x7fff001feaf0 = v17890;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v17936;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feae7 = 0x81;
    *(uint8_t*)0x7fff001feae6 = 0xaf;
    *(uint8_t*)0x7fff001feae5 = 0x6d;
    *(uint8_t*)0x7fff001feae4 = 0xbf;
    *(uint8_t*)0x7fff001feae3 = 0x49;
    *(uint8_t*)0x7fff001feae2 = 0x21;
    *(uint8_t*)0x7fff001feae1 = 0x46;
    *(uint64_t*)0x7fff001feae0 = v17996;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x1;
    *(uint8_t*)0x7fff001feabb = 0x80;
    *(uint8_t*)0x7fff001feaba = 0x3;
    *(uint8_t*)0x7fff001feab9 = 0x2c;
    *(uint64_t*)0x7fff001feab8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x80;
    *(uint8_t*)0x7fff001feab2 = 0x3;
    *(uint8_t*)0x7fff001feab1 = 0x2b;
    *(uint64_t*)0x7fff001feab0 = v18294;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v18279;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feaa7 = t584;
    *(uint8_t*)0x7fff001feaa6 = t585;
    *(uint8_t*)0x7fff001feaa5 = t586;
    *(uint8_t*)0x7fff001feaa4 = t587;
    *(uint8_t*)0x7fff001feaa3 = t588;
    *(uint8_t*)0x7fff001feaa2 = t589;
    *(uint8_t*)0x7fff001feaa1 = t590;
    *(uint64_t*)0x7fff001feaa0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x1;
    *(uint8_t*)0x7fff001fea9b = 0x80;
    *(uint8_t*)0x7fff001fea9a = 0x18;
    *(uint8_t*)0x7fff001fea99 = 0x5f;
    *(uint64_t*)0x7fff001fea98 = v18310;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fea97 = 0x3d;
    *(uint8_t*)0x7fff001fea96 = 0xba;
    *(uint8_t*)0x7fff001fea95 = 0xe1;
    *(uint8_t*)0x7fff001fea94 = 0x58;
    *(uint8_t*)0x7fff001fea93 = 0x2e;
    *(uint8_t*)0x7fff001fea92 = 0x83;
    *(uint8_t*)0x7fff001fea91 = 0x6;
    *(uint64_t*)0x7fff001fea90 = v18158;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v18204;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fea87 = 0x81;
    *(uint8_t*)0x7fff001fea86 = 0xaf;
    *(uint8_t*)0x7fff001fea85 = 0x6d;
    *(uint8_t*)0x7fff001fea84 = 0xbf;
    *(uint8_t*)0x7fff001fea83 = 0x49;
    *(uint8_t*)0x7fff001fea82 = 0x21;
    *(uint8_t*)0x7fff001fea81 = 0x46;
    *(uint64_t*)0x7fff001fea80 = v18264;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x1;
    *(uint8_t*)0x7fff001fea5b = 0x80;
    *(uint8_t*)0x7fff001fea5a = 0x3;
    *(uint8_t*)0x7fff001fea59 = 0x2c;
    *(uint64_t*)0x7fff001fea58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x1;
    *(uint8_t*)0x7fff001fea53 = 0x80;
    *(uint8_t*)0x7fff001fea52 = 0x3;
    *(uint8_t*)0x7fff001fea51 = 0x2b;
    *(uint64_t*)0x7fff001fea50 = v18562;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v18547;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fea47 = t584;
    *(uint8_t*)0x7fff001fea46 = t585;
    *(uint8_t*)0x7fff001fea45 = t586;
    *(uint8_t*)0x7fff001fea44 = t587;
    *(uint8_t*)0x7fff001fea43 = t588;
    *(uint8_t*)0x7fff001fea42 = t589;
    *(uint8_t*)0x7fff001fea41 = t590;
    *(uint64_t*)0x7fff001fea40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x1;
    *(uint8_t*)0x7fff001fea3b = 0x80;
    *(uint8_t*)0x7fff001fea3a = 0x18;
    *(uint8_t*)0x7fff001fea39 = 0x5f;
    *(uint64_t*)0x7fff001fea38 = v18578;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fea37 = 0x3d;
    *(uint8_t*)0x7fff001fea36 = 0xba;
    *(uint8_t*)0x7fff001fea35 = 0xe1;
    *(uint8_t*)0x7fff001fea34 = 0x58;
    *(uint8_t*)0x7fff001fea33 = 0x2e;
    *(uint8_t*)0x7fff001fea32 = 0x83;
    *(uint8_t*)0x7fff001fea31 = 0x6;
    *(uint64_t*)0x7fff001fea30 = v18426;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v18472;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fea27 = 0x81;
    *(uint8_t*)0x7fff001fea26 = 0xaf;
    *(uint8_t*)0x7fff001fea25 = 0x6d;
    *(uint8_t*)0x7fff001fea24 = 0xbf;
    *(uint8_t*)0x7fff001fea23 = 0x49;
    *(uint8_t*)0x7fff001fea22 = 0x21;
    *(uint8_t*)0x7fff001fea21 = 0x46;
    *(uint64_t*)0x7fff001fea20 = v18532;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x1;
    *(uint8_t*)0x7fff001fe9fb = 0x80;
    *(uint8_t*)0x7fff001fe9fa = 0x3;
    *(uint8_t*)0x7fff001fe9f9 = 0x2c;
    *(uint64_t*)0x7fff001fe9f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x1;
    *(uint8_t*)0x7fff001fe9f3 = 0x80;
    *(uint8_t*)0x7fff001fe9f2 = 0x3;
    *(uint8_t*)0x7fff001fe9f1 = 0x2b;
    *(uint64_t*)0x7fff001fe9f0 = v18830;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v18815;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe9e7 = t584;
    *(uint8_t*)0x7fff001fe9e6 = t585;
    *(uint8_t*)0x7fff001fe9e5 = t586;
    *(uint8_t*)0x7fff001fe9e4 = t587;
    *(uint8_t*)0x7fff001fe9e3 = t588;
    *(uint8_t*)0x7fff001fe9e2 = t589;
    *(uint8_t*)0x7fff001fe9e1 = t590;
    *(uint64_t*)0x7fff001fe9e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x1;
    *(uint8_t*)0x7fff001fe9db = 0x80;
    *(uint8_t*)0x7fff001fe9da = 0x18;
    *(uint8_t*)0x7fff001fe9d9 = 0x5f;
    *(uint64_t*)0x7fff001fe9d8 = v18846;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe9d7 = 0x3d;
    *(uint8_t*)0x7fff001fe9d6 = 0xba;
    *(uint8_t*)0x7fff001fe9d5 = 0xe1;
    *(uint8_t*)0x7fff001fe9d4 = 0x58;
    *(uint8_t*)0x7fff001fe9d3 = 0x2e;
    *(uint8_t*)0x7fff001fe9d2 = 0x83;
    *(uint8_t*)0x7fff001fe9d1 = 0x6;
    *(uint64_t*)0x7fff001fe9d0 = v18694;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v18740;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe9c7 = 0x81;
    *(uint8_t*)0x7fff001fe9c6 = 0xaf;
    *(uint8_t*)0x7fff001fe9c5 = 0x6d;
    *(uint8_t*)0x7fff001fe9c4 = 0xbf;
    *(uint8_t*)0x7fff001fe9c3 = 0x49;
    *(uint8_t*)0x7fff001fe9c2 = 0x21;
    *(uint8_t*)0x7fff001fe9c1 = 0x46;
    *(uint64_t*)0x7fff001fe9c0 = v18800;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x80;
    *(uint8_t*)0x7fff001fe99a = 0x3;
    *(uint8_t*)0x7fff001fe999 = 0x2c;
    *(uint64_t*)0x7fff001fe998 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x1;
    *(uint8_t*)0x7fff001fe993 = 0x80;
    *(uint8_t*)0x7fff001fe992 = 0x3;
    *(uint8_t*)0x7fff001fe991 = 0x2b;
    *(uint64_t*)0x7fff001fe990 = v19098;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v19083;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe987 = t584;
    *(uint8_t*)0x7fff001fe986 = t585;
    *(uint8_t*)0x7fff001fe985 = t586;
    *(uint8_t*)0x7fff001fe984 = t587;
    *(uint8_t*)0x7fff001fe983 = t588;
    *(uint8_t*)0x7fff001fe982 = t589;
    *(uint8_t*)0x7fff001fe981 = t590;
    *(uint64_t*)0x7fff001fe980 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x1;
    *(uint8_t*)0x7fff001fe97b = 0x80;
    *(uint8_t*)0x7fff001fe97a = 0x18;
    *(uint8_t*)0x7fff001fe979 = 0x5f;
    *(uint64_t*)0x7fff001fe978 = v19114;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe977 = 0x3d;
    *(uint8_t*)0x7fff001fe976 = 0xba;
    *(uint8_t*)0x7fff001fe975 = 0xe1;
    *(uint8_t*)0x7fff001fe974 = 0x58;
    *(uint8_t*)0x7fff001fe973 = 0x2e;
    *(uint8_t*)0x7fff001fe972 = 0x83;
    *(uint8_t*)0x7fff001fe971 = 0x6;
    *(uint64_t*)0x7fff001fe970 = v18962;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v19008;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe967 = 0x81;
    *(uint8_t*)0x7fff001fe966 = 0xaf;
    *(uint8_t*)0x7fff001fe965 = 0x6d;
    *(uint8_t*)0x7fff001fe964 = 0xbf;
    *(uint8_t*)0x7fff001fe963 = 0x49;
    *(uint8_t*)0x7fff001fe962 = 0x21;
    *(uint8_t*)0x7fff001fe961 = 0x46;
    *(uint64_t*)0x7fff001fe960 = v19068;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x1;
    *(uint8_t*)0x7fff001fe93b = 0x80;
    *(uint8_t*)0x7fff001fe93a = 0x3;
    *(uint8_t*)0x7fff001fe939 = 0x2c;
    *(uint64_t*)0x7fff001fe938 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x1;
    *(uint8_t*)0x7fff001fe933 = 0x80;
    *(uint8_t*)0x7fff001fe932 = 0x3;
    *(uint8_t*)0x7fff001fe931 = 0x2b;
    *(uint64_t*)0x7fff001fe930 = v19366;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v19351;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe927 = t584;
    *(uint8_t*)0x7fff001fe926 = t585;
    *(uint8_t*)0x7fff001fe925 = t586;
    *(uint8_t*)0x7fff001fe924 = t587;
    *(uint8_t*)0x7fff001fe923 = t588;
    *(uint8_t*)0x7fff001fe922 = t589;
    *(uint8_t*)0x7fff001fe921 = t590;
    *(uint64_t*)0x7fff001fe920 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x1;
    *(uint8_t*)0x7fff001fe91b = 0x80;
    *(uint8_t*)0x7fff001fe91a = 0x18;
    *(uint8_t*)0x7fff001fe919 = 0x5f;
    *(uint64_t*)0x7fff001fe918 = v19382;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe917 = 0x3d;
    *(uint8_t*)0x7fff001fe916 = 0xba;
    *(uint8_t*)0x7fff001fe915 = 0xe1;
    *(uint8_t*)0x7fff001fe914 = 0x58;
    *(uint8_t*)0x7fff001fe913 = 0x2e;
    *(uint8_t*)0x7fff001fe912 = 0x83;
    *(uint8_t*)0x7fff001fe911 = 0x6;
    *(uint64_t*)0x7fff001fe910 = v19230;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v19276;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe907 = 0x81;
    *(uint8_t*)0x7fff001fe906 = 0xaf;
    *(uint8_t*)0x7fff001fe905 = 0x6d;
    *(uint8_t*)0x7fff001fe904 = 0xbf;
    *(uint8_t*)0x7fff001fe903 = 0x49;
    *(uint8_t*)0x7fff001fe902 = 0x21;
    *(uint8_t*)0x7fff001fe901 = 0x46;
    *(uint64_t*)0x7fff001fe900 = v19336;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x1;
    *(uint8_t*)0x7fff001fe8db = 0x80;
    *(uint8_t*)0x7fff001fe8da = 0x3;
    *(uint8_t*)0x7fff001fe8d9 = 0x2c;
    *(uint64_t*)0x7fff001fe8d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x1;
    *(uint8_t*)0x7fff001fe8d3 = 0x80;
    *(uint8_t*)0x7fff001fe8d2 = 0x3;
    *(uint8_t*)0x7fff001fe8d1 = 0x2b;
    *(uint64_t*)0x7fff001fe8d0 = v19634;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v19619;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe8c7 = t584;
    *(uint8_t*)0x7fff001fe8c6 = t585;
    *(uint8_t*)0x7fff001fe8c5 = t586;
    *(uint8_t*)0x7fff001fe8c4 = t587;
    *(uint8_t*)0x7fff001fe8c3 = t588;
    *(uint8_t*)0x7fff001fe8c2 = t589;
    *(uint8_t*)0x7fff001fe8c1 = t590;
    *(uint64_t*)0x7fff001fe8c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x1;
    *(uint8_t*)0x7fff001fe8bb = 0x80;
    *(uint8_t*)0x7fff001fe8ba = 0x18;
    *(uint8_t*)0x7fff001fe8b9 = 0x5f;
    *(uint64_t*)0x7fff001fe8b8 = v19650;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe8b7 = 0x3d;
    *(uint8_t*)0x7fff001fe8b6 = 0xba;
    *(uint8_t*)0x7fff001fe8b5 = 0xe1;
    *(uint8_t*)0x7fff001fe8b4 = 0x58;
    *(uint8_t*)0x7fff001fe8b3 = 0x2e;
    *(uint8_t*)0x7fff001fe8b2 = 0x83;
    *(uint8_t*)0x7fff001fe8b1 = 0x6;
    *(uint64_t*)0x7fff001fe8b0 = v19498;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v19544;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe8a7 = 0x81;
    *(uint8_t*)0x7fff001fe8a6 = 0xaf;
    *(uint8_t*)0x7fff001fe8a5 = 0x6d;
    *(uint8_t*)0x7fff001fe8a4 = 0xbf;
    *(uint8_t*)0x7fff001fe8a3 = 0x49;
    *(uint8_t*)0x7fff001fe8a2 = 0x21;
    *(uint8_t*)0x7fff001fe8a1 = 0x46;
    *(uint64_t*)0x7fff001fe8a0 = v19604;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x1;
    *(uint8_t*)0x7fff001fe87b = 0x80;
    *(uint8_t*)0x7fff001fe87a = 0x3;
    *(uint8_t*)0x7fff001fe879 = 0x2c;
    *(uint64_t*)0x7fff001fe878 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x1;
    *(uint8_t*)0x7fff001fe873 = 0x80;
    *(uint8_t*)0x7fff001fe872 = 0x3;
    *(uint8_t*)0x7fff001fe871 = 0x2b;
    *(uint64_t*)0x7fff001fe870 = v19902;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v19887;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe867 = t584;
    *(uint8_t*)0x7fff001fe866 = t585;
    *(uint8_t*)0x7fff001fe865 = t586;
    *(uint8_t*)0x7fff001fe864 = t587;
    *(uint8_t*)0x7fff001fe863 = t588;
    *(uint8_t*)0x7fff001fe862 = t589;
    *(uint8_t*)0x7fff001fe861 = t590;
    *(uint64_t*)0x7fff001fe860 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x1;
    *(uint8_t*)0x7fff001fe85b = 0x80;
    *(uint8_t*)0x7fff001fe85a = 0x18;
    *(uint8_t*)0x7fff001fe859 = 0x5f;
    *(uint64_t*)0x7fff001fe858 = v19918;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe857 = 0x3d;
    *(uint8_t*)0x7fff001fe856 = 0xba;
    *(uint8_t*)0x7fff001fe855 = 0xe1;
    *(uint8_t*)0x7fff001fe854 = 0x58;
    *(uint8_t*)0x7fff001fe853 = 0x2e;
    *(uint8_t*)0x7fff001fe852 = 0x83;
    *(uint8_t*)0x7fff001fe851 = 0x6;
    *(uint64_t*)0x7fff001fe850 = v19766;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v19812;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe847 = 0x81;
    *(uint8_t*)0x7fff001fe846 = 0xaf;
    *(uint8_t*)0x7fff001fe845 = 0x6d;
    *(uint8_t*)0x7fff001fe844 = 0xbf;
    *(uint8_t*)0x7fff001fe843 = 0x49;
    *(uint8_t*)0x7fff001fe842 = 0x21;
    *(uint8_t*)0x7fff001fe841 = 0x46;
    *(uint64_t*)0x7fff001fe840 = v19872;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x1;
    *(uint8_t*)0x7fff001fe81b = 0x80;
    *(uint8_t*)0x7fff001fe81a = 0x3;
    *(uint8_t*)0x7fff001fe819 = 0x2c;
    *(uint64_t*)0x7fff001fe818 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x1;
    *(uint8_t*)0x7fff001fe813 = 0x80;
    *(uint8_t*)0x7fff001fe812 = 0x3;
    *(uint8_t*)0x7fff001fe811 = 0x2b;
    *(uint64_t*)0x7fff001fe810 = v20170;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v20155;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe807 = t584;
    *(uint8_t*)0x7fff001fe806 = t585;
    *(uint8_t*)0x7fff001fe805 = t586;
    *(uint8_t*)0x7fff001fe804 = t587;
    *(uint8_t*)0x7fff001fe803 = t588;
    *(uint8_t*)0x7fff001fe802 = t589;
    *(uint8_t*)0x7fff001fe801 = t590;
    *(uint64_t*)0x7fff001fe800 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x1;
    *(uint8_t*)0x7fff001fe7fb = 0x80;
    *(uint8_t*)0x7fff001fe7fa = 0x18;
    *(uint8_t*)0x7fff001fe7f9 = 0x5f;
    *(uint64_t*)0x7fff001fe7f8 = v20186;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe7f7 = 0x3d;
    *(uint8_t*)0x7fff001fe7f6 = 0xba;
    *(uint8_t*)0x7fff001fe7f5 = 0xe1;
    *(uint8_t*)0x7fff001fe7f4 = 0x58;
    *(uint8_t*)0x7fff001fe7f3 = 0x2e;
    *(uint8_t*)0x7fff001fe7f2 = 0x83;
    *(uint8_t*)0x7fff001fe7f1 = 0x6;
    *(uint64_t*)0x7fff001fe7f0 = v20034;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v20080;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe7e7 = 0x81;
    *(uint8_t*)0x7fff001fe7e6 = 0xaf;
    *(uint8_t*)0x7fff001fe7e5 = 0x6d;
    *(uint8_t*)0x7fff001fe7e4 = 0xbf;
    *(uint8_t*)0x7fff001fe7e3 = 0x49;
    *(uint8_t*)0x7fff001fe7e2 = 0x21;
    *(uint8_t*)0x7fff001fe7e1 = 0x46;
    *(uint64_t*)0x7fff001fe7e0 = v20140;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x1;
    *(uint8_t*)0x7fff001fe7bb = 0x80;
    *(uint8_t*)0x7fff001fe7ba = 0x3;
    *(uint8_t*)0x7fff001fe7b9 = 0x2c;
    *(uint64_t*)0x7fff001fe7b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x1;
    *(uint8_t*)0x7fff001fe7b3 = 0x80;
    *(uint8_t*)0x7fff001fe7b2 = 0x3;
    *(uint8_t*)0x7fff001fe7b1 = 0x2b;
    *(uint64_t*)0x7fff001fe7b0 = v20438;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v20423;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe7a7 = t584;
    *(uint8_t*)0x7fff001fe7a6 = t585;
    *(uint8_t*)0x7fff001fe7a5 = t586;
    *(uint8_t*)0x7fff001fe7a4 = t587;
    *(uint8_t*)0x7fff001fe7a3 = t588;
    *(uint8_t*)0x7fff001fe7a2 = t589;
    *(uint8_t*)0x7fff001fe7a1 = t590;
    *(uint64_t*)0x7fff001fe7a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe79f = 0x0;
    *(uint8_t*)0x7fff001fe79e = 0x0;
    *(uint8_t*)0x7fff001fe79d = 0x0;
    *(uint8_t*)0x7fff001fe79c = 0x1;
    *(uint8_t*)0x7fff001fe79b = 0x80;
    *(uint8_t*)0x7fff001fe79a = 0x18;
    *(uint8_t*)0x7fff001fe799 = 0x5f;
    *(uint64_t*)0x7fff001fe798 = v20454;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe797 = 0x3d;
    *(uint8_t*)0x7fff001fe796 = 0xba;
    *(uint8_t*)0x7fff001fe795 = 0xe1;
    *(uint8_t*)0x7fff001fe794 = 0x58;
    *(uint8_t*)0x7fff001fe793 = 0x2e;
    *(uint8_t*)0x7fff001fe792 = 0x83;
    *(uint8_t*)0x7fff001fe791 = 0x6;
    *(uint64_t*)0x7fff001fe790 = v20302;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint64_t*)0x7fff001fe788 = v20348;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe787 = 0x81;
    *(uint8_t*)0x7fff001fe786 = 0xaf;
    *(uint8_t*)0x7fff001fe785 = 0x6d;
    *(uint8_t*)0x7fff001fe784 = 0xbf;
    *(uint8_t*)0x7fff001fe783 = 0x49;
    *(uint8_t*)0x7fff001fe782 = 0x21;
    *(uint8_t*)0x7fff001fe781 = 0x46;
    *(uint64_t*)0x7fff001fe780 = v20408;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x1;
    *(uint8_t*)0x7fff001fe75b = 0x80;
    *(uint8_t*)0x7fff001fe75a = 0x3;
    *(uint8_t*)0x7fff001fe759 = 0x2c;
    *(uint64_t*)0x7fff001fe758 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x0;
    *(uint8_t*)0x7fff001fe754 = 0x1;
    *(uint8_t*)0x7fff001fe753 = 0x80;
    *(uint8_t*)0x7fff001fe752 = 0x3;
    *(uint8_t*)0x7fff001fe751 = 0x2b;
    *(uint64_t*)0x7fff001fe750 = v20706;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint64_t*)0x7fff001fe748 = v20691;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe747 = t584;
    *(uint8_t*)0x7fff001fe746 = t585;
    *(uint8_t*)0x7fff001fe745 = t586;
    *(uint8_t*)0x7fff001fe744 = t587;
    *(uint8_t*)0x7fff001fe743 = t588;
    *(uint8_t*)0x7fff001fe742 = t589;
    *(uint8_t*)0x7fff001fe741 = t590;
    *(uint64_t*)0x7fff001fe740 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x1;
    *(uint8_t*)0x7fff001fe73b = 0x80;
    *(uint8_t*)0x7fff001fe73a = 0x18;
    *(uint8_t*)0x7fff001fe739 = 0x5f;
    *(uint64_t*)0x7fff001fe738 = v20722;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe737 = 0x3d;
    *(uint8_t*)0x7fff001fe736 = 0xba;
    *(uint8_t*)0x7fff001fe735 = 0xe1;
    *(uint8_t*)0x7fff001fe734 = 0x58;
    *(uint8_t*)0x7fff001fe733 = 0x2e;
    *(uint8_t*)0x7fff001fe732 = 0x83;
    *(uint8_t*)0x7fff001fe731 = 0x6;
    *(uint64_t*)0x7fff001fe730 = v20570;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x0;
    *(uint8_t*)0x7fff001fe72b = 0x0;
    *(uint8_t*)0x7fff001fe72a = 0x0;
    *(uint8_t*)0x7fff001fe729 = 0x0;
    *(uint64_t*)0x7fff001fe728 = v20616;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe727 = 0x81;
    *(uint8_t*)0x7fff001fe726 = 0xaf;
    *(uint8_t*)0x7fff001fe725 = 0x6d;
    *(uint8_t*)0x7fff001fe724 = 0xbf;
    *(uint8_t*)0x7fff001fe723 = 0x49;
    *(uint8_t*)0x7fff001fe722 = 0x21;
    *(uint8_t*)0x7fff001fe721 = 0x46;
    *(uint64_t*)0x7fff001fe720 = v20676;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe6ff = 0x0;
    *(uint8_t*)0x7fff001fe6fe = 0x0;
    *(uint8_t*)0x7fff001fe6fd = 0x0;
    *(uint8_t*)0x7fff001fe6fc = 0x1;
    *(uint8_t*)0x7fff001fe6fb = 0x80;
    *(uint8_t*)0x7fff001fe6fa = 0x3;
    *(uint8_t*)0x7fff001fe6f9 = 0x2c;
    *(uint64_t*)0x7fff001fe6f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe6f7 = 0x0;
    *(uint8_t*)0x7fff001fe6f6 = 0x0;
    *(uint8_t*)0x7fff001fe6f5 = 0x0;
    *(uint8_t*)0x7fff001fe6f4 = 0x1;
    *(uint8_t*)0x7fff001fe6f3 = 0x80;
    *(uint8_t*)0x7fff001fe6f2 = 0x3;
    *(uint8_t*)0x7fff001fe6f1 = 0x2b;
    *(uint64_t*)0x7fff001fe6f0 = v20974;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe6ef = 0x0;
    *(uint8_t*)0x7fff001fe6ee = 0x0;
    *(uint8_t*)0x7fff001fe6ed = 0x0;
    *(uint8_t*)0x7fff001fe6ec = 0x0;
    *(uint8_t*)0x7fff001fe6eb = 0x0;
    *(uint8_t*)0x7fff001fe6ea = 0x0;
    *(uint8_t*)0x7fff001fe6e9 = 0x0;
    *(uint64_t*)0x7fff001fe6e8 = v20959;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe6e7 = t584;
    *(uint8_t*)0x7fff001fe6e6 = t585;
    *(uint8_t*)0x7fff001fe6e5 = t586;
    *(uint8_t*)0x7fff001fe6e4 = t587;
    *(uint8_t*)0x7fff001fe6e3 = t588;
    *(uint8_t*)0x7fff001fe6e2 = t589;
    *(uint8_t*)0x7fff001fe6e1 = t590;
    *(uint64_t*)0x7fff001fe6e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe6df = 0x0;
    *(uint8_t*)0x7fff001fe6de = 0x0;
    *(uint8_t*)0x7fff001fe6dd = 0x0;
    *(uint8_t*)0x7fff001fe6dc = 0x1;
    *(uint8_t*)0x7fff001fe6db = 0x80;
    *(uint8_t*)0x7fff001fe6da = 0x18;
    *(uint8_t*)0x7fff001fe6d9 = 0x5f;
    *(uint64_t*)0x7fff001fe6d8 = v20990;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe6d7 = 0x3d;
    *(uint8_t*)0x7fff001fe6d6 = 0xba;
    *(uint8_t*)0x7fff001fe6d5 = 0xe1;
    *(uint8_t*)0x7fff001fe6d4 = 0x58;
    *(uint8_t*)0x7fff001fe6d3 = 0x2e;
    *(uint8_t*)0x7fff001fe6d2 = 0x83;
    *(uint8_t*)0x7fff001fe6d1 = 0x6;
    *(uint64_t*)0x7fff001fe6d0 = v20838;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe6cf = 0x0;
    *(uint8_t*)0x7fff001fe6ce = 0x0;
    *(uint8_t*)0x7fff001fe6cd = 0x0;
    *(uint8_t*)0x7fff001fe6cc = 0x0;
    *(uint8_t*)0x7fff001fe6cb = 0x0;
    *(uint8_t*)0x7fff001fe6ca = 0x0;
    *(uint8_t*)0x7fff001fe6c9 = 0x0;
    *(uint64_t*)0x7fff001fe6c8 = v20884;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe6c7 = 0x81;
    *(uint8_t*)0x7fff001fe6c6 = 0xaf;
    *(uint8_t*)0x7fff001fe6c5 = 0x6d;
    *(uint8_t*)0x7fff001fe6c4 = 0xbf;
    *(uint8_t*)0x7fff001fe6c3 = 0x49;
    *(uint8_t*)0x7fff001fe6c2 = 0x21;
    *(uint8_t*)0x7fff001fe6c1 = 0x46;
    *(uint64_t*)0x7fff001fe6c0 = v20944;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe69f = 0x0;
    *(uint8_t*)0x7fff001fe69e = 0x0;
    *(uint8_t*)0x7fff001fe69d = 0x0;
    *(uint8_t*)0x7fff001fe69c = 0x1;
    *(uint8_t*)0x7fff001fe69b = 0x80;
    *(uint8_t*)0x7fff001fe69a = 0x3;
    *(uint8_t*)0x7fff001fe699 = 0x2c;
    *(uint64_t*)0x7fff001fe698 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe697 = 0x0;
    *(uint8_t*)0x7fff001fe696 = 0x0;
    *(uint8_t*)0x7fff001fe695 = 0x0;
    *(uint8_t*)0x7fff001fe694 = 0x1;
    *(uint8_t*)0x7fff001fe693 = 0x80;
    *(uint8_t*)0x7fff001fe692 = 0x3;
    *(uint8_t*)0x7fff001fe691 = 0x2b;
    *(uint64_t*)0x7fff001fe690 = v21242;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe68f = 0x0;
    *(uint8_t*)0x7fff001fe68e = 0x0;
    *(uint8_t*)0x7fff001fe68d = 0x0;
    *(uint8_t*)0x7fff001fe68c = 0x0;
    *(uint8_t*)0x7fff001fe68b = 0x0;
    *(uint8_t*)0x7fff001fe68a = 0x0;
    *(uint8_t*)0x7fff001fe689 = 0x0;
    *(uint64_t*)0x7fff001fe688 = v21227;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe687 = t584;
    *(uint8_t*)0x7fff001fe686 = t585;
    *(uint8_t*)0x7fff001fe685 = t586;
    *(uint8_t*)0x7fff001fe684 = t587;
    *(uint8_t*)0x7fff001fe683 = t588;
    *(uint8_t*)0x7fff001fe682 = t589;
    *(uint8_t*)0x7fff001fe681 = t590;
    *(uint64_t*)0x7fff001fe680 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe67f = 0x0;
    *(uint8_t*)0x7fff001fe67e = 0x0;
    *(uint8_t*)0x7fff001fe67d = 0x0;
    *(uint8_t*)0x7fff001fe67c = 0x1;
    *(uint8_t*)0x7fff001fe67b = 0x80;
    *(uint8_t*)0x7fff001fe67a = 0x18;
    *(uint8_t*)0x7fff001fe679 = 0x5f;
    *(uint64_t*)0x7fff001fe678 = v21258;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe677 = 0x3d;
    *(uint8_t*)0x7fff001fe676 = 0xba;
    *(uint8_t*)0x7fff001fe675 = 0xe1;
    *(uint8_t*)0x7fff001fe674 = 0x58;
    *(uint8_t*)0x7fff001fe673 = 0x2e;
    *(uint8_t*)0x7fff001fe672 = 0x83;
    *(uint8_t*)0x7fff001fe671 = 0x6;
    *(uint64_t*)0x7fff001fe670 = v21106;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe66f = 0x0;
    *(uint8_t*)0x7fff001fe66e = 0x0;
    *(uint8_t*)0x7fff001fe66d = 0x0;
    *(uint8_t*)0x7fff001fe66c = 0x0;
    *(uint8_t*)0x7fff001fe66b = 0x0;
    *(uint8_t*)0x7fff001fe66a = 0x0;
    *(uint8_t*)0x7fff001fe669 = 0x0;
    *(uint64_t*)0x7fff001fe668 = v21152;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe667 = 0x81;
    *(uint8_t*)0x7fff001fe666 = 0xaf;
    *(uint8_t*)0x7fff001fe665 = 0x6d;
    *(uint8_t*)0x7fff001fe664 = 0xbf;
    *(uint8_t*)0x7fff001fe663 = 0x49;
    *(uint8_t*)0x7fff001fe662 = 0x21;
    *(uint8_t*)0x7fff001fe661 = 0x46;
    *(uint64_t*)0x7fff001fe660 = v21212;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe63f = 0x0;
    *(uint8_t*)0x7fff001fe63e = 0x0;
    *(uint8_t*)0x7fff001fe63d = 0x0;
    *(uint8_t*)0x7fff001fe63c = 0x1;
    *(uint8_t*)0x7fff001fe63b = 0x80;
    *(uint8_t*)0x7fff001fe63a = 0x3;
    *(uint8_t*)0x7fff001fe639 = 0x2c;
    *(uint64_t*)0x7fff001fe638 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe637 = 0x0;
    *(uint8_t*)0x7fff001fe636 = 0x0;
    *(uint8_t*)0x7fff001fe635 = 0x0;
    *(uint8_t*)0x7fff001fe634 = 0x1;
    *(uint8_t*)0x7fff001fe633 = 0x80;
    *(uint8_t*)0x7fff001fe632 = 0x3;
    *(uint8_t*)0x7fff001fe631 = 0x2b;
    *(uint64_t*)0x7fff001fe630 = v21510;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe62f = 0x0;
    *(uint8_t*)0x7fff001fe62e = 0x0;
    *(uint8_t*)0x7fff001fe62d = 0x0;
    *(uint8_t*)0x7fff001fe62c = 0x0;
    *(uint8_t*)0x7fff001fe62b = 0x0;
    *(uint8_t*)0x7fff001fe62a = 0x0;
    *(uint8_t*)0x7fff001fe629 = 0x0;
    *(uint64_t*)0x7fff001fe628 = v21495;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe627 = t584;
    *(uint8_t*)0x7fff001fe626 = t585;
    *(uint8_t*)0x7fff001fe625 = t586;
    *(uint8_t*)0x7fff001fe624 = t587;
    *(uint8_t*)0x7fff001fe623 = t588;
    *(uint8_t*)0x7fff001fe622 = t589;
    *(uint8_t*)0x7fff001fe621 = t590;
    *(uint64_t*)0x7fff001fe620 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe61f = 0x0;
    *(uint8_t*)0x7fff001fe61e = 0x0;
    *(uint8_t*)0x7fff001fe61d = 0x0;
    *(uint8_t*)0x7fff001fe61c = 0x1;
    *(uint8_t*)0x7fff001fe61b = 0x80;
    *(uint8_t*)0x7fff001fe61a = 0x18;
    *(uint8_t*)0x7fff001fe619 = 0x5f;
    *(uint64_t*)0x7fff001fe618 = v21526;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe617 = 0x3d;
    *(uint8_t*)0x7fff001fe616 = 0xba;
    *(uint8_t*)0x7fff001fe615 = 0xe1;
    *(uint8_t*)0x7fff001fe614 = 0x58;
    *(uint8_t*)0x7fff001fe613 = 0x2e;
    *(uint8_t*)0x7fff001fe612 = 0x83;
    *(uint8_t*)0x7fff001fe611 = 0x6;
    *(uint64_t*)0x7fff001fe610 = v21374;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe60f = 0x0;
    *(uint8_t*)0x7fff001fe60e = 0x0;
    *(uint8_t*)0x7fff001fe60d = 0x0;
    *(uint8_t*)0x7fff001fe60c = 0x0;
    *(uint8_t*)0x7fff001fe60b = 0x0;
    *(uint8_t*)0x7fff001fe60a = 0x0;
    *(uint8_t*)0x7fff001fe609 = 0x0;
    *(uint64_t*)0x7fff001fe608 = v21420;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe607 = 0x81;
    *(uint8_t*)0x7fff001fe606 = 0xaf;
    *(uint8_t*)0x7fff001fe605 = 0x6d;
    *(uint8_t*)0x7fff001fe604 = 0xbf;
    *(uint8_t*)0x7fff001fe603 = 0x49;
    *(uint8_t*)0x7fff001fe602 = 0x21;
    *(uint8_t*)0x7fff001fe601 = 0x46;
    *(uint64_t*)0x7fff001fe600 = v21480;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe5df = 0x0;
    *(uint8_t*)0x7fff001fe5de = 0x0;
    *(uint8_t*)0x7fff001fe5dd = 0x0;
    *(uint8_t*)0x7fff001fe5dc = 0x1;
    *(uint8_t*)0x7fff001fe5db = 0x80;
    *(uint8_t*)0x7fff001fe5da = 0x3;
    *(uint8_t*)0x7fff001fe5d9 = 0x2c;
    *(uint64_t*)0x7fff001fe5d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe5d7 = 0x0;
    *(uint8_t*)0x7fff001fe5d6 = 0x0;
    *(uint8_t*)0x7fff001fe5d5 = 0x0;
    *(uint8_t*)0x7fff001fe5d4 = 0x1;
    *(uint8_t*)0x7fff001fe5d3 = 0x80;
    *(uint8_t*)0x7fff001fe5d2 = 0x3;
    *(uint8_t*)0x7fff001fe5d1 = 0x2b;
    *(uint64_t*)0x7fff001fe5d0 = v21778;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe5cf = 0x0;
    *(uint8_t*)0x7fff001fe5ce = 0x0;
    *(uint8_t*)0x7fff001fe5cd = 0x0;
    *(uint8_t*)0x7fff001fe5cc = 0x0;
    *(uint8_t*)0x7fff001fe5cb = 0x0;
    *(uint8_t*)0x7fff001fe5ca = 0x0;
    *(uint8_t*)0x7fff001fe5c9 = 0x0;
    *(uint64_t*)0x7fff001fe5c8 = v21763;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe5c7 = t584;
    *(uint8_t*)0x7fff001fe5c6 = t585;
    *(uint8_t*)0x7fff001fe5c5 = t586;
    *(uint8_t*)0x7fff001fe5c4 = t587;
    *(uint8_t*)0x7fff001fe5c3 = t588;
    *(uint8_t*)0x7fff001fe5c2 = t589;
    *(uint8_t*)0x7fff001fe5c1 = t590;
    *(uint64_t*)0x7fff001fe5c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe5bf = 0x0;
    *(uint8_t*)0x7fff001fe5be = 0x0;
    *(uint8_t*)0x7fff001fe5bd = 0x0;
    *(uint8_t*)0x7fff001fe5bc = 0x1;
    *(uint8_t*)0x7fff001fe5bb = 0x80;
    *(uint8_t*)0x7fff001fe5ba = 0x18;
    *(uint8_t*)0x7fff001fe5b9 = 0x5f;
    *(uint64_t*)0x7fff001fe5b8 = v21794;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe5b7 = 0x3d;
    *(uint8_t*)0x7fff001fe5b6 = 0xba;
    *(uint8_t*)0x7fff001fe5b5 = 0xe1;
    *(uint8_t*)0x7fff001fe5b4 = 0x58;
    *(uint8_t*)0x7fff001fe5b3 = 0x2e;
    *(uint8_t*)0x7fff001fe5b2 = 0x83;
    *(uint8_t*)0x7fff001fe5b1 = 0x6;
    *(uint64_t*)0x7fff001fe5b0 = v21642;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe5af = 0x0;
    *(uint8_t*)0x7fff001fe5ae = 0x0;
    *(uint8_t*)0x7fff001fe5ad = 0x0;
    *(uint8_t*)0x7fff001fe5ac = 0x0;
    *(uint8_t*)0x7fff001fe5ab = 0x0;
    *(uint8_t*)0x7fff001fe5aa = 0x0;
    *(uint8_t*)0x7fff001fe5a9 = 0x0;
    *(uint64_t*)0x7fff001fe5a8 = v21688;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe5a7 = 0x81;
    *(uint8_t*)0x7fff001fe5a6 = 0xaf;
    *(uint8_t*)0x7fff001fe5a5 = 0x6d;
    *(uint8_t*)0x7fff001fe5a4 = 0xbf;
    *(uint8_t*)0x7fff001fe5a3 = 0x49;
    *(uint8_t*)0x7fff001fe5a2 = 0x21;
    *(uint8_t*)0x7fff001fe5a1 = 0x46;
    *(uint64_t*)0x7fff001fe5a0 = v21748;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe57f = 0x0;
    *(uint8_t*)0x7fff001fe57e = 0x0;
    *(uint8_t*)0x7fff001fe57d = 0x0;
    *(uint8_t*)0x7fff001fe57c = 0x1;
    *(uint8_t*)0x7fff001fe57b = 0x80;
    *(uint8_t*)0x7fff001fe57a = 0x3;
    *(uint8_t*)0x7fff001fe579 = 0x2c;
    *(uint64_t*)0x7fff001fe578 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe577 = 0x0;
    *(uint8_t*)0x7fff001fe576 = 0x0;
    *(uint8_t*)0x7fff001fe575 = 0x0;
    *(uint8_t*)0x7fff001fe574 = 0x1;
    *(uint8_t*)0x7fff001fe573 = 0x80;
    *(uint8_t*)0x7fff001fe572 = 0x3;
    *(uint8_t*)0x7fff001fe571 = 0x2b;
    *(uint64_t*)0x7fff001fe570 = v22046;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe56f = 0x0;
    *(uint8_t*)0x7fff001fe56e = 0x0;
    *(uint8_t*)0x7fff001fe56d = 0x0;
    *(uint8_t*)0x7fff001fe56c = 0x0;
    *(uint8_t*)0x7fff001fe56b = 0x0;
    *(uint8_t*)0x7fff001fe56a = 0x0;
    *(uint8_t*)0x7fff001fe569 = 0x0;
    *(uint64_t*)0x7fff001fe568 = v22031;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe567 = t584;
    *(uint8_t*)0x7fff001fe566 = t585;
    *(uint8_t*)0x7fff001fe565 = t586;
    *(uint8_t*)0x7fff001fe564 = t587;
    *(uint8_t*)0x7fff001fe563 = t588;
    *(uint8_t*)0x7fff001fe562 = t589;
    *(uint8_t*)0x7fff001fe561 = t590;
    *(uint64_t*)0x7fff001fe560 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe55f = 0x0;
    *(uint8_t*)0x7fff001fe55e = 0x0;
    *(uint8_t*)0x7fff001fe55d = 0x0;
    *(uint8_t*)0x7fff001fe55c = 0x1;
    *(uint8_t*)0x7fff001fe55b = 0x80;
    *(uint8_t*)0x7fff001fe55a = 0x18;
    *(uint8_t*)0x7fff001fe559 = 0x5f;
    *(uint64_t*)0x7fff001fe558 = v22062;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe557 = 0x3d;
    *(uint8_t*)0x7fff001fe556 = 0xba;
    *(uint8_t*)0x7fff001fe555 = 0xe1;
    *(uint8_t*)0x7fff001fe554 = 0x58;
    *(uint8_t*)0x7fff001fe553 = 0x2e;
    *(uint8_t*)0x7fff001fe552 = 0x83;
    *(uint8_t*)0x7fff001fe551 = 0x6;
    *(uint64_t*)0x7fff001fe550 = v21910;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe54f = 0x0;
    *(uint8_t*)0x7fff001fe54e = 0x0;
    *(uint8_t*)0x7fff001fe54d = 0x0;
    *(uint8_t*)0x7fff001fe54c = 0x0;
    *(uint8_t*)0x7fff001fe54b = 0x0;
    *(uint8_t*)0x7fff001fe54a = 0x0;
    *(uint8_t*)0x7fff001fe549 = 0x0;
    *(uint64_t*)0x7fff001fe548 = v21956;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe547 = 0x81;
    *(uint8_t*)0x7fff001fe546 = 0xaf;
    *(uint8_t*)0x7fff001fe545 = 0x6d;
    *(uint8_t*)0x7fff001fe544 = 0xbf;
    *(uint8_t*)0x7fff001fe543 = 0x49;
    *(uint8_t*)0x7fff001fe542 = 0x21;
    *(uint8_t*)0x7fff001fe541 = 0x46;
    *(uint64_t*)0x7fff001fe540 = v22016;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe51f = 0x0;
    *(uint8_t*)0x7fff001fe51e = 0x0;
    *(uint8_t*)0x7fff001fe51d = 0x0;
    *(uint8_t*)0x7fff001fe51c = 0x1;
    *(uint8_t*)0x7fff001fe51b = 0x80;
    *(uint8_t*)0x7fff001fe51a = 0x3;
    *(uint8_t*)0x7fff001fe519 = 0x2c;
    *(uint64_t*)0x7fff001fe518 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe517 = 0x0;
    *(uint8_t*)0x7fff001fe516 = 0x0;
    *(uint8_t*)0x7fff001fe515 = 0x0;
    *(uint8_t*)0x7fff001fe514 = 0x1;
    *(uint8_t*)0x7fff001fe513 = 0x80;
    *(uint8_t*)0x7fff001fe512 = 0x3;
    *(uint8_t*)0x7fff001fe511 = 0x2b;
    *(uint64_t*)0x7fff001fe510 = v22314;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe50f = 0x0;
    *(uint8_t*)0x7fff001fe50e = 0x0;
    *(uint8_t*)0x7fff001fe50d = 0x0;
    *(uint8_t*)0x7fff001fe50c = 0x0;
    *(uint8_t*)0x7fff001fe50b = 0x0;
    *(uint8_t*)0x7fff001fe50a = 0x0;
    *(uint8_t*)0x7fff001fe509 = 0x0;
    *(uint64_t*)0x7fff001fe508 = v22299;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe507 = t584;
    *(uint8_t*)0x7fff001fe506 = t585;
    *(uint8_t*)0x7fff001fe505 = t586;
    *(uint8_t*)0x7fff001fe504 = t587;
    *(uint8_t*)0x7fff001fe503 = t588;
    *(uint8_t*)0x7fff001fe502 = t589;
    *(uint8_t*)0x7fff001fe501 = t590;
    *(uint64_t*)0x7fff001fe500 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe4ff = 0x0;
    *(uint8_t*)0x7fff001fe4fe = 0x0;
    *(uint8_t*)0x7fff001fe4fd = 0x0;
    *(uint8_t*)0x7fff001fe4fc = 0x1;
    *(uint8_t*)0x7fff001fe4fb = 0x80;
    *(uint8_t*)0x7fff001fe4fa = 0x18;
    *(uint8_t*)0x7fff001fe4f9 = 0x5f;
    *(uint64_t*)0x7fff001fe4f8 = v22330;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe4f7 = 0x3d;
    *(uint8_t*)0x7fff001fe4f6 = 0xba;
    *(uint8_t*)0x7fff001fe4f5 = 0xe1;
    *(uint8_t*)0x7fff001fe4f4 = 0x58;
    *(uint8_t*)0x7fff001fe4f3 = 0x2e;
    *(uint8_t*)0x7fff001fe4f2 = 0x83;
    *(uint8_t*)0x7fff001fe4f1 = 0x6;
    *(uint64_t*)0x7fff001fe4f0 = v22178;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe4ef = 0x0;
    *(uint8_t*)0x7fff001fe4ee = 0x0;
    *(uint8_t*)0x7fff001fe4ed = 0x0;
    *(uint8_t*)0x7fff001fe4ec = 0x0;
    *(uint8_t*)0x7fff001fe4eb = 0x0;
    *(uint8_t*)0x7fff001fe4ea = 0x0;
    *(uint8_t*)0x7fff001fe4e9 = 0x0;
    *(uint64_t*)0x7fff001fe4e8 = v22224;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe4e7 = 0x81;
    *(uint8_t*)0x7fff001fe4e6 = 0xaf;
    *(uint8_t*)0x7fff001fe4e5 = 0x6d;
    *(uint8_t*)0x7fff001fe4e4 = 0xbf;
    *(uint8_t*)0x7fff001fe4e3 = 0x49;
    *(uint8_t*)0x7fff001fe4e2 = 0x21;
    *(uint8_t*)0x7fff001fe4e1 = 0x46;
    *(uint64_t*)0x7fff001fe4e0 = v22284;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe4bf = 0x0;
    *(uint8_t*)0x7fff001fe4be = 0x0;
    *(uint8_t*)0x7fff001fe4bd = 0x0;
    *(uint8_t*)0x7fff001fe4bc = 0x1;
    *(uint8_t*)0x7fff001fe4bb = 0x80;
    *(uint8_t*)0x7fff001fe4ba = 0x3;
    *(uint8_t*)0x7fff001fe4b9 = 0x2c;
    *(uint64_t*)0x7fff001fe4b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe4b7 = 0x0;
    *(uint8_t*)0x7fff001fe4b6 = 0x0;
    *(uint8_t*)0x7fff001fe4b5 = 0x0;
    *(uint8_t*)0x7fff001fe4b4 = 0x1;
    *(uint8_t*)0x7fff001fe4b3 = 0x80;
    *(uint8_t*)0x7fff001fe4b2 = 0x3;
    *(uint8_t*)0x7fff001fe4b1 = 0x2b;
    *(uint64_t*)0x7fff001fe4b0 = v22582;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe4af = 0x0;
    *(uint8_t*)0x7fff001fe4ae = 0x0;
    *(uint8_t*)0x7fff001fe4ad = 0x0;
    *(uint8_t*)0x7fff001fe4ac = 0x0;
    *(uint8_t*)0x7fff001fe4ab = 0x0;
    *(uint8_t*)0x7fff001fe4aa = 0x0;
    *(uint8_t*)0x7fff001fe4a9 = 0x0;
    *(uint64_t*)0x7fff001fe4a8 = v22567;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe4a7 = t584;
    *(uint8_t*)0x7fff001fe4a6 = t585;
    *(uint8_t*)0x7fff001fe4a5 = t586;
    *(uint8_t*)0x7fff001fe4a4 = t587;
    *(uint8_t*)0x7fff001fe4a3 = t588;
    *(uint8_t*)0x7fff001fe4a2 = t589;
    *(uint8_t*)0x7fff001fe4a1 = t590;
    *(uint64_t*)0x7fff001fe4a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe49f = 0x0;
    *(uint8_t*)0x7fff001fe49e = 0x0;
    *(uint8_t*)0x7fff001fe49d = 0x0;
    *(uint8_t*)0x7fff001fe49c = 0x1;
    *(uint8_t*)0x7fff001fe49b = 0x80;
    *(uint8_t*)0x7fff001fe49a = 0x18;
    *(uint8_t*)0x7fff001fe499 = 0x5f;
    *(uint64_t*)0x7fff001fe498 = v22598;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe497 = 0x3d;
    *(uint8_t*)0x7fff001fe496 = 0xba;
    *(uint8_t*)0x7fff001fe495 = 0xe1;
    *(uint8_t*)0x7fff001fe494 = 0x58;
    *(uint8_t*)0x7fff001fe493 = 0x2e;
    *(uint8_t*)0x7fff001fe492 = 0x83;
    *(uint8_t*)0x7fff001fe491 = 0x6;
    *(uint64_t*)0x7fff001fe490 = v22446;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe48f = 0x0;
    *(uint8_t*)0x7fff001fe48e = 0x0;
    *(uint8_t*)0x7fff001fe48d = 0x0;
    *(uint8_t*)0x7fff001fe48c = 0x0;
    *(uint8_t*)0x7fff001fe48b = 0x0;
    *(uint8_t*)0x7fff001fe48a = 0x0;
    *(uint8_t*)0x7fff001fe489 = 0x0;
    *(uint64_t*)0x7fff001fe488 = v22492;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe487 = 0x81;
    *(uint8_t*)0x7fff001fe486 = 0xaf;
    *(uint8_t*)0x7fff001fe485 = 0x6d;
    *(uint8_t*)0x7fff001fe484 = 0xbf;
    *(uint8_t*)0x7fff001fe483 = 0x49;
    *(uint8_t*)0x7fff001fe482 = 0x21;
    *(uint8_t*)0x7fff001fe481 = 0x46;
    *(uint64_t*)0x7fff001fe480 = v22552;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe45f = 0x0;
    *(uint8_t*)0x7fff001fe45e = 0x0;
    *(uint8_t*)0x7fff001fe45d = 0x0;
    *(uint8_t*)0x7fff001fe45c = 0x1;
    *(uint8_t*)0x7fff001fe45b = 0x80;
    *(uint8_t*)0x7fff001fe45a = 0x3;
    *(uint8_t*)0x7fff001fe459 = 0x2c;
    *(uint64_t*)0x7fff001fe458 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe457 = 0x0;
    *(uint8_t*)0x7fff001fe456 = 0x0;
    *(uint8_t*)0x7fff001fe455 = 0x0;
    *(uint8_t*)0x7fff001fe454 = 0x1;
    *(uint8_t*)0x7fff001fe453 = 0x80;
    *(uint8_t*)0x7fff001fe452 = 0x3;
    *(uint8_t*)0x7fff001fe451 = 0x2b;
    *(uint64_t*)0x7fff001fe450 = v22850;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe44f = 0x0;
    *(uint8_t*)0x7fff001fe44e = 0x0;
    *(uint8_t*)0x7fff001fe44d = 0x0;
    *(uint8_t*)0x7fff001fe44c = 0x0;
    *(uint8_t*)0x7fff001fe44b = 0x0;
    *(uint8_t*)0x7fff001fe44a = 0x0;
    *(uint8_t*)0x7fff001fe449 = 0x0;
    *(uint64_t*)0x7fff001fe448 = v22835;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe447 = t584;
    *(uint8_t*)0x7fff001fe446 = t585;
    *(uint8_t*)0x7fff001fe445 = t586;
    *(uint8_t*)0x7fff001fe444 = t587;
    *(uint8_t*)0x7fff001fe443 = t588;
    *(uint8_t*)0x7fff001fe442 = t589;
    *(uint8_t*)0x7fff001fe441 = t590;
    *(uint64_t*)0x7fff001fe440 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe43f = 0x0;
    *(uint8_t*)0x7fff001fe43e = 0x0;
    *(uint8_t*)0x7fff001fe43d = 0x0;
    *(uint8_t*)0x7fff001fe43c = 0x1;
    *(uint8_t*)0x7fff001fe43b = 0x80;
    *(uint8_t*)0x7fff001fe43a = 0x18;
    *(uint8_t*)0x7fff001fe439 = 0x5f;
    *(uint64_t*)0x7fff001fe438 = v22866;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe437 = 0x3d;
    *(uint8_t*)0x7fff001fe436 = 0xba;
    *(uint8_t*)0x7fff001fe435 = 0xe1;
    *(uint8_t*)0x7fff001fe434 = 0x58;
    *(uint8_t*)0x7fff001fe433 = 0x2e;
    *(uint8_t*)0x7fff001fe432 = 0x83;
    *(uint8_t*)0x7fff001fe431 = 0x6;
    *(uint64_t*)0x7fff001fe430 = v22714;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe42f = 0x0;
    *(uint8_t*)0x7fff001fe42e = 0x0;
    *(uint8_t*)0x7fff001fe42d = 0x0;
    *(uint8_t*)0x7fff001fe42c = 0x0;
    *(uint8_t*)0x7fff001fe42b = 0x0;
    *(uint8_t*)0x7fff001fe42a = 0x0;
    *(uint8_t*)0x7fff001fe429 = 0x0;
    *(uint64_t*)0x7fff001fe428 = v22760;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe427 = 0x81;
    *(uint8_t*)0x7fff001fe426 = 0xaf;
    *(uint8_t*)0x7fff001fe425 = 0x6d;
    *(uint8_t*)0x7fff001fe424 = 0xbf;
    *(uint8_t*)0x7fff001fe423 = 0x49;
    *(uint8_t*)0x7fff001fe422 = 0x21;
    *(uint8_t*)0x7fff001fe421 = 0x46;
    *(uint64_t*)0x7fff001fe420 = v22820;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe3ff = 0x0;
    *(uint8_t*)0x7fff001fe3fe = 0x0;
    *(uint8_t*)0x7fff001fe3fd = 0x0;
    *(uint8_t*)0x7fff001fe3fc = 0x1;
    *(uint8_t*)0x7fff001fe3fb = 0x80;
    *(uint8_t*)0x7fff001fe3fa = 0x3;
    *(uint8_t*)0x7fff001fe3f9 = 0x2c;
    *(uint64_t*)0x7fff001fe3f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe3f7 = 0x0;
    *(uint8_t*)0x7fff001fe3f6 = 0x0;
    *(uint8_t*)0x7fff001fe3f5 = 0x0;
    *(uint8_t*)0x7fff001fe3f4 = 0x1;
    *(uint8_t*)0x7fff001fe3f3 = 0x80;
    *(uint8_t*)0x7fff001fe3f2 = 0x3;
    *(uint8_t*)0x7fff001fe3f1 = 0x2b;
    *(uint64_t*)0x7fff001fe3f0 = v23118;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe3ef = 0x0;
    *(uint8_t*)0x7fff001fe3ee = 0x0;
    *(uint8_t*)0x7fff001fe3ed = 0x0;
    *(uint8_t*)0x7fff001fe3ec = 0x0;
    *(uint8_t*)0x7fff001fe3eb = 0x0;
    *(uint8_t*)0x7fff001fe3ea = 0x0;
    *(uint8_t*)0x7fff001fe3e9 = 0x0;
    *(uint64_t*)0x7fff001fe3e8 = v23103;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe3e7 = t584;
    *(uint8_t*)0x7fff001fe3e6 = t585;
    *(uint8_t*)0x7fff001fe3e5 = t586;
    *(uint8_t*)0x7fff001fe3e4 = t587;
    *(uint8_t*)0x7fff001fe3e3 = t588;
    *(uint8_t*)0x7fff001fe3e2 = t589;
    *(uint8_t*)0x7fff001fe3e1 = t590;
    *(uint64_t*)0x7fff001fe3e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe3df = 0x0;
    *(uint8_t*)0x7fff001fe3de = 0x0;
    *(uint8_t*)0x7fff001fe3dd = 0x0;
    *(uint8_t*)0x7fff001fe3dc = 0x1;
    *(uint8_t*)0x7fff001fe3db = 0x80;
    *(uint8_t*)0x7fff001fe3da = 0x18;
    *(uint8_t*)0x7fff001fe3d9 = 0x5f;
    *(uint64_t*)0x7fff001fe3d8 = v23134;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe3d7 = 0x3d;
    *(uint8_t*)0x7fff001fe3d6 = 0xba;
    *(uint8_t*)0x7fff001fe3d5 = 0xe1;
    *(uint8_t*)0x7fff001fe3d4 = 0x58;
    *(uint8_t*)0x7fff001fe3d3 = 0x2e;
    *(uint8_t*)0x7fff001fe3d2 = 0x83;
    *(uint8_t*)0x7fff001fe3d1 = 0x6;
    *(uint64_t*)0x7fff001fe3d0 = v22982;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe3cf = 0x0;
    *(uint8_t*)0x7fff001fe3ce = 0x0;
    *(uint8_t*)0x7fff001fe3cd = 0x0;
    *(uint8_t*)0x7fff001fe3cc = 0x0;
    *(uint8_t*)0x7fff001fe3cb = 0x0;
    *(uint8_t*)0x7fff001fe3ca = 0x0;
    *(uint8_t*)0x7fff001fe3c9 = 0x0;
    *(uint64_t*)0x7fff001fe3c8 = v23028;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe3c7 = 0x81;
    *(uint8_t*)0x7fff001fe3c6 = 0xaf;
    *(uint8_t*)0x7fff001fe3c5 = 0x6d;
    *(uint8_t*)0x7fff001fe3c4 = 0xbf;
    *(uint8_t*)0x7fff001fe3c3 = 0x49;
    *(uint8_t*)0x7fff001fe3c2 = 0x21;
    *(uint8_t*)0x7fff001fe3c1 = 0x46;
    *(uint64_t*)0x7fff001fe3c0 = v23088;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe39f = 0x0;
    *(uint8_t*)0x7fff001fe39e = 0x0;
    *(uint8_t*)0x7fff001fe39d = 0x0;
    *(uint8_t*)0x7fff001fe39c = 0x1;
    *(uint8_t*)0x7fff001fe39b = 0x80;
    *(uint8_t*)0x7fff001fe39a = 0x3;
    *(uint8_t*)0x7fff001fe399 = 0x2c;
    *(uint64_t*)0x7fff001fe398 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe397 = 0x0;
    *(uint8_t*)0x7fff001fe396 = 0x0;
    *(uint8_t*)0x7fff001fe395 = 0x0;
    *(uint8_t*)0x7fff001fe394 = 0x1;
    *(uint8_t*)0x7fff001fe393 = 0x80;
    *(uint8_t*)0x7fff001fe392 = 0x3;
    *(uint8_t*)0x7fff001fe391 = 0x2b;
    *(uint64_t*)0x7fff001fe390 = v23386;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe38f = 0x0;
    *(uint8_t*)0x7fff001fe38e = 0x0;
    *(uint8_t*)0x7fff001fe38d = 0x0;
    *(uint8_t*)0x7fff001fe38c = 0x0;
    *(uint8_t*)0x7fff001fe38b = 0x0;
    *(uint8_t*)0x7fff001fe38a = 0x0;
    *(uint8_t*)0x7fff001fe389 = 0x0;
    *(uint64_t*)0x7fff001fe388 = v23371;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe387 = t584;
    *(uint8_t*)0x7fff001fe386 = t585;
    *(uint8_t*)0x7fff001fe385 = t586;
    *(uint8_t*)0x7fff001fe384 = t587;
    *(uint8_t*)0x7fff001fe383 = t588;
    *(uint8_t*)0x7fff001fe382 = t589;
    *(uint8_t*)0x7fff001fe381 = t590;
    *(uint64_t*)0x7fff001fe380 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe37f = 0x0;
    *(uint8_t*)0x7fff001fe37e = 0x0;
    *(uint8_t*)0x7fff001fe37d = 0x0;
    *(uint8_t*)0x7fff001fe37c = 0x1;
    *(uint8_t*)0x7fff001fe37b = 0x80;
    *(uint8_t*)0x7fff001fe37a = 0x18;
    *(uint8_t*)0x7fff001fe379 = 0x5f;
    *(uint64_t*)0x7fff001fe378 = v23402;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe377 = 0x3d;
    *(uint8_t*)0x7fff001fe376 = 0xba;
    *(uint8_t*)0x7fff001fe375 = 0xe1;
    *(uint8_t*)0x7fff001fe374 = 0x58;
    *(uint8_t*)0x7fff001fe373 = 0x2e;
    *(uint8_t*)0x7fff001fe372 = 0x83;
    *(uint8_t*)0x7fff001fe371 = 0x6;
    *(uint64_t*)0x7fff001fe370 = v23250;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe36f = 0x0;
    *(uint8_t*)0x7fff001fe36e = 0x0;
    *(uint8_t*)0x7fff001fe36d = 0x0;
    *(uint8_t*)0x7fff001fe36c = 0x0;
    *(uint8_t*)0x7fff001fe36b = 0x0;
    *(uint8_t*)0x7fff001fe36a = 0x0;
    *(uint8_t*)0x7fff001fe369 = 0x0;
    *(uint64_t*)0x7fff001fe368 = v23296;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe367 = 0x81;
    *(uint8_t*)0x7fff001fe366 = 0xaf;
    *(uint8_t*)0x7fff001fe365 = 0x6d;
    *(uint8_t*)0x7fff001fe364 = 0xbf;
    *(uint8_t*)0x7fff001fe363 = 0x49;
    *(uint8_t*)0x7fff001fe362 = 0x21;
    *(uint8_t*)0x7fff001fe361 = 0x46;
    *(uint64_t*)0x7fff001fe360 = v23356;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe33f = 0x0;
    *(uint8_t*)0x7fff001fe33e = 0x0;
    *(uint8_t*)0x7fff001fe33d = 0x0;
    *(uint8_t*)0x7fff001fe33c = 0x1;
    *(uint8_t*)0x7fff001fe33b = 0x80;
    *(uint8_t*)0x7fff001fe33a = 0x3;
    *(uint8_t*)0x7fff001fe339 = 0x2c;
    *(uint64_t*)0x7fff001fe338 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe337 = 0x0;
    *(uint8_t*)0x7fff001fe336 = 0x0;
    *(uint8_t*)0x7fff001fe335 = 0x0;
    *(uint8_t*)0x7fff001fe334 = 0x1;
    *(uint8_t*)0x7fff001fe333 = 0x80;
    *(uint8_t*)0x7fff001fe332 = 0x3;
    *(uint8_t*)0x7fff001fe331 = 0x2b;
    *(uint64_t*)0x7fff001fe330 = v23654;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe32f = 0x0;
    *(uint8_t*)0x7fff001fe32e = 0x0;
    *(uint8_t*)0x7fff001fe32d = 0x0;
    *(uint8_t*)0x7fff001fe32c = 0x0;
    *(uint8_t*)0x7fff001fe32b = 0x0;
    *(uint8_t*)0x7fff001fe32a = 0x0;
    *(uint8_t*)0x7fff001fe329 = 0x0;
    *(uint64_t*)0x7fff001fe328 = v23639;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe327 = t584;
    *(uint8_t*)0x7fff001fe326 = t585;
    *(uint8_t*)0x7fff001fe325 = t586;
    *(uint8_t*)0x7fff001fe324 = t587;
    *(uint8_t*)0x7fff001fe323 = t588;
    *(uint8_t*)0x7fff001fe322 = t589;
    *(uint8_t*)0x7fff001fe321 = t590;
    *(uint64_t*)0x7fff001fe320 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe31f = 0x0;
    *(uint8_t*)0x7fff001fe31e = 0x0;
    *(uint8_t*)0x7fff001fe31d = 0x0;
    *(uint8_t*)0x7fff001fe31c = 0x1;
    *(uint8_t*)0x7fff001fe31b = 0x80;
    *(uint8_t*)0x7fff001fe31a = 0x18;
    *(uint8_t*)0x7fff001fe319 = 0x5f;
    *(uint64_t*)0x7fff001fe318 = v23670;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe317 = 0x3d;
    *(uint8_t*)0x7fff001fe316 = 0xba;
    *(uint8_t*)0x7fff001fe315 = 0xe1;
    *(uint8_t*)0x7fff001fe314 = 0x58;
    *(uint8_t*)0x7fff001fe313 = 0x2e;
    *(uint8_t*)0x7fff001fe312 = 0x83;
    *(uint8_t*)0x7fff001fe311 = 0x6;
    *(uint64_t*)0x7fff001fe310 = v23518;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe30f = 0x0;
    *(uint8_t*)0x7fff001fe30e = 0x0;
    *(uint8_t*)0x7fff001fe30d = 0x0;
    *(uint8_t*)0x7fff001fe30c = 0x0;
    *(uint8_t*)0x7fff001fe30b = 0x0;
    *(uint8_t*)0x7fff001fe30a = 0x0;
    *(uint8_t*)0x7fff001fe309 = 0x0;
    *(uint64_t*)0x7fff001fe308 = v23564;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe307 = 0x81;
    *(uint8_t*)0x7fff001fe306 = 0xaf;
    *(uint8_t*)0x7fff001fe305 = 0x6d;
    *(uint8_t*)0x7fff001fe304 = 0xbf;
    *(uint8_t*)0x7fff001fe303 = 0x49;
    *(uint8_t*)0x7fff001fe302 = 0x21;
    *(uint8_t*)0x7fff001fe301 = 0x46;
    *(uint64_t*)0x7fff001fe300 = v23624;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe2df = 0x0;
    *(uint8_t*)0x7fff001fe2de = 0x0;
    *(uint8_t*)0x7fff001fe2dd = 0x0;
    *(uint8_t*)0x7fff001fe2dc = 0x1;
    *(uint8_t*)0x7fff001fe2db = 0x80;
    *(uint8_t*)0x7fff001fe2da = 0x3;
    *(uint8_t*)0x7fff001fe2d9 = 0x2c;
    *(uint64_t*)0x7fff001fe2d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe2d7 = 0x0;
    *(uint8_t*)0x7fff001fe2d6 = 0x0;
    *(uint8_t*)0x7fff001fe2d5 = 0x0;
    *(uint8_t*)0x7fff001fe2d4 = 0x1;
    *(uint8_t*)0x7fff001fe2d3 = 0x80;
    *(uint8_t*)0x7fff001fe2d2 = 0x3;
    *(uint8_t*)0x7fff001fe2d1 = 0x2b;
    *(uint64_t*)0x7fff001fe2d0 = v23922;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe2cf = 0x0;
    *(uint8_t*)0x7fff001fe2ce = 0x0;
    *(uint8_t*)0x7fff001fe2cd = 0x0;
    *(uint8_t*)0x7fff001fe2cc = 0x0;
    *(uint8_t*)0x7fff001fe2cb = 0x0;
    *(uint8_t*)0x7fff001fe2ca = 0x0;
    *(uint8_t*)0x7fff001fe2c9 = 0x0;
    *(uint64_t*)0x7fff001fe2c8 = v23907;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe2c7 = t584;
    *(uint8_t*)0x7fff001fe2c6 = t585;
    *(uint8_t*)0x7fff001fe2c5 = t586;
    *(uint8_t*)0x7fff001fe2c4 = t587;
    *(uint8_t*)0x7fff001fe2c3 = t588;
    *(uint8_t*)0x7fff001fe2c2 = t589;
    *(uint8_t*)0x7fff001fe2c1 = t590;
    *(uint64_t*)0x7fff001fe2c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe2bf = 0x0;
    *(uint8_t*)0x7fff001fe2be = 0x0;
    *(uint8_t*)0x7fff001fe2bd = 0x0;
    *(uint8_t*)0x7fff001fe2bc = 0x1;
    *(uint8_t*)0x7fff001fe2bb = 0x80;
    *(uint8_t*)0x7fff001fe2ba = 0x18;
    *(uint8_t*)0x7fff001fe2b9 = 0x5f;
    *(uint64_t*)0x7fff001fe2b8 = v23938;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe2b7 = 0x3d;
    *(uint8_t*)0x7fff001fe2b6 = 0xba;
    *(uint8_t*)0x7fff001fe2b5 = 0xe1;
    *(uint8_t*)0x7fff001fe2b4 = 0x58;
    *(uint8_t*)0x7fff001fe2b3 = 0x2e;
    *(uint8_t*)0x7fff001fe2b2 = 0x83;
    *(uint8_t*)0x7fff001fe2b1 = 0x6;
    *(uint64_t*)0x7fff001fe2b0 = v23786;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe2af = 0x0;
    *(uint8_t*)0x7fff001fe2ae = 0x0;
    *(uint8_t*)0x7fff001fe2ad = 0x0;
    *(uint8_t*)0x7fff001fe2ac = 0x0;
    *(uint8_t*)0x7fff001fe2ab = 0x0;
    *(uint8_t*)0x7fff001fe2aa = 0x0;
    *(uint8_t*)0x7fff001fe2a9 = 0x0;
    *(uint64_t*)0x7fff001fe2a8 = v23832;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe2a7 = 0x81;
    *(uint8_t*)0x7fff001fe2a6 = 0xaf;
    *(uint8_t*)0x7fff001fe2a5 = 0x6d;
    *(uint8_t*)0x7fff001fe2a4 = 0xbf;
    *(uint8_t*)0x7fff001fe2a3 = 0x49;
    *(uint8_t*)0x7fff001fe2a2 = 0x21;
    *(uint8_t*)0x7fff001fe2a1 = 0x46;
    *(uint64_t*)0x7fff001fe2a0 = v23892;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe27f = 0x0;
    *(uint8_t*)0x7fff001fe27e = 0x0;
    *(uint8_t*)0x7fff001fe27d = 0x0;
    *(uint8_t*)0x7fff001fe27c = 0x1;
    *(uint8_t*)0x7fff001fe27b = 0x80;
    *(uint8_t*)0x7fff001fe27a = 0x3;
    *(uint8_t*)0x7fff001fe279 = 0x2c;
    *(uint64_t*)0x7fff001fe278 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe277 = 0x0;
    *(uint8_t*)0x7fff001fe276 = 0x0;
    *(uint8_t*)0x7fff001fe275 = 0x0;
    *(uint8_t*)0x7fff001fe274 = 0x1;
    *(uint8_t*)0x7fff001fe273 = 0x80;
    *(uint8_t*)0x7fff001fe272 = 0x3;
    *(uint8_t*)0x7fff001fe271 = 0x2b;
    *(uint64_t*)0x7fff001fe270 = v24190;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe26f = 0x0;
    *(uint8_t*)0x7fff001fe26e = 0x0;
    *(uint8_t*)0x7fff001fe26d = 0x0;
    *(uint8_t*)0x7fff001fe26c = 0x0;
    *(uint8_t*)0x7fff001fe26b = 0x0;
    *(uint8_t*)0x7fff001fe26a = 0x0;
    *(uint8_t*)0x7fff001fe269 = 0x0;
    *(uint64_t*)0x7fff001fe268 = v24175;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe267 = t584;
    *(uint8_t*)0x7fff001fe266 = t585;
    *(uint8_t*)0x7fff001fe265 = t586;
    *(uint8_t*)0x7fff001fe264 = t587;
    *(uint8_t*)0x7fff001fe263 = t588;
    *(uint8_t*)0x7fff001fe262 = t589;
    *(uint8_t*)0x7fff001fe261 = t590;
    *(uint64_t*)0x7fff001fe260 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe25f = 0x0;
    *(uint8_t*)0x7fff001fe25e = 0x0;
    *(uint8_t*)0x7fff001fe25d = 0x0;
    *(uint8_t*)0x7fff001fe25c = 0x1;
    *(uint8_t*)0x7fff001fe25b = 0x80;
    *(uint8_t*)0x7fff001fe25a = 0x18;
    *(uint8_t*)0x7fff001fe259 = 0x5f;
    *(uint64_t*)0x7fff001fe258 = v24206;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe257 = 0x3d;
    *(uint8_t*)0x7fff001fe256 = 0xba;
    *(uint8_t*)0x7fff001fe255 = 0xe1;
    *(uint8_t*)0x7fff001fe254 = 0x58;
    *(uint8_t*)0x7fff001fe253 = 0x2e;
    *(uint8_t*)0x7fff001fe252 = 0x83;
    *(uint8_t*)0x7fff001fe251 = 0x6;
    *(uint64_t*)0x7fff001fe250 = v24054;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe24f = 0x0;
    *(uint8_t*)0x7fff001fe24e = 0x0;
    *(uint8_t*)0x7fff001fe24d = 0x0;
    *(uint8_t*)0x7fff001fe24c = 0x0;
    *(uint8_t*)0x7fff001fe24b = 0x0;
    *(uint8_t*)0x7fff001fe24a = 0x0;
    *(uint8_t*)0x7fff001fe249 = 0x0;
    *(uint64_t*)0x7fff001fe248 = v24100;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe247 = 0x81;
    *(uint8_t*)0x7fff001fe246 = 0xaf;
    *(uint8_t*)0x7fff001fe245 = 0x6d;
    *(uint8_t*)0x7fff001fe244 = 0xbf;
    *(uint8_t*)0x7fff001fe243 = 0x49;
    *(uint8_t*)0x7fff001fe242 = 0x21;
    *(uint8_t*)0x7fff001fe241 = 0x46;
    *(uint64_t*)0x7fff001fe240 = v24160;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe21f = 0x0;
    *(uint8_t*)0x7fff001fe21e = 0x0;
    *(uint8_t*)0x7fff001fe21d = 0x0;
    *(uint8_t*)0x7fff001fe21c = 0x1;
    *(uint8_t*)0x7fff001fe21b = 0x80;
    *(uint8_t*)0x7fff001fe21a = 0x3;
    *(uint8_t*)0x7fff001fe219 = 0x2c;
    *(uint64_t*)0x7fff001fe218 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe217 = 0x0;
    *(uint8_t*)0x7fff001fe216 = 0x0;
    *(uint8_t*)0x7fff001fe215 = 0x0;
    *(uint8_t*)0x7fff001fe214 = 0x1;
    *(uint8_t*)0x7fff001fe213 = 0x80;
    *(uint8_t*)0x7fff001fe212 = 0x3;
    *(uint8_t*)0x7fff001fe211 = 0x2b;
    *(uint64_t*)0x7fff001fe210 = v24458;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe20f = 0x0;
    *(uint8_t*)0x7fff001fe20e = 0x0;
    *(uint8_t*)0x7fff001fe20d = 0x0;
    *(uint8_t*)0x7fff001fe20c = 0x0;
    *(uint8_t*)0x7fff001fe20b = 0x0;
    *(uint8_t*)0x7fff001fe20a = 0x0;
    *(uint8_t*)0x7fff001fe209 = 0x0;
    *(uint64_t*)0x7fff001fe208 = v24443;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe207 = t584;
    *(uint8_t*)0x7fff001fe206 = t585;
    *(uint8_t*)0x7fff001fe205 = t586;
    *(uint8_t*)0x7fff001fe204 = t587;
    *(uint8_t*)0x7fff001fe203 = t588;
    *(uint8_t*)0x7fff001fe202 = t589;
    *(uint8_t*)0x7fff001fe201 = t590;
    *(uint64_t*)0x7fff001fe200 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe1ff = 0x0;
    *(uint8_t*)0x7fff001fe1fe = 0x0;
    *(uint8_t*)0x7fff001fe1fd = 0x0;
    *(uint8_t*)0x7fff001fe1fc = 0x1;
    *(uint8_t*)0x7fff001fe1fb = 0x80;
    *(uint8_t*)0x7fff001fe1fa = 0x18;
    *(uint8_t*)0x7fff001fe1f9 = 0x5f;
    *(uint64_t*)0x7fff001fe1f8 = v24474;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe1f7 = 0x3d;
    *(uint8_t*)0x7fff001fe1f6 = 0xba;
    *(uint8_t*)0x7fff001fe1f5 = 0xe1;
    *(uint8_t*)0x7fff001fe1f4 = 0x58;
    *(uint8_t*)0x7fff001fe1f3 = 0x2e;
    *(uint8_t*)0x7fff001fe1f2 = 0x83;
    *(uint8_t*)0x7fff001fe1f1 = 0x6;
    *(uint64_t*)0x7fff001fe1f0 = v24322;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe1ef = 0x0;
    *(uint8_t*)0x7fff001fe1ee = 0x0;
    *(uint8_t*)0x7fff001fe1ed = 0x0;
    *(uint8_t*)0x7fff001fe1ec = 0x0;
    *(uint8_t*)0x7fff001fe1eb = 0x0;
    *(uint8_t*)0x7fff001fe1ea = 0x0;
    *(uint8_t*)0x7fff001fe1e9 = 0x0;
    *(uint64_t*)0x7fff001fe1e8 = v24368;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe1e7 = 0x81;
    *(uint8_t*)0x7fff001fe1e6 = 0xaf;
    *(uint8_t*)0x7fff001fe1e5 = 0x6d;
    *(uint8_t*)0x7fff001fe1e4 = 0xbf;
    *(uint8_t*)0x7fff001fe1e3 = 0x49;
    *(uint8_t*)0x7fff001fe1e2 = 0x21;
    *(uint8_t*)0x7fff001fe1e1 = 0x46;
    *(uint64_t*)0x7fff001fe1e0 = v24428;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe1bf = 0x0;
    *(uint8_t*)0x7fff001fe1be = 0x0;
    *(uint8_t*)0x7fff001fe1bd = 0x0;
    *(uint8_t*)0x7fff001fe1bc = 0x1;
    *(uint8_t*)0x7fff001fe1bb = 0x80;
    *(uint8_t*)0x7fff001fe1ba = 0x3;
    *(uint8_t*)0x7fff001fe1b9 = 0x2c;
    *(uint64_t*)0x7fff001fe1b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe1b7 = 0x0;
    *(uint8_t*)0x7fff001fe1b6 = 0x0;
    *(uint8_t*)0x7fff001fe1b5 = 0x0;
    *(uint8_t*)0x7fff001fe1b4 = 0x1;
    *(uint8_t*)0x7fff001fe1b3 = 0x80;
    *(uint8_t*)0x7fff001fe1b2 = 0x3;
    *(uint8_t*)0x7fff001fe1b1 = 0x2b;
    *(uint64_t*)0x7fff001fe1b0 = v24726;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe1af = 0x0;
    *(uint8_t*)0x7fff001fe1ae = 0x0;
    *(uint8_t*)0x7fff001fe1ad = 0x0;
    *(uint8_t*)0x7fff001fe1ac = 0x0;
    *(uint8_t*)0x7fff001fe1ab = 0x0;
    *(uint8_t*)0x7fff001fe1aa = 0x0;
    *(uint8_t*)0x7fff001fe1a9 = 0x0;
    *(uint64_t*)0x7fff001fe1a8 = v24711;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe1a7 = t584;
    *(uint8_t*)0x7fff001fe1a6 = t585;
    *(uint8_t*)0x7fff001fe1a5 = t586;
    *(uint8_t*)0x7fff001fe1a4 = t587;
    *(uint8_t*)0x7fff001fe1a3 = t588;
    *(uint8_t*)0x7fff001fe1a2 = t589;
    *(uint8_t*)0x7fff001fe1a1 = t590;
    *(uint64_t*)0x7fff001fe1a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe19f = 0x0;
    *(uint8_t*)0x7fff001fe19e = 0x0;
    *(uint8_t*)0x7fff001fe19d = 0x0;
    *(uint8_t*)0x7fff001fe19c = 0x1;
    *(uint8_t*)0x7fff001fe19b = 0x80;
    *(uint8_t*)0x7fff001fe19a = 0x18;
    *(uint8_t*)0x7fff001fe199 = 0x5f;
    *(uint64_t*)0x7fff001fe198 = v24742;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe197 = 0x3d;
    *(uint8_t*)0x7fff001fe196 = 0xba;
    *(uint8_t*)0x7fff001fe195 = 0xe1;
    *(uint8_t*)0x7fff001fe194 = 0x58;
    *(uint8_t*)0x7fff001fe193 = 0x2e;
    *(uint8_t*)0x7fff001fe192 = 0x83;
    *(uint8_t*)0x7fff001fe191 = 0x6;
    *(uint64_t*)0x7fff001fe190 = v24590;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe18f = 0x0;
    *(uint8_t*)0x7fff001fe18e = 0x0;
    *(uint8_t*)0x7fff001fe18d = 0x0;
    *(uint8_t*)0x7fff001fe18c = 0x0;
    *(uint8_t*)0x7fff001fe18b = 0x0;
    *(uint8_t*)0x7fff001fe18a = 0x0;
    *(uint8_t*)0x7fff001fe189 = 0x0;
    *(uint64_t*)0x7fff001fe188 = v24636;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe187 = 0x81;
    *(uint8_t*)0x7fff001fe186 = 0xaf;
    *(uint8_t*)0x7fff001fe185 = 0x6d;
    *(uint8_t*)0x7fff001fe184 = 0xbf;
    *(uint8_t*)0x7fff001fe183 = 0x49;
    *(uint8_t*)0x7fff001fe182 = 0x21;
    *(uint8_t*)0x7fff001fe181 = 0x46;
    *(uint64_t*)0x7fff001fe180 = v24696;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe15f = 0x0;
    *(uint8_t*)0x7fff001fe15e = 0x0;
    *(uint8_t*)0x7fff001fe15d = 0x0;
    *(uint8_t*)0x7fff001fe15c = 0x1;
    *(uint8_t*)0x7fff001fe15b = 0x80;
    *(uint8_t*)0x7fff001fe15a = 0x3;
    *(uint8_t*)0x7fff001fe159 = 0x2c;
    *(uint64_t*)0x7fff001fe158 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe157 = 0x0;
    *(uint8_t*)0x7fff001fe156 = 0x0;
    *(uint8_t*)0x7fff001fe155 = 0x0;
    *(uint8_t*)0x7fff001fe154 = 0x1;
    *(uint8_t*)0x7fff001fe153 = 0x80;
    *(uint8_t*)0x7fff001fe152 = 0x3;
    *(uint8_t*)0x7fff001fe151 = 0x2b;
    *(uint64_t*)0x7fff001fe150 = v24994;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe14f = 0x0;
    *(uint8_t*)0x7fff001fe14e = 0x0;
    *(uint8_t*)0x7fff001fe14d = 0x0;
    *(uint8_t*)0x7fff001fe14c = 0x0;
    *(uint8_t*)0x7fff001fe14b = 0x0;
    *(uint8_t*)0x7fff001fe14a = 0x0;
    *(uint8_t*)0x7fff001fe149 = 0x0;
    *(uint64_t*)0x7fff001fe148 = v24979;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe147 = t584;
    *(uint8_t*)0x7fff001fe146 = t585;
    *(uint8_t*)0x7fff001fe145 = t586;
    *(uint8_t*)0x7fff001fe144 = t587;
    *(uint8_t*)0x7fff001fe143 = t588;
    *(uint8_t*)0x7fff001fe142 = t589;
    *(uint8_t*)0x7fff001fe141 = t590;
    *(uint64_t*)0x7fff001fe140 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe13f = 0x0;
    *(uint8_t*)0x7fff001fe13e = 0x0;
    *(uint8_t*)0x7fff001fe13d = 0x0;
    *(uint8_t*)0x7fff001fe13c = 0x1;
    *(uint8_t*)0x7fff001fe13b = 0x80;
    *(uint8_t*)0x7fff001fe13a = 0x18;
    *(uint8_t*)0x7fff001fe139 = 0x5f;
    *(uint64_t*)0x7fff001fe138 = v25010;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe137 = 0x3d;
    *(uint8_t*)0x7fff001fe136 = 0xba;
    *(uint8_t*)0x7fff001fe135 = 0xe1;
    *(uint8_t*)0x7fff001fe134 = 0x58;
    *(uint8_t*)0x7fff001fe133 = 0x2e;
    *(uint8_t*)0x7fff001fe132 = 0x83;
    *(uint8_t*)0x7fff001fe131 = 0x6;
    *(uint64_t*)0x7fff001fe130 = v24858;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe12f = 0x0;
    *(uint8_t*)0x7fff001fe12e = 0x0;
    *(uint8_t*)0x7fff001fe12d = 0x0;
    *(uint8_t*)0x7fff001fe12c = 0x0;
    *(uint8_t*)0x7fff001fe12b = 0x0;
    *(uint8_t*)0x7fff001fe12a = 0x0;
    *(uint8_t*)0x7fff001fe129 = 0x0;
    *(uint64_t*)0x7fff001fe128 = v24904;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe127 = 0x81;
    *(uint8_t*)0x7fff001fe126 = 0xaf;
    *(uint8_t*)0x7fff001fe125 = 0x6d;
    *(uint8_t*)0x7fff001fe124 = 0xbf;
    *(uint8_t*)0x7fff001fe123 = 0x49;
    *(uint8_t*)0x7fff001fe122 = 0x21;
    *(uint8_t*)0x7fff001fe121 = 0x46;
    *(uint64_t*)0x7fff001fe120 = v24964;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe0ff = 0x0;
    *(uint8_t*)0x7fff001fe0fe = 0x0;
    *(uint8_t*)0x7fff001fe0fd = 0x0;
    *(uint8_t*)0x7fff001fe0fc = 0x1;
    *(uint8_t*)0x7fff001fe0fb = 0x80;
    *(uint8_t*)0x7fff001fe0fa = 0x3;
    *(uint8_t*)0x7fff001fe0f9 = 0x2c;
    *(uint64_t*)0x7fff001fe0f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe0f7 = 0x0;
    *(uint8_t*)0x7fff001fe0f6 = 0x0;
    *(uint8_t*)0x7fff001fe0f5 = 0x0;
    *(uint8_t*)0x7fff001fe0f4 = 0x1;
    *(uint8_t*)0x7fff001fe0f3 = 0x80;
    *(uint8_t*)0x7fff001fe0f2 = 0x3;
    *(uint8_t*)0x7fff001fe0f1 = 0x2b;
    *(uint64_t*)0x7fff001fe0f0 = v25262;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe0ef = 0x0;
    *(uint8_t*)0x7fff001fe0ee = 0x0;
    *(uint8_t*)0x7fff001fe0ed = 0x0;
    *(uint8_t*)0x7fff001fe0ec = 0x0;
    *(uint8_t*)0x7fff001fe0eb = 0x0;
    *(uint8_t*)0x7fff001fe0ea = 0x0;
    *(uint8_t*)0x7fff001fe0e9 = 0x0;
    *(uint64_t*)0x7fff001fe0e8 = v25247;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe0e7 = t584;
    *(uint8_t*)0x7fff001fe0e6 = t585;
    *(uint8_t*)0x7fff001fe0e5 = t586;
    *(uint8_t*)0x7fff001fe0e4 = t587;
    *(uint8_t*)0x7fff001fe0e3 = t588;
    *(uint8_t*)0x7fff001fe0e2 = t589;
    *(uint8_t*)0x7fff001fe0e1 = t590;
    *(uint64_t*)0x7fff001fe0e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe0df = 0x0;
    *(uint8_t*)0x7fff001fe0de = 0x0;
    *(uint8_t*)0x7fff001fe0dd = 0x0;
    *(uint8_t*)0x7fff001fe0dc = 0x1;
    *(uint8_t*)0x7fff001fe0db = 0x80;
    *(uint8_t*)0x7fff001fe0da = 0x18;
    *(uint8_t*)0x7fff001fe0d9 = 0x5f;
    *(uint64_t*)0x7fff001fe0d8 = v25278;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe0d7 = 0x3d;
    *(uint8_t*)0x7fff001fe0d6 = 0xba;
    *(uint8_t*)0x7fff001fe0d5 = 0xe1;
    *(uint8_t*)0x7fff001fe0d4 = 0x58;
    *(uint8_t*)0x7fff001fe0d3 = 0x2e;
    *(uint8_t*)0x7fff001fe0d2 = 0x83;
    *(uint8_t*)0x7fff001fe0d1 = 0x6;
    *(uint64_t*)0x7fff001fe0d0 = v25126;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe0cf = 0x0;
    *(uint8_t*)0x7fff001fe0ce = 0x0;
    *(uint8_t*)0x7fff001fe0cd = 0x0;
    *(uint8_t*)0x7fff001fe0cc = 0x0;
    *(uint8_t*)0x7fff001fe0cb = 0x0;
    *(uint8_t*)0x7fff001fe0ca = 0x0;
    *(uint8_t*)0x7fff001fe0c9 = 0x0;
    *(uint64_t*)0x7fff001fe0c8 = v25172;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe0c7 = 0x81;
    *(uint8_t*)0x7fff001fe0c6 = 0xaf;
    *(uint8_t*)0x7fff001fe0c5 = 0x6d;
    *(uint8_t*)0x7fff001fe0c4 = 0xbf;
    *(uint8_t*)0x7fff001fe0c3 = 0x49;
    *(uint8_t*)0x7fff001fe0c2 = 0x21;
    *(uint8_t*)0x7fff001fe0c1 = 0x46;
    *(uint64_t*)0x7fff001fe0c0 = v25232;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe09f = 0x0;
    *(uint8_t*)0x7fff001fe09e = 0x0;
    *(uint8_t*)0x7fff001fe09d = 0x0;
    *(uint8_t*)0x7fff001fe09c = 0x1;
    *(uint8_t*)0x7fff001fe09b = 0x80;
    *(uint8_t*)0x7fff001fe09a = 0x3;
    *(uint8_t*)0x7fff001fe099 = 0x2c;
    *(uint64_t*)0x7fff001fe098 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe097 = 0x0;
    *(uint8_t*)0x7fff001fe096 = 0x0;
    *(uint8_t*)0x7fff001fe095 = 0x0;
    *(uint8_t*)0x7fff001fe094 = 0x1;
    *(uint8_t*)0x7fff001fe093 = 0x80;
    *(uint8_t*)0x7fff001fe092 = 0x3;
    *(uint8_t*)0x7fff001fe091 = 0x2b;
    *(uint64_t*)0x7fff001fe090 = v25530;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe08f = 0x0;
    *(uint8_t*)0x7fff001fe08e = 0x0;
    *(uint8_t*)0x7fff001fe08d = 0x0;
    *(uint8_t*)0x7fff001fe08c = 0x0;
    *(uint8_t*)0x7fff001fe08b = 0x0;
    *(uint8_t*)0x7fff001fe08a = 0x0;
    *(uint8_t*)0x7fff001fe089 = 0x0;
    *(uint64_t*)0x7fff001fe088 = v25515;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe087 = t584;
    *(uint8_t*)0x7fff001fe086 = t585;
    *(uint8_t*)0x7fff001fe085 = t586;
    *(uint8_t*)0x7fff001fe084 = t587;
    *(uint8_t*)0x7fff001fe083 = t588;
    *(uint8_t*)0x7fff001fe082 = t589;
    *(uint8_t*)0x7fff001fe081 = t590;
    *(uint64_t*)0x7fff001fe080 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe07f = 0x0;
    *(uint8_t*)0x7fff001fe07e = 0x0;
    *(uint8_t*)0x7fff001fe07d = 0x0;
    *(uint8_t*)0x7fff001fe07c = 0x1;
    *(uint8_t*)0x7fff001fe07b = 0x80;
    *(uint8_t*)0x7fff001fe07a = 0x18;
    *(uint8_t*)0x7fff001fe079 = 0x5f;
    *(uint64_t*)0x7fff001fe078 = v25546;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe077 = 0x3d;
    *(uint8_t*)0x7fff001fe076 = 0xba;
    *(uint8_t*)0x7fff001fe075 = 0xe1;
    *(uint8_t*)0x7fff001fe074 = 0x58;
    *(uint8_t*)0x7fff001fe073 = 0x2e;
    *(uint8_t*)0x7fff001fe072 = 0x83;
    *(uint8_t*)0x7fff001fe071 = 0x6;
    *(uint64_t*)0x7fff001fe070 = v25394;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe06f = 0x0;
    *(uint8_t*)0x7fff001fe06e = 0x0;
    *(uint8_t*)0x7fff001fe06d = 0x0;
    *(uint8_t*)0x7fff001fe06c = 0x0;
    *(uint8_t*)0x7fff001fe06b = 0x0;
    *(uint8_t*)0x7fff001fe06a = 0x0;
    *(uint8_t*)0x7fff001fe069 = 0x0;
    *(uint64_t*)0x7fff001fe068 = v25440;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe067 = 0x81;
    *(uint8_t*)0x7fff001fe066 = 0xaf;
    *(uint8_t*)0x7fff001fe065 = 0x6d;
    *(uint8_t*)0x7fff001fe064 = 0xbf;
    *(uint8_t*)0x7fff001fe063 = 0x49;
    *(uint8_t*)0x7fff001fe062 = 0x21;
    *(uint8_t*)0x7fff001fe061 = 0x46;
    *(uint64_t*)0x7fff001fe060 = v25500;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe03f = 0x0;
    *(uint8_t*)0x7fff001fe03e = 0x0;
    *(uint8_t*)0x7fff001fe03d = 0x0;
    *(uint8_t*)0x7fff001fe03c = 0x1;
    *(uint8_t*)0x7fff001fe03b = 0x80;
    *(uint8_t*)0x7fff001fe03a = 0x3;
    *(uint8_t*)0x7fff001fe039 = 0x2c;
    *(uint64_t*)0x7fff001fe038 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe037 = 0x0;
    *(uint8_t*)0x7fff001fe036 = 0x0;
    *(uint8_t*)0x7fff001fe035 = 0x0;
    *(uint8_t*)0x7fff001fe034 = 0x1;
    *(uint8_t*)0x7fff001fe033 = 0x80;
    *(uint8_t*)0x7fff001fe032 = 0x3;
    *(uint8_t*)0x7fff001fe031 = 0x2b;
    *(uint64_t*)0x7fff001fe030 = v25798;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe02f = 0x0;
    *(uint8_t*)0x7fff001fe02e = 0x0;
    *(uint8_t*)0x7fff001fe02d = 0x0;
    *(uint8_t*)0x7fff001fe02c = 0x0;
    *(uint8_t*)0x7fff001fe02b = 0x0;
    *(uint8_t*)0x7fff001fe02a = 0x0;
    *(uint8_t*)0x7fff001fe029 = 0x0;
    *(uint64_t*)0x7fff001fe028 = v25783;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe027 = t584;
    *(uint8_t*)0x7fff001fe026 = t585;
    *(uint8_t*)0x7fff001fe025 = t586;
    *(uint8_t*)0x7fff001fe024 = t587;
    *(uint8_t*)0x7fff001fe023 = t588;
    *(uint8_t*)0x7fff001fe022 = t589;
    *(uint8_t*)0x7fff001fe021 = t590;
    *(uint64_t*)0x7fff001fe020 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe01f = 0x0;
    *(uint8_t*)0x7fff001fe01e = 0x0;
    *(uint8_t*)0x7fff001fe01d = 0x0;
    *(uint8_t*)0x7fff001fe01c = 0x1;
    *(uint8_t*)0x7fff001fe01b = 0x80;
    *(uint8_t*)0x7fff001fe01a = 0x18;
    *(uint8_t*)0x7fff001fe019 = 0x5f;
    *(uint64_t*)0x7fff001fe018 = v25814;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe017 = 0x3d;
    *(uint8_t*)0x7fff001fe016 = 0xba;
    *(uint8_t*)0x7fff001fe015 = 0xe1;
    *(uint8_t*)0x7fff001fe014 = 0x58;
    *(uint8_t*)0x7fff001fe013 = 0x2e;
    *(uint8_t*)0x7fff001fe012 = 0x83;
    *(uint8_t*)0x7fff001fe011 = 0x6;
    *(uint64_t*)0x7fff001fe010 = v25662;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe00f = 0x0;
    *(uint8_t*)0x7fff001fe00e = 0x0;
    *(uint8_t*)0x7fff001fe00d = 0x0;
    *(uint8_t*)0x7fff001fe00c = 0x0;
    *(uint8_t*)0x7fff001fe00b = 0x0;
    *(uint8_t*)0x7fff001fe00a = 0x0;
    *(uint8_t*)0x7fff001fe009 = 0x0;
    *(uint64_t*)0x7fff001fe008 = v25708;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe007 = 0x81;
    *(uint8_t*)0x7fff001fe006 = 0xaf;
    *(uint8_t*)0x7fff001fe005 = 0x6d;
    *(uint8_t*)0x7fff001fe004 = 0xbf;
    *(uint8_t*)0x7fff001fe003 = 0x49;
    *(uint8_t*)0x7fff001fe002 = 0x21;
    *(uint8_t*)0x7fff001fe001 = 0x46;
    *(uint64_t*)0x7fff001fe000 = v25768;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdfdf = 0x0;
    *(uint8_t*)0x7fff001fdfde = 0x0;
    *(uint8_t*)0x7fff001fdfdd = 0x0;
    *(uint8_t*)0x7fff001fdfdc = 0x1;
    *(uint8_t*)0x7fff001fdfdb = 0x80;
    *(uint8_t*)0x7fff001fdfda = 0x3;
    *(uint8_t*)0x7fff001fdfd9 = 0x2c;
    *(uint64_t*)0x7fff001fdfd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdfd7 = 0x0;
    *(uint8_t*)0x7fff001fdfd6 = 0x0;
    *(uint8_t*)0x7fff001fdfd5 = 0x0;
    *(uint8_t*)0x7fff001fdfd4 = 0x1;
    *(uint8_t*)0x7fff001fdfd3 = 0x80;
    *(uint8_t*)0x7fff001fdfd2 = 0x3;
    *(uint8_t*)0x7fff001fdfd1 = 0x2b;
    *(uint64_t*)0x7fff001fdfd0 = v26066;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdfcf = 0x0;
    *(uint8_t*)0x7fff001fdfce = 0x0;
    *(uint8_t*)0x7fff001fdfcd = 0x0;
    *(uint8_t*)0x7fff001fdfcc = 0x0;
    *(uint8_t*)0x7fff001fdfcb = 0x0;
    *(uint8_t*)0x7fff001fdfca = 0x0;
    *(uint8_t*)0x7fff001fdfc9 = 0x0;
    *(uint64_t*)0x7fff001fdfc8 = v26051;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdfc7 = t584;
    *(uint8_t*)0x7fff001fdfc6 = t585;
    *(uint8_t*)0x7fff001fdfc5 = t586;
    *(uint8_t*)0x7fff001fdfc4 = t587;
    *(uint8_t*)0x7fff001fdfc3 = t588;
    *(uint8_t*)0x7fff001fdfc2 = t589;
    *(uint8_t*)0x7fff001fdfc1 = t590;
    *(uint64_t*)0x7fff001fdfc0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdfbf = 0x0;
    *(uint8_t*)0x7fff001fdfbe = 0x0;
    *(uint8_t*)0x7fff001fdfbd = 0x0;
    *(uint8_t*)0x7fff001fdfbc = 0x1;
    *(uint8_t*)0x7fff001fdfbb = 0x80;
    *(uint8_t*)0x7fff001fdfba = 0x18;
    *(uint8_t*)0x7fff001fdfb9 = 0x5f;
    *(uint64_t*)0x7fff001fdfb8 = v26082;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdfb7 = 0x3d;
    *(uint8_t*)0x7fff001fdfb6 = 0xba;
    *(uint8_t*)0x7fff001fdfb5 = 0xe1;
    *(uint8_t*)0x7fff001fdfb4 = 0x58;
    *(uint8_t*)0x7fff001fdfb3 = 0x2e;
    *(uint8_t*)0x7fff001fdfb2 = 0x83;
    *(uint8_t*)0x7fff001fdfb1 = 0x6;
    *(uint64_t*)0x7fff001fdfb0 = v25930;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdfaf = 0x0;
    *(uint8_t*)0x7fff001fdfae = 0x0;
    *(uint8_t*)0x7fff001fdfad = 0x0;
    *(uint8_t*)0x7fff001fdfac = 0x0;
    *(uint8_t*)0x7fff001fdfab = 0x0;
    *(uint8_t*)0x7fff001fdfaa = 0x0;
    *(uint8_t*)0x7fff001fdfa9 = 0x0;
    *(uint64_t*)0x7fff001fdfa8 = v25976;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdfa7 = 0x81;
    *(uint8_t*)0x7fff001fdfa6 = 0xaf;
    *(uint8_t*)0x7fff001fdfa5 = 0x6d;
    *(uint8_t*)0x7fff001fdfa4 = 0xbf;
    *(uint8_t*)0x7fff001fdfa3 = 0x49;
    *(uint8_t*)0x7fff001fdfa2 = 0x21;
    *(uint8_t*)0x7fff001fdfa1 = 0x46;
    *(uint64_t*)0x7fff001fdfa0 = v26036;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdf7f = 0x0;
    *(uint8_t*)0x7fff001fdf7e = 0x0;
    *(uint8_t*)0x7fff001fdf7d = 0x0;
    *(uint8_t*)0x7fff001fdf7c = 0x1;
    *(uint8_t*)0x7fff001fdf7b = 0x80;
    *(uint8_t*)0x7fff001fdf7a = 0x3;
    *(uint8_t*)0x7fff001fdf79 = 0x2c;
    *(uint64_t*)0x7fff001fdf78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdf77 = 0x0;
    *(uint8_t*)0x7fff001fdf76 = 0x0;
    *(uint8_t*)0x7fff001fdf75 = 0x0;
    *(uint8_t*)0x7fff001fdf74 = 0x1;
    *(uint8_t*)0x7fff001fdf73 = 0x80;
    *(uint8_t*)0x7fff001fdf72 = 0x3;
    *(uint8_t*)0x7fff001fdf71 = 0x2b;
    *(uint64_t*)0x7fff001fdf70 = v26334;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdf6f = 0x0;
    *(uint8_t*)0x7fff001fdf6e = 0x0;
    *(uint8_t*)0x7fff001fdf6d = 0x0;
    *(uint8_t*)0x7fff001fdf6c = 0x0;
    *(uint8_t*)0x7fff001fdf6b = 0x0;
    *(uint8_t*)0x7fff001fdf6a = 0x0;
    *(uint8_t*)0x7fff001fdf69 = 0x0;
    *(uint64_t*)0x7fff001fdf68 = v26319;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdf67 = t584;
    *(uint8_t*)0x7fff001fdf66 = t585;
    *(uint8_t*)0x7fff001fdf65 = t586;
    *(uint8_t*)0x7fff001fdf64 = t587;
    *(uint8_t*)0x7fff001fdf63 = t588;
    *(uint8_t*)0x7fff001fdf62 = t589;
    *(uint8_t*)0x7fff001fdf61 = t590;
    *(uint64_t*)0x7fff001fdf60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdf5f = 0x0;
    *(uint8_t*)0x7fff001fdf5e = 0x0;
    *(uint8_t*)0x7fff001fdf5d = 0x0;
    *(uint8_t*)0x7fff001fdf5c = 0x1;
    *(uint8_t*)0x7fff001fdf5b = 0x80;
    *(uint8_t*)0x7fff001fdf5a = 0x18;
    *(uint8_t*)0x7fff001fdf59 = 0x5f;
    *(uint64_t*)0x7fff001fdf58 = v26350;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdf57 = 0x3d;
    *(uint8_t*)0x7fff001fdf56 = 0xba;
    *(uint8_t*)0x7fff001fdf55 = 0xe1;
    *(uint8_t*)0x7fff001fdf54 = 0x58;
    *(uint8_t*)0x7fff001fdf53 = 0x2e;
    *(uint8_t*)0x7fff001fdf52 = 0x83;
    *(uint8_t*)0x7fff001fdf51 = 0x6;
    *(uint64_t*)0x7fff001fdf50 = v26198;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdf4f = 0x0;
    *(uint8_t*)0x7fff001fdf4e = 0x0;
    *(uint8_t*)0x7fff001fdf4d = 0x0;
    *(uint8_t*)0x7fff001fdf4c = 0x0;
    *(uint8_t*)0x7fff001fdf4b = 0x0;
    *(uint8_t*)0x7fff001fdf4a = 0x0;
    *(uint8_t*)0x7fff001fdf49 = 0x0;
    *(uint64_t*)0x7fff001fdf48 = v26244;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdf47 = 0x81;
    *(uint8_t*)0x7fff001fdf46 = 0xaf;
    *(uint8_t*)0x7fff001fdf45 = 0x6d;
    *(uint8_t*)0x7fff001fdf44 = 0xbf;
    *(uint8_t*)0x7fff001fdf43 = 0x49;
    *(uint8_t*)0x7fff001fdf42 = 0x21;
    *(uint8_t*)0x7fff001fdf41 = 0x46;
    *(uint64_t*)0x7fff001fdf40 = v26304;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdf1f = 0x0;
    *(uint8_t*)0x7fff001fdf1e = 0x0;
    *(uint8_t*)0x7fff001fdf1d = 0x0;
    *(uint8_t*)0x7fff001fdf1c = 0x1;
    *(uint8_t*)0x7fff001fdf1b = 0x80;
    *(uint8_t*)0x7fff001fdf1a = 0x3;
    *(uint8_t*)0x7fff001fdf19 = 0x2c;
    *(uint64_t*)0x7fff001fdf18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdf17 = 0x0;
    *(uint8_t*)0x7fff001fdf16 = 0x0;
    *(uint8_t*)0x7fff001fdf15 = 0x0;
    *(uint8_t*)0x7fff001fdf14 = 0x1;
    *(uint8_t*)0x7fff001fdf13 = 0x80;
    *(uint8_t*)0x7fff001fdf12 = 0x3;
    *(uint8_t*)0x7fff001fdf11 = 0x2b;
    *(uint64_t*)0x7fff001fdf10 = v26602;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdf0f = 0x0;
    *(uint8_t*)0x7fff001fdf0e = 0x0;
    *(uint8_t*)0x7fff001fdf0d = 0x0;
    *(uint8_t*)0x7fff001fdf0c = 0x0;
    *(uint8_t*)0x7fff001fdf0b = 0x0;
    *(uint8_t*)0x7fff001fdf0a = 0x0;
    *(uint8_t*)0x7fff001fdf09 = 0x0;
    *(uint64_t*)0x7fff001fdf08 = v26587;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdf07 = t584;
    *(uint8_t*)0x7fff001fdf06 = t585;
    *(uint8_t*)0x7fff001fdf05 = t586;
    *(uint8_t*)0x7fff001fdf04 = t587;
    *(uint8_t*)0x7fff001fdf03 = t588;
    *(uint8_t*)0x7fff001fdf02 = t589;
    *(uint8_t*)0x7fff001fdf01 = t590;
    *(uint64_t*)0x7fff001fdf00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdeff = 0x0;
    *(uint8_t*)0x7fff001fdefe = 0x0;
    *(uint8_t*)0x7fff001fdefd = 0x0;
    *(uint8_t*)0x7fff001fdefc = 0x1;
    *(uint8_t*)0x7fff001fdefb = 0x80;
    *(uint8_t*)0x7fff001fdefa = 0x18;
    *(uint8_t*)0x7fff001fdef9 = 0x5f;
    *(uint64_t*)0x7fff001fdef8 = v26618;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdef7 = 0x3d;
    *(uint8_t*)0x7fff001fdef6 = 0xba;
    *(uint8_t*)0x7fff001fdef5 = 0xe1;
    *(uint8_t*)0x7fff001fdef4 = 0x58;
    *(uint8_t*)0x7fff001fdef3 = 0x2e;
    *(uint8_t*)0x7fff001fdef2 = 0x83;
    *(uint8_t*)0x7fff001fdef1 = 0x6;
    *(uint64_t*)0x7fff001fdef0 = v26466;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdeef = 0x0;
    *(uint8_t*)0x7fff001fdeee = 0x0;
    *(uint8_t*)0x7fff001fdeed = 0x0;
    *(uint8_t*)0x7fff001fdeec = 0x0;
    *(uint8_t*)0x7fff001fdeeb = 0x0;
    *(uint8_t*)0x7fff001fdeea = 0x0;
    *(uint8_t*)0x7fff001fdee9 = 0x0;
    *(uint64_t*)0x7fff001fdee8 = v26512;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdee7 = 0x81;
    *(uint8_t*)0x7fff001fdee6 = 0xaf;
    *(uint8_t*)0x7fff001fdee5 = 0x6d;
    *(uint8_t*)0x7fff001fdee4 = 0xbf;
    *(uint8_t*)0x7fff001fdee3 = 0x49;
    *(uint8_t*)0x7fff001fdee2 = 0x21;
    *(uint8_t*)0x7fff001fdee1 = 0x46;
    *(uint64_t*)0x7fff001fdee0 = v26572;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdebf = 0x0;
    *(uint8_t*)0x7fff001fdebe = 0x0;
    *(uint8_t*)0x7fff001fdebd = 0x0;
    *(uint8_t*)0x7fff001fdebc = 0x1;
    *(uint8_t*)0x7fff001fdebb = 0x80;
    *(uint8_t*)0x7fff001fdeba = 0x3;
    *(uint8_t*)0x7fff001fdeb9 = 0x2c;
    *(uint64_t*)0x7fff001fdeb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdeb7 = 0x0;
    *(uint8_t*)0x7fff001fdeb6 = 0x0;
    *(uint8_t*)0x7fff001fdeb5 = 0x0;
    *(uint8_t*)0x7fff001fdeb4 = 0x1;
    *(uint8_t*)0x7fff001fdeb3 = 0x80;
    *(uint8_t*)0x7fff001fdeb2 = 0x3;
    *(uint8_t*)0x7fff001fdeb1 = 0x2b;
    *(uint64_t*)0x7fff001fdeb0 = v26870;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdeaf = 0x0;
    *(uint8_t*)0x7fff001fdeae = 0x0;
    *(uint8_t*)0x7fff001fdead = 0x0;
    *(uint8_t*)0x7fff001fdeac = 0x0;
    *(uint8_t*)0x7fff001fdeab = 0x0;
    *(uint8_t*)0x7fff001fdeaa = 0x0;
    *(uint8_t*)0x7fff001fdea9 = 0x0;
    *(uint64_t*)0x7fff001fdea8 = v26855;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdea7 = t584;
    *(uint8_t*)0x7fff001fdea6 = t585;
    *(uint8_t*)0x7fff001fdea5 = t586;
    *(uint8_t*)0x7fff001fdea4 = t587;
    *(uint8_t*)0x7fff001fdea3 = t588;
    *(uint8_t*)0x7fff001fdea2 = t589;
    *(uint8_t*)0x7fff001fdea1 = t590;
    *(uint64_t*)0x7fff001fdea0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fde9f = 0x0;
    *(uint8_t*)0x7fff001fde9e = 0x0;
    *(uint8_t*)0x7fff001fde9d = 0x0;
    *(uint8_t*)0x7fff001fde9c = 0x1;
    *(uint8_t*)0x7fff001fde9b = 0x80;
    *(uint8_t*)0x7fff001fde9a = 0x18;
    *(uint8_t*)0x7fff001fde99 = 0x5f;
    *(uint64_t*)0x7fff001fde98 = v26886;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fde97 = 0x3d;
    *(uint8_t*)0x7fff001fde96 = 0xba;
    *(uint8_t*)0x7fff001fde95 = 0xe1;
    *(uint8_t*)0x7fff001fde94 = 0x58;
    *(uint8_t*)0x7fff001fde93 = 0x2e;
    *(uint8_t*)0x7fff001fde92 = 0x83;
    *(uint8_t*)0x7fff001fde91 = 0x6;
    *(uint64_t*)0x7fff001fde90 = v26734;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fde8f = 0x0;
    *(uint8_t*)0x7fff001fde8e = 0x0;
    *(uint8_t*)0x7fff001fde8d = 0x0;
    *(uint8_t*)0x7fff001fde8c = 0x0;
    *(uint8_t*)0x7fff001fde8b = 0x0;
    *(uint8_t*)0x7fff001fde8a = 0x0;
    *(uint8_t*)0x7fff001fde89 = 0x0;
    *(uint64_t*)0x7fff001fde88 = v26780;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fde87 = 0x81;
    *(uint8_t*)0x7fff001fde86 = 0xaf;
    *(uint8_t*)0x7fff001fde85 = 0x6d;
    *(uint8_t*)0x7fff001fde84 = 0xbf;
    *(uint8_t*)0x7fff001fde83 = 0x49;
    *(uint8_t*)0x7fff001fde82 = 0x21;
    *(uint8_t*)0x7fff001fde81 = 0x46;
    *(uint64_t*)0x7fff001fde80 = v26840;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fde5f = 0x0;
    *(uint8_t*)0x7fff001fde5e = 0x0;
    *(uint8_t*)0x7fff001fde5d = 0x0;
    *(uint8_t*)0x7fff001fde5c = 0x1;
    *(uint8_t*)0x7fff001fde5b = 0x80;
    *(uint8_t*)0x7fff001fde5a = 0x3;
    *(uint8_t*)0x7fff001fde59 = 0x2c;
    *(uint64_t*)0x7fff001fde58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fde57 = 0x0;
    *(uint8_t*)0x7fff001fde56 = 0x0;
    *(uint8_t*)0x7fff001fde55 = 0x0;
    *(uint8_t*)0x7fff001fde54 = 0x1;
    *(uint8_t*)0x7fff001fde53 = 0x80;
    *(uint8_t*)0x7fff001fde52 = 0x3;
    *(uint8_t*)0x7fff001fde51 = 0x2b;
    *(uint64_t*)0x7fff001fde50 = v27138;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fde4f = 0x0;
    *(uint8_t*)0x7fff001fde4e = 0x0;
    *(uint8_t*)0x7fff001fde4d = 0x0;
    *(uint8_t*)0x7fff001fde4c = 0x0;
    *(uint8_t*)0x7fff001fde4b = 0x0;
    *(uint8_t*)0x7fff001fde4a = 0x0;
    *(uint8_t*)0x7fff001fde49 = 0x0;
    *(uint64_t*)0x7fff001fde48 = v27123;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fde47 = t584;
    *(uint8_t*)0x7fff001fde46 = t585;
    *(uint8_t*)0x7fff001fde45 = t586;
    *(uint8_t*)0x7fff001fde44 = t587;
    *(uint8_t*)0x7fff001fde43 = t588;
    *(uint8_t*)0x7fff001fde42 = t589;
    *(uint8_t*)0x7fff001fde41 = t590;
    *(uint64_t*)0x7fff001fde40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fde3f = 0x0;
    *(uint8_t*)0x7fff001fde3e = 0x0;
    *(uint8_t*)0x7fff001fde3d = 0x0;
    *(uint8_t*)0x7fff001fde3c = 0x1;
    *(uint8_t*)0x7fff001fde3b = 0x80;
    *(uint8_t*)0x7fff001fde3a = 0x18;
    *(uint8_t*)0x7fff001fde39 = 0x5f;
    *(uint64_t*)0x7fff001fde38 = v27154;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fde37 = 0x3d;
    *(uint8_t*)0x7fff001fde36 = 0xba;
    *(uint8_t*)0x7fff001fde35 = 0xe1;
    *(uint8_t*)0x7fff001fde34 = 0x58;
    *(uint8_t*)0x7fff001fde33 = 0x2e;
    *(uint8_t*)0x7fff001fde32 = 0x83;
    *(uint8_t*)0x7fff001fde31 = 0x6;
    *(uint64_t*)0x7fff001fde30 = v27002;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fde2f = 0x0;
    *(uint8_t*)0x7fff001fde2e = 0x0;
    *(uint8_t*)0x7fff001fde2d = 0x0;
    *(uint8_t*)0x7fff001fde2c = 0x0;
    *(uint8_t*)0x7fff001fde2b = 0x0;
    *(uint8_t*)0x7fff001fde2a = 0x0;
    *(uint8_t*)0x7fff001fde29 = 0x0;
    *(uint64_t*)0x7fff001fde28 = v27048;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fde27 = 0x81;
    *(uint8_t*)0x7fff001fde26 = 0xaf;
    *(uint8_t*)0x7fff001fde25 = 0x6d;
    *(uint8_t*)0x7fff001fde24 = 0xbf;
    *(uint8_t*)0x7fff001fde23 = 0x49;
    *(uint8_t*)0x7fff001fde22 = 0x21;
    *(uint8_t*)0x7fff001fde21 = 0x46;
    *(uint64_t*)0x7fff001fde20 = v27108;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fddff = 0x0;
    *(uint8_t*)0x7fff001fddfe = 0x0;
    *(uint8_t*)0x7fff001fddfd = 0x0;
    *(uint8_t*)0x7fff001fddfc = 0x1;
    *(uint8_t*)0x7fff001fddfb = 0x80;
    *(uint8_t*)0x7fff001fddfa = 0x3;
    *(uint8_t*)0x7fff001fddf9 = 0x2c;
    *(uint64_t*)0x7fff001fddf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fddf7 = 0x0;
    *(uint8_t*)0x7fff001fddf6 = 0x0;
    *(uint8_t*)0x7fff001fddf5 = 0x0;
    *(uint8_t*)0x7fff001fddf4 = 0x1;
    *(uint8_t*)0x7fff001fddf3 = 0x80;
    *(uint8_t*)0x7fff001fddf2 = 0x3;
    *(uint8_t*)0x7fff001fddf1 = 0x2b;
    *(uint64_t*)0x7fff001fddf0 = v27406;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fddef = 0x0;
    *(uint8_t*)0x7fff001fddee = 0x0;
    *(uint8_t*)0x7fff001fdded = 0x0;
    *(uint8_t*)0x7fff001fddec = 0x0;
    *(uint8_t*)0x7fff001fddeb = 0x0;
    *(uint8_t*)0x7fff001fddea = 0x0;
    *(uint8_t*)0x7fff001fdde9 = 0x0;
    *(uint64_t*)0x7fff001fdde8 = v27391;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdde7 = t584;
    *(uint8_t*)0x7fff001fdde6 = t585;
    *(uint8_t*)0x7fff001fdde5 = t586;
    *(uint8_t*)0x7fff001fdde4 = t587;
    *(uint8_t*)0x7fff001fdde3 = t588;
    *(uint8_t*)0x7fff001fdde2 = t589;
    *(uint8_t*)0x7fff001fdde1 = t590;
    *(uint64_t*)0x7fff001fdde0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdddf = 0x0;
    *(uint8_t*)0x7fff001fddde = 0x0;
    *(uint8_t*)0x7fff001fdddd = 0x0;
    *(uint8_t*)0x7fff001fdddc = 0x1;
    *(uint8_t*)0x7fff001fdddb = 0x80;
    *(uint8_t*)0x7fff001fddda = 0x18;
    *(uint8_t*)0x7fff001fddd9 = 0x5f;
    *(uint64_t*)0x7fff001fddd8 = v27422;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fddd7 = 0x3d;
    *(uint8_t*)0x7fff001fddd6 = 0xba;
    *(uint8_t*)0x7fff001fddd5 = 0xe1;
    *(uint8_t*)0x7fff001fddd4 = 0x58;
    *(uint8_t*)0x7fff001fddd3 = 0x2e;
    *(uint8_t*)0x7fff001fddd2 = 0x83;
    *(uint8_t*)0x7fff001fddd1 = 0x6;
    *(uint64_t*)0x7fff001fddd0 = v27270;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fddcf = 0x0;
    *(uint8_t*)0x7fff001fddce = 0x0;
    *(uint8_t*)0x7fff001fddcd = 0x0;
    *(uint8_t*)0x7fff001fddcc = 0x0;
    *(uint8_t*)0x7fff001fddcb = 0x0;
    *(uint8_t*)0x7fff001fddca = 0x0;
    *(uint8_t*)0x7fff001fddc9 = 0x0;
    *(uint64_t*)0x7fff001fddc8 = v27316;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fddc7 = 0x81;
    *(uint8_t*)0x7fff001fddc6 = 0xaf;
    *(uint8_t*)0x7fff001fddc5 = 0x6d;
    *(uint8_t*)0x7fff001fddc4 = 0xbf;
    *(uint8_t*)0x7fff001fddc3 = 0x49;
    *(uint8_t*)0x7fff001fddc2 = 0x21;
    *(uint8_t*)0x7fff001fddc1 = 0x46;
    *(uint64_t*)0x7fff001fddc0 = v27376;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdd9f = 0x0;
    *(uint8_t*)0x7fff001fdd9e = 0x0;
    *(uint8_t*)0x7fff001fdd9d = 0x0;
    *(uint8_t*)0x7fff001fdd9c = 0x1;
    *(uint8_t*)0x7fff001fdd9b = 0x80;
    *(uint8_t*)0x7fff001fdd9a = 0x3;
    *(uint8_t*)0x7fff001fdd99 = 0x2c;
    *(uint64_t*)0x7fff001fdd98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdd97 = 0x0;
    *(uint8_t*)0x7fff001fdd96 = 0x0;
    *(uint8_t*)0x7fff001fdd95 = 0x0;
    *(uint8_t*)0x7fff001fdd94 = 0x1;
    *(uint8_t*)0x7fff001fdd93 = 0x80;
    *(uint8_t*)0x7fff001fdd92 = 0x3;
    *(uint8_t*)0x7fff001fdd91 = 0x2b;
    *(uint64_t*)0x7fff001fdd90 = v27674;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdd8f = 0x0;
    *(uint8_t*)0x7fff001fdd8e = 0x0;
    *(uint8_t*)0x7fff001fdd8d = 0x0;
    *(uint8_t*)0x7fff001fdd8c = 0x0;
    *(uint8_t*)0x7fff001fdd8b = 0x0;
    *(uint8_t*)0x7fff001fdd8a = 0x0;
    *(uint8_t*)0x7fff001fdd89 = 0x0;
    *(uint64_t*)0x7fff001fdd88 = v27659;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdd87 = t584;
    *(uint8_t*)0x7fff001fdd86 = t585;
    *(uint8_t*)0x7fff001fdd85 = t586;
    *(uint8_t*)0x7fff001fdd84 = t587;
    *(uint8_t*)0x7fff001fdd83 = t588;
    *(uint8_t*)0x7fff001fdd82 = t589;
    *(uint8_t*)0x7fff001fdd81 = t590;
    *(uint64_t*)0x7fff001fdd80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdd7f = 0x0;
    *(uint8_t*)0x7fff001fdd7e = 0x0;
    *(uint8_t*)0x7fff001fdd7d = 0x0;
    *(uint8_t*)0x7fff001fdd7c = 0x1;
    *(uint8_t*)0x7fff001fdd7b = 0x80;
    *(uint8_t*)0x7fff001fdd7a = 0x18;
    *(uint8_t*)0x7fff001fdd79 = 0x5f;
    *(uint64_t*)0x7fff001fdd78 = v27690;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdd77 = 0x3d;
    *(uint8_t*)0x7fff001fdd76 = 0xba;
    *(uint8_t*)0x7fff001fdd75 = 0xe1;
    *(uint8_t*)0x7fff001fdd74 = 0x58;
    *(uint8_t*)0x7fff001fdd73 = 0x2e;
    *(uint8_t*)0x7fff001fdd72 = 0x83;
    *(uint8_t*)0x7fff001fdd71 = 0x6;
    *(uint64_t*)0x7fff001fdd70 = v27538;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdd6f = 0x0;
    *(uint8_t*)0x7fff001fdd6e = 0x0;
    *(uint8_t*)0x7fff001fdd6d = 0x0;
    *(uint8_t*)0x7fff001fdd6c = 0x0;
    *(uint8_t*)0x7fff001fdd6b = 0x0;
    *(uint8_t*)0x7fff001fdd6a = 0x0;
    *(uint8_t*)0x7fff001fdd69 = 0x0;
    *(uint64_t*)0x7fff001fdd68 = v27584;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdd67 = 0x81;
    *(uint8_t*)0x7fff001fdd66 = 0xaf;
    *(uint8_t*)0x7fff001fdd65 = 0x6d;
    *(uint8_t*)0x7fff001fdd64 = 0xbf;
    *(uint8_t*)0x7fff001fdd63 = 0x49;
    *(uint8_t*)0x7fff001fdd62 = 0x21;
    *(uint8_t*)0x7fff001fdd61 = 0x46;
    *(uint64_t*)0x7fff001fdd60 = v27644;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdd3f = 0x0;
    *(uint8_t*)0x7fff001fdd3e = 0x0;
    *(uint8_t*)0x7fff001fdd3d = 0x0;
    *(uint8_t*)0x7fff001fdd3c = 0x1;
    *(uint8_t*)0x7fff001fdd3b = 0x80;
    *(uint8_t*)0x7fff001fdd3a = 0x3;
    *(uint8_t*)0x7fff001fdd39 = 0x2c;
    *(uint64_t*)0x7fff001fdd38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdd37 = 0x0;
    *(uint8_t*)0x7fff001fdd36 = 0x0;
    *(uint8_t*)0x7fff001fdd35 = 0x0;
    *(uint8_t*)0x7fff001fdd34 = 0x1;
    *(uint8_t*)0x7fff001fdd33 = 0x80;
    *(uint8_t*)0x7fff001fdd32 = 0x3;
    *(uint8_t*)0x7fff001fdd31 = 0x2b;
    *(uint64_t*)0x7fff001fdd30 = v27942;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdd2f = 0x0;
    *(uint8_t*)0x7fff001fdd2e = 0x0;
    *(uint8_t*)0x7fff001fdd2d = 0x0;
    *(uint8_t*)0x7fff001fdd2c = 0x0;
    *(uint8_t*)0x7fff001fdd2b = 0x0;
    *(uint8_t*)0x7fff001fdd2a = 0x0;
    *(uint8_t*)0x7fff001fdd29 = 0x0;
    *(uint64_t*)0x7fff001fdd28 = v27927;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdd27 = t584;
    *(uint8_t*)0x7fff001fdd26 = t585;
    *(uint8_t*)0x7fff001fdd25 = t586;
    *(uint8_t*)0x7fff001fdd24 = t587;
    *(uint8_t*)0x7fff001fdd23 = t588;
    *(uint8_t*)0x7fff001fdd22 = t589;
    *(uint8_t*)0x7fff001fdd21 = t590;
    *(uint64_t*)0x7fff001fdd20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdd1f = 0x0;
    *(uint8_t*)0x7fff001fdd1e = 0x0;
    *(uint8_t*)0x7fff001fdd1d = 0x0;
    *(uint8_t*)0x7fff001fdd1c = 0x1;
    *(uint8_t*)0x7fff001fdd1b = 0x80;
    *(uint8_t*)0x7fff001fdd1a = 0x18;
    *(uint8_t*)0x7fff001fdd19 = 0x5f;
    *(uint64_t*)0x7fff001fdd18 = v27958;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdd17 = 0x3d;
    *(uint8_t*)0x7fff001fdd16 = 0xba;
    *(uint8_t*)0x7fff001fdd15 = 0xe1;
    *(uint8_t*)0x7fff001fdd14 = 0x58;
    *(uint8_t*)0x7fff001fdd13 = 0x2e;
    *(uint8_t*)0x7fff001fdd12 = 0x83;
    *(uint8_t*)0x7fff001fdd11 = 0x6;
    *(uint64_t*)0x7fff001fdd10 = v27806;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdd0f = 0x0;
    *(uint8_t*)0x7fff001fdd0e = 0x0;
    *(uint8_t*)0x7fff001fdd0d = 0x0;
    *(uint8_t*)0x7fff001fdd0c = 0x0;
    *(uint8_t*)0x7fff001fdd0b = 0x0;
    *(uint8_t*)0x7fff001fdd0a = 0x0;
    *(uint8_t*)0x7fff001fdd09 = 0x0;
    *(uint64_t*)0x7fff001fdd08 = v27852;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdd07 = 0x81;
    *(uint8_t*)0x7fff001fdd06 = 0xaf;
    *(uint8_t*)0x7fff001fdd05 = 0x6d;
    *(uint8_t*)0x7fff001fdd04 = 0xbf;
    *(uint8_t*)0x7fff001fdd03 = 0x49;
    *(uint8_t*)0x7fff001fdd02 = 0x21;
    *(uint8_t*)0x7fff001fdd01 = 0x46;
    *(uint64_t*)0x7fff001fdd00 = v27912;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdcdf = 0x0;
    *(uint8_t*)0x7fff001fdcde = 0x0;
    *(uint8_t*)0x7fff001fdcdd = 0x0;
    *(uint8_t*)0x7fff001fdcdc = 0x1;
    *(uint8_t*)0x7fff001fdcdb = 0x80;
    *(uint8_t*)0x7fff001fdcda = 0x3;
    *(uint8_t*)0x7fff001fdcd9 = 0x2c;
    *(uint64_t*)0x7fff001fdcd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdcd7 = 0x0;
    *(uint8_t*)0x7fff001fdcd6 = 0x0;
    *(uint8_t*)0x7fff001fdcd5 = 0x0;
    *(uint8_t*)0x7fff001fdcd4 = 0x1;
    *(uint8_t*)0x7fff001fdcd3 = 0x80;
    *(uint8_t*)0x7fff001fdcd2 = 0x3;
    *(uint8_t*)0x7fff001fdcd1 = 0x2b;
    *(uint64_t*)0x7fff001fdcd0 = v28210;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdccf = 0x0;
    *(uint8_t*)0x7fff001fdcce = 0x0;
    *(uint8_t*)0x7fff001fdccd = 0x0;
    *(uint8_t*)0x7fff001fdccc = 0x0;
    *(uint8_t*)0x7fff001fdccb = 0x0;
    *(uint8_t*)0x7fff001fdcca = 0x0;
    *(uint8_t*)0x7fff001fdcc9 = 0x0;
    *(uint64_t*)0x7fff001fdcc8 = v28195;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdcc7 = t584;
    *(uint8_t*)0x7fff001fdcc6 = t585;
    *(uint8_t*)0x7fff001fdcc5 = t586;
    *(uint8_t*)0x7fff001fdcc4 = t587;
    *(uint8_t*)0x7fff001fdcc3 = t588;
    *(uint8_t*)0x7fff001fdcc2 = t589;
    *(uint8_t*)0x7fff001fdcc1 = t590;
    *(uint64_t*)0x7fff001fdcc0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdcbf = 0x0;
    *(uint8_t*)0x7fff001fdcbe = 0x0;
    *(uint8_t*)0x7fff001fdcbd = 0x0;
    *(uint8_t*)0x7fff001fdcbc = 0x1;
    *(uint8_t*)0x7fff001fdcbb = 0x80;
    *(uint8_t*)0x7fff001fdcba = 0x18;
    *(uint8_t*)0x7fff001fdcb9 = 0x5f;
    *(uint64_t*)0x7fff001fdcb8 = v28226;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdcb7 = 0x3d;
    *(uint8_t*)0x7fff001fdcb6 = 0xba;
    *(uint8_t*)0x7fff001fdcb5 = 0xe1;
    *(uint8_t*)0x7fff001fdcb4 = 0x58;
    *(uint8_t*)0x7fff001fdcb3 = 0x2e;
    *(uint8_t*)0x7fff001fdcb2 = 0x83;
    *(uint8_t*)0x7fff001fdcb1 = 0x6;
    *(uint64_t*)0x7fff001fdcb0 = v28074;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdcaf = 0x0;
    *(uint8_t*)0x7fff001fdcae = 0x0;
    *(uint8_t*)0x7fff001fdcad = 0x0;
    *(uint8_t*)0x7fff001fdcac = 0x0;
    *(uint8_t*)0x7fff001fdcab = 0x0;
    *(uint8_t*)0x7fff001fdcaa = 0x0;
    *(uint8_t*)0x7fff001fdca9 = 0x0;
    *(uint64_t*)0x7fff001fdca8 = v28120;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdca7 = 0x81;
    *(uint8_t*)0x7fff001fdca6 = 0xaf;
    *(uint8_t*)0x7fff001fdca5 = 0x6d;
    *(uint8_t*)0x7fff001fdca4 = 0xbf;
    *(uint8_t*)0x7fff001fdca3 = 0x49;
    *(uint8_t*)0x7fff001fdca2 = 0x21;
    *(uint8_t*)0x7fff001fdca1 = 0x46;
    *(uint64_t*)0x7fff001fdca0 = v28180;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdc7f = 0x0;
    *(uint8_t*)0x7fff001fdc7e = 0x0;
    *(uint8_t*)0x7fff001fdc7d = 0x0;
    *(uint8_t*)0x7fff001fdc7c = 0x1;
    *(uint8_t*)0x7fff001fdc7b = 0x80;
    *(uint8_t*)0x7fff001fdc7a = 0x3;
    *(uint8_t*)0x7fff001fdc79 = 0x2c;
    *(uint64_t*)0x7fff001fdc78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdc77 = 0x0;
    *(uint8_t*)0x7fff001fdc76 = 0x0;
    *(uint8_t*)0x7fff001fdc75 = 0x0;
    *(uint8_t*)0x7fff001fdc74 = 0x1;
    *(uint8_t*)0x7fff001fdc73 = 0x80;
    *(uint8_t*)0x7fff001fdc72 = 0x3;
    *(uint8_t*)0x7fff001fdc71 = 0x2b;
    *(uint64_t*)0x7fff001fdc70 = v28478;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdc6f = 0x0;
    *(uint8_t*)0x7fff001fdc6e = 0x0;
    *(uint8_t*)0x7fff001fdc6d = 0x0;
    *(uint8_t*)0x7fff001fdc6c = 0x0;
    *(uint8_t*)0x7fff001fdc6b = 0x0;
    *(uint8_t*)0x7fff001fdc6a = 0x0;
    *(uint8_t*)0x7fff001fdc69 = 0x0;
    *(uint64_t*)0x7fff001fdc68 = v28463;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdc67 = t584;
    *(uint8_t*)0x7fff001fdc66 = t585;
    *(uint8_t*)0x7fff001fdc65 = t586;
    *(uint8_t*)0x7fff001fdc64 = t587;
    *(uint8_t*)0x7fff001fdc63 = t588;
    *(uint8_t*)0x7fff001fdc62 = t589;
    *(uint8_t*)0x7fff001fdc61 = t590;
    *(uint64_t*)0x7fff001fdc60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdc5f = 0x0;
    *(uint8_t*)0x7fff001fdc5e = 0x0;
    *(uint8_t*)0x7fff001fdc5d = 0x0;
    *(uint8_t*)0x7fff001fdc5c = 0x1;
    *(uint8_t*)0x7fff001fdc5b = 0x80;
    *(uint8_t*)0x7fff001fdc5a = 0x18;
    *(uint8_t*)0x7fff001fdc59 = 0x5f;
    *(uint64_t*)0x7fff001fdc58 = v28494;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdc57 = 0x3d;
    *(uint8_t*)0x7fff001fdc56 = 0xba;
    *(uint8_t*)0x7fff001fdc55 = 0xe1;
    *(uint8_t*)0x7fff001fdc54 = 0x58;
    *(uint8_t*)0x7fff001fdc53 = 0x2e;
    *(uint8_t*)0x7fff001fdc52 = 0x83;
    *(uint8_t*)0x7fff001fdc51 = 0x6;
    *(uint64_t*)0x7fff001fdc50 = v28342;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdc4f = 0x0;
    *(uint8_t*)0x7fff001fdc4e = 0x0;
    *(uint8_t*)0x7fff001fdc4d = 0x0;
    *(uint8_t*)0x7fff001fdc4c = 0x0;
    *(uint8_t*)0x7fff001fdc4b = 0x0;
    *(uint8_t*)0x7fff001fdc4a = 0x0;
    *(uint8_t*)0x7fff001fdc49 = 0x0;
    *(uint64_t*)0x7fff001fdc48 = v28388;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdc47 = 0x81;
    *(uint8_t*)0x7fff001fdc46 = 0xaf;
    *(uint8_t*)0x7fff001fdc45 = 0x6d;
    *(uint8_t*)0x7fff001fdc44 = 0xbf;
    *(uint8_t*)0x7fff001fdc43 = 0x49;
    *(uint8_t*)0x7fff001fdc42 = 0x21;
    *(uint8_t*)0x7fff001fdc41 = 0x46;
    *(uint64_t*)0x7fff001fdc40 = v28448;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdc1f = 0x0;
    *(uint8_t*)0x7fff001fdc1e = 0x0;
    *(uint8_t*)0x7fff001fdc1d = 0x0;
    *(uint8_t*)0x7fff001fdc1c = 0x1;
    *(uint8_t*)0x7fff001fdc1b = 0x80;
    *(uint8_t*)0x7fff001fdc1a = 0x3;
    *(uint8_t*)0x7fff001fdc19 = 0x2c;
    *(uint64_t*)0x7fff001fdc18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdc17 = 0x0;
    *(uint8_t*)0x7fff001fdc16 = 0x0;
    *(uint8_t*)0x7fff001fdc15 = 0x0;
    *(uint8_t*)0x7fff001fdc14 = 0x1;
    *(uint8_t*)0x7fff001fdc13 = 0x80;
    *(uint8_t*)0x7fff001fdc12 = 0x3;
    *(uint8_t*)0x7fff001fdc11 = 0x2b;
    *(uint64_t*)0x7fff001fdc10 = v28746;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdc0f = 0x0;
    *(uint8_t*)0x7fff001fdc0e = 0x0;
    *(uint8_t*)0x7fff001fdc0d = 0x0;
    *(uint8_t*)0x7fff001fdc0c = 0x0;
    *(uint8_t*)0x7fff001fdc0b = 0x0;
    *(uint8_t*)0x7fff001fdc0a = 0x0;
    *(uint8_t*)0x7fff001fdc09 = 0x0;
    *(uint64_t*)0x7fff001fdc08 = v28731;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdc07 = t584;
    *(uint8_t*)0x7fff001fdc06 = t585;
    *(uint8_t*)0x7fff001fdc05 = t586;
    *(uint8_t*)0x7fff001fdc04 = t587;
    *(uint8_t*)0x7fff001fdc03 = t588;
    *(uint8_t*)0x7fff001fdc02 = t589;
    *(uint8_t*)0x7fff001fdc01 = t590;
    *(uint64_t*)0x7fff001fdc00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdbff = 0x0;
    *(uint8_t*)0x7fff001fdbfe = 0x0;
    *(uint8_t*)0x7fff001fdbfd = 0x0;
    *(uint8_t*)0x7fff001fdbfc = 0x1;
    *(uint8_t*)0x7fff001fdbfb = 0x80;
    *(uint8_t*)0x7fff001fdbfa = 0x18;
    *(uint8_t*)0x7fff001fdbf9 = 0x5f;
    *(uint64_t*)0x7fff001fdbf8 = v28762;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdbf7 = 0x3d;
    *(uint8_t*)0x7fff001fdbf6 = 0xba;
    *(uint8_t*)0x7fff001fdbf5 = 0xe1;
    *(uint8_t*)0x7fff001fdbf4 = 0x58;
    *(uint8_t*)0x7fff001fdbf3 = 0x2e;
    *(uint8_t*)0x7fff001fdbf2 = 0x83;
    *(uint8_t*)0x7fff001fdbf1 = 0x6;
    *(uint64_t*)0x7fff001fdbf0 = v28610;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdbef = 0x0;
    *(uint8_t*)0x7fff001fdbee = 0x0;
    *(uint8_t*)0x7fff001fdbed = 0x0;
    *(uint8_t*)0x7fff001fdbec = 0x0;
    *(uint8_t*)0x7fff001fdbeb = 0x0;
    *(uint8_t*)0x7fff001fdbea = 0x0;
    *(uint8_t*)0x7fff001fdbe9 = 0x0;
    *(uint64_t*)0x7fff001fdbe8 = v28656;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdbe7 = 0x81;
    *(uint8_t*)0x7fff001fdbe6 = 0xaf;
    *(uint8_t*)0x7fff001fdbe5 = 0x6d;
    *(uint8_t*)0x7fff001fdbe4 = 0xbf;
    *(uint8_t*)0x7fff001fdbe3 = 0x49;
    *(uint8_t*)0x7fff001fdbe2 = 0x21;
    *(uint8_t*)0x7fff001fdbe1 = 0x46;
    *(uint64_t*)0x7fff001fdbe0 = v28716;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdbbf = 0x0;
    *(uint8_t*)0x7fff001fdbbe = 0x0;
    *(uint8_t*)0x7fff001fdbbd = 0x0;
    *(uint8_t*)0x7fff001fdbbc = 0x1;
    *(uint8_t*)0x7fff001fdbbb = 0x80;
    *(uint8_t*)0x7fff001fdbba = 0x3;
    *(uint8_t*)0x7fff001fdbb9 = 0x2c;
    *(uint64_t*)0x7fff001fdbb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdbb7 = 0x0;
    *(uint8_t*)0x7fff001fdbb6 = 0x0;
    *(uint8_t*)0x7fff001fdbb5 = 0x0;
    *(uint8_t*)0x7fff001fdbb4 = 0x1;
    *(uint8_t*)0x7fff001fdbb3 = 0x80;
    *(uint8_t*)0x7fff001fdbb2 = 0x3;
    *(uint8_t*)0x7fff001fdbb1 = 0x2b;
    *(uint64_t*)0x7fff001fdbb0 = v29014;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdbaf = 0x0;
    *(uint8_t*)0x7fff001fdbae = 0x0;
    *(uint8_t*)0x7fff001fdbad = 0x0;
    *(uint8_t*)0x7fff001fdbac = 0x0;
    *(uint8_t*)0x7fff001fdbab = 0x0;
    *(uint8_t*)0x7fff001fdbaa = 0x0;
    *(uint8_t*)0x7fff001fdba9 = 0x0;
    *(uint64_t*)0x7fff001fdba8 = v28999;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdba7 = t584;
    *(uint8_t*)0x7fff001fdba6 = t585;
    *(uint8_t*)0x7fff001fdba5 = t586;
    *(uint8_t*)0x7fff001fdba4 = t587;
    *(uint8_t*)0x7fff001fdba3 = t588;
    *(uint8_t*)0x7fff001fdba2 = t589;
    *(uint8_t*)0x7fff001fdba1 = t590;
    *(uint64_t*)0x7fff001fdba0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdb9f = 0x0;
    *(uint8_t*)0x7fff001fdb9e = 0x0;
    *(uint8_t*)0x7fff001fdb9d = 0x0;
    *(uint8_t*)0x7fff001fdb9c = 0x1;
    *(uint8_t*)0x7fff001fdb9b = 0x80;
    *(uint8_t*)0x7fff001fdb9a = 0x18;
    *(uint8_t*)0x7fff001fdb99 = 0x5f;
    *(uint64_t*)0x7fff001fdb98 = v29030;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdb97 = 0x3d;
    *(uint8_t*)0x7fff001fdb96 = 0xba;
    *(uint8_t*)0x7fff001fdb95 = 0xe1;
    *(uint8_t*)0x7fff001fdb94 = 0x58;
    *(uint8_t*)0x7fff001fdb93 = 0x2e;
    *(uint8_t*)0x7fff001fdb92 = 0x83;
    *(uint8_t*)0x7fff001fdb91 = 0x6;
    *(uint64_t*)0x7fff001fdb90 = v28878;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdb8f = 0x0;
    *(uint8_t*)0x7fff001fdb8e = 0x0;
    *(uint8_t*)0x7fff001fdb8d = 0x0;
    *(uint8_t*)0x7fff001fdb8c = 0x0;
    *(uint8_t*)0x7fff001fdb8b = 0x0;
    *(uint8_t*)0x7fff001fdb8a = 0x0;
    *(uint8_t*)0x7fff001fdb89 = 0x0;
    *(uint64_t*)0x7fff001fdb88 = v28924;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdb87 = 0x81;
    *(uint8_t*)0x7fff001fdb86 = 0xaf;
    *(uint8_t*)0x7fff001fdb85 = 0x6d;
    *(uint8_t*)0x7fff001fdb84 = 0xbf;
    *(uint8_t*)0x7fff001fdb83 = 0x49;
    *(uint8_t*)0x7fff001fdb82 = 0x21;
    *(uint8_t*)0x7fff001fdb81 = 0x46;
    *(uint64_t*)0x7fff001fdb80 = v28984;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdb5f = 0x0;
    *(uint8_t*)0x7fff001fdb5e = 0x0;
    *(uint8_t*)0x7fff001fdb5d = 0x0;
    *(uint8_t*)0x7fff001fdb5c = 0x1;
    *(uint8_t*)0x7fff001fdb5b = 0x80;
    *(uint8_t*)0x7fff001fdb5a = 0x3;
    *(uint8_t*)0x7fff001fdb59 = 0x2c;
    *(uint64_t*)0x7fff001fdb58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdb57 = 0x0;
    *(uint8_t*)0x7fff001fdb56 = 0x0;
    *(uint8_t*)0x7fff001fdb55 = 0x0;
    *(uint8_t*)0x7fff001fdb54 = 0x1;
    *(uint8_t*)0x7fff001fdb53 = 0x80;
    *(uint8_t*)0x7fff001fdb52 = 0x3;
    *(uint8_t*)0x7fff001fdb51 = 0x2b;
    *(uint64_t*)0x7fff001fdb50 = v29282;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdb4f = 0x0;
    *(uint8_t*)0x7fff001fdb4e = 0x0;
    *(uint8_t*)0x7fff001fdb4d = 0x0;
    *(uint8_t*)0x7fff001fdb4c = 0x0;
    *(uint8_t*)0x7fff001fdb4b = 0x0;
    *(uint8_t*)0x7fff001fdb4a = 0x0;
    *(uint8_t*)0x7fff001fdb49 = 0x0;
    *(uint64_t*)0x7fff001fdb48 = v29267;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdb47 = t584;
    *(uint8_t*)0x7fff001fdb46 = t585;
    *(uint8_t*)0x7fff001fdb45 = t586;
    *(uint8_t*)0x7fff001fdb44 = t587;
    *(uint8_t*)0x7fff001fdb43 = t588;
    *(uint8_t*)0x7fff001fdb42 = t589;
    *(uint8_t*)0x7fff001fdb41 = t590;
    *(uint64_t*)0x7fff001fdb40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdb3f = 0x0;
    *(uint8_t*)0x7fff001fdb3e = 0x0;
    *(uint8_t*)0x7fff001fdb3d = 0x0;
    *(uint8_t*)0x7fff001fdb3c = 0x1;
    *(uint8_t*)0x7fff001fdb3b = 0x80;
    *(uint8_t*)0x7fff001fdb3a = 0x18;
    *(uint8_t*)0x7fff001fdb39 = 0x5f;
    *(uint64_t*)0x7fff001fdb38 = v29298;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdb37 = 0x3d;
    *(uint8_t*)0x7fff001fdb36 = 0xba;
    *(uint8_t*)0x7fff001fdb35 = 0xe1;
    *(uint8_t*)0x7fff001fdb34 = 0x58;
    *(uint8_t*)0x7fff001fdb33 = 0x2e;
    *(uint8_t*)0x7fff001fdb32 = 0x83;
    *(uint8_t*)0x7fff001fdb31 = 0x6;
    *(uint64_t*)0x7fff001fdb30 = v29146;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdb2f = 0x0;
    *(uint8_t*)0x7fff001fdb2e = 0x0;
    *(uint8_t*)0x7fff001fdb2d = 0x0;
    *(uint8_t*)0x7fff001fdb2c = 0x0;
    *(uint8_t*)0x7fff001fdb2b = 0x0;
    *(uint8_t*)0x7fff001fdb2a = 0x0;
    *(uint8_t*)0x7fff001fdb29 = 0x0;
    *(uint64_t*)0x7fff001fdb28 = v29192;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdb27 = 0x81;
    *(uint8_t*)0x7fff001fdb26 = 0xaf;
    *(uint8_t*)0x7fff001fdb25 = 0x6d;
    *(uint8_t*)0x7fff001fdb24 = 0xbf;
    *(uint8_t*)0x7fff001fdb23 = 0x49;
    *(uint8_t*)0x7fff001fdb22 = 0x21;
    *(uint8_t*)0x7fff001fdb21 = 0x46;
    *(uint64_t*)0x7fff001fdb20 = v29252;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdaff = 0x0;
    *(uint8_t*)0x7fff001fdafe = 0x0;
    *(uint8_t*)0x7fff001fdafd = 0x0;
    *(uint8_t*)0x7fff001fdafc = 0x1;
    *(uint8_t*)0x7fff001fdafb = 0x80;
    *(uint8_t*)0x7fff001fdafa = 0x3;
    *(uint8_t*)0x7fff001fdaf9 = 0x2c;
    *(uint64_t*)0x7fff001fdaf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdaf7 = 0x0;
    *(uint8_t*)0x7fff001fdaf6 = 0x0;
    *(uint8_t*)0x7fff001fdaf5 = 0x0;
    *(uint8_t*)0x7fff001fdaf4 = 0x1;
    *(uint8_t*)0x7fff001fdaf3 = 0x80;
    *(uint8_t*)0x7fff001fdaf2 = 0x3;
    *(uint8_t*)0x7fff001fdaf1 = 0x2b;
    *(uint64_t*)0x7fff001fdaf0 = v29550;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdaef = 0x0;
    *(uint8_t*)0x7fff001fdaee = 0x0;
    *(uint8_t*)0x7fff001fdaed = 0x0;
    *(uint8_t*)0x7fff001fdaec = 0x0;
    *(uint8_t*)0x7fff001fdaeb = 0x0;
    *(uint8_t*)0x7fff001fdaea = 0x0;
    *(uint8_t*)0x7fff001fdae9 = 0x0;
    *(uint64_t*)0x7fff001fdae8 = v29535;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdae7 = t584;
    *(uint8_t*)0x7fff001fdae6 = t585;
    *(uint8_t*)0x7fff001fdae5 = t586;
    *(uint8_t*)0x7fff001fdae4 = t587;
    *(uint8_t*)0x7fff001fdae3 = t588;
    *(uint8_t*)0x7fff001fdae2 = t589;
    *(uint8_t*)0x7fff001fdae1 = t590;
    *(uint64_t*)0x7fff001fdae0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdadf = 0x0;
    *(uint8_t*)0x7fff001fdade = 0x0;
    *(uint8_t*)0x7fff001fdadd = 0x0;
    *(uint8_t*)0x7fff001fdadc = 0x1;
    *(uint8_t*)0x7fff001fdadb = 0x80;
    *(uint8_t*)0x7fff001fdada = 0x18;
    *(uint8_t*)0x7fff001fdad9 = 0x5f;
    *(uint64_t*)0x7fff001fdad8 = v29566;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdad7 = 0x3d;
    *(uint8_t*)0x7fff001fdad6 = 0xba;
    *(uint8_t*)0x7fff001fdad5 = 0xe1;
    *(uint8_t*)0x7fff001fdad4 = 0x58;
    *(uint8_t*)0x7fff001fdad3 = 0x2e;
    *(uint8_t*)0x7fff001fdad2 = 0x83;
    *(uint8_t*)0x7fff001fdad1 = 0x6;
    *(uint64_t*)0x7fff001fdad0 = v29414;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdacf = 0x0;
    *(uint8_t*)0x7fff001fdace = 0x0;
    *(uint8_t*)0x7fff001fdacd = 0x0;
    *(uint8_t*)0x7fff001fdacc = 0x0;
    *(uint8_t*)0x7fff001fdacb = 0x0;
    *(uint8_t*)0x7fff001fdaca = 0x0;
    *(uint8_t*)0x7fff001fdac9 = 0x0;
    *(uint64_t*)0x7fff001fdac8 = v29460;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdac7 = 0x81;
    *(uint8_t*)0x7fff001fdac6 = 0xaf;
    *(uint8_t*)0x7fff001fdac5 = 0x6d;
    *(uint8_t*)0x7fff001fdac4 = 0xbf;
    *(uint8_t*)0x7fff001fdac3 = 0x49;
    *(uint8_t*)0x7fff001fdac2 = 0x21;
    *(uint8_t*)0x7fff001fdac1 = 0x46;
    *(uint64_t*)0x7fff001fdac0 = v29520;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fda9f = 0x0;
    *(uint8_t*)0x7fff001fda9e = 0x0;
    *(uint8_t*)0x7fff001fda9d = 0x0;
    *(uint8_t*)0x7fff001fda9c = 0x1;
    *(uint8_t*)0x7fff001fda9b = 0x80;
    *(uint8_t*)0x7fff001fda9a = 0x3;
    *(uint8_t*)0x7fff001fda99 = 0x2c;
    *(uint64_t*)0x7fff001fda98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fda97 = 0x0;
    *(uint8_t*)0x7fff001fda96 = 0x0;
    *(uint8_t*)0x7fff001fda95 = 0x0;
    *(uint8_t*)0x7fff001fda94 = 0x1;
    *(uint8_t*)0x7fff001fda93 = 0x80;
    *(uint8_t*)0x7fff001fda92 = 0x3;
    *(uint8_t*)0x7fff001fda91 = 0x2b;
    *(uint64_t*)0x7fff001fda90 = v29818;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fda8f = 0x0;
    *(uint8_t*)0x7fff001fda8e = 0x0;
    *(uint8_t*)0x7fff001fda8d = 0x0;
    *(uint8_t*)0x7fff001fda8c = 0x0;
    *(uint8_t*)0x7fff001fda8b = 0x0;
    *(uint8_t*)0x7fff001fda8a = 0x0;
    *(uint8_t*)0x7fff001fda89 = 0x0;
    *(uint64_t*)0x7fff001fda88 = v29803;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fda87 = t584;
    *(uint8_t*)0x7fff001fda86 = t585;
    *(uint8_t*)0x7fff001fda85 = t586;
    *(uint8_t*)0x7fff001fda84 = t587;
    *(uint8_t*)0x7fff001fda83 = t588;
    *(uint8_t*)0x7fff001fda82 = t589;
    *(uint8_t*)0x7fff001fda81 = t590;
    *(uint64_t*)0x7fff001fda80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fda7f = 0x0;
    *(uint8_t*)0x7fff001fda7e = 0x0;
    *(uint8_t*)0x7fff001fda7d = 0x0;
    *(uint8_t*)0x7fff001fda7c = 0x1;
    *(uint8_t*)0x7fff001fda7b = 0x80;
    *(uint8_t*)0x7fff001fda7a = 0x18;
    *(uint8_t*)0x7fff001fda79 = 0x5f;
    *(uint64_t*)0x7fff001fda78 = v29834;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fda77 = 0x3d;
    *(uint8_t*)0x7fff001fda76 = 0xba;
    *(uint8_t*)0x7fff001fda75 = 0xe1;
    *(uint8_t*)0x7fff001fda74 = 0x58;
    *(uint8_t*)0x7fff001fda73 = 0x2e;
    *(uint8_t*)0x7fff001fda72 = 0x83;
    *(uint8_t*)0x7fff001fda71 = 0x6;
    *(uint64_t*)0x7fff001fda70 = v29682;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fda6f = 0x0;
    *(uint8_t*)0x7fff001fda6e = 0x0;
    *(uint8_t*)0x7fff001fda6d = 0x0;
    *(uint8_t*)0x7fff001fda6c = 0x0;
    *(uint8_t*)0x7fff001fda6b = 0x0;
    *(uint8_t*)0x7fff001fda6a = 0x0;
    *(uint8_t*)0x7fff001fda69 = 0x0;
    *(uint64_t*)0x7fff001fda68 = v29728;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fda67 = 0x81;
    *(uint8_t*)0x7fff001fda66 = 0xaf;
    *(uint8_t*)0x7fff001fda65 = 0x6d;
    *(uint8_t*)0x7fff001fda64 = 0xbf;
    *(uint8_t*)0x7fff001fda63 = 0x49;
    *(uint8_t*)0x7fff001fda62 = 0x21;
    *(uint8_t*)0x7fff001fda61 = 0x46;
    *(uint64_t*)0x7fff001fda60 = v29788;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fda3f = 0x0;
    *(uint8_t*)0x7fff001fda3e = 0x0;
    *(uint8_t*)0x7fff001fda3d = 0x0;
    *(uint8_t*)0x7fff001fda3c = 0x1;
    *(uint8_t*)0x7fff001fda3b = 0x80;
    *(uint8_t*)0x7fff001fda3a = 0x3;
    *(uint8_t*)0x7fff001fda39 = 0x2c;
    *(uint64_t*)0x7fff001fda38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fda37 = 0x0;
    *(uint8_t*)0x7fff001fda36 = 0x0;
    *(uint8_t*)0x7fff001fda35 = 0x0;
    *(uint8_t*)0x7fff001fda34 = 0x1;
    *(uint8_t*)0x7fff001fda33 = 0x80;
    *(uint8_t*)0x7fff001fda32 = 0x3;
    *(uint8_t*)0x7fff001fda31 = 0x2b;
    *(uint64_t*)0x7fff001fda30 = v30086;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fda2f = 0x0;
    *(uint8_t*)0x7fff001fda2e = 0x0;
    *(uint8_t*)0x7fff001fda2d = 0x0;
    *(uint8_t*)0x7fff001fda2c = 0x0;
    *(uint8_t*)0x7fff001fda2b = 0x0;
    *(uint8_t*)0x7fff001fda2a = 0x0;
    *(uint8_t*)0x7fff001fda29 = 0x0;
    *(uint64_t*)0x7fff001fda28 = v30071;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fda27 = t584;
    *(uint8_t*)0x7fff001fda26 = t585;
    *(uint8_t*)0x7fff001fda25 = t586;
    *(uint8_t*)0x7fff001fda24 = t587;
    *(uint8_t*)0x7fff001fda23 = t588;
    *(uint8_t*)0x7fff001fda22 = t589;
    *(uint8_t*)0x7fff001fda21 = t590;
    *(uint64_t*)0x7fff001fda20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fda1f = 0x0;
    *(uint8_t*)0x7fff001fda1e = 0x0;
    *(uint8_t*)0x7fff001fda1d = 0x0;
    *(uint8_t*)0x7fff001fda1c = 0x1;
    *(uint8_t*)0x7fff001fda1b = 0x80;
    *(uint8_t*)0x7fff001fda1a = 0x18;
    *(uint8_t*)0x7fff001fda19 = 0x5f;
    *(uint64_t*)0x7fff001fda18 = v30102;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fda17 = 0x3d;
    *(uint8_t*)0x7fff001fda16 = 0xba;
    *(uint8_t*)0x7fff001fda15 = 0xe1;
    *(uint8_t*)0x7fff001fda14 = 0x58;
    *(uint8_t*)0x7fff001fda13 = 0x2e;
    *(uint8_t*)0x7fff001fda12 = 0x83;
    *(uint8_t*)0x7fff001fda11 = 0x6;
    *(uint64_t*)0x7fff001fda10 = v29950;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fda0f = 0x0;
    *(uint8_t*)0x7fff001fda0e = 0x0;
    *(uint8_t*)0x7fff001fda0d = 0x0;
    *(uint8_t*)0x7fff001fda0c = 0x0;
    *(uint8_t*)0x7fff001fda0b = 0x0;
    *(uint8_t*)0x7fff001fda0a = 0x0;
    *(uint8_t*)0x7fff001fda09 = 0x0;
    *(uint64_t*)0x7fff001fda08 = v29996;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fda07 = 0x81;
    *(uint8_t*)0x7fff001fda06 = 0xaf;
    *(uint8_t*)0x7fff001fda05 = 0x6d;
    *(uint8_t*)0x7fff001fda04 = 0xbf;
    *(uint8_t*)0x7fff001fda03 = 0x49;
    *(uint8_t*)0x7fff001fda02 = 0x21;
    *(uint8_t*)0x7fff001fda01 = 0x46;
    *(uint64_t*)0x7fff001fda00 = v30056;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd9df = 0x0;
    *(uint8_t*)0x7fff001fd9de = 0x0;
    *(uint8_t*)0x7fff001fd9dd = 0x0;
    *(uint8_t*)0x7fff001fd9dc = 0x1;
    *(uint8_t*)0x7fff001fd9db = 0x80;
    *(uint8_t*)0x7fff001fd9da = 0x3;
    *(uint8_t*)0x7fff001fd9d9 = 0x2c;
    *(uint64_t*)0x7fff001fd9d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd9d7 = 0x0;
    *(uint8_t*)0x7fff001fd9d6 = 0x0;
    *(uint8_t*)0x7fff001fd9d5 = 0x0;
    *(uint8_t*)0x7fff001fd9d4 = 0x1;
    *(uint8_t*)0x7fff001fd9d3 = 0x80;
    *(uint8_t*)0x7fff001fd9d2 = 0x3;
    *(uint8_t*)0x7fff001fd9d1 = 0x2b;
    *(uint64_t*)0x7fff001fd9d0 = v30354;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd9cf = 0x0;
    *(uint8_t*)0x7fff001fd9ce = 0x0;
    *(uint8_t*)0x7fff001fd9cd = 0x0;
    *(uint8_t*)0x7fff001fd9cc = 0x0;
    *(uint8_t*)0x7fff001fd9cb = 0x0;
    *(uint8_t*)0x7fff001fd9ca = 0x0;
    *(uint8_t*)0x7fff001fd9c9 = 0x0;
    *(uint64_t*)0x7fff001fd9c8 = v30339;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd9c7 = t584;
    *(uint8_t*)0x7fff001fd9c6 = t585;
    *(uint8_t*)0x7fff001fd9c5 = t586;
    *(uint8_t*)0x7fff001fd9c4 = t587;
    *(uint8_t*)0x7fff001fd9c3 = t588;
    *(uint8_t*)0x7fff001fd9c2 = t589;
    *(uint8_t*)0x7fff001fd9c1 = t590;
    *(uint64_t*)0x7fff001fd9c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd9bf = 0x0;
    *(uint8_t*)0x7fff001fd9be = 0x0;
    *(uint8_t*)0x7fff001fd9bd = 0x0;
    *(uint8_t*)0x7fff001fd9bc = 0x1;
    *(uint8_t*)0x7fff001fd9bb = 0x80;
    *(uint8_t*)0x7fff001fd9ba = 0x18;
    *(uint8_t*)0x7fff001fd9b9 = 0x5f;
    *(uint64_t*)0x7fff001fd9b8 = v30370;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd9b7 = 0x3d;
    *(uint8_t*)0x7fff001fd9b6 = 0xba;
    *(uint8_t*)0x7fff001fd9b5 = 0xe1;
    *(uint8_t*)0x7fff001fd9b4 = 0x58;
    *(uint8_t*)0x7fff001fd9b3 = 0x2e;
    *(uint8_t*)0x7fff001fd9b2 = 0x83;
    *(uint8_t*)0x7fff001fd9b1 = 0x6;
    *(uint64_t*)0x7fff001fd9b0 = v30218;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd9af = 0x0;
    *(uint8_t*)0x7fff001fd9ae = 0x0;
    *(uint8_t*)0x7fff001fd9ad = 0x0;
    *(uint8_t*)0x7fff001fd9ac = 0x0;
    *(uint8_t*)0x7fff001fd9ab = 0x0;
    *(uint8_t*)0x7fff001fd9aa = 0x0;
    *(uint8_t*)0x7fff001fd9a9 = 0x0;
    *(uint64_t*)0x7fff001fd9a8 = v30264;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd9a7 = 0x81;
    *(uint8_t*)0x7fff001fd9a6 = 0xaf;
    *(uint8_t*)0x7fff001fd9a5 = 0x6d;
    *(uint8_t*)0x7fff001fd9a4 = 0xbf;
    *(uint8_t*)0x7fff001fd9a3 = 0x49;
    *(uint8_t*)0x7fff001fd9a2 = 0x21;
    *(uint8_t*)0x7fff001fd9a1 = 0x46;
    *(uint64_t*)0x7fff001fd9a0 = v30324;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd97f = 0x0;
    *(uint8_t*)0x7fff001fd97e = 0x0;
    *(uint8_t*)0x7fff001fd97d = 0x0;
    *(uint8_t*)0x7fff001fd97c = 0x1;
    *(uint8_t*)0x7fff001fd97b = 0x80;
    *(uint8_t*)0x7fff001fd97a = 0x3;
    *(uint8_t*)0x7fff001fd979 = 0x2c;
    *(uint64_t*)0x7fff001fd978 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd977 = 0x0;
    *(uint8_t*)0x7fff001fd976 = 0x0;
    *(uint8_t*)0x7fff001fd975 = 0x0;
    *(uint8_t*)0x7fff001fd974 = 0x1;
    *(uint8_t*)0x7fff001fd973 = 0x80;
    *(uint8_t*)0x7fff001fd972 = 0x3;
    *(uint8_t*)0x7fff001fd971 = 0x2b;
    *(uint64_t*)0x7fff001fd970 = v30622;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd96f = 0x0;
    *(uint8_t*)0x7fff001fd96e = 0x0;
    *(uint8_t*)0x7fff001fd96d = 0x0;
    *(uint8_t*)0x7fff001fd96c = 0x0;
    *(uint8_t*)0x7fff001fd96b = 0x0;
    *(uint8_t*)0x7fff001fd96a = 0x0;
    *(uint8_t*)0x7fff001fd969 = 0x0;
    *(uint64_t*)0x7fff001fd968 = v30607;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd967 = t584;
    *(uint8_t*)0x7fff001fd966 = t585;
    *(uint8_t*)0x7fff001fd965 = t586;
    *(uint8_t*)0x7fff001fd964 = t587;
    *(uint8_t*)0x7fff001fd963 = t588;
    *(uint8_t*)0x7fff001fd962 = t589;
    *(uint8_t*)0x7fff001fd961 = t590;
    *(uint64_t*)0x7fff001fd960 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd95f = 0x0;
    *(uint8_t*)0x7fff001fd95e = 0x0;
    *(uint8_t*)0x7fff001fd95d = 0x0;
    *(uint8_t*)0x7fff001fd95c = 0x1;
    *(uint8_t*)0x7fff001fd95b = 0x80;
    *(uint8_t*)0x7fff001fd95a = 0x18;
    *(uint8_t*)0x7fff001fd959 = 0x5f;
    *(uint64_t*)0x7fff001fd958 = v30638;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd957 = 0x3d;
    *(uint8_t*)0x7fff001fd956 = 0xba;
    *(uint8_t*)0x7fff001fd955 = 0xe1;
    *(uint8_t*)0x7fff001fd954 = 0x58;
    *(uint8_t*)0x7fff001fd953 = 0x2e;
    *(uint8_t*)0x7fff001fd952 = 0x83;
    *(uint8_t*)0x7fff001fd951 = 0x6;
    *(uint64_t*)0x7fff001fd950 = v30486;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd94f = 0x0;
    *(uint8_t*)0x7fff001fd94e = 0x0;
    *(uint8_t*)0x7fff001fd94d = 0x0;
    *(uint8_t*)0x7fff001fd94c = 0x0;
    *(uint8_t*)0x7fff001fd94b = 0x0;
    *(uint8_t*)0x7fff001fd94a = 0x0;
    *(uint8_t*)0x7fff001fd949 = 0x0;
    *(uint64_t*)0x7fff001fd948 = v30532;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd947 = 0x81;
    *(uint8_t*)0x7fff001fd946 = 0xaf;
    *(uint8_t*)0x7fff001fd945 = 0x6d;
    *(uint8_t*)0x7fff001fd944 = 0xbf;
    *(uint8_t*)0x7fff001fd943 = 0x49;
    *(uint8_t*)0x7fff001fd942 = 0x21;
    *(uint8_t*)0x7fff001fd941 = 0x46;
    *(uint64_t*)0x7fff001fd940 = v30592;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd91f = 0x0;
    *(uint8_t*)0x7fff001fd91e = 0x0;
    *(uint8_t*)0x7fff001fd91d = 0x0;
    *(uint8_t*)0x7fff001fd91c = 0x1;
    *(uint8_t*)0x7fff001fd91b = 0x80;
    *(uint8_t*)0x7fff001fd91a = 0x3;
    *(uint8_t*)0x7fff001fd919 = 0x2c;
    *(uint64_t*)0x7fff001fd918 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd917 = 0x0;
    *(uint8_t*)0x7fff001fd916 = 0x0;
    *(uint8_t*)0x7fff001fd915 = 0x0;
    *(uint8_t*)0x7fff001fd914 = 0x1;
    *(uint8_t*)0x7fff001fd913 = 0x80;
    *(uint8_t*)0x7fff001fd912 = 0x3;
    *(uint8_t*)0x7fff001fd911 = 0x2b;
    *(uint64_t*)0x7fff001fd910 = v30890;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd90f = 0x0;
    *(uint8_t*)0x7fff001fd90e = 0x0;
    *(uint8_t*)0x7fff001fd90d = 0x0;
    *(uint8_t*)0x7fff001fd90c = 0x0;
    *(uint8_t*)0x7fff001fd90b = 0x0;
    *(uint8_t*)0x7fff001fd90a = 0x0;
    *(uint8_t*)0x7fff001fd909 = 0x0;
    *(uint64_t*)0x7fff001fd908 = v30875;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd907 = t584;
    *(uint8_t*)0x7fff001fd906 = t585;
    *(uint8_t*)0x7fff001fd905 = t586;
    *(uint8_t*)0x7fff001fd904 = t587;
    *(uint8_t*)0x7fff001fd903 = t588;
    *(uint8_t*)0x7fff001fd902 = t589;
    *(uint8_t*)0x7fff001fd901 = t590;
    *(uint64_t*)0x7fff001fd900 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd8ff = 0x0;
    *(uint8_t*)0x7fff001fd8fe = 0x0;
    *(uint8_t*)0x7fff001fd8fd = 0x0;
    *(uint8_t*)0x7fff001fd8fc = 0x1;
    *(uint8_t*)0x7fff001fd8fb = 0x80;
    *(uint8_t*)0x7fff001fd8fa = 0x18;
    *(uint8_t*)0x7fff001fd8f9 = 0x5f;
    *(uint64_t*)0x7fff001fd8f8 = v30906;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd8f7 = 0x3d;
    *(uint8_t*)0x7fff001fd8f6 = 0xba;
    *(uint8_t*)0x7fff001fd8f5 = 0xe1;
    *(uint8_t*)0x7fff001fd8f4 = 0x58;
    *(uint8_t*)0x7fff001fd8f3 = 0x2e;
    *(uint8_t*)0x7fff001fd8f2 = 0x83;
    *(uint8_t*)0x7fff001fd8f1 = 0x6;
    *(uint64_t*)0x7fff001fd8f0 = v30754;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd8ef = 0x0;
    *(uint8_t*)0x7fff001fd8ee = 0x0;
    *(uint8_t*)0x7fff001fd8ed = 0x0;
    *(uint8_t*)0x7fff001fd8ec = 0x0;
    *(uint8_t*)0x7fff001fd8eb = 0x0;
    *(uint8_t*)0x7fff001fd8ea = 0x0;
    *(uint8_t*)0x7fff001fd8e9 = 0x0;
    *(uint64_t*)0x7fff001fd8e8 = v30800;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd8e7 = 0x81;
    *(uint8_t*)0x7fff001fd8e6 = 0xaf;
    *(uint8_t*)0x7fff001fd8e5 = 0x6d;
    *(uint8_t*)0x7fff001fd8e4 = 0xbf;
    *(uint8_t*)0x7fff001fd8e3 = 0x49;
    *(uint8_t*)0x7fff001fd8e2 = 0x21;
    *(uint8_t*)0x7fff001fd8e1 = 0x46;
    *(uint64_t*)0x7fff001fd8e0 = v30860;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd8bf = 0x0;
    *(uint8_t*)0x7fff001fd8be = 0x0;
    *(uint8_t*)0x7fff001fd8bd = 0x0;
    *(uint8_t*)0x7fff001fd8bc = 0x1;
    *(uint8_t*)0x7fff001fd8bb = 0x80;
    *(uint8_t*)0x7fff001fd8ba = 0x3;
    *(uint8_t*)0x7fff001fd8b9 = 0x2c;
    *(uint64_t*)0x7fff001fd8b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd8b7 = 0x0;
    *(uint8_t*)0x7fff001fd8b6 = 0x0;
    *(uint8_t*)0x7fff001fd8b5 = 0x0;
    *(uint8_t*)0x7fff001fd8b4 = 0x1;
    *(uint8_t*)0x7fff001fd8b3 = 0x80;
    *(uint8_t*)0x7fff001fd8b2 = 0x3;
    *(uint8_t*)0x7fff001fd8b1 = 0x2b;
    *(uint64_t*)0x7fff001fd8b0 = v31158;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd8af = 0x0;
    *(uint8_t*)0x7fff001fd8ae = 0x0;
    *(uint8_t*)0x7fff001fd8ad = 0x0;
    *(uint8_t*)0x7fff001fd8ac = 0x0;
    *(uint8_t*)0x7fff001fd8ab = 0x0;
    *(uint8_t*)0x7fff001fd8aa = 0x0;
    *(uint8_t*)0x7fff001fd8a9 = 0x0;
    *(uint64_t*)0x7fff001fd8a8 = v31143;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd8a7 = t584;
    *(uint8_t*)0x7fff001fd8a6 = t585;
    *(uint8_t*)0x7fff001fd8a5 = t586;
    *(uint8_t*)0x7fff001fd8a4 = t587;
    *(uint8_t*)0x7fff001fd8a3 = t588;
    *(uint8_t*)0x7fff001fd8a2 = t589;
    *(uint8_t*)0x7fff001fd8a1 = t590;
    *(uint64_t*)0x7fff001fd8a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd89f = 0x0;
    *(uint8_t*)0x7fff001fd89e = 0x0;
    *(uint8_t*)0x7fff001fd89d = 0x0;
    *(uint8_t*)0x7fff001fd89c = 0x1;
    *(uint8_t*)0x7fff001fd89b = 0x80;
    *(uint8_t*)0x7fff001fd89a = 0x18;
    *(uint8_t*)0x7fff001fd899 = 0x5f;
    *(uint64_t*)0x7fff001fd898 = v31174;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd897 = 0x3d;
    *(uint8_t*)0x7fff001fd896 = 0xba;
    *(uint8_t*)0x7fff001fd895 = 0xe1;
    *(uint8_t*)0x7fff001fd894 = 0x58;
    *(uint8_t*)0x7fff001fd893 = 0x2e;
    *(uint8_t*)0x7fff001fd892 = 0x83;
    *(uint8_t*)0x7fff001fd891 = 0x6;
    *(uint64_t*)0x7fff001fd890 = v31022;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd88f = 0x0;
    *(uint8_t*)0x7fff001fd88e = 0x0;
    *(uint8_t*)0x7fff001fd88d = 0x0;
    *(uint8_t*)0x7fff001fd88c = 0x0;
    *(uint8_t*)0x7fff001fd88b = 0x0;
    *(uint8_t*)0x7fff001fd88a = 0x0;
    *(uint8_t*)0x7fff001fd889 = 0x0;
    *(uint64_t*)0x7fff001fd888 = v31068;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd887 = 0x81;
    *(uint8_t*)0x7fff001fd886 = 0xaf;
    *(uint8_t*)0x7fff001fd885 = 0x6d;
    *(uint8_t*)0x7fff001fd884 = 0xbf;
    *(uint8_t*)0x7fff001fd883 = 0x49;
    *(uint8_t*)0x7fff001fd882 = 0x21;
    *(uint8_t*)0x7fff001fd881 = 0x46;
    *(uint64_t*)0x7fff001fd880 = v31128;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd85f = 0x0;
    *(uint8_t*)0x7fff001fd85e = 0x0;
    *(uint8_t*)0x7fff001fd85d = 0x0;
    *(uint8_t*)0x7fff001fd85c = 0x1;
    *(uint8_t*)0x7fff001fd85b = 0x80;
    *(uint8_t*)0x7fff001fd85a = 0x3;
    *(uint8_t*)0x7fff001fd859 = 0x2c;
    *(uint64_t*)0x7fff001fd858 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd857 = 0x0;
    *(uint8_t*)0x7fff001fd856 = 0x0;
    *(uint8_t*)0x7fff001fd855 = 0x0;
    *(uint8_t*)0x7fff001fd854 = 0x1;
    *(uint8_t*)0x7fff001fd853 = 0x80;
    *(uint8_t*)0x7fff001fd852 = 0x3;
    *(uint8_t*)0x7fff001fd851 = 0x2b;
    *(uint64_t*)0x7fff001fd850 = v31426;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd84f = 0x0;
    *(uint8_t*)0x7fff001fd84e = 0x0;
    *(uint8_t*)0x7fff001fd84d = 0x0;
    *(uint8_t*)0x7fff001fd84c = 0x0;
    *(uint8_t*)0x7fff001fd84b = 0x0;
    *(uint8_t*)0x7fff001fd84a = 0x0;
    *(uint8_t*)0x7fff001fd849 = 0x0;
    *(uint64_t*)0x7fff001fd848 = v31411;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd847 = t584;
    *(uint8_t*)0x7fff001fd846 = t585;
    *(uint8_t*)0x7fff001fd845 = t586;
    *(uint8_t*)0x7fff001fd844 = t587;
    *(uint8_t*)0x7fff001fd843 = t588;
    *(uint8_t*)0x7fff001fd842 = t589;
    *(uint8_t*)0x7fff001fd841 = t590;
    *(uint64_t*)0x7fff001fd840 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd83f = 0x0;
    *(uint8_t*)0x7fff001fd83e = 0x0;
    *(uint8_t*)0x7fff001fd83d = 0x0;
    *(uint8_t*)0x7fff001fd83c = 0x1;
    *(uint8_t*)0x7fff001fd83b = 0x80;
    *(uint8_t*)0x7fff001fd83a = 0x18;
    *(uint8_t*)0x7fff001fd839 = 0x5f;
    *(uint64_t*)0x7fff001fd838 = v31442;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd837 = 0x3d;
    *(uint8_t*)0x7fff001fd836 = 0xba;
    *(uint8_t*)0x7fff001fd835 = 0xe1;
    *(uint8_t*)0x7fff001fd834 = 0x58;
    *(uint8_t*)0x7fff001fd833 = 0x2e;
    *(uint8_t*)0x7fff001fd832 = 0x83;
    *(uint8_t*)0x7fff001fd831 = 0x6;
    *(uint64_t*)0x7fff001fd830 = v31290;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd82f = 0x0;
    *(uint8_t*)0x7fff001fd82e = 0x0;
    *(uint8_t*)0x7fff001fd82d = 0x0;
    *(uint8_t*)0x7fff001fd82c = 0x0;
    *(uint8_t*)0x7fff001fd82b = 0x0;
    *(uint8_t*)0x7fff001fd82a = 0x0;
    *(uint8_t*)0x7fff001fd829 = 0x0;
    *(uint64_t*)0x7fff001fd828 = v31336;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd827 = 0x81;
    *(uint8_t*)0x7fff001fd826 = 0xaf;
    *(uint8_t*)0x7fff001fd825 = 0x6d;
    *(uint8_t*)0x7fff001fd824 = 0xbf;
    *(uint8_t*)0x7fff001fd823 = 0x49;
    *(uint8_t*)0x7fff001fd822 = 0x21;
    *(uint8_t*)0x7fff001fd821 = 0x46;
    *(uint64_t*)0x7fff001fd820 = v31396;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd7ff = 0x0;
    *(uint8_t*)0x7fff001fd7fe = 0x0;
    *(uint8_t*)0x7fff001fd7fd = 0x0;
    *(uint8_t*)0x7fff001fd7fc = 0x1;
    *(uint8_t*)0x7fff001fd7fb = 0x80;
    *(uint8_t*)0x7fff001fd7fa = 0x3;
    *(uint8_t*)0x7fff001fd7f9 = 0x2c;
    *(uint64_t*)0x7fff001fd7f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd7f7 = 0x0;
    *(uint8_t*)0x7fff001fd7f6 = 0x0;
    *(uint8_t*)0x7fff001fd7f5 = 0x0;
    *(uint8_t*)0x7fff001fd7f4 = 0x1;
    *(uint8_t*)0x7fff001fd7f3 = 0x80;
    *(uint8_t*)0x7fff001fd7f2 = 0x3;
    *(uint8_t*)0x7fff001fd7f1 = 0x2b;
    *(uint64_t*)0x7fff001fd7f0 = v31694;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd7ef = 0x0;
    *(uint8_t*)0x7fff001fd7ee = 0x0;
    *(uint8_t*)0x7fff001fd7ed = 0x0;
    *(uint8_t*)0x7fff001fd7ec = 0x0;
    *(uint8_t*)0x7fff001fd7eb = 0x0;
    *(uint8_t*)0x7fff001fd7ea = 0x0;
    *(uint8_t*)0x7fff001fd7e9 = 0x0;
    *(uint64_t*)0x7fff001fd7e8 = v31679;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd7e7 = t584;
    *(uint8_t*)0x7fff001fd7e6 = t585;
    *(uint8_t*)0x7fff001fd7e5 = t586;
    *(uint8_t*)0x7fff001fd7e4 = t587;
    *(uint8_t*)0x7fff001fd7e3 = t588;
    *(uint8_t*)0x7fff001fd7e2 = t589;
    *(uint8_t*)0x7fff001fd7e1 = t590;
    *(uint64_t*)0x7fff001fd7e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd7df = 0x0;
    *(uint8_t*)0x7fff001fd7de = 0x0;
    *(uint8_t*)0x7fff001fd7dd = 0x0;
    *(uint8_t*)0x7fff001fd7dc = 0x1;
    *(uint8_t*)0x7fff001fd7db = 0x80;
    *(uint8_t*)0x7fff001fd7da = 0x18;
    *(uint8_t*)0x7fff001fd7d9 = 0x5f;
    *(uint64_t*)0x7fff001fd7d8 = v31710;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd7d7 = 0x3d;
    *(uint8_t*)0x7fff001fd7d6 = 0xba;
    *(uint8_t*)0x7fff001fd7d5 = 0xe1;
    *(uint8_t*)0x7fff001fd7d4 = 0x58;
    *(uint8_t*)0x7fff001fd7d3 = 0x2e;
    *(uint8_t*)0x7fff001fd7d2 = 0x83;
    *(uint8_t*)0x7fff001fd7d1 = 0x6;
    *(uint64_t*)0x7fff001fd7d0 = v31558;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd7cf = 0x0;
    *(uint8_t*)0x7fff001fd7ce = 0x0;
    *(uint8_t*)0x7fff001fd7cd = 0x0;
    *(uint8_t*)0x7fff001fd7cc = 0x0;
    *(uint8_t*)0x7fff001fd7cb = 0x0;
    *(uint8_t*)0x7fff001fd7ca = 0x0;
    *(uint8_t*)0x7fff001fd7c9 = 0x0;
    *(uint64_t*)0x7fff001fd7c8 = v31604;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd7c7 = 0x81;
    *(uint8_t*)0x7fff001fd7c6 = 0xaf;
    *(uint8_t*)0x7fff001fd7c5 = 0x6d;
    *(uint8_t*)0x7fff001fd7c4 = 0xbf;
    *(uint8_t*)0x7fff001fd7c3 = 0x49;
    *(uint8_t*)0x7fff001fd7c2 = 0x21;
    *(uint8_t*)0x7fff001fd7c1 = 0x46;
    *(uint64_t*)0x7fff001fd7c0 = v31664;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd79f = 0x0;
    *(uint8_t*)0x7fff001fd79e = 0x0;
    *(uint8_t*)0x7fff001fd79d = 0x0;
    *(uint8_t*)0x7fff001fd79c = 0x1;
    *(uint8_t*)0x7fff001fd79b = 0x80;
    *(uint8_t*)0x7fff001fd79a = 0x3;
    *(uint8_t*)0x7fff001fd799 = 0x2c;
    *(uint64_t*)0x7fff001fd798 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd797 = 0x0;
    *(uint8_t*)0x7fff001fd796 = 0x0;
    *(uint8_t*)0x7fff001fd795 = 0x0;
    *(uint8_t*)0x7fff001fd794 = 0x1;
    *(uint8_t*)0x7fff001fd793 = 0x80;
    *(uint8_t*)0x7fff001fd792 = 0x3;
    *(uint8_t*)0x7fff001fd791 = 0x2b;
    *(uint64_t*)0x7fff001fd790 = v31962;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd78f = 0x0;
    *(uint8_t*)0x7fff001fd78e = 0x0;
    *(uint8_t*)0x7fff001fd78d = 0x0;
    *(uint8_t*)0x7fff001fd78c = 0x0;
    *(uint8_t*)0x7fff001fd78b = 0x0;
    *(uint8_t*)0x7fff001fd78a = 0x0;
    *(uint8_t*)0x7fff001fd789 = 0x0;
    *(uint64_t*)0x7fff001fd788 = v31947;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd787 = t584;
    *(uint8_t*)0x7fff001fd786 = t585;
    *(uint8_t*)0x7fff001fd785 = t586;
    *(uint8_t*)0x7fff001fd784 = t587;
    *(uint8_t*)0x7fff001fd783 = t588;
    *(uint8_t*)0x7fff001fd782 = t589;
    *(uint8_t*)0x7fff001fd781 = t590;
    *(uint64_t*)0x7fff001fd780 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd77f = 0x0;
    *(uint8_t*)0x7fff001fd77e = 0x0;
    *(uint8_t*)0x7fff001fd77d = 0x0;
    *(uint8_t*)0x7fff001fd77c = 0x1;
    *(uint8_t*)0x7fff001fd77b = 0x80;
    *(uint8_t*)0x7fff001fd77a = 0x18;
    *(uint8_t*)0x7fff001fd779 = 0x5f;
    *(uint64_t*)0x7fff001fd778 = v31978;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd777 = 0x3d;
    *(uint8_t*)0x7fff001fd776 = 0xba;
    *(uint8_t*)0x7fff001fd775 = 0xe1;
    *(uint8_t*)0x7fff001fd774 = 0x58;
    *(uint8_t*)0x7fff001fd773 = 0x2e;
    *(uint8_t*)0x7fff001fd772 = 0x83;
    *(uint8_t*)0x7fff001fd771 = 0x6;
    *(uint64_t*)0x7fff001fd770 = v31826;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd76f = 0x0;
    *(uint8_t*)0x7fff001fd76e = 0x0;
    *(uint8_t*)0x7fff001fd76d = 0x0;
    *(uint8_t*)0x7fff001fd76c = 0x0;
    *(uint8_t*)0x7fff001fd76b = 0x0;
    *(uint8_t*)0x7fff001fd76a = 0x0;
    *(uint8_t*)0x7fff001fd769 = 0x0;
    *(uint64_t*)0x7fff001fd768 = v31872;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd767 = 0x81;
    *(uint8_t*)0x7fff001fd766 = 0xaf;
    *(uint8_t*)0x7fff001fd765 = 0x6d;
    *(uint8_t*)0x7fff001fd764 = 0xbf;
    *(uint8_t*)0x7fff001fd763 = 0x49;
    *(uint8_t*)0x7fff001fd762 = 0x21;
    *(uint8_t*)0x7fff001fd761 = 0x46;
    *(uint64_t*)0x7fff001fd760 = v31932;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd73f = 0x0;
    *(uint8_t*)0x7fff001fd73e = 0x0;
    *(uint8_t*)0x7fff001fd73d = 0x0;
    *(uint8_t*)0x7fff001fd73c = 0x1;
    *(uint8_t*)0x7fff001fd73b = 0x80;
    *(uint8_t*)0x7fff001fd73a = 0x3;
    *(uint8_t*)0x7fff001fd739 = 0x2c;
    *(uint64_t*)0x7fff001fd738 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd737 = 0x0;
    *(uint8_t*)0x7fff001fd736 = 0x0;
    *(uint8_t*)0x7fff001fd735 = 0x0;
    *(uint8_t*)0x7fff001fd734 = 0x1;
    *(uint8_t*)0x7fff001fd733 = 0x80;
    *(uint8_t*)0x7fff001fd732 = 0x3;
    *(uint8_t*)0x7fff001fd731 = 0x2b;
    *(uint64_t*)0x7fff001fd730 = v32230;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd72f = 0x0;
    *(uint8_t*)0x7fff001fd72e = 0x0;
    *(uint8_t*)0x7fff001fd72d = 0x0;
    *(uint8_t*)0x7fff001fd72c = 0x0;
    *(uint8_t*)0x7fff001fd72b = 0x0;
    *(uint8_t*)0x7fff001fd72a = 0x0;
    *(uint8_t*)0x7fff001fd729 = 0x0;
    *(uint64_t*)0x7fff001fd728 = v32215;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd727 = t584;
    *(uint8_t*)0x7fff001fd726 = t585;
    *(uint8_t*)0x7fff001fd725 = t586;
    *(uint8_t*)0x7fff001fd724 = t587;
    *(uint8_t*)0x7fff001fd723 = t588;
    *(uint8_t*)0x7fff001fd722 = t589;
    *(uint8_t*)0x7fff001fd721 = t590;
    *(uint64_t*)0x7fff001fd720 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd71f = 0x0;
    *(uint8_t*)0x7fff001fd71e = 0x0;
    *(uint8_t*)0x7fff001fd71d = 0x0;
    *(uint8_t*)0x7fff001fd71c = 0x1;
    *(uint8_t*)0x7fff001fd71b = 0x80;
    *(uint8_t*)0x7fff001fd71a = 0x18;
    *(uint8_t*)0x7fff001fd719 = 0x5f;
    *(uint64_t*)0x7fff001fd718 = v32246;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd717 = 0x3d;
    *(uint8_t*)0x7fff001fd716 = 0xba;
    *(uint8_t*)0x7fff001fd715 = 0xe1;
    *(uint8_t*)0x7fff001fd714 = 0x58;
    *(uint8_t*)0x7fff001fd713 = 0x2e;
    *(uint8_t*)0x7fff001fd712 = 0x83;
    *(uint8_t*)0x7fff001fd711 = 0x6;
    *(uint64_t*)0x7fff001fd710 = v32094;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd70f = 0x0;
    *(uint8_t*)0x7fff001fd70e = 0x0;
    *(uint8_t*)0x7fff001fd70d = 0x0;
    *(uint8_t*)0x7fff001fd70c = 0x0;
    *(uint8_t*)0x7fff001fd70b = 0x0;
    *(uint8_t*)0x7fff001fd70a = 0x0;
    *(uint8_t*)0x7fff001fd709 = 0x0;
    *(uint64_t*)0x7fff001fd708 = v32140;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd707 = 0x81;
    *(uint8_t*)0x7fff001fd706 = 0xaf;
    *(uint8_t*)0x7fff001fd705 = 0x6d;
    *(uint8_t*)0x7fff001fd704 = 0xbf;
    *(uint8_t*)0x7fff001fd703 = 0x49;
    *(uint8_t*)0x7fff001fd702 = 0x21;
    *(uint8_t*)0x7fff001fd701 = 0x46;
    *(uint64_t*)0x7fff001fd700 = v32200;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd6df = 0x0;
    *(uint8_t*)0x7fff001fd6de = 0x0;
    *(uint8_t*)0x7fff001fd6dd = 0x0;
    *(uint8_t*)0x7fff001fd6dc = 0x1;
    *(uint8_t*)0x7fff001fd6db = 0x80;
    *(uint8_t*)0x7fff001fd6da = 0x3;
    *(uint8_t*)0x7fff001fd6d9 = 0x2c;
    *(uint64_t*)0x7fff001fd6d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd6d7 = 0x0;
    *(uint8_t*)0x7fff001fd6d6 = 0x0;
    *(uint8_t*)0x7fff001fd6d5 = 0x0;
    *(uint8_t*)0x7fff001fd6d4 = 0x1;
    *(uint8_t*)0x7fff001fd6d3 = 0x80;
    *(uint8_t*)0x7fff001fd6d2 = 0x3;
    *(uint8_t*)0x7fff001fd6d1 = 0x2b;
    *(uint64_t*)0x7fff001fd6d0 = v32498;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd6cf = 0x0;
    *(uint8_t*)0x7fff001fd6ce = 0x0;
    *(uint8_t*)0x7fff001fd6cd = 0x0;
    *(uint8_t*)0x7fff001fd6cc = 0x0;
    *(uint8_t*)0x7fff001fd6cb = 0x0;
    *(uint8_t*)0x7fff001fd6ca = 0x0;
    *(uint8_t*)0x7fff001fd6c9 = 0x0;
    *(uint64_t*)0x7fff001fd6c8 = v32483;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd6c7 = t584;
    *(uint8_t*)0x7fff001fd6c6 = t585;
    *(uint8_t*)0x7fff001fd6c5 = t586;
    *(uint8_t*)0x7fff001fd6c4 = t587;
    *(uint8_t*)0x7fff001fd6c3 = t588;
    *(uint8_t*)0x7fff001fd6c2 = t589;
    *(uint8_t*)0x7fff001fd6c1 = t590;
    *(uint64_t*)0x7fff001fd6c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd6bf = 0x0;
    *(uint8_t*)0x7fff001fd6be = 0x0;
    *(uint8_t*)0x7fff001fd6bd = 0x0;
    *(uint8_t*)0x7fff001fd6bc = 0x1;
    *(uint8_t*)0x7fff001fd6bb = 0x80;
    *(uint8_t*)0x7fff001fd6ba = 0x18;
    *(uint8_t*)0x7fff001fd6b9 = 0x5f;
    *(uint64_t*)0x7fff001fd6b8 = v32514;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd6b7 = 0x3d;
    *(uint8_t*)0x7fff001fd6b6 = 0xba;
    *(uint8_t*)0x7fff001fd6b5 = 0xe1;
    *(uint8_t*)0x7fff001fd6b4 = 0x58;
    *(uint8_t*)0x7fff001fd6b3 = 0x2e;
    *(uint8_t*)0x7fff001fd6b2 = 0x83;
    *(uint8_t*)0x7fff001fd6b1 = 0x6;
    *(uint64_t*)0x7fff001fd6b0 = v32362;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd6af = 0x0;
    *(uint8_t*)0x7fff001fd6ae = 0x0;
    *(uint8_t*)0x7fff001fd6ad = 0x0;
    *(uint8_t*)0x7fff001fd6ac = 0x0;
    *(uint8_t*)0x7fff001fd6ab = 0x0;
    *(uint8_t*)0x7fff001fd6aa = 0x0;
    *(uint8_t*)0x7fff001fd6a9 = 0x0;
    *(uint64_t*)0x7fff001fd6a8 = v32408;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd6a7 = 0x81;
    *(uint8_t*)0x7fff001fd6a6 = 0xaf;
    *(uint8_t*)0x7fff001fd6a5 = 0x6d;
    *(uint8_t*)0x7fff001fd6a4 = 0xbf;
    *(uint8_t*)0x7fff001fd6a3 = 0x49;
    *(uint8_t*)0x7fff001fd6a2 = 0x21;
    *(uint8_t*)0x7fff001fd6a1 = 0x46;
    *(uint64_t*)0x7fff001fd6a0 = v32468;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd67f = 0x0;
    *(uint8_t*)0x7fff001fd67e = 0x0;
    *(uint8_t*)0x7fff001fd67d = 0x0;
    *(uint8_t*)0x7fff001fd67c = 0x1;
    *(uint8_t*)0x7fff001fd67b = 0x80;
    *(uint8_t*)0x7fff001fd67a = 0x3;
    *(uint8_t*)0x7fff001fd679 = 0x2c;
    *(uint64_t*)0x7fff001fd678 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd677 = 0x0;
    *(uint8_t*)0x7fff001fd676 = 0x0;
    *(uint8_t*)0x7fff001fd675 = 0x0;
    *(uint8_t*)0x7fff001fd674 = 0x1;
    *(uint8_t*)0x7fff001fd673 = 0x80;
    *(uint8_t*)0x7fff001fd672 = 0x3;
    *(uint8_t*)0x7fff001fd671 = 0x2b;
    *(uint64_t*)0x7fff001fd670 = v32766;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd66f = 0x0;
    *(uint8_t*)0x7fff001fd66e = 0x0;
    *(uint8_t*)0x7fff001fd66d = 0x0;
    *(uint8_t*)0x7fff001fd66c = 0x0;
    *(uint8_t*)0x7fff001fd66b = 0x0;
    *(uint8_t*)0x7fff001fd66a = 0x0;
    *(uint8_t*)0x7fff001fd669 = 0x0;
    *(uint64_t*)0x7fff001fd668 = v32751;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd667 = t584;
    *(uint8_t*)0x7fff001fd666 = t585;
    *(uint8_t*)0x7fff001fd665 = t586;
    *(uint8_t*)0x7fff001fd664 = t587;
    *(uint8_t*)0x7fff001fd663 = t588;
    *(uint8_t*)0x7fff001fd662 = t589;
    *(uint8_t*)0x7fff001fd661 = t590;
    *(uint64_t*)0x7fff001fd660 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd65f = 0x0;
    *(uint8_t*)0x7fff001fd65e = 0x0;
    *(uint8_t*)0x7fff001fd65d = 0x0;
    *(uint8_t*)0x7fff001fd65c = 0x1;
    *(uint8_t*)0x7fff001fd65b = 0x80;
    *(uint8_t*)0x7fff001fd65a = 0x18;
    *(uint8_t*)0x7fff001fd659 = 0x5f;
    *(uint64_t*)0x7fff001fd658 = v32782;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd657 = 0x3d;
    *(uint8_t*)0x7fff001fd656 = 0xba;
    *(uint8_t*)0x7fff001fd655 = 0xe1;
    *(uint8_t*)0x7fff001fd654 = 0x58;
    *(uint8_t*)0x7fff001fd653 = 0x2e;
    *(uint8_t*)0x7fff001fd652 = 0x83;
    *(uint8_t*)0x7fff001fd651 = 0x6;
    *(uint64_t*)0x7fff001fd650 = v32630;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd64f = 0x0;
    *(uint8_t*)0x7fff001fd64e = 0x0;
    *(uint8_t*)0x7fff001fd64d = 0x0;
    *(uint8_t*)0x7fff001fd64c = 0x0;
    *(uint8_t*)0x7fff001fd64b = 0x0;
    *(uint8_t*)0x7fff001fd64a = 0x0;
    *(uint8_t*)0x7fff001fd649 = 0x0;
    *(uint64_t*)0x7fff001fd648 = v32676;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd647 = 0x81;
    *(uint8_t*)0x7fff001fd646 = 0xaf;
    *(uint8_t*)0x7fff001fd645 = 0x6d;
    *(uint8_t*)0x7fff001fd644 = 0xbf;
    *(uint8_t*)0x7fff001fd643 = 0x49;
    *(uint8_t*)0x7fff001fd642 = 0x21;
    *(uint8_t*)0x7fff001fd641 = 0x46;
    *(uint64_t*)0x7fff001fd640 = v32736;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd61f = 0x0;
    *(uint8_t*)0x7fff001fd61e = 0x0;
    *(uint8_t*)0x7fff001fd61d = 0x0;
    *(uint8_t*)0x7fff001fd61c = 0x1;
    *(uint8_t*)0x7fff001fd61b = 0x80;
    *(uint8_t*)0x7fff001fd61a = 0x3;
    *(uint8_t*)0x7fff001fd619 = 0x2c;
    *(uint64_t*)0x7fff001fd618 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd617 = 0x0;
    *(uint8_t*)0x7fff001fd616 = 0x0;
    *(uint8_t*)0x7fff001fd615 = 0x0;
    *(uint8_t*)0x7fff001fd614 = 0x1;
    *(uint8_t*)0x7fff001fd613 = 0x80;
    *(uint8_t*)0x7fff001fd612 = 0x3;
    *(uint8_t*)0x7fff001fd611 = 0x2b;
    *(uint64_t*)0x7fff001fd610 = v33034;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd60f = 0x0;
    *(uint8_t*)0x7fff001fd60e = 0x0;
    *(uint8_t*)0x7fff001fd60d = 0x0;
    *(uint8_t*)0x7fff001fd60c = 0x0;
    *(uint8_t*)0x7fff001fd60b = 0x0;
    *(uint8_t*)0x7fff001fd60a = 0x0;
    *(uint8_t*)0x7fff001fd609 = 0x0;
    *(uint64_t*)0x7fff001fd608 = v33019;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd607 = t584;
    *(uint8_t*)0x7fff001fd606 = t585;
    *(uint8_t*)0x7fff001fd605 = t586;
    *(uint8_t*)0x7fff001fd604 = t587;
    *(uint8_t*)0x7fff001fd603 = t588;
    *(uint8_t*)0x7fff001fd602 = t589;
    *(uint8_t*)0x7fff001fd601 = t590;
    *(uint64_t*)0x7fff001fd600 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd5ff = 0x0;
    *(uint8_t*)0x7fff001fd5fe = 0x0;
    *(uint8_t*)0x7fff001fd5fd = 0x0;
    *(uint8_t*)0x7fff001fd5fc = 0x1;
    *(uint8_t*)0x7fff001fd5fb = 0x80;
    *(uint8_t*)0x7fff001fd5fa = 0x18;
    *(uint8_t*)0x7fff001fd5f9 = 0x5f;
    *(uint64_t*)0x7fff001fd5f8 = v33050;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd5f7 = 0x3d;
    *(uint8_t*)0x7fff001fd5f6 = 0xba;
    *(uint8_t*)0x7fff001fd5f5 = 0xe1;
    *(uint8_t*)0x7fff001fd5f4 = 0x58;
    *(uint8_t*)0x7fff001fd5f3 = 0x2e;
    *(uint8_t*)0x7fff001fd5f2 = 0x83;
    *(uint8_t*)0x7fff001fd5f1 = 0x6;
    *(uint64_t*)0x7fff001fd5f0 = v32898;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd5ef = 0x0;
    *(uint8_t*)0x7fff001fd5ee = 0x0;
    *(uint8_t*)0x7fff001fd5ed = 0x0;
    *(uint8_t*)0x7fff001fd5ec = 0x0;
    *(uint8_t*)0x7fff001fd5eb = 0x0;
    *(uint8_t*)0x7fff001fd5ea = 0x0;
    *(uint8_t*)0x7fff001fd5e9 = 0x0;
    *(uint64_t*)0x7fff001fd5e8 = v32944;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd5e7 = 0x81;
    *(uint8_t*)0x7fff001fd5e6 = 0xaf;
    *(uint8_t*)0x7fff001fd5e5 = 0x6d;
    *(uint8_t*)0x7fff001fd5e4 = 0xbf;
    *(uint8_t*)0x7fff001fd5e3 = 0x49;
    *(uint8_t*)0x7fff001fd5e2 = 0x21;
    *(uint8_t*)0x7fff001fd5e1 = 0x46;
    *(uint64_t*)0x7fff001fd5e0 = v33004;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd5bf = 0x0;
    *(uint8_t*)0x7fff001fd5be = 0x0;
    *(uint8_t*)0x7fff001fd5bd = 0x0;
    *(uint8_t*)0x7fff001fd5bc = 0x1;
    *(uint8_t*)0x7fff001fd5bb = 0x80;
    *(uint8_t*)0x7fff001fd5ba = 0x3;
    *(uint8_t*)0x7fff001fd5b9 = 0x2c;
    *(uint64_t*)0x7fff001fd5b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd5b7 = 0x0;
    *(uint8_t*)0x7fff001fd5b6 = 0x0;
    *(uint8_t*)0x7fff001fd5b5 = 0x0;
    *(uint8_t*)0x7fff001fd5b4 = 0x1;
    *(uint8_t*)0x7fff001fd5b3 = 0x80;
    *(uint8_t*)0x7fff001fd5b2 = 0x3;
    *(uint8_t*)0x7fff001fd5b1 = 0x2b;
    *(uint64_t*)0x7fff001fd5b0 = v33302;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd5af = 0x0;
    *(uint8_t*)0x7fff001fd5ae = 0x0;
    *(uint8_t*)0x7fff001fd5ad = 0x0;
    *(uint8_t*)0x7fff001fd5ac = 0x0;
    *(uint8_t*)0x7fff001fd5ab = 0x0;
    *(uint8_t*)0x7fff001fd5aa = 0x0;
    *(uint8_t*)0x7fff001fd5a9 = 0x0;
    *(uint64_t*)0x7fff001fd5a8 = v33287;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd5a7 = t584;
    *(uint8_t*)0x7fff001fd5a6 = t585;
    *(uint8_t*)0x7fff001fd5a5 = t586;
    *(uint8_t*)0x7fff001fd5a4 = t587;
    *(uint8_t*)0x7fff001fd5a3 = t588;
    *(uint8_t*)0x7fff001fd5a2 = t589;
    *(uint8_t*)0x7fff001fd5a1 = t590;
    *(uint64_t*)0x7fff001fd5a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd59f = 0x0;
    *(uint8_t*)0x7fff001fd59e = 0x0;
    *(uint8_t*)0x7fff001fd59d = 0x0;
    *(uint8_t*)0x7fff001fd59c = 0x1;
    *(uint8_t*)0x7fff001fd59b = 0x80;
    *(uint8_t*)0x7fff001fd59a = 0x18;
    *(uint8_t*)0x7fff001fd599 = 0x5f;
    *(uint64_t*)0x7fff001fd598 = v33318;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd597 = 0x3d;
    *(uint8_t*)0x7fff001fd596 = 0xba;
    *(uint8_t*)0x7fff001fd595 = 0xe1;
    *(uint8_t*)0x7fff001fd594 = 0x58;
    *(uint8_t*)0x7fff001fd593 = 0x2e;
    *(uint8_t*)0x7fff001fd592 = 0x83;
    *(uint8_t*)0x7fff001fd591 = 0x6;
    *(uint64_t*)0x7fff001fd590 = v33166;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd58f = 0x0;
    *(uint8_t*)0x7fff001fd58e = 0x0;
    *(uint8_t*)0x7fff001fd58d = 0x0;
    *(uint8_t*)0x7fff001fd58c = 0x0;
    *(uint8_t*)0x7fff001fd58b = 0x0;
    *(uint8_t*)0x7fff001fd58a = 0x0;
    *(uint8_t*)0x7fff001fd589 = 0x0;
    *(uint64_t*)0x7fff001fd588 = v33212;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd587 = 0x81;
    *(uint8_t*)0x7fff001fd586 = 0xaf;
    *(uint8_t*)0x7fff001fd585 = 0x6d;
    *(uint8_t*)0x7fff001fd584 = 0xbf;
    *(uint8_t*)0x7fff001fd583 = 0x49;
    *(uint8_t*)0x7fff001fd582 = 0x21;
    *(uint8_t*)0x7fff001fd581 = 0x46;
    *(uint64_t*)0x7fff001fd580 = v33272;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd55f = 0x0;
    *(uint8_t*)0x7fff001fd55e = 0x0;
    *(uint8_t*)0x7fff001fd55d = 0x0;
    *(uint8_t*)0x7fff001fd55c = 0x1;
    *(uint8_t*)0x7fff001fd55b = 0x80;
    *(uint8_t*)0x7fff001fd55a = 0x3;
    *(uint8_t*)0x7fff001fd559 = 0x2c;
    *(uint64_t*)0x7fff001fd558 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd557 = 0x0;
    *(uint8_t*)0x7fff001fd556 = 0x0;
    *(uint8_t*)0x7fff001fd555 = 0x0;
    *(uint8_t*)0x7fff001fd554 = 0x1;
    *(uint8_t*)0x7fff001fd553 = 0x80;
    *(uint8_t*)0x7fff001fd552 = 0x3;
    *(uint8_t*)0x7fff001fd551 = 0x2b;
    *(uint64_t*)0x7fff001fd550 = v33570;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd54f = 0x0;
    *(uint8_t*)0x7fff001fd54e = 0x0;
    *(uint8_t*)0x7fff001fd54d = 0x0;
    *(uint8_t*)0x7fff001fd54c = 0x0;
    *(uint8_t*)0x7fff001fd54b = 0x0;
    *(uint8_t*)0x7fff001fd54a = 0x0;
    *(uint8_t*)0x7fff001fd549 = 0x0;
    *(uint64_t*)0x7fff001fd548 = v33555;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd547 = t584;
    *(uint8_t*)0x7fff001fd546 = t585;
    *(uint8_t*)0x7fff001fd545 = t586;
    *(uint8_t*)0x7fff001fd544 = t587;
    *(uint8_t*)0x7fff001fd543 = t588;
    *(uint8_t*)0x7fff001fd542 = t589;
    *(uint8_t*)0x7fff001fd541 = t590;
    *(uint64_t*)0x7fff001fd540 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd53f = 0x0;
    *(uint8_t*)0x7fff001fd53e = 0x0;
    *(uint8_t*)0x7fff001fd53d = 0x0;
    *(uint8_t*)0x7fff001fd53c = 0x1;
    *(uint8_t*)0x7fff001fd53b = 0x80;
    *(uint8_t*)0x7fff001fd53a = 0x18;
    *(uint8_t*)0x7fff001fd539 = 0x5f;
    *(uint64_t*)0x7fff001fd538 = v33586;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd537 = 0x3d;
    *(uint8_t*)0x7fff001fd536 = 0xba;
    *(uint8_t*)0x7fff001fd535 = 0xe1;
    *(uint8_t*)0x7fff001fd534 = 0x58;
    *(uint8_t*)0x7fff001fd533 = 0x2e;
    *(uint8_t*)0x7fff001fd532 = 0x83;
    *(uint8_t*)0x7fff001fd531 = 0x6;
    *(uint64_t*)0x7fff001fd530 = v33434;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd52f = 0x0;
    *(uint8_t*)0x7fff001fd52e = 0x0;
    *(uint8_t*)0x7fff001fd52d = 0x0;
    *(uint8_t*)0x7fff001fd52c = 0x0;
    *(uint8_t*)0x7fff001fd52b = 0x0;
    *(uint8_t*)0x7fff001fd52a = 0x0;
    *(uint8_t*)0x7fff001fd529 = 0x0;
    *(uint64_t*)0x7fff001fd528 = v33480;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd527 = 0x81;
    *(uint8_t*)0x7fff001fd526 = 0xaf;
    *(uint8_t*)0x7fff001fd525 = 0x6d;
    *(uint8_t*)0x7fff001fd524 = 0xbf;
    *(uint8_t*)0x7fff001fd523 = 0x49;
    *(uint8_t*)0x7fff001fd522 = 0x21;
    *(uint8_t*)0x7fff001fd521 = 0x46;
    *(uint64_t*)0x7fff001fd520 = v33540;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd4ff = 0x0;
    *(uint8_t*)0x7fff001fd4fe = 0x0;
    *(uint8_t*)0x7fff001fd4fd = 0x0;
    *(uint8_t*)0x7fff001fd4fc = 0x1;
    *(uint8_t*)0x7fff001fd4fb = 0x80;
    *(uint8_t*)0x7fff001fd4fa = 0x3;
    *(uint8_t*)0x7fff001fd4f9 = 0x2c;
    *(uint64_t*)0x7fff001fd4f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd4f7 = 0x0;
    *(uint8_t*)0x7fff001fd4f6 = 0x0;
    *(uint8_t*)0x7fff001fd4f5 = 0x0;
    *(uint8_t*)0x7fff001fd4f4 = 0x1;
    *(uint8_t*)0x7fff001fd4f3 = 0x80;
    *(uint8_t*)0x7fff001fd4f2 = 0x3;
    *(uint8_t*)0x7fff001fd4f1 = 0x2b;
    *(uint64_t*)0x7fff001fd4f0 = v33838;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd4ef = 0x0;
    *(uint8_t*)0x7fff001fd4ee = 0x0;
    *(uint8_t*)0x7fff001fd4ed = 0x0;
    *(uint8_t*)0x7fff001fd4ec = 0x0;
    *(uint8_t*)0x7fff001fd4eb = 0x0;
    *(uint8_t*)0x7fff001fd4ea = 0x0;
    *(uint8_t*)0x7fff001fd4e9 = 0x0;
    *(uint64_t*)0x7fff001fd4e8 = v33823;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd4e7 = t584;
    *(uint8_t*)0x7fff001fd4e6 = t585;
    *(uint8_t*)0x7fff001fd4e5 = t586;
    *(uint8_t*)0x7fff001fd4e4 = t587;
    *(uint8_t*)0x7fff001fd4e3 = t588;
    *(uint8_t*)0x7fff001fd4e2 = t589;
    *(uint8_t*)0x7fff001fd4e1 = t590;
    *(uint64_t*)0x7fff001fd4e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd4df = 0x0;
    *(uint8_t*)0x7fff001fd4de = 0x0;
    *(uint8_t*)0x7fff001fd4dd = 0x0;
    *(uint8_t*)0x7fff001fd4dc = 0x1;
    *(uint8_t*)0x7fff001fd4db = 0x80;
    *(uint8_t*)0x7fff001fd4da = 0x18;
    *(uint8_t*)0x7fff001fd4d9 = 0x5f;
    *(uint64_t*)0x7fff001fd4d8 = v33854;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd4d7 = 0x3d;
    *(uint8_t*)0x7fff001fd4d6 = 0xba;
    *(uint8_t*)0x7fff001fd4d5 = 0xe1;
    *(uint8_t*)0x7fff001fd4d4 = 0x58;
    *(uint8_t*)0x7fff001fd4d3 = 0x2e;
    *(uint8_t*)0x7fff001fd4d2 = 0x83;
    *(uint8_t*)0x7fff001fd4d1 = 0x6;
    *(uint64_t*)0x7fff001fd4d0 = v33702;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd4cf = 0x0;
    *(uint8_t*)0x7fff001fd4ce = 0x0;
    *(uint8_t*)0x7fff001fd4cd = 0x0;
    *(uint8_t*)0x7fff001fd4cc = 0x0;
    *(uint8_t*)0x7fff001fd4cb = 0x0;
    *(uint8_t*)0x7fff001fd4ca = 0x0;
    *(uint8_t*)0x7fff001fd4c9 = 0x0;
    *(uint64_t*)0x7fff001fd4c8 = v33748;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd4c7 = 0x81;
    *(uint8_t*)0x7fff001fd4c6 = 0xaf;
    *(uint8_t*)0x7fff001fd4c5 = 0x6d;
    *(uint8_t*)0x7fff001fd4c4 = 0xbf;
    *(uint8_t*)0x7fff001fd4c3 = 0x49;
    *(uint8_t*)0x7fff001fd4c2 = 0x21;
    *(uint8_t*)0x7fff001fd4c1 = 0x46;
    *(uint64_t*)0x7fff001fd4c0 = v33808;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd49f = 0x0;
    *(uint8_t*)0x7fff001fd49e = 0x0;
    *(uint8_t*)0x7fff001fd49d = 0x0;
    *(uint8_t*)0x7fff001fd49c = 0x1;
    *(uint8_t*)0x7fff001fd49b = 0x80;
    *(uint8_t*)0x7fff001fd49a = 0x3;
    *(uint8_t*)0x7fff001fd499 = 0x2c;
    *(uint64_t*)0x7fff001fd498 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd497 = 0x0;
    *(uint8_t*)0x7fff001fd496 = 0x0;
    *(uint8_t*)0x7fff001fd495 = 0x0;
    *(uint8_t*)0x7fff001fd494 = 0x1;
    *(uint8_t*)0x7fff001fd493 = 0x80;
    *(uint8_t*)0x7fff001fd492 = 0x3;
    *(uint8_t*)0x7fff001fd491 = 0x2b;
    *(uint64_t*)0x7fff001fd490 = v34106;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd48f = 0x0;
    *(uint8_t*)0x7fff001fd48e = 0x0;
    *(uint8_t*)0x7fff001fd48d = 0x0;
    *(uint8_t*)0x7fff001fd48c = 0x0;
    *(uint8_t*)0x7fff001fd48b = 0x0;
    *(uint8_t*)0x7fff001fd48a = 0x0;
    *(uint8_t*)0x7fff001fd489 = 0x0;
    *(uint64_t*)0x7fff001fd488 = v34091;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd487 = t584;
    *(uint8_t*)0x7fff001fd486 = t585;
    *(uint8_t*)0x7fff001fd485 = t586;
    *(uint8_t*)0x7fff001fd484 = t587;
    *(uint8_t*)0x7fff001fd483 = t588;
    *(uint8_t*)0x7fff001fd482 = t589;
    *(uint8_t*)0x7fff001fd481 = t590;
    *(uint64_t*)0x7fff001fd480 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd47f = 0x0;
    *(uint8_t*)0x7fff001fd47e = 0x0;
    *(uint8_t*)0x7fff001fd47d = 0x0;
    *(uint8_t*)0x7fff001fd47c = 0x1;
    *(uint8_t*)0x7fff001fd47b = 0x80;
    *(uint8_t*)0x7fff001fd47a = 0x18;
    *(uint8_t*)0x7fff001fd479 = 0x5f;
    *(uint64_t*)0x7fff001fd478 = v34122;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd477 = 0x3d;
    *(uint8_t*)0x7fff001fd476 = 0xba;
    *(uint8_t*)0x7fff001fd475 = 0xe1;
    *(uint8_t*)0x7fff001fd474 = 0x58;
    *(uint8_t*)0x7fff001fd473 = 0x2e;
    *(uint8_t*)0x7fff001fd472 = 0x83;
    *(uint8_t*)0x7fff001fd471 = 0x6;
    *(uint64_t*)0x7fff001fd470 = v33970;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd46f = 0x0;
    *(uint8_t*)0x7fff001fd46e = 0x0;
    *(uint8_t*)0x7fff001fd46d = 0x0;
    *(uint8_t*)0x7fff001fd46c = 0x0;
    *(uint8_t*)0x7fff001fd46b = 0x0;
    *(uint8_t*)0x7fff001fd46a = 0x0;
    *(uint8_t*)0x7fff001fd469 = 0x0;
    *(uint64_t*)0x7fff001fd468 = v34016;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd467 = 0x81;
    *(uint8_t*)0x7fff001fd466 = 0xaf;
    *(uint8_t*)0x7fff001fd465 = 0x6d;
    *(uint8_t*)0x7fff001fd464 = 0xbf;
    *(uint8_t*)0x7fff001fd463 = 0x49;
    *(uint8_t*)0x7fff001fd462 = 0x21;
    *(uint8_t*)0x7fff001fd461 = 0x46;
    *(uint64_t*)0x7fff001fd460 = v34076;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd43f = 0x0;
    *(uint8_t*)0x7fff001fd43e = 0x0;
    *(uint8_t*)0x7fff001fd43d = 0x0;
    *(uint8_t*)0x7fff001fd43c = 0x1;
    *(uint8_t*)0x7fff001fd43b = 0x80;
    *(uint8_t*)0x7fff001fd43a = 0x3;
    *(uint8_t*)0x7fff001fd439 = 0x2c;
    *(uint64_t*)0x7fff001fd438 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd437 = 0x0;
    *(uint8_t*)0x7fff001fd436 = 0x0;
    *(uint8_t*)0x7fff001fd435 = 0x0;
    *(uint8_t*)0x7fff001fd434 = 0x1;
    *(uint8_t*)0x7fff001fd433 = 0x80;
    *(uint8_t*)0x7fff001fd432 = 0x3;
    *(uint8_t*)0x7fff001fd431 = 0x2b;
    *(uint64_t*)0x7fff001fd430 = v34374;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd42f = 0x0;
    *(uint8_t*)0x7fff001fd42e = 0x0;
    *(uint8_t*)0x7fff001fd42d = 0x0;
    *(uint8_t*)0x7fff001fd42c = 0x0;
    *(uint8_t*)0x7fff001fd42b = 0x0;
    *(uint8_t*)0x7fff001fd42a = 0x0;
    *(uint8_t*)0x7fff001fd429 = 0x0;
    *(uint64_t*)0x7fff001fd428 = v34359;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd427 = t584;
    *(uint8_t*)0x7fff001fd426 = t585;
    *(uint8_t*)0x7fff001fd425 = t586;
    *(uint8_t*)0x7fff001fd424 = t587;
    *(uint8_t*)0x7fff001fd423 = t588;
    *(uint8_t*)0x7fff001fd422 = t589;
    *(uint8_t*)0x7fff001fd421 = t590;
    *(uint64_t*)0x7fff001fd420 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd41f = 0x0;
    *(uint8_t*)0x7fff001fd41e = 0x0;
    *(uint8_t*)0x7fff001fd41d = 0x0;
    *(uint8_t*)0x7fff001fd41c = 0x1;
    *(uint8_t*)0x7fff001fd41b = 0x80;
    *(uint8_t*)0x7fff001fd41a = 0x18;
    *(uint8_t*)0x7fff001fd419 = 0x5f;
    *(uint64_t*)0x7fff001fd418 = v34390;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd417 = 0x3d;
    *(uint8_t*)0x7fff001fd416 = 0xba;
    *(uint8_t*)0x7fff001fd415 = 0xe1;
    *(uint8_t*)0x7fff001fd414 = 0x58;
    *(uint8_t*)0x7fff001fd413 = 0x2e;
    *(uint8_t*)0x7fff001fd412 = 0x83;
    *(uint8_t*)0x7fff001fd411 = 0x6;
    *(uint64_t*)0x7fff001fd410 = v34238;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd40f = 0x0;
    *(uint8_t*)0x7fff001fd40e = 0x0;
    *(uint8_t*)0x7fff001fd40d = 0x0;
    *(uint8_t*)0x7fff001fd40c = 0x0;
    *(uint8_t*)0x7fff001fd40b = 0x0;
    *(uint8_t*)0x7fff001fd40a = 0x0;
    *(uint8_t*)0x7fff001fd409 = 0x0;
    *(uint64_t*)0x7fff001fd408 = v34284;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd407 = 0x81;
    *(uint8_t*)0x7fff001fd406 = 0xaf;
    *(uint8_t*)0x7fff001fd405 = 0x6d;
    *(uint8_t*)0x7fff001fd404 = 0xbf;
    *(uint8_t*)0x7fff001fd403 = 0x49;
    *(uint8_t*)0x7fff001fd402 = 0x21;
    *(uint8_t*)0x7fff001fd401 = 0x46;
    *(uint64_t*)0x7fff001fd400 = v34344;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd3df = 0x0;
    *(uint8_t*)0x7fff001fd3de = 0x0;
    *(uint8_t*)0x7fff001fd3dd = 0x0;
    *(uint8_t*)0x7fff001fd3dc = 0x1;
    *(uint8_t*)0x7fff001fd3db = 0x80;
    *(uint8_t*)0x7fff001fd3da = 0x3;
    *(uint8_t*)0x7fff001fd3d9 = 0x2c;
    *(uint64_t*)0x7fff001fd3d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd3d7 = 0x0;
    *(uint8_t*)0x7fff001fd3d6 = 0x0;
    *(uint8_t*)0x7fff001fd3d5 = 0x0;
    *(uint8_t*)0x7fff001fd3d4 = 0x1;
    *(uint8_t*)0x7fff001fd3d3 = 0x80;
    *(uint8_t*)0x7fff001fd3d2 = 0x3;
    *(uint8_t*)0x7fff001fd3d1 = 0x2b;
    *(uint64_t*)0x7fff001fd3d0 = v34642;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd3cf = 0x0;
    *(uint8_t*)0x7fff001fd3ce = 0x0;
    *(uint8_t*)0x7fff001fd3cd = 0x0;
    *(uint8_t*)0x7fff001fd3cc = 0x0;
    *(uint8_t*)0x7fff001fd3cb = 0x0;
    *(uint8_t*)0x7fff001fd3ca = 0x0;
    *(uint8_t*)0x7fff001fd3c9 = 0x0;
    *(uint64_t*)0x7fff001fd3c8 = v34627;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd3c7 = t584;
    *(uint8_t*)0x7fff001fd3c6 = t585;
    *(uint8_t*)0x7fff001fd3c5 = t586;
    *(uint8_t*)0x7fff001fd3c4 = t587;
    *(uint8_t*)0x7fff001fd3c3 = t588;
    *(uint8_t*)0x7fff001fd3c2 = t589;
    *(uint8_t*)0x7fff001fd3c1 = t590;
    *(uint64_t*)0x7fff001fd3c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd3bf = 0x0;
    *(uint8_t*)0x7fff001fd3be = 0x0;
    *(uint8_t*)0x7fff001fd3bd = 0x0;
    *(uint8_t*)0x7fff001fd3bc = 0x1;
    *(uint8_t*)0x7fff001fd3bb = 0x80;
    *(uint8_t*)0x7fff001fd3ba = 0x18;
    *(uint8_t*)0x7fff001fd3b9 = 0x5f;
    *(uint64_t*)0x7fff001fd3b8 = v34658;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd3b7 = 0x3d;
    *(uint8_t*)0x7fff001fd3b6 = 0xba;
    *(uint8_t*)0x7fff001fd3b5 = 0xe1;
    *(uint8_t*)0x7fff001fd3b4 = 0x58;
    *(uint8_t*)0x7fff001fd3b3 = 0x2e;
    *(uint8_t*)0x7fff001fd3b2 = 0x83;
    *(uint8_t*)0x7fff001fd3b1 = 0x6;
    *(uint64_t*)0x7fff001fd3b0 = v34506;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd3af = 0x0;
    *(uint8_t*)0x7fff001fd3ae = 0x0;
    *(uint8_t*)0x7fff001fd3ad = 0x0;
    *(uint8_t*)0x7fff001fd3ac = 0x0;
    *(uint8_t*)0x7fff001fd3ab = 0x0;
    *(uint8_t*)0x7fff001fd3aa = 0x0;
    *(uint8_t*)0x7fff001fd3a9 = 0x0;
    *(uint64_t*)0x7fff001fd3a8 = v34552;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd3a7 = 0x81;
    *(uint8_t*)0x7fff001fd3a6 = 0xaf;
    *(uint8_t*)0x7fff001fd3a5 = 0x6d;
    *(uint8_t*)0x7fff001fd3a4 = 0xbf;
    *(uint8_t*)0x7fff001fd3a3 = 0x49;
    *(uint8_t*)0x7fff001fd3a2 = 0x21;
    *(uint8_t*)0x7fff001fd3a1 = 0x46;
    *(uint64_t*)0x7fff001fd3a0 = v34612;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd37f = 0x0;
    *(uint8_t*)0x7fff001fd37e = 0x0;
    *(uint8_t*)0x7fff001fd37d = 0x0;
    *(uint8_t*)0x7fff001fd37c = 0x1;
    *(uint8_t*)0x7fff001fd37b = 0x80;
    *(uint8_t*)0x7fff001fd37a = 0x3;
    *(uint8_t*)0x7fff001fd379 = 0x2c;
    *(uint64_t*)0x7fff001fd378 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd377 = 0x0;
    *(uint8_t*)0x7fff001fd376 = 0x0;
    *(uint8_t*)0x7fff001fd375 = 0x0;
    *(uint8_t*)0x7fff001fd374 = 0x1;
    *(uint8_t*)0x7fff001fd373 = 0x80;
    *(uint8_t*)0x7fff001fd372 = 0x3;
    *(uint8_t*)0x7fff001fd371 = 0x2b;
    *(uint64_t*)0x7fff001fd370 = v34910;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd36f = 0x0;
    *(uint8_t*)0x7fff001fd36e = 0x0;
    *(uint8_t*)0x7fff001fd36d = 0x0;
    *(uint8_t*)0x7fff001fd36c = 0x0;
    *(uint8_t*)0x7fff001fd36b = 0x0;
    *(uint8_t*)0x7fff001fd36a = 0x0;
    *(uint8_t*)0x7fff001fd369 = 0x0;
    *(uint64_t*)0x7fff001fd368 = v34895;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd367 = t584;
    *(uint8_t*)0x7fff001fd366 = t585;
    *(uint8_t*)0x7fff001fd365 = t586;
    *(uint8_t*)0x7fff001fd364 = t587;
    *(uint8_t*)0x7fff001fd363 = t588;
    *(uint8_t*)0x7fff001fd362 = t589;
    *(uint8_t*)0x7fff001fd361 = t590;
    *(uint64_t*)0x7fff001fd360 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd35f = 0x0;
    *(uint8_t*)0x7fff001fd35e = 0x0;
    *(uint8_t*)0x7fff001fd35d = 0x0;
    *(uint8_t*)0x7fff001fd35c = 0x1;
    *(uint8_t*)0x7fff001fd35b = 0x80;
    *(uint8_t*)0x7fff001fd35a = 0x18;
    *(uint8_t*)0x7fff001fd359 = 0x5f;
    *(uint64_t*)0x7fff001fd358 = v34926;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd357 = 0x3d;
    *(uint8_t*)0x7fff001fd356 = 0xba;
    *(uint8_t*)0x7fff001fd355 = 0xe1;
    *(uint8_t*)0x7fff001fd354 = 0x58;
    *(uint8_t*)0x7fff001fd353 = 0x2e;
    *(uint8_t*)0x7fff001fd352 = 0x83;
    *(uint8_t*)0x7fff001fd351 = 0x6;
    *(uint64_t*)0x7fff001fd350 = v34774;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd34f = 0x0;
    *(uint8_t*)0x7fff001fd34e = 0x0;
    *(uint8_t*)0x7fff001fd34d = 0x0;
    *(uint8_t*)0x7fff001fd34c = 0x0;
    *(uint8_t*)0x7fff001fd34b = 0x0;
    *(uint8_t*)0x7fff001fd34a = 0x0;
    *(uint8_t*)0x7fff001fd349 = 0x0;
    *(uint64_t*)0x7fff001fd348 = v34820;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd347 = 0x81;
    *(uint8_t*)0x7fff001fd346 = 0xaf;
    *(uint8_t*)0x7fff001fd345 = 0x6d;
    *(uint8_t*)0x7fff001fd344 = 0xbf;
    *(uint8_t*)0x7fff001fd343 = 0x49;
    *(uint8_t*)0x7fff001fd342 = 0x21;
    *(uint8_t*)0x7fff001fd341 = 0x46;
    *(uint64_t*)0x7fff001fd340 = v34880;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd31f = 0x0;
    *(uint8_t*)0x7fff001fd31e = 0x0;
    *(uint8_t*)0x7fff001fd31d = 0x0;
    *(uint8_t*)0x7fff001fd31c = 0x1;
    *(uint8_t*)0x7fff001fd31b = 0x80;
    *(uint8_t*)0x7fff001fd31a = 0x3;
    *(uint8_t*)0x7fff001fd319 = 0x2c;
    *(uint64_t*)0x7fff001fd318 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd317 = 0x0;
    *(uint8_t*)0x7fff001fd316 = 0x0;
    *(uint8_t*)0x7fff001fd315 = 0x0;
    *(uint8_t*)0x7fff001fd314 = 0x1;
    *(uint8_t*)0x7fff001fd313 = 0x80;
    *(uint8_t*)0x7fff001fd312 = 0x3;
    *(uint8_t*)0x7fff001fd311 = 0x2b;
    *(uint64_t*)0x7fff001fd310 = v35178;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd30f = 0x0;
    *(uint8_t*)0x7fff001fd30e = 0x0;
    *(uint8_t*)0x7fff001fd30d = 0x0;
    *(uint8_t*)0x7fff001fd30c = 0x0;
    *(uint8_t*)0x7fff001fd30b = 0x0;
    *(uint8_t*)0x7fff001fd30a = 0x0;
    *(uint8_t*)0x7fff001fd309 = 0x0;
    *(uint64_t*)0x7fff001fd308 = v35163;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd307 = t584;
    *(uint8_t*)0x7fff001fd306 = t585;
    *(uint8_t*)0x7fff001fd305 = t586;
    *(uint8_t*)0x7fff001fd304 = t587;
    *(uint8_t*)0x7fff001fd303 = t588;
    *(uint8_t*)0x7fff001fd302 = t589;
    *(uint8_t*)0x7fff001fd301 = t590;
    *(uint64_t*)0x7fff001fd300 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd2ff = 0x0;
    *(uint8_t*)0x7fff001fd2fe = 0x0;
    *(uint8_t*)0x7fff001fd2fd = 0x0;
    *(uint8_t*)0x7fff001fd2fc = 0x1;
    *(uint8_t*)0x7fff001fd2fb = 0x80;
    *(uint8_t*)0x7fff001fd2fa = 0x18;
    *(uint8_t*)0x7fff001fd2f9 = 0x5f;
    *(uint64_t*)0x7fff001fd2f8 = v35194;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd2f7 = 0x3d;
    *(uint8_t*)0x7fff001fd2f6 = 0xba;
    *(uint8_t*)0x7fff001fd2f5 = 0xe1;
    *(uint8_t*)0x7fff001fd2f4 = 0x58;
    *(uint8_t*)0x7fff001fd2f3 = 0x2e;
    *(uint8_t*)0x7fff001fd2f2 = 0x83;
    *(uint8_t*)0x7fff001fd2f1 = 0x6;
    *(uint64_t*)0x7fff001fd2f0 = v35042;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd2ef = 0x0;
    *(uint8_t*)0x7fff001fd2ee = 0x0;
    *(uint8_t*)0x7fff001fd2ed = 0x0;
    *(uint8_t*)0x7fff001fd2ec = 0x0;
    *(uint8_t*)0x7fff001fd2eb = 0x0;
    *(uint8_t*)0x7fff001fd2ea = 0x0;
    *(uint8_t*)0x7fff001fd2e9 = 0x0;
    *(uint64_t*)0x7fff001fd2e8 = v35088;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd2e7 = 0x81;
    *(uint8_t*)0x7fff001fd2e6 = 0xaf;
    *(uint8_t*)0x7fff001fd2e5 = 0x6d;
    *(uint8_t*)0x7fff001fd2e4 = 0xbf;
    *(uint8_t*)0x7fff001fd2e3 = 0x49;
    *(uint8_t*)0x7fff001fd2e2 = 0x21;
    *(uint8_t*)0x7fff001fd2e1 = 0x46;
    *(uint64_t*)0x7fff001fd2e0 = v35148;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd2bf = 0x0;
    *(uint8_t*)0x7fff001fd2be = 0x0;
    *(uint8_t*)0x7fff001fd2bd = 0x0;
    *(uint8_t*)0x7fff001fd2bc = 0x1;
    *(uint8_t*)0x7fff001fd2bb = 0x80;
    *(uint8_t*)0x7fff001fd2ba = 0x3;
    *(uint8_t*)0x7fff001fd2b9 = 0x2c;
    *(uint64_t*)0x7fff001fd2b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd2b7 = 0x0;
    *(uint8_t*)0x7fff001fd2b6 = 0x0;
    *(uint8_t*)0x7fff001fd2b5 = 0x0;
    *(uint8_t*)0x7fff001fd2b4 = 0x1;
    *(uint8_t*)0x7fff001fd2b3 = 0x80;
    *(uint8_t*)0x7fff001fd2b2 = 0x3;
    *(uint8_t*)0x7fff001fd2b1 = 0x2b;
    *(uint64_t*)0x7fff001fd2b0 = v35446;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd2af = 0x0;
    *(uint8_t*)0x7fff001fd2ae = 0x0;
    *(uint8_t*)0x7fff001fd2ad = 0x0;
    *(uint8_t*)0x7fff001fd2ac = 0x0;
    *(uint8_t*)0x7fff001fd2ab = 0x0;
    *(uint8_t*)0x7fff001fd2aa = 0x0;
    *(uint8_t*)0x7fff001fd2a9 = 0x0;
    *(uint64_t*)0x7fff001fd2a8 = v35431;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd2a7 = t584;
    *(uint8_t*)0x7fff001fd2a6 = t585;
    *(uint8_t*)0x7fff001fd2a5 = t586;
    *(uint8_t*)0x7fff001fd2a4 = t587;
    *(uint8_t*)0x7fff001fd2a3 = t588;
    *(uint8_t*)0x7fff001fd2a2 = t589;
    *(uint8_t*)0x7fff001fd2a1 = t590;
    *(uint64_t*)0x7fff001fd2a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd29f = 0x0;
    *(uint8_t*)0x7fff001fd29e = 0x0;
    *(uint8_t*)0x7fff001fd29d = 0x0;
    *(uint8_t*)0x7fff001fd29c = 0x1;
    *(uint8_t*)0x7fff001fd29b = 0x80;
    *(uint8_t*)0x7fff001fd29a = 0x18;
    *(uint8_t*)0x7fff001fd299 = 0x5f;
    *(uint64_t*)0x7fff001fd298 = v35462;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd297 = 0x3d;
    *(uint8_t*)0x7fff001fd296 = 0xba;
    *(uint8_t*)0x7fff001fd295 = 0xe1;
    *(uint8_t*)0x7fff001fd294 = 0x58;
    *(uint8_t*)0x7fff001fd293 = 0x2e;
    *(uint8_t*)0x7fff001fd292 = 0x83;
    *(uint8_t*)0x7fff001fd291 = 0x6;
    *(uint64_t*)0x7fff001fd290 = v35310;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd28f = 0x0;
    *(uint8_t*)0x7fff001fd28e = 0x0;
    *(uint8_t*)0x7fff001fd28d = 0x0;
    *(uint8_t*)0x7fff001fd28c = 0x0;
    *(uint8_t*)0x7fff001fd28b = 0x0;
    *(uint8_t*)0x7fff001fd28a = 0x0;
    *(uint8_t*)0x7fff001fd289 = 0x0;
    *(uint64_t*)0x7fff001fd288 = v35356;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd287 = 0x81;
    *(uint8_t*)0x7fff001fd286 = 0xaf;
    *(uint8_t*)0x7fff001fd285 = 0x6d;
    *(uint8_t*)0x7fff001fd284 = 0xbf;
    *(uint8_t*)0x7fff001fd283 = 0x49;
    *(uint8_t*)0x7fff001fd282 = 0x21;
    *(uint8_t*)0x7fff001fd281 = 0x46;
    *(uint64_t*)0x7fff001fd280 = v35416;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd25f = 0x0;
    *(uint8_t*)0x7fff001fd25e = 0x0;
    *(uint8_t*)0x7fff001fd25d = 0x0;
    *(uint8_t*)0x7fff001fd25c = 0x1;
    *(uint8_t*)0x7fff001fd25b = 0x80;
    *(uint8_t*)0x7fff001fd25a = 0x3;
    *(uint8_t*)0x7fff001fd259 = 0x2c;
    *(uint64_t*)0x7fff001fd258 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd257 = 0x0;
    *(uint8_t*)0x7fff001fd256 = 0x0;
    *(uint8_t*)0x7fff001fd255 = 0x0;
    *(uint8_t*)0x7fff001fd254 = 0x1;
    *(uint8_t*)0x7fff001fd253 = 0x80;
    *(uint8_t*)0x7fff001fd252 = 0x3;
    *(uint8_t*)0x7fff001fd251 = 0x2b;
    *(uint64_t*)0x7fff001fd250 = v35714;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd24f = 0x0;
    *(uint8_t*)0x7fff001fd24e = 0x0;
    *(uint8_t*)0x7fff001fd24d = 0x0;
    *(uint8_t*)0x7fff001fd24c = 0x0;
    *(uint8_t*)0x7fff001fd24b = 0x0;
    *(uint8_t*)0x7fff001fd24a = 0x0;
    *(uint8_t*)0x7fff001fd249 = 0x0;
    *(uint64_t*)0x7fff001fd248 = v35699;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd247 = t584;
    *(uint8_t*)0x7fff001fd246 = t585;
    *(uint8_t*)0x7fff001fd245 = t586;
    *(uint8_t*)0x7fff001fd244 = t587;
    *(uint8_t*)0x7fff001fd243 = t588;
    *(uint8_t*)0x7fff001fd242 = t589;
    *(uint8_t*)0x7fff001fd241 = t590;
    *(uint64_t*)0x7fff001fd240 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd23f = 0x0;
    *(uint8_t*)0x7fff001fd23e = 0x0;
    *(uint8_t*)0x7fff001fd23d = 0x0;
    *(uint8_t*)0x7fff001fd23c = 0x1;
    *(uint8_t*)0x7fff001fd23b = 0x80;
    *(uint8_t*)0x7fff001fd23a = 0x18;
    *(uint8_t*)0x7fff001fd239 = 0x5f;
    *(uint64_t*)0x7fff001fd238 = v35730;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd237 = 0x3d;
    *(uint8_t*)0x7fff001fd236 = 0xba;
    *(uint8_t*)0x7fff001fd235 = 0xe1;
    *(uint8_t*)0x7fff001fd234 = 0x58;
    *(uint8_t*)0x7fff001fd233 = 0x2e;
    *(uint8_t*)0x7fff001fd232 = 0x83;
    *(uint8_t*)0x7fff001fd231 = 0x6;
    *(uint64_t*)0x7fff001fd230 = v35578;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd22f = 0x0;
    *(uint8_t*)0x7fff001fd22e = 0x0;
    *(uint8_t*)0x7fff001fd22d = 0x0;
    *(uint8_t*)0x7fff001fd22c = 0x0;
    *(uint8_t*)0x7fff001fd22b = 0x0;
    *(uint8_t*)0x7fff001fd22a = 0x0;
    *(uint8_t*)0x7fff001fd229 = 0x0;
    *(uint64_t*)0x7fff001fd228 = v35624;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd227 = 0x81;
    *(uint8_t*)0x7fff001fd226 = 0xaf;
    *(uint8_t*)0x7fff001fd225 = 0x6d;
    *(uint8_t*)0x7fff001fd224 = 0xbf;
    *(uint8_t*)0x7fff001fd223 = 0x49;
    *(uint8_t*)0x7fff001fd222 = 0x21;
    *(uint8_t*)0x7fff001fd221 = 0x46;
    *(uint64_t*)0x7fff001fd220 = v35684;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd1ff = 0x0;
    *(uint8_t*)0x7fff001fd1fe = 0x0;
    *(uint8_t*)0x7fff001fd1fd = 0x0;
    *(uint8_t*)0x7fff001fd1fc = 0x1;
    *(uint8_t*)0x7fff001fd1fb = 0x80;
    *(uint8_t*)0x7fff001fd1fa = 0x3;
    *(uint8_t*)0x7fff001fd1f9 = 0x2c;
    *(uint64_t*)0x7fff001fd1f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd1f7 = 0x0;
    *(uint8_t*)0x7fff001fd1f6 = 0x0;
    *(uint8_t*)0x7fff001fd1f5 = 0x0;
    *(uint8_t*)0x7fff001fd1f4 = 0x1;
    *(uint8_t*)0x7fff001fd1f3 = 0x80;
    *(uint8_t*)0x7fff001fd1f2 = 0x3;
    *(uint8_t*)0x7fff001fd1f1 = 0x2b;
    *(uint64_t*)0x7fff001fd1f0 = v35982;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd1ef = 0x0;
    *(uint8_t*)0x7fff001fd1ee = 0x0;
    *(uint8_t*)0x7fff001fd1ed = 0x0;
    *(uint8_t*)0x7fff001fd1ec = 0x0;
    *(uint8_t*)0x7fff001fd1eb = 0x0;
    *(uint8_t*)0x7fff001fd1ea = 0x0;
    *(uint8_t*)0x7fff001fd1e9 = 0x0;
    *(uint64_t*)0x7fff001fd1e8 = v35967;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd1e7 = t584;
    *(uint8_t*)0x7fff001fd1e6 = t585;
    *(uint8_t*)0x7fff001fd1e5 = t586;
    *(uint8_t*)0x7fff001fd1e4 = t587;
    *(uint8_t*)0x7fff001fd1e3 = t588;
    *(uint8_t*)0x7fff001fd1e2 = t589;
    *(uint8_t*)0x7fff001fd1e1 = t590;
    *(uint64_t*)0x7fff001fd1e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd1df = 0x0;
    *(uint8_t*)0x7fff001fd1de = 0x0;
    *(uint8_t*)0x7fff001fd1dd = 0x0;
    *(uint8_t*)0x7fff001fd1dc = 0x1;
    *(uint8_t*)0x7fff001fd1db = 0x80;
    *(uint8_t*)0x7fff001fd1da = 0x18;
    *(uint8_t*)0x7fff001fd1d9 = 0x5f;
    *(uint64_t*)0x7fff001fd1d8 = v35998;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd1d7 = 0x3d;
    *(uint8_t*)0x7fff001fd1d6 = 0xba;
    *(uint8_t*)0x7fff001fd1d5 = 0xe1;
    *(uint8_t*)0x7fff001fd1d4 = 0x58;
    *(uint8_t*)0x7fff001fd1d3 = 0x2e;
    *(uint8_t*)0x7fff001fd1d2 = 0x83;
    *(uint8_t*)0x7fff001fd1d1 = 0x6;
    *(uint64_t*)0x7fff001fd1d0 = v35846;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd1cf = 0x0;
    *(uint8_t*)0x7fff001fd1ce = 0x0;
    *(uint8_t*)0x7fff001fd1cd = 0x0;
    *(uint8_t*)0x7fff001fd1cc = 0x0;
    *(uint8_t*)0x7fff001fd1cb = 0x0;
    *(uint8_t*)0x7fff001fd1ca = 0x0;
    *(uint8_t*)0x7fff001fd1c9 = 0x0;
    *(uint64_t*)0x7fff001fd1c8 = v35892;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd1c7 = 0x81;
    *(uint8_t*)0x7fff001fd1c6 = 0xaf;
    *(uint8_t*)0x7fff001fd1c5 = 0x6d;
    *(uint8_t*)0x7fff001fd1c4 = 0xbf;
    *(uint8_t*)0x7fff001fd1c3 = 0x49;
    *(uint8_t*)0x7fff001fd1c2 = 0x21;
    *(uint8_t*)0x7fff001fd1c1 = 0x46;
    *(uint64_t*)0x7fff001fd1c0 = v35952;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd19f = 0x0;
    *(uint8_t*)0x7fff001fd19e = 0x0;
    *(uint8_t*)0x7fff001fd19d = 0x0;
    *(uint8_t*)0x7fff001fd19c = 0x1;
    *(uint8_t*)0x7fff001fd19b = 0x80;
    *(uint8_t*)0x7fff001fd19a = 0x3;
    *(uint8_t*)0x7fff001fd199 = 0x2c;
    *(uint64_t*)0x7fff001fd198 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd197 = 0x0;
    *(uint8_t*)0x7fff001fd196 = 0x0;
    *(uint8_t*)0x7fff001fd195 = 0x0;
    *(uint8_t*)0x7fff001fd194 = 0x1;
    *(uint8_t*)0x7fff001fd193 = 0x80;
    *(uint8_t*)0x7fff001fd192 = 0x3;
    *(uint8_t*)0x7fff001fd191 = 0x2b;
    *(uint64_t*)0x7fff001fd190 = v36250;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd18f = 0x0;
    *(uint8_t*)0x7fff001fd18e = 0x0;
    *(uint8_t*)0x7fff001fd18d = 0x0;
    *(uint8_t*)0x7fff001fd18c = 0x0;
    *(uint8_t*)0x7fff001fd18b = 0x0;
    *(uint8_t*)0x7fff001fd18a = 0x0;
    *(uint8_t*)0x7fff001fd189 = 0x0;
    *(uint64_t*)0x7fff001fd188 = v36235;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd187 = t584;
    *(uint8_t*)0x7fff001fd186 = t585;
    *(uint8_t*)0x7fff001fd185 = t586;
    *(uint8_t*)0x7fff001fd184 = t587;
    *(uint8_t*)0x7fff001fd183 = t588;
    *(uint8_t*)0x7fff001fd182 = t589;
    *(uint8_t*)0x7fff001fd181 = t590;
    *(uint64_t*)0x7fff001fd180 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd17f = 0x0;
    *(uint8_t*)0x7fff001fd17e = 0x0;
    *(uint8_t*)0x7fff001fd17d = 0x0;
    *(uint8_t*)0x7fff001fd17c = 0x1;
    *(uint8_t*)0x7fff001fd17b = 0x80;
    *(uint8_t*)0x7fff001fd17a = 0x18;
    *(uint8_t*)0x7fff001fd179 = 0x5f;
    *(uint64_t*)0x7fff001fd178 = v36266;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd177 = 0x3d;
    *(uint8_t*)0x7fff001fd176 = 0xba;
    *(uint8_t*)0x7fff001fd175 = 0xe1;
    *(uint8_t*)0x7fff001fd174 = 0x58;
    *(uint8_t*)0x7fff001fd173 = 0x2e;
    *(uint8_t*)0x7fff001fd172 = 0x83;
    *(uint8_t*)0x7fff001fd171 = 0x6;
    *(uint64_t*)0x7fff001fd170 = v36114;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd16f = 0x0;
    *(uint8_t*)0x7fff001fd16e = 0x0;
    *(uint8_t*)0x7fff001fd16d = 0x0;
    *(uint8_t*)0x7fff001fd16c = 0x0;
    *(uint8_t*)0x7fff001fd16b = 0x0;
    *(uint8_t*)0x7fff001fd16a = 0x0;
    *(uint8_t*)0x7fff001fd169 = 0x0;
    *(uint64_t*)0x7fff001fd168 = v36160;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd167 = 0x81;
    *(uint8_t*)0x7fff001fd166 = 0xaf;
    *(uint8_t*)0x7fff001fd165 = 0x6d;
    *(uint8_t*)0x7fff001fd164 = 0xbf;
    *(uint8_t*)0x7fff001fd163 = 0x49;
    *(uint8_t*)0x7fff001fd162 = 0x21;
    *(uint8_t*)0x7fff001fd161 = 0x46;
    *(uint64_t*)0x7fff001fd160 = v36220;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd13f = 0x0;
    *(uint8_t*)0x7fff001fd13e = 0x0;
    *(uint8_t*)0x7fff001fd13d = 0x0;
    *(uint8_t*)0x7fff001fd13c = 0x1;
    *(uint8_t*)0x7fff001fd13b = 0x80;
    *(uint8_t*)0x7fff001fd13a = 0x3;
    *(uint8_t*)0x7fff001fd139 = 0x2c;
    *(uint64_t*)0x7fff001fd138 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd137 = 0x0;
    *(uint8_t*)0x7fff001fd136 = 0x0;
    *(uint8_t*)0x7fff001fd135 = 0x0;
    *(uint8_t*)0x7fff001fd134 = 0x1;
    *(uint8_t*)0x7fff001fd133 = 0x80;
    *(uint8_t*)0x7fff001fd132 = 0x3;
    *(uint8_t*)0x7fff001fd131 = 0x2b;
    *(uint64_t*)0x7fff001fd130 = v36518;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd12f = 0x0;
    *(uint8_t*)0x7fff001fd12e = 0x0;
    *(uint8_t*)0x7fff001fd12d = 0x0;
    *(uint8_t*)0x7fff001fd12c = 0x0;
    *(uint8_t*)0x7fff001fd12b = 0x0;
    *(uint8_t*)0x7fff001fd12a = 0x0;
    *(uint8_t*)0x7fff001fd129 = 0x0;
    *(uint64_t*)0x7fff001fd128 = v36503;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd127 = t584;
    *(uint8_t*)0x7fff001fd126 = t585;
    *(uint8_t*)0x7fff001fd125 = t586;
    *(uint8_t*)0x7fff001fd124 = t587;
    *(uint8_t*)0x7fff001fd123 = t588;
    *(uint8_t*)0x7fff001fd122 = t589;
    *(uint8_t*)0x7fff001fd121 = t590;
    *(uint64_t*)0x7fff001fd120 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd11f = 0x0;
    *(uint8_t*)0x7fff001fd11e = 0x0;
    *(uint8_t*)0x7fff001fd11d = 0x0;
    *(uint8_t*)0x7fff001fd11c = 0x1;
    *(uint8_t*)0x7fff001fd11b = 0x80;
    *(uint8_t*)0x7fff001fd11a = 0x18;
    *(uint8_t*)0x7fff001fd119 = 0x5f;
    *(uint64_t*)0x7fff001fd118 = v36534;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd117 = 0x3d;
    *(uint8_t*)0x7fff001fd116 = 0xba;
    *(uint8_t*)0x7fff001fd115 = 0xe1;
    *(uint8_t*)0x7fff001fd114 = 0x58;
    *(uint8_t*)0x7fff001fd113 = 0x2e;
    *(uint8_t*)0x7fff001fd112 = 0x83;
    *(uint8_t*)0x7fff001fd111 = 0x6;
    *(uint64_t*)0x7fff001fd110 = v36382;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd10f = 0x0;
    *(uint8_t*)0x7fff001fd10e = 0x0;
    *(uint8_t*)0x7fff001fd10d = 0x0;
    *(uint8_t*)0x7fff001fd10c = 0x0;
    *(uint8_t*)0x7fff001fd10b = 0x0;
    *(uint8_t*)0x7fff001fd10a = 0x0;
    *(uint8_t*)0x7fff001fd109 = 0x0;
    *(uint64_t*)0x7fff001fd108 = v36428;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd107 = 0x81;
    *(uint8_t*)0x7fff001fd106 = 0xaf;
    *(uint8_t*)0x7fff001fd105 = 0x6d;
    *(uint8_t*)0x7fff001fd104 = 0xbf;
    *(uint8_t*)0x7fff001fd103 = 0x49;
    *(uint8_t*)0x7fff001fd102 = 0x21;
    *(uint8_t*)0x7fff001fd101 = 0x46;
    *(uint64_t*)0x7fff001fd100 = v36488;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd0df = 0x0;
    *(uint8_t*)0x7fff001fd0de = 0x0;
    *(uint8_t*)0x7fff001fd0dd = 0x0;
    *(uint8_t*)0x7fff001fd0dc = 0x1;
    *(uint8_t*)0x7fff001fd0db = 0x80;
    *(uint8_t*)0x7fff001fd0da = 0x3;
    *(uint8_t*)0x7fff001fd0d9 = 0x2c;
    *(uint64_t*)0x7fff001fd0d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd0d7 = 0x0;
    *(uint8_t*)0x7fff001fd0d6 = 0x0;
    *(uint8_t*)0x7fff001fd0d5 = 0x0;
    *(uint8_t*)0x7fff001fd0d4 = 0x1;
    *(uint8_t*)0x7fff001fd0d3 = 0x80;
    *(uint8_t*)0x7fff001fd0d2 = 0x3;
    *(uint8_t*)0x7fff001fd0d1 = 0x2b;
    *(uint64_t*)0x7fff001fd0d0 = v36786;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd0cf = 0x0;
    *(uint8_t*)0x7fff001fd0ce = 0x0;
    *(uint8_t*)0x7fff001fd0cd = 0x0;
    *(uint8_t*)0x7fff001fd0cc = 0x0;
    *(uint8_t*)0x7fff001fd0cb = 0x0;
    *(uint8_t*)0x7fff001fd0ca = 0x0;
    *(uint8_t*)0x7fff001fd0c9 = 0x0;
    *(uint64_t*)0x7fff001fd0c8 = v36771;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd0c7 = t584;
    *(uint8_t*)0x7fff001fd0c6 = t585;
    *(uint8_t*)0x7fff001fd0c5 = t586;
    *(uint8_t*)0x7fff001fd0c4 = t587;
    *(uint8_t*)0x7fff001fd0c3 = t588;
    *(uint8_t*)0x7fff001fd0c2 = t589;
    *(uint8_t*)0x7fff001fd0c1 = t590;
    *(uint64_t*)0x7fff001fd0c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd0bf = 0x0;
    *(uint8_t*)0x7fff001fd0be = 0x0;
    *(uint8_t*)0x7fff001fd0bd = 0x0;
    *(uint8_t*)0x7fff001fd0bc = 0x1;
    *(uint8_t*)0x7fff001fd0bb = 0x80;
    *(uint8_t*)0x7fff001fd0ba = 0x18;
    *(uint8_t*)0x7fff001fd0b9 = 0x5f;
    *(uint64_t*)0x7fff001fd0b8 = v36802;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd0b7 = 0x3d;
    *(uint8_t*)0x7fff001fd0b6 = 0xba;
    *(uint8_t*)0x7fff001fd0b5 = 0xe1;
    *(uint8_t*)0x7fff001fd0b4 = 0x58;
    *(uint8_t*)0x7fff001fd0b3 = 0x2e;
    *(uint8_t*)0x7fff001fd0b2 = 0x83;
    *(uint8_t*)0x7fff001fd0b1 = 0x6;
    *(uint64_t*)0x7fff001fd0b0 = v36650;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd0af = 0x0;
    *(uint8_t*)0x7fff001fd0ae = 0x0;
    *(uint8_t*)0x7fff001fd0ad = 0x0;
    *(uint8_t*)0x7fff001fd0ac = 0x0;
    *(uint8_t*)0x7fff001fd0ab = 0x0;
    *(uint8_t*)0x7fff001fd0aa = 0x0;
    *(uint8_t*)0x7fff001fd0a9 = 0x0;
    *(uint64_t*)0x7fff001fd0a8 = v36696;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd0a7 = 0x81;
    *(uint8_t*)0x7fff001fd0a6 = 0xaf;
    *(uint8_t*)0x7fff001fd0a5 = 0x6d;
    *(uint8_t*)0x7fff001fd0a4 = 0xbf;
    *(uint8_t*)0x7fff001fd0a3 = 0x49;
    *(uint8_t*)0x7fff001fd0a2 = 0x21;
    *(uint8_t*)0x7fff001fd0a1 = 0x46;
    *(uint64_t*)0x7fff001fd0a0 = v36756;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd07f = 0x0;
    *(uint8_t*)0x7fff001fd07e = 0x0;
    *(uint8_t*)0x7fff001fd07d = 0x0;
    *(uint8_t*)0x7fff001fd07c = 0x1;
    *(uint8_t*)0x7fff001fd07b = 0x80;
    *(uint8_t*)0x7fff001fd07a = 0x3;
    *(uint8_t*)0x7fff001fd079 = 0x2c;
    *(uint64_t*)0x7fff001fd078 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd077 = 0x0;
    *(uint8_t*)0x7fff001fd076 = 0x0;
    *(uint8_t*)0x7fff001fd075 = 0x0;
    *(uint8_t*)0x7fff001fd074 = 0x1;
    *(uint8_t*)0x7fff001fd073 = 0x80;
    *(uint8_t*)0x7fff001fd072 = 0x3;
    *(uint8_t*)0x7fff001fd071 = 0x2b;
    *(uint64_t*)0x7fff001fd070 = v37054;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd06f = 0x0;
    *(uint8_t*)0x7fff001fd06e = 0x0;
    *(uint8_t*)0x7fff001fd06d = 0x0;
    *(uint8_t*)0x7fff001fd06c = 0x0;
    *(uint8_t*)0x7fff001fd06b = 0x0;
    *(uint8_t*)0x7fff001fd06a = 0x0;
    *(uint8_t*)0x7fff001fd069 = 0x0;
    *(uint64_t*)0x7fff001fd068 = v37039;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd067 = t584;
    *(uint8_t*)0x7fff001fd066 = t585;
    *(uint8_t*)0x7fff001fd065 = t586;
    *(uint8_t*)0x7fff001fd064 = t587;
    *(uint8_t*)0x7fff001fd063 = t588;
    *(uint8_t*)0x7fff001fd062 = t589;
    *(uint8_t*)0x7fff001fd061 = t590;
    *(uint64_t*)0x7fff001fd060 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd05f = 0x0;
    *(uint8_t*)0x7fff001fd05e = 0x0;
    *(uint8_t*)0x7fff001fd05d = 0x0;
    *(uint8_t*)0x7fff001fd05c = 0x1;
    *(uint8_t*)0x7fff001fd05b = 0x80;
    *(uint8_t*)0x7fff001fd05a = 0x18;
    *(uint8_t*)0x7fff001fd059 = 0x5f;
    *(uint64_t*)0x7fff001fd058 = v37070;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd057 = 0x3d;
    *(uint8_t*)0x7fff001fd056 = 0xba;
    *(uint8_t*)0x7fff001fd055 = 0xe1;
    *(uint8_t*)0x7fff001fd054 = 0x58;
    *(uint8_t*)0x7fff001fd053 = 0x2e;
    *(uint8_t*)0x7fff001fd052 = 0x83;
    *(uint8_t*)0x7fff001fd051 = 0x6;
    *(uint64_t*)0x7fff001fd050 = v36918;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd04f = 0x0;
    *(uint8_t*)0x7fff001fd04e = 0x0;
    *(uint8_t*)0x7fff001fd04d = 0x0;
    *(uint8_t*)0x7fff001fd04c = 0x0;
    *(uint8_t*)0x7fff001fd04b = 0x0;
    *(uint8_t*)0x7fff001fd04a = 0x0;
    *(uint8_t*)0x7fff001fd049 = 0x0;
    *(uint64_t*)0x7fff001fd048 = v36964;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd047 = 0x81;
    *(uint8_t*)0x7fff001fd046 = 0xaf;
    *(uint8_t*)0x7fff001fd045 = 0x6d;
    *(uint8_t*)0x7fff001fd044 = 0xbf;
    *(uint8_t*)0x7fff001fd043 = 0x49;
    *(uint8_t*)0x7fff001fd042 = 0x21;
    *(uint8_t*)0x7fff001fd041 = 0x46;
    *(uint64_t*)0x7fff001fd040 = v37024;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd01f = 0x0;
    *(uint8_t*)0x7fff001fd01e = 0x0;
    *(uint8_t*)0x7fff001fd01d = 0x0;
    *(uint8_t*)0x7fff001fd01c = 0x1;
    *(uint8_t*)0x7fff001fd01b = 0x80;
    *(uint8_t*)0x7fff001fd01a = 0x3;
    *(uint8_t*)0x7fff001fd019 = 0x2c;
    *(uint64_t*)0x7fff001fd018 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd017 = 0x0;
    *(uint8_t*)0x7fff001fd016 = 0x0;
    *(uint8_t*)0x7fff001fd015 = 0x0;
    *(uint8_t*)0x7fff001fd014 = 0x1;
    *(uint8_t*)0x7fff001fd013 = 0x80;
    *(uint8_t*)0x7fff001fd012 = 0x3;
    *(uint8_t*)0x7fff001fd011 = 0x2b;
    *(uint64_t*)0x7fff001fd010 = v37322;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd00f = 0x0;
    *(uint8_t*)0x7fff001fd00e = 0x0;
    *(uint8_t*)0x7fff001fd00d = 0x0;
    *(uint8_t*)0x7fff001fd00c = 0x0;
    *(uint8_t*)0x7fff001fd00b = 0x0;
    *(uint8_t*)0x7fff001fd00a = 0x0;
    *(uint8_t*)0x7fff001fd009 = 0x0;
    *(uint64_t*)0x7fff001fd008 = v37307;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd007 = t584;
    *(uint8_t*)0x7fff001fd006 = t585;
    *(uint8_t*)0x7fff001fd005 = t586;
    *(uint8_t*)0x7fff001fd004 = t587;
    *(uint8_t*)0x7fff001fd003 = t588;
    *(uint8_t*)0x7fff001fd002 = t589;
    *(uint8_t*)0x7fff001fd001 = t590;
    *(uint64_t*)0x7fff001fd000 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcfff = 0x0;
    *(uint8_t*)0x7fff001fcffe = 0x0;
    *(uint8_t*)0x7fff001fcffd = 0x0;
    *(uint8_t*)0x7fff001fcffc = 0x1;
    *(uint8_t*)0x7fff001fcffb = 0x80;
    *(uint8_t*)0x7fff001fcffa = 0x18;
    *(uint8_t*)0x7fff001fcff9 = 0x5f;
    *(uint64_t*)0x7fff001fcff8 = v37338;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcff7 = 0x3d;
    *(uint8_t*)0x7fff001fcff6 = 0xba;
    *(uint8_t*)0x7fff001fcff5 = 0xe1;
    *(uint8_t*)0x7fff001fcff4 = 0x58;
    *(uint8_t*)0x7fff001fcff3 = 0x2e;
    *(uint8_t*)0x7fff001fcff2 = 0x83;
    *(uint8_t*)0x7fff001fcff1 = 0x6;
    *(uint64_t*)0x7fff001fcff0 = v37186;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcfef = 0x0;
    *(uint8_t*)0x7fff001fcfee = 0x0;
    *(uint8_t*)0x7fff001fcfed = 0x0;
    *(uint8_t*)0x7fff001fcfec = 0x0;
    *(uint8_t*)0x7fff001fcfeb = 0x0;
    *(uint8_t*)0x7fff001fcfea = 0x0;
    *(uint8_t*)0x7fff001fcfe9 = 0x0;
    *(uint64_t*)0x7fff001fcfe8 = v37232;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcfe7 = 0x81;
    *(uint8_t*)0x7fff001fcfe6 = 0xaf;
    *(uint8_t*)0x7fff001fcfe5 = 0x6d;
    *(uint8_t*)0x7fff001fcfe4 = 0xbf;
    *(uint8_t*)0x7fff001fcfe3 = 0x49;
    *(uint8_t*)0x7fff001fcfe2 = 0x21;
    *(uint8_t*)0x7fff001fcfe1 = 0x46;
    *(uint64_t*)0x7fff001fcfe0 = v37292;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcfbf = 0x0;
    *(uint8_t*)0x7fff001fcfbe = 0x0;
    *(uint8_t*)0x7fff001fcfbd = 0x0;
    *(uint8_t*)0x7fff001fcfbc = 0x1;
    *(uint8_t*)0x7fff001fcfbb = 0x80;
    *(uint8_t*)0x7fff001fcfba = 0x3;
    *(uint8_t*)0x7fff001fcfb9 = 0x2c;
    *(uint64_t*)0x7fff001fcfb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcfb7 = 0x0;
    *(uint8_t*)0x7fff001fcfb6 = 0x0;
    *(uint8_t*)0x7fff001fcfb5 = 0x0;
    *(uint8_t*)0x7fff001fcfb4 = 0x1;
    *(uint8_t*)0x7fff001fcfb3 = 0x80;
    *(uint8_t*)0x7fff001fcfb2 = 0x3;
    *(uint8_t*)0x7fff001fcfb1 = 0x2b;
    *(uint64_t*)0x7fff001fcfb0 = v37590;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcfaf = 0x0;
    *(uint8_t*)0x7fff001fcfae = 0x0;
    *(uint8_t*)0x7fff001fcfad = 0x0;
    *(uint8_t*)0x7fff001fcfac = 0x0;
    *(uint8_t*)0x7fff001fcfab = 0x0;
    *(uint8_t*)0x7fff001fcfaa = 0x0;
    *(uint8_t*)0x7fff001fcfa9 = 0x0;
    *(uint64_t*)0x7fff001fcfa8 = v37575;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcfa7 = t584;
    *(uint8_t*)0x7fff001fcfa6 = t585;
    *(uint8_t*)0x7fff001fcfa5 = t586;
    *(uint8_t*)0x7fff001fcfa4 = t587;
    *(uint8_t*)0x7fff001fcfa3 = t588;
    *(uint8_t*)0x7fff001fcfa2 = t589;
    *(uint8_t*)0x7fff001fcfa1 = t590;
    *(uint64_t*)0x7fff001fcfa0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcf9f = 0x0;
    *(uint8_t*)0x7fff001fcf9e = 0x0;
    *(uint8_t*)0x7fff001fcf9d = 0x0;
    *(uint8_t*)0x7fff001fcf9c = 0x1;
    *(uint8_t*)0x7fff001fcf9b = 0x80;
    *(uint8_t*)0x7fff001fcf9a = 0x18;
    *(uint8_t*)0x7fff001fcf99 = 0x5f;
    *(uint64_t*)0x7fff001fcf98 = v37606;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcf97 = 0x3d;
    *(uint8_t*)0x7fff001fcf96 = 0xba;
    *(uint8_t*)0x7fff001fcf95 = 0xe1;
    *(uint8_t*)0x7fff001fcf94 = 0x58;
    *(uint8_t*)0x7fff001fcf93 = 0x2e;
    *(uint8_t*)0x7fff001fcf92 = 0x83;
    *(uint8_t*)0x7fff001fcf91 = 0x6;
    *(uint64_t*)0x7fff001fcf90 = v37454;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcf8f = 0x0;
    *(uint8_t*)0x7fff001fcf8e = 0x0;
    *(uint8_t*)0x7fff001fcf8d = 0x0;
    *(uint8_t*)0x7fff001fcf8c = 0x0;
    *(uint8_t*)0x7fff001fcf8b = 0x0;
    *(uint8_t*)0x7fff001fcf8a = 0x0;
    *(uint8_t*)0x7fff001fcf89 = 0x0;
    *(uint64_t*)0x7fff001fcf88 = v37500;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcf87 = 0x81;
    *(uint8_t*)0x7fff001fcf86 = 0xaf;
    *(uint8_t*)0x7fff001fcf85 = 0x6d;
    *(uint8_t*)0x7fff001fcf84 = 0xbf;
    *(uint8_t*)0x7fff001fcf83 = 0x49;
    *(uint8_t*)0x7fff001fcf82 = 0x21;
    *(uint8_t*)0x7fff001fcf81 = 0x46;
    *(uint64_t*)0x7fff001fcf80 = v37560;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcf5f = 0x0;
    *(uint8_t*)0x7fff001fcf5e = 0x0;
    *(uint8_t*)0x7fff001fcf5d = 0x0;
    *(uint8_t*)0x7fff001fcf5c = 0x1;
    *(uint8_t*)0x7fff001fcf5b = 0x80;
    *(uint8_t*)0x7fff001fcf5a = 0x3;
    *(uint8_t*)0x7fff001fcf59 = 0x2c;
    *(uint64_t*)0x7fff001fcf58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcf57 = 0x0;
    *(uint8_t*)0x7fff001fcf56 = 0x0;
    *(uint8_t*)0x7fff001fcf55 = 0x0;
    *(uint8_t*)0x7fff001fcf54 = 0x1;
    *(uint8_t*)0x7fff001fcf53 = 0x80;
    *(uint8_t*)0x7fff001fcf52 = 0x3;
    *(uint8_t*)0x7fff001fcf51 = 0x2b;
    *(uint64_t*)0x7fff001fcf50 = v37858;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcf4f = 0x0;
    *(uint8_t*)0x7fff001fcf4e = 0x0;
    *(uint8_t*)0x7fff001fcf4d = 0x0;
    *(uint8_t*)0x7fff001fcf4c = 0x0;
    *(uint8_t*)0x7fff001fcf4b = 0x0;
    *(uint8_t*)0x7fff001fcf4a = 0x0;
    *(uint8_t*)0x7fff001fcf49 = 0x0;
    *(uint64_t*)0x7fff001fcf48 = v37843;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcf47 = t584;
    *(uint8_t*)0x7fff001fcf46 = t585;
    *(uint8_t*)0x7fff001fcf45 = t586;
    *(uint8_t*)0x7fff001fcf44 = t587;
    *(uint8_t*)0x7fff001fcf43 = t588;
    *(uint8_t*)0x7fff001fcf42 = t589;
    *(uint8_t*)0x7fff001fcf41 = t590;
    *(uint64_t*)0x7fff001fcf40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcf3f = 0x0;
    *(uint8_t*)0x7fff001fcf3e = 0x0;
    *(uint8_t*)0x7fff001fcf3d = 0x0;
    *(uint8_t*)0x7fff001fcf3c = 0x1;
    *(uint8_t*)0x7fff001fcf3b = 0x80;
    *(uint8_t*)0x7fff001fcf3a = 0x18;
    *(uint8_t*)0x7fff001fcf39 = 0x5f;
    *(uint64_t*)0x7fff001fcf38 = v37874;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcf37 = 0x3d;
    *(uint8_t*)0x7fff001fcf36 = 0xba;
    *(uint8_t*)0x7fff001fcf35 = 0xe1;
    *(uint8_t*)0x7fff001fcf34 = 0x58;
    *(uint8_t*)0x7fff001fcf33 = 0x2e;
    *(uint8_t*)0x7fff001fcf32 = 0x83;
    *(uint8_t*)0x7fff001fcf31 = 0x6;
    *(uint64_t*)0x7fff001fcf30 = v37722;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcf2f = 0x0;
    *(uint8_t*)0x7fff001fcf2e = 0x0;
    *(uint8_t*)0x7fff001fcf2d = 0x0;
    *(uint8_t*)0x7fff001fcf2c = 0x0;
    *(uint8_t*)0x7fff001fcf2b = 0x0;
    *(uint8_t*)0x7fff001fcf2a = 0x0;
    *(uint8_t*)0x7fff001fcf29 = 0x0;
    *(uint64_t*)0x7fff001fcf28 = v37768;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcf27 = 0x81;
    *(uint8_t*)0x7fff001fcf26 = 0xaf;
    *(uint8_t*)0x7fff001fcf25 = 0x6d;
    *(uint8_t*)0x7fff001fcf24 = 0xbf;
    *(uint8_t*)0x7fff001fcf23 = 0x49;
    *(uint8_t*)0x7fff001fcf22 = 0x21;
    *(uint8_t*)0x7fff001fcf21 = 0x46;
    *(uint64_t*)0x7fff001fcf20 = v37828;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fceff = 0x0;
    *(uint8_t*)0x7fff001fcefe = 0x0;
    *(uint8_t*)0x7fff001fcefd = 0x0;
    *(uint8_t*)0x7fff001fcefc = 0x1;
    *(uint8_t*)0x7fff001fcefb = 0x80;
    *(uint8_t*)0x7fff001fcefa = 0x3;
    *(uint8_t*)0x7fff001fcef9 = 0x2c;
    *(uint64_t*)0x7fff001fcef8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcef7 = 0x0;
    *(uint8_t*)0x7fff001fcef6 = 0x0;
    *(uint8_t*)0x7fff001fcef5 = 0x0;
    *(uint8_t*)0x7fff001fcef4 = 0x1;
    *(uint8_t*)0x7fff001fcef3 = 0x80;
    *(uint8_t*)0x7fff001fcef2 = 0x3;
    *(uint8_t*)0x7fff001fcef1 = 0x2b;
    *(uint64_t*)0x7fff001fcef0 = v38126;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fceef = 0x0;
    *(uint8_t*)0x7fff001fceee = 0x0;
    *(uint8_t*)0x7fff001fceed = 0x0;
    *(uint8_t*)0x7fff001fceec = 0x0;
    *(uint8_t*)0x7fff001fceeb = 0x0;
    *(uint8_t*)0x7fff001fceea = 0x0;
    *(uint8_t*)0x7fff001fcee9 = 0x0;
    *(uint64_t*)0x7fff001fcee8 = v38111;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcee7 = t584;
    *(uint8_t*)0x7fff001fcee6 = t585;
    *(uint8_t*)0x7fff001fcee5 = t586;
    *(uint8_t*)0x7fff001fcee4 = t587;
    *(uint8_t*)0x7fff001fcee3 = t588;
    *(uint8_t*)0x7fff001fcee2 = t589;
    *(uint8_t*)0x7fff001fcee1 = t590;
    *(uint64_t*)0x7fff001fcee0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcedf = 0x0;
    *(uint8_t*)0x7fff001fcede = 0x0;
    *(uint8_t*)0x7fff001fcedd = 0x0;
    *(uint8_t*)0x7fff001fcedc = 0x1;
    *(uint8_t*)0x7fff001fcedb = 0x80;
    *(uint8_t*)0x7fff001fceda = 0x18;
    *(uint8_t*)0x7fff001fced9 = 0x5f;
    *(uint64_t*)0x7fff001fced8 = v38142;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fced7 = 0x3d;
    *(uint8_t*)0x7fff001fced6 = 0xba;
    *(uint8_t*)0x7fff001fced5 = 0xe1;
    *(uint8_t*)0x7fff001fced4 = 0x58;
    *(uint8_t*)0x7fff001fced3 = 0x2e;
    *(uint8_t*)0x7fff001fced2 = 0x83;
    *(uint8_t*)0x7fff001fced1 = 0x6;
    *(uint64_t*)0x7fff001fced0 = v37990;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcecf = 0x0;
    *(uint8_t*)0x7fff001fcece = 0x0;
    *(uint8_t*)0x7fff001fcecd = 0x0;
    *(uint8_t*)0x7fff001fcecc = 0x0;
    *(uint8_t*)0x7fff001fcecb = 0x0;
    *(uint8_t*)0x7fff001fceca = 0x0;
    *(uint8_t*)0x7fff001fcec9 = 0x0;
    *(uint64_t*)0x7fff001fcec8 = v38036;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcec7 = 0x81;
    *(uint8_t*)0x7fff001fcec6 = 0xaf;
    *(uint8_t*)0x7fff001fcec5 = 0x6d;
    *(uint8_t*)0x7fff001fcec4 = 0xbf;
    *(uint8_t*)0x7fff001fcec3 = 0x49;
    *(uint8_t*)0x7fff001fcec2 = 0x21;
    *(uint8_t*)0x7fff001fcec1 = 0x46;
    *(uint64_t*)0x7fff001fcec0 = v38096;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fce9f = 0x0;
    *(uint8_t*)0x7fff001fce9e = 0x0;
    *(uint8_t*)0x7fff001fce9d = 0x0;
    *(uint8_t*)0x7fff001fce9c = 0x1;
    *(uint8_t*)0x7fff001fce9b = 0x80;
    *(uint8_t*)0x7fff001fce9a = 0x3;
    *(uint8_t*)0x7fff001fce99 = 0x2c;
    *(uint64_t*)0x7fff001fce98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fce97 = 0x0;
    *(uint8_t*)0x7fff001fce96 = 0x0;
    *(uint8_t*)0x7fff001fce95 = 0x0;
    *(uint8_t*)0x7fff001fce94 = 0x1;
    *(uint8_t*)0x7fff001fce93 = 0x80;
    *(uint8_t*)0x7fff001fce92 = 0x3;
    *(uint8_t*)0x7fff001fce91 = 0x2b;
    *(uint64_t*)0x7fff001fce90 = v38394;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fce8f = 0x0;
    *(uint8_t*)0x7fff001fce8e = 0x0;
    *(uint8_t*)0x7fff001fce8d = 0x0;
    *(uint8_t*)0x7fff001fce8c = 0x0;
    *(uint8_t*)0x7fff001fce8b = 0x0;
    *(uint8_t*)0x7fff001fce8a = 0x0;
    *(uint8_t*)0x7fff001fce89 = 0x0;
    *(uint64_t*)0x7fff001fce88 = v38379;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fce87 = t584;
    *(uint8_t*)0x7fff001fce86 = t585;
    *(uint8_t*)0x7fff001fce85 = t586;
    *(uint8_t*)0x7fff001fce84 = t587;
    *(uint8_t*)0x7fff001fce83 = t588;
    *(uint8_t*)0x7fff001fce82 = t589;
    *(uint8_t*)0x7fff001fce81 = t590;
    *(uint64_t*)0x7fff001fce80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fce7f = 0x0;
    *(uint8_t*)0x7fff001fce7e = 0x0;
    *(uint8_t*)0x7fff001fce7d = 0x0;
    *(uint8_t*)0x7fff001fce7c = 0x1;
    *(uint8_t*)0x7fff001fce7b = 0x80;
    *(uint8_t*)0x7fff001fce7a = 0x18;
    *(uint8_t*)0x7fff001fce79 = 0x5f;
    *(uint64_t*)0x7fff001fce78 = v38410;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fce77 = 0x3d;
    *(uint8_t*)0x7fff001fce76 = 0xba;
    *(uint8_t*)0x7fff001fce75 = 0xe1;
    *(uint8_t*)0x7fff001fce74 = 0x58;
    *(uint8_t*)0x7fff001fce73 = 0x2e;
    *(uint8_t*)0x7fff001fce72 = 0x83;
    *(uint8_t*)0x7fff001fce71 = 0x6;
    *(uint64_t*)0x7fff001fce70 = v38258;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fce6f = 0x0;
    *(uint8_t*)0x7fff001fce6e = 0x0;
    *(uint8_t*)0x7fff001fce6d = 0x0;
    *(uint8_t*)0x7fff001fce6c = 0x0;
    *(uint8_t*)0x7fff001fce6b = 0x0;
    *(uint8_t*)0x7fff001fce6a = 0x0;
    *(uint8_t*)0x7fff001fce69 = 0x0;
    *(uint64_t*)0x7fff001fce68 = v38304;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fce67 = 0x81;
    *(uint8_t*)0x7fff001fce66 = 0xaf;
    *(uint8_t*)0x7fff001fce65 = 0x6d;
    *(uint8_t*)0x7fff001fce64 = 0xbf;
    *(uint8_t*)0x7fff001fce63 = 0x49;
    *(uint8_t*)0x7fff001fce62 = 0x21;
    *(uint8_t*)0x7fff001fce61 = 0x46;
    *(uint64_t*)0x7fff001fce60 = v38364;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fce3f = 0x0;
    *(uint8_t*)0x7fff001fce3e = 0x0;
    *(uint8_t*)0x7fff001fce3d = 0x0;
    *(uint8_t*)0x7fff001fce3c = 0x1;
    *(uint8_t*)0x7fff001fce3b = 0x80;
    *(uint8_t*)0x7fff001fce3a = 0x3;
    *(uint8_t*)0x7fff001fce39 = 0x2c;
    *(uint64_t*)0x7fff001fce38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fce37 = 0x0;
    *(uint8_t*)0x7fff001fce36 = 0x0;
    *(uint8_t*)0x7fff001fce35 = 0x0;
    *(uint8_t*)0x7fff001fce34 = 0x1;
    *(uint8_t*)0x7fff001fce33 = 0x80;
    *(uint8_t*)0x7fff001fce32 = 0x3;
    *(uint8_t*)0x7fff001fce31 = 0x2b;
    *(uint64_t*)0x7fff001fce30 = v38662;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fce2f = 0x0;
    *(uint8_t*)0x7fff001fce2e = 0x0;
    *(uint8_t*)0x7fff001fce2d = 0x0;
    *(uint8_t*)0x7fff001fce2c = 0x0;
    *(uint8_t*)0x7fff001fce2b = 0x0;
    *(uint8_t*)0x7fff001fce2a = 0x0;
    *(uint8_t*)0x7fff001fce29 = 0x0;
    *(uint64_t*)0x7fff001fce28 = v38647;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fce27 = t584;
    *(uint8_t*)0x7fff001fce26 = t585;
    *(uint8_t*)0x7fff001fce25 = t586;
    *(uint8_t*)0x7fff001fce24 = t587;
    *(uint8_t*)0x7fff001fce23 = t588;
    *(uint8_t*)0x7fff001fce22 = t589;
    *(uint8_t*)0x7fff001fce21 = t590;
    *(uint64_t*)0x7fff001fce20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fce1f = 0x0;
    *(uint8_t*)0x7fff001fce1e = 0x0;
    *(uint8_t*)0x7fff001fce1d = 0x0;
    *(uint8_t*)0x7fff001fce1c = 0x1;
    *(uint8_t*)0x7fff001fce1b = 0x80;
    *(uint8_t*)0x7fff001fce1a = 0x18;
    *(uint8_t*)0x7fff001fce19 = 0x5f;
    *(uint64_t*)0x7fff001fce18 = v38678;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fce17 = 0x3d;
    *(uint8_t*)0x7fff001fce16 = 0xba;
    *(uint8_t*)0x7fff001fce15 = 0xe1;
    *(uint8_t*)0x7fff001fce14 = 0x58;
    *(uint8_t*)0x7fff001fce13 = 0x2e;
    *(uint8_t*)0x7fff001fce12 = 0x83;
    *(uint8_t*)0x7fff001fce11 = 0x6;
    *(uint64_t*)0x7fff001fce10 = v38526;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fce0f = 0x0;
    *(uint8_t*)0x7fff001fce0e = 0x0;
    *(uint8_t*)0x7fff001fce0d = 0x0;
    *(uint8_t*)0x7fff001fce0c = 0x0;
    *(uint8_t*)0x7fff001fce0b = 0x0;
    *(uint8_t*)0x7fff001fce0a = 0x0;
    *(uint8_t*)0x7fff001fce09 = 0x0;
    *(uint64_t*)0x7fff001fce08 = v38572;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fce07 = 0x81;
    *(uint8_t*)0x7fff001fce06 = 0xaf;
    *(uint8_t*)0x7fff001fce05 = 0x6d;
    *(uint8_t*)0x7fff001fce04 = 0xbf;
    *(uint8_t*)0x7fff001fce03 = 0x49;
    *(uint8_t*)0x7fff001fce02 = 0x21;
    *(uint8_t*)0x7fff001fce01 = 0x46;
    *(uint64_t*)0x7fff001fce00 = v38632;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcddf = 0x0;
    *(uint8_t*)0x7fff001fcdde = 0x0;
    *(uint8_t*)0x7fff001fcddd = 0x0;
    *(uint8_t*)0x7fff001fcddc = 0x1;
    *(uint8_t*)0x7fff001fcddb = 0x80;
    *(uint8_t*)0x7fff001fcdda = 0x3;
    *(uint8_t*)0x7fff001fcdd9 = 0x2c;
    *(uint64_t*)0x7fff001fcdd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcdd7 = 0x0;
    *(uint8_t*)0x7fff001fcdd6 = 0x0;
    *(uint8_t*)0x7fff001fcdd5 = 0x0;
    *(uint8_t*)0x7fff001fcdd4 = 0x1;
    *(uint8_t*)0x7fff001fcdd3 = 0x80;
    *(uint8_t*)0x7fff001fcdd2 = 0x3;
    *(uint8_t*)0x7fff001fcdd1 = 0x2b;
    *(uint64_t*)0x7fff001fcdd0 = v38930;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcdcf = 0x0;
    *(uint8_t*)0x7fff001fcdce = 0x0;
    *(uint8_t*)0x7fff001fcdcd = 0x0;
    *(uint8_t*)0x7fff001fcdcc = 0x0;
    *(uint8_t*)0x7fff001fcdcb = 0x0;
    *(uint8_t*)0x7fff001fcdca = 0x0;
    *(uint8_t*)0x7fff001fcdc9 = 0x0;
    *(uint64_t*)0x7fff001fcdc8 = v38915;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcdc7 = t584;
    *(uint8_t*)0x7fff001fcdc6 = t585;
    *(uint8_t*)0x7fff001fcdc5 = t586;
    *(uint8_t*)0x7fff001fcdc4 = t587;
    *(uint8_t*)0x7fff001fcdc3 = t588;
    *(uint8_t*)0x7fff001fcdc2 = t589;
    *(uint8_t*)0x7fff001fcdc1 = t590;
    *(uint64_t*)0x7fff001fcdc0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcdbf = 0x0;
    *(uint8_t*)0x7fff001fcdbe = 0x0;
    *(uint8_t*)0x7fff001fcdbd = 0x0;
    *(uint8_t*)0x7fff001fcdbc = 0x1;
    *(uint8_t*)0x7fff001fcdbb = 0x80;
    *(uint8_t*)0x7fff001fcdba = 0x18;
    *(uint8_t*)0x7fff001fcdb9 = 0x5f;
    *(uint64_t*)0x7fff001fcdb8 = v38946;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcdb7 = 0x3d;
    *(uint8_t*)0x7fff001fcdb6 = 0xba;
    *(uint8_t*)0x7fff001fcdb5 = 0xe1;
    *(uint8_t*)0x7fff001fcdb4 = 0x58;
    *(uint8_t*)0x7fff001fcdb3 = 0x2e;
    *(uint8_t*)0x7fff001fcdb2 = 0x83;
    *(uint8_t*)0x7fff001fcdb1 = 0x6;
    *(uint64_t*)0x7fff001fcdb0 = v38794;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcdaf = 0x0;
    *(uint8_t*)0x7fff001fcdae = 0x0;
    *(uint8_t*)0x7fff001fcdad = 0x0;
    *(uint8_t*)0x7fff001fcdac = 0x0;
    *(uint8_t*)0x7fff001fcdab = 0x0;
    *(uint8_t*)0x7fff001fcdaa = 0x0;
    *(uint8_t*)0x7fff001fcda9 = 0x0;
    *(uint64_t*)0x7fff001fcda8 = v38840;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcda7 = 0x81;
    *(uint8_t*)0x7fff001fcda6 = 0xaf;
    *(uint8_t*)0x7fff001fcda5 = 0x6d;
    *(uint8_t*)0x7fff001fcda4 = 0xbf;
    *(uint8_t*)0x7fff001fcda3 = 0x49;
    *(uint8_t*)0x7fff001fcda2 = 0x21;
    *(uint8_t*)0x7fff001fcda1 = 0x46;
    *(uint64_t*)0x7fff001fcda0 = v38900;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcd7f = 0x0;
    *(uint8_t*)0x7fff001fcd7e = 0x0;
    *(uint8_t*)0x7fff001fcd7d = 0x0;
    *(uint8_t*)0x7fff001fcd7c = 0x1;
    *(uint8_t*)0x7fff001fcd7b = 0x80;
    *(uint8_t*)0x7fff001fcd7a = 0x3;
    *(uint8_t*)0x7fff001fcd79 = 0x2c;
    *(uint64_t*)0x7fff001fcd78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcd77 = 0x0;
    *(uint8_t*)0x7fff001fcd76 = 0x0;
    *(uint8_t*)0x7fff001fcd75 = 0x0;
    *(uint8_t*)0x7fff001fcd74 = 0x1;
    *(uint8_t*)0x7fff001fcd73 = 0x80;
    *(uint8_t*)0x7fff001fcd72 = 0x3;
    *(uint8_t*)0x7fff001fcd71 = 0x2b;
    *(uint64_t*)0x7fff001fcd70 = v39198;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcd6f = 0x0;
    *(uint8_t*)0x7fff001fcd6e = 0x0;
    *(uint8_t*)0x7fff001fcd6d = 0x0;
    *(uint8_t*)0x7fff001fcd6c = 0x0;
    *(uint8_t*)0x7fff001fcd6b = 0x0;
    *(uint8_t*)0x7fff001fcd6a = 0x0;
    *(uint8_t*)0x7fff001fcd69 = 0x0;
    *(uint64_t*)0x7fff001fcd68 = v39183;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcd67 = t584;
    *(uint8_t*)0x7fff001fcd66 = t585;
    *(uint8_t*)0x7fff001fcd65 = t586;
    *(uint8_t*)0x7fff001fcd64 = t587;
    *(uint8_t*)0x7fff001fcd63 = t588;
    *(uint8_t*)0x7fff001fcd62 = t589;
    *(uint8_t*)0x7fff001fcd61 = t590;
    *(uint64_t*)0x7fff001fcd60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcd5f = 0x0;
    *(uint8_t*)0x7fff001fcd5e = 0x0;
    *(uint8_t*)0x7fff001fcd5d = 0x0;
    *(uint8_t*)0x7fff001fcd5c = 0x1;
    *(uint8_t*)0x7fff001fcd5b = 0x80;
    *(uint8_t*)0x7fff001fcd5a = 0x18;
    *(uint8_t*)0x7fff001fcd59 = 0x5f;
    *(uint64_t*)0x7fff001fcd58 = v39214;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcd57 = 0x3d;
    *(uint8_t*)0x7fff001fcd56 = 0xba;
    *(uint8_t*)0x7fff001fcd55 = 0xe1;
    *(uint8_t*)0x7fff001fcd54 = 0x58;
    *(uint8_t*)0x7fff001fcd53 = 0x2e;
    *(uint8_t*)0x7fff001fcd52 = 0x83;
    *(uint8_t*)0x7fff001fcd51 = 0x6;
    *(uint64_t*)0x7fff001fcd50 = v39062;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcd4f = 0x0;
    *(uint8_t*)0x7fff001fcd4e = 0x0;
    *(uint8_t*)0x7fff001fcd4d = 0x0;
    *(uint8_t*)0x7fff001fcd4c = 0x0;
    *(uint8_t*)0x7fff001fcd4b = 0x0;
    *(uint8_t*)0x7fff001fcd4a = 0x0;
    *(uint8_t*)0x7fff001fcd49 = 0x0;
    *(uint64_t*)0x7fff001fcd48 = v39108;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcd47 = 0x81;
    *(uint8_t*)0x7fff001fcd46 = 0xaf;
    *(uint8_t*)0x7fff001fcd45 = 0x6d;
    *(uint8_t*)0x7fff001fcd44 = 0xbf;
    *(uint8_t*)0x7fff001fcd43 = 0x49;
    *(uint8_t*)0x7fff001fcd42 = 0x21;
    *(uint8_t*)0x7fff001fcd41 = 0x46;
    *(uint64_t*)0x7fff001fcd40 = v39168;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcd1f = 0x0;
    *(uint8_t*)0x7fff001fcd1e = 0x0;
    *(uint8_t*)0x7fff001fcd1d = 0x0;
    *(uint8_t*)0x7fff001fcd1c = 0x1;
    *(uint8_t*)0x7fff001fcd1b = 0x80;
    *(uint8_t*)0x7fff001fcd1a = 0x3;
    *(uint8_t*)0x7fff001fcd19 = 0x2c;
    *(uint64_t*)0x7fff001fcd18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcd17 = 0x0;
    *(uint8_t*)0x7fff001fcd16 = 0x0;
    *(uint8_t*)0x7fff001fcd15 = 0x0;
    *(uint8_t*)0x7fff001fcd14 = 0x1;
    *(uint8_t*)0x7fff001fcd13 = 0x80;
    *(uint8_t*)0x7fff001fcd12 = 0x3;
    *(uint8_t*)0x7fff001fcd11 = 0x2b;
    *(uint64_t*)0x7fff001fcd10 = v39466;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcd0f = 0x0;
    *(uint8_t*)0x7fff001fcd0e = 0x0;
    *(uint8_t*)0x7fff001fcd0d = 0x0;
    *(uint8_t*)0x7fff001fcd0c = 0x0;
    *(uint8_t*)0x7fff001fcd0b = 0x0;
    *(uint8_t*)0x7fff001fcd0a = 0x0;
    *(uint8_t*)0x7fff001fcd09 = 0x0;
    *(uint64_t*)0x7fff001fcd08 = v39451;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcd07 = t584;
    *(uint8_t*)0x7fff001fcd06 = t585;
    *(uint8_t*)0x7fff001fcd05 = t586;
    *(uint8_t*)0x7fff001fcd04 = t587;
    *(uint8_t*)0x7fff001fcd03 = t588;
    *(uint8_t*)0x7fff001fcd02 = t589;
    *(uint8_t*)0x7fff001fcd01 = t590;
    *(uint64_t*)0x7fff001fcd00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fccff = 0x0;
    *(uint8_t*)0x7fff001fccfe = 0x0;
    *(uint8_t*)0x7fff001fccfd = 0x0;
    *(uint8_t*)0x7fff001fccfc = 0x1;
    *(uint8_t*)0x7fff001fccfb = 0x80;
    *(uint8_t*)0x7fff001fccfa = 0x18;
    *(uint8_t*)0x7fff001fccf9 = 0x5f;
    *(uint64_t*)0x7fff001fccf8 = v39482;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fccf7 = 0x3d;
    *(uint8_t*)0x7fff001fccf6 = 0xba;
    *(uint8_t*)0x7fff001fccf5 = 0xe1;
    *(uint8_t*)0x7fff001fccf4 = 0x58;
    *(uint8_t*)0x7fff001fccf3 = 0x2e;
    *(uint8_t*)0x7fff001fccf2 = 0x83;
    *(uint8_t*)0x7fff001fccf1 = 0x6;
    *(uint64_t*)0x7fff001fccf0 = v39330;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fccef = 0x0;
    *(uint8_t*)0x7fff001fccee = 0x0;
    *(uint8_t*)0x7fff001fcced = 0x0;
    *(uint8_t*)0x7fff001fccec = 0x0;
    *(uint8_t*)0x7fff001fcceb = 0x0;
    *(uint8_t*)0x7fff001fccea = 0x0;
    *(uint8_t*)0x7fff001fcce9 = 0x0;
    *(uint64_t*)0x7fff001fcce8 = v39376;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcce7 = 0x81;
    *(uint8_t*)0x7fff001fcce6 = 0xaf;
    *(uint8_t*)0x7fff001fcce5 = 0x6d;
    *(uint8_t*)0x7fff001fcce4 = 0xbf;
    *(uint8_t*)0x7fff001fcce3 = 0x49;
    *(uint8_t*)0x7fff001fcce2 = 0x21;
    *(uint8_t*)0x7fff001fcce1 = 0x46;
    *(uint64_t*)0x7fff001fcce0 = v39436;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fccbf = 0x0;
    *(uint8_t*)0x7fff001fccbe = 0x0;
    *(uint8_t*)0x7fff001fccbd = 0x0;
    *(uint8_t*)0x7fff001fccbc = 0x1;
    *(uint8_t*)0x7fff001fccbb = 0x80;
    *(uint8_t*)0x7fff001fccba = 0x3;
    *(uint8_t*)0x7fff001fccb9 = 0x2c;
    *(uint64_t*)0x7fff001fccb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fccb7 = 0x0;
    *(uint8_t*)0x7fff001fccb6 = 0x0;
    *(uint8_t*)0x7fff001fccb5 = 0x0;
    *(uint8_t*)0x7fff001fccb4 = 0x1;
    *(uint8_t*)0x7fff001fccb3 = 0x80;
    *(uint8_t*)0x7fff001fccb2 = 0x3;
    *(uint8_t*)0x7fff001fccb1 = 0x2b;
    *(uint64_t*)0x7fff001fccb0 = v39734;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fccaf = 0x0;
    *(uint8_t*)0x7fff001fccae = 0x0;
    *(uint8_t*)0x7fff001fccad = 0x0;
    *(uint8_t*)0x7fff001fccac = 0x0;
    *(uint8_t*)0x7fff001fccab = 0x0;
    *(uint8_t*)0x7fff001fccaa = 0x0;
    *(uint8_t*)0x7fff001fcca9 = 0x0;
    *(uint64_t*)0x7fff001fcca8 = v39719;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcca7 = t584;
    *(uint8_t*)0x7fff001fcca6 = t585;
    *(uint8_t*)0x7fff001fcca5 = t586;
    *(uint8_t*)0x7fff001fcca4 = t587;
    *(uint8_t*)0x7fff001fcca3 = t588;
    *(uint8_t*)0x7fff001fcca2 = t589;
    *(uint8_t*)0x7fff001fcca1 = t590;
    *(uint64_t*)0x7fff001fcca0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcc9f = 0x0;
    *(uint8_t*)0x7fff001fcc9e = 0x0;
    *(uint8_t*)0x7fff001fcc9d = 0x0;
    *(uint8_t*)0x7fff001fcc9c = 0x1;
    *(uint8_t*)0x7fff001fcc9b = 0x80;
    *(uint8_t*)0x7fff001fcc9a = 0x18;
    *(uint8_t*)0x7fff001fcc99 = 0x5f;
    *(uint64_t*)0x7fff001fcc98 = v39750;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcc97 = 0x3d;
    *(uint8_t*)0x7fff001fcc96 = 0xba;
    *(uint8_t*)0x7fff001fcc95 = 0xe1;
    *(uint8_t*)0x7fff001fcc94 = 0x58;
    *(uint8_t*)0x7fff001fcc93 = 0x2e;
    *(uint8_t*)0x7fff001fcc92 = 0x83;
    *(uint8_t*)0x7fff001fcc91 = 0x6;
    *(uint64_t*)0x7fff001fcc90 = v39598;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcc8f = 0x0;
    *(uint8_t*)0x7fff001fcc8e = 0x0;
    *(uint8_t*)0x7fff001fcc8d = 0x0;
    *(uint8_t*)0x7fff001fcc8c = 0x0;
    *(uint8_t*)0x7fff001fcc8b = 0x0;
    *(uint8_t*)0x7fff001fcc8a = 0x0;
    *(uint8_t*)0x7fff001fcc89 = 0x0;
    *(uint64_t*)0x7fff001fcc88 = v39644;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcc87 = 0x81;
    *(uint8_t*)0x7fff001fcc86 = 0xaf;
    *(uint8_t*)0x7fff001fcc85 = 0x6d;
    *(uint8_t*)0x7fff001fcc84 = 0xbf;
    *(uint8_t*)0x7fff001fcc83 = 0x49;
    *(uint8_t*)0x7fff001fcc82 = 0x21;
    *(uint8_t*)0x7fff001fcc81 = 0x46;
    *(uint64_t*)0x7fff001fcc80 = v39704;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcc5f = 0x0;
    *(uint8_t*)0x7fff001fcc5e = 0x0;
    *(uint8_t*)0x7fff001fcc5d = 0x0;
    *(uint8_t*)0x7fff001fcc5c = 0x1;
    *(uint8_t*)0x7fff001fcc5b = 0x80;
    *(uint8_t*)0x7fff001fcc5a = 0x3;
    *(uint8_t*)0x7fff001fcc59 = 0x2c;
    *(uint64_t*)0x7fff001fcc58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcc57 = 0x0;
    *(uint8_t*)0x7fff001fcc56 = 0x0;
    *(uint8_t*)0x7fff001fcc55 = 0x0;
    *(uint8_t*)0x7fff001fcc54 = 0x1;
    *(uint8_t*)0x7fff001fcc53 = 0x80;
    *(uint8_t*)0x7fff001fcc52 = 0x3;
    *(uint8_t*)0x7fff001fcc51 = 0x2b;
    *(uint64_t*)0x7fff001fcc50 = v40002;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcc4f = 0x0;
    *(uint8_t*)0x7fff001fcc4e = 0x0;
    *(uint8_t*)0x7fff001fcc4d = 0x0;
    *(uint8_t*)0x7fff001fcc4c = 0x0;
    *(uint8_t*)0x7fff001fcc4b = 0x0;
    *(uint8_t*)0x7fff001fcc4a = 0x0;
    *(uint8_t*)0x7fff001fcc49 = 0x0;
    *(uint64_t*)0x7fff001fcc48 = v39987;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcc47 = t584;
    *(uint8_t*)0x7fff001fcc46 = t585;
    *(uint8_t*)0x7fff001fcc45 = t586;
    *(uint8_t*)0x7fff001fcc44 = t587;
    *(uint8_t*)0x7fff001fcc43 = t588;
    *(uint8_t*)0x7fff001fcc42 = t589;
    *(uint8_t*)0x7fff001fcc41 = t590;
    *(uint64_t*)0x7fff001fcc40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcc3f = 0x0;
    *(uint8_t*)0x7fff001fcc3e = 0x0;
    *(uint8_t*)0x7fff001fcc3d = 0x0;
    *(uint8_t*)0x7fff001fcc3c = 0x1;
    *(uint8_t*)0x7fff001fcc3b = 0x80;
    *(uint8_t*)0x7fff001fcc3a = 0x18;
    *(uint8_t*)0x7fff001fcc39 = 0x5f;
    *(uint64_t*)0x7fff001fcc38 = v40018;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcc37 = 0x3d;
    *(uint8_t*)0x7fff001fcc36 = 0xba;
    *(uint8_t*)0x7fff001fcc35 = 0xe1;
    *(uint8_t*)0x7fff001fcc34 = 0x58;
    *(uint8_t*)0x7fff001fcc33 = 0x2e;
    *(uint8_t*)0x7fff001fcc32 = 0x83;
    *(uint8_t*)0x7fff001fcc31 = 0x6;
    *(uint64_t*)0x7fff001fcc30 = v39866;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcc2f = 0x0;
    *(uint8_t*)0x7fff001fcc2e = 0x0;
    *(uint8_t*)0x7fff001fcc2d = 0x0;
    *(uint8_t*)0x7fff001fcc2c = 0x0;
    *(uint8_t*)0x7fff001fcc2b = 0x0;
    *(uint8_t*)0x7fff001fcc2a = 0x0;
    *(uint8_t*)0x7fff001fcc29 = 0x0;
    *(uint64_t*)0x7fff001fcc28 = v39912;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcc27 = 0x81;
    *(uint8_t*)0x7fff001fcc26 = 0xaf;
    *(uint8_t*)0x7fff001fcc25 = 0x6d;
    *(uint8_t*)0x7fff001fcc24 = 0xbf;
    *(uint8_t*)0x7fff001fcc23 = 0x49;
    *(uint8_t*)0x7fff001fcc22 = 0x21;
    *(uint8_t*)0x7fff001fcc21 = 0x46;
    *(uint64_t*)0x7fff001fcc20 = v39972;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcbff = 0x0;
    *(uint8_t*)0x7fff001fcbfe = 0x0;
    *(uint8_t*)0x7fff001fcbfd = 0x0;
    *(uint8_t*)0x7fff001fcbfc = 0x1;
    *(uint8_t*)0x7fff001fcbfb = 0x80;
    *(uint8_t*)0x7fff001fcbfa = 0x3;
    *(uint8_t*)0x7fff001fcbf9 = 0x2c;
    *(uint64_t*)0x7fff001fcbf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcbf7 = 0x0;
    *(uint8_t*)0x7fff001fcbf6 = 0x0;
    *(uint8_t*)0x7fff001fcbf5 = 0x0;
    *(uint8_t*)0x7fff001fcbf4 = 0x1;
    *(uint8_t*)0x7fff001fcbf3 = 0x80;
    *(uint8_t*)0x7fff001fcbf2 = 0x3;
    *(uint8_t*)0x7fff001fcbf1 = 0x2b;
    *(uint64_t*)0x7fff001fcbf0 = v40270;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcbef = 0x0;
    *(uint8_t*)0x7fff001fcbee = 0x0;
    *(uint8_t*)0x7fff001fcbed = 0x0;
    *(uint8_t*)0x7fff001fcbec = 0x0;
    *(uint8_t*)0x7fff001fcbeb = 0x0;
    *(uint8_t*)0x7fff001fcbea = 0x0;
    *(uint8_t*)0x7fff001fcbe9 = 0x0;
    *(uint64_t*)0x7fff001fcbe8 = v40255;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcbe7 = t584;
    *(uint8_t*)0x7fff001fcbe6 = t585;
    *(uint8_t*)0x7fff001fcbe5 = t586;
    *(uint8_t*)0x7fff001fcbe4 = t587;
    *(uint8_t*)0x7fff001fcbe3 = t588;
    *(uint8_t*)0x7fff001fcbe2 = t589;
    *(uint8_t*)0x7fff001fcbe1 = t590;
    *(uint64_t*)0x7fff001fcbe0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcbdf = 0x0;
    *(uint8_t*)0x7fff001fcbde = 0x0;
    *(uint8_t*)0x7fff001fcbdd = 0x0;
    *(uint8_t*)0x7fff001fcbdc = 0x1;
    *(uint8_t*)0x7fff001fcbdb = 0x80;
    *(uint8_t*)0x7fff001fcbda = 0x18;
    *(uint8_t*)0x7fff001fcbd9 = 0x5f;
    *(uint64_t*)0x7fff001fcbd8 = v40286;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcbd7 = 0x3d;
    *(uint8_t*)0x7fff001fcbd6 = 0xba;
    *(uint8_t*)0x7fff001fcbd5 = 0xe1;
    *(uint8_t*)0x7fff001fcbd4 = 0x58;
    *(uint8_t*)0x7fff001fcbd3 = 0x2e;
    *(uint8_t*)0x7fff001fcbd2 = 0x83;
    *(uint8_t*)0x7fff001fcbd1 = 0x6;
    *(uint64_t*)0x7fff001fcbd0 = v40134;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcbcf = 0x0;
    *(uint8_t*)0x7fff001fcbce = 0x0;
    *(uint8_t*)0x7fff001fcbcd = 0x0;
    *(uint8_t*)0x7fff001fcbcc = 0x0;
    *(uint8_t*)0x7fff001fcbcb = 0x0;
    *(uint8_t*)0x7fff001fcbca = 0x0;
    *(uint8_t*)0x7fff001fcbc9 = 0x0;
    *(uint64_t*)0x7fff001fcbc8 = v40180;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcbc7 = 0x81;
    *(uint8_t*)0x7fff001fcbc6 = 0xaf;
    *(uint8_t*)0x7fff001fcbc5 = 0x6d;
    *(uint8_t*)0x7fff001fcbc4 = 0xbf;
    *(uint8_t*)0x7fff001fcbc3 = 0x49;
    *(uint8_t*)0x7fff001fcbc2 = 0x21;
    *(uint8_t*)0x7fff001fcbc1 = 0x46;
    *(uint64_t*)0x7fff001fcbc0 = v40240;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcb9f = 0x0;
    *(uint8_t*)0x7fff001fcb9e = 0x0;
    *(uint8_t*)0x7fff001fcb9d = 0x0;
    *(uint8_t*)0x7fff001fcb9c = 0x1;
    *(uint8_t*)0x7fff001fcb9b = 0x80;
    *(uint8_t*)0x7fff001fcb9a = 0x3;
    *(uint8_t*)0x7fff001fcb99 = 0x2c;
    *(uint64_t*)0x7fff001fcb98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcb97 = 0x0;
    *(uint8_t*)0x7fff001fcb96 = 0x0;
    *(uint8_t*)0x7fff001fcb95 = 0x0;
    *(uint8_t*)0x7fff001fcb94 = 0x1;
    *(uint8_t*)0x7fff001fcb93 = 0x80;
    *(uint8_t*)0x7fff001fcb92 = 0x3;
    *(uint8_t*)0x7fff001fcb91 = 0x2b;
    *(uint64_t*)0x7fff001fcb90 = v40538;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcb8f = 0x0;
    *(uint8_t*)0x7fff001fcb8e = 0x0;
    *(uint8_t*)0x7fff001fcb8d = 0x0;
    *(uint8_t*)0x7fff001fcb8c = 0x0;
    *(uint8_t*)0x7fff001fcb8b = 0x0;
    *(uint8_t*)0x7fff001fcb8a = 0x0;
    *(uint8_t*)0x7fff001fcb89 = 0x0;
    *(uint64_t*)0x7fff001fcb88 = v40523;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcb87 = t584;
    *(uint8_t*)0x7fff001fcb86 = t585;
    *(uint8_t*)0x7fff001fcb85 = t586;
    *(uint8_t*)0x7fff001fcb84 = t587;
    *(uint8_t*)0x7fff001fcb83 = t588;
    *(uint8_t*)0x7fff001fcb82 = t589;
    *(uint8_t*)0x7fff001fcb81 = t590;
    *(uint64_t*)0x7fff001fcb80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcb7f = 0x0;
    *(uint8_t*)0x7fff001fcb7e = 0x0;
    *(uint8_t*)0x7fff001fcb7d = 0x0;
    *(uint8_t*)0x7fff001fcb7c = 0x1;
    *(uint8_t*)0x7fff001fcb7b = 0x80;
    *(uint8_t*)0x7fff001fcb7a = 0x18;
    *(uint8_t*)0x7fff001fcb79 = 0x5f;
    *(uint64_t*)0x7fff001fcb78 = v40554;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcb77 = 0x3d;
    *(uint8_t*)0x7fff001fcb76 = 0xba;
    *(uint8_t*)0x7fff001fcb75 = 0xe1;
    *(uint8_t*)0x7fff001fcb74 = 0x58;
    *(uint8_t*)0x7fff001fcb73 = 0x2e;
    *(uint8_t*)0x7fff001fcb72 = 0x83;
    *(uint8_t*)0x7fff001fcb71 = 0x6;
    *(uint64_t*)0x7fff001fcb70 = v40402;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcb6f = 0x0;
    *(uint8_t*)0x7fff001fcb6e = 0x0;
    *(uint8_t*)0x7fff001fcb6d = 0x0;
    *(uint8_t*)0x7fff001fcb6c = 0x0;
    *(uint8_t*)0x7fff001fcb6b = 0x0;
    *(uint8_t*)0x7fff001fcb6a = 0x0;
    *(uint8_t*)0x7fff001fcb69 = 0x0;
    *(uint64_t*)0x7fff001fcb68 = v40448;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcb67 = 0x81;
    *(uint8_t*)0x7fff001fcb66 = 0xaf;
    *(uint8_t*)0x7fff001fcb65 = 0x6d;
    *(uint8_t*)0x7fff001fcb64 = 0xbf;
    *(uint8_t*)0x7fff001fcb63 = 0x49;
    *(uint8_t*)0x7fff001fcb62 = 0x21;
    *(uint8_t*)0x7fff001fcb61 = 0x46;
    *(uint64_t*)0x7fff001fcb60 = v40508;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcb3f = 0x0;
    *(uint8_t*)0x7fff001fcb3e = 0x0;
    *(uint8_t*)0x7fff001fcb3d = 0x0;
    *(uint8_t*)0x7fff001fcb3c = 0x1;
    *(uint8_t*)0x7fff001fcb3b = 0x80;
    *(uint8_t*)0x7fff001fcb3a = 0x3;
    *(uint8_t*)0x7fff001fcb39 = 0x2c;
    *(uint64_t*)0x7fff001fcb38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcb37 = 0x0;
    *(uint8_t*)0x7fff001fcb36 = 0x0;
    *(uint8_t*)0x7fff001fcb35 = 0x0;
    *(uint8_t*)0x7fff001fcb34 = 0x1;
    *(uint8_t*)0x7fff001fcb33 = 0x80;
    *(uint8_t*)0x7fff001fcb32 = 0x3;
    *(uint8_t*)0x7fff001fcb31 = 0x2b;
    *(uint64_t*)0x7fff001fcb30 = v40806;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcb2f = 0x0;
    *(uint8_t*)0x7fff001fcb2e = 0x0;
    *(uint8_t*)0x7fff001fcb2d = 0x0;
    *(uint8_t*)0x7fff001fcb2c = 0x0;
    *(uint8_t*)0x7fff001fcb2b = 0x0;
    *(uint8_t*)0x7fff001fcb2a = 0x0;
    *(uint8_t*)0x7fff001fcb29 = 0x0;
    *(uint64_t*)0x7fff001fcb28 = v40791;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcb27 = t584;
    *(uint8_t*)0x7fff001fcb26 = t585;
    *(uint8_t*)0x7fff001fcb25 = t586;
    *(uint8_t*)0x7fff001fcb24 = t587;
    *(uint8_t*)0x7fff001fcb23 = t588;
    *(uint8_t*)0x7fff001fcb22 = t589;
    *(uint8_t*)0x7fff001fcb21 = t590;
    *(uint64_t*)0x7fff001fcb20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcb1f = 0x0;
    *(uint8_t*)0x7fff001fcb1e = 0x0;
    *(uint8_t*)0x7fff001fcb1d = 0x0;
    *(uint8_t*)0x7fff001fcb1c = 0x1;
    *(uint8_t*)0x7fff001fcb1b = 0x80;
    *(uint8_t*)0x7fff001fcb1a = 0x18;
    *(uint8_t*)0x7fff001fcb19 = 0x5f;
    *(uint64_t*)0x7fff001fcb18 = v40822;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcb17 = 0x3d;
    *(uint8_t*)0x7fff001fcb16 = 0xba;
    *(uint8_t*)0x7fff001fcb15 = 0xe1;
    *(uint8_t*)0x7fff001fcb14 = 0x58;
    *(uint8_t*)0x7fff001fcb13 = 0x2e;
    *(uint8_t*)0x7fff001fcb12 = 0x83;
    *(uint8_t*)0x7fff001fcb11 = 0x6;
    *(uint64_t*)0x7fff001fcb10 = v40670;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcb0f = 0x0;
    *(uint8_t*)0x7fff001fcb0e = 0x0;
    *(uint8_t*)0x7fff001fcb0d = 0x0;
    *(uint8_t*)0x7fff001fcb0c = 0x0;
    *(uint8_t*)0x7fff001fcb0b = 0x0;
    *(uint8_t*)0x7fff001fcb0a = 0x0;
    *(uint8_t*)0x7fff001fcb09 = 0x0;
    *(uint64_t*)0x7fff001fcb08 = v40716;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcb07 = 0x81;
    *(uint8_t*)0x7fff001fcb06 = 0xaf;
    *(uint8_t*)0x7fff001fcb05 = 0x6d;
    *(uint8_t*)0x7fff001fcb04 = 0xbf;
    *(uint8_t*)0x7fff001fcb03 = 0x49;
    *(uint8_t*)0x7fff001fcb02 = 0x21;
    *(uint8_t*)0x7fff001fcb01 = 0x46;
    *(uint64_t*)0x7fff001fcb00 = v40776;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcadf = 0x0;
    *(uint8_t*)0x7fff001fcade = 0x0;
    *(uint8_t*)0x7fff001fcadd = 0x0;
    *(uint8_t*)0x7fff001fcadc = 0x1;
    *(uint8_t*)0x7fff001fcadb = 0x80;
    *(uint8_t*)0x7fff001fcada = 0x3;
    *(uint8_t*)0x7fff001fcad9 = 0x2c;
    *(uint64_t*)0x7fff001fcad8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcad7 = 0x0;
    *(uint8_t*)0x7fff001fcad6 = 0x0;
    *(uint8_t*)0x7fff001fcad5 = 0x0;
    *(uint8_t*)0x7fff001fcad4 = 0x1;
    *(uint8_t*)0x7fff001fcad3 = 0x80;
    *(uint8_t*)0x7fff001fcad2 = 0x3;
    *(uint8_t*)0x7fff001fcad1 = 0x2b;
    *(uint64_t*)0x7fff001fcad0 = v41074;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcacf = 0x0;
    *(uint8_t*)0x7fff001fcace = 0x0;
    *(uint8_t*)0x7fff001fcacd = 0x0;
    *(uint8_t*)0x7fff001fcacc = 0x0;
    *(uint8_t*)0x7fff001fcacb = 0x0;
    *(uint8_t*)0x7fff001fcaca = 0x0;
    *(uint8_t*)0x7fff001fcac9 = 0x0;
    *(uint64_t*)0x7fff001fcac8 = v41059;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcac7 = t584;
    *(uint8_t*)0x7fff001fcac6 = t585;
    *(uint8_t*)0x7fff001fcac5 = t586;
    *(uint8_t*)0x7fff001fcac4 = t587;
    *(uint8_t*)0x7fff001fcac3 = t588;
    *(uint8_t*)0x7fff001fcac2 = t589;
    *(uint8_t*)0x7fff001fcac1 = t590;
    *(uint64_t*)0x7fff001fcac0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcabf = 0x0;
    *(uint8_t*)0x7fff001fcabe = 0x0;
    *(uint8_t*)0x7fff001fcabd = 0x0;
    *(uint8_t*)0x7fff001fcabc = 0x1;
    *(uint8_t*)0x7fff001fcabb = 0x80;
    *(uint8_t*)0x7fff001fcaba = 0x18;
    *(uint8_t*)0x7fff001fcab9 = 0x5f;
    *(uint64_t*)0x7fff001fcab8 = v41090;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcab7 = 0x3d;
    *(uint8_t*)0x7fff001fcab6 = 0xba;
    *(uint8_t*)0x7fff001fcab5 = 0xe1;
    *(uint8_t*)0x7fff001fcab4 = 0x58;
    *(uint8_t*)0x7fff001fcab3 = 0x2e;
    *(uint8_t*)0x7fff001fcab2 = 0x83;
    *(uint8_t*)0x7fff001fcab1 = 0x6;
    *(uint64_t*)0x7fff001fcab0 = v40938;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcaaf = 0x0;
    *(uint8_t*)0x7fff001fcaae = 0x0;
    *(uint8_t*)0x7fff001fcaad = 0x0;
    *(uint8_t*)0x7fff001fcaac = 0x0;
    *(uint8_t*)0x7fff001fcaab = 0x0;
    *(uint8_t*)0x7fff001fcaaa = 0x0;
    *(uint8_t*)0x7fff001fcaa9 = 0x0;
    *(uint64_t*)0x7fff001fcaa8 = v40984;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcaa7 = 0x81;
    *(uint8_t*)0x7fff001fcaa6 = 0xaf;
    *(uint8_t*)0x7fff001fcaa5 = 0x6d;
    *(uint8_t*)0x7fff001fcaa4 = 0xbf;
    *(uint8_t*)0x7fff001fcaa3 = 0x49;
    *(uint8_t*)0x7fff001fcaa2 = 0x21;
    *(uint8_t*)0x7fff001fcaa1 = 0x46;
    *(uint64_t*)0x7fff001fcaa0 = v41044;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fca7f = 0x0;
    *(uint8_t*)0x7fff001fca7e = 0x0;
    *(uint8_t*)0x7fff001fca7d = 0x0;
    *(uint8_t*)0x7fff001fca7c = 0x1;
    *(uint8_t*)0x7fff001fca7b = 0x80;
    *(uint8_t*)0x7fff001fca7a = 0x3;
    *(uint8_t*)0x7fff001fca79 = 0x2c;
    *(uint64_t*)0x7fff001fca78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fca77 = 0x0;
    *(uint8_t*)0x7fff001fca76 = 0x0;
    *(uint8_t*)0x7fff001fca75 = 0x0;
    *(uint8_t*)0x7fff001fca74 = 0x1;
    *(uint8_t*)0x7fff001fca73 = 0x80;
    *(uint8_t*)0x7fff001fca72 = 0x3;
    *(uint8_t*)0x7fff001fca71 = 0x2b;
    *(uint64_t*)0x7fff001fca70 = v41342;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fca6f = 0x0;
    *(uint8_t*)0x7fff001fca6e = 0x0;
    *(uint8_t*)0x7fff001fca6d = 0x0;
    *(uint8_t*)0x7fff001fca6c = 0x0;
    *(uint8_t*)0x7fff001fca6b = 0x0;
    *(uint8_t*)0x7fff001fca6a = 0x0;
    *(uint8_t*)0x7fff001fca69 = 0x0;
    *(uint64_t*)0x7fff001fca68 = v41327;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fca67 = t584;
    *(uint8_t*)0x7fff001fca66 = t585;
    *(uint8_t*)0x7fff001fca65 = t586;
    *(uint8_t*)0x7fff001fca64 = t587;
    *(uint8_t*)0x7fff001fca63 = t588;
    *(uint8_t*)0x7fff001fca62 = t589;
    *(uint8_t*)0x7fff001fca61 = t590;
    *(uint64_t*)0x7fff001fca60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fca5f = 0x0;
    *(uint8_t*)0x7fff001fca5e = 0x0;
    *(uint8_t*)0x7fff001fca5d = 0x0;
    *(uint8_t*)0x7fff001fca5c = 0x1;
    *(uint8_t*)0x7fff001fca5b = 0x80;
    *(uint8_t*)0x7fff001fca5a = 0x18;
    *(uint8_t*)0x7fff001fca59 = 0x5f;
    *(uint64_t*)0x7fff001fca58 = v41358;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fca57 = 0x3d;
    *(uint8_t*)0x7fff001fca56 = 0xba;
    *(uint8_t*)0x7fff001fca55 = 0xe1;
    *(uint8_t*)0x7fff001fca54 = 0x58;
    *(uint8_t*)0x7fff001fca53 = 0x2e;
    *(uint8_t*)0x7fff001fca52 = 0x83;
    *(uint8_t*)0x7fff001fca51 = 0x6;
    *(uint64_t*)0x7fff001fca50 = v41206;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fca4f = 0x0;
    *(uint8_t*)0x7fff001fca4e = 0x0;
    *(uint8_t*)0x7fff001fca4d = 0x0;
    *(uint8_t*)0x7fff001fca4c = 0x0;
    *(uint8_t*)0x7fff001fca4b = 0x0;
    *(uint8_t*)0x7fff001fca4a = 0x0;
    *(uint8_t*)0x7fff001fca49 = 0x0;
    *(uint64_t*)0x7fff001fca48 = v41252;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fca47 = 0x81;
    *(uint8_t*)0x7fff001fca46 = 0xaf;
    *(uint8_t*)0x7fff001fca45 = 0x6d;
    *(uint8_t*)0x7fff001fca44 = 0xbf;
    *(uint8_t*)0x7fff001fca43 = 0x49;
    *(uint8_t*)0x7fff001fca42 = 0x21;
    *(uint8_t*)0x7fff001fca41 = 0x46;
    *(uint64_t*)0x7fff001fca40 = v41312;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fca1f = 0x0;
    *(uint8_t*)0x7fff001fca1e = 0x0;
    *(uint8_t*)0x7fff001fca1d = 0x0;
    *(uint8_t*)0x7fff001fca1c = 0x1;
    *(uint8_t*)0x7fff001fca1b = 0x80;
    *(uint8_t*)0x7fff001fca1a = 0x3;
    *(uint8_t*)0x7fff001fca19 = 0x2c;
    *(uint64_t*)0x7fff001fca18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fca17 = 0x0;
    *(uint8_t*)0x7fff001fca16 = 0x0;
    *(uint8_t*)0x7fff001fca15 = 0x0;
    *(uint8_t*)0x7fff001fca14 = 0x1;
    *(uint8_t*)0x7fff001fca13 = 0x80;
    *(uint8_t*)0x7fff001fca12 = 0x3;
    *(uint8_t*)0x7fff001fca11 = 0x2b;
    *(uint64_t*)0x7fff001fca10 = v41610;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fca0f = 0x0;
    *(uint8_t*)0x7fff001fca0e = 0x0;
    *(uint8_t*)0x7fff001fca0d = 0x0;
    *(uint8_t*)0x7fff001fca0c = 0x0;
    *(uint8_t*)0x7fff001fca0b = 0x0;
    *(uint8_t*)0x7fff001fca0a = 0x0;
    *(uint8_t*)0x7fff001fca09 = 0x0;
    *(uint64_t*)0x7fff001fca08 = v41595;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fca07 = t584;
    *(uint8_t*)0x7fff001fca06 = t585;
    *(uint8_t*)0x7fff001fca05 = t586;
    *(uint8_t*)0x7fff001fca04 = t587;
    *(uint8_t*)0x7fff001fca03 = t588;
    *(uint8_t*)0x7fff001fca02 = t589;
    *(uint8_t*)0x7fff001fca01 = t590;
    *(uint64_t*)0x7fff001fca00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc9ff = 0x0;
    *(uint8_t*)0x7fff001fc9fe = 0x0;
    *(uint8_t*)0x7fff001fc9fd = 0x0;
    *(uint8_t*)0x7fff001fc9fc = 0x1;
    *(uint8_t*)0x7fff001fc9fb = 0x80;
    *(uint8_t*)0x7fff001fc9fa = 0x18;
    *(uint8_t*)0x7fff001fc9f9 = 0x5f;
    *(uint64_t*)0x7fff001fc9f8 = v41626;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc9f7 = 0x3d;
    *(uint8_t*)0x7fff001fc9f6 = 0xba;
    *(uint8_t*)0x7fff001fc9f5 = 0xe1;
    *(uint8_t*)0x7fff001fc9f4 = 0x58;
    *(uint8_t*)0x7fff001fc9f3 = 0x2e;
    *(uint8_t*)0x7fff001fc9f2 = 0x83;
    *(uint8_t*)0x7fff001fc9f1 = 0x6;
    *(uint64_t*)0x7fff001fc9f0 = v41474;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc9ef = 0x0;
    *(uint8_t*)0x7fff001fc9ee = 0x0;
    *(uint8_t*)0x7fff001fc9ed = 0x0;
    *(uint8_t*)0x7fff001fc9ec = 0x0;
    *(uint8_t*)0x7fff001fc9eb = 0x0;
    *(uint8_t*)0x7fff001fc9ea = 0x0;
    *(uint8_t*)0x7fff001fc9e9 = 0x0;
    *(uint64_t*)0x7fff001fc9e8 = v41520;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc9e7 = 0x81;
    *(uint8_t*)0x7fff001fc9e6 = 0xaf;
    *(uint8_t*)0x7fff001fc9e5 = 0x6d;
    *(uint8_t*)0x7fff001fc9e4 = 0xbf;
    *(uint8_t*)0x7fff001fc9e3 = 0x49;
    *(uint8_t*)0x7fff001fc9e2 = 0x21;
    *(uint8_t*)0x7fff001fc9e1 = 0x46;
    *(uint64_t*)0x7fff001fc9e0 = v41580;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc9bf = 0x0;
    *(uint8_t*)0x7fff001fc9be = 0x0;
    *(uint8_t*)0x7fff001fc9bd = 0x0;
    *(uint8_t*)0x7fff001fc9bc = 0x1;
    *(uint8_t*)0x7fff001fc9bb = 0x80;
    *(uint8_t*)0x7fff001fc9ba = 0x3;
    *(uint8_t*)0x7fff001fc9b9 = 0x2c;
    *(uint64_t*)0x7fff001fc9b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc9b7 = 0x0;
    *(uint8_t*)0x7fff001fc9b6 = 0x0;
    *(uint8_t*)0x7fff001fc9b5 = 0x0;
    *(uint8_t*)0x7fff001fc9b4 = 0x1;
    *(uint8_t*)0x7fff001fc9b3 = 0x80;
    *(uint8_t*)0x7fff001fc9b2 = 0x3;
    *(uint8_t*)0x7fff001fc9b1 = 0x2b;
    *(uint64_t*)0x7fff001fc9b0 = v41878;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc9af = 0x0;
    *(uint8_t*)0x7fff001fc9ae = 0x0;
    *(uint8_t*)0x7fff001fc9ad = 0x0;
    *(uint8_t*)0x7fff001fc9ac = 0x0;
    *(uint8_t*)0x7fff001fc9ab = 0x0;
    *(uint8_t*)0x7fff001fc9aa = 0x0;
    *(uint8_t*)0x7fff001fc9a9 = 0x0;
    *(uint64_t*)0x7fff001fc9a8 = v41863;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc9a7 = t584;
    *(uint8_t*)0x7fff001fc9a6 = t585;
    *(uint8_t*)0x7fff001fc9a5 = t586;
    *(uint8_t*)0x7fff001fc9a4 = t587;
    *(uint8_t*)0x7fff001fc9a3 = t588;
    *(uint8_t*)0x7fff001fc9a2 = t589;
    *(uint8_t*)0x7fff001fc9a1 = t590;
    *(uint64_t*)0x7fff001fc9a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc99f = 0x0;
    *(uint8_t*)0x7fff001fc99e = 0x0;
    *(uint8_t*)0x7fff001fc99d = 0x0;
    *(uint8_t*)0x7fff001fc99c = 0x1;
    *(uint8_t*)0x7fff001fc99b = 0x80;
    *(uint8_t*)0x7fff001fc99a = 0x18;
    *(uint8_t*)0x7fff001fc999 = 0x5f;
    *(uint64_t*)0x7fff001fc998 = v41894;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc997 = 0x3d;
    *(uint8_t*)0x7fff001fc996 = 0xba;
    *(uint8_t*)0x7fff001fc995 = 0xe1;
    *(uint8_t*)0x7fff001fc994 = 0x58;
    *(uint8_t*)0x7fff001fc993 = 0x2e;
    *(uint8_t*)0x7fff001fc992 = 0x83;
    *(uint8_t*)0x7fff001fc991 = 0x6;
    *(uint64_t*)0x7fff001fc990 = v41742;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc98f = 0x0;
    *(uint8_t*)0x7fff001fc98e = 0x0;
    *(uint8_t*)0x7fff001fc98d = 0x0;
    *(uint8_t*)0x7fff001fc98c = 0x0;
    *(uint8_t*)0x7fff001fc98b = 0x0;
    *(uint8_t*)0x7fff001fc98a = 0x0;
    *(uint8_t*)0x7fff001fc989 = 0x0;
    *(uint64_t*)0x7fff001fc988 = v41788;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc987 = 0x81;
    *(uint8_t*)0x7fff001fc986 = 0xaf;
    *(uint8_t*)0x7fff001fc985 = 0x6d;
    *(uint8_t*)0x7fff001fc984 = 0xbf;
    *(uint8_t*)0x7fff001fc983 = 0x49;
    *(uint8_t*)0x7fff001fc982 = 0x21;
    *(uint8_t*)0x7fff001fc981 = 0x46;
    *(uint64_t*)0x7fff001fc980 = v41848;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc95f = 0x0;
    *(uint8_t*)0x7fff001fc95e = 0x0;
    *(uint8_t*)0x7fff001fc95d = 0x0;
    *(uint8_t*)0x7fff001fc95c = 0x1;
    *(uint8_t*)0x7fff001fc95b = 0x80;
    *(uint8_t*)0x7fff001fc95a = 0x3;
    *(uint8_t*)0x7fff001fc959 = 0x2c;
    *(uint64_t*)0x7fff001fc958 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc957 = 0x0;
    *(uint8_t*)0x7fff001fc956 = 0x0;
    *(uint8_t*)0x7fff001fc955 = 0x0;
    *(uint8_t*)0x7fff001fc954 = 0x1;
    *(uint8_t*)0x7fff001fc953 = 0x80;
    *(uint8_t*)0x7fff001fc952 = 0x3;
    *(uint8_t*)0x7fff001fc951 = 0x2b;
    *(uint64_t*)0x7fff001fc950 = v42146;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc94f = 0x0;
    *(uint8_t*)0x7fff001fc94e = 0x0;
    *(uint8_t*)0x7fff001fc94d = 0x0;
    *(uint8_t*)0x7fff001fc94c = 0x0;
    *(uint8_t*)0x7fff001fc94b = 0x0;
    *(uint8_t*)0x7fff001fc94a = 0x0;
    *(uint8_t*)0x7fff001fc949 = 0x0;
    *(uint64_t*)0x7fff001fc948 = v42131;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc947 = t584;
    *(uint8_t*)0x7fff001fc946 = t585;
    *(uint8_t*)0x7fff001fc945 = t586;
    *(uint8_t*)0x7fff001fc944 = t587;
    *(uint8_t*)0x7fff001fc943 = t588;
    *(uint8_t*)0x7fff001fc942 = t589;
    *(uint8_t*)0x7fff001fc941 = t590;
    *(uint64_t*)0x7fff001fc940 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc93f = 0x0;
    *(uint8_t*)0x7fff001fc93e = 0x0;
    *(uint8_t*)0x7fff001fc93d = 0x0;
    *(uint8_t*)0x7fff001fc93c = 0x1;
    *(uint8_t*)0x7fff001fc93b = 0x80;
    *(uint8_t*)0x7fff001fc93a = 0x18;
    *(uint8_t*)0x7fff001fc939 = 0x5f;
    *(uint64_t*)0x7fff001fc938 = v42162;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc937 = 0x3d;
    *(uint8_t*)0x7fff001fc936 = 0xba;
    *(uint8_t*)0x7fff001fc935 = 0xe1;
    *(uint8_t*)0x7fff001fc934 = 0x58;
    *(uint8_t*)0x7fff001fc933 = 0x2e;
    *(uint8_t*)0x7fff001fc932 = 0x83;
    *(uint8_t*)0x7fff001fc931 = 0x6;
    *(uint64_t*)0x7fff001fc930 = v42010;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc92f = 0x0;
    *(uint8_t*)0x7fff001fc92e = 0x0;
    *(uint8_t*)0x7fff001fc92d = 0x0;
    *(uint8_t*)0x7fff001fc92c = 0x0;
    *(uint8_t*)0x7fff001fc92b = 0x0;
    *(uint8_t*)0x7fff001fc92a = 0x0;
    *(uint8_t*)0x7fff001fc929 = 0x0;
    *(uint64_t*)0x7fff001fc928 = v42056;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc927 = 0x81;
    *(uint8_t*)0x7fff001fc926 = 0xaf;
    *(uint8_t*)0x7fff001fc925 = 0x6d;
    *(uint8_t*)0x7fff001fc924 = 0xbf;
    *(uint8_t*)0x7fff001fc923 = 0x49;
    *(uint8_t*)0x7fff001fc922 = 0x21;
    *(uint8_t*)0x7fff001fc921 = 0x46;
    *(uint64_t*)0x7fff001fc920 = v42116;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc8ff = 0x0;
    *(uint8_t*)0x7fff001fc8fe = 0x0;
    *(uint8_t*)0x7fff001fc8fd = 0x0;
    *(uint8_t*)0x7fff001fc8fc = 0x1;
    *(uint8_t*)0x7fff001fc8fb = 0x80;
    *(uint8_t*)0x7fff001fc8fa = 0x3;
    *(uint8_t*)0x7fff001fc8f9 = 0x2c;
    *(uint64_t*)0x7fff001fc8f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc8f7 = 0x0;
    *(uint8_t*)0x7fff001fc8f6 = 0x0;
    *(uint8_t*)0x7fff001fc8f5 = 0x0;
    *(uint8_t*)0x7fff001fc8f4 = 0x1;
    *(uint8_t*)0x7fff001fc8f3 = 0x80;
    *(uint8_t*)0x7fff001fc8f2 = 0x3;
    *(uint8_t*)0x7fff001fc8f1 = 0x2b;
    *(uint64_t*)0x7fff001fc8f0 = v42414;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc8ef = 0x0;
    *(uint8_t*)0x7fff001fc8ee = 0x0;
    *(uint8_t*)0x7fff001fc8ed = 0x0;
    *(uint8_t*)0x7fff001fc8ec = 0x0;
    *(uint8_t*)0x7fff001fc8eb = 0x0;
    *(uint8_t*)0x7fff001fc8ea = 0x0;
    *(uint8_t*)0x7fff001fc8e9 = 0x0;
    *(uint64_t*)0x7fff001fc8e8 = v42399;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc8e7 = t584;
    *(uint8_t*)0x7fff001fc8e6 = t585;
    *(uint8_t*)0x7fff001fc8e5 = t586;
    *(uint8_t*)0x7fff001fc8e4 = t587;
    *(uint8_t*)0x7fff001fc8e3 = t588;
    *(uint8_t*)0x7fff001fc8e2 = t589;
    *(uint8_t*)0x7fff001fc8e1 = t590;
    *(uint64_t*)0x7fff001fc8e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc8df = 0x0;
    *(uint8_t*)0x7fff001fc8de = 0x0;
    *(uint8_t*)0x7fff001fc8dd = 0x0;
    *(uint8_t*)0x7fff001fc8dc = 0x1;
    *(uint8_t*)0x7fff001fc8db = 0x80;
    *(uint8_t*)0x7fff001fc8da = 0x18;
    *(uint8_t*)0x7fff001fc8d9 = 0x5f;
    *(uint64_t*)0x7fff001fc8d8 = v42430;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc8d7 = 0x3d;
    *(uint8_t*)0x7fff001fc8d6 = 0xba;
    *(uint8_t*)0x7fff001fc8d5 = 0xe1;
    *(uint8_t*)0x7fff001fc8d4 = 0x58;
    *(uint8_t*)0x7fff001fc8d3 = 0x2e;
    *(uint8_t*)0x7fff001fc8d2 = 0x83;
    *(uint8_t*)0x7fff001fc8d1 = 0x6;
    *(uint64_t*)0x7fff001fc8d0 = v42278;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc8cf = 0x0;
    *(uint8_t*)0x7fff001fc8ce = 0x0;
    *(uint8_t*)0x7fff001fc8cd = 0x0;
    *(uint8_t*)0x7fff001fc8cc = 0x0;
    *(uint8_t*)0x7fff001fc8cb = 0x0;
    *(uint8_t*)0x7fff001fc8ca = 0x0;
    *(uint8_t*)0x7fff001fc8c9 = 0x0;
    *(uint64_t*)0x7fff001fc8c8 = v42324;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc8c7 = 0x81;
    *(uint8_t*)0x7fff001fc8c6 = 0xaf;
    *(uint8_t*)0x7fff001fc8c5 = 0x6d;
    *(uint8_t*)0x7fff001fc8c4 = 0xbf;
    *(uint8_t*)0x7fff001fc8c3 = 0x49;
    *(uint8_t*)0x7fff001fc8c2 = 0x21;
    *(uint8_t*)0x7fff001fc8c1 = 0x46;
    *(uint64_t*)0x7fff001fc8c0 = v42384;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc89f = 0x0;
    *(uint8_t*)0x7fff001fc89e = 0x0;
    *(uint8_t*)0x7fff001fc89d = 0x0;
    *(uint8_t*)0x7fff001fc89c = 0x1;
    *(uint8_t*)0x7fff001fc89b = 0x80;
    *(uint8_t*)0x7fff001fc89a = 0x3;
    *(uint8_t*)0x7fff001fc899 = 0x2c;
    *(uint64_t*)0x7fff001fc898 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc897 = 0x0;
    *(uint8_t*)0x7fff001fc896 = 0x0;
    *(uint8_t*)0x7fff001fc895 = 0x0;
    *(uint8_t*)0x7fff001fc894 = 0x1;
    *(uint8_t*)0x7fff001fc893 = 0x80;
    *(uint8_t*)0x7fff001fc892 = 0x3;
    *(uint8_t*)0x7fff001fc891 = 0x2b;
    *(uint64_t*)0x7fff001fc890 = v42682;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc88f = 0x0;
    *(uint8_t*)0x7fff001fc88e = 0x0;
    *(uint8_t*)0x7fff001fc88d = 0x0;
    *(uint8_t*)0x7fff001fc88c = 0x0;
    *(uint8_t*)0x7fff001fc88b = 0x0;
    *(uint8_t*)0x7fff001fc88a = 0x0;
    *(uint8_t*)0x7fff001fc889 = 0x0;
    *(uint64_t*)0x7fff001fc888 = v42667;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc887 = t584;
    *(uint8_t*)0x7fff001fc886 = t585;
    *(uint8_t*)0x7fff001fc885 = t586;
    *(uint8_t*)0x7fff001fc884 = t587;
    *(uint8_t*)0x7fff001fc883 = t588;
    *(uint8_t*)0x7fff001fc882 = t589;
    *(uint8_t*)0x7fff001fc881 = t590;
    *(uint64_t*)0x7fff001fc880 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc87f = 0x0;
    *(uint8_t*)0x7fff001fc87e = 0x0;
    *(uint8_t*)0x7fff001fc87d = 0x0;
    *(uint8_t*)0x7fff001fc87c = 0x1;
    *(uint8_t*)0x7fff001fc87b = 0x80;
    *(uint8_t*)0x7fff001fc87a = 0x18;
    *(uint8_t*)0x7fff001fc879 = 0x5f;
    *(uint64_t*)0x7fff001fc878 = v42698;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc877 = 0x3d;
    *(uint8_t*)0x7fff001fc876 = 0xba;
    *(uint8_t*)0x7fff001fc875 = 0xe1;
    *(uint8_t*)0x7fff001fc874 = 0x58;
    *(uint8_t*)0x7fff001fc873 = 0x2e;
    *(uint8_t*)0x7fff001fc872 = 0x83;
    *(uint8_t*)0x7fff001fc871 = 0x6;
    *(uint64_t*)0x7fff001fc870 = v42546;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc86f = 0x0;
    *(uint8_t*)0x7fff001fc86e = 0x0;
    *(uint8_t*)0x7fff001fc86d = 0x0;
    *(uint8_t*)0x7fff001fc86c = 0x0;
    *(uint8_t*)0x7fff001fc86b = 0x0;
    *(uint8_t*)0x7fff001fc86a = 0x0;
    *(uint8_t*)0x7fff001fc869 = 0x0;
    *(uint64_t*)0x7fff001fc868 = v42592;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc867 = 0x81;
    *(uint8_t*)0x7fff001fc866 = 0xaf;
    *(uint8_t*)0x7fff001fc865 = 0x6d;
    *(uint8_t*)0x7fff001fc864 = 0xbf;
    *(uint8_t*)0x7fff001fc863 = 0x49;
    *(uint8_t*)0x7fff001fc862 = 0x21;
    *(uint8_t*)0x7fff001fc861 = 0x46;
    *(uint64_t*)0x7fff001fc860 = v42652;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc83f = 0x0;
    *(uint8_t*)0x7fff001fc83e = 0x0;
    *(uint8_t*)0x7fff001fc83d = 0x0;
    *(uint8_t*)0x7fff001fc83c = 0x1;
    *(uint8_t*)0x7fff001fc83b = 0x80;
    *(uint8_t*)0x7fff001fc83a = 0x3;
    *(uint8_t*)0x7fff001fc839 = 0x2c;
    *(uint64_t*)0x7fff001fc838 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc837 = 0x0;
    *(uint8_t*)0x7fff001fc836 = 0x0;
    *(uint8_t*)0x7fff001fc835 = 0x0;
    *(uint8_t*)0x7fff001fc834 = 0x1;
    *(uint8_t*)0x7fff001fc833 = 0x80;
    *(uint8_t*)0x7fff001fc832 = 0x3;
    *(uint8_t*)0x7fff001fc831 = 0x2b;
    *(uint64_t*)0x7fff001fc830 = v42950;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc82f = 0x0;
    *(uint8_t*)0x7fff001fc82e = 0x0;
    *(uint8_t*)0x7fff001fc82d = 0x0;
    *(uint8_t*)0x7fff001fc82c = 0x0;
    *(uint8_t*)0x7fff001fc82b = 0x0;
    *(uint8_t*)0x7fff001fc82a = 0x0;
    *(uint8_t*)0x7fff001fc829 = 0x0;
    *(uint64_t*)0x7fff001fc828 = v42935;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc827 = t584;
    *(uint8_t*)0x7fff001fc826 = t585;
    *(uint8_t*)0x7fff001fc825 = t586;
    *(uint8_t*)0x7fff001fc824 = t587;
    *(uint8_t*)0x7fff001fc823 = t588;
    *(uint8_t*)0x7fff001fc822 = t589;
    *(uint8_t*)0x7fff001fc821 = t590;
    *(uint64_t*)0x7fff001fc820 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc81f = 0x0;
    *(uint8_t*)0x7fff001fc81e = 0x0;
    *(uint8_t*)0x7fff001fc81d = 0x0;
    *(uint8_t*)0x7fff001fc81c = 0x1;
    *(uint8_t*)0x7fff001fc81b = 0x80;
    *(uint8_t*)0x7fff001fc81a = 0x18;
    *(uint8_t*)0x7fff001fc819 = 0x5f;
    *(uint64_t*)0x7fff001fc818 = v42966;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc817 = 0x3d;
    *(uint8_t*)0x7fff001fc816 = 0xba;
    *(uint8_t*)0x7fff001fc815 = 0xe1;
    *(uint8_t*)0x7fff001fc814 = 0x58;
    *(uint8_t*)0x7fff001fc813 = 0x2e;
    *(uint8_t*)0x7fff001fc812 = 0x83;
    *(uint8_t*)0x7fff001fc811 = 0x6;
    *(uint64_t*)0x7fff001fc810 = v42814;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc80f = 0x0;
    *(uint8_t*)0x7fff001fc80e = 0x0;
    *(uint8_t*)0x7fff001fc80d = 0x0;
    *(uint8_t*)0x7fff001fc80c = 0x0;
    *(uint8_t*)0x7fff001fc80b = 0x0;
    *(uint8_t*)0x7fff001fc80a = 0x0;
    *(uint8_t*)0x7fff001fc809 = 0x0;
    *(uint64_t*)0x7fff001fc808 = v42860;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc807 = 0x81;
    *(uint8_t*)0x7fff001fc806 = 0xaf;
    *(uint8_t*)0x7fff001fc805 = 0x6d;
    *(uint8_t*)0x7fff001fc804 = 0xbf;
    *(uint8_t*)0x7fff001fc803 = 0x49;
    *(uint8_t*)0x7fff001fc802 = 0x21;
    *(uint8_t*)0x7fff001fc801 = 0x46;
    *(uint64_t*)0x7fff001fc800 = v42920;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc7df = 0x0;
    *(uint8_t*)0x7fff001fc7de = 0x0;
    *(uint8_t*)0x7fff001fc7dd = 0x0;
    *(uint8_t*)0x7fff001fc7dc = 0x1;
    *(uint8_t*)0x7fff001fc7db = 0x80;
    *(uint8_t*)0x7fff001fc7da = 0x3;
    *(uint8_t*)0x7fff001fc7d9 = 0x2c;
    *(uint64_t*)0x7fff001fc7d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc7d7 = 0x0;
    *(uint8_t*)0x7fff001fc7d6 = 0x0;
    *(uint8_t*)0x7fff001fc7d5 = 0x0;
    *(uint8_t*)0x7fff001fc7d4 = 0x1;
    *(uint8_t*)0x7fff001fc7d3 = 0x80;
    *(uint8_t*)0x7fff001fc7d2 = 0x3;
    *(uint8_t*)0x7fff001fc7d1 = 0x2b;
    *(uint64_t*)0x7fff001fc7d0 = v43218;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc7cf = 0x0;
    *(uint8_t*)0x7fff001fc7ce = 0x0;
    *(uint8_t*)0x7fff001fc7cd = 0x0;
    *(uint8_t*)0x7fff001fc7cc = 0x0;
    *(uint8_t*)0x7fff001fc7cb = 0x0;
    *(uint8_t*)0x7fff001fc7ca = 0x0;
    *(uint8_t*)0x7fff001fc7c9 = 0x0;
    *(uint64_t*)0x7fff001fc7c8 = v43203;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc7c7 = t584;
    *(uint8_t*)0x7fff001fc7c6 = t585;
    *(uint8_t*)0x7fff001fc7c5 = t586;
    *(uint8_t*)0x7fff001fc7c4 = t587;
    *(uint8_t*)0x7fff001fc7c3 = t588;
    *(uint8_t*)0x7fff001fc7c2 = t589;
    *(uint8_t*)0x7fff001fc7c1 = t590;
    *(uint64_t*)0x7fff001fc7c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc7bf = 0x0;
    *(uint8_t*)0x7fff001fc7be = 0x0;
    *(uint8_t*)0x7fff001fc7bd = 0x0;
    *(uint8_t*)0x7fff001fc7bc = 0x1;
    *(uint8_t*)0x7fff001fc7bb = 0x80;
    *(uint8_t*)0x7fff001fc7ba = 0x18;
    *(uint8_t*)0x7fff001fc7b9 = 0x5f;
    *(uint64_t*)0x7fff001fc7b8 = v43234;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc7b7 = 0x3d;
    *(uint8_t*)0x7fff001fc7b6 = 0xba;
    *(uint8_t*)0x7fff001fc7b5 = 0xe1;
    *(uint8_t*)0x7fff001fc7b4 = 0x58;
    *(uint8_t*)0x7fff001fc7b3 = 0x2e;
    *(uint8_t*)0x7fff001fc7b2 = 0x83;
    *(uint8_t*)0x7fff001fc7b1 = 0x6;
    *(uint64_t*)0x7fff001fc7b0 = v43082;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc7af = 0x0;
    *(uint8_t*)0x7fff001fc7ae = 0x0;
    *(uint8_t*)0x7fff001fc7ad = 0x0;
    *(uint8_t*)0x7fff001fc7ac = 0x0;
    *(uint8_t*)0x7fff001fc7ab = 0x0;
    *(uint8_t*)0x7fff001fc7aa = 0x0;
    *(uint8_t*)0x7fff001fc7a9 = 0x0;
    *(uint64_t*)0x7fff001fc7a8 = v43128;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc7a7 = 0x81;
    *(uint8_t*)0x7fff001fc7a6 = 0xaf;
    *(uint8_t*)0x7fff001fc7a5 = 0x6d;
    *(uint8_t*)0x7fff001fc7a4 = 0xbf;
    *(uint8_t*)0x7fff001fc7a3 = 0x49;
    *(uint8_t*)0x7fff001fc7a2 = 0x21;
    *(uint8_t*)0x7fff001fc7a1 = 0x46;
    *(uint64_t*)0x7fff001fc7a0 = v43188;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc77f = 0x0;
    *(uint8_t*)0x7fff001fc77e = 0x0;
    *(uint8_t*)0x7fff001fc77d = 0x0;
    *(uint8_t*)0x7fff001fc77c = 0x1;
    *(uint8_t*)0x7fff001fc77b = 0x80;
    *(uint8_t*)0x7fff001fc77a = 0x3;
    *(uint8_t*)0x7fff001fc779 = 0x2c;
    *(uint64_t*)0x7fff001fc778 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc777 = 0x0;
    *(uint8_t*)0x7fff001fc776 = 0x0;
    *(uint8_t*)0x7fff001fc775 = 0x0;
    *(uint8_t*)0x7fff001fc774 = 0x1;
    *(uint8_t*)0x7fff001fc773 = 0x80;
    *(uint8_t*)0x7fff001fc772 = 0x3;
    *(uint8_t*)0x7fff001fc771 = 0x2b;
    *(uint64_t*)0x7fff001fc770 = v43486;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc76f = 0x0;
    *(uint8_t*)0x7fff001fc76e = 0x0;
    *(uint8_t*)0x7fff001fc76d = 0x0;
    *(uint8_t*)0x7fff001fc76c = 0x0;
    *(uint8_t*)0x7fff001fc76b = 0x0;
    *(uint8_t*)0x7fff001fc76a = 0x0;
    *(uint8_t*)0x7fff001fc769 = 0x0;
    *(uint64_t*)0x7fff001fc768 = v43471;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc767 = t584;
    *(uint8_t*)0x7fff001fc766 = t585;
    *(uint8_t*)0x7fff001fc765 = t586;
    *(uint8_t*)0x7fff001fc764 = t587;
    *(uint8_t*)0x7fff001fc763 = t588;
    *(uint8_t*)0x7fff001fc762 = t589;
    *(uint8_t*)0x7fff001fc761 = t590;
    *(uint64_t*)0x7fff001fc760 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc75f = 0x0;
    *(uint8_t*)0x7fff001fc75e = 0x0;
    *(uint8_t*)0x7fff001fc75d = 0x0;
    *(uint8_t*)0x7fff001fc75c = 0x1;
    *(uint8_t*)0x7fff001fc75b = 0x80;
    *(uint8_t*)0x7fff001fc75a = 0x18;
    *(uint8_t*)0x7fff001fc759 = 0x5f;
    *(uint64_t*)0x7fff001fc758 = v43502;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc757 = 0x3d;
    *(uint8_t*)0x7fff001fc756 = 0xba;
    *(uint8_t*)0x7fff001fc755 = 0xe1;
    *(uint8_t*)0x7fff001fc754 = 0x58;
    *(uint8_t*)0x7fff001fc753 = 0x2e;
    *(uint8_t*)0x7fff001fc752 = 0x83;
    *(uint8_t*)0x7fff001fc751 = 0x6;
    *(uint64_t*)0x7fff001fc750 = v43350;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc74f = 0x0;
    *(uint8_t*)0x7fff001fc74e = 0x0;
    *(uint8_t*)0x7fff001fc74d = 0x0;
    *(uint8_t*)0x7fff001fc74c = 0x0;
    *(uint8_t*)0x7fff001fc74b = 0x0;
    *(uint8_t*)0x7fff001fc74a = 0x0;
    *(uint8_t*)0x7fff001fc749 = 0x0;
    *(uint64_t*)0x7fff001fc748 = v43396;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc747 = 0x81;
    *(uint8_t*)0x7fff001fc746 = 0xaf;
    *(uint8_t*)0x7fff001fc745 = 0x6d;
    *(uint8_t*)0x7fff001fc744 = 0xbf;
    *(uint8_t*)0x7fff001fc743 = 0x49;
    *(uint8_t*)0x7fff001fc742 = 0x21;
    *(uint8_t*)0x7fff001fc741 = 0x46;
    *(uint64_t*)0x7fff001fc740 = v43456;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc71f = 0x0;
    *(uint8_t*)0x7fff001fc71e = 0x0;
    *(uint8_t*)0x7fff001fc71d = 0x0;
    *(uint8_t*)0x7fff001fc71c = 0x1;
    *(uint8_t*)0x7fff001fc71b = 0x80;
    *(uint8_t*)0x7fff001fc71a = 0x3;
    *(uint8_t*)0x7fff001fc719 = 0x2c;
    *(uint64_t*)0x7fff001fc718 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc717 = 0x0;
    *(uint8_t*)0x7fff001fc716 = 0x0;
    *(uint8_t*)0x7fff001fc715 = 0x0;
    *(uint8_t*)0x7fff001fc714 = 0x1;
    *(uint8_t*)0x7fff001fc713 = 0x80;
    *(uint8_t*)0x7fff001fc712 = 0x3;
    *(uint8_t*)0x7fff001fc711 = 0x2b;
    *(uint64_t*)0x7fff001fc710 = v43754;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc70f = 0x0;
    *(uint8_t*)0x7fff001fc70e = 0x0;
    *(uint8_t*)0x7fff001fc70d = 0x0;
    *(uint8_t*)0x7fff001fc70c = 0x0;
    *(uint8_t*)0x7fff001fc70b = 0x0;
    *(uint8_t*)0x7fff001fc70a = 0x0;
    *(uint8_t*)0x7fff001fc709 = 0x0;
    *(uint64_t*)0x7fff001fc708 = v43739;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc707 = t584;
    *(uint8_t*)0x7fff001fc706 = t585;
    *(uint8_t*)0x7fff001fc705 = t586;
    *(uint8_t*)0x7fff001fc704 = t587;
    *(uint8_t*)0x7fff001fc703 = t588;
    *(uint8_t*)0x7fff001fc702 = t589;
    *(uint8_t*)0x7fff001fc701 = t590;
    *(uint64_t*)0x7fff001fc700 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc6ff = 0x0;
    *(uint8_t*)0x7fff001fc6fe = 0x0;
    *(uint8_t*)0x7fff001fc6fd = 0x0;
    *(uint8_t*)0x7fff001fc6fc = 0x1;
    *(uint8_t*)0x7fff001fc6fb = 0x80;
    *(uint8_t*)0x7fff001fc6fa = 0x18;
    *(uint8_t*)0x7fff001fc6f9 = 0x5f;
    *(uint64_t*)0x7fff001fc6f8 = v43770;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc6f7 = 0x3d;
    *(uint8_t*)0x7fff001fc6f6 = 0xba;
    *(uint8_t*)0x7fff001fc6f5 = 0xe1;
    *(uint8_t*)0x7fff001fc6f4 = 0x58;
    *(uint8_t*)0x7fff001fc6f3 = 0x2e;
    *(uint8_t*)0x7fff001fc6f2 = 0x83;
    *(uint8_t*)0x7fff001fc6f1 = 0x6;
    *(uint64_t*)0x7fff001fc6f0 = v43618;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc6ef = 0x0;
    *(uint8_t*)0x7fff001fc6ee = 0x0;
    *(uint8_t*)0x7fff001fc6ed = 0x0;
    *(uint8_t*)0x7fff001fc6ec = 0x0;
    *(uint8_t*)0x7fff001fc6eb = 0x0;
    *(uint8_t*)0x7fff001fc6ea = 0x0;
    *(uint8_t*)0x7fff001fc6e9 = 0x0;
    *(uint64_t*)0x7fff001fc6e8 = v43664;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc6e7 = 0x81;
    *(uint8_t*)0x7fff001fc6e6 = 0xaf;
    *(uint8_t*)0x7fff001fc6e5 = 0x6d;
    *(uint8_t*)0x7fff001fc6e4 = 0xbf;
    *(uint8_t*)0x7fff001fc6e3 = 0x49;
    *(uint8_t*)0x7fff001fc6e2 = 0x21;
    *(uint8_t*)0x7fff001fc6e1 = 0x46;
    *(uint64_t*)0x7fff001fc6e0 = v43724;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc6bf = 0x0;
    *(uint8_t*)0x7fff001fc6be = 0x0;
    *(uint8_t*)0x7fff001fc6bd = 0x0;
    *(uint8_t*)0x7fff001fc6bc = 0x1;
    *(uint8_t*)0x7fff001fc6bb = 0x80;
    *(uint8_t*)0x7fff001fc6ba = 0x3;
    *(uint8_t*)0x7fff001fc6b9 = 0x2c;
    *(uint64_t*)0x7fff001fc6b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc6b7 = 0x0;
    *(uint8_t*)0x7fff001fc6b6 = 0x0;
    *(uint8_t*)0x7fff001fc6b5 = 0x0;
    *(uint8_t*)0x7fff001fc6b4 = 0x1;
    *(uint8_t*)0x7fff001fc6b3 = 0x80;
    *(uint8_t*)0x7fff001fc6b2 = 0x3;
    *(uint8_t*)0x7fff001fc6b1 = 0x2b;
    *(uint64_t*)0x7fff001fc6b0 = v44022;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc6af = 0x0;
    *(uint8_t*)0x7fff001fc6ae = 0x0;
    *(uint8_t*)0x7fff001fc6ad = 0x0;
    *(uint8_t*)0x7fff001fc6ac = 0x0;
    *(uint8_t*)0x7fff001fc6ab = 0x0;
    *(uint8_t*)0x7fff001fc6aa = 0x0;
    *(uint8_t*)0x7fff001fc6a9 = 0x0;
    *(uint64_t*)0x7fff001fc6a8 = v44007;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc6a7 = t584;
    *(uint8_t*)0x7fff001fc6a6 = t585;
    *(uint8_t*)0x7fff001fc6a5 = t586;
    *(uint8_t*)0x7fff001fc6a4 = t587;
    *(uint8_t*)0x7fff001fc6a3 = t588;
    *(uint8_t*)0x7fff001fc6a2 = t589;
    *(uint8_t*)0x7fff001fc6a1 = t590;
    *(uint64_t*)0x7fff001fc6a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc69f = 0x0;
    *(uint8_t*)0x7fff001fc69e = 0x0;
    *(uint8_t*)0x7fff001fc69d = 0x0;
    *(uint8_t*)0x7fff001fc69c = 0x1;
    *(uint8_t*)0x7fff001fc69b = 0x80;
    *(uint8_t*)0x7fff001fc69a = 0x18;
    *(uint8_t*)0x7fff001fc699 = 0x5f;
    *(uint64_t*)0x7fff001fc698 = v44038;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc697 = 0x3d;
    *(uint8_t*)0x7fff001fc696 = 0xba;
    *(uint8_t*)0x7fff001fc695 = 0xe1;
    *(uint8_t*)0x7fff001fc694 = 0x58;
    *(uint8_t*)0x7fff001fc693 = 0x2e;
    *(uint8_t*)0x7fff001fc692 = 0x83;
    *(uint8_t*)0x7fff001fc691 = 0x6;
    *(uint64_t*)0x7fff001fc690 = v43886;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc68f = 0x0;
    *(uint8_t*)0x7fff001fc68e = 0x0;
    *(uint8_t*)0x7fff001fc68d = 0x0;
    *(uint8_t*)0x7fff001fc68c = 0x0;
    *(uint8_t*)0x7fff001fc68b = 0x0;
    *(uint8_t*)0x7fff001fc68a = 0x0;
    *(uint8_t*)0x7fff001fc689 = 0x0;
    *(uint64_t*)0x7fff001fc688 = v43932;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc687 = 0x81;
    *(uint8_t*)0x7fff001fc686 = 0xaf;
    *(uint8_t*)0x7fff001fc685 = 0x6d;
    *(uint8_t*)0x7fff001fc684 = 0xbf;
    *(uint8_t*)0x7fff001fc683 = 0x49;
    *(uint8_t*)0x7fff001fc682 = 0x21;
    *(uint8_t*)0x7fff001fc681 = 0x46;
    *(uint64_t*)0x7fff001fc680 = v43992;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc65f = 0x0;
    *(uint8_t*)0x7fff001fc65e = 0x0;
    *(uint8_t*)0x7fff001fc65d = 0x0;
    *(uint8_t*)0x7fff001fc65c = 0x1;
    *(uint8_t*)0x7fff001fc65b = 0x80;
    *(uint8_t*)0x7fff001fc65a = 0x3;
    *(uint8_t*)0x7fff001fc659 = 0x2c;
    *(uint64_t*)0x7fff001fc658 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc657 = 0x0;
    *(uint8_t*)0x7fff001fc656 = 0x0;
    *(uint8_t*)0x7fff001fc655 = 0x0;
    *(uint8_t*)0x7fff001fc654 = 0x1;
    *(uint8_t*)0x7fff001fc653 = 0x80;
    *(uint8_t*)0x7fff001fc652 = 0x3;
    *(uint8_t*)0x7fff001fc651 = 0x2b;
    *(uint64_t*)0x7fff001fc650 = v44290;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc64f = 0x0;
    *(uint8_t*)0x7fff001fc64e = 0x0;
    *(uint8_t*)0x7fff001fc64d = 0x0;
    *(uint8_t*)0x7fff001fc64c = 0x0;
    *(uint8_t*)0x7fff001fc64b = 0x0;
    *(uint8_t*)0x7fff001fc64a = 0x0;
    *(uint8_t*)0x7fff001fc649 = 0x0;
    *(uint64_t*)0x7fff001fc648 = v44275;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc647 = t584;
    *(uint8_t*)0x7fff001fc646 = t585;
    *(uint8_t*)0x7fff001fc645 = t586;
    *(uint8_t*)0x7fff001fc644 = t587;
    *(uint8_t*)0x7fff001fc643 = t588;
    *(uint8_t*)0x7fff001fc642 = t589;
    *(uint8_t*)0x7fff001fc641 = t590;
    *(uint64_t*)0x7fff001fc640 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc63f = 0x0;
    *(uint8_t*)0x7fff001fc63e = 0x0;
    *(uint8_t*)0x7fff001fc63d = 0x0;
    *(uint8_t*)0x7fff001fc63c = 0x1;
    *(uint8_t*)0x7fff001fc63b = 0x80;
    *(uint8_t*)0x7fff001fc63a = 0x18;
    *(uint8_t*)0x7fff001fc639 = 0x5f;
    *(uint64_t*)0x7fff001fc638 = v44306;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc637 = 0x3d;
    *(uint8_t*)0x7fff001fc636 = 0xba;
    *(uint8_t*)0x7fff001fc635 = 0xe1;
    *(uint8_t*)0x7fff001fc634 = 0x58;
    *(uint8_t*)0x7fff001fc633 = 0x2e;
    *(uint8_t*)0x7fff001fc632 = 0x83;
    *(uint8_t*)0x7fff001fc631 = 0x6;
    *(uint64_t*)0x7fff001fc630 = v44154;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc62f = 0x0;
    *(uint8_t*)0x7fff001fc62e = 0x0;
    *(uint8_t*)0x7fff001fc62d = 0x0;
    *(uint8_t*)0x7fff001fc62c = 0x0;
    *(uint8_t*)0x7fff001fc62b = 0x0;
    *(uint8_t*)0x7fff001fc62a = 0x0;
    *(uint8_t*)0x7fff001fc629 = 0x0;
    *(uint64_t*)0x7fff001fc628 = v44200;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc627 = 0x81;
    *(uint8_t*)0x7fff001fc626 = 0xaf;
    *(uint8_t*)0x7fff001fc625 = 0x6d;
    *(uint8_t*)0x7fff001fc624 = 0xbf;
    *(uint8_t*)0x7fff001fc623 = 0x49;
    *(uint8_t*)0x7fff001fc622 = 0x21;
    *(uint8_t*)0x7fff001fc621 = 0x46;
    *(uint64_t*)0x7fff001fc620 = v44260;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc5ff = 0x0;
    *(uint8_t*)0x7fff001fc5fe = 0x0;
    *(uint8_t*)0x7fff001fc5fd = 0x0;
    *(uint8_t*)0x7fff001fc5fc = 0x1;
    *(uint8_t*)0x7fff001fc5fb = 0x80;
    *(uint8_t*)0x7fff001fc5fa = 0x3;
    *(uint8_t*)0x7fff001fc5f9 = 0x2c;
    *(uint64_t*)0x7fff001fc5f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc5f7 = 0x0;
    *(uint8_t*)0x7fff001fc5f6 = 0x0;
    *(uint8_t*)0x7fff001fc5f5 = 0x0;
    *(uint8_t*)0x7fff001fc5f4 = 0x1;
    *(uint8_t*)0x7fff001fc5f3 = 0x80;
    *(uint8_t*)0x7fff001fc5f2 = 0x3;
    *(uint8_t*)0x7fff001fc5f1 = 0x2b;
    *(uint64_t*)0x7fff001fc5f0 = v44558;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc5ef = 0x0;
    *(uint8_t*)0x7fff001fc5ee = 0x0;
    *(uint8_t*)0x7fff001fc5ed = 0x0;
    *(uint8_t*)0x7fff001fc5ec = 0x0;
    *(uint8_t*)0x7fff001fc5eb = 0x0;
    *(uint8_t*)0x7fff001fc5ea = 0x0;
    *(uint8_t*)0x7fff001fc5e9 = 0x0;
    *(uint64_t*)0x7fff001fc5e8 = v44543;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc5e7 = t584;
    *(uint8_t*)0x7fff001fc5e6 = t585;
    *(uint8_t*)0x7fff001fc5e5 = t586;
    *(uint8_t*)0x7fff001fc5e4 = t587;
    *(uint8_t*)0x7fff001fc5e3 = t588;
    *(uint8_t*)0x7fff001fc5e2 = t589;
    *(uint8_t*)0x7fff001fc5e1 = t590;
    *(uint64_t*)0x7fff001fc5e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc5df = 0x0;
    *(uint8_t*)0x7fff001fc5de = 0x0;
    *(uint8_t*)0x7fff001fc5dd = 0x0;
    *(uint8_t*)0x7fff001fc5dc = 0x1;
    *(uint8_t*)0x7fff001fc5db = 0x80;
    *(uint8_t*)0x7fff001fc5da = 0x18;
    *(uint8_t*)0x7fff001fc5d9 = 0x5f;
    *(uint64_t*)0x7fff001fc5d8 = v44574;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc5d7 = 0x3d;
    *(uint8_t*)0x7fff001fc5d6 = 0xba;
    *(uint8_t*)0x7fff001fc5d5 = 0xe1;
    *(uint8_t*)0x7fff001fc5d4 = 0x58;
    *(uint8_t*)0x7fff001fc5d3 = 0x2e;
    *(uint8_t*)0x7fff001fc5d2 = 0x83;
    *(uint8_t*)0x7fff001fc5d1 = 0x6;
    *(uint64_t*)0x7fff001fc5d0 = v44422;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc5cf = 0x0;
    *(uint8_t*)0x7fff001fc5ce = 0x0;
    *(uint8_t*)0x7fff001fc5cd = 0x0;
    *(uint8_t*)0x7fff001fc5cc = 0x0;
    *(uint8_t*)0x7fff001fc5cb = 0x0;
    *(uint8_t*)0x7fff001fc5ca = 0x0;
    *(uint8_t*)0x7fff001fc5c9 = 0x0;
    *(uint64_t*)0x7fff001fc5c8 = v44468;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc5c7 = 0x81;
    *(uint8_t*)0x7fff001fc5c6 = 0xaf;
    *(uint8_t*)0x7fff001fc5c5 = 0x6d;
    *(uint8_t*)0x7fff001fc5c4 = 0xbf;
    *(uint8_t*)0x7fff001fc5c3 = 0x49;
    *(uint8_t*)0x7fff001fc5c2 = 0x21;
    *(uint8_t*)0x7fff001fc5c1 = 0x46;
    *(uint64_t*)0x7fff001fc5c0 = v44528;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc59f = 0x0;
    *(uint8_t*)0x7fff001fc59e = 0x0;
    *(uint8_t*)0x7fff001fc59d = 0x0;
    *(uint8_t*)0x7fff001fc59c = 0x1;
    *(uint8_t*)0x7fff001fc59b = 0x80;
    *(uint8_t*)0x7fff001fc59a = 0x3;
    *(uint8_t*)0x7fff001fc599 = 0x2c;
    *(uint64_t*)0x7fff001fc598 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc597 = 0x0;
    *(uint8_t*)0x7fff001fc596 = 0x0;
    *(uint8_t*)0x7fff001fc595 = 0x0;
    *(uint8_t*)0x7fff001fc594 = 0x1;
    *(uint8_t*)0x7fff001fc593 = 0x80;
    *(uint8_t*)0x7fff001fc592 = 0x3;
    *(uint8_t*)0x7fff001fc591 = 0x2b;
    *(uint64_t*)0x7fff001fc590 = v44826;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc58f = 0x0;
    *(uint8_t*)0x7fff001fc58e = 0x0;
    *(uint8_t*)0x7fff001fc58d = 0x0;
    *(uint8_t*)0x7fff001fc58c = 0x0;
    *(uint8_t*)0x7fff001fc58b = 0x0;
    *(uint8_t*)0x7fff001fc58a = 0x0;
    *(uint8_t*)0x7fff001fc589 = 0x0;
    *(uint64_t*)0x7fff001fc588 = v44811;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc587 = t584;
    *(uint8_t*)0x7fff001fc586 = t585;
    *(uint8_t*)0x7fff001fc585 = t586;
    *(uint8_t*)0x7fff001fc584 = t587;
    *(uint8_t*)0x7fff001fc583 = t588;
    *(uint8_t*)0x7fff001fc582 = t589;
    *(uint8_t*)0x7fff001fc581 = t590;
    *(uint64_t*)0x7fff001fc580 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc57f = 0x0;
    *(uint8_t*)0x7fff001fc57e = 0x0;
    *(uint8_t*)0x7fff001fc57d = 0x0;
    *(uint8_t*)0x7fff001fc57c = 0x1;
    *(uint8_t*)0x7fff001fc57b = 0x80;
    *(uint8_t*)0x7fff001fc57a = 0x18;
    *(uint8_t*)0x7fff001fc579 = 0x5f;
    *(uint64_t*)0x7fff001fc578 = v44842;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc577 = 0x3d;
    *(uint8_t*)0x7fff001fc576 = 0xba;
    *(uint8_t*)0x7fff001fc575 = 0xe1;
    *(uint8_t*)0x7fff001fc574 = 0x58;
    *(uint8_t*)0x7fff001fc573 = 0x2e;
    *(uint8_t*)0x7fff001fc572 = 0x83;
    *(uint8_t*)0x7fff001fc571 = 0x6;
    *(uint64_t*)0x7fff001fc570 = v44690;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc56f = 0x0;
    *(uint8_t*)0x7fff001fc56e = 0x0;
    *(uint8_t*)0x7fff001fc56d = 0x0;
    *(uint8_t*)0x7fff001fc56c = 0x0;
    *(uint8_t*)0x7fff001fc56b = 0x0;
    *(uint8_t*)0x7fff001fc56a = 0x0;
    *(uint8_t*)0x7fff001fc569 = 0x0;
    *(uint64_t*)0x7fff001fc568 = v44736;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc567 = 0x81;
    *(uint8_t*)0x7fff001fc566 = 0xaf;
    *(uint8_t*)0x7fff001fc565 = 0x6d;
    *(uint8_t*)0x7fff001fc564 = 0xbf;
    *(uint8_t*)0x7fff001fc563 = 0x49;
    *(uint8_t*)0x7fff001fc562 = 0x21;
    *(uint8_t*)0x7fff001fc561 = 0x46;
    *(uint64_t*)0x7fff001fc560 = v44796;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc53f = 0x0;
    *(uint8_t*)0x7fff001fc53e = 0x0;
    *(uint8_t*)0x7fff001fc53d = 0x0;
    *(uint8_t*)0x7fff001fc53c = 0x1;
    *(uint8_t*)0x7fff001fc53b = 0x80;
    *(uint8_t*)0x7fff001fc53a = 0x3;
    *(uint8_t*)0x7fff001fc539 = 0x2c;
    *(uint64_t*)0x7fff001fc538 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc537 = 0x0;
    *(uint8_t*)0x7fff001fc536 = 0x0;
    *(uint8_t*)0x7fff001fc535 = 0x0;
    *(uint8_t*)0x7fff001fc534 = 0x1;
    *(uint8_t*)0x7fff001fc533 = 0x80;
    *(uint8_t*)0x7fff001fc532 = 0x3;
    *(uint8_t*)0x7fff001fc531 = 0x2b;
    *(uint64_t*)0x7fff001fc530 = v45094;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc52f = 0x0;
    *(uint8_t*)0x7fff001fc52e = 0x0;
    *(uint8_t*)0x7fff001fc52d = 0x0;
    *(uint8_t*)0x7fff001fc52c = 0x0;
    *(uint8_t*)0x7fff001fc52b = 0x0;
    *(uint8_t*)0x7fff001fc52a = 0x0;
    *(uint8_t*)0x7fff001fc529 = 0x0;
    *(uint64_t*)0x7fff001fc528 = v45079;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc527 = t584;
    *(uint8_t*)0x7fff001fc526 = t585;
    *(uint8_t*)0x7fff001fc525 = t586;
    *(uint8_t*)0x7fff001fc524 = t587;
    *(uint8_t*)0x7fff001fc523 = t588;
    *(uint8_t*)0x7fff001fc522 = t589;
    *(uint8_t*)0x7fff001fc521 = t590;
    *(uint64_t*)0x7fff001fc520 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc51f = 0x0;
    *(uint8_t*)0x7fff001fc51e = 0x0;
    *(uint8_t*)0x7fff001fc51d = 0x0;
    *(uint8_t*)0x7fff001fc51c = 0x1;
    *(uint8_t*)0x7fff001fc51b = 0x80;
    *(uint8_t*)0x7fff001fc51a = 0x18;
    *(uint8_t*)0x7fff001fc519 = 0x5f;
    *(uint64_t*)0x7fff001fc518 = v45110;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc517 = 0x3d;
    *(uint8_t*)0x7fff001fc516 = 0xba;
    *(uint8_t*)0x7fff001fc515 = 0xe1;
    *(uint8_t*)0x7fff001fc514 = 0x58;
    *(uint8_t*)0x7fff001fc513 = 0x2e;
    *(uint8_t*)0x7fff001fc512 = 0x83;
    *(uint8_t*)0x7fff001fc511 = 0x6;
    *(uint64_t*)0x7fff001fc510 = v44958;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc50f = 0x0;
    *(uint8_t*)0x7fff001fc50e = 0x0;
    *(uint8_t*)0x7fff001fc50d = 0x0;
    *(uint8_t*)0x7fff001fc50c = 0x0;
    *(uint8_t*)0x7fff001fc50b = 0x0;
    *(uint8_t*)0x7fff001fc50a = 0x0;
    *(uint8_t*)0x7fff001fc509 = 0x0;
    *(uint64_t*)0x7fff001fc508 = v45004;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc507 = 0x81;
    *(uint8_t*)0x7fff001fc506 = 0xaf;
    *(uint8_t*)0x7fff001fc505 = 0x6d;
    *(uint8_t*)0x7fff001fc504 = 0xbf;
    *(uint8_t*)0x7fff001fc503 = 0x49;
    *(uint8_t*)0x7fff001fc502 = 0x21;
    *(uint8_t*)0x7fff001fc501 = 0x46;
    *(uint64_t*)0x7fff001fc500 = v45064;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc4df = 0x0;
    *(uint8_t*)0x7fff001fc4de = 0x0;
    *(uint8_t*)0x7fff001fc4dd = 0x0;
    *(uint8_t*)0x7fff001fc4dc = 0x1;
    *(uint8_t*)0x7fff001fc4db = 0x80;
    *(uint8_t*)0x7fff001fc4da = 0x3;
    *(uint8_t*)0x7fff001fc4d9 = 0x2c;
    *(uint64_t*)0x7fff001fc4d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc4d7 = 0x0;
    *(uint8_t*)0x7fff001fc4d6 = 0x0;
    *(uint8_t*)0x7fff001fc4d5 = 0x0;
    *(uint8_t*)0x7fff001fc4d4 = 0x1;
    *(uint8_t*)0x7fff001fc4d3 = 0x80;
    *(uint8_t*)0x7fff001fc4d2 = 0x3;
    *(uint8_t*)0x7fff001fc4d1 = 0x2b;
    *(uint64_t*)0x7fff001fc4d0 = v45362;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc4cf = 0x0;
    *(uint8_t*)0x7fff001fc4ce = 0x0;
    *(uint8_t*)0x7fff001fc4cd = 0x0;
    *(uint8_t*)0x7fff001fc4cc = 0x0;
    *(uint8_t*)0x7fff001fc4cb = 0x0;
    *(uint8_t*)0x7fff001fc4ca = 0x0;
    *(uint8_t*)0x7fff001fc4c9 = 0x0;
    *(uint64_t*)0x7fff001fc4c8 = v45347;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc4c7 = t584;
    *(uint8_t*)0x7fff001fc4c6 = t585;
    *(uint8_t*)0x7fff001fc4c5 = t586;
    *(uint8_t*)0x7fff001fc4c4 = t587;
    *(uint8_t*)0x7fff001fc4c3 = t588;
    *(uint8_t*)0x7fff001fc4c2 = t589;
    *(uint8_t*)0x7fff001fc4c1 = t590;
    *(uint64_t*)0x7fff001fc4c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc4bf = 0x0;
    *(uint8_t*)0x7fff001fc4be = 0x0;
    *(uint8_t*)0x7fff001fc4bd = 0x0;
    *(uint8_t*)0x7fff001fc4bc = 0x1;
    *(uint8_t*)0x7fff001fc4bb = 0x80;
    *(uint8_t*)0x7fff001fc4ba = 0x18;
    *(uint8_t*)0x7fff001fc4b9 = 0x5f;
    *(uint64_t*)0x7fff001fc4b8 = v45378;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc4b7 = 0x3d;
    *(uint8_t*)0x7fff001fc4b6 = 0xba;
    *(uint8_t*)0x7fff001fc4b5 = 0xe1;
    *(uint8_t*)0x7fff001fc4b4 = 0x58;
    *(uint8_t*)0x7fff001fc4b3 = 0x2e;
    *(uint8_t*)0x7fff001fc4b2 = 0x83;
    *(uint8_t*)0x7fff001fc4b1 = 0x6;
    *(uint64_t*)0x7fff001fc4b0 = v45226;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc4af = 0x0;
    *(uint8_t*)0x7fff001fc4ae = 0x0;
    *(uint8_t*)0x7fff001fc4ad = 0x0;
    *(uint8_t*)0x7fff001fc4ac = 0x0;
    *(uint8_t*)0x7fff001fc4ab = 0x0;
    *(uint8_t*)0x7fff001fc4aa = 0x0;
    *(uint8_t*)0x7fff001fc4a9 = 0x0;
    *(uint64_t*)0x7fff001fc4a8 = v45272;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc4a7 = 0x81;
    *(uint8_t*)0x7fff001fc4a6 = 0xaf;
    *(uint8_t*)0x7fff001fc4a5 = 0x6d;
    *(uint8_t*)0x7fff001fc4a4 = 0xbf;
    *(uint8_t*)0x7fff001fc4a3 = 0x49;
    *(uint8_t*)0x7fff001fc4a2 = 0x21;
    *(uint8_t*)0x7fff001fc4a1 = 0x46;
    *(uint64_t*)0x7fff001fc4a0 = v45332;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc47f = 0x0;
    *(uint8_t*)0x7fff001fc47e = 0x0;
    *(uint8_t*)0x7fff001fc47d = 0x0;
    *(uint8_t*)0x7fff001fc47c = 0x1;
    *(uint8_t*)0x7fff001fc47b = 0x80;
    *(uint8_t*)0x7fff001fc47a = 0x3;
    *(uint8_t*)0x7fff001fc479 = 0x2c;
    *(uint64_t*)0x7fff001fc478 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc477 = 0x0;
    *(uint8_t*)0x7fff001fc476 = 0x0;
    *(uint8_t*)0x7fff001fc475 = 0x0;
    *(uint8_t*)0x7fff001fc474 = 0x1;
    *(uint8_t*)0x7fff001fc473 = 0x80;
    *(uint8_t*)0x7fff001fc472 = 0x3;
    *(uint8_t*)0x7fff001fc471 = 0x2b;
    *(uint64_t*)0x7fff001fc470 = v45630;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc46f = 0x0;
    *(uint8_t*)0x7fff001fc46e = 0x0;
    *(uint8_t*)0x7fff001fc46d = 0x0;
    *(uint8_t*)0x7fff001fc46c = 0x0;
    *(uint8_t*)0x7fff001fc46b = 0x0;
    *(uint8_t*)0x7fff001fc46a = 0x0;
    *(uint8_t*)0x7fff001fc469 = 0x0;
    *(uint64_t*)0x7fff001fc468 = v45615;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc467 = t584;
    *(uint8_t*)0x7fff001fc466 = t585;
    *(uint8_t*)0x7fff001fc465 = t586;
    *(uint8_t*)0x7fff001fc464 = t587;
    *(uint8_t*)0x7fff001fc463 = t588;
    *(uint8_t*)0x7fff001fc462 = t589;
    *(uint8_t*)0x7fff001fc461 = t590;
    *(uint64_t*)0x7fff001fc460 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc45f = 0x0;
    *(uint8_t*)0x7fff001fc45e = 0x0;
    *(uint8_t*)0x7fff001fc45d = 0x0;
    *(uint8_t*)0x7fff001fc45c = 0x1;
    *(uint8_t*)0x7fff001fc45b = 0x80;
    *(uint8_t*)0x7fff001fc45a = 0x18;
    *(uint8_t*)0x7fff001fc459 = 0x5f;
    *(uint64_t*)0x7fff001fc458 = v45646;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc457 = 0x3d;
    *(uint8_t*)0x7fff001fc456 = 0xba;
    *(uint8_t*)0x7fff001fc455 = 0xe1;
    *(uint8_t*)0x7fff001fc454 = 0x58;
    *(uint8_t*)0x7fff001fc453 = 0x2e;
    *(uint8_t*)0x7fff001fc452 = 0x83;
    *(uint8_t*)0x7fff001fc451 = 0x6;
    *(uint64_t*)0x7fff001fc450 = v45494;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc44f = 0x0;
    *(uint8_t*)0x7fff001fc44e = 0x0;
    *(uint8_t*)0x7fff001fc44d = 0x0;
    *(uint8_t*)0x7fff001fc44c = 0x0;
    *(uint8_t*)0x7fff001fc44b = 0x0;
    *(uint8_t*)0x7fff001fc44a = 0x0;
    *(uint8_t*)0x7fff001fc449 = 0x0;
    *(uint64_t*)0x7fff001fc448 = v45540;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc447 = 0x81;
    *(uint8_t*)0x7fff001fc446 = 0xaf;
    *(uint8_t*)0x7fff001fc445 = 0x6d;
    *(uint8_t*)0x7fff001fc444 = 0xbf;
    *(uint8_t*)0x7fff001fc443 = 0x49;
    *(uint8_t*)0x7fff001fc442 = 0x21;
    *(uint8_t*)0x7fff001fc441 = 0x46;
    *(uint64_t*)0x7fff001fc440 = v45600;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc41f = 0x0;
    *(uint8_t*)0x7fff001fc41e = 0x0;
    *(uint8_t*)0x7fff001fc41d = 0x0;
    *(uint8_t*)0x7fff001fc41c = 0x1;
    *(uint8_t*)0x7fff001fc41b = 0x80;
    *(uint8_t*)0x7fff001fc41a = 0x3;
    *(uint8_t*)0x7fff001fc419 = 0x2c;
    *(uint64_t*)0x7fff001fc418 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc417 = 0x0;
    *(uint8_t*)0x7fff001fc416 = 0x0;
    *(uint8_t*)0x7fff001fc415 = 0x0;
    *(uint8_t*)0x7fff001fc414 = 0x1;
    *(uint8_t*)0x7fff001fc413 = 0x80;
    *(uint8_t*)0x7fff001fc412 = 0x3;
    *(uint8_t*)0x7fff001fc411 = 0x2b;
    *(uint64_t*)0x7fff001fc410 = v45898;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc40f = 0x0;
    *(uint8_t*)0x7fff001fc40e = 0x0;
    *(uint8_t*)0x7fff001fc40d = 0x0;
    *(uint8_t*)0x7fff001fc40c = 0x0;
    *(uint8_t*)0x7fff001fc40b = 0x0;
    *(uint8_t*)0x7fff001fc40a = 0x0;
    *(uint8_t*)0x7fff001fc409 = 0x0;
    *(uint64_t*)0x7fff001fc408 = v45883;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc407 = t584;
    *(uint8_t*)0x7fff001fc406 = t585;
    *(uint8_t*)0x7fff001fc405 = t586;
    *(uint8_t*)0x7fff001fc404 = t587;
    *(uint8_t*)0x7fff001fc403 = t588;
    *(uint8_t*)0x7fff001fc402 = t589;
    *(uint8_t*)0x7fff001fc401 = t590;
    *(uint64_t*)0x7fff001fc400 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc3ff = 0x0;
    *(uint8_t*)0x7fff001fc3fe = 0x0;
    *(uint8_t*)0x7fff001fc3fd = 0x0;
    *(uint8_t*)0x7fff001fc3fc = 0x1;
    *(uint8_t*)0x7fff001fc3fb = 0x80;
    *(uint8_t*)0x7fff001fc3fa = 0x18;
    *(uint8_t*)0x7fff001fc3f9 = 0x5f;
    *(uint64_t*)0x7fff001fc3f8 = v45914;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc3f7 = 0x3d;
    *(uint8_t*)0x7fff001fc3f6 = 0xba;
    *(uint8_t*)0x7fff001fc3f5 = 0xe1;
    *(uint8_t*)0x7fff001fc3f4 = 0x58;
    *(uint8_t*)0x7fff001fc3f3 = 0x2e;
    *(uint8_t*)0x7fff001fc3f2 = 0x83;
    *(uint8_t*)0x7fff001fc3f1 = 0x6;
    *(uint64_t*)0x7fff001fc3f0 = v45762;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc3ef = 0x0;
    *(uint8_t*)0x7fff001fc3ee = 0x0;
    *(uint8_t*)0x7fff001fc3ed = 0x0;
    *(uint8_t*)0x7fff001fc3ec = 0x0;
    *(uint8_t*)0x7fff001fc3eb = 0x0;
    *(uint8_t*)0x7fff001fc3ea = 0x0;
    *(uint8_t*)0x7fff001fc3e9 = 0x0;
    *(uint64_t*)0x7fff001fc3e8 = v45808;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc3e7 = 0x81;
    *(uint8_t*)0x7fff001fc3e6 = 0xaf;
    *(uint8_t*)0x7fff001fc3e5 = 0x6d;
    *(uint8_t*)0x7fff001fc3e4 = 0xbf;
    *(uint8_t*)0x7fff001fc3e3 = 0x49;
    *(uint8_t*)0x7fff001fc3e2 = 0x21;
    *(uint8_t*)0x7fff001fc3e1 = 0x46;
    *(uint64_t*)0x7fff001fc3e0 = v45868;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc3bf = 0x0;
    *(uint8_t*)0x7fff001fc3be = 0x0;
    *(uint8_t*)0x7fff001fc3bd = 0x0;
    *(uint8_t*)0x7fff001fc3bc = 0x1;
    *(uint8_t*)0x7fff001fc3bb = 0x80;
    *(uint8_t*)0x7fff001fc3ba = 0x3;
    *(uint8_t*)0x7fff001fc3b9 = 0x2c;
    *(uint64_t*)0x7fff001fc3b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc3b7 = 0x0;
    *(uint8_t*)0x7fff001fc3b6 = 0x0;
    *(uint8_t*)0x7fff001fc3b5 = 0x0;
    *(uint8_t*)0x7fff001fc3b4 = 0x1;
    *(uint8_t*)0x7fff001fc3b3 = 0x80;
    *(uint8_t*)0x7fff001fc3b2 = 0x3;
    *(uint8_t*)0x7fff001fc3b1 = 0x2b;
    *(uint64_t*)0x7fff001fc3b0 = v46166;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc3af = 0x0;
    *(uint8_t*)0x7fff001fc3ae = 0x0;
    *(uint8_t*)0x7fff001fc3ad = 0x0;
    *(uint8_t*)0x7fff001fc3ac = 0x0;
    *(uint8_t*)0x7fff001fc3ab = 0x0;
    *(uint8_t*)0x7fff001fc3aa = 0x0;
    *(uint8_t*)0x7fff001fc3a9 = 0x0;
    *(uint64_t*)0x7fff001fc3a8 = v46151;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc3a7 = t584;
    *(uint8_t*)0x7fff001fc3a6 = t585;
    *(uint8_t*)0x7fff001fc3a5 = t586;
    *(uint8_t*)0x7fff001fc3a4 = t587;
    *(uint8_t*)0x7fff001fc3a3 = t588;
    *(uint8_t*)0x7fff001fc3a2 = t589;
    *(uint8_t*)0x7fff001fc3a1 = t590;
    *(uint64_t*)0x7fff001fc3a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc39f = 0x0;
    *(uint8_t*)0x7fff001fc39e = 0x0;
    *(uint8_t*)0x7fff001fc39d = 0x0;
    *(uint8_t*)0x7fff001fc39c = 0x1;
    *(uint8_t*)0x7fff001fc39b = 0x80;
    *(uint8_t*)0x7fff001fc39a = 0x18;
    *(uint8_t*)0x7fff001fc399 = 0x5f;
    *(uint64_t*)0x7fff001fc398 = v46182;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc397 = 0x3d;
    *(uint8_t*)0x7fff001fc396 = 0xba;
    *(uint8_t*)0x7fff001fc395 = 0xe1;
    *(uint8_t*)0x7fff001fc394 = 0x58;
    *(uint8_t*)0x7fff001fc393 = 0x2e;
    *(uint8_t*)0x7fff001fc392 = 0x83;
    *(uint8_t*)0x7fff001fc391 = 0x6;
    *(uint64_t*)0x7fff001fc390 = v46030;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc38f = 0x0;
    *(uint8_t*)0x7fff001fc38e = 0x0;
    *(uint8_t*)0x7fff001fc38d = 0x0;
    *(uint8_t*)0x7fff001fc38c = 0x0;
    *(uint8_t*)0x7fff001fc38b = 0x0;
    *(uint8_t*)0x7fff001fc38a = 0x0;
    *(uint8_t*)0x7fff001fc389 = 0x0;
    *(uint64_t*)0x7fff001fc388 = v46076;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc387 = 0x81;
    *(uint8_t*)0x7fff001fc386 = 0xaf;
    *(uint8_t*)0x7fff001fc385 = 0x6d;
    *(uint8_t*)0x7fff001fc384 = 0xbf;
    *(uint8_t*)0x7fff001fc383 = 0x49;
    *(uint8_t*)0x7fff001fc382 = 0x21;
    *(uint8_t*)0x7fff001fc381 = 0x46;
    *(uint64_t*)0x7fff001fc380 = v46136;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc35f = 0x0;
    *(uint8_t*)0x7fff001fc35e = 0x0;
    *(uint8_t*)0x7fff001fc35d = 0x0;
    *(uint8_t*)0x7fff001fc35c = 0x1;
    *(uint8_t*)0x7fff001fc35b = 0x80;
    *(uint8_t*)0x7fff001fc35a = 0x3;
    *(uint8_t*)0x7fff001fc359 = 0x2c;
    *(uint64_t*)0x7fff001fc358 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc357 = 0x0;
    *(uint8_t*)0x7fff001fc356 = 0x0;
    *(uint8_t*)0x7fff001fc355 = 0x0;
    *(uint8_t*)0x7fff001fc354 = 0x1;
    *(uint8_t*)0x7fff001fc353 = 0x80;
    *(uint8_t*)0x7fff001fc352 = 0x3;
    *(uint8_t*)0x7fff001fc351 = 0x2b;
    *(uint64_t*)0x7fff001fc350 = v46434;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc34f = 0x0;
    *(uint8_t*)0x7fff001fc34e = 0x0;
    *(uint8_t*)0x7fff001fc34d = 0x0;
    *(uint8_t*)0x7fff001fc34c = 0x0;
    *(uint8_t*)0x7fff001fc34b = 0x0;
    *(uint8_t*)0x7fff001fc34a = 0x0;
    *(uint8_t*)0x7fff001fc349 = 0x0;
    *(uint64_t*)0x7fff001fc348 = v46419;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc347 = t584;
    *(uint8_t*)0x7fff001fc346 = t585;
    *(uint8_t*)0x7fff001fc345 = t586;
    *(uint8_t*)0x7fff001fc344 = t587;
    *(uint8_t*)0x7fff001fc343 = t588;
    *(uint8_t*)0x7fff001fc342 = t589;
    *(uint8_t*)0x7fff001fc341 = t590;
    *(uint64_t*)0x7fff001fc340 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc33f = 0x0;
    *(uint8_t*)0x7fff001fc33e = 0x0;
    *(uint8_t*)0x7fff001fc33d = 0x0;
    *(uint8_t*)0x7fff001fc33c = 0x1;
    *(uint8_t*)0x7fff001fc33b = 0x80;
    *(uint8_t*)0x7fff001fc33a = 0x18;
    *(uint8_t*)0x7fff001fc339 = 0x5f;
    *(uint64_t*)0x7fff001fc338 = v46450;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc337 = 0x3d;
    *(uint8_t*)0x7fff001fc336 = 0xba;
    *(uint8_t*)0x7fff001fc335 = 0xe1;
    *(uint8_t*)0x7fff001fc334 = 0x58;
    *(uint8_t*)0x7fff001fc333 = 0x2e;
    *(uint8_t*)0x7fff001fc332 = 0x83;
    *(uint8_t*)0x7fff001fc331 = 0x6;
    *(uint64_t*)0x7fff001fc330 = v46298;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc32f = 0x0;
    *(uint8_t*)0x7fff001fc32e = 0x0;
    *(uint8_t*)0x7fff001fc32d = 0x0;
    *(uint8_t*)0x7fff001fc32c = 0x0;
    *(uint8_t*)0x7fff001fc32b = 0x0;
    *(uint8_t*)0x7fff001fc32a = 0x0;
    *(uint8_t*)0x7fff001fc329 = 0x0;
    *(uint64_t*)0x7fff001fc328 = v46344;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc327 = 0x81;
    *(uint8_t*)0x7fff001fc326 = 0xaf;
    *(uint8_t*)0x7fff001fc325 = 0x6d;
    *(uint8_t*)0x7fff001fc324 = 0xbf;
    *(uint8_t*)0x7fff001fc323 = 0x49;
    *(uint8_t*)0x7fff001fc322 = 0x21;
    *(uint8_t*)0x7fff001fc321 = 0x46;
    *(uint64_t*)0x7fff001fc320 = v46404;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc2ff = 0x0;
    *(uint8_t*)0x7fff001fc2fe = 0x0;
    *(uint8_t*)0x7fff001fc2fd = 0x0;
    *(uint8_t*)0x7fff001fc2fc = 0x1;
    *(uint8_t*)0x7fff001fc2fb = 0x80;
    *(uint8_t*)0x7fff001fc2fa = 0x3;
    *(uint8_t*)0x7fff001fc2f9 = 0x2c;
    *(uint64_t*)0x7fff001fc2f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc2f7 = 0x0;
    *(uint8_t*)0x7fff001fc2f6 = 0x0;
    *(uint8_t*)0x7fff001fc2f5 = 0x0;
    *(uint8_t*)0x7fff001fc2f4 = 0x1;
    *(uint8_t*)0x7fff001fc2f3 = 0x80;
    *(uint8_t*)0x7fff001fc2f2 = 0x3;
    *(uint8_t*)0x7fff001fc2f1 = 0x2b;
    *(uint64_t*)0x7fff001fc2f0 = v46702;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc2ef = 0x0;
    *(uint8_t*)0x7fff001fc2ee = 0x0;
    *(uint8_t*)0x7fff001fc2ed = 0x0;
    *(uint8_t*)0x7fff001fc2ec = 0x0;
    *(uint8_t*)0x7fff001fc2eb = 0x0;
    *(uint8_t*)0x7fff001fc2ea = 0x0;
    *(uint8_t*)0x7fff001fc2e9 = 0x0;
    *(uint64_t*)0x7fff001fc2e8 = v46687;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc2e7 = t584;
    *(uint8_t*)0x7fff001fc2e6 = t585;
    *(uint8_t*)0x7fff001fc2e5 = t586;
    *(uint8_t*)0x7fff001fc2e4 = t587;
    *(uint8_t*)0x7fff001fc2e3 = t588;
    *(uint8_t*)0x7fff001fc2e2 = t589;
    *(uint8_t*)0x7fff001fc2e1 = t590;
    *(uint64_t*)0x7fff001fc2e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc2df = 0x0;
    *(uint8_t*)0x7fff001fc2de = 0x0;
    *(uint8_t*)0x7fff001fc2dd = 0x0;
    *(uint8_t*)0x7fff001fc2dc = 0x1;
    *(uint8_t*)0x7fff001fc2db = 0x80;
    *(uint8_t*)0x7fff001fc2da = 0x18;
    *(uint8_t*)0x7fff001fc2d9 = 0x5f;
    *(uint64_t*)0x7fff001fc2d8 = v46718;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc2d7 = 0x3d;
    *(uint8_t*)0x7fff001fc2d6 = 0xba;
    *(uint8_t*)0x7fff001fc2d5 = 0xe1;
    *(uint8_t*)0x7fff001fc2d4 = 0x58;
    *(uint8_t*)0x7fff001fc2d3 = 0x2e;
    *(uint8_t*)0x7fff001fc2d2 = 0x83;
    *(uint8_t*)0x7fff001fc2d1 = 0x6;
    *(uint64_t*)0x7fff001fc2d0 = v46566;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc2cf = 0x0;
    *(uint8_t*)0x7fff001fc2ce = 0x0;
    *(uint8_t*)0x7fff001fc2cd = 0x0;
    *(uint8_t*)0x7fff001fc2cc = 0x0;
    *(uint8_t*)0x7fff001fc2cb = 0x0;
    *(uint8_t*)0x7fff001fc2ca = 0x0;
    *(uint8_t*)0x7fff001fc2c9 = 0x0;
    *(uint64_t*)0x7fff001fc2c8 = v46612;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc2c7 = 0x81;
    *(uint8_t*)0x7fff001fc2c6 = 0xaf;
    *(uint8_t*)0x7fff001fc2c5 = 0x6d;
    *(uint8_t*)0x7fff001fc2c4 = 0xbf;
    *(uint8_t*)0x7fff001fc2c3 = 0x49;
    *(uint8_t*)0x7fff001fc2c2 = 0x21;
    *(uint8_t*)0x7fff001fc2c1 = 0x46;
    *(uint64_t*)0x7fff001fc2c0 = v46672;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc29f = 0x0;
    *(uint8_t*)0x7fff001fc29e = 0x0;
    *(uint8_t*)0x7fff001fc29d = 0x0;
    *(uint8_t*)0x7fff001fc29c = 0x1;
    *(uint8_t*)0x7fff001fc29b = 0x80;
    *(uint8_t*)0x7fff001fc29a = 0x3;
    *(uint8_t*)0x7fff001fc299 = 0x2c;
    *(uint64_t*)0x7fff001fc298 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc297 = 0x0;
    *(uint8_t*)0x7fff001fc296 = 0x0;
    *(uint8_t*)0x7fff001fc295 = 0x0;
    *(uint8_t*)0x7fff001fc294 = 0x1;
    *(uint8_t*)0x7fff001fc293 = 0x80;
    *(uint8_t*)0x7fff001fc292 = 0x3;
    *(uint8_t*)0x7fff001fc291 = 0x2b;
    *(uint64_t*)0x7fff001fc290 = v46970;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc28f = 0x0;
    *(uint8_t*)0x7fff001fc28e = 0x0;
    *(uint8_t*)0x7fff001fc28d = 0x0;
    *(uint8_t*)0x7fff001fc28c = 0x0;
    *(uint8_t*)0x7fff001fc28b = 0x0;
    *(uint8_t*)0x7fff001fc28a = 0x0;
    *(uint8_t*)0x7fff001fc289 = 0x0;
    *(uint64_t*)0x7fff001fc288 = v46955;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc287 = t584;
    *(uint8_t*)0x7fff001fc286 = t585;
    *(uint8_t*)0x7fff001fc285 = t586;
    *(uint8_t*)0x7fff001fc284 = t587;
    *(uint8_t*)0x7fff001fc283 = t588;
    *(uint8_t*)0x7fff001fc282 = t589;
    *(uint8_t*)0x7fff001fc281 = t590;
    *(uint64_t*)0x7fff001fc280 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc27f = 0x0;
    *(uint8_t*)0x7fff001fc27e = 0x0;
    *(uint8_t*)0x7fff001fc27d = 0x0;
    *(uint8_t*)0x7fff001fc27c = 0x1;
    *(uint8_t*)0x7fff001fc27b = 0x80;
    *(uint8_t*)0x7fff001fc27a = 0x18;
    *(uint8_t*)0x7fff001fc279 = 0x5f;
    *(uint64_t*)0x7fff001fc278 = v46986;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc277 = 0x3d;
    *(uint8_t*)0x7fff001fc276 = 0xba;
    *(uint8_t*)0x7fff001fc275 = 0xe1;
    *(uint8_t*)0x7fff001fc274 = 0x58;
    *(uint8_t*)0x7fff001fc273 = 0x2e;
    *(uint8_t*)0x7fff001fc272 = 0x83;
    *(uint8_t*)0x7fff001fc271 = 0x6;
    *(uint64_t*)0x7fff001fc270 = v46834;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc26f = 0x0;
    *(uint8_t*)0x7fff001fc26e = 0x0;
    *(uint8_t*)0x7fff001fc26d = 0x0;
    *(uint8_t*)0x7fff001fc26c = 0x0;
    *(uint8_t*)0x7fff001fc26b = 0x0;
    *(uint8_t*)0x7fff001fc26a = 0x0;
    *(uint8_t*)0x7fff001fc269 = 0x0;
    *(uint64_t*)0x7fff001fc268 = v46880;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc267 = 0x81;
    *(uint8_t*)0x7fff001fc266 = 0xaf;
    *(uint8_t*)0x7fff001fc265 = 0x6d;
    *(uint8_t*)0x7fff001fc264 = 0xbf;
    *(uint8_t*)0x7fff001fc263 = 0x49;
    *(uint8_t*)0x7fff001fc262 = 0x21;
    *(uint8_t*)0x7fff001fc261 = 0x46;
    *(uint64_t*)0x7fff001fc260 = v46940;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc23f = 0x0;
    *(uint8_t*)0x7fff001fc23e = 0x0;
    *(uint8_t*)0x7fff001fc23d = 0x0;
    *(uint8_t*)0x7fff001fc23c = 0x1;
    *(uint8_t*)0x7fff001fc23b = 0x80;
    *(uint8_t*)0x7fff001fc23a = 0x3;
    *(uint8_t*)0x7fff001fc239 = 0x2c;
    *(uint64_t*)0x7fff001fc238 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc237 = 0x0;
    *(uint8_t*)0x7fff001fc236 = 0x0;
    *(uint8_t*)0x7fff001fc235 = 0x0;
    *(uint8_t*)0x7fff001fc234 = 0x1;
    *(uint8_t*)0x7fff001fc233 = 0x80;
    *(uint8_t*)0x7fff001fc232 = 0x3;
    *(uint8_t*)0x7fff001fc231 = 0x2b;
    *(uint64_t*)0x7fff001fc230 = v47238;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc22f = 0x0;
    *(uint8_t*)0x7fff001fc22e = 0x0;
    *(uint8_t*)0x7fff001fc22d = 0x0;
    *(uint8_t*)0x7fff001fc22c = 0x0;
    *(uint8_t*)0x7fff001fc22b = 0x0;
    *(uint8_t*)0x7fff001fc22a = 0x0;
    *(uint8_t*)0x7fff001fc229 = 0x0;
    *(uint64_t*)0x7fff001fc228 = v47223;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc227 = t584;
    *(uint8_t*)0x7fff001fc226 = t585;
    *(uint8_t*)0x7fff001fc225 = t586;
    *(uint8_t*)0x7fff001fc224 = t587;
    *(uint8_t*)0x7fff001fc223 = t588;
    *(uint8_t*)0x7fff001fc222 = t589;
    *(uint8_t*)0x7fff001fc221 = t590;
    *(uint64_t*)0x7fff001fc220 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc21f = 0x0;
    *(uint8_t*)0x7fff001fc21e = 0x0;
    *(uint8_t*)0x7fff001fc21d = 0x0;
    *(uint8_t*)0x7fff001fc21c = 0x1;
    *(uint8_t*)0x7fff001fc21b = 0x80;
    *(uint8_t*)0x7fff001fc21a = 0x18;
    *(uint8_t*)0x7fff001fc219 = 0x5f;
    *(uint64_t*)0x7fff001fc218 = v47254;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc217 = 0x3d;
    *(uint8_t*)0x7fff001fc216 = 0xba;
    *(uint8_t*)0x7fff001fc215 = 0xe1;
    *(uint8_t*)0x7fff001fc214 = 0x58;
    *(uint8_t*)0x7fff001fc213 = 0x2e;
    *(uint8_t*)0x7fff001fc212 = 0x83;
    *(uint8_t*)0x7fff001fc211 = 0x6;
    *(uint64_t*)0x7fff001fc210 = v47102;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc20f = 0x0;
    *(uint8_t*)0x7fff001fc20e = 0x0;
    *(uint8_t*)0x7fff001fc20d = 0x0;
    *(uint8_t*)0x7fff001fc20c = 0x0;
    *(uint8_t*)0x7fff001fc20b = 0x0;
    *(uint8_t*)0x7fff001fc20a = 0x0;
    *(uint8_t*)0x7fff001fc209 = 0x0;
    *(uint64_t*)0x7fff001fc208 = v47148;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc207 = 0x81;
    *(uint8_t*)0x7fff001fc206 = 0xaf;
    *(uint8_t*)0x7fff001fc205 = 0x6d;
    *(uint8_t*)0x7fff001fc204 = 0xbf;
    *(uint8_t*)0x7fff001fc203 = 0x49;
    *(uint8_t*)0x7fff001fc202 = 0x21;
    *(uint8_t*)0x7fff001fc201 = 0x46;
    *(uint64_t*)0x7fff001fc200 = v47208;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc1df = 0x0;
    *(uint8_t*)0x7fff001fc1de = 0x0;
    *(uint8_t*)0x7fff001fc1dd = 0x0;
    *(uint8_t*)0x7fff001fc1dc = 0x1;
    *(uint8_t*)0x7fff001fc1db = 0x80;
    *(uint8_t*)0x7fff001fc1da = 0x3;
    *(uint8_t*)0x7fff001fc1d9 = 0x2c;
    *(uint64_t*)0x7fff001fc1d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc1d7 = 0x0;
    *(uint8_t*)0x7fff001fc1d6 = 0x0;
    *(uint8_t*)0x7fff001fc1d5 = 0x0;
    *(uint8_t*)0x7fff001fc1d4 = 0x1;
    *(uint8_t*)0x7fff001fc1d3 = 0x80;
    *(uint8_t*)0x7fff001fc1d2 = 0x3;
    *(uint8_t*)0x7fff001fc1d1 = 0x2b;
    *(uint64_t*)0x7fff001fc1d0 = v47506;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc1cf = 0x0;
    *(uint8_t*)0x7fff001fc1ce = 0x0;
    *(uint8_t*)0x7fff001fc1cd = 0x0;
    *(uint8_t*)0x7fff001fc1cc = 0x0;
    *(uint8_t*)0x7fff001fc1cb = 0x0;
    *(uint8_t*)0x7fff001fc1ca = 0x0;
    *(uint8_t*)0x7fff001fc1c9 = 0x0;
    *(uint64_t*)0x7fff001fc1c8 = v47491;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc1c7 = t584;
    *(uint8_t*)0x7fff001fc1c6 = t585;
    *(uint8_t*)0x7fff001fc1c5 = t586;
    *(uint8_t*)0x7fff001fc1c4 = t587;
    *(uint8_t*)0x7fff001fc1c3 = t588;
    *(uint8_t*)0x7fff001fc1c2 = t589;
    *(uint8_t*)0x7fff001fc1c1 = t590;
    *(uint64_t*)0x7fff001fc1c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc1bf = 0x0;
    *(uint8_t*)0x7fff001fc1be = 0x0;
    *(uint8_t*)0x7fff001fc1bd = 0x0;
    *(uint8_t*)0x7fff001fc1bc = 0x1;
    *(uint8_t*)0x7fff001fc1bb = 0x80;
    *(uint8_t*)0x7fff001fc1ba = 0x18;
    *(uint8_t*)0x7fff001fc1b9 = 0x5f;
    *(uint64_t*)0x7fff001fc1b8 = v47522;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc1b7 = 0x3d;
    *(uint8_t*)0x7fff001fc1b6 = 0xba;
    *(uint8_t*)0x7fff001fc1b5 = 0xe1;
    *(uint8_t*)0x7fff001fc1b4 = 0x58;
    *(uint8_t*)0x7fff001fc1b3 = 0x2e;
    *(uint8_t*)0x7fff001fc1b2 = 0x83;
    *(uint8_t*)0x7fff001fc1b1 = 0x6;
    *(uint64_t*)0x7fff001fc1b0 = v47370;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc1af = 0x0;
    *(uint8_t*)0x7fff001fc1ae = 0x0;
    *(uint8_t*)0x7fff001fc1ad = 0x0;
    *(uint8_t*)0x7fff001fc1ac = 0x0;
    *(uint8_t*)0x7fff001fc1ab = 0x0;
    *(uint8_t*)0x7fff001fc1aa = 0x0;
    *(uint8_t*)0x7fff001fc1a9 = 0x0;
    *(uint64_t*)0x7fff001fc1a8 = v47416;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc1a7 = 0x81;
    *(uint8_t*)0x7fff001fc1a6 = 0xaf;
    *(uint8_t*)0x7fff001fc1a5 = 0x6d;
    *(uint8_t*)0x7fff001fc1a4 = 0xbf;
    *(uint8_t*)0x7fff001fc1a3 = 0x49;
    *(uint8_t*)0x7fff001fc1a2 = 0x21;
    *(uint8_t*)0x7fff001fc1a1 = 0x46;
    *(uint64_t*)0x7fff001fc1a0 = v47476;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc17f = 0x0;
    *(uint8_t*)0x7fff001fc17e = 0x0;
    *(uint8_t*)0x7fff001fc17d = 0x0;
    *(uint8_t*)0x7fff001fc17c = 0x1;
    *(uint8_t*)0x7fff001fc17b = 0x80;
    *(uint8_t*)0x7fff001fc17a = 0x3;
    *(uint8_t*)0x7fff001fc179 = 0x2c;
    *(uint64_t*)0x7fff001fc178 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc177 = 0x0;
    *(uint8_t*)0x7fff001fc176 = 0x0;
    *(uint8_t*)0x7fff001fc175 = 0x0;
    *(uint8_t*)0x7fff001fc174 = 0x1;
    *(uint8_t*)0x7fff001fc173 = 0x80;
    *(uint8_t*)0x7fff001fc172 = 0x3;
    *(uint8_t*)0x7fff001fc171 = 0x2b;
    *(uint64_t*)0x7fff001fc170 = v47774;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc16f = 0x0;
    *(uint8_t*)0x7fff001fc16e = 0x0;
    *(uint8_t*)0x7fff001fc16d = 0x0;
    *(uint8_t*)0x7fff001fc16c = 0x0;
    *(uint8_t*)0x7fff001fc16b = 0x0;
    *(uint8_t*)0x7fff001fc16a = 0x0;
    *(uint8_t*)0x7fff001fc169 = 0x0;
    *(uint64_t*)0x7fff001fc168 = v47759;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc167 = t584;
    *(uint8_t*)0x7fff001fc166 = t585;
    *(uint8_t*)0x7fff001fc165 = t586;
    *(uint8_t*)0x7fff001fc164 = t587;
    *(uint8_t*)0x7fff001fc163 = t588;
    *(uint8_t*)0x7fff001fc162 = t589;
    *(uint8_t*)0x7fff001fc161 = t590;
    *(uint64_t*)0x7fff001fc160 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc15f = 0x0;
    *(uint8_t*)0x7fff001fc15e = 0x0;
    *(uint8_t*)0x7fff001fc15d = 0x0;
    *(uint8_t*)0x7fff001fc15c = 0x1;
    *(uint8_t*)0x7fff001fc15b = 0x80;
    *(uint8_t*)0x7fff001fc15a = 0x18;
    *(uint8_t*)0x7fff001fc159 = 0x5f;
    *(uint64_t*)0x7fff001fc158 = v47790;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc157 = 0x3d;
    *(uint8_t*)0x7fff001fc156 = 0xba;
    *(uint8_t*)0x7fff001fc155 = 0xe1;
    *(uint8_t*)0x7fff001fc154 = 0x58;
    *(uint8_t*)0x7fff001fc153 = 0x2e;
    *(uint8_t*)0x7fff001fc152 = 0x83;
    *(uint8_t*)0x7fff001fc151 = 0x6;
    *(uint64_t*)0x7fff001fc150 = v47638;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc14f = 0x0;
    *(uint8_t*)0x7fff001fc14e = 0x0;
    *(uint8_t*)0x7fff001fc14d = 0x0;
    *(uint8_t*)0x7fff001fc14c = 0x0;
    *(uint8_t*)0x7fff001fc14b = 0x0;
    *(uint8_t*)0x7fff001fc14a = 0x0;
    *(uint8_t*)0x7fff001fc149 = 0x0;
    *(uint64_t*)0x7fff001fc148 = v47684;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc147 = 0x81;
    *(uint8_t*)0x7fff001fc146 = 0xaf;
    *(uint8_t*)0x7fff001fc145 = 0x6d;
    *(uint8_t*)0x7fff001fc144 = 0xbf;
    *(uint8_t*)0x7fff001fc143 = 0x49;
    *(uint8_t*)0x7fff001fc142 = 0x21;
    *(uint8_t*)0x7fff001fc141 = 0x46;
    *(uint64_t*)0x7fff001fc140 = v47744;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc11f = 0x0;
    *(uint8_t*)0x7fff001fc11e = 0x0;
    *(uint8_t*)0x7fff001fc11d = 0x0;
    *(uint8_t*)0x7fff001fc11c = 0x1;
    *(uint8_t*)0x7fff001fc11b = 0x80;
    *(uint8_t*)0x7fff001fc11a = 0x3;
    *(uint8_t*)0x7fff001fc119 = 0x2c;
    *(uint64_t*)0x7fff001fc118 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc117 = 0x0;
    *(uint8_t*)0x7fff001fc116 = 0x0;
    *(uint8_t*)0x7fff001fc115 = 0x0;
    *(uint8_t*)0x7fff001fc114 = 0x1;
    *(uint8_t*)0x7fff001fc113 = 0x80;
    *(uint8_t*)0x7fff001fc112 = 0x3;
    *(uint8_t*)0x7fff001fc111 = 0x2b;
    *(uint64_t*)0x7fff001fc110 = v48042;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc10f = 0x0;
    *(uint8_t*)0x7fff001fc10e = 0x0;
    *(uint8_t*)0x7fff001fc10d = 0x0;
    *(uint8_t*)0x7fff001fc10c = 0x0;
    *(uint8_t*)0x7fff001fc10b = 0x0;
    *(uint8_t*)0x7fff001fc10a = 0x0;
    *(uint8_t*)0x7fff001fc109 = 0x0;
    *(uint64_t*)0x7fff001fc108 = v48027;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc107 = t584;
    *(uint8_t*)0x7fff001fc106 = t585;
    *(uint8_t*)0x7fff001fc105 = t586;
    *(uint8_t*)0x7fff001fc104 = t587;
    *(uint8_t*)0x7fff001fc103 = t588;
    *(uint8_t*)0x7fff001fc102 = t589;
    *(uint8_t*)0x7fff001fc101 = t590;
    *(uint64_t*)0x7fff001fc100 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc0ff = 0x0;
    *(uint8_t*)0x7fff001fc0fe = 0x0;
    *(uint8_t*)0x7fff001fc0fd = 0x0;
    *(uint8_t*)0x7fff001fc0fc = 0x1;
    *(uint8_t*)0x7fff001fc0fb = 0x80;
    *(uint8_t*)0x7fff001fc0fa = 0x18;
    *(uint8_t*)0x7fff001fc0f9 = 0x5f;
    *(uint64_t*)0x7fff001fc0f8 = v48058;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc0f7 = 0x3d;
    *(uint8_t*)0x7fff001fc0f6 = 0xba;
    *(uint8_t*)0x7fff001fc0f5 = 0xe1;
    *(uint8_t*)0x7fff001fc0f4 = 0x58;
    *(uint8_t*)0x7fff001fc0f3 = 0x2e;
    *(uint8_t*)0x7fff001fc0f2 = 0x83;
    *(uint8_t*)0x7fff001fc0f1 = 0x6;
    *(uint64_t*)0x7fff001fc0f0 = v47906;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc0ef = 0x0;
    *(uint8_t*)0x7fff001fc0ee = 0x0;
    *(uint8_t*)0x7fff001fc0ed = 0x0;
    *(uint8_t*)0x7fff001fc0ec = 0x0;
    *(uint8_t*)0x7fff001fc0eb = 0x0;
    *(uint8_t*)0x7fff001fc0ea = 0x0;
    *(uint8_t*)0x7fff001fc0e9 = 0x0;
    *(uint64_t*)0x7fff001fc0e8 = v47952;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc0e7 = 0x81;
    *(uint8_t*)0x7fff001fc0e6 = 0xaf;
    *(uint8_t*)0x7fff001fc0e5 = 0x6d;
    *(uint8_t*)0x7fff001fc0e4 = 0xbf;
    *(uint8_t*)0x7fff001fc0e3 = 0x49;
    *(uint8_t*)0x7fff001fc0e2 = 0x21;
    *(uint8_t*)0x7fff001fc0e1 = 0x46;
    *(uint64_t*)0x7fff001fc0e0 = v48012;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc0bf = 0x0;
    *(uint8_t*)0x7fff001fc0be = 0x0;
    *(uint8_t*)0x7fff001fc0bd = 0x0;
    *(uint8_t*)0x7fff001fc0bc = 0x1;
    *(uint8_t*)0x7fff001fc0bb = 0x80;
    *(uint8_t*)0x7fff001fc0ba = 0x3;
    *(uint8_t*)0x7fff001fc0b9 = 0x2c;
    *(uint64_t*)0x7fff001fc0b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc0b7 = 0x0;
    *(uint8_t*)0x7fff001fc0b6 = 0x0;
    *(uint8_t*)0x7fff001fc0b5 = 0x0;
    *(uint8_t*)0x7fff001fc0b4 = 0x1;
    *(uint8_t*)0x7fff001fc0b3 = 0x80;
    *(uint8_t*)0x7fff001fc0b2 = 0x3;
    *(uint8_t*)0x7fff001fc0b1 = 0x2b;
    *(uint64_t*)0x7fff001fc0b0 = v48310;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc0af = 0x0;
    *(uint8_t*)0x7fff001fc0ae = 0x0;
    *(uint8_t*)0x7fff001fc0ad = 0x0;
    *(uint8_t*)0x7fff001fc0ac = 0x0;
    *(uint8_t*)0x7fff001fc0ab = 0x0;
    *(uint8_t*)0x7fff001fc0aa = 0x0;
    *(uint8_t*)0x7fff001fc0a9 = 0x0;
    *(uint64_t*)0x7fff001fc0a8 = v48295;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc0a7 = t584;
    *(uint8_t*)0x7fff001fc0a6 = t585;
    *(uint8_t*)0x7fff001fc0a5 = t586;
    *(uint8_t*)0x7fff001fc0a4 = t587;
    *(uint8_t*)0x7fff001fc0a3 = t588;
    *(uint8_t*)0x7fff001fc0a2 = t589;
    *(uint8_t*)0x7fff001fc0a1 = t590;
    *(uint64_t*)0x7fff001fc0a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc09f = 0x0;
    *(uint8_t*)0x7fff001fc09e = 0x0;
    *(uint8_t*)0x7fff001fc09d = 0x0;
    *(uint8_t*)0x7fff001fc09c = 0x1;
    *(uint8_t*)0x7fff001fc09b = 0x80;
    *(uint8_t*)0x7fff001fc09a = 0x18;
    *(uint8_t*)0x7fff001fc099 = 0x5f;
    *(uint64_t*)0x7fff001fc098 = v48326;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc097 = 0x3d;
    *(uint8_t*)0x7fff001fc096 = 0xba;
    *(uint8_t*)0x7fff001fc095 = 0xe1;
    *(uint8_t*)0x7fff001fc094 = 0x58;
    *(uint8_t*)0x7fff001fc093 = 0x2e;
    *(uint8_t*)0x7fff001fc092 = 0x83;
    *(uint8_t*)0x7fff001fc091 = 0x6;
    *(uint64_t*)0x7fff001fc090 = v48174;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc08f = 0x0;
    *(uint8_t*)0x7fff001fc08e = 0x0;
    *(uint8_t*)0x7fff001fc08d = 0x0;
    *(uint8_t*)0x7fff001fc08c = 0x0;
    *(uint8_t*)0x7fff001fc08b = 0x0;
    *(uint8_t*)0x7fff001fc08a = 0x0;
    *(uint8_t*)0x7fff001fc089 = 0x0;
    *(uint64_t*)0x7fff001fc088 = v48220;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc087 = 0x81;
    *(uint8_t*)0x7fff001fc086 = 0xaf;
    *(uint8_t*)0x7fff001fc085 = 0x6d;
    *(uint8_t*)0x7fff001fc084 = 0xbf;
    *(uint8_t*)0x7fff001fc083 = 0x49;
    *(uint8_t*)0x7fff001fc082 = 0x21;
    *(uint8_t*)0x7fff001fc081 = 0x46;
    *(uint64_t*)0x7fff001fc080 = v48280;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc05f = 0x0;
    *(uint8_t*)0x7fff001fc05e = 0x0;
    *(uint8_t*)0x7fff001fc05d = 0x0;
    *(uint8_t*)0x7fff001fc05c = 0x1;
    *(uint8_t*)0x7fff001fc05b = 0x80;
    *(uint8_t*)0x7fff001fc05a = 0x3;
    *(uint8_t*)0x7fff001fc059 = 0x2c;
    *(uint64_t*)0x7fff001fc058 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc057 = 0x0;
    *(uint8_t*)0x7fff001fc056 = 0x0;
    *(uint8_t*)0x7fff001fc055 = 0x0;
    *(uint8_t*)0x7fff001fc054 = 0x1;
    *(uint8_t*)0x7fff001fc053 = 0x80;
    *(uint8_t*)0x7fff001fc052 = 0x3;
    *(uint8_t*)0x7fff001fc051 = 0x2b;
    *(uint64_t*)0x7fff001fc050 = v48578;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc04f = 0x0;
    *(uint8_t*)0x7fff001fc04e = 0x0;
    *(uint8_t*)0x7fff001fc04d = 0x0;
    *(uint8_t*)0x7fff001fc04c = 0x0;
    *(uint8_t*)0x7fff001fc04b = 0x0;
    *(uint8_t*)0x7fff001fc04a = 0x0;
    *(uint8_t*)0x7fff001fc049 = 0x0;
    *(uint64_t*)0x7fff001fc048 = v48563;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc047 = t584;
    *(uint8_t*)0x7fff001fc046 = t585;
    *(uint8_t*)0x7fff001fc045 = t586;
    *(uint8_t*)0x7fff001fc044 = t587;
    *(uint8_t*)0x7fff001fc043 = t588;
    *(uint8_t*)0x7fff001fc042 = t589;
    *(uint8_t*)0x7fff001fc041 = t590;
    *(uint64_t*)0x7fff001fc040 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc03f = 0x0;
    *(uint8_t*)0x7fff001fc03e = 0x0;
    *(uint8_t*)0x7fff001fc03d = 0x0;
    *(uint8_t*)0x7fff001fc03c = 0x1;
    *(uint8_t*)0x7fff001fc03b = 0x80;
    *(uint8_t*)0x7fff001fc03a = 0x18;
    *(uint8_t*)0x7fff001fc039 = 0x5f;
    *(uint64_t*)0x7fff001fc038 = v48594;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc037 = 0x3d;
    *(uint8_t*)0x7fff001fc036 = 0xba;
    *(uint8_t*)0x7fff001fc035 = 0xe1;
    *(uint8_t*)0x7fff001fc034 = 0x58;
    *(uint8_t*)0x7fff001fc033 = 0x2e;
    *(uint8_t*)0x7fff001fc032 = 0x83;
    *(uint8_t*)0x7fff001fc031 = 0x6;
    *(uint64_t*)0x7fff001fc030 = v48442;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc02f = 0x0;
    *(uint8_t*)0x7fff001fc02e = 0x0;
    *(uint8_t*)0x7fff001fc02d = 0x0;
    *(uint8_t*)0x7fff001fc02c = 0x0;
    *(uint8_t*)0x7fff001fc02b = 0x0;
    *(uint8_t*)0x7fff001fc02a = 0x0;
    *(uint8_t*)0x7fff001fc029 = 0x0;
    *(uint64_t*)0x7fff001fc028 = v48488;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc027 = 0x81;
    *(uint8_t*)0x7fff001fc026 = 0xaf;
    *(uint8_t*)0x7fff001fc025 = 0x6d;
    *(uint8_t*)0x7fff001fc024 = 0xbf;
    *(uint8_t*)0x7fff001fc023 = 0x49;
    *(uint8_t*)0x7fff001fc022 = 0x21;
    *(uint8_t*)0x7fff001fc021 = 0x46;
    *(uint64_t*)0x7fff001fc020 = v48548;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbfff = 0x0;
    *(uint8_t*)0x7fff001fbffe = 0x0;
    *(uint8_t*)0x7fff001fbffd = 0x0;
    *(uint8_t*)0x7fff001fbffc = 0x1;
    *(uint8_t*)0x7fff001fbffb = 0x80;
    *(uint8_t*)0x7fff001fbffa = 0x3;
    *(uint8_t*)0x7fff001fbff9 = 0x2c;
    *(uint64_t*)0x7fff001fbff8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbff7 = 0x0;
    *(uint8_t*)0x7fff001fbff6 = 0x0;
    *(uint8_t*)0x7fff001fbff5 = 0x0;
    *(uint8_t*)0x7fff001fbff4 = 0x1;
    *(uint8_t*)0x7fff001fbff3 = 0x80;
    *(uint8_t*)0x7fff001fbff2 = 0x3;
    *(uint8_t*)0x7fff001fbff1 = 0x2b;
    *(uint64_t*)0x7fff001fbff0 = v48846;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbfef = 0x0;
    *(uint8_t*)0x7fff001fbfee = 0x0;
    *(uint8_t*)0x7fff001fbfed = 0x0;
    *(uint8_t*)0x7fff001fbfec = 0x0;
    *(uint8_t*)0x7fff001fbfeb = 0x0;
    *(uint8_t*)0x7fff001fbfea = 0x0;
    *(uint8_t*)0x7fff001fbfe9 = 0x0;
    *(uint64_t*)0x7fff001fbfe8 = v48831;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbfe7 = t584;
    *(uint8_t*)0x7fff001fbfe6 = t585;
    *(uint8_t*)0x7fff001fbfe5 = t586;
    *(uint8_t*)0x7fff001fbfe4 = t587;
    *(uint8_t*)0x7fff001fbfe3 = t588;
    *(uint8_t*)0x7fff001fbfe2 = t589;
    *(uint8_t*)0x7fff001fbfe1 = t590;
    *(uint64_t*)0x7fff001fbfe0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbfdf = 0x0;
    *(uint8_t*)0x7fff001fbfde = 0x0;
    *(uint8_t*)0x7fff001fbfdd = 0x0;
    *(uint8_t*)0x7fff001fbfdc = 0x1;
    *(uint8_t*)0x7fff001fbfdb = 0x80;
    *(uint8_t*)0x7fff001fbfda = 0x18;
    *(uint8_t*)0x7fff001fbfd9 = 0x5f;
    *(uint64_t*)0x7fff001fbfd8 = v48862;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbfd7 = 0x3d;
    *(uint8_t*)0x7fff001fbfd6 = 0xba;
    *(uint8_t*)0x7fff001fbfd5 = 0xe1;
    *(uint8_t*)0x7fff001fbfd4 = 0x58;
    *(uint8_t*)0x7fff001fbfd3 = 0x2e;
    *(uint8_t*)0x7fff001fbfd2 = 0x83;
    *(uint8_t*)0x7fff001fbfd1 = 0x6;
    *(uint64_t*)0x7fff001fbfd0 = v48710;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbfcf = 0x0;
    *(uint8_t*)0x7fff001fbfce = 0x0;
    *(uint8_t*)0x7fff001fbfcd = 0x0;
    *(uint8_t*)0x7fff001fbfcc = 0x0;
    *(uint8_t*)0x7fff001fbfcb = 0x0;
    *(uint8_t*)0x7fff001fbfca = 0x0;
    *(uint8_t*)0x7fff001fbfc9 = 0x0;
    *(uint64_t*)0x7fff001fbfc8 = v48756;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbfc7 = 0x81;
    *(uint8_t*)0x7fff001fbfc6 = 0xaf;
    *(uint8_t*)0x7fff001fbfc5 = 0x6d;
    *(uint8_t*)0x7fff001fbfc4 = 0xbf;
    *(uint8_t*)0x7fff001fbfc3 = 0x49;
    *(uint8_t*)0x7fff001fbfc2 = 0x21;
    *(uint8_t*)0x7fff001fbfc1 = 0x46;
    *(uint64_t*)0x7fff001fbfc0 = v48816;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbf9f = 0x0;
    *(uint8_t*)0x7fff001fbf9e = 0x0;
    *(uint8_t*)0x7fff001fbf9d = 0x0;
    *(uint8_t*)0x7fff001fbf9c = 0x1;
    *(uint8_t*)0x7fff001fbf9b = 0x80;
    *(uint8_t*)0x7fff001fbf9a = 0x3;
    *(uint8_t*)0x7fff001fbf99 = 0x2c;
    *(uint64_t*)0x7fff001fbf98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbf97 = 0x0;
    *(uint8_t*)0x7fff001fbf96 = 0x0;
    *(uint8_t*)0x7fff001fbf95 = 0x0;
    *(uint8_t*)0x7fff001fbf94 = 0x1;
    *(uint8_t*)0x7fff001fbf93 = 0x80;
    *(uint8_t*)0x7fff001fbf92 = 0x3;
    *(uint8_t*)0x7fff001fbf91 = 0x2b;
    *(uint64_t*)0x7fff001fbf90 = v49114;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbf8f = 0x0;
    *(uint8_t*)0x7fff001fbf8e = 0x0;
    *(uint8_t*)0x7fff001fbf8d = 0x0;
    *(uint8_t*)0x7fff001fbf8c = 0x0;
    *(uint8_t*)0x7fff001fbf8b = 0x0;
    *(uint8_t*)0x7fff001fbf8a = 0x0;
    *(uint8_t*)0x7fff001fbf89 = 0x0;
    *(uint64_t*)0x7fff001fbf88 = v49099;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbf87 = t584;
    *(uint8_t*)0x7fff001fbf86 = t585;
    *(uint8_t*)0x7fff001fbf85 = t586;
    *(uint8_t*)0x7fff001fbf84 = t587;
    *(uint8_t*)0x7fff001fbf83 = t588;
    *(uint8_t*)0x7fff001fbf82 = t589;
    *(uint8_t*)0x7fff001fbf81 = t590;
    *(uint64_t*)0x7fff001fbf80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbf7f = 0x0;
    *(uint8_t*)0x7fff001fbf7e = 0x0;
    *(uint8_t*)0x7fff001fbf7d = 0x0;
    *(uint8_t*)0x7fff001fbf7c = 0x1;
    *(uint8_t*)0x7fff001fbf7b = 0x80;
    *(uint8_t*)0x7fff001fbf7a = 0x18;
    *(uint8_t*)0x7fff001fbf79 = 0x5f;
    *(uint64_t*)0x7fff001fbf78 = v49130;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbf77 = 0x3d;
    *(uint8_t*)0x7fff001fbf76 = 0xba;
    *(uint8_t*)0x7fff001fbf75 = 0xe1;
    *(uint8_t*)0x7fff001fbf74 = 0x58;
    *(uint8_t*)0x7fff001fbf73 = 0x2e;
    *(uint8_t*)0x7fff001fbf72 = 0x83;
    *(uint8_t*)0x7fff001fbf71 = 0x6;
    *(uint64_t*)0x7fff001fbf70 = v48978;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbf6f = 0x0;
    *(uint8_t*)0x7fff001fbf6e = 0x0;
    *(uint8_t*)0x7fff001fbf6d = 0x0;
    *(uint8_t*)0x7fff001fbf6c = 0x0;
    *(uint8_t*)0x7fff001fbf6b = 0x0;
    *(uint8_t*)0x7fff001fbf6a = 0x0;
    *(uint8_t*)0x7fff001fbf69 = 0x0;
    *(uint64_t*)0x7fff001fbf68 = v49024;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbf67 = 0x81;
    *(uint8_t*)0x7fff001fbf66 = 0xaf;
    *(uint8_t*)0x7fff001fbf65 = 0x6d;
    *(uint8_t*)0x7fff001fbf64 = 0xbf;
    *(uint8_t*)0x7fff001fbf63 = 0x49;
    *(uint8_t*)0x7fff001fbf62 = 0x21;
    *(uint8_t*)0x7fff001fbf61 = 0x46;
    *(uint64_t*)0x7fff001fbf60 = v49084;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbf3f = 0x0;
    *(uint8_t*)0x7fff001fbf3e = 0x0;
    *(uint8_t*)0x7fff001fbf3d = 0x0;
    *(uint8_t*)0x7fff001fbf3c = 0x1;
    *(uint8_t*)0x7fff001fbf3b = 0x80;
    *(uint8_t*)0x7fff001fbf3a = 0x3;
    *(uint8_t*)0x7fff001fbf39 = 0x2c;
    *(uint64_t*)0x7fff001fbf38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbf37 = 0x0;
    *(uint8_t*)0x7fff001fbf36 = 0x0;
    *(uint8_t*)0x7fff001fbf35 = 0x0;
    *(uint8_t*)0x7fff001fbf34 = 0x1;
    *(uint8_t*)0x7fff001fbf33 = 0x80;
    *(uint8_t*)0x7fff001fbf32 = 0x3;
    *(uint8_t*)0x7fff001fbf31 = 0x2b;
    *(uint64_t*)0x7fff001fbf30 = v49382;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbf2f = 0x0;
    *(uint8_t*)0x7fff001fbf2e = 0x0;
    *(uint8_t*)0x7fff001fbf2d = 0x0;
    *(uint8_t*)0x7fff001fbf2c = 0x0;
    *(uint8_t*)0x7fff001fbf2b = 0x0;
    *(uint8_t*)0x7fff001fbf2a = 0x0;
    *(uint8_t*)0x7fff001fbf29 = 0x0;
    *(uint64_t*)0x7fff001fbf28 = v49367;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbf27 = t584;
    *(uint8_t*)0x7fff001fbf26 = t585;
    *(uint8_t*)0x7fff001fbf25 = t586;
    *(uint8_t*)0x7fff001fbf24 = t587;
    *(uint8_t*)0x7fff001fbf23 = t588;
    *(uint8_t*)0x7fff001fbf22 = t589;
    *(uint8_t*)0x7fff001fbf21 = t590;
    *(uint64_t*)0x7fff001fbf20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbf1f = 0x0;
    *(uint8_t*)0x7fff001fbf1e = 0x0;
    *(uint8_t*)0x7fff001fbf1d = 0x0;
    *(uint8_t*)0x7fff001fbf1c = 0x1;
    *(uint8_t*)0x7fff001fbf1b = 0x80;
    *(uint8_t*)0x7fff001fbf1a = 0x18;
    *(uint8_t*)0x7fff001fbf19 = 0x5f;
    *(uint64_t*)0x7fff001fbf18 = v49398;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbf17 = 0x3d;
    *(uint8_t*)0x7fff001fbf16 = 0xba;
    *(uint8_t*)0x7fff001fbf15 = 0xe1;
    *(uint8_t*)0x7fff001fbf14 = 0x58;
    *(uint8_t*)0x7fff001fbf13 = 0x2e;
    *(uint8_t*)0x7fff001fbf12 = 0x83;
    *(uint8_t*)0x7fff001fbf11 = 0x6;
    *(uint64_t*)0x7fff001fbf10 = v49246;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbf0f = 0x0;
    *(uint8_t*)0x7fff001fbf0e = 0x0;
    *(uint8_t*)0x7fff001fbf0d = 0x0;
    *(uint8_t*)0x7fff001fbf0c = 0x0;
    *(uint8_t*)0x7fff001fbf0b = 0x0;
    *(uint8_t*)0x7fff001fbf0a = 0x0;
    *(uint8_t*)0x7fff001fbf09 = 0x0;
    *(uint64_t*)0x7fff001fbf08 = v49292;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbf07 = 0x81;
    *(uint8_t*)0x7fff001fbf06 = 0xaf;
    *(uint8_t*)0x7fff001fbf05 = 0x6d;
    *(uint8_t*)0x7fff001fbf04 = 0xbf;
    *(uint8_t*)0x7fff001fbf03 = 0x49;
    *(uint8_t*)0x7fff001fbf02 = 0x21;
    *(uint8_t*)0x7fff001fbf01 = 0x46;
    *(uint64_t*)0x7fff001fbf00 = v49352;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbedf = 0x0;
    *(uint8_t*)0x7fff001fbede = 0x0;
    *(uint8_t*)0x7fff001fbedd = 0x0;
    *(uint8_t*)0x7fff001fbedc = 0x1;
    *(uint8_t*)0x7fff001fbedb = 0x80;
    *(uint8_t*)0x7fff001fbeda = 0x3;
    *(uint8_t*)0x7fff001fbed9 = 0x2c;
    *(uint64_t*)0x7fff001fbed8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbed7 = 0x0;
    *(uint8_t*)0x7fff001fbed6 = 0x0;
    *(uint8_t*)0x7fff001fbed5 = 0x0;
    *(uint8_t*)0x7fff001fbed4 = 0x1;
    *(uint8_t*)0x7fff001fbed3 = 0x80;
    *(uint8_t*)0x7fff001fbed2 = 0x3;
    *(uint8_t*)0x7fff001fbed1 = 0x2b;
    *(uint64_t*)0x7fff001fbed0 = v49650;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbecf = 0x0;
    *(uint8_t*)0x7fff001fbece = 0x0;
    *(uint8_t*)0x7fff001fbecd = 0x0;
    *(uint8_t*)0x7fff001fbecc = 0x0;
    *(uint8_t*)0x7fff001fbecb = 0x0;
    *(uint8_t*)0x7fff001fbeca = 0x0;
    *(uint8_t*)0x7fff001fbec9 = 0x0;
    *(uint64_t*)0x7fff001fbec8 = v49635;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbec7 = t584;
    *(uint8_t*)0x7fff001fbec6 = t585;
    *(uint8_t*)0x7fff001fbec5 = t586;
    *(uint8_t*)0x7fff001fbec4 = t587;
    *(uint8_t*)0x7fff001fbec3 = t588;
    *(uint8_t*)0x7fff001fbec2 = t589;
    *(uint8_t*)0x7fff001fbec1 = t590;
    *(uint64_t*)0x7fff001fbec0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbebf = 0x0;
    *(uint8_t*)0x7fff001fbebe = 0x0;
    *(uint8_t*)0x7fff001fbebd = 0x0;
    *(uint8_t*)0x7fff001fbebc = 0x1;
    *(uint8_t*)0x7fff001fbebb = 0x80;
    *(uint8_t*)0x7fff001fbeba = 0x18;
    *(uint8_t*)0x7fff001fbeb9 = 0x5f;
    *(uint64_t*)0x7fff001fbeb8 = v49666;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbeb7 = 0x3d;
    *(uint8_t*)0x7fff001fbeb6 = 0xba;
    *(uint8_t*)0x7fff001fbeb5 = 0xe1;
    *(uint8_t*)0x7fff001fbeb4 = 0x58;
    *(uint8_t*)0x7fff001fbeb3 = 0x2e;
    *(uint8_t*)0x7fff001fbeb2 = 0x83;
    *(uint8_t*)0x7fff001fbeb1 = 0x6;
    *(uint64_t*)0x7fff001fbeb0 = v49514;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbeaf = 0x0;
    *(uint8_t*)0x7fff001fbeae = 0x0;
    *(uint8_t*)0x7fff001fbead = 0x0;
    *(uint8_t*)0x7fff001fbeac = 0x0;
    *(uint8_t*)0x7fff001fbeab = 0x0;
    *(uint8_t*)0x7fff001fbeaa = 0x0;
    *(uint8_t*)0x7fff001fbea9 = 0x0;
    *(uint64_t*)0x7fff001fbea8 = v49560;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbea7 = 0x81;
    *(uint8_t*)0x7fff001fbea6 = 0xaf;
    *(uint8_t*)0x7fff001fbea5 = 0x6d;
    *(uint8_t*)0x7fff001fbea4 = 0xbf;
    *(uint8_t*)0x7fff001fbea3 = 0x49;
    *(uint8_t*)0x7fff001fbea2 = 0x21;
    *(uint8_t*)0x7fff001fbea1 = 0x46;
    *(uint64_t*)0x7fff001fbea0 = v49620;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbe7f = 0x0;
    *(uint8_t*)0x7fff001fbe7e = 0x0;
    *(uint8_t*)0x7fff001fbe7d = 0x0;
    *(uint8_t*)0x7fff001fbe7c = 0x1;
    *(uint8_t*)0x7fff001fbe7b = 0x80;
    *(uint8_t*)0x7fff001fbe7a = 0x3;
    *(uint8_t*)0x7fff001fbe79 = 0x2c;
    *(uint64_t*)0x7fff001fbe78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbe77 = 0x0;
    *(uint8_t*)0x7fff001fbe76 = 0x0;
    *(uint8_t*)0x7fff001fbe75 = 0x0;
    *(uint8_t*)0x7fff001fbe74 = 0x1;
    *(uint8_t*)0x7fff001fbe73 = 0x80;
    *(uint8_t*)0x7fff001fbe72 = 0x3;
    *(uint8_t*)0x7fff001fbe71 = 0x2b;
    *(uint64_t*)0x7fff001fbe70 = v49918;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbe6f = 0x0;
    *(uint8_t*)0x7fff001fbe6e = 0x0;
    *(uint8_t*)0x7fff001fbe6d = 0x0;
    *(uint8_t*)0x7fff001fbe6c = 0x0;
    *(uint8_t*)0x7fff001fbe6b = 0x0;
    *(uint8_t*)0x7fff001fbe6a = 0x0;
    *(uint8_t*)0x7fff001fbe69 = 0x0;
    *(uint64_t*)0x7fff001fbe68 = v49903;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbe67 = t584;
    *(uint8_t*)0x7fff001fbe66 = t585;
    *(uint8_t*)0x7fff001fbe65 = t586;
    *(uint8_t*)0x7fff001fbe64 = t587;
    *(uint8_t*)0x7fff001fbe63 = t588;
    *(uint8_t*)0x7fff001fbe62 = t589;
    *(uint8_t*)0x7fff001fbe61 = t590;
    *(uint64_t*)0x7fff001fbe60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbe5f = 0x0;
    *(uint8_t*)0x7fff001fbe5e = 0x0;
    *(uint8_t*)0x7fff001fbe5d = 0x0;
    *(uint8_t*)0x7fff001fbe5c = 0x1;
    *(uint8_t*)0x7fff001fbe5b = 0x80;
    *(uint8_t*)0x7fff001fbe5a = 0x18;
    *(uint8_t*)0x7fff001fbe59 = 0x5f;
    *(uint64_t*)0x7fff001fbe58 = v49934;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbe57 = 0x3d;
    *(uint8_t*)0x7fff001fbe56 = 0xba;
    *(uint8_t*)0x7fff001fbe55 = 0xe1;
    *(uint8_t*)0x7fff001fbe54 = 0x58;
    *(uint8_t*)0x7fff001fbe53 = 0x2e;
    *(uint8_t*)0x7fff001fbe52 = 0x83;
    *(uint8_t*)0x7fff001fbe51 = 0x6;
    *(uint64_t*)0x7fff001fbe50 = v49782;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbe4f = 0x0;
    *(uint8_t*)0x7fff001fbe4e = 0x0;
    *(uint8_t*)0x7fff001fbe4d = 0x0;
    *(uint8_t*)0x7fff001fbe4c = 0x0;
    *(uint8_t*)0x7fff001fbe4b = 0x0;
    *(uint8_t*)0x7fff001fbe4a = 0x0;
    *(uint8_t*)0x7fff001fbe49 = 0x0;
    *(uint64_t*)0x7fff001fbe48 = v49828;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbe47 = 0x81;
    *(uint8_t*)0x7fff001fbe46 = 0xaf;
    *(uint8_t*)0x7fff001fbe45 = 0x6d;
    *(uint8_t*)0x7fff001fbe44 = 0xbf;
    *(uint8_t*)0x7fff001fbe43 = 0x49;
    *(uint8_t*)0x7fff001fbe42 = 0x21;
    *(uint8_t*)0x7fff001fbe41 = 0x46;
    *(uint64_t*)0x7fff001fbe40 = v49888;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbe1f = 0x0;
    *(uint8_t*)0x7fff001fbe1e = 0x0;
    *(uint8_t*)0x7fff001fbe1d = 0x0;
    *(uint8_t*)0x7fff001fbe1c = 0x1;
    *(uint8_t*)0x7fff001fbe1b = 0x80;
    *(uint8_t*)0x7fff001fbe1a = 0x3;
    *(uint8_t*)0x7fff001fbe19 = 0x2c;
    *(uint64_t*)0x7fff001fbe18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbe17 = 0x0;
    *(uint8_t*)0x7fff001fbe16 = 0x0;
    *(uint8_t*)0x7fff001fbe15 = 0x0;
    *(uint8_t*)0x7fff001fbe14 = 0x1;
    *(uint8_t*)0x7fff001fbe13 = 0x80;
    *(uint8_t*)0x7fff001fbe12 = 0x3;
    *(uint8_t*)0x7fff001fbe11 = 0x2b;
    *(uint64_t*)0x7fff001fbe10 = v50186;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbe0f = 0x0;
    *(uint8_t*)0x7fff001fbe0e = 0x0;
    *(uint8_t*)0x7fff001fbe0d = 0x0;
    *(uint8_t*)0x7fff001fbe0c = 0x0;
    *(uint8_t*)0x7fff001fbe0b = 0x0;
    *(uint8_t*)0x7fff001fbe0a = 0x0;
    *(uint8_t*)0x7fff001fbe09 = 0x0;
    *(uint64_t*)0x7fff001fbe08 = v50171;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbe07 = t584;
    *(uint8_t*)0x7fff001fbe06 = t585;
    *(uint8_t*)0x7fff001fbe05 = t586;
    *(uint8_t*)0x7fff001fbe04 = t587;
    *(uint8_t*)0x7fff001fbe03 = t588;
    *(uint8_t*)0x7fff001fbe02 = t589;
    *(uint8_t*)0x7fff001fbe01 = t590;
    *(uint64_t*)0x7fff001fbe00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbdff = 0x0;
    *(uint8_t*)0x7fff001fbdfe = 0x0;
    *(uint8_t*)0x7fff001fbdfd = 0x0;
    *(uint8_t*)0x7fff001fbdfc = 0x1;
    *(uint8_t*)0x7fff001fbdfb = 0x80;
    *(uint8_t*)0x7fff001fbdfa = 0x18;
    *(uint8_t*)0x7fff001fbdf9 = 0x5f;
    *(uint64_t*)0x7fff001fbdf8 = v50202;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbdf7 = 0x3d;
    *(uint8_t*)0x7fff001fbdf6 = 0xba;
    *(uint8_t*)0x7fff001fbdf5 = 0xe1;
    *(uint8_t*)0x7fff001fbdf4 = 0x58;
    *(uint8_t*)0x7fff001fbdf3 = 0x2e;
    *(uint8_t*)0x7fff001fbdf2 = 0x83;
    *(uint8_t*)0x7fff001fbdf1 = 0x6;
    *(uint64_t*)0x7fff001fbdf0 = v50050;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbdef = 0x0;
    *(uint8_t*)0x7fff001fbdee = 0x0;
    *(uint8_t*)0x7fff001fbded = 0x0;
    *(uint8_t*)0x7fff001fbdec = 0x0;
    *(uint8_t*)0x7fff001fbdeb = 0x0;
    *(uint8_t*)0x7fff001fbdea = 0x0;
    *(uint8_t*)0x7fff001fbde9 = 0x0;
    *(uint64_t*)0x7fff001fbde8 = v50096;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbde7 = 0x81;
    *(uint8_t*)0x7fff001fbde6 = 0xaf;
    *(uint8_t*)0x7fff001fbde5 = 0x6d;
    *(uint8_t*)0x7fff001fbde4 = 0xbf;
    *(uint8_t*)0x7fff001fbde3 = 0x49;
    *(uint8_t*)0x7fff001fbde2 = 0x21;
    *(uint8_t*)0x7fff001fbde1 = 0x46;
    *(uint64_t*)0x7fff001fbde0 = v50156;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbdbf = 0x0;
    *(uint8_t*)0x7fff001fbdbe = 0x0;
    *(uint8_t*)0x7fff001fbdbd = 0x0;
    *(uint8_t*)0x7fff001fbdbc = 0x1;
    *(uint8_t*)0x7fff001fbdbb = 0x80;
    *(uint8_t*)0x7fff001fbdba = 0x3;
    *(uint8_t*)0x7fff001fbdb9 = 0x2c;
    *(uint64_t*)0x7fff001fbdb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbdb7 = 0x0;
    *(uint8_t*)0x7fff001fbdb6 = 0x0;
    *(uint8_t*)0x7fff001fbdb5 = 0x0;
    *(uint8_t*)0x7fff001fbdb4 = 0x1;
    *(uint8_t*)0x7fff001fbdb3 = 0x80;
    *(uint8_t*)0x7fff001fbdb2 = 0x3;
    *(uint8_t*)0x7fff001fbdb1 = 0x2b;
    *(uint64_t*)0x7fff001fbdb0 = v50454;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbdaf = 0x0;
    *(uint8_t*)0x7fff001fbdae = 0x0;
    *(uint8_t*)0x7fff001fbdad = 0x0;
    *(uint8_t*)0x7fff001fbdac = 0x0;
    *(uint8_t*)0x7fff001fbdab = 0x0;
    *(uint8_t*)0x7fff001fbdaa = 0x0;
    *(uint8_t*)0x7fff001fbda9 = 0x0;
    *(uint64_t*)0x7fff001fbda8 = v50439;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbda7 = t584;
    *(uint8_t*)0x7fff001fbda6 = t585;
    *(uint8_t*)0x7fff001fbda5 = t586;
    *(uint8_t*)0x7fff001fbda4 = t587;
    *(uint8_t*)0x7fff001fbda3 = t588;
    *(uint8_t*)0x7fff001fbda2 = t589;
    *(uint8_t*)0x7fff001fbda1 = t590;
    *(uint64_t*)0x7fff001fbda0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbd9f = 0x0;
    *(uint8_t*)0x7fff001fbd9e = 0x0;
    *(uint8_t*)0x7fff001fbd9d = 0x0;
    *(uint8_t*)0x7fff001fbd9c = 0x1;
    *(uint8_t*)0x7fff001fbd9b = 0x80;
    *(uint8_t*)0x7fff001fbd9a = 0x18;
    *(uint8_t*)0x7fff001fbd99 = 0x5f;
    *(uint64_t*)0x7fff001fbd98 = v50470;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbd97 = 0x3d;
    *(uint8_t*)0x7fff001fbd96 = 0xba;
    *(uint8_t*)0x7fff001fbd95 = 0xe1;
    *(uint8_t*)0x7fff001fbd94 = 0x58;
    *(uint8_t*)0x7fff001fbd93 = 0x2e;
    *(uint8_t*)0x7fff001fbd92 = 0x83;
    *(uint8_t*)0x7fff001fbd91 = 0x6;
    *(uint64_t*)0x7fff001fbd90 = v50318;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbd8f = 0x0;
    *(uint8_t*)0x7fff001fbd8e = 0x0;
    *(uint8_t*)0x7fff001fbd8d = 0x0;
    *(uint8_t*)0x7fff001fbd8c = 0x0;
    *(uint8_t*)0x7fff001fbd8b = 0x0;
    *(uint8_t*)0x7fff001fbd8a = 0x0;
    *(uint8_t*)0x7fff001fbd89 = 0x0;
    *(uint64_t*)0x7fff001fbd88 = v50364;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbd87 = 0x81;
    *(uint8_t*)0x7fff001fbd86 = 0xaf;
    *(uint8_t*)0x7fff001fbd85 = 0x6d;
    *(uint8_t*)0x7fff001fbd84 = 0xbf;
    *(uint8_t*)0x7fff001fbd83 = 0x49;
    *(uint8_t*)0x7fff001fbd82 = 0x21;
    *(uint8_t*)0x7fff001fbd81 = 0x46;
    *(uint64_t*)0x7fff001fbd80 = v50424;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbd5f = 0x0;
    *(uint8_t*)0x7fff001fbd5e = 0x0;
    *(uint8_t*)0x7fff001fbd5d = 0x0;
    *(uint8_t*)0x7fff001fbd5c = 0x1;
    *(uint8_t*)0x7fff001fbd5b = 0x80;
    *(uint8_t*)0x7fff001fbd5a = 0x3;
    *(uint8_t*)0x7fff001fbd59 = 0x2c;
    *(uint64_t*)0x7fff001fbd58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbd57 = 0x0;
    *(uint8_t*)0x7fff001fbd56 = 0x0;
    *(uint8_t*)0x7fff001fbd55 = 0x0;
    *(uint8_t*)0x7fff001fbd54 = 0x1;
    *(uint8_t*)0x7fff001fbd53 = 0x80;
    *(uint8_t*)0x7fff001fbd52 = 0x3;
    *(uint8_t*)0x7fff001fbd51 = 0x2b;
    *(uint64_t*)0x7fff001fbd50 = v50722;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbd4f = 0x0;
    *(uint8_t*)0x7fff001fbd4e = 0x0;
    *(uint8_t*)0x7fff001fbd4d = 0x0;
    *(uint8_t*)0x7fff001fbd4c = 0x0;
    *(uint8_t*)0x7fff001fbd4b = 0x0;
    *(uint8_t*)0x7fff001fbd4a = 0x0;
    *(uint8_t*)0x7fff001fbd49 = 0x0;
    *(uint64_t*)0x7fff001fbd48 = v50707;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbd47 = t584;
    *(uint8_t*)0x7fff001fbd46 = t585;
    *(uint8_t*)0x7fff001fbd45 = t586;
    *(uint8_t*)0x7fff001fbd44 = t587;
    *(uint8_t*)0x7fff001fbd43 = t588;
    *(uint8_t*)0x7fff001fbd42 = t589;
    *(uint8_t*)0x7fff001fbd41 = t590;
    *(uint64_t*)0x7fff001fbd40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbd3f = 0x0;
    *(uint8_t*)0x7fff001fbd3e = 0x0;
    *(uint8_t*)0x7fff001fbd3d = 0x0;
    *(uint8_t*)0x7fff001fbd3c = 0x1;
    *(uint8_t*)0x7fff001fbd3b = 0x80;
    *(uint8_t*)0x7fff001fbd3a = 0x18;
    *(uint8_t*)0x7fff001fbd39 = 0x5f;
    *(uint64_t*)0x7fff001fbd38 = v50738;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbd37 = 0x3d;
    *(uint8_t*)0x7fff001fbd36 = 0xba;
    *(uint8_t*)0x7fff001fbd35 = 0xe1;
    *(uint8_t*)0x7fff001fbd34 = 0x58;
    *(uint8_t*)0x7fff001fbd33 = 0x2e;
    *(uint8_t*)0x7fff001fbd32 = 0x83;
    *(uint8_t*)0x7fff001fbd31 = 0x6;
    *(uint64_t*)0x7fff001fbd30 = v50586;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbd2f = 0x0;
    *(uint8_t*)0x7fff001fbd2e = 0x0;
    *(uint8_t*)0x7fff001fbd2d = 0x0;
    *(uint8_t*)0x7fff001fbd2c = 0x0;
    *(uint8_t*)0x7fff001fbd2b = 0x0;
    *(uint8_t*)0x7fff001fbd2a = 0x0;
    *(uint8_t*)0x7fff001fbd29 = 0x0;
    *(uint64_t*)0x7fff001fbd28 = v50632;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbd27 = 0x81;
    *(uint8_t*)0x7fff001fbd26 = 0xaf;
    *(uint8_t*)0x7fff001fbd25 = 0x6d;
    *(uint8_t*)0x7fff001fbd24 = 0xbf;
    *(uint8_t*)0x7fff001fbd23 = 0x49;
    *(uint8_t*)0x7fff001fbd22 = 0x21;
    *(uint8_t*)0x7fff001fbd21 = 0x46;
    *(uint64_t*)0x7fff001fbd20 = v50692;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbcff = 0x0;
    *(uint8_t*)0x7fff001fbcfe = 0x0;
    *(uint8_t*)0x7fff001fbcfd = 0x0;
    *(uint8_t*)0x7fff001fbcfc = 0x1;
    *(uint8_t*)0x7fff001fbcfb = 0x80;
    *(uint8_t*)0x7fff001fbcfa = 0x3;
    *(uint8_t*)0x7fff001fbcf9 = 0x2c;
    *(uint64_t*)0x7fff001fbcf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbcf7 = 0x0;
    *(uint8_t*)0x7fff001fbcf6 = 0x0;
    *(uint8_t*)0x7fff001fbcf5 = 0x0;
    *(uint8_t*)0x7fff001fbcf4 = 0x1;
    *(uint8_t*)0x7fff001fbcf3 = 0x80;
    *(uint8_t*)0x7fff001fbcf2 = 0x3;
    *(uint8_t*)0x7fff001fbcf1 = 0x2b;
    *(uint64_t*)0x7fff001fbcf0 = v50990;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbcef = 0x0;
    *(uint8_t*)0x7fff001fbcee = 0x0;
    *(uint8_t*)0x7fff001fbced = 0x0;
    *(uint8_t*)0x7fff001fbcec = 0x0;
    *(uint8_t*)0x7fff001fbceb = 0x0;
    *(uint8_t*)0x7fff001fbcea = 0x0;
    *(uint8_t*)0x7fff001fbce9 = 0x0;
    *(uint64_t*)0x7fff001fbce8 = v50975;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbce7 = t584;
    *(uint8_t*)0x7fff001fbce6 = t585;
    *(uint8_t*)0x7fff001fbce5 = t586;
    *(uint8_t*)0x7fff001fbce4 = t587;
    *(uint8_t*)0x7fff001fbce3 = t588;
    *(uint8_t*)0x7fff001fbce2 = t589;
    *(uint8_t*)0x7fff001fbce1 = t590;
    *(uint64_t*)0x7fff001fbce0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbcdf = 0x0;
    *(uint8_t*)0x7fff001fbcde = 0x0;
    *(uint8_t*)0x7fff001fbcdd = 0x0;
    *(uint8_t*)0x7fff001fbcdc = 0x1;
    *(uint8_t*)0x7fff001fbcdb = 0x80;
    *(uint8_t*)0x7fff001fbcda = 0x18;
    *(uint8_t*)0x7fff001fbcd9 = 0x5f;
    *(uint64_t*)0x7fff001fbcd8 = v51006;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbcd7 = 0x3d;
    *(uint8_t*)0x7fff001fbcd6 = 0xba;
    *(uint8_t*)0x7fff001fbcd5 = 0xe1;
    *(uint8_t*)0x7fff001fbcd4 = 0x58;
    *(uint8_t*)0x7fff001fbcd3 = 0x2e;
    *(uint8_t*)0x7fff001fbcd2 = 0x83;
    *(uint8_t*)0x7fff001fbcd1 = 0x6;
    *(uint64_t*)0x7fff001fbcd0 = v50854;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbccf = 0x0;
    *(uint8_t*)0x7fff001fbcce = 0x0;
    *(uint8_t*)0x7fff001fbccd = 0x0;
    *(uint8_t*)0x7fff001fbccc = 0x0;
    *(uint8_t*)0x7fff001fbccb = 0x0;
    *(uint8_t*)0x7fff001fbcca = 0x0;
    *(uint8_t*)0x7fff001fbcc9 = 0x0;
    *(uint64_t*)0x7fff001fbcc8 = v50900;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbcc7 = 0x81;
    *(uint8_t*)0x7fff001fbcc6 = 0xaf;
    *(uint8_t*)0x7fff001fbcc5 = 0x6d;
    *(uint8_t*)0x7fff001fbcc4 = 0xbf;
    *(uint8_t*)0x7fff001fbcc3 = 0x49;
    *(uint8_t*)0x7fff001fbcc2 = 0x21;
    *(uint8_t*)0x7fff001fbcc1 = 0x46;
    *(uint64_t*)0x7fff001fbcc0 = v50960;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbc9f = 0x0;
    *(uint8_t*)0x7fff001fbc9e = 0x0;
    *(uint8_t*)0x7fff001fbc9d = 0x0;
    *(uint8_t*)0x7fff001fbc9c = 0x1;
    *(uint8_t*)0x7fff001fbc9b = 0x80;
    *(uint8_t*)0x7fff001fbc9a = 0x3;
    *(uint8_t*)0x7fff001fbc99 = 0x2c;
    *(uint64_t*)0x7fff001fbc98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbc97 = 0x0;
    *(uint8_t*)0x7fff001fbc96 = 0x0;
    *(uint8_t*)0x7fff001fbc95 = 0x0;
    *(uint8_t*)0x7fff001fbc94 = 0x1;
    *(uint8_t*)0x7fff001fbc93 = 0x80;
    *(uint8_t*)0x7fff001fbc92 = 0x3;
    *(uint8_t*)0x7fff001fbc91 = 0x2b;
    *(uint64_t*)0x7fff001fbc90 = v51258;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbc8f = 0x0;
    *(uint8_t*)0x7fff001fbc8e = 0x0;
    *(uint8_t*)0x7fff001fbc8d = 0x0;
    *(uint8_t*)0x7fff001fbc8c = 0x0;
    *(uint8_t*)0x7fff001fbc8b = 0x0;
    *(uint8_t*)0x7fff001fbc8a = 0x0;
    *(uint8_t*)0x7fff001fbc89 = 0x0;
    *(uint64_t*)0x7fff001fbc88 = v51243;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbc87 = t584;
    *(uint8_t*)0x7fff001fbc86 = t585;
    *(uint8_t*)0x7fff001fbc85 = t586;
    *(uint8_t*)0x7fff001fbc84 = t587;
    *(uint8_t*)0x7fff001fbc83 = t588;
    *(uint8_t*)0x7fff001fbc82 = t589;
    *(uint8_t*)0x7fff001fbc81 = t590;
    *(uint64_t*)0x7fff001fbc80 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbc7f = 0x0;
    *(uint8_t*)0x7fff001fbc7e = 0x0;
    *(uint8_t*)0x7fff001fbc7d = 0x0;
    *(uint8_t*)0x7fff001fbc7c = 0x1;
    *(uint8_t*)0x7fff001fbc7b = 0x80;
    *(uint8_t*)0x7fff001fbc7a = 0x18;
    *(uint8_t*)0x7fff001fbc79 = 0x5f;
    *(uint64_t*)0x7fff001fbc78 = v51274;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbc77 = 0x3d;
    *(uint8_t*)0x7fff001fbc76 = 0xba;
    *(uint8_t*)0x7fff001fbc75 = 0xe1;
    *(uint8_t*)0x7fff001fbc74 = 0x58;
    *(uint8_t*)0x7fff001fbc73 = 0x2e;
    *(uint8_t*)0x7fff001fbc72 = 0x83;
    *(uint8_t*)0x7fff001fbc71 = 0x6;
    *(uint64_t*)0x7fff001fbc70 = v51122;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbc6f = 0x0;
    *(uint8_t*)0x7fff001fbc6e = 0x0;
    *(uint8_t*)0x7fff001fbc6d = 0x0;
    *(uint8_t*)0x7fff001fbc6c = 0x0;
    *(uint8_t*)0x7fff001fbc6b = 0x0;
    *(uint8_t*)0x7fff001fbc6a = 0x0;
    *(uint8_t*)0x7fff001fbc69 = 0x0;
    *(uint64_t*)0x7fff001fbc68 = v51168;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbc67 = 0x81;
    *(uint8_t*)0x7fff001fbc66 = 0xaf;
    *(uint8_t*)0x7fff001fbc65 = 0x6d;
    *(uint8_t*)0x7fff001fbc64 = 0xbf;
    *(uint8_t*)0x7fff001fbc63 = 0x49;
    *(uint8_t*)0x7fff001fbc62 = 0x21;
    *(uint8_t*)0x7fff001fbc61 = 0x46;
    *(uint64_t*)0x7fff001fbc60 = v51228;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbc3f = 0x0;
    *(uint8_t*)0x7fff001fbc3e = 0x0;
    *(uint8_t*)0x7fff001fbc3d = 0x0;
    *(uint8_t*)0x7fff001fbc3c = 0x1;
    *(uint8_t*)0x7fff001fbc3b = 0x80;
    *(uint8_t*)0x7fff001fbc3a = 0x3;
    *(uint8_t*)0x7fff001fbc39 = 0x2c;
    *(uint64_t*)0x7fff001fbc38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbc37 = 0x0;
    *(uint8_t*)0x7fff001fbc36 = 0x0;
    *(uint8_t*)0x7fff001fbc35 = 0x0;
    *(uint8_t*)0x7fff001fbc34 = 0x1;
    *(uint8_t*)0x7fff001fbc33 = 0x80;
    *(uint8_t*)0x7fff001fbc32 = 0x3;
    *(uint8_t*)0x7fff001fbc31 = 0x2b;
    *(uint64_t*)0x7fff001fbc30 = v51526;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbc2f = 0x0;
    *(uint8_t*)0x7fff001fbc2e = 0x0;
    *(uint8_t*)0x7fff001fbc2d = 0x0;
    *(uint8_t*)0x7fff001fbc2c = 0x0;
    *(uint8_t*)0x7fff001fbc2b = 0x0;
    *(uint8_t*)0x7fff001fbc2a = 0x0;
    *(uint8_t*)0x7fff001fbc29 = 0x0;
    *(uint64_t*)0x7fff001fbc28 = v51511;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbc27 = t584;
    *(uint8_t*)0x7fff001fbc26 = t585;
    *(uint8_t*)0x7fff001fbc25 = t586;
    *(uint8_t*)0x7fff001fbc24 = t587;
    *(uint8_t*)0x7fff001fbc23 = t588;
    *(uint8_t*)0x7fff001fbc22 = t589;
    *(uint8_t*)0x7fff001fbc21 = t590;
    *(uint64_t*)0x7fff001fbc20 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbc1f = 0x0;
    *(uint8_t*)0x7fff001fbc1e = 0x0;
    *(uint8_t*)0x7fff001fbc1d = 0x0;
    *(uint8_t*)0x7fff001fbc1c = 0x1;
    *(uint8_t*)0x7fff001fbc1b = 0x80;
    *(uint8_t*)0x7fff001fbc1a = 0x18;
    *(uint8_t*)0x7fff001fbc19 = 0x5f;
    *(uint64_t*)0x7fff001fbc18 = v51542;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbc17 = 0x3d;
    *(uint8_t*)0x7fff001fbc16 = 0xba;
    *(uint8_t*)0x7fff001fbc15 = 0xe1;
    *(uint8_t*)0x7fff001fbc14 = 0x58;
    *(uint8_t*)0x7fff001fbc13 = 0x2e;
    *(uint8_t*)0x7fff001fbc12 = 0x83;
    *(uint8_t*)0x7fff001fbc11 = 0x6;
    *(uint64_t*)0x7fff001fbc10 = v51390;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbc0f = 0x0;
    *(uint8_t*)0x7fff001fbc0e = 0x0;
    *(uint8_t*)0x7fff001fbc0d = 0x0;
    *(uint8_t*)0x7fff001fbc0c = 0x0;
    *(uint8_t*)0x7fff001fbc0b = 0x0;
    *(uint8_t*)0x7fff001fbc0a = 0x0;
    *(uint8_t*)0x7fff001fbc09 = 0x0;
    *(uint64_t*)0x7fff001fbc08 = v51436;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbc07 = 0x81;
    *(uint8_t*)0x7fff001fbc06 = 0xaf;
    *(uint8_t*)0x7fff001fbc05 = 0x6d;
    *(uint8_t*)0x7fff001fbc04 = 0xbf;
    *(uint8_t*)0x7fff001fbc03 = 0x49;
    *(uint8_t*)0x7fff001fbc02 = 0x21;
    *(uint8_t*)0x7fff001fbc01 = 0x46;
    *(uint64_t*)0x7fff001fbc00 = v51496;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbbdf = 0x0;
    *(uint8_t*)0x7fff001fbbde = 0x0;
    *(uint8_t*)0x7fff001fbbdd = 0x0;
    *(uint8_t*)0x7fff001fbbdc = 0x1;
    *(uint8_t*)0x7fff001fbbdb = 0x80;
    *(uint8_t*)0x7fff001fbbda = 0x3;
    *(uint8_t*)0x7fff001fbbd9 = 0x2c;
    *(uint64_t*)0x7fff001fbbd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbbd7 = 0x0;
    *(uint8_t*)0x7fff001fbbd6 = 0x0;
    *(uint8_t*)0x7fff001fbbd5 = 0x0;
    *(uint8_t*)0x7fff001fbbd4 = 0x1;
    *(uint8_t*)0x7fff001fbbd3 = 0x80;
    *(uint8_t*)0x7fff001fbbd2 = 0x3;
    *(uint8_t*)0x7fff001fbbd1 = 0x2b;
    *(uint64_t*)0x7fff001fbbd0 = v51794;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbbcf = 0x0;
    *(uint8_t*)0x7fff001fbbce = 0x0;
    *(uint8_t*)0x7fff001fbbcd = 0x0;
    *(uint8_t*)0x7fff001fbbcc = 0x0;
    *(uint8_t*)0x7fff001fbbcb = 0x0;
    *(uint8_t*)0x7fff001fbbca = 0x0;
    *(uint8_t*)0x7fff001fbbc9 = 0x0;
    *(uint64_t*)0x7fff001fbbc8 = v51779;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbbc7 = t584;
    *(uint8_t*)0x7fff001fbbc6 = t585;
    *(uint8_t*)0x7fff001fbbc5 = t586;
    *(uint8_t*)0x7fff001fbbc4 = t587;
    *(uint8_t*)0x7fff001fbbc3 = t588;
    *(uint8_t*)0x7fff001fbbc2 = t589;
    *(uint8_t*)0x7fff001fbbc1 = t590;
    *(uint64_t*)0x7fff001fbbc0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbbbf = 0x0;
    *(uint8_t*)0x7fff001fbbbe = 0x0;
    *(uint8_t*)0x7fff001fbbbd = 0x0;
    *(uint8_t*)0x7fff001fbbbc = 0x1;
    *(uint8_t*)0x7fff001fbbbb = 0x80;
    *(uint8_t*)0x7fff001fbbba = 0x18;
    *(uint8_t*)0x7fff001fbbb9 = 0x5f;
    *(uint64_t*)0x7fff001fbbb8 = v51810;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbbb7 = 0x3d;
    *(uint8_t*)0x7fff001fbbb6 = 0xba;
    *(uint8_t*)0x7fff001fbbb5 = 0xe1;
    *(uint8_t*)0x7fff001fbbb4 = 0x58;
    *(uint8_t*)0x7fff001fbbb3 = 0x2e;
    *(uint8_t*)0x7fff001fbbb2 = 0x83;
    *(uint8_t*)0x7fff001fbbb1 = 0x6;
    *(uint64_t*)0x7fff001fbbb0 = v51658;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbbaf = 0x0;
    *(uint8_t*)0x7fff001fbbae = 0x0;
    *(uint8_t*)0x7fff001fbbad = 0x0;
    *(uint8_t*)0x7fff001fbbac = 0x0;
    *(uint8_t*)0x7fff001fbbab = 0x0;
    *(uint8_t*)0x7fff001fbbaa = 0x0;
    *(uint8_t*)0x7fff001fbba9 = 0x0;
    *(uint64_t*)0x7fff001fbba8 = v51704;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbba7 = 0x81;
    *(uint8_t*)0x7fff001fbba6 = 0xaf;
    *(uint8_t*)0x7fff001fbba5 = 0x6d;
    *(uint8_t*)0x7fff001fbba4 = 0xbf;
    *(uint8_t*)0x7fff001fbba3 = 0x49;
    *(uint8_t*)0x7fff001fbba2 = 0x21;
    *(uint8_t*)0x7fff001fbba1 = 0x46;
    *(uint64_t*)0x7fff001fbba0 = v51764;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbb7f = 0x0;
    *(uint8_t*)0x7fff001fbb7e = 0x0;
    *(uint8_t*)0x7fff001fbb7d = 0x0;
    *(uint8_t*)0x7fff001fbb7c = 0x1;
    *(uint8_t*)0x7fff001fbb7b = 0x80;
    *(uint8_t*)0x7fff001fbb7a = 0x3;
    *(uint8_t*)0x7fff001fbb79 = 0x2c;
    *(uint64_t*)0x7fff001fbb78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbb77 = 0x0;
    *(uint8_t*)0x7fff001fbb76 = 0x0;
    *(uint8_t*)0x7fff001fbb75 = 0x0;
    *(uint8_t*)0x7fff001fbb74 = 0x1;
    *(uint8_t*)0x7fff001fbb73 = 0x80;
    *(uint8_t*)0x7fff001fbb72 = 0x3;
    *(uint8_t*)0x7fff001fbb71 = 0x2b;
    *(uint64_t*)0x7fff001fbb70 = v52062;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbb6f = 0x0;
    *(uint8_t*)0x7fff001fbb6e = 0x0;
    *(uint8_t*)0x7fff001fbb6d = 0x0;
    *(uint8_t*)0x7fff001fbb6c = 0x0;
    *(uint8_t*)0x7fff001fbb6b = 0x0;
    *(uint8_t*)0x7fff001fbb6a = 0x0;
    *(uint8_t*)0x7fff001fbb69 = 0x0;
    *(uint64_t*)0x7fff001fbb68 = v52047;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbb67 = t584;
    *(uint8_t*)0x7fff001fbb66 = t585;
    *(uint8_t*)0x7fff001fbb65 = t586;
    *(uint8_t*)0x7fff001fbb64 = t587;
    *(uint8_t*)0x7fff001fbb63 = t588;
    *(uint8_t*)0x7fff001fbb62 = t589;
    *(uint8_t*)0x7fff001fbb61 = t590;
    *(uint64_t*)0x7fff001fbb60 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbb5f = 0x0;
    *(uint8_t*)0x7fff001fbb5e = 0x0;
    *(uint8_t*)0x7fff001fbb5d = 0x0;
    *(uint8_t*)0x7fff001fbb5c = 0x1;
    *(uint8_t*)0x7fff001fbb5b = 0x80;
    *(uint8_t*)0x7fff001fbb5a = 0x18;
    *(uint8_t*)0x7fff001fbb59 = 0x5f;
    *(uint64_t*)0x7fff001fbb58 = v52078;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbb57 = 0x3d;
    *(uint8_t*)0x7fff001fbb56 = 0xba;
    *(uint8_t*)0x7fff001fbb55 = 0xe1;
    *(uint8_t*)0x7fff001fbb54 = 0x58;
    *(uint8_t*)0x7fff001fbb53 = 0x2e;
    *(uint8_t*)0x7fff001fbb52 = 0x83;
    *(uint8_t*)0x7fff001fbb51 = 0x6;
    *(uint64_t*)0x7fff001fbb50 = v51926;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbb4f = 0x0;
    *(uint8_t*)0x7fff001fbb4e = 0x0;
    *(uint8_t*)0x7fff001fbb4d = 0x0;
    *(uint8_t*)0x7fff001fbb4c = 0x0;
    *(uint8_t*)0x7fff001fbb4b = 0x0;
    *(uint8_t*)0x7fff001fbb4a = 0x0;
    *(uint8_t*)0x7fff001fbb49 = 0x0;
    *(uint64_t*)0x7fff001fbb48 = v51972;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbb47 = 0x81;
    *(uint8_t*)0x7fff001fbb46 = 0xaf;
    *(uint8_t*)0x7fff001fbb45 = 0x6d;
    *(uint8_t*)0x7fff001fbb44 = 0xbf;
    *(uint8_t*)0x7fff001fbb43 = 0x49;
    *(uint8_t*)0x7fff001fbb42 = 0x21;
    *(uint8_t*)0x7fff001fbb41 = 0x46;
    *(uint64_t*)0x7fff001fbb40 = v52032;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbb1f = 0x0;
    *(uint8_t*)0x7fff001fbb1e = 0x0;
    *(uint8_t*)0x7fff001fbb1d = 0x0;
    *(uint8_t*)0x7fff001fbb1c = 0x1;
    *(uint8_t*)0x7fff001fbb1b = 0x80;
    *(uint8_t*)0x7fff001fbb1a = 0x3;
    *(uint8_t*)0x7fff001fbb19 = 0x2c;
    *(uint64_t*)0x7fff001fbb18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbb17 = 0x0;
    *(uint8_t*)0x7fff001fbb16 = 0x0;
    *(uint8_t*)0x7fff001fbb15 = 0x0;
    *(uint8_t*)0x7fff001fbb14 = 0x1;
    *(uint8_t*)0x7fff001fbb13 = 0x80;
    *(uint8_t*)0x7fff001fbb12 = 0x3;
    *(uint8_t*)0x7fff001fbb11 = 0x2b;
    *(uint64_t*)0x7fff001fbb10 = v52330;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbb0f = 0x0;
    *(uint8_t*)0x7fff001fbb0e = 0x0;
    *(uint8_t*)0x7fff001fbb0d = 0x0;
    *(uint8_t*)0x7fff001fbb0c = 0x0;
    *(uint8_t*)0x7fff001fbb0b = 0x0;
    *(uint8_t*)0x7fff001fbb0a = 0x0;
    *(uint8_t*)0x7fff001fbb09 = 0x0;
    *(uint64_t*)0x7fff001fbb08 = v52315;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbb07 = t584;
    *(uint8_t*)0x7fff001fbb06 = t585;
    *(uint8_t*)0x7fff001fbb05 = t586;
    *(uint8_t*)0x7fff001fbb04 = t587;
    *(uint8_t*)0x7fff001fbb03 = t588;
    *(uint8_t*)0x7fff001fbb02 = t589;
    *(uint8_t*)0x7fff001fbb01 = t590;
    *(uint64_t*)0x7fff001fbb00 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbaff = 0x0;
    *(uint8_t*)0x7fff001fbafe = 0x0;
    *(uint8_t*)0x7fff001fbafd = 0x0;
    *(uint8_t*)0x7fff001fbafc = 0x1;
    *(uint8_t*)0x7fff001fbafb = 0x80;
    *(uint8_t*)0x7fff001fbafa = 0x18;
    *(uint8_t*)0x7fff001fbaf9 = 0x5f;
    *(uint64_t*)0x7fff001fbaf8 = v52346;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbaf7 = 0x3d;
    *(uint8_t*)0x7fff001fbaf6 = 0xba;
    *(uint8_t*)0x7fff001fbaf5 = 0xe1;
    *(uint8_t*)0x7fff001fbaf4 = 0x58;
    *(uint8_t*)0x7fff001fbaf3 = 0x2e;
    *(uint8_t*)0x7fff001fbaf2 = 0x83;
    *(uint8_t*)0x7fff001fbaf1 = 0x6;
    *(uint64_t*)0x7fff001fbaf0 = v52194;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbaef = 0x0;
    *(uint8_t*)0x7fff001fbaee = 0x0;
    *(uint8_t*)0x7fff001fbaed = 0x0;
    *(uint8_t*)0x7fff001fbaec = 0x0;
    *(uint8_t*)0x7fff001fbaeb = 0x0;
    *(uint8_t*)0x7fff001fbaea = 0x0;
    *(uint8_t*)0x7fff001fbae9 = 0x0;
    *(uint64_t*)0x7fff001fbae8 = v52240;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbae7 = 0x81;
    *(uint8_t*)0x7fff001fbae6 = 0xaf;
    *(uint8_t*)0x7fff001fbae5 = 0x6d;
    *(uint8_t*)0x7fff001fbae4 = 0xbf;
    *(uint8_t*)0x7fff001fbae3 = 0x49;
    *(uint8_t*)0x7fff001fbae2 = 0x21;
    *(uint8_t*)0x7fff001fbae1 = 0x46;
    *(uint64_t*)0x7fff001fbae0 = v52300;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbabf = 0x0;
    *(uint8_t*)0x7fff001fbabe = 0x0;
    *(uint8_t*)0x7fff001fbabd = 0x0;
    *(uint8_t*)0x7fff001fbabc = 0x1;
    *(uint8_t*)0x7fff001fbabb = 0x80;
    *(uint8_t*)0x7fff001fbaba = 0x3;
    *(uint8_t*)0x7fff001fbab9 = 0x2c;
    *(uint64_t*)0x7fff001fbab8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbab7 = 0x0;
    *(uint8_t*)0x7fff001fbab6 = 0x0;
    *(uint8_t*)0x7fff001fbab5 = 0x0;
    *(uint8_t*)0x7fff001fbab4 = 0x1;
    *(uint8_t*)0x7fff001fbab3 = 0x80;
    *(uint8_t*)0x7fff001fbab2 = 0x3;
    *(uint8_t*)0x7fff001fbab1 = 0x2b;
    *(uint64_t*)0x7fff001fbab0 = v52598;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbaaf = 0x0;
    *(uint8_t*)0x7fff001fbaae = 0x0;
    *(uint8_t*)0x7fff001fbaad = 0x0;
    *(uint8_t*)0x7fff001fbaac = 0x0;
    *(uint8_t*)0x7fff001fbaab = 0x0;
    *(uint8_t*)0x7fff001fbaaa = 0x0;
    *(uint8_t*)0x7fff001fbaa9 = 0x0;
    *(uint64_t*)0x7fff001fbaa8 = v52583;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbaa7 = t584;
    *(uint8_t*)0x7fff001fbaa6 = t585;
    *(uint8_t*)0x7fff001fbaa5 = t586;
    *(uint8_t*)0x7fff001fbaa4 = t587;
    *(uint8_t*)0x7fff001fbaa3 = t588;
    *(uint8_t*)0x7fff001fbaa2 = t589;
    *(uint8_t*)0x7fff001fbaa1 = t590;
    *(uint64_t*)0x7fff001fbaa0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fba9f = 0x0;
    *(uint8_t*)0x7fff001fba9e = 0x0;
    *(uint8_t*)0x7fff001fba9d = 0x0;
    *(uint8_t*)0x7fff001fba9c = 0x1;
    *(uint8_t*)0x7fff001fba9b = 0x80;
    *(uint8_t*)0x7fff001fba9a = 0x18;
    *(uint8_t*)0x7fff001fba99 = 0x5f;
    *(uint64_t*)0x7fff001fba98 = v52614;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fba97 = 0x3d;
    *(uint8_t*)0x7fff001fba96 = 0xba;
    *(uint8_t*)0x7fff001fba95 = 0xe1;
    *(uint8_t*)0x7fff001fba94 = 0x58;
    *(uint8_t*)0x7fff001fba93 = 0x2e;
    *(uint8_t*)0x7fff001fba92 = 0x83;
    *(uint8_t*)0x7fff001fba91 = 0x6;
    *(uint64_t*)0x7fff001fba90 = v52462;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fba8f = 0x0;
    *(uint8_t*)0x7fff001fba8e = 0x0;
    *(uint8_t*)0x7fff001fba8d = 0x0;
    *(uint8_t*)0x7fff001fba8c = 0x0;
    *(uint8_t*)0x7fff001fba8b = 0x0;
    *(uint8_t*)0x7fff001fba8a = 0x0;
    *(uint8_t*)0x7fff001fba89 = 0x0;
    *(uint64_t*)0x7fff001fba88 = v52508;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fba87 = 0x81;
    *(uint8_t*)0x7fff001fba86 = 0xaf;
    *(uint8_t*)0x7fff001fba85 = 0x6d;
    *(uint8_t*)0x7fff001fba84 = 0xbf;
    *(uint8_t*)0x7fff001fba83 = 0x49;
    *(uint8_t*)0x7fff001fba82 = 0x21;
    *(uint8_t*)0x7fff001fba81 = 0x46;
    *(uint64_t*)0x7fff001fba80 = v52568;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fba5f = 0x0;
    *(uint8_t*)0x7fff001fba5e = 0x0;
    *(uint8_t*)0x7fff001fba5d = 0x0;
    *(uint8_t*)0x7fff001fba5c = 0x1;
    *(uint8_t*)0x7fff001fba5b = 0x80;
    *(uint8_t*)0x7fff001fba5a = 0x3;
    *(uint8_t*)0x7fff001fba59 = 0x2c;
    *(uint64_t*)0x7fff001fba58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fba57 = 0x0;
    *(uint8_t*)0x7fff001fba56 = 0x0;
    *(uint8_t*)0x7fff001fba55 = 0x0;
    *(uint8_t*)0x7fff001fba54 = 0x1;
    *(uint8_t*)0x7fff001fba53 = 0x80;
    *(uint8_t*)0x7fff001fba52 = 0x3;
    *(uint8_t*)0x7fff001fba51 = 0x2b;
    *(uint64_t*)0x7fff001fba50 = v52866;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fba4f = 0x0;
    *(uint8_t*)0x7fff001fba4e = 0x0;
    *(uint8_t*)0x7fff001fba4d = 0x0;
    *(uint8_t*)0x7fff001fba4c = 0x0;
    *(uint8_t*)0x7fff001fba4b = 0x0;
    *(uint8_t*)0x7fff001fba4a = 0x0;
    *(uint8_t*)0x7fff001fba49 = 0x0;
    *(uint64_t*)0x7fff001fba48 = v52851;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fba47 = t584;
    *(uint8_t*)0x7fff001fba46 = t585;
    *(uint8_t*)0x7fff001fba45 = t586;
    *(uint8_t*)0x7fff001fba44 = t587;
    *(uint8_t*)0x7fff001fba43 = t588;
    *(uint8_t*)0x7fff001fba42 = t589;
    *(uint8_t*)0x7fff001fba41 = t590;
    *(uint64_t*)0x7fff001fba40 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fba3f = 0x0;
    *(uint8_t*)0x7fff001fba3e = 0x0;
    *(uint8_t*)0x7fff001fba3d = 0x0;
    *(uint8_t*)0x7fff001fba3c = 0x1;
    *(uint8_t*)0x7fff001fba3b = 0x80;
    *(uint8_t*)0x7fff001fba3a = 0x18;
    *(uint8_t*)0x7fff001fba39 = 0x5f;
    *(uint64_t*)0x7fff001fba38 = v52882;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fba37 = 0x3d;
    *(uint8_t*)0x7fff001fba36 = 0xba;
    *(uint8_t*)0x7fff001fba35 = 0xe1;
    *(uint8_t*)0x7fff001fba34 = 0x58;
    *(uint8_t*)0x7fff001fba33 = 0x2e;
    *(uint8_t*)0x7fff001fba32 = 0x83;
    *(uint8_t*)0x7fff001fba31 = 0x6;
    *(uint64_t*)0x7fff001fba30 = v52730;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fba2f = 0x0;
    *(uint8_t*)0x7fff001fba2e = 0x0;
    *(uint8_t*)0x7fff001fba2d = 0x0;
    *(uint8_t*)0x7fff001fba2c = 0x0;
    *(uint8_t*)0x7fff001fba2b = 0x0;
    *(uint8_t*)0x7fff001fba2a = 0x0;
    *(uint8_t*)0x7fff001fba29 = 0x0;
    *(uint64_t*)0x7fff001fba28 = v52776;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fba27 = 0x81;
    *(uint8_t*)0x7fff001fba26 = 0xaf;
    *(uint8_t*)0x7fff001fba25 = 0x6d;
    *(uint8_t*)0x7fff001fba24 = 0xbf;
    *(uint8_t*)0x7fff001fba23 = 0x49;
    *(uint8_t*)0x7fff001fba22 = 0x21;
    *(uint8_t*)0x7fff001fba21 = 0x46;
    *(uint64_t*)0x7fff001fba20 = v52836;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb9ff = 0x0;
    *(uint8_t*)0x7fff001fb9fe = 0x0;
    *(uint8_t*)0x7fff001fb9fd = 0x0;
    *(uint8_t*)0x7fff001fb9fc = 0x1;
    *(uint8_t*)0x7fff001fb9fb = 0x80;
    *(uint8_t*)0x7fff001fb9fa = 0x3;
    *(uint8_t*)0x7fff001fb9f9 = 0x2c;
    *(uint64_t*)0x7fff001fb9f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb9f7 = 0x0;
    *(uint8_t*)0x7fff001fb9f6 = 0x0;
    *(uint8_t*)0x7fff001fb9f5 = 0x0;
    *(uint8_t*)0x7fff001fb9f4 = 0x1;
    *(uint8_t*)0x7fff001fb9f3 = 0x80;
    *(uint8_t*)0x7fff001fb9f2 = 0x3;
    *(uint8_t*)0x7fff001fb9f1 = 0x2b;
    *(uint64_t*)0x7fff001fb9f0 = v53134;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb9ef = 0x0;
    *(uint8_t*)0x7fff001fb9ee = 0x0;
    *(uint8_t*)0x7fff001fb9ed = 0x0;
    *(uint8_t*)0x7fff001fb9ec = 0x0;
    *(uint8_t*)0x7fff001fb9eb = 0x0;
    *(uint8_t*)0x7fff001fb9ea = 0x0;
    *(uint8_t*)0x7fff001fb9e9 = 0x0;
    *(uint64_t*)0x7fff001fb9e8 = v53119;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb9e7 = t584;
    *(uint8_t*)0x7fff001fb9e6 = t585;
    *(uint8_t*)0x7fff001fb9e5 = t586;
    *(uint8_t*)0x7fff001fb9e4 = t587;
    *(uint8_t*)0x7fff001fb9e3 = t588;
    *(uint8_t*)0x7fff001fb9e2 = t589;
    *(uint8_t*)0x7fff001fb9e1 = t590;
    *(uint64_t*)0x7fff001fb9e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb9df = 0x0;
    *(uint8_t*)0x7fff001fb9de = 0x0;
    *(uint8_t*)0x7fff001fb9dd = 0x0;
    *(uint8_t*)0x7fff001fb9dc = 0x1;
    *(uint8_t*)0x7fff001fb9db = 0x80;
    *(uint8_t*)0x7fff001fb9da = 0x18;
    *(uint8_t*)0x7fff001fb9d9 = 0x5f;
    *(uint64_t*)0x7fff001fb9d8 = v53150;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb9d7 = 0x3d;
    *(uint8_t*)0x7fff001fb9d6 = 0xba;
    *(uint8_t*)0x7fff001fb9d5 = 0xe1;
    *(uint8_t*)0x7fff001fb9d4 = 0x58;
    *(uint8_t*)0x7fff001fb9d3 = 0x2e;
    *(uint8_t*)0x7fff001fb9d2 = 0x83;
    *(uint8_t*)0x7fff001fb9d1 = 0x6;
    *(uint64_t*)0x7fff001fb9d0 = v52998;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb9cf = 0x0;
    *(uint8_t*)0x7fff001fb9ce = 0x0;
    *(uint8_t*)0x7fff001fb9cd = 0x0;
    *(uint8_t*)0x7fff001fb9cc = 0x0;
    *(uint8_t*)0x7fff001fb9cb = 0x0;
    *(uint8_t*)0x7fff001fb9ca = 0x0;
    *(uint8_t*)0x7fff001fb9c9 = 0x0;
    *(uint64_t*)0x7fff001fb9c8 = v53044;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb9c7 = 0x81;
    *(uint8_t*)0x7fff001fb9c6 = 0xaf;
    *(uint8_t*)0x7fff001fb9c5 = 0x6d;
    *(uint8_t*)0x7fff001fb9c4 = 0xbf;
    *(uint8_t*)0x7fff001fb9c3 = 0x49;
    *(uint8_t*)0x7fff001fb9c2 = 0x21;
    *(uint8_t*)0x7fff001fb9c1 = 0x46;
    *(uint64_t*)0x7fff001fb9c0 = v53104;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb99f = 0x0;
    *(uint8_t*)0x7fff001fb99e = 0x0;
    *(uint8_t*)0x7fff001fb99d = 0x0;
    *(uint8_t*)0x7fff001fb99c = 0x1;
    *(uint8_t*)0x7fff001fb99b = 0x80;
    *(uint8_t*)0x7fff001fb99a = 0x3;
    *(uint8_t*)0x7fff001fb999 = 0x2c;
    *(uint64_t*)0x7fff001fb998 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb997 = 0x0;
    *(uint8_t*)0x7fff001fb996 = 0x0;
    *(uint8_t*)0x7fff001fb995 = 0x0;
    *(uint8_t*)0x7fff001fb994 = 0x1;
    *(uint8_t*)0x7fff001fb993 = 0x80;
    *(uint8_t*)0x7fff001fb992 = 0x3;
    *(uint8_t*)0x7fff001fb991 = 0x2b;
    *(uint64_t*)0x7fff001fb990 = v53402;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb98f = 0x0;
    *(uint8_t*)0x7fff001fb98e = 0x0;
    *(uint8_t*)0x7fff001fb98d = 0x0;
    *(uint8_t*)0x7fff001fb98c = 0x0;
    *(uint8_t*)0x7fff001fb98b = 0x0;
    *(uint8_t*)0x7fff001fb98a = 0x0;
    *(uint8_t*)0x7fff001fb989 = 0x0;
    *(uint64_t*)0x7fff001fb988 = v53387;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb987 = t584;
    *(uint8_t*)0x7fff001fb986 = t585;
    *(uint8_t*)0x7fff001fb985 = t586;
    *(uint8_t*)0x7fff001fb984 = t587;
    *(uint8_t*)0x7fff001fb983 = t588;
    *(uint8_t*)0x7fff001fb982 = t589;
    *(uint8_t*)0x7fff001fb981 = t590;
    *(uint64_t*)0x7fff001fb980 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb97f = 0x0;
    *(uint8_t*)0x7fff001fb97e = 0x0;
    *(uint8_t*)0x7fff001fb97d = 0x0;
    *(uint8_t*)0x7fff001fb97c = 0x1;
    *(uint8_t*)0x7fff001fb97b = 0x80;
    *(uint8_t*)0x7fff001fb97a = 0x18;
    *(uint8_t*)0x7fff001fb979 = 0x5f;
    *(uint64_t*)0x7fff001fb978 = v53418;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb977 = 0x3d;
    *(uint8_t*)0x7fff001fb976 = 0xba;
    *(uint8_t*)0x7fff001fb975 = 0xe1;
    *(uint8_t*)0x7fff001fb974 = 0x58;
    *(uint8_t*)0x7fff001fb973 = 0x2e;
    *(uint8_t*)0x7fff001fb972 = 0x83;
    *(uint8_t*)0x7fff001fb971 = 0x6;
    *(uint64_t*)0x7fff001fb970 = v53266;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb96f = 0x0;
    *(uint8_t*)0x7fff001fb96e = 0x0;
    *(uint8_t*)0x7fff001fb96d = 0x0;
    *(uint8_t*)0x7fff001fb96c = 0x0;
    *(uint8_t*)0x7fff001fb96b = 0x0;
    *(uint8_t*)0x7fff001fb96a = 0x0;
    *(uint8_t*)0x7fff001fb969 = 0x0;
    *(uint64_t*)0x7fff001fb968 = v53312;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb967 = 0x81;
    *(uint8_t*)0x7fff001fb966 = 0xaf;
    *(uint8_t*)0x7fff001fb965 = 0x6d;
    *(uint8_t*)0x7fff001fb964 = 0xbf;
    *(uint8_t*)0x7fff001fb963 = 0x49;
    *(uint8_t*)0x7fff001fb962 = 0x21;
    *(uint8_t*)0x7fff001fb961 = 0x46;
    *(uint64_t*)0x7fff001fb960 = v53372;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb93f = 0x0;
    *(uint8_t*)0x7fff001fb93e = 0x0;
    *(uint8_t*)0x7fff001fb93d = 0x0;
    *(uint8_t*)0x7fff001fb93c = 0x1;
    *(uint8_t*)0x7fff001fb93b = 0x80;
    *(uint8_t*)0x7fff001fb93a = 0x3;
    *(uint8_t*)0x7fff001fb939 = 0x2c;
    *(uint64_t*)0x7fff001fb938 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb937 = 0x0;
    *(uint8_t*)0x7fff001fb936 = 0x0;
    *(uint8_t*)0x7fff001fb935 = 0x0;
    *(uint8_t*)0x7fff001fb934 = 0x1;
    *(uint8_t*)0x7fff001fb933 = 0x80;
    *(uint8_t*)0x7fff001fb932 = 0x3;
    *(uint8_t*)0x7fff001fb931 = 0x2b;
    *(uint64_t*)0x7fff001fb930 = v53670;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb92f = 0x0;
    *(uint8_t*)0x7fff001fb92e = 0x0;
    *(uint8_t*)0x7fff001fb92d = 0x0;
    *(uint8_t*)0x7fff001fb92c = 0x0;
    *(uint8_t*)0x7fff001fb92b = 0x0;
    *(uint8_t*)0x7fff001fb92a = 0x0;
    *(uint8_t*)0x7fff001fb929 = 0x0;
    *(uint64_t*)0x7fff001fb928 = v53655;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb927 = t584;
    *(uint8_t*)0x7fff001fb926 = t585;
    *(uint8_t*)0x7fff001fb925 = t586;
    *(uint8_t*)0x7fff001fb924 = t587;
    *(uint8_t*)0x7fff001fb923 = t588;
    *(uint8_t*)0x7fff001fb922 = t589;
    *(uint8_t*)0x7fff001fb921 = t590;
    *(uint64_t*)0x7fff001fb920 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb91f = 0x0;
    *(uint8_t*)0x7fff001fb91e = 0x0;
    *(uint8_t*)0x7fff001fb91d = 0x0;
    *(uint8_t*)0x7fff001fb91c = 0x1;
    *(uint8_t*)0x7fff001fb91b = 0x80;
    *(uint8_t*)0x7fff001fb91a = 0x18;
    *(uint8_t*)0x7fff001fb919 = 0x5f;
    *(uint64_t*)0x7fff001fb918 = v53686;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb917 = 0x3d;
    *(uint8_t*)0x7fff001fb916 = 0xba;
    *(uint8_t*)0x7fff001fb915 = 0xe1;
    *(uint8_t*)0x7fff001fb914 = 0x58;
    *(uint8_t*)0x7fff001fb913 = 0x2e;
    *(uint8_t*)0x7fff001fb912 = 0x83;
    *(uint8_t*)0x7fff001fb911 = 0x6;
    *(uint64_t*)0x7fff001fb910 = v53534;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb90f = 0x0;
    *(uint8_t*)0x7fff001fb90e = 0x0;
    *(uint8_t*)0x7fff001fb90d = 0x0;
    *(uint8_t*)0x7fff001fb90c = 0x0;
    *(uint8_t*)0x7fff001fb90b = 0x0;
    *(uint8_t*)0x7fff001fb90a = 0x0;
    *(uint8_t*)0x7fff001fb909 = 0x0;
    *(uint64_t*)0x7fff001fb908 = v53580;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb907 = 0x81;
    *(uint8_t*)0x7fff001fb906 = 0xaf;
    *(uint8_t*)0x7fff001fb905 = 0x6d;
    *(uint8_t*)0x7fff001fb904 = 0xbf;
    *(uint8_t*)0x7fff001fb903 = 0x49;
    *(uint8_t*)0x7fff001fb902 = 0x21;
    *(uint8_t*)0x7fff001fb901 = 0x46;
    *(uint64_t*)0x7fff001fb900 = v53640;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb8df = 0x0;
    *(uint8_t*)0x7fff001fb8de = 0x0;
    *(uint8_t*)0x7fff001fb8dd = 0x0;
    *(uint8_t*)0x7fff001fb8dc = 0x1;
    *(uint8_t*)0x7fff001fb8db = 0x80;
    *(uint8_t*)0x7fff001fb8da = 0x3;
    *(uint8_t*)0x7fff001fb8d9 = 0x2c;
    *(uint64_t*)0x7fff001fb8d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb8d7 = 0x0;
    *(uint8_t*)0x7fff001fb8d6 = 0x0;
    *(uint8_t*)0x7fff001fb8d5 = 0x0;
    *(uint8_t*)0x7fff001fb8d4 = 0x1;
    *(uint8_t*)0x7fff001fb8d3 = 0x80;
    *(uint8_t*)0x7fff001fb8d2 = 0x3;
    *(uint8_t*)0x7fff001fb8d1 = 0x2b;
    *(uint64_t*)0x7fff001fb8d0 = v53938;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb8cf = 0x0;
    *(uint8_t*)0x7fff001fb8ce = 0x0;
    *(uint8_t*)0x7fff001fb8cd = 0x0;
    *(uint8_t*)0x7fff001fb8cc = 0x0;
    *(uint8_t*)0x7fff001fb8cb = 0x0;
    *(uint8_t*)0x7fff001fb8ca = 0x0;
    *(uint8_t*)0x7fff001fb8c9 = 0x0;
    *(uint64_t*)0x7fff001fb8c8 = v53923;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb8c7 = t584;
    *(uint8_t*)0x7fff001fb8c6 = t585;
    *(uint8_t*)0x7fff001fb8c5 = t586;
    *(uint8_t*)0x7fff001fb8c4 = t587;
    *(uint8_t*)0x7fff001fb8c3 = t588;
    *(uint8_t*)0x7fff001fb8c2 = t589;
    *(uint8_t*)0x7fff001fb8c1 = t590;
    *(uint64_t*)0x7fff001fb8c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb8bf = 0x0;
    *(uint8_t*)0x7fff001fb8be = 0x0;
    *(uint8_t*)0x7fff001fb8bd = 0x0;
    *(uint8_t*)0x7fff001fb8bc = 0x1;
    *(uint8_t*)0x7fff001fb8bb = 0x80;
    *(uint8_t*)0x7fff001fb8ba = 0x18;
    *(uint8_t*)0x7fff001fb8b9 = 0x5f;
    *(uint64_t*)0x7fff001fb8b8 = v53954;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb8b7 = 0x3d;
    *(uint8_t*)0x7fff001fb8b6 = 0xba;
    *(uint8_t*)0x7fff001fb8b5 = 0xe1;
    *(uint8_t*)0x7fff001fb8b4 = 0x58;
    *(uint8_t*)0x7fff001fb8b3 = 0x2e;
    *(uint8_t*)0x7fff001fb8b2 = 0x83;
    *(uint8_t*)0x7fff001fb8b1 = 0x6;
    *(uint64_t*)0x7fff001fb8b0 = v53802;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb8af = 0x0;
    *(uint8_t*)0x7fff001fb8ae = 0x0;
    *(uint8_t*)0x7fff001fb8ad = 0x0;
    *(uint8_t*)0x7fff001fb8ac = 0x0;
    *(uint8_t*)0x7fff001fb8ab = 0x0;
    *(uint8_t*)0x7fff001fb8aa = 0x0;
    *(uint8_t*)0x7fff001fb8a9 = 0x0;
    *(uint64_t*)0x7fff001fb8a8 = v53848;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb8a7 = 0x81;
    *(uint8_t*)0x7fff001fb8a6 = 0xaf;
    *(uint8_t*)0x7fff001fb8a5 = 0x6d;
    *(uint8_t*)0x7fff001fb8a4 = 0xbf;
    *(uint8_t*)0x7fff001fb8a3 = 0x49;
    *(uint8_t*)0x7fff001fb8a2 = 0x21;
    *(uint8_t*)0x7fff001fb8a1 = 0x46;
    *(uint64_t*)0x7fff001fb8a0 = v53908;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb87f = 0x0;
    *(uint8_t*)0x7fff001fb87e = 0x0;
    *(uint8_t*)0x7fff001fb87d = 0x0;
    *(uint8_t*)0x7fff001fb87c = 0x1;
    *(uint8_t*)0x7fff001fb87b = 0x80;
    *(uint8_t*)0x7fff001fb87a = 0x3;
    *(uint8_t*)0x7fff001fb879 = 0x2c;
    *(uint64_t*)0x7fff001fb878 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb877 = 0x0;
    *(uint8_t*)0x7fff001fb876 = 0x0;
    *(uint8_t*)0x7fff001fb875 = 0x0;
    *(uint8_t*)0x7fff001fb874 = 0x1;
    *(uint8_t*)0x7fff001fb873 = 0x80;
    *(uint8_t*)0x7fff001fb872 = 0x3;
    *(uint8_t*)0x7fff001fb871 = 0x2b;
    *(uint64_t*)0x7fff001fb870 = v54206;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb86f = 0x0;
    *(uint8_t*)0x7fff001fb86e = 0x0;
    *(uint8_t*)0x7fff001fb86d = 0x0;
    *(uint8_t*)0x7fff001fb86c = 0x0;
    *(uint8_t*)0x7fff001fb86b = 0x0;
    *(uint8_t*)0x7fff001fb86a = 0x0;
    *(uint8_t*)0x7fff001fb869 = 0x0;
    *(uint64_t*)0x7fff001fb868 = v54191;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb867 = t584;
    *(uint8_t*)0x7fff001fb866 = t585;
    *(uint8_t*)0x7fff001fb865 = t586;
    *(uint8_t*)0x7fff001fb864 = t587;
    *(uint8_t*)0x7fff001fb863 = t588;
    *(uint8_t*)0x7fff001fb862 = t589;
    *(uint8_t*)0x7fff001fb861 = t590;
    *(uint64_t*)0x7fff001fb860 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb85f = 0x0;
    *(uint8_t*)0x7fff001fb85e = 0x0;
    *(uint8_t*)0x7fff001fb85d = 0x0;
    *(uint8_t*)0x7fff001fb85c = 0x1;
    *(uint8_t*)0x7fff001fb85b = 0x80;
    *(uint8_t*)0x7fff001fb85a = 0x18;
    *(uint8_t*)0x7fff001fb859 = 0x5f;
    *(uint64_t*)0x7fff001fb858 = v54222;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb857 = 0x3d;
    *(uint8_t*)0x7fff001fb856 = 0xba;
    *(uint8_t*)0x7fff001fb855 = 0xe1;
    *(uint8_t*)0x7fff001fb854 = 0x58;
    *(uint8_t*)0x7fff001fb853 = 0x2e;
    *(uint8_t*)0x7fff001fb852 = 0x83;
    *(uint8_t*)0x7fff001fb851 = 0x6;
    *(uint64_t*)0x7fff001fb850 = v54070;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb84f = 0x0;
    *(uint8_t*)0x7fff001fb84e = 0x0;
    *(uint8_t*)0x7fff001fb84d = 0x0;
    *(uint8_t*)0x7fff001fb84c = 0x0;
    *(uint8_t*)0x7fff001fb84b = 0x0;
    *(uint8_t*)0x7fff001fb84a = 0x0;
    *(uint8_t*)0x7fff001fb849 = 0x0;
    *(uint64_t*)0x7fff001fb848 = v54116;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb847 = 0x81;
    *(uint8_t*)0x7fff001fb846 = 0xaf;
    *(uint8_t*)0x7fff001fb845 = 0x6d;
    *(uint8_t*)0x7fff001fb844 = 0xbf;
    *(uint8_t*)0x7fff001fb843 = 0x49;
    *(uint8_t*)0x7fff001fb842 = 0x21;
    *(uint8_t*)0x7fff001fb841 = 0x46;
    *(uint64_t*)0x7fff001fb840 = v54176;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb81f = 0x0;
    *(uint8_t*)0x7fff001fb81e = 0x0;
    *(uint8_t*)0x7fff001fb81d = 0x0;
    *(uint8_t*)0x7fff001fb81c = 0x1;
    *(uint8_t*)0x7fff001fb81b = 0x80;
    *(uint8_t*)0x7fff001fb81a = 0x3;
    *(uint8_t*)0x7fff001fb819 = 0x2c;
    *(uint64_t*)0x7fff001fb818 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb817 = 0x0;
    *(uint8_t*)0x7fff001fb816 = 0x0;
    *(uint8_t*)0x7fff001fb815 = 0x0;
    *(uint8_t*)0x7fff001fb814 = 0x1;
    *(uint8_t*)0x7fff001fb813 = 0x80;
    *(uint8_t*)0x7fff001fb812 = 0x3;
    *(uint8_t*)0x7fff001fb811 = 0x2b;
    *(uint64_t*)0x7fff001fb810 = v54474;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb80f = 0x0;
    *(uint8_t*)0x7fff001fb80e = 0x0;
    *(uint8_t*)0x7fff001fb80d = 0x0;
    *(uint8_t*)0x7fff001fb80c = 0x0;
    *(uint8_t*)0x7fff001fb80b = 0x0;
    *(uint8_t*)0x7fff001fb80a = 0x0;
    *(uint8_t*)0x7fff001fb809 = 0x0;
    *(uint64_t*)0x7fff001fb808 = v54459;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb807 = t584;
    *(uint8_t*)0x7fff001fb806 = t585;
    *(uint8_t*)0x7fff001fb805 = t586;
    *(uint8_t*)0x7fff001fb804 = t587;
    *(uint8_t*)0x7fff001fb803 = t588;
    *(uint8_t*)0x7fff001fb802 = t589;
    *(uint8_t*)0x7fff001fb801 = t590;
    *(uint64_t*)0x7fff001fb800 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb7ff = 0x0;
    *(uint8_t*)0x7fff001fb7fe = 0x0;
    *(uint8_t*)0x7fff001fb7fd = 0x0;
    *(uint8_t*)0x7fff001fb7fc = 0x1;
    *(uint8_t*)0x7fff001fb7fb = 0x80;
    *(uint8_t*)0x7fff001fb7fa = 0x18;
    *(uint8_t*)0x7fff001fb7f9 = 0x5f;
    *(uint64_t*)0x7fff001fb7f8 = v54490;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb7f7 = 0x3d;
    *(uint8_t*)0x7fff001fb7f6 = 0xba;
    *(uint8_t*)0x7fff001fb7f5 = 0xe1;
    *(uint8_t*)0x7fff001fb7f4 = 0x58;
    *(uint8_t*)0x7fff001fb7f3 = 0x2e;
    *(uint8_t*)0x7fff001fb7f2 = 0x83;
    *(uint8_t*)0x7fff001fb7f1 = 0x6;
    *(uint64_t*)0x7fff001fb7f0 = v54338;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb7ef = 0x0;
    *(uint8_t*)0x7fff001fb7ee = 0x0;
    *(uint8_t*)0x7fff001fb7ed = 0x0;
    *(uint8_t*)0x7fff001fb7ec = 0x0;
    *(uint8_t*)0x7fff001fb7eb = 0x0;
    *(uint8_t*)0x7fff001fb7ea = 0x0;
    *(uint8_t*)0x7fff001fb7e9 = 0x0;
    *(uint64_t*)0x7fff001fb7e8 = v54384;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb7e7 = 0x81;
    *(uint8_t*)0x7fff001fb7e6 = 0xaf;
    *(uint8_t*)0x7fff001fb7e5 = 0x6d;
    *(uint8_t*)0x7fff001fb7e4 = 0xbf;
    *(uint8_t*)0x7fff001fb7e3 = 0x49;
    *(uint8_t*)0x7fff001fb7e2 = 0x21;
    *(uint8_t*)0x7fff001fb7e1 = 0x46;
    *(uint64_t*)0x7fff001fb7e0 = v54444;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb7bf = 0x0;
    *(uint8_t*)0x7fff001fb7be = 0x0;
    *(uint8_t*)0x7fff001fb7bd = 0x0;
    *(uint8_t*)0x7fff001fb7bc = 0x1;
    *(uint8_t*)0x7fff001fb7bb = 0x80;
    *(uint8_t*)0x7fff001fb7ba = 0x3;
    *(uint8_t*)0x7fff001fb7b9 = 0x2c;
    *(uint64_t*)0x7fff001fb7b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb7b7 = 0x0;
    *(uint8_t*)0x7fff001fb7b6 = 0x0;
    *(uint8_t*)0x7fff001fb7b5 = 0x0;
    *(uint8_t*)0x7fff001fb7b4 = 0x1;
    *(uint8_t*)0x7fff001fb7b3 = 0x80;
    *(uint8_t*)0x7fff001fb7b2 = 0x3;
    *(uint8_t*)0x7fff001fb7b1 = 0x2b;
    *(uint64_t*)0x7fff001fb7b0 = v54742;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb7af = 0x0;
    *(uint8_t*)0x7fff001fb7ae = 0x0;
    *(uint8_t*)0x7fff001fb7ad = 0x0;
    *(uint8_t*)0x7fff001fb7ac = 0x0;
    *(uint8_t*)0x7fff001fb7ab = 0x0;
    *(uint8_t*)0x7fff001fb7aa = 0x0;
    *(uint8_t*)0x7fff001fb7a9 = 0x0;
    *(uint64_t*)0x7fff001fb7a8 = v54727;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb7a7 = t584;
    *(uint8_t*)0x7fff001fb7a6 = t585;
    *(uint8_t*)0x7fff001fb7a5 = t586;
    *(uint8_t*)0x7fff001fb7a4 = t587;
    *(uint8_t*)0x7fff001fb7a3 = t588;
    *(uint8_t*)0x7fff001fb7a2 = t589;
    *(uint8_t*)0x7fff001fb7a1 = t590;
    *(uint64_t*)0x7fff001fb7a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb79f = 0x0;
    *(uint8_t*)0x7fff001fb79e = 0x0;
    *(uint8_t*)0x7fff001fb79d = 0x0;
    *(uint8_t*)0x7fff001fb79c = 0x1;
    *(uint8_t*)0x7fff001fb79b = 0x80;
    *(uint8_t*)0x7fff001fb79a = 0x18;
    *(uint8_t*)0x7fff001fb799 = 0x5f;
    *(uint64_t*)0x7fff001fb798 = v54758;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb797 = 0x3d;
    *(uint8_t*)0x7fff001fb796 = 0xba;
    *(uint8_t*)0x7fff001fb795 = 0xe1;
    *(uint8_t*)0x7fff001fb794 = 0x58;
    *(uint8_t*)0x7fff001fb793 = 0x2e;
    *(uint8_t*)0x7fff001fb792 = 0x83;
    *(uint8_t*)0x7fff001fb791 = 0x6;
    *(uint64_t*)0x7fff001fb790 = v54606;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb78f = 0x0;
    *(uint8_t*)0x7fff001fb78e = 0x0;
    *(uint8_t*)0x7fff001fb78d = 0x0;
    *(uint8_t*)0x7fff001fb78c = 0x0;
    *(uint8_t*)0x7fff001fb78b = 0x0;
    *(uint8_t*)0x7fff001fb78a = 0x0;
    *(uint8_t*)0x7fff001fb789 = 0x0;
    *(uint64_t*)0x7fff001fb788 = v54652;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb787 = 0x81;
    *(uint8_t*)0x7fff001fb786 = 0xaf;
    *(uint8_t*)0x7fff001fb785 = 0x6d;
    *(uint8_t*)0x7fff001fb784 = 0xbf;
    *(uint8_t*)0x7fff001fb783 = 0x49;
    *(uint8_t*)0x7fff001fb782 = 0x21;
    *(uint8_t*)0x7fff001fb781 = 0x46;
    *(uint64_t*)0x7fff001fb780 = v54712;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb75f = 0x0;
    *(uint8_t*)0x7fff001fb75e = 0x0;
    *(uint8_t*)0x7fff001fb75d = 0x0;
    *(uint8_t*)0x7fff001fb75c = 0x1;
    *(uint8_t*)0x7fff001fb75b = 0x80;
    *(uint8_t*)0x7fff001fb75a = 0x3;
    *(uint8_t*)0x7fff001fb759 = 0x2c;
    *(uint64_t*)0x7fff001fb758 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb757 = 0x0;
    *(uint8_t*)0x7fff001fb756 = 0x0;
    *(uint8_t*)0x7fff001fb755 = 0x0;
    *(uint8_t*)0x7fff001fb754 = 0x1;
    *(uint8_t*)0x7fff001fb753 = 0x80;
    *(uint8_t*)0x7fff001fb752 = 0x3;
    *(uint8_t*)0x7fff001fb751 = 0x2b;
    *(uint64_t*)0x7fff001fb750 = v55010;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb74f = 0x0;
    *(uint8_t*)0x7fff001fb74e = 0x0;
    *(uint8_t*)0x7fff001fb74d = 0x0;
    *(uint8_t*)0x7fff001fb74c = 0x0;
    *(uint8_t*)0x7fff001fb74b = 0x0;
    *(uint8_t*)0x7fff001fb74a = 0x0;
    *(uint8_t*)0x7fff001fb749 = 0x0;
    *(uint64_t*)0x7fff001fb748 = v54995;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb747 = t584;
    *(uint8_t*)0x7fff001fb746 = t585;
    *(uint8_t*)0x7fff001fb745 = t586;
    *(uint8_t*)0x7fff001fb744 = t587;
    *(uint8_t*)0x7fff001fb743 = t588;
    *(uint8_t*)0x7fff001fb742 = t589;
    *(uint8_t*)0x7fff001fb741 = t590;
    *(uint64_t*)0x7fff001fb740 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb73f = 0x0;
    *(uint8_t*)0x7fff001fb73e = 0x0;
    *(uint8_t*)0x7fff001fb73d = 0x0;
    *(uint8_t*)0x7fff001fb73c = 0x1;
    *(uint8_t*)0x7fff001fb73b = 0x80;
    *(uint8_t*)0x7fff001fb73a = 0x18;
    *(uint8_t*)0x7fff001fb739 = 0x5f;
    *(uint64_t*)0x7fff001fb738 = v55026;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb737 = 0x3d;
    *(uint8_t*)0x7fff001fb736 = 0xba;
    *(uint8_t*)0x7fff001fb735 = 0xe1;
    *(uint8_t*)0x7fff001fb734 = 0x58;
    *(uint8_t*)0x7fff001fb733 = 0x2e;
    *(uint8_t*)0x7fff001fb732 = 0x83;
    *(uint8_t*)0x7fff001fb731 = 0x6;
    *(uint64_t*)0x7fff001fb730 = v54874;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb72f = 0x0;
    *(uint8_t*)0x7fff001fb72e = 0x0;
    *(uint8_t*)0x7fff001fb72d = 0x0;
    *(uint8_t*)0x7fff001fb72c = 0x0;
    *(uint8_t*)0x7fff001fb72b = 0x0;
    *(uint8_t*)0x7fff001fb72a = 0x0;
    *(uint8_t*)0x7fff001fb729 = 0x0;
    *(uint64_t*)0x7fff001fb728 = v54920;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb727 = 0x81;
    *(uint8_t*)0x7fff001fb726 = 0xaf;
    *(uint8_t*)0x7fff001fb725 = 0x6d;
    *(uint8_t*)0x7fff001fb724 = 0xbf;
    *(uint8_t*)0x7fff001fb723 = 0x49;
    *(uint8_t*)0x7fff001fb722 = 0x21;
    *(uint8_t*)0x7fff001fb721 = 0x46;
    *(uint64_t*)0x7fff001fb720 = v54980;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb6ff = 0x0;
    *(uint8_t*)0x7fff001fb6fe = 0x0;
    *(uint8_t*)0x7fff001fb6fd = 0x0;
    *(uint8_t*)0x7fff001fb6fc = 0x1;
    *(uint8_t*)0x7fff001fb6fb = 0x80;
    *(uint8_t*)0x7fff001fb6fa = 0x3;
    *(uint8_t*)0x7fff001fb6f9 = 0x2c;
    *(uint64_t*)0x7fff001fb6f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb6f7 = 0x0;
    *(uint8_t*)0x7fff001fb6f6 = 0x0;
    *(uint8_t*)0x7fff001fb6f5 = 0x0;
    *(uint8_t*)0x7fff001fb6f4 = 0x1;
    *(uint8_t*)0x7fff001fb6f3 = 0x80;
    *(uint8_t*)0x7fff001fb6f2 = 0x3;
    *(uint8_t*)0x7fff001fb6f1 = 0x2b;
    *(uint64_t*)0x7fff001fb6f0 = v55278;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb6ef = 0x0;
    *(uint8_t*)0x7fff001fb6ee = 0x0;
    *(uint8_t*)0x7fff001fb6ed = 0x0;
    *(uint8_t*)0x7fff001fb6ec = 0x0;
    *(uint8_t*)0x7fff001fb6eb = 0x0;
    *(uint8_t*)0x7fff001fb6ea = 0x0;
    *(uint8_t*)0x7fff001fb6e9 = 0x0;
    *(uint64_t*)0x7fff001fb6e8 = v55263;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb6e7 = t584;
    *(uint8_t*)0x7fff001fb6e6 = t585;
    *(uint8_t*)0x7fff001fb6e5 = t586;
    *(uint8_t*)0x7fff001fb6e4 = t587;
    *(uint8_t*)0x7fff001fb6e3 = t588;
    *(uint8_t*)0x7fff001fb6e2 = t589;
    *(uint8_t*)0x7fff001fb6e1 = t590;
    *(uint64_t*)0x7fff001fb6e0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb6df = 0x0;
    *(uint8_t*)0x7fff001fb6de = 0x0;
    *(uint8_t*)0x7fff001fb6dd = 0x0;
    *(uint8_t*)0x7fff001fb6dc = 0x1;
    *(uint8_t*)0x7fff001fb6db = 0x80;
    *(uint8_t*)0x7fff001fb6da = 0x18;
    *(uint8_t*)0x7fff001fb6d9 = 0x5f;
    *(uint64_t*)0x7fff001fb6d8 = v55294;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb6d7 = 0x3d;
    *(uint8_t*)0x7fff001fb6d6 = 0xba;
    *(uint8_t*)0x7fff001fb6d5 = 0xe1;
    *(uint8_t*)0x7fff001fb6d4 = 0x58;
    *(uint8_t*)0x7fff001fb6d3 = 0x2e;
    *(uint8_t*)0x7fff001fb6d2 = 0x83;
    *(uint8_t*)0x7fff001fb6d1 = 0x6;
    *(uint64_t*)0x7fff001fb6d0 = v55142;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb6cf = 0x0;
    *(uint8_t*)0x7fff001fb6ce = 0x0;
    *(uint8_t*)0x7fff001fb6cd = 0x0;
    *(uint8_t*)0x7fff001fb6cc = 0x0;
    *(uint8_t*)0x7fff001fb6cb = 0x0;
    *(uint8_t*)0x7fff001fb6ca = 0x0;
    *(uint8_t*)0x7fff001fb6c9 = 0x0;
    *(uint64_t*)0x7fff001fb6c8 = v55188;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb6c7 = 0x81;
    *(uint8_t*)0x7fff001fb6c6 = 0xaf;
    *(uint8_t*)0x7fff001fb6c5 = 0x6d;
    *(uint8_t*)0x7fff001fb6c4 = 0xbf;
    *(uint8_t*)0x7fff001fb6c3 = 0x49;
    *(uint8_t*)0x7fff001fb6c2 = 0x21;
    *(uint8_t*)0x7fff001fb6c1 = 0x46;
    *(uint64_t*)0x7fff001fb6c0 = v55248;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb69f = 0x0;
    *(uint8_t*)0x7fff001fb69e = 0x0;
    *(uint8_t*)0x7fff001fb69d = 0x0;
    *(uint8_t*)0x7fff001fb69c = 0x1;
    *(uint8_t*)0x7fff001fb69b = 0x80;
    *(uint8_t*)0x7fff001fb69a = 0x3;
    *(uint8_t*)0x7fff001fb699 = 0x2c;
    *(uint64_t*)0x7fff001fb698 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb697 = 0x0;
    *(uint8_t*)0x7fff001fb696 = 0x0;
    *(uint8_t*)0x7fff001fb695 = 0x0;
    *(uint8_t*)0x7fff001fb694 = 0x1;
    *(uint8_t*)0x7fff001fb693 = 0x80;
    *(uint8_t*)0x7fff001fb692 = 0x3;
    *(uint8_t*)0x7fff001fb691 = 0x2b;
    *(uint64_t*)0x7fff001fb690 = v55546;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb68f = 0x0;
    *(uint8_t*)0x7fff001fb68e = 0x0;
    *(uint8_t*)0x7fff001fb68d = 0x0;
    *(uint8_t*)0x7fff001fb68c = 0x0;
    *(uint8_t*)0x7fff001fb68b = 0x0;
    *(uint8_t*)0x7fff001fb68a = 0x0;
    *(uint8_t*)0x7fff001fb689 = 0x0;
    *(uint64_t*)0x7fff001fb688 = v55531;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb687 = t584;
    *(uint8_t*)0x7fff001fb686 = t585;
    *(uint8_t*)0x7fff001fb685 = t586;
    *(uint8_t*)0x7fff001fb684 = t587;
    *(uint8_t*)0x7fff001fb683 = t588;
    *(uint8_t*)0x7fff001fb682 = t589;
    *(uint8_t*)0x7fff001fb681 = t590;
    *(uint64_t*)0x7fff001fb680 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb67f = 0x0;
    *(uint8_t*)0x7fff001fb67e = 0x0;
    *(uint8_t*)0x7fff001fb67d = 0x0;
    *(uint8_t*)0x7fff001fb67c = 0x1;
    *(uint8_t*)0x7fff001fb67b = 0x80;
    *(uint8_t*)0x7fff001fb67a = 0x18;
    *(uint8_t*)0x7fff001fb679 = 0x5f;
    *(uint64_t*)0x7fff001fb678 = v55562;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb677 = 0x3d;
    *(uint8_t*)0x7fff001fb676 = 0xba;
    *(uint8_t*)0x7fff001fb675 = 0xe1;
    *(uint8_t*)0x7fff001fb674 = 0x58;
    *(uint8_t*)0x7fff001fb673 = 0x2e;
    *(uint8_t*)0x7fff001fb672 = 0x83;
    *(uint8_t*)0x7fff001fb671 = 0x6;
    *(uint64_t*)0x7fff001fb670 = v55410;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb66f = 0x0;
    *(uint8_t*)0x7fff001fb66e = 0x0;
    *(uint8_t*)0x7fff001fb66d = 0x0;
    *(uint8_t*)0x7fff001fb66c = 0x0;
    *(uint8_t*)0x7fff001fb66b = 0x0;
    *(uint8_t*)0x7fff001fb66a = 0x0;
    *(uint8_t*)0x7fff001fb669 = 0x0;
    *(uint64_t*)0x7fff001fb668 = v55456;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb667 = 0x81;
    *(uint8_t*)0x7fff001fb666 = 0xaf;
    *(uint8_t*)0x7fff001fb665 = 0x6d;
    *(uint8_t*)0x7fff001fb664 = 0xbf;
    *(uint8_t*)0x7fff001fb663 = 0x49;
    *(uint8_t*)0x7fff001fb662 = 0x21;
    *(uint8_t*)0x7fff001fb661 = 0x46;
    *(uint64_t*)0x7fff001fb660 = v55516;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb63f = 0x0;
    *(uint8_t*)0x7fff001fb63e = 0x0;
    *(uint8_t*)0x7fff001fb63d = 0x0;
    *(uint8_t*)0x7fff001fb63c = 0x1;
    *(uint8_t*)0x7fff001fb63b = 0x80;
    *(uint8_t*)0x7fff001fb63a = 0x3;
    *(uint8_t*)0x7fff001fb639 = 0x2c;
    *(uint64_t*)0x7fff001fb638 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb637 = 0x0;
    *(uint8_t*)0x7fff001fb636 = 0x0;
    *(uint8_t*)0x7fff001fb635 = 0x0;
    *(uint8_t*)0x7fff001fb634 = 0x1;
    *(uint8_t*)0x7fff001fb633 = 0x80;
    *(uint8_t*)0x7fff001fb632 = 0x3;
    *(uint8_t*)0x7fff001fb631 = 0x2b;
    *(uint64_t*)0x7fff001fb630 = v55814;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb62f = 0x0;
    *(uint8_t*)0x7fff001fb62e = 0x0;
    *(uint8_t*)0x7fff001fb62d = 0x0;
    *(uint8_t*)0x7fff001fb62c = 0x0;
    *(uint8_t*)0x7fff001fb62b = 0x0;
    *(uint8_t*)0x7fff001fb62a = 0x0;
    *(uint8_t*)0x7fff001fb629 = 0x0;
    *(uint64_t*)0x7fff001fb628 = v55799;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb627 = t584;
    *(uint8_t*)0x7fff001fb626 = t585;
    *(uint8_t*)0x7fff001fb625 = t586;
    *(uint8_t*)0x7fff001fb624 = t587;
    *(uint8_t*)0x7fff001fb623 = t588;
    *(uint8_t*)0x7fff001fb622 = t589;
    *(uint8_t*)0x7fff001fb621 = t590;
    *(uint64_t*)0x7fff001fb620 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb61f = 0x0;
    *(uint8_t*)0x7fff001fb61e = 0x0;
    *(uint8_t*)0x7fff001fb61d = 0x0;
    *(uint8_t*)0x7fff001fb61c = 0x1;
    *(uint8_t*)0x7fff001fb61b = 0x80;
    *(uint8_t*)0x7fff001fb61a = 0x18;
    *(uint8_t*)0x7fff001fb619 = 0x5f;
    *(uint64_t*)0x7fff001fb618 = v55830;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb617 = 0x3d;
    *(uint8_t*)0x7fff001fb616 = 0xba;
    *(uint8_t*)0x7fff001fb615 = 0xe1;
    *(uint8_t*)0x7fff001fb614 = 0x58;
    *(uint8_t*)0x7fff001fb613 = 0x2e;
    *(uint8_t*)0x7fff001fb612 = 0x83;
    *(uint8_t*)0x7fff001fb611 = 0x6;
    *(uint64_t*)0x7fff001fb610 = v55678;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb60f = 0x0;
    *(uint8_t*)0x7fff001fb60e = 0x0;
    *(uint8_t*)0x7fff001fb60d = 0x0;
    *(uint8_t*)0x7fff001fb60c = 0x0;
    *(uint8_t*)0x7fff001fb60b = 0x0;
    *(uint8_t*)0x7fff001fb60a = 0x0;
    *(uint8_t*)0x7fff001fb609 = 0x0;
    *(uint64_t*)0x7fff001fb608 = v55724;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb607 = 0x81;
    *(uint8_t*)0x7fff001fb606 = 0xaf;
    *(uint8_t*)0x7fff001fb605 = 0x6d;
    *(uint8_t*)0x7fff001fb604 = 0xbf;
    *(uint8_t*)0x7fff001fb603 = 0x49;
    *(uint8_t*)0x7fff001fb602 = 0x21;
    *(uint8_t*)0x7fff001fb601 = 0x46;
    *(uint64_t*)0x7fff001fb600 = v55784;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb5df = 0x0;
    *(uint8_t*)0x7fff001fb5de = 0x0;
    *(uint8_t*)0x7fff001fb5dd = 0x0;
    *(uint8_t*)0x7fff001fb5dc = 0x1;
    *(uint8_t*)0x7fff001fb5db = 0x80;
    *(uint8_t*)0x7fff001fb5da = 0x3;
    *(uint8_t*)0x7fff001fb5d9 = 0x2c;
    *(uint64_t*)0x7fff001fb5d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb5d7 = 0x0;
    *(uint8_t*)0x7fff001fb5d6 = 0x0;
    *(uint8_t*)0x7fff001fb5d5 = 0x0;
    *(uint8_t*)0x7fff001fb5d4 = 0x1;
    *(uint8_t*)0x7fff001fb5d3 = 0x80;
    *(uint8_t*)0x7fff001fb5d2 = 0x3;
    *(uint8_t*)0x7fff001fb5d1 = 0x2b;
    *(uint64_t*)0x7fff001fb5d0 = v56082;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb5cf = 0x0;
    *(uint8_t*)0x7fff001fb5ce = 0x0;
    *(uint8_t*)0x7fff001fb5cd = 0x0;
    *(uint8_t*)0x7fff001fb5cc = 0x0;
    *(uint8_t*)0x7fff001fb5cb = 0x0;
    *(uint8_t*)0x7fff001fb5ca = 0x0;
    *(uint8_t*)0x7fff001fb5c9 = 0x0;
    *(uint64_t*)0x7fff001fb5c8 = v56067;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb5c7 = t584;
    *(uint8_t*)0x7fff001fb5c6 = t585;
    *(uint8_t*)0x7fff001fb5c5 = t586;
    *(uint8_t*)0x7fff001fb5c4 = t587;
    *(uint8_t*)0x7fff001fb5c3 = t588;
    *(uint8_t*)0x7fff001fb5c2 = t589;
    *(uint8_t*)0x7fff001fb5c1 = t590;
    *(uint64_t*)0x7fff001fb5c0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb5bf = 0x0;
    *(uint8_t*)0x7fff001fb5be = 0x0;
    *(uint8_t*)0x7fff001fb5bd = 0x0;
    *(uint8_t*)0x7fff001fb5bc = 0x1;
    *(uint8_t*)0x7fff001fb5bb = 0x80;
    *(uint8_t*)0x7fff001fb5ba = 0x18;
    *(uint8_t*)0x7fff001fb5b9 = 0x5f;
    *(uint64_t*)0x7fff001fb5b8 = v56098;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb5b7 = 0x3d;
    *(uint8_t*)0x7fff001fb5b6 = 0xba;
    *(uint8_t*)0x7fff001fb5b5 = 0xe1;
    *(uint8_t*)0x7fff001fb5b4 = 0x58;
    *(uint8_t*)0x7fff001fb5b3 = 0x2e;
    *(uint8_t*)0x7fff001fb5b2 = 0x83;
    *(uint8_t*)0x7fff001fb5b1 = 0x6;
    *(uint64_t*)0x7fff001fb5b0 = v55946;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb5af = 0x0;
    *(uint8_t*)0x7fff001fb5ae = 0x0;
    *(uint8_t*)0x7fff001fb5ad = 0x0;
    *(uint8_t*)0x7fff001fb5ac = 0x0;
    *(uint8_t*)0x7fff001fb5ab = 0x0;
    *(uint8_t*)0x7fff001fb5aa = 0x0;
    *(uint8_t*)0x7fff001fb5a9 = 0x0;
    *(uint64_t*)0x7fff001fb5a8 = v55992;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb5a7 = 0x81;
    *(uint8_t*)0x7fff001fb5a6 = 0xaf;
    *(uint8_t*)0x7fff001fb5a5 = 0x6d;
    *(uint8_t*)0x7fff001fb5a4 = 0xbf;
    *(uint8_t*)0x7fff001fb5a3 = 0x49;
    *(uint8_t*)0x7fff001fb5a2 = 0x21;
    *(uint8_t*)0x7fff001fb5a1 = 0x46;
    *(uint64_t*)0x7fff001fb5a0 = v56052;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb57f = 0x0;
    *(uint8_t*)0x7fff001fb57e = 0x0;
    *(uint8_t*)0x7fff001fb57d = 0x0;
    *(uint8_t*)0x7fff001fb57c = 0x1;
    *(uint8_t*)0x7fff001fb57b = 0x80;
    *(uint8_t*)0x7fff001fb57a = 0x3;
    *(uint8_t*)0x7fff001fb579 = 0x2c;
    *(uint64_t*)0x7fff001fb578 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb577 = 0x0;
    *(uint8_t*)0x7fff001fb576 = 0x0;
    *(uint8_t*)0x7fff001fb575 = 0x0;
    *(uint8_t*)0x7fff001fb574 = 0x1;
    *(uint8_t*)0x7fff001fb573 = 0x80;
    *(uint8_t*)0x7fff001fb572 = 0x3;
    *(uint8_t*)0x7fff001fb571 = 0x2b;
    *(uint64_t*)0x7fff001fb570 = v56350;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb56f = 0x0;
    *(uint8_t*)0x7fff001fb56e = 0x0;
    *(uint8_t*)0x7fff001fb56d = 0x0;
    *(uint8_t*)0x7fff001fb56c = 0x0;
    *(uint8_t*)0x7fff001fb56b = 0x0;
    *(uint8_t*)0x7fff001fb56a = 0x0;
    *(uint8_t*)0x7fff001fb569 = 0x0;
    *(uint64_t*)0x7fff001fb568 = v56335;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb567 = t584;
    *(uint8_t*)0x7fff001fb566 = t585;
    *(uint8_t*)0x7fff001fb565 = t586;
    *(uint8_t*)0x7fff001fb564 = t587;
    *(uint8_t*)0x7fff001fb563 = t588;
    *(uint8_t*)0x7fff001fb562 = t589;
    *(uint8_t*)0x7fff001fb561 = t590;
    *(uint64_t*)0x7fff001fb560 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb55f = 0x0;
    *(uint8_t*)0x7fff001fb55e = 0x0;
    *(uint8_t*)0x7fff001fb55d = 0x0;
    *(uint8_t*)0x7fff001fb55c = 0x1;
    *(uint8_t*)0x7fff001fb55b = 0x80;
    *(uint8_t*)0x7fff001fb55a = 0x18;
    *(uint8_t*)0x7fff001fb559 = 0x5f;
    *(uint64_t*)0x7fff001fb558 = v56366;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb557 = 0x3d;
    *(uint8_t*)0x7fff001fb556 = 0xba;
    *(uint8_t*)0x7fff001fb555 = 0xe1;
    *(uint8_t*)0x7fff001fb554 = 0x58;
    *(uint8_t*)0x7fff001fb553 = 0x2e;
    *(uint8_t*)0x7fff001fb552 = 0x83;
    *(uint8_t*)0x7fff001fb551 = 0x6;
    *(uint64_t*)0x7fff001fb550 = v56214;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb54f = 0x0;
    *(uint8_t*)0x7fff001fb54e = 0x0;
    *(uint8_t*)0x7fff001fb54d = 0x0;
    *(uint8_t*)0x7fff001fb54c = 0x0;
    *(uint8_t*)0x7fff001fb54b = 0x0;
    *(uint8_t*)0x7fff001fb54a = 0x0;
    *(uint8_t*)0x7fff001fb549 = 0x0;
    *(uint64_t*)0x7fff001fb548 = v56260;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb547 = 0x81;
    *(uint8_t*)0x7fff001fb546 = 0xaf;
    *(uint8_t*)0x7fff001fb545 = 0x6d;
    *(uint8_t*)0x7fff001fb544 = 0xbf;
    *(uint8_t*)0x7fff001fb543 = 0x49;
    *(uint8_t*)0x7fff001fb542 = 0x21;
    *(uint8_t*)0x7fff001fb541 = 0x46;
    *(uint64_t*)0x7fff001fb540 = v56320;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb51f = 0x0;
    *(uint8_t*)0x7fff001fb51e = 0x0;
    *(uint8_t*)0x7fff001fb51d = 0x0;
    *(uint8_t*)0x7fff001fb51c = 0x1;
    *(uint8_t*)0x7fff001fb51b = 0x80;
    *(uint8_t*)0x7fff001fb51a = 0x3;
    *(uint8_t*)0x7fff001fb519 = 0x2c;
    *(uint64_t*)0x7fff001fb518 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb517 = 0x0;
    *(uint8_t*)0x7fff001fb516 = 0x0;
    *(uint8_t*)0x7fff001fb515 = 0x0;
    *(uint8_t*)0x7fff001fb514 = 0x1;
    *(uint8_t*)0x7fff001fb513 = 0x80;
    *(uint8_t*)0x7fff001fb512 = 0x3;
    *(uint8_t*)0x7fff001fb511 = 0x2b;
    *(uint64_t*)0x7fff001fb510 = v56618;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb50f = 0x0;
    *(uint8_t*)0x7fff001fb50e = 0x0;
    *(uint8_t*)0x7fff001fb50d = 0x0;
    *(uint8_t*)0x7fff001fb50c = 0x0;
    *(uint8_t*)0x7fff001fb50b = 0x0;
    *(uint8_t*)0x7fff001fb50a = 0x0;
    *(uint8_t*)0x7fff001fb509 = 0x0;
    *(uint64_t*)0x7fff001fb508 = v56603;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb507 = t584;
    *(uint8_t*)0x7fff001fb506 = t585;
    *(uint8_t*)0x7fff001fb505 = t586;
    *(uint8_t*)0x7fff001fb504 = t587;
    *(uint8_t*)0x7fff001fb503 = t588;
    *(uint8_t*)0x7fff001fb502 = t589;
    *(uint8_t*)0x7fff001fb501 = t590;
    *(uint64_t*)0x7fff001fb500 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb4ff = 0x0;
    *(uint8_t*)0x7fff001fb4fe = 0x0;
    *(uint8_t*)0x7fff001fb4fd = 0x0;
    *(uint8_t*)0x7fff001fb4fc = 0x1;
    *(uint8_t*)0x7fff001fb4fb = 0x80;
    *(uint8_t*)0x7fff001fb4fa = 0x18;
    *(uint8_t*)0x7fff001fb4f9 = 0x5f;
    *(uint64_t*)0x7fff001fb4f8 = v56634;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb4f7 = 0x3d;
    *(uint8_t*)0x7fff001fb4f6 = 0xba;
    *(uint8_t*)0x7fff001fb4f5 = 0xe1;
    *(uint8_t*)0x7fff001fb4f4 = 0x58;
    *(uint8_t*)0x7fff001fb4f3 = 0x2e;
    *(uint8_t*)0x7fff001fb4f2 = 0x83;
    *(uint8_t*)0x7fff001fb4f1 = 0x6;
    *(uint64_t*)0x7fff001fb4f0 = v56482;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb4ef = 0x0;
    *(uint8_t*)0x7fff001fb4ee = 0x0;
    *(uint8_t*)0x7fff001fb4ed = 0x0;
    *(uint8_t*)0x7fff001fb4ec = 0x0;
    *(uint8_t*)0x7fff001fb4eb = 0x0;
    *(uint8_t*)0x7fff001fb4ea = 0x0;
    *(uint8_t*)0x7fff001fb4e9 = 0x0;
    *(uint64_t*)0x7fff001fb4e8 = v56528;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb4e7 = 0x81;
    *(uint8_t*)0x7fff001fb4e6 = 0xaf;
    *(uint8_t*)0x7fff001fb4e5 = 0x6d;
    *(uint8_t*)0x7fff001fb4e4 = 0xbf;
    *(uint8_t*)0x7fff001fb4e3 = 0x49;
    *(uint8_t*)0x7fff001fb4e2 = 0x21;
    *(uint8_t*)0x7fff001fb4e1 = 0x46;
    *(uint64_t*)0x7fff001fb4e0 = v56588;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb4bf = 0x0;
    *(uint8_t*)0x7fff001fb4be = 0x0;
    *(uint8_t*)0x7fff001fb4bd = 0x0;
    *(uint8_t*)0x7fff001fb4bc = 0x1;
    *(uint8_t*)0x7fff001fb4bb = 0x80;
    *(uint8_t*)0x7fff001fb4ba = 0x3;
    *(uint8_t*)0x7fff001fb4b9 = 0x2c;
    *(uint64_t*)0x7fff001fb4b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb4b7 = 0x0;
    *(uint8_t*)0x7fff001fb4b6 = 0x0;
    *(uint8_t*)0x7fff001fb4b5 = 0x0;
    *(uint8_t*)0x7fff001fb4b4 = 0x1;
    *(uint8_t*)0x7fff001fb4b3 = 0x80;
    *(uint8_t*)0x7fff001fb4b2 = 0x3;
    *(uint8_t*)0x7fff001fb4b1 = 0x2b;
    *(uint64_t*)0x7fff001fb4b0 = v56886;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb4af = 0x0;
    *(uint8_t*)0x7fff001fb4ae = 0x0;
    *(uint8_t*)0x7fff001fb4ad = 0x0;
    *(uint8_t*)0x7fff001fb4ac = 0x0;
    *(uint8_t*)0x7fff001fb4ab = 0x0;
    *(uint8_t*)0x7fff001fb4aa = 0x0;
    *(uint8_t*)0x7fff001fb4a9 = 0x0;
    *(uint64_t*)0x7fff001fb4a8 = v56871;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb4a7 = t584;
    *(uint8_t*)0x7fff001fb4a6 = t585;
    *(uint8_t*)0x7fff001fb4a5 = t586;
    *(uint8_t*)0x7fff001fb4a4 = t587;
    *(uint8_t*)0x7fff001fb4a3 = t588;
    *(uint8_t*)0x7fff001fb4a2 = t589;
    *(uint8_t*)0x7fff001fb4a1 = t590;
    *(uint64_t*)0x7fff001fb4a0 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb49f = 0x0;
    *(uint8_t*)0x7fff001fb49e = 0x0;
    *(uint8_t*)0x7fff001fb49d = 0x0;
    *(uint8_t*)0x7fff001fb49c = 0x1;
    *(uint8_t*)0x7fff001fb49b = 0x80;
    *(uint8_t*)0x7fff001fb49a = 0x18;
    *(uint8_t*)0x7fff001fb499 = 0x5f;
    *(uint64_t*)0x7fff001fb498 = v56902;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb497 = 0x3d;
    *(uint8_t*)0x7fff001fb496 = 0xba;
    *(uint8_t*)0x7fff001fb495 = 0xe1;
    *(uint8_t*)0x7fff001fb494 = 0x58;
    *(uint8_t*)0x7fff001fb493 = 0x2e;
    *(uint8_t*)0x7fff001fb492 = 0x83;
    *(uint8_t*)0x7fff001fb491 = 0x6;
    *(uint64_t*)0x7fff001fb490 = v56750;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb48f = 0x0;
    *(uint8_t*)0x7fff001fb48e = 0x0;
    *(uint8_t*)0x7fff001fb48d = 0x0;
    *(uint8_t*)0x7fff001fb48c = 0x0;
    *(uint8_t*)0x7fff001fb48b = 0x0;
    *(uint8_t*)0x7fff001fb48a = 0x0;
    *(uint8_t*)0x7fff001fb489 = 0x0;
    *(uint64_t*)0x7fff001fb488 = v56796;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb487 = 0x81;
    *(uint8_t*)0x7fff001fb486 = 0xaf;
    *(uint8_t*)0x7fff001fb485 = 0x6d;
    *(uint8_t*)0x7fff001fb484 = 0xbf;
    *(uint8_t*)0x7fff001fb483 = 0x49;
    *(uint8_t*)0x7fff001fb482 = 0x21;
    *(uint8_t*)0x7fff001fb481 = 0x46;
    *(uint64_t*)0x7fff001fb480 = v56856;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb45f = 0x0;
    *(uint8_t*)0x7fff001fb45e = 0x0;
    *(uint8_t*)0x7fff001fb45d = 0x0;
    *(uint8_t*)0x7fff001fb45c = 0x1;
    *(uint8_t*)0x7fff001fb45b = 0x80;
    *(uint8_t*)0x7fff001fb45a = 0x3;
    *(uint8_t*)0x7fff001fb459 = 0x2c;
    *(uint64_t*)0x7fff001fb458 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb457 = 0x0;
    *(uint8_t*)0x7fff001fb456 = 0x0;
    *(uint8_t*)0x7fff001fb455 = 0x0;
    *(uint8_t*)0x7fff001fb454 = 0x1;
    *(uint8_t*)0x7fff001fb453 = 0x80;
    *(uint8_t*)0x7fff001fb452 = 0x3;
    *(uint8_t*)0x7fff001fb451 = 0x2b;
    *(uint64_t*)0x7fff001fb450 = v57154;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb44f = 0x0;
    *(uint8_t*)0x7fff001fb44e = 0x0;
    *(uint8_t*)0x7fff001fb44d = 0x0;
    *(uint8_t*)0x7fff001fb44c = 0x0;
    *(uint8_t*)0x7fff001fb44b = 0x0;
    *(uint8_t*)0x7fff001fb44a = 0x0;
    *(uint8_t*)0x7fff001fb449 = 0x0;
    *(uint64_t*)0x7fff001fb448 = v57139;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb447 = t584;
    *(uint8_t*)0x7fff001fb446 = t585;
    *(uint8_t*)0x7fff001fb445 = t586;
    *(uint8_t*)0x7fff001fb444 = t587;
    *(uint8_t*)0x7fff001fb443 = t588;
    *(uint8_t*)0x7fff001fb442 = t589;
    *(uint8_t*)0x7fff001fb441 = t590;
    *(uint64_t*)0x7fff001fb440 = v14550;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb43f = 0x0;
    *(uint8_t*)0x7fff001fb43e = 0x0;
    *(uint8_t*)0x7fff001fb43d = 0x0;
    *(uint8_t*)0x7fff001fb43c = 0x1;
    *(uint8_t*)0x7fff001fb43b = 0x80;
    *(uint8_t*)0x7fff001fb43a = 0x18;
    *(uint8_t*)0x7fff001fb439 = 0x5f;
    *(uint64_t*)0x7fff001fb438 = v57170;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb437 = 0x3d;
    *(uint8_t*)0x7fff001fb436 = 0xba;
    *(uint8_t*)0x7fff001fb435 = 0xe1;
    *(uint8_t*)0x7fff001fb434 = 0x58;
    *(uint8_t*)0x7fff001fb433 = 0x2e;
    *(uint8_t*)0x7fff001fb432 = 0x83;
    *(uint8_t*)0x7fff001fb431 = 0x6;
    *(uint64_t*)0x7fff001fb430 = v57018;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb42f = 0x0;
    *(uint8_t*)0x7fff001fb42e = 0x0;
    *(uint8_t*)0x7fff001fb42d = 0x0;
    *(uint8_t*)0x7fff001fb42c = 0x0;
    *(uint8_t*)0x7fff001fb42b = 0x0;
    *(uint8_t*)0x7fff001fb42a = 0x0;
    *(uint8_t*)0x7fff001fb429 = 0x0;
    *(uint64_t*)0x7fff001fb428 = v57064;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb427 = 0x81;
    *(uint8_t*)0x7fff001fb426 = 0xaf;
    *(uint8_t*)0x7fff001fb425 = 0x6d;
    *(uint8_t*)0x7fff001fb424 = 0xbf;
    *(uint8_t*)0x7fff001fb423 = 0x49;
    *(uint8_t*)0x7fff001fb422 = 0x21;
    *(uint8_t*)0x7fff001fb421 = 0x46;
    *(uint64_t*)0x7fff001fb420 = v57124;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb3ff = 0x0;
    *(uint8_t*)0x7fff001fb3fe = 0x0;
    *(uint8_t*)0x7fff001fb3fd = 0x0;
    *(uint8_t*)0x7fff001fb3fc = 0x1;
    *(uint8_t*)0x7fff001fb3fb = 0x80;
    *(uint8_t*)0x7fff001fb3fa = 0x3;
    *(uint8_t*)0x7fff001fb3f9 = 0x2c;
    *(uint64_t*)0x7fff001fb3f8 = 0x180032c74;
```
