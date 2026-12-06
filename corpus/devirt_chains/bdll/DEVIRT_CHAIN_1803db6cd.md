# Devirtualized pseudocode — chain bdll_1803db6cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803db6cd` |
| seed | `0x35aeb527f298578b` |
| insns_emulated | `4000` |
| expected_insns | `2080` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa61544d54b4a822` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1999 |
| raw mem_writes | 5453 |
| stmts after lifting | 7452 |
| constant-only writes before fold | 5892 |
| constant-only writes after fold  | 5892 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 5288 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x9986164ad711ae53
   rcx = 0x0
   rdx = 0xd4998fcb2093e921
   r12 = 0xa61544d54b49a14
   r13 = 0x94c83451bf64f448
   rsp = 0x7fff001fef88
   rip = 0xa61544d54b4a824
```

## CSE common sub-expressions

```
    t1 = (v3397 + v3389)
    t2 = (v3389 + v2049)
    t3 = (v4517 ^ v3534)
    t4 = (v5142 - v5144)
    t5 = (v5194 ^ v5196)
    t6 = (v5198 * v5196)
    t7 = (v5209 >> 0x3c)
    t8 = (v5235 >> 0x20)
    t9 = zext<?>(v5246)
   t10 = (v5239 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t11 = (v5249 ^ v5205)
   t12 = (v5256 * v5196)
   t13 = (v5269 ^ v5267)
   t14 = (v5271 * v5267)
   t15 = (v5282 >> 0x3c)
   t16 = (v5291 >> 0x20)
   t17 = zext<?>(v5302)
   t18 = (v5295 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t19 = (v5305 ^ v5278)
   t20 = (v5312 * v5267)
   t21 = (v5319 ^ v5263)
   t22 = (v5330 + v5323)
   t23 = (v5342 ^ v5340)
   t24 = (v5344 * v5340)
   t25 = (v5355 >> 0x3c)
   t26 = (v5364 >> 0x20)
   t27 = zext<?>(v5375)
   t28 = (v5368 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t29 = (v5378 ^ v5351)
   t30 = (v5385 * v5340)
   t31 = (v5392 ^ v5263)
   t32 = (v5403 ^ v5396)
   t33 = (v5414 ^ v5412)
   t34 = (v5416 * v5412)
   t35 = (v5427 >> 0x3c)
   t36 = (v5436 >> 0x20)
   t37 = zext<?>(v5447)
   t38 = (v5440 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t39 = (v5450 ^ v5423)
   t40 = (v5457 * v5412)
   t41 = (v5464 ^ v5263)
   t42 = (v5475 ^ v5468)
   t43 = (v5477 | v5405)
   t44 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
   t45 = (v5502 ^ v5500)
   t46 = (v5504 * v5500)
   t47 = (v5515 >> 0x3c)
   t48 = (v5524 >> 0x20)
   t49 = zext<?>(v5535)
   t50 = (v5528 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
   t51 = (v5538 ^ v5511)
   t52 = (v5545 * v5500)
   t53 = (v5552 ^ v5263)
   t54 = concat(0x0, ((v5578 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5645)
   t56 = (v5332 * v5646)
   t57 = (v5830 - v5817)
   t58 = (v6070 - v6062)
   t59 = (v6080 + v6072)
   t60 = (v6092 ^ v6090)
   t61 = (v6094 * v6090)
   t62 = (v6105 >> 0x3c)
   t63 = (v6114 >> 0x3c)
   t64 = zext<?>(v6127)
   t65 = (v6120 >> (zext<64>(extract<7:0>(v6107)) & 0x3f))
   t66 = (v6130 ^ v6101)
   t67 = (v6151 * v6090)
   t68 = (v6164 ^ v6162)
   t69 = (v6166 * v6162)
   t70 = (v6177 >> 0x3c)
   t71 = (v6186 >> 0x3c)
   t72 = zext<?>(v6197)
   t73 = (v6190 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
   t74 = (v6200 ^ v6173)
   t75 = (v6207 * v6162)
   t76 = (v6158 ^ v6214)
   t77 = (v6225 ^ v6218)
   t78 = (v6236 ^ v6234)
   t79 = (v6238 * v6234)
   t80 = (v6249 >> 0x3c)
   t81 = (v6258 >> 0x3c)
   t82 = zext<?>(v6269)
   t83 = (v6262 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
   t84 = (v6272 ^ v6245)
   t85 = (v6279 * v6234)
   t86 = (v6286 ^ v6214)
   t87 = (v6297 ^ v6290)
   t88 = (v6299 | v6227)
   t89 = (v6315 ^ v6313)
   t90 = (v6317 * v6313)
   t91 = (v6328 >> 0x3c)
   t92 = (v6337 >> 0x3c)
   t93 = zext<?>(v6350)
   t94 = (v6343 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
   t95 = (v6353 ^ v6339)
   t96 = (v6360 * v6313)
   t97 = (v6367 ^ v6214)
   t98 = (v6378 ^ v6371)
   t99 = (v6400 - v6149)
  t100 = (v6380 | v6306)
  t101 = concat(0x0, ((v6450 == 0) ? 0x1 : 0x0))
  t102 = (v6565 - v6149)
  t103 = (v6583 + v6575)
  t104 = (v6849 - v6841)
  t105 = (v7037 - v6149)
  t106 = (v7076 + v7068)
  t107 = (v6841 + v3445)
  t108 = (v7102 + v7094)
  t109 = (v7177 - v7169)
  t110 = (v7187 + v7179)
  t111 = (v7207 + v7356)
  t112 = (v7393 * v7389)
  t113 = (v7421 + v7150)
  t114 = (v7446 + v7150)
  t115 = (v7150 - v7391)
  t116 = -(v7510)
  t117 = (v7530 + v7415)
  t118 = (v7595 - v7597)
  t119 = (v7607 + v7599)
  t120 = (v7619 + v7627)
  t121 = (v7641 - v7639)
  t122 = (v7651 + v7643)
  t123 = (v7667 * v7665)
  t124 = -(v7689)
  t125 = (v7665 + v7709)
  t126 = (v7717 + 0x1)
  t127 = (v7907 - v7882)
  t128 = (v7919 + v7911)
  t129 = (v7965 * v7882)
  t130 = (v8052 * v8054)
  t131 = (v8054 - v8060)
  t132 = (v8062 + v8070)
  t133 = (v8056 - v8080)
  t134 = (v8084 - v8060)
  t135 = (v8092 + v8070)
  t136 = (v8072 - v8080)
  t137 = (v8080 + v8060)
  t138 = (v8144 + v8136)
  t139 = (v8624 - v8589)
  t140 = (v8636 + v8628)
  t141 = (v8966 * v8968)
  t142 = (v8974 * v8968)
  t143 = (v8980 + v8976)
  t144 = (v9002 + v8994)
  t145 = (v9038 + v9028)
  t146 = (v9060 + v9052)
  t147 = (v8970 + v8622)
  t148 = (v9122 + v9114)
  t149 = (v9124 + v8289)
  t150 = (v9285 + v8037)
  t151 = (v9820 - v9422)
  t152 = (v9845 - v9422)
  t153 = (v9847 - v9841)
  t154 = (v9841 + v9422)
  t155 = (v9292 - v10165)
  t156 = (v10191 + v10172)
  t157 = (v10247 - v10230)
  t158 = (v11361 ^ v11357)
  t159 = (v11363 * v11357)
  t160 = (v11374 >> 0x3c)
  t161 = (v11383 >> 0xa)
  t162 = zext<?>(v11394)
  t163 = (v11387 >> (zext<64>(extract<7:0>(v11376)) & 0x3f))
  t164 = (v11397 ^ v11370)
  t165 = (v11404 * v11357)
  t166 = (v11417 ^ v11415)
  t167 = (v11421 * v11415)
  t168 = (v11432 >> 0x3c)
  t169 = (v11441 >> 0xa)
  t170 = zext<?>(v11452)
  t171 = (v11445 >> (zext<64>(extract<7:0>(v11434)) & 0x3f))
  t172 = (v11455 ^ v11428)
  t173 = (v11462 * v11415)
  t174 = (v11469 ^ v11411)
  t175 = concat(0x0, ((v11519 == 1) ? 0x1 : 0x0))
  t176 = (v11525 ^ v11523)
  t177 = (v11529 * v11523)
  t178 = (v11540 >> 0x3c)
  t179 = (v11549 >> 0xa)
  t180 = zext<?>(v11560)
  t181 = (v11553 >> (zext<64>(extract<7:0>(v11542)) & 0x3f))
  t182 = (v11563 ^ v11536)
  t183 = (v11577 * v11523)
  t184 = (v11584 ^ v11411)
  t185 = concat(0x0, ((v11610 == 1) ? 0x1 : 0x0))
  t186 = (v11616 ^ v11614)
  t187 = (v11618 * v11614)
  t188 = (v11629 >> 0x3c)
  t189 = (v11638 >> 0xa)
  t190 = zext<?>(v11649)
  t191 = (v11642 >> (zext<64>(extract<7:0>(v11631)) & 0x3f))
  t192 = (v11652 ^ v11625)
  t193 = (v11659 * v11614)
  t194 = (v11666 ^ v11411)
  t195 = (v11689 + v11687)
  t196 = concat(0x0, ((v11685 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v11701)
  t198 = (v11718 ^ v11716)
  t199 = (v11720 * v11716)
  t200 = (v11731 >> 0x3c)
  t201 = (v11740 >> 0xa)
  t202 = zext<?>(v11753)
  t203 = (v11746 >> (zext<64>(extract<7:0>(v11733)) & 0x3f))
  t204 = (v11756 ^ v11742)
  t205 = (v11763 * v11716)
  t206 = (v11770 ^ v11411)
  t207 = (v11792 - v11179)
  t208 = (v11826 + v11818)
  t209 = (v11179 + v9409)
  t210 = (v11868 + v11860)
  t211 = -(v11940)
  t212 = (v11950 + v11940)
  t213 = (v11962 - v11954)
  t214 = -(v11954)
  t215 = (v12611 - v12603)
  t216 = (v12625 - v12603)
  t217 = (v12715 - v12717)
  t218 = (v12719 - v12708)
  t219 = (v12737 + v12735)
  t220 = (v12761 + v12747)
  t221 = (v13048 - v13044)
  t222 = (v13068 - v13042)
  t223 = (v13086 + v13078)
  t224 = (v13016 + v13044)
  t225 = (v13120 + v13112)
  t226 = (v13153 + v13044)
  t227 = (v13246 + v11882)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2247)
  t285 = extract<55:48>(v2247)
  t286 = extract<47:40>(v2247)
  t287 = extract<39:32>(v2247)
  t288 = extract<31:24>(v2247)
  t289 = extract<23:16>(v2247)
  t290 = extract<15:8>(v2247)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v3399)
  t313 = extract<55:48>(v3399)
  t314 = extract<47:40>(v3399)
  t315 = extract<39:32>(v3399)
  t316 = extract<31:24>(v3399)
  t317 = extract<23:16>(v3399)
  t318 = extract<15:8>(v3399)
  t319 = extract<63:56>(v3418)
  t320 = extract<55:48>(v3418)
  t321 = extract<47:40>(v3418)
  t322 = extract<39:32>(v3418)
  t323 = extract<31:24>(v3418)
  t324 = extract<23:16>(v3418)
  t325 = extract<15:8>(v3418)
  t326 = extract<63:56>(v3469)
  t327 = extract<55:48>(v3469)
  t328 = extract<47:40>(v3469)
  t329 = extract<39:32>(v3469)
  t330 = extract<31:24>(v3469)
  t331 = extract<23:16>(v3469)
  t332 = extract<15:8>(v3469)
  t333 = extract<63:56>(v3495)
  t334 = extract<55:48>(v3495)
  t335 = extract<47:40>(v3495)
  t336 = extract<39:32>(v3495)
  t337 = extract<31:24>(v3495)
  t338 = extract<23:16>(v3495)
  t339 = extract<15:8>(v3495)
  t340 = extract<63:56>(v3508)
  t341 = extract<55:48>(v3508)
  t342 = extract<47:40>(v3508)
  t343 = extract<39:32>(v3508)
  t344 = extract<31:24>(v3508)
  t345 = extract<23:16>(v3508)
  t346 = extract<15:8>(v3508)
  t347 = extract<63:56>(v3521)
  t348 = extract<55:48>(v3521)
  t349 = extract<47:40>(v3521)
  t350 = extract<39:32>(v3521)
  t351 = extract<31:24>(v3521)
  t352 = extract<23:16>(v3521)
  t353 = extract<15:8>(v3521)
  t354 = extract<63:56>(v3534)
  t355 = extract<55:48>(v3534)
  t356 = extract<47:40>(v3534)
  t357 = extract<39:32>(v3534)
  t358 = extract<31:24>(v3534)
  t359 = extract<23:16>(v3534)
  t360 = extract<15:8>(v3534)
  t361 = extract<63:56>(v3549)
  t362 = extract<55:48>(v3549)
  t363 = extract<47:40>(v3549)
  t364 = extract<39:32>(v3549)
  t365 = extract<31:24>(v3549)
  t366 = extract<23:16>(v3549)
  t367 = extract<15:8>(v3549)
  t368 = extract<63:56>(v3562)
  t369 = extract<55:48>(v3562)
  t370 = extract<47:40>(v3562)
  t371 = extract<39:32>(v3562)
  t372 = extract<31:24>(v3562)
  t373 = extract<23:16>(v3562)
  t374 = extract<15:8>(v3562)
  t375 = extract<63:56>(v3575)
  t376 = extract<55:48>(v3575)
  t377 = extract<47:40>(v3575)
  t378 = extract<39:32>(v3575)
  t379 = extract<31:24>(v3575)
  t380 = extract<23:16>(v3575)
  t381 = extract<15:8>(v3575)
  t382 = extract<63:56>(v4519)
  t383 = extract<55:48>(v4519)
  t384 = extract<47:40>(v4519)
  t385 = extract<39:32>(v4519)
  t386 = extract<31:24>(v4519)
  t387 = extract<23:16>(v4519)
  t388 = extract<15:8>(v4519)
  t389 = extract<31:0>(v5211)
  t390 = extract<31:0>(v5284)
  t391 = extract<31:0>(v5357)
  t392 = extract<31:0>(v5429)
  t393 = extract<31:0>(v5517)
  t394 = (v5556 - v5563)
  t395 = (extract<31:0>(v5582) & extract<31:0>(v5498))
  t396 = extract<63:56>(v5646)
  t397 = extract<55:48>(v5646)
  t398 = extract<47:40>(v5646)
  t399 = extract<39:32>(v5646)
  t400 = extract<31:24>(v5645)
  t401 = extract<23:16>(v5645)
  t402 = extract<15:8>(v5645)
  t403 = extract<31:0>(v6107)
  t404 = extract<31:0>(v6179)
  t405 = extract<31:0>(v6251)
  t406 = extract<31:0>(v6330)
  t407 = extract<63:56>(v6149)
  t408 = extract<55:48>(v6149)
  t409 = extract<47:40>(v6149)
  t410 = extract<39:32>(v6149)
  t411 = extract<31:24>(v6149)
  t412 = extract<23:16>(v6149)
  t413 = extract<15:8>(v6149)
  t414 = extract<63:56>(v7129)
  t415 = extract<55:48>(v7129)
  t416 = extract<47:40>(v7129)
  t417 = extract<39:32>(v7129)
  t418 = extract<31:24>(v7129)
  t419 = extract<23:16>(v7129)
  t420 = extract<15:8>(v7129)
  t421 = extract<63:56>(v7360)
  t422 = extract<55:48>(v7360)
  t423 = extract<47:40>(v7360)
  t424 = extract<39:32>(v7360)
  t425 = extract<31:24>(v7360)
  t426 = extract<23:16>(v7360)
  t427 = extract<15:8>(v7360)
  t428 = extract<63:56>(v7425)
  t429 = extract<55:48>(v7425)
  t430 = extract<47:40>(v7425)
  t431 = extract<39:32>(v7425)
  t432 = extract<31:24>(v7425)
  t433 = extract<23:16>(v7425)
  t434 = extract<15:8>(v7425)
  t435 = extract<63:56>(v7463)
  t436 = extract<55:48>(v7463)
  t437 = extract<47:40>(v7463)
  t438 = extract<39:32>(v7463)
  t439 = extract<31:24>(v7463)
  t440 = extract<23:16>(v7463)
  t441 = extract<15:8>(v7463)
  t442 = extract<63:56>(v8289)
  t443 = extract<55:48>(v8289)
  t444 = extract<47:40>(v8289)
  t445 = extract<39:32>(v8289)
  t446 = extract<31:24>(v8289)
  t447 = extract<23:16>(v8289)
  t448 = extract<15:8>(v8289)
  t449 = extract<63:56>(v8302)
  t450 = extract<55:48>(v8302)
  t451 = extract<47:40>(v8302)
  t452 = extract<39:32>(v8302)
  t453 = extract<31:24>(v8302)
  t454 = extract<23:16>(v8302)
  t455 = extract<15:8>(v8302)
  t456 = extract<63:56>(v8315)
  t457 = extract<55:48>(v8315)
  t458 = extract<47:40>(v8315)
  t459 = extract<39:32>(v8315)
  t460 = extract<31:24>(v8315)
  t461 = extract<23:16>(v8315)
  t462 = extract<15:8>(v8315)
  t463 = extract<63:56>(v8328)
  t464 = extract<55:48>(v8328)
  t465 = extract<47:40>(v8328)
  t466 = extract<39:32>(v8328)
  t467 = extract<31:24>(v8328)
  t468 = extract<23:16>(v8328)
  t469 = extract<15:8>(v8328)
  t470 = extract<63:56>(v7587)
  t471 = extract<55:48>(v7587)
  t472 = extract<47:40>(v7587)
  t473 = extract<39:32>(v7587)
  t474 = extract<31:24>(v7587)
  t475 = extract<23:16>(v7587)
  t476 = extract<15:8>(v7587)
  t477 = extract<63:56>(v7631)
  t478 = extract<55:48>(v7631)
  t479 = extract<47:40>(v7631)
  t480 = extract<39:32>(v7631)
  t481 = extract<31:24>(v7631)
  t482 = extract<23:16>(v7631)
  t483 = extract<15:8>(v7631)
  t484 = extract<63:56>(v7775)
  t485 = extract<55:48>(v7775)
  t486 = extract<47:40>(v7775)
  t487 = extract<39:32>(v7775)
  t488 = extract<31:24>(v7775)
  t489 = extract<23:16>(v7775)
  t490 = extract<15:8>(v7775)
  t491 = extract<63:56>(v8037)
  t492 = extract<55:48>(v8037)
  t493 = extract<47:40>(v8037)
  t494 = extract<39:32>(v8037)
  t495 = extract<31:24>(v8037)
  t496 = extract<23:16>(v8037)
  t497 = extract<15:8>(v8037)
  t498 = extract<63:56>(v8158)
  t499 = extract<55:48>(v8158)
  t500 = extract<47:40>(v8158)
  t501 = extract<39:32>(v8158)
  t502 = extract<31:24>(v8158)
  t503 = extract<23:16>(v8158)
  t504 = extract<15:8>(v8158)
  t505 = extract<63:56>(v8680)
  t506 = extract<55:48>(v8680)
  t507 = extract<47:40>(v8680)
  t508 = extract<39:32>(v8680)
  t509 = extract<31:24>(v8680)
  t510 = extract<23:16>(v8680)
  t511 = extract<15:8>(v8680)
  t512 = extract<63:56>(v9150)
  t513 = extract<55:48>(v9150)
  t514 = extract<47:40>(v9150)
  t515 = extract<39:32>(v9150)
  t516 = extract<31:24>(v9150)
  t517 = extract<23:16>(v9150)
  t518 = extract<15:8>(v9150)
  t519 = extract<63:56>(v9409)
  t520 = extract<55:48>(v9409)
  t521 = extract<47:40>(v9409)
  t522 = extract<39:32>(v9409)
  t523 = extract<31:24>(v9409)
  t524 = extract<23:16>(v9409)
  t525 = extract<15:8>(v9409)
  t526 = extract<63:56>(v9424)
  t527 = extract<55:48>(v9424)
  t528 = extract<47:40>(v9424)
  t529 = extract<39:32>(v9424)
  t530 = extract<31:24>(v9424)
  t531 = extract<23:16>(v9424)
  t532 = extract<15:8>(v9424)
  t533 = extract<63:56>(v9450)
  t534 = extract<55:48>(v9450)
  t535 = extract<47:40>(v9450)
  t536 = extract<39:32>(v9450)
  t537 = extract<31:24>(v9450)
  t538 = extract<23:16>(v9450)
  t539 = extract<15:8>(v9450)
  t540 = extract<63:56>(v9463)
  t541 = extract<55:48>(v9463)
  t542 = extract<47:40>(v9463)
  t543 = extract<39:32>(v9463)
  t544 = extract<31:24>(v9463)
  t545 = extract<23:16>(v9463)
  t546 = extract<15:8>(v9463)
  t547 = extract<63:56>(v9476)
  t548 = extract<55:48>(v9476)
  t549 = extract<47:40>(v9476)
  t550 = extract<39:32>(v9476)
  t551 = extract<31:24>(v9476)
  t552 = extract<23:16>(v9476)
  t553 = extract<15:8>(v9476)
  t554 = extract<63:56>(v9489)
  t555 = extract<55:48>(v9489)
  t556 = extract<47:40>(v9489)
  t557 = extract<39:32>(v9489)
  t558 = extract<31:24>(v9489)
  t559 = extract<23:16>(v9489)
  t560 = extract<15:8>(v9489)
  t561 = extract<63:56>(v9528)
  t562 = extract<55:48>(v9528)
  t563 = extract<47:40>(v9528)
  t564 = extract<39:32>(v9528)
  t565 = extract<31:24>(v9528)
  t566 = extract<23:16>(v9528)
  t567 = extract<15:8>(v9528)
  t568 = extract<63:56>(v9422)
  t569 = extract<55:48>(v9422)
  t570 = extract<47:40>(v9422)
  t571 = extract<39:32>(v9422)
  t572 = extract<31:24>(v9422)
  t573 = extract<23:16>(v9422)
  t574 = extract<15:8>(v9422)
  t575 = extract<63:56>(v10230)
  t576 = extract<55:48>(v10230)
  t577 = extract<47:40>(v10230)
  t578 = extract<39:32>(v10230)
  t579 = extract<31:24>(v10230)
  t580 = extract<23:16>(v10230)
  t581 = extract<15:8>(v10230)
  t582 = extract<31:0>(v11376)
  t583 = extract<31:0>(v11434)
  t584 = (v11497 - v11504)
  t585 = extract<31:0>(v11542)
  t586 = (v11588 - v11595)
  t587 = extract<31:0>(v11631)
  t588 = (v11670 - v11677)
  t589 = (extract<31:0>(v11699) & extract<31:0>(v11612))
  t590 = extract<31:0>(v11733)
  t591 = extract<63:56>(v11774)
  t592 = extract<55:48>(v11774)
  t593 = extract<47:40>(v11774)
  t594 = extract<39:32>(v11774)
  t595 = extract<31:24>(v11774)
  t596 = extract<23:16>(v11774)
  t597 = extract<15:8>(v11774)
  t598 = extract<63:56>(v11882)
  t599 = extract<55:48>(v11882)
  t600 = extract<47:40>(v11882)
  t601 = extract<39:32>(v11882)
  t602 = extract<31:24>(v11882)
  t603 = extract<23:16>(v11882)
  t604 = extract<15:8>(v11882)
  t605 = extract<63:56>(v12045)
  t606 = extract<55:48>(v12045)
  t607 = extract<47:40>(v12045)
  t608 = extract<39:32>(v12045)
  t609 = extract<31:24>(v12045)
  t610 = extract<23:16>(v12045)
  t611 = extract<15:8>(v12045)
  t612 = extract<63:56>(v12248)
  t613 = extract<55:48>(v12248)
  t614 = extract<47:40>(v12248)
  t615 = extract<39:32>(v12248)
  t616 = extract<31:24>(v12248)
  t617 = extract<23:16>(v12248)
  t618 = extract<15:8>(v12248)
  t619 = extract<63:56>(v12403)
  t620 = extract<55:48>(v12403)
  t621 = extract<47:40>(v12403)
  t622 = extract<39:32>(v12403)
  t623 = extract<31:24>(v12403)
  t624 = extract<23:16>(v12403)
  t625 = extract<15:8>(v12403)
  t626 = extract<63:56>(v12416)
  t627 = extract<55:48>(v12416)
  t628 = extract<47:40>(v12416)
  t629 = extract<39:32>(v12416)
  t630 = extract<31:24>(v12416)
  t631 = extract<23:16>(v12416)
  t632 = extract<15:8>(v12416)
  t633 = extract<63:56>(v12437)
  t634 = extract<55:48>(v12437)
  t635 = extract<47:40>(v12437)
  t636 = extract<39:32>(v12437)
  t637 = extract<31:24>(v12437)
  t638 = extract<23:16>(v12437)
  t639 = extract<15:8>(v12437)
  t640 = extract<63:56>(v12769)
  t641 = extract<55:48>(v12769)
  t642 = extract<47:40>(v12769)
  t643 = extract<39:32>(v12769)
  t644 = extract<31:24>(v12769)
  t645 = extract<23:16>(v12769)
  t646 = extract<15:8>(v12769)
  t647 = extract<63:56>(v13134)
  t648 = extract<55:48>(v13134)
  t649 = extract<47:40>(v13134)
  t650 = extract<39:32>(v13134)
  t651 = extract<31:24>(v13134)
  t652 = extract<23:16>(v13134)
  t653 = extract<15:8>(v13134)
  t654 = extract<63:56>(v13155)
  t655 = extract<55:48>(v13155)
  t656 = extract<47:40>(v13155)
  t657 = extract<39:32>(v13155)
  t658 = extract<31:24>(v13155)
  t659 = extract<23:16>(v13155)
  t660 = extract<15:8>(v13155)
  t661 = extract<63:56>(v13312)
  t662 = extract<55:48>(v13312)
  t663 = extract<47:40>(v13312)
  t664 = extract<39:32>(v13312)
  t665 = extract<31:24>(v13312)
  t666 = extract<23:16>(v13312)
  t667 = extract<15:8>(v13312)
  t668 = extract<63:56>(v13316)
  t669 = extract<55:48>(v13316)
  t670 = extract<47:40>(v13316)
  t671 = extract<39:32>(v13316)
  t672 = extract<31:24>(v13316)
  t673 = extract<23:16>(v13316)
  t674 = extract<15:8>(v13316)
  t675 = extract<63:56>(v13336)
  t676 = extract<55:48>(v13336)
  t677 = extract<47:40>(v13336)
  t678 = extract<39:32>(v13336)
  t679 = extract<31:24>(v13336)
  t680 = extract<23:16>(v13336)
  t681 = extract<15:8>(v13336)
  t682 = extract<63:56>(v13332)
  t683 = extract<55:48>(v13332)
  t684 = extract<47:40>(v13332)
  t685 = extract<39:32>(v13332)
  t686 = extract<31:24>(v13332)
  t687 = extract<23:16>(v13332)
  t688 = extract<15:8>(v13332)
  t689 = extract<63:56>(v13290)
  t690 = extract<55:48>(v13290)
  t691 = extract<47:40>(v13290)
  t692 = extract<39:32>(v13290)
  t693 = extract<31:24>(v13290)
  t694 = extract<23:16>(v13290)
  t695 = extract<15:8>(v13290)
  t696 = extract<63:56>(v13346)
  t697 = extract<55:48>(v13346)
  t698 = extract<47:40>(v13346)
  t699 = extract<39:32>(v13346)
  t700 = extract<31:24>(v13346)
  t701 = extract<23:16>(v13346)
  t702 = extract<15:8>(v13346)
  t703 = extract<63:56>(v13324)
  t704 = extract<55:48>(v13324)
  t705 = extract<47:40>(v13324)
  t706 = extract<39:32>(v13324)
  t707 = extract<31:24>(v13324)
  t708 = extract<23:16>(v13324)
  t709 = extract<15:8>(v13324)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810c742e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181508b87: mov rbp, rsp
    rbp = v2770;

    // 0x181508b91: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x181508b99: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181508ba8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181508bd7: mov rdi, rcx
    rdi = v2839;

    // 0x181508bda: mov r9, rcx
    r9 = v2839;

    // 0x181508bdd: xor rdi, rax
    rdi = v2841;

    // 0x181508be4: mov rdx, rdi
    rdx = v2854;

    // 0x181508bef: mov r8, rdi
    r8 = v2854;

    // 0x181508bfd: xor r8, rdi
    r8 = v2854;

    // 0x181508c04: mov r10, r8
    r10 = v2896;

    // 0x181508c11: mov rdi, r9
    rdi = v2845;

    // 0x181508c14: mov rsi, r9
    rsi = v2845;

    // 0x181508c17: xor rdi, rax
    rdi = v2902;

    // 0x181508c1e: mov r9, rax
    r9 = v2902;

    // 0x181508c21: mov rdx, rdi
    rdx = v2915;

    // 0x181508c28: mov r8, rdi
    r8 = v2915;

    // 0x181508c43: xor r8, rdi
    r8 = v2915;

    // 0x181508c4a: mov r9, r10
    r9 = v2900;

    // 0x181508c6d: mov r10, rsi
    r10 = v2906;

    // 0x181508c74: xor r10, r8
    r10 = v2999;

    // 0x181508c7b: mov rdx, r10
    rdx = v3021;

    // 0x181508c82: mov rbx, r10
    rbx = v3021;

    // 0x181508c94: xor rbx, r10
    rbx = v3021;

    // 0x181508cc8: mov r8, rsi
    r8 = v2906;

    // 0x181508ccb: xor r8, rdi
    r8 = v3120;

    // 0x181508cd2: mov rdx, r8
    rdx = v3131;

    // 0x181508cd9: mov r10, r8
    r10 = v3131;

    // 0x181508ce7: xor r10, r8
    r10 = v3131;

    // 0x181508d0f: mov rsi, qword ptr [rbp - 8]
    rsi = v2820;

    // 0x181508d2f: mov r9, r8
    r9 = v3237;

    // 0x181508d60: mov r10, r8
    r10 = v3299;

    // 0x181508d74: sub rax, rcx
    rax = v3324;

    // 0x181508d7a: add r11, rcx
    r11 = v3340;

    // 0x181508d7d: or r10, r9
    r10 = v3301;

    // 0x181508d80: imul rax, r10
    rax = v3332;

    // 0x181508da2: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x181508da7: add rdi, rcx
    rdi = t1;

    // 0x181508db1: add rcx, qword ptr [r12 + 0x80]
    rcx = t2;

    // 0x181508dc3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181508dd5: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181508dde: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181508de7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181508df0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181508dfc: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181508e0b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181508e22: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181508e31: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x181508e40: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181508e91: sub rax, r11
    rax = v3639;

    // 0x181508e97: add rcx, r11
    rcx = v3655;

    // 0x181508e9a: imul rax, r10
    rax = v3647;

    // 0x181508f0e: sub rbx, rcx
    rbx = v3773;

    // 0x181508f14: add r11, rcx
    r11 = v3789;

    // 0x181508f23: imul rbx, r10
    rbx = v3781;

    // 0x181508f52: mov r12, rsi
    r12 = v3212;

    // 0x181508f60: sub rcx, r11
    rcx = v3881;

    // 0x181508f66: add rax, r11
    rax = v3897;

    // 0x181508f69: imul rcx, r10
    rcx = v3889;

    // 0x181508fc0: sub rcx, r11
    rcx = v3989;

    // 0x181508fc6: add rax, r11
    rax = v4005;

    // 0x181508fc9: imul rcx, r10
    rcx = v3997;

    // 0x18150903f: sub rcx, r11
    rcx = v4125;

    // 0x181509045: add rax, r11
    rax = v4141;

    // 0x181509048: imul rcx, r10
    rcx = v4133;

    // 0x1815090ab: sub rcx, r11
    rcx = v4257;

    // 0x1815090b1: add rax, r11
    rax = v4273;

    // 0x1815090b4: imul rcx, r10
    rcx = v4265;

    // 0x18150910b: sub rcx, r11
    rcx = v4365;

    // 0x181509111: add rax, r11
    rax = v4381;

    // 0x181509114: imul rcx, r10
    rcx = v4373;

    // 0x18150916b: sub rcx, r11
    rcx = v4473;

    // 0x181509171: add rax, r11
    rax = v4489;

    // 0x181509174: imul rcx, r10
    rcx = v4481;

    // 0x18150917b: mov rcx, rdx
    rcx = v3547;

    // 0x18150917e: xor rcx, rdi
    rcx = t3;

    // 0x1815091b4: mov rdi, r14
    rdi = v3205;

    // 0x1815091b7: sub rcx, r11
    rcx = v4560;

    // 0x1815091ba: imul rcx, r10
    rcx = v4574;

    // 0x1815091c1: add rax, r11
    rax = v4586;

    // 0x181509213: mov rax, rsi
    rax = v3212;

    // 0x18150923d: mov r9, r15
    r9 = v2792;

    // 0x181509246: mov r15, r8
    r15 = v4733;

    // 0x181509254: mov rsi, r9
    rsi = v4723;

    // 0x181509264: sub rbx, r15
    rbx = v4778;

    // 0x181509278: mov rcx, rdi
    rcx = v4572;

    // 0x18150927b: add rax, r14
    rax = v4796;

    // 0x18150927e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3269;

    // 0x181509286: add rax, r15
    rax = v4753;

    // 0x1815092d4: add r14, r15
    r14 = v4887;

    // 0x1815092d7: lea rbx, [rax + rbp]
    rbx = v2782;

    // 0x1815092e2: mov r15, qword ptr [rbp - 0x30]
    r15 = v3237;

    // 0x181509312: add rax, r8
    rax = v4733;

    // 0x181509322: mov r11, qword ptr [rbp - 0x80]
    r11 = v3482;

    // 0x181509365: sub r11, r8
    r11 = v5059;

    // 0x181509375: add rcx, rbx
    rcx = v5081;

    // 0x18150937c: add rcx, r8
    rcx = v5067;

    // 0x18150937f: lea rdx, [rcx + rbp]
    rdx = v2782;

    // 0x181509392: mov rax, r9
    rax = v5000;

    // 0x181509395: mov r12, qword ptr [rbp - 0x28]
    r12 = v3469;

    // 0x181509399: sub rax, r12
    rax = t4;

    // 0x18150939c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4651;

    // 0x1815093a0: or rcx, rdi
    rcx = v5154;

    // 0x1815093a3: imul rax, rcx
    rax = v5146;

    // 0x1815093a7: mov r8, qword ptr [rax + r12]
    r8 = v4981;

    // 0x1815093ab: mov rax, r9
    rax = v5000;

    // 0x1815093b1: imul rax, rcx
    rax = v5171;

    // 0x1815093b9: mov rax, r12
    rax = v5144;

    // 0x1815093c6: xor rax, rdi
    rax = t5;

    // 0x1815093c9: imul rax, rdi
    rax = t6;

    // 0x1815093cd: mov rsi, rax
    rsi = v5205;

    // 0x1815093d0: shr rsi, 0x3c
    rsi = t7;

    // 0x1815093dd: mov r11, rax
    r11 = v5205;

    // 0x1815093e2: shr r11, cl
    r11 = t8;

    // 0x1815093e5: mov ecx, esi
    rcx = t9;

    // 0x1815093e7: shr r11, cl
    r11 = t10;

    // 0x1815093ea: xor r11, rax
    r11 = t11;

    // 0x1815093ed: imul r11, rdi
    r11 = t12;

    // 0x1815093fb: mov r9, r12
    r9 = v5144;

    // 0x1815093fe: xor r9, rax
    r9 = t13;

    // 0x181509401: imul r9, rax
    r9 = t14;

    // 0x181509405: mov rsi, r9
    rsi = v5278;

    // 0x181509408: shr rsi, 0x3c
    rsi = t15;

    // 0x18150940c: mov r14, r9
    r14 = v5278;

    // 0x181509411: shr r14, cl
    r14 = t16;

    // 0x181509414: mov ecx, esi
    rcx = t17;

    // 0x181509416: shr r14, cl
    r14 = t18;

    // 0x181509419: xor r14, r9
    r14 = t19;

    // 0x18150941c: imul r14, rax
    r14 = t20;

    // 0x181509420: xor r14, r11
    r14 = t21;

    // 0x18150942d: add rbx, r14
    rbx = t22;

    // 0x18150943a: mov r9, r12
    r9 = v5144;

    // 0x18150943d: xor r9, rax
    r9 = t23;

    // 0x181509440: imul r9, rax
    r9 = t24;

    // 0x181509444: mov rsi, r9
    rsi = v5351;

    // 0x181509447: shr rsi, 0x3c
    rsi = t25;

    // 0x18150944b: mov r14, r9
    r14 = v5351;

    // 0x181509450: shr r14, cl
    r14 = t26;

    // 0x181509453: mov ecx, esi
    rcx = t27;

    // 0x181509455: shr r14, cl
    r14 = t28;

    // 0x181509458: xor r14, r9
    r14 = t29;

    // 0x18150945b: imul r14, rax
    r14 = t30;

    // 0x18150945f: xor r14, r11
    r14 = t31;

    // 0x18150946c: xor rax, r14
    rax = t32;

    // 0x181509479: mov r14, r12
    r14 = v5144;

    // 0x18150947c: xor r14, r9
    r14 = t33;

    // 0x18150947f: imul r14, r9
    r14 = t34;

    // 0x181509483: mov rsi, r14
    rsi = v5423;

    // 0x181509486: shr rsi, 0x3c
    rsi = t35;

    // 0x18150948a: mov r15, r14
    r15 = v5423;

    // 0x18150948f: shr r15, cl
    r15 = t36;

    // 0x181509492: mov ecx, esi
    rcx = t37;

    // 0x181509494: shr r15, cl
    r15 = t38;

    // 0x181509497: xor r15, r14
    r15 = t39;

    // 0x18150949a: imul r15, r9
    r15 = t40;

    // 0x18150949e: xor r15, r11
    r15 = t41;

    // 0x1815094ab: xor rcx, r15
    rcx = t42;

    // 0x1815094b1: or rcx, rax
    rcx = t43;

    // 0x1815094b4: sete r14b
    r14 = t44;

    // 0x1815094c2: mov r9, r12
    r9 = v5144;

    // 0x1815094c5: xor r9, rax
    r9 = t45;

    // 0x1815094c8: imul r9, rax
    r9 = t46;

    // 0x1815094cc: mov rsi, r9
    rsi = v5511;

    // 0x1815094cf: shr rsi, 0x3c
    rsi = t47;

    // 0x1815094d3: mov r15, r9
    r15 = v5511;

    // 0x1815094d8: shr r15, cl
    r15 = t48;

    // 0x1815094db: mov ecx, esi
    rcx = t49;

    // 0x1815094dd: shr r15, cl
    r15 = t50;

    // 0x1815094e0: xor r15, r9
    r15 = t51;

    // 0x1815094e3: imul r15, rax
    r15 = t52;

    // 0x1815094e7: xor r15, r11
    r15 = t53;

    // 0x1815094f9: sete cl
    rcx = t54;

    // 0x1815094fc: mov rdi, rcx
    rdi = v5580;

    // 0x181509509: mov r11, r8
    r11 = v5167;

    // 0x181509513: mov rsi, r11
    rsi = v5595;

    // 0x181509523: mov r9, r11
    r9 = v5595;

    // 0x181509530: and edi, r14d
    rdi = t55;

    // 0x18150953a: xor r9, r11
    r9 = v5595;

    // 0x18150954b: mov r11, r8
    r11 = v5167;

    // 0x181509555: mov rsi, r11
    rsi = v5686;

    // 0x18150955c: mov r14, r11
    r14 = v5686;

    // 0x181509569: xor r14, r11
    r14 = v5686;

    // 0x18150958a: mov r14, r8
    r14 = v5167;

    // 0x181509594: mov rsi, r14
    rsi = v5757;

    // 0x18150959b: mov r15, r14
    r15 = v5757;

    // 0x1815095a5: shr r15, cl
    r15 = v5774;

    // 0x1815095bf: imul rbx, rdi
    rbx = t56;

    // 0x1815095d3: sub r11, rbx
    r11 = t57;

    // 0x1815095f5: mov rsi, r8
    rsi = v5167;

    // 0x1815095ff: mov r14, rsi
    r14 = v5877;

    // 0x181509606: mov r15, rsi
    r15 = v5877;

    // 0x181509617: xor r15, rsi
    r15 = v5877;

    // 0x181509630: mov rcx, qword ptr [rbp - 8]
    rcx = v5179;

    // 0x181509634: mov rcx, qword ptr [rcx + r8]
    rcx = v4981;

    // 0x181509643: mov r14, rsi
    r14 = v5967;

    // 0x181509657: mov rsi, r8
    rsi = v5980;

    // 0x18150965e: mov r10, r8
    r10 = v5980;

    // 0x181509675: xor r10, r8
    r10 = v5980;

    // 0x181509686: add r11, rbx
    r11 = v5817;

    // 0x181509689: mov rax, r10
    rax = v6044;

    // 0x18150968c: sub rax, r11
    rax = t58;

    // 0x181509699: add r8, rax
    r8 = t59;

    // 0x1815096a6: mov rdi, r12
    rdi = v5144;

    // 0x1815096a9: xor rdi, rsi
    rdi = t60;

    // 0x1815096ac: imul rdi, rsi
    rdi = t61;

    // 0x1815096b0: mov rdx, rdi
    rdx = v6101;

    // 0x1815096b3: shr rdx, 0x3c
    rdx = t62;

    // 0x1815096b7: mov rax, rdi
    rax = v6101;

    // 0x1815096bf: shr rax, cl
    rax = t63;

    // 0x1815096c2: mov ecx, edx
    rcx = t64;

    // 0x1815096c4: shr rax, cl
    rax = t65;

    // 0x1815096cb: add r8, r11
    r8 = v6062;

    // 0x1815096ce: mov r10, r8
    r10 = v6141;

    // 0x1815096d1: xor rax, rdi
    rax = t66;

    // 0x1815096d4: imul rax, rsi
    rax = t67;

    // 0x1815096e2: mov r8, r12
    r8 = v5144;

    // 0x1815096e5: xor r8, rdi
    r8 = t68;

    // 0x1815096e8: imul r8, rdi
    r8 = t69;

    // 0x1815096ec: mov rdx, r8
    rdx = v6173;

    // 0x1815096ef: shr rdx, 0x3c
    rdx = t70;

    // 0x1815096f3: mov rsi, r8
    rsi = v6173;

    // 0x1815096f8: shr rsi, cl
    rsi = t71;

    // 0x1815096fb: mov ecx, edx
    rcx = t72;

    // 0x1815096fd: shr rsi, cl
    rsi = t73;

    // 0x181509700: xor rsi, r8
    rsi = t74;

    // 0x181509703: imul rsi, rdi
    rsi = t75;

    // 0x181509707: xor rax, rsi
    rax = t76;

    // 0x181509714: xor rdi, rax
    rdi = t77;

    // 0x181509721: mov r8, r12
    r8 = v5144;

    // 0x181509724: xor r8, rax
    r8 = t78;

    // 0x181509727: imul r8, rax
    r8 = t79;

    // 0x18150972b: mov rdx, r8
    rdx = v6245;

    // 0x18150972e: shr rdx, 0x3c
    rdx = t80;

    // 0x181509732: mov r9, r8
    r9 = v6245;

    // 0x181509737: shr r9, cl
    r9 = t81;

    // 0x18150973a: mov ecx, edx
    rcx = t82;

    // 0x18150973c: shr r9, cl
    r9 = t83;

    // 0x18150973f: xor r9, r8
    r9 = t84;

    // 0x181509742: imul r9, rax
    r9 = t85;

    // 0x181509746: xor r9, rsi
    r9 = t86;

    // 0x181509753: xor rax, r9
    rax = t87;

    // 0x181509756: or rax, rdi
    rax = t88;

    // 0x181509763: mov rcx, r12
    rcx = v5144;

    // 0x181509766: xor rcx, rdi
    rcx = t89;

    // 0x181509769: imul rcx, rdi
    rcx = t90;

    // 0x18150976d: mov rdx, rcx
    rdx = v6324;

    // 0x181509770: shr rdx, 0x3c
    rdx = t91;

    // 0x181509774: mov r8, rcx
    r8 = v6324;

    // 0x181509777: mov r9, rcx
    r9 = v6324;

    // 0x18150977c: shr r8, cl
    r8 = t92;

    // 0x18150977f: mov ecx, edx
    rcx = t93;

    // 0x181509781: shr r8, cl
    r8 = t94;

    // 0x181509784: xor r8, r9
    r8 = t95;

    // 0x181509787: imul r8, rdi
    r8 = t96;

    // 0x18150978b: xor r8, rsi
    r8 = t97;

    // 0x181509798: xor rcx, r8
    rcx = t98;

    // 0x18150979b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3269;

    // 0x1815097a1: mov r15, r13
    r15 = v2807;

    // 0x1815097b1: sub r13, r10
    r13 = t99;

    // 0x1815097c5: or rcx, rax
    rcx = t100;

    // 0x1815097c8: setne dl
    rdx = t101;

    // 0x1815097cb: mov r8, rdx
    r8 = v6452;

    // 0x1815097db: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2906;

    // 0x1815097df: xor rcx, rax
    rcx = v6463;

    // 0x1815097e6: mov rdx, rcx
    rdx = v6474;

    // 0x1815097ed: mov r9, rcx
    r9 = v6474;

    // 0x1815097f0: mov rsi, rcx
    rsi = v6474;

    // 0x1815097fd: mov rcx, rdi
    rcx = v6456;

    // 0x18150980a: xor r9, rsi
    r9 = v6489;

    // 0x181509819: mov rax, r9
    rax = v6547;

    // 0x18150981c: sub rax, r10
    rax = t102;

    // 0x18150981f: sub rax, r13
    rax = v6567;

    // 0x18150982c: add r14, rax
    r14 = t103;

    // 0x181509839: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x181509840: mov r8, rdi
    r8 = v6595;

    // 0x181509843: xor r8, r11
    r8 = v6593;

    // 0x18150984a: mov rdx, r8
    rdx = v6606;

    // 0x181509854: mov r10, r15
    r10 = v6391;

    // 0x181509862: mov rsi, r8
    rsi = v6606;

    // 0x18150987c: mov r15, rdi
    r15 = v6595;

    // 0x18150987f: xor r15, rbx
    r15 = v6676;

    // 0x181509886: mov rdx, r15
    rdx = v6687;

    // 0x18150988d: mov r8, r15
    r8 = v6687;

    // 0x1815098b2: mov rbx, rdi
    rbx = v6595;

    // 0x1815098b5: mov r12, rdi
    r12 = v6595;

    // 0x1815098b8: xor rbx, r11
    rbx = v6742;

    // 0x1815098bf: mov rdx, rbx
    rdx = v6755;

    // 0x1815098c6: mov r15, rbx
    r15 = v6755;

    // 0x1815098fc: mov r9, qword ptr [rbp - 0x30]
    r9 = v3237;

    // 0x18150990a: add r11, qword ptr [rbp - 0x20]
    r11 = v6149;

    // 0x181509918: sub rsi, r11
    rsi = t104;

    // 0x181509936: mov rdx, r12
    rdx = v6746;

    // 0x181509939: mov rdi, r12
    rdi = v6746;

    // 0x18150993c: xor rdx, r10
    rdx = v6885;

    // 0x181509943: mov r15, rdx
    r15 = v6898;

    // 0x18150994a: mov r12, rdx
    r12 = v6898;

    // 0x181509983: xor rdi, r10
    rdi = v6975;

    // 0x18150998a: mov rdx, rdi
    rdx = v6984;

    // 0x181509991: mov r12, rdi
    r12 = v6984;

    // 0x1815099ae: sub r12, qword ptr [rbp - 0x20]
    r12 = t105;

    // 0x1815099b2: sub r12, r13
    r12 = v7044;

    // 0x1815099b5: sub r12, r14
    r12 = v7052;

    // 0x1815099b8: sub r12, rsi
    r12 = v7060;

    // 0x1815099c5: add rax, r12
    rax = t106;

    // 0x1815099c8: add r11, qword ptr [rbp - 0xa8]
    r11 = t107;

    // 0x1815099cf: add r11, rsi
    r11 = v7086;

    // 0x1815099dc: add rcx, r11
    rcx = t108;

    // 0x1815099e3: mov rbx, r9
    rbx = v7019;

    // 0x1815099ea: add rcx, rax
    rcx = v7104;

    // 0x181509a09: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6391;

    // 0x181509a17: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3495;

    // 0x181509a1b: sub rdx, rax
    rdx = t109;

    // 0x181509a28: add r8, rdx
    r8 = t110;

    // 0x181509a38: mov r10, rdx
    r10 = v7199;

    // 0x181509a48: mov rax, rsi
    rax = v7160;

    // 0x181509a86: mov r9, qword ptr [rbp - 0x10]
    r9 = v6518;

    // 0x181509a8a: or rax, r9
    rax = v7291;

    // 0x181509a8d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4651;

    // 0x181509a91: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6421;

    // 0x181509a95: or rsi, rdx
    rsi = v7300;

    // 0x181509a98: or rsi, rax
    rsi = v7304;

    // 0x181509a9f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6859;

    // 0x181509aa3: or rcx, rbx
    rcx = v7116;

    // 0x181509aa6: mov r14, rsi
    r14 = v7311;

    // 0x181509aa9: or r14, rcx
    r14 = v7338;

    // 0x181509aac: mov rsi, qword ptr [rbp - 8]
    rsi = v6015;

    // 0x181509ab0: or r14, rsi
    r14 = v7340;

    // 0x181509ab3: imul r8, r14
    r8 = v7189;

    // 0x181509ab7: add r10, r8
    r10 = t111;

    // 0x181509ad5: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3508;

    // 0x181509ad9: mov r13, rbx
    r13 = v7391;

    // 0x181509adc: imul r13, r11
    r13 = t112;

    // 0x181509ae0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3547;

    // 0x181509af1: mov r8, qword ptr [rbp - 0x88]
    r8 = v3399;

    // 0x181509af8: imul r8, r14
    r8 = v7419;

    // 0x181509afc: add r8, rdi
    r8 = t113;

    // 0x181509b06: mov r10, qword ptr [rbp - 0x90]
    r10 = v3418;

    // 0x181509b0d: imul r10, r14
    r10 = v7444;

    // 0x181509b11: mov r8, r14
    r8 = v7349;

    // 0x181509b18: add r10, rdi
    r10 = t114;

    // 0x181509b22: sub rdi, rbx
    rdi = t115;

    // 0x181509b25: mov r12, qword ptr [rbp - 0x98]
    r12 = v5840;

    // 0x181509b30: sub r13, rdi
    r13 = v7395;

    // 0x181509b37: lea r10, [rdi + rbx]
    r10 = v7391;

    // 0x181509b3b: mov r14, rbx
    r14 = v7391;

    // 0x181509b3e: add rdi, r13
    rdi = v7504;

    // 0x181509b44: mov rbx, rdi
    rbx = v7520;

    // 0x181509b47: sub rbx, r14
    rbx = t116;

    // 0x181509b4a: add rbx, r11
    rbx = t117;

    // 0x181509b4d: add r13, r10
    r13 = v7508;

    // 0x181509b54: sub rdi, rbx
    rdi = v7520;

    // 0x181509b57: add r13, rbx
    r13 = v7546;

    // 0x181509b5a: mov rsi, rcx
    rsi = v7331;

    // 0x181509b5d: or rsi, r9
    rsi = v7291;

    // 0x181509b64: add r13, rdi
    r13 = v7566;

    // 0x181509b67: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3521;

    // 0x181509b6e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7222;

    // 0x181509b72: sub rcx, rdi
    rcx = t118;

    // 0x181509b7f: add r10, rcx
    r10 = t119;

    // 0x181509b8f: imul r10, r8
    r10 = v7609;

    // 0x181509b93: add rcx, r10
    rcx = t120;

    // 0x181509b96: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3534;

    // 0x181509b9d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7242;

    // 0x181509ba1: sub rdi, rbx
    rdi = t121;

    // 0x181509bae: add r9, rdi
    r9 = t122;

    // 0x181509bbf: mov r8, rbx
    r8 = v7639;

    // 0x181509bc2: imul r8, r10
    r8 = t123;

    // 0x181509bc6: sub r8, r9
    r8 = v7669;

    // 0x181509bc9: mov r12, qword ptr [rbp - 8]
    r12 = v6015;

    // 0x181509bd1: lea r11, [r9 + rbx]
    r11 = v7639;

    // 0x181509bd5: mov r14, rbx
    r14 = v7639;

    // 0x181509bd8: add r9, r8
    r9 = v7683;

    // 0x181509bde: mov rbx, r9
    rbx = v7699;

    // 0x181509be1: sub rbx, r14
    rbx = t124;

    // 0x181509be4: add r10, rbx
    r10 = t125;

    // 0x181509be7: inc r10
    r10 = t126;

    // 0x181509bea: add r8, r11
    r8 = v7687;

    // 0x181509bf1: sub r9, r10
    r9 = v7699;

    // 0x181509bf4: add r8, r10
    r8 = v7732;

    // 0x181509bff: add r8, r9
    r8 = v7752;

    // 0x181509c02: mov r10, r12
    r10 = v7681;

    // 0x181509c25: add r10, r15
    r10 = v7399;

    // 0x181509c2b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4723;

    // 0x181509c46: add rbx, r9
    rbx = v7832;

    // 0x181509c4d: add r10, rbx
    r10 = v7801;

    // 0x181509c50: sub r9, rbx
    r9 = v7791;

    // 0x181509c57: add r9, r10
    r9 = v7852;

    // 0x181509c5a: mov r10, r12
    r10 = v7681;

    // 0x181509c5d: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3549;

    // 0x181509c8b: sub rbx, r15
    rbx = t127;

    // 0x181509c98: add r14, rbx
    r14 = t128;

    // 0x181509c9b: add r10, r15
    r10 = v7882;

    // 0x181509c9e: add r14, r11
    r14 = v7921;

    // 0x181509ca5: add r10, r14
    r10 = v7929;

    // 0x181509ca8: sub r11, r14
    r11 = v7890;

    // 0x181509cb5: imul rbx, r15
    rbx = t129;

    // 0x181509cb9: mov r14, r11
    r14 = v7957;

    // 0x181509cc1: add r10, r14
    r10 = v7949;

    // 0x181509cc4: add rbx, r11
    rbx = v7967;

    // 0x181509cc7: sub rbx, r14
    rbx = v7985;

    // 0x181509cca: sub r11, r14
    r11 = v7957;

    // 0x181509ccd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6859;

    // 0x181509cd5: add r10, rbx
    r10 = v7977;

    // 0x181509cd8: sub r11, rbx
    r11 = v8001;

    // 0x181509cdb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7019;

    // 0x181509ce3: add r11, r10
    r11 = v8015;

    // 0x181509ce6: or rax, qword ptr [rbp - 0x100]
    rax = v3299;

    // 0x181509cf7: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3562;

    // 0x181509cfe: imul rbx, r10
    rbx = t130;

    // 0x181509d02: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7262;

    // 0x181509d06: sub r10, rdi
    r10 = t131;

    // 0x181509d13: add r10, r14
    r10 = t132;

    // 0x181509d16: imul rax, r10
    rax = v8072;

    // 0x181509d1a: sub rbx, rax
    rbx = t133;

    // 0x181509d1d: sub rbx, rdi
    rbx = t134;

    // 0x181509d20: add rbx, r14
    rbx = t135;

    // 0x181509d23: sub r10, rax
    r10 = t136;

    // 0x181509d26: add rax, rdi
    rax = t137;

    // 0x181509d2d: sub r10, rbx
    r10 = v8108;

    // 0x181509d30: add rax, rbx
    rax = v8116;

    // 0x181509d3d: add rdx, rax
    rdx = t138;

    // 0x181509d44: add rdx, r10
    rdx = v8146;

    // 0x181509d51: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5954;

    // 0x181509d58: mov rax, r12
    rax = v8168;

    // 0x181509d64: mov r14, r10
    r14 = v8187;

    // 0x181509d74: mov r15, r12
    r15 = v8168;

    // 0x181509d7d: mov rbx, r12
    rbx = v8168;

    // 0x181509d8f: mov rax, r12
    rax = v8239;

    // 0x181509da5: mov r14, qword ptr [rbp - 0x108]
    r14 = v2673;

    // 0x181509dac: mov r15, qword ptr [rbp - 0x30]
    r15 = v7129;

    // 0x181509db3: mov rax, qword ptr [rbp - 0x88]
    rax = v7425;

    // 0x181509dbe: mov rax, qword ptr [rbp - 0x70]
    rax = v7360;

    // 0x181509dc6: mov rax, qword ptr [rbp - 0x90]
    rax = v7463;

    // 0x181509e01: mov r11, r14
    r11 = v8287;

    // 0x181509e44: mov rbx, qword ptr [rbp - 8]
    rbx = v6015;

    // 0x181509e48: mov rax, qword ptr [rbp - 0x38]
    rax = v7311;

    // 0x181509e4c: or rax, rbx
    rax = v8485;

    // 0x181509e59: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x181509e67: imul rax, rdi
    rax = v8502;

    // 0x181509e78: mov r12, qword ptr [rbp - 0x18]
    r12 = v6859;

    // 0x181509e80: add r8, rdx
    r8 = v8542;

    // 0x181509e83: sub rdi, rdx
    rdi = v8530;

    // 0x181509e8a: mov r14, rsi
    r14 = v8031;

    // 0x181509e8d: add rdi, r8
    rdi = v8546;

    // 0x181509e97: mov rdx, rbx
    rdx = v8483;

    // 0x181509e9a: mov r9, qword ptr [rbp - 0x110]
    r9 = v3575;

    // 0x181509ec1: add rdx, r9
    rdx = v8589;

    // 0x181509ec7: mov r10, qword ptr [rbp - 0x80]
    r10 = v3482;

    // 0x181509ecf: sub r8, r9
    r8 = t139;

    // 0x181509edc: add r9, r8
    r9 = t140;

    // 0x181509edf: add r9, rdi
    r9 = v8638;

    // 0x181509ee2: mov r8, qword ptr [rbp - 0x28]
    r8 = v6421;

    // 0x181509eea: add rdx, r9
    rdx = v8607;

    // 0x181509eed: sub rdi, r9
    rdi = v8597;

    // 0x181509ef5: add rdi, rdx
    rdi = v8660;

    // 0x181509eff: mov rdx, rcx
    rdx = v8475;

    // 0x181509f33: mov rax, qword ptr [rbp - 0x118]
    rax = v3588;

    // 0x181509f3d: imul rax, qword ptr [rbp - 0x20]
    rax = v8766;

    // 0x181509f56: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3445;

    // 0x181509f60: mov rdi, rbx
    rdi = v8483;

    // 0x181509f63: or rdi, r8
    rdi = v8654;

    // 0x181509f66: mov r9, r8
    r9 = v8654;

    // 0x181509f6d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6547;

    // 0x181509f71: sub rsi, rax
    rsi = v8824;

    // 0x181509f81: mov r8, qword ptr [rbp - 0x10]
    r8 = v6518;

    // 0x181509f89: add rcx, rax
    rcx = v8820;

    // 0x181509f96: sub rax, rcx
    rax = v8858;

    // 0x181509f99: add rcx, rdx
    rcx = v8799;

    // 0x181509f9c: mov rsi, rdx
    rsi = v8799;

    // 0x181509fb0: add rdx, rax
    rdx = v8880;

    // 0x181509fc4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6044;

    // 0x181509fd5: mov rdx, rcx
    rdx = v8927;

    // 0x181509fe5: add rcx, rax
    rcx = v8939;

    // 0x181509ff9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5646;

    // 0x18150a000: imul rax, rcx
    rax = t141;

    // 0x18150a00e: imul rdx, rcx
    rdx = t142;

    // 0x18150a01c: add rcx, rdx
    rcx = t143;

    // 0x18150a027: sub rdx, rcx
    rdx = v8976;

    // 0x18150a034: add rsi, rdx
    rsi = t144;

    // 0x18150a03b: sub rdx, rsi
    rdx = v8994;

    // 0x18150a042: sub rdx, r8
    rdx = v9016;

    // 0x18150a045: mov r9, r8
    r9 = v9024;

    // 0x18150a052: add rdi, rdx
    rdi = t145;

    // 0x18150a059: sub rdx, rdi
    rdx = v9028;

    // 0x18150a066: add r8, rdx
    r8 = t146;

    // 0x18150a06d: add rax, r10
    rax = t147;

    // 0x18150a070: add rax, rcx
    rax = v9074;

    // 0x18150a073: add rax, rsi
    rax = v9082;

    // 0x18150a076: add rax, r9
    rax = v9090;

    // 0x18150a079: add rax, rdi
    rax = v9098;

    // 0x18150a07c: add rax, r8
    rax = v9106;

    // 0x18150a089: add rcx, rax
    rcx = t148;

    // 0x18150a08c: add rcx, r15
    rcx = t149;

    // 0x18150a08f: mov r12, r11
    r12 = v8415;

    // 0x18150a099: pop rbp
    rbp = v2057;

    // 0x1816d8022: mov rbp, rsp
    rbp = v9155;

    // 0x1816d802c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8892;

    // 0x1816d8057: mov r8, rcx
    r8 = v9210;

    // 0x1816d805e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1816d807a: mov rcx, rsi
    rcx = v9225;

    // 0x1816d807d: mov rdi, rsi
    rdi = v9225;

    // 0x1816d80a8: add r13, qword ptr [r12 + 0x120]
    r13 = t150;

    // 0x1816d80d0: mov r8, rdx
    r8 = v9177;

    // 0x1816d80ef: mov r10, r8
    r10 = v9331;

    // 0x1816d80f6: mov rsi, rdi
    rsi = v9240;

    // 0x1816d8110: mov rcx, qword ptr [r12]
    rcx = v8289;

    // 0x1816d811b: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1816d8120: mov rcx, qword ptr [r12 + 0x38]
    rcx = v8302;

    // 0x1816d8129: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816d8135: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8315;

    // 0x1816d813e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8328;

    // 0x1816d814d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816d8159: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v7631;

    // 0x1816d8168: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7872;

    // 0x1816d8174: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8568;

    // 0x1816d8180: mov rcx, qword ptr [r12 + 0x178]
    rcx = v8680;

    // 0x1816d819e: mov r15, rdi
    r15 = v9541;

    // 0x1816d81a1: xor r15, r11
    r15 = v9543;

    // 0x1816d81a8: mov rdx, r15
    rdx = v9554;

    // 0x1816d81b6: mov rsi, r15
    rsi = v9554;

    // 0x1816d81d7: mov rdx, rdi
    rdx = v9541;

    // 0x1816d81da: xor rdx, r12
    rdx = v9622;

    // 0x1816d81e1: mov r10, rdx
    r10 = v9633;

    // 0x1816d81e8: mov r15, rdx
    r15 = v9633;

    // 0x1816d820e: mov r11, rdi
    r11 = v9541;

    // 0x1816d8218: xor r11, r10
    r11 = v9688;

    // 0x1816d821f: mov rdx, r11
    rdx = v9710;

    // 0x1816d8226: mov r12, r11
    r12 = v9710;

    // 0x1816d8254: mov r10, rsi
    r10 = v9666;

    // 0x1816d8272: mov r11, r9
    r11 = v9236;

    // 0x1816d8279: sub r11, rbx
    r11 = t151;

    // 0x1816d827c: imul r11, qword ptr [rbp - 0x10]
    r11 = v9833;

    // 0x1816d8288: sub r15, rbx
    r15 = t152;

    // 0x1816d828b: sub r15, r11
    r15 = t153;

    // 0x1816d828e: add r11, rbx
    r11 = t154;

    // 0x1816d82a5: xor rdi, rbx
    rdi = v9887;

    // 0x1816d82ac: mov rsi, rdi
    rsi = v9896;

    // 0x1816d82b3: mov rdx, rdi
    rdx = v9896;

    // 0x1816d82ee: mov rbx, rax
    rbx = v9971;

    // 0x1816d82f5: add r8, r15
    r8 = v9855;

    // 0x1816d82f8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9210;

    // 0x1816d8300: mov r8, qword ptr [r8 + r11]
    r8 = v3588;

    // 0x1816d830e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9331;

    // 0x1816d8315: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9225;

    // 0x1816d833e: add r15, rax
    r15 = v10065;

    // 0x1816d8366: mov rdx, r8
    rdx = v10009;

    // 0x1816d8389: or rdx, rax
    rdx = v10135;

    // 0x1816d838c: sub r13, rdx
    r13 = t155;

    // 0x1816d83a0: add r8, r13
    r8 = t156;

    // 0x1816d83b0: mov rcx, rsi
    rcx = v10013;

    // 0x1816d83c4: imul r8, qword ptr [rbp - 0x10]
    r8 = v10193;

    // 0x1816d83da: sub rax, r8
    rax = t157;

    // 0x1816d83dd: mov r11, rax
    r11 = v10255;

    // 0x1816d83ea: mov r8, qword ptr [rbp - 0x78]
    r8 = v9502;

    // 0x1816d83ee: mov rdi, r8
    rdi = v10267;

    // 0x1816d83f8: mov rsi, rdi
    rsi = v10278;

    // 0x1816d8407: mov r10, rdi
    r10 = v10278;

    // 0x1816d8418: add r9, r11
    r9 = v10263;

    // 0x1816d841b: mov rbx, r9
    rbx = v10332;

    // 0x1816d8425: mov r11, r10
    r11 = v10349;

    // 0x1816d8432: mov rdi, r8
    rdi = v10267;

    // 0x1816d8435: mov r9, r8
    r9 = v10267;

    // 0x1816d843f: mov rsi, rdi
    rsi = v10368;

    // 0x1816d8446: mov r8, rdi
    r8 = v10368;

    // 0x1816d8464: mov rdi, r9
    rdi = v10359;

    // 0x1816d846e: mov rsi, rdi
    rsi = v10423;

    // 0x1816d8475: mov r10, rdi
    r10 = v10423;

    // 0x1816d84a3: mov rdi, r9
    rdi = v10359;

    // 0x1816d84ad: mov rsi, rdi
    rsi = v10494;

    // 0x1816d84b4: mov r10, rdi
    r10 = v10494;

    // 0x1816d84e4: mov rcx, r11
    rcx = v10353;

    // 0x1816d8511: mov r10, r9
    r10 = v10359;

    // 0x1816d851b: mov rsi, r10
    rsi = v10626;

    // 0x1816d8522: mov r12, r10
    r12 = v10626;

    // 0x1816d8557: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9515;

    // 0x1816d855b: mov r8, rbx
    r8 = v10698;

    // 0x1816d855e: xor r8, rax
    r8 = v10696;

    // 0x1816d8565: mov rsi, r8
    rsi = v10709;

    // 0x1816d856c: mov r9, qword ptr [rbp - 0x40]
    r9 = v9331;

    // 0x1816d8579: mov r12, r8
    r12 = v10709;

    // 0x1816d85a1: mov rdi, rbx
    rdi = v10698;

    // 0x1816d85a4: xor rdi, rax
    rdi = v10790;

    // 0x1816d85ab: mov rsi, rdi
    rsi = v10801;

    // 0x1816d85b2: mov r8, rdi
    r8 = v10801;

    // 0x1816d85bc: shr r8, cl
    r8 = v10818;

    // 0x1816d85e0: mov r10, rbx
    r10 = v10698;

    // 0x1816d85e3: xor r10, rax
    r10 = v10861;

    // 0x1816d85ea: mov rsi, r10
    rsi = v10872;

    // 0x1816d85f1: mov r12, r10
    r12 = v10872;

    // 0x1816d861c: mov r9, qword ptr [rbp - 0x10]
    r9 = v9333;

    // 0x1816d8631: sub r13, r14
    r13 = v10958;

    // 0x1816d8634: imul r13, rcx
    r13 = v10960;

    // 0x1816d8648: mov r10, rbx
    r10 = v10698;

    // 0x1816d864b: xor r10, rdi
    r10 = v10981;

    // 0x1816d8652: mov rsi, r10
    rsi = v10992;

    // 0x1816d8659: mov r12, r10
    r12 = v10992;

    // 0x1816d8670: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10092;

    // 0x1816d8682: mov r11, r9
    r11 = v11051;

    // 0x1816d869a: mov r9, rcx
    r9 = v11084;

    // 0x1816d86a7: xor rbx, rax
    rbx = v11088;

    // 0x1816d86ae: mov rsi, rbx
    rsi = v11097;

    // 0x1816d86b5: mov r10, rbx
    r10 = v11097;

    // 0x1816d86de: add r13, r14
    r13 = v10968;

    // 0x1816d86e1: mov rax, r10
    rax = v11161;

    // 0x1816d8705: sub r11, rsi
    r11 = v11213;

    // 0x1816d8712: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9541;

    // 0x1816d8719: xor rcx, rax
    rcx = v11229;

    // 0x1816d8720: mov rdx, rcx
    rdx = v11240;

    // 0x1816d8727: mov rdi, rcx
    rdi = v11240;

    // 0x1816d872a: mov r8, rcx
    r8 = v11240;

    // 0x1816d8748: mov rax, qword ptr [rbp - 0x40]
    rax = v9331;

    // 0x1816d874c: mov r9, qword ptr [rbp - 0x20]
    r9 = v9210;

    // 0x1816d8761: sub rdi, rsi
    rdi = v11323;

    // 0x1816d8764: sub rdi, r11
    rdi = v11331;

    // 0x1816d877e: mov r8, qword ptr [rbp - 0x30]
    r8 = v9422;

    // 0x1816d8782: mov rdi, r8
    rdi = v11359;

    // 0x1816d8785: xor rdi, rax
    rdi = t158;

    // 0x1816d8788: imul rdi, rax
    rdi = t159;

    // 0x1816d878c: mov rdx, rdi
    rdx = v11370;

    // 0x1816d878f: shr rdx, 0x3c
    rdx = t160;

    // 0x1816d8793: mov r12, rdi
    r12 = v11370;

    // 0x1816d8798: shr r12, cl
    r12 = t161;

    // 0x1816d879b: mov ecx, edx
    rcx = t162;

    // 0x1816d879d: shr r12, cl
    r12 = t163;

    // 0x1816d87a0: xor r12, rdi
    r12 = t164;

    // 0x1816d87a3: imul r12, rax
    r12 = t165;

    // 0x1816d87b1: mov rdi, r8
    rdi = v11359;

    // 0x1816d87b4: mov r14, r8
    r14 = v11359;

    // 0x1816d87b7: xor rdi, rax
    rdi = t166;

    // 0x1816d87ba: imul rdi, rax
    rdi = t167;

    // 0x1816d87be: mov rdx, rdi
    rdx = v11428;

    // 0x1816d87c1: shr rdx, 0x3c
    rdx = t168;

    // 0x1816d87c5: mov r8, rdi
    r8 = v11428;

    // 0x1816d87ca: shr r8, cl
    r8 = t169;

    // 0x1816d87cd: mov ecx, edx
    rcx = t170;

    // 0x1816d87cf: shr r8, cl
    r8 = t171;

    // 0x1816d87d2: xor r8, rdi
    r8 = t172;

    // 0x1816d87d5: imul r8, rax
    r8 = t173;

    // 0x1816d87d9: mov rax, qword ptr [rbp - 0x38]
    rax = v9971;

    // 0x1816d87e8: xor r8, r12
    r8 = t174;

    // 0x1816d87fa: sete dil
    rdi = t175;

    // 0x1816d8808: mov r8, r14
    r8 = v11419;

    // 0x1816d880b: mov r15, r14
    r15 = v11419;

    // 0x1816d880e: xor r8, rax
    r8 = t176;

    // 0x1816d8811: imul r8, rax
    r8 = t177;

    // 0x1816d8815: mov rdx, r8
    rdx = v11536;

    // 0x1816d8818: shr rdx, 0x3c
    rdx = t178;

    // 0x1816d881c: mov r14, r8
    r14 = v11536;

    // 0x1816d8821: shr r14, cl
    r14 = t179;

    // 0x1816d8824: mov ecx, edx
    rcx = t180;

    // 0x1816d8826: shr r14, cl
    r14 = t181;

    // 0x1816d882c: xor r14, r8
    r14 = t182;

    // 0x1816d882f: imul r14, rax
    r14 = t183;

    // 0x1816d8833: xor r14, r12
    r14 = t184;

    // 0x1816d8846: sete r8b
    r8 = t185;

    // 0x1816d8854: mov r14, r15
    r14 = v11527;

    // 0x1816d8857: xor r14, rax
    r14 = t186;

    // 0x1816d885a: imul r14, rax
    r14 = t187;

    // 0x1816d885e: mov rdx, r14
    rdx = v11625;

    // 0x1816d8861: shr rdx, 0x3c
    rdx = t188;

    // 0x1816d8865: mov r15, r14
    r15 = v11625;

    // 0x1816d886a: shr r15, cl
    r15 = t189;

    // 0x1816d886d: mov ecx, edx
    rcx = t190;

    // 0x1816d886f: shr r15, cl
    r15 = t191;

    // 0x1816d8872: xor r15, r14
    r15 = t192;

    // 0x1816d8875: imul r15, rax
    r15 = t193;

    // 0x1816d8879: xor r15, r12
    r15 = t194;

    // 0x1816d8889: mov rax, qword ptr [rbp - 0xb8]
    rax = v10165;

    // 0x1816d8890: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10230;

    // 0x1816d8897: lea rax, [rcx + rax]
    rax = t195;

    // 0x1816d889b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10554;

    // 0x1816d88ac: sete r15b
    r15 = t196;

    // 0x1816d88b0: and r15d, r8d
    r15 = t197;

    // 0x1816d88c0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9422;

    // 0x1816d88c4: xor rcx, rax
    rcx = t198;

    // 0x1816d88c7: imul rcx, rax
    rcx = t199;

    // 0x1816d88cb: mov rdx, rcx
    rdx = v11727;

    // 0x1816d88ce: shr rdx, 0x3c
    rdx = t200;

    // 0x1816d88d2: mov r14, rcx
    r14 = v11727;

    // 0x1816d88d5: mov rdi, rcx
    rdi = v11727;

    // 0x1816d88da: shr r14, cl
    r14 = t201;

    // 0x1816d88dd: mov ecx, edx
    rcx = t202;

    // 0x1816d88df: shr r14, cl
    r14 = t203;

    // 0x1816d88e2: xor r14, rdi
    r14 = t204;

    // 0x1816d88e5: imul r14, rax
    r14 = t205;

    // 0x1816d88e9: xor r14, r12
    r14 = t206;

    // 0x1816d88f0: mov rax, r14
    rax = v11774;

    // 0x1816d88f3: sub rax, r13
    rax = t207;

    // 0x1816d88f6: sub rax, rsi
    rax = v11794;

    // 0x1816d88f9: sub rax, r11
    rax = v11802;

    // 0x1816d88fc: sub rax, r10
    rax = v11810;

    // 0x1816d8909: add rcx, rax
    rcx = t208;

    // 0x1816d890c: add r13, qword ptr [rbp - 0x88]
    r13 = t209;

    // 0x1816d8913: add r13, rsi
    r13 = v11836;

    // 0x1816d8916: add r13, r11
    r13 = v11844;

    // 0x1816d8919: add r13, r10
    r13 = v11852;

    // 0x1816d8926: add rax, r13
    rax = t210;

    // 0x1816d892d: add rax, rcx
    rax = v11870;

    // 0x1816d8934: mov rax, qword ptr [rbp - 0xd0]
    rax = v9949;

    // 0x1816d894e: mov rcx, r9
    rcx = v11695;

    // 0x1816d8951: mov rax, qword ptr [rbp - 0x58]
    rax = v9476;

    // 0x1816d8955: sub rcx, rax
    rcx = t211;

    // 0x1816d8958: imul rcx, qword ptr [rbp - 0x28]
    rcx = v11942;

    // 0x1816d895d: add rcx, rax
    rcx = t212;

    // 0x1816d8960: mov rax, qword ptr [rbp - 0x68]
    rax = v9450;

    // 0x1816d8964: sub rax, rcx
    rax = t213;

    // 0x1816d8967: mov r14, qword ptr [rbp - 0x18]
    r14 = v11132;

    // 0x1816d896b: or r14, qword ptr [rbp - 0x10]
    r14 = v11306;

    // 0x1816d896f: mov rdx, r14
    rdx = v11974;

    // 0x1816d8976: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10009;

    // 0x1816d897d: sub rsi, rcx
    rsi = t214;

    // 0x1816d8980: add rcx, rdx
    rcx = v11954;

    // 0x1816d8983: sub rsi, rdx
    rsi = v11989;

    // 0x1816d8986: sub rax, rdx
    rax = v11964;

    // 0x1816d898e: add rcx, rsi
    rcx = v11997;

    // 0x1816d8991: sub rax, rsi
    rax = v12013;

    // 0x1816d8998: add rax, rcx
    rax = v12025;

    // 0x1816d89a4: mov rbx, r9
    rbx = v11695;

    // 0x1816d89aa: mov r8, r9
    r8 = v11695;

    // 0x1816d89bb: mov rcx, r13
    rcx = v12091;

    // 0x1816d89c9: mov r10, rdx
    r10 = v12104;

    // 0x1816d89db: add r10, rax
    r10 = v12117;

    // 0x1816d89de: mov rdi, r10
    rdi = v12132;

    // 0x1816d89e1: add r10, rcx
    r10 = v12097;

    // 0x1816d89fe: add r11, r10
    r11 = v12166;

    // 0x1816d8a0b: add r10, rax
    r10 = v12176;

    // 0x1816d8a1e: mov r12, r11
    r12 = v12168;

    // 0x1816d8a2d: or rcx, r15
    rcx = v12222;

    // 0x1816d8a34: mov rax, qword ptr [rbp - 0x48]
    rax = v9424;

    // 0x1816d8a38: imul rax, rcx
    rax = v12242;

    // 0x1816d8a3c: add rax, r9
    rax = v12244;

    // 0x1816d8a90: mov r8, rsi
    r8 = v12159;

    // 0x1816d8aa3: mov r13, qword ptr [rbp - 0xf0]
    r13 = v9140;

    // 0x1816d8aaa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11882;

    // 0x1816d8ab2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12248;

    // 0x1816d8abc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12045;

    // 0x1816d8aca: mov rcx, r10
    rcx = v12269;

    // 0x1816d8b27: mov r8, qword ptr [rbp - 0x40]
    r8 = v9331;

    // 0x1816d8b42: mov r9, qword ptr [rbp - 0x28]
    r9 = v10940;

    // 0x1816d8b46: imul rax, r9
    rax = v12589;

    // 0x1816d8b4d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9463;

    // 0x1816d8b54: sub rcx, rax
    rcx = t215;

    // 0x1816d8b5b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9528;

    // 0x1816d8b62: sub rsi, rax
    rsi = t216;

    // 0x1816d8b65: add rax, r14
    rax = v12603;

    // 0x1816d8b68: sub rsi, r14
    rsi = v12627;

    // 0x1816d8b6b: sub rcx, r14
    rcx = v12613;

    // 0x1816d8b6e: mov r12, qword ptr [rbp - 0x38]
    r12 = v11475;

    // 0x1816d8b76: add rax, rsi
    rax = v12635;

    // 0x1816d8b79: sub rcx, rsi
    rcx = v12651;

    // 0x1816d8b80: mov r14, r15
    r14 = v11709;

    // 0x1816d8b83: add rcx, rax
    rcx = v12665;

    // 0x1816d8b9a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9489;

    // 0x1816d8ba1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9225;

    // 0x1816d8ba5: sub rcx, rdi
    rcx = t217;

    // 0x1816d8ba8: sub rcx, rax
    rcx = t218;

    // 0x1816d8bab: mov rsi, rcx
    rsi = v12727;

    // 0x1816d8bb8: add rcx, rsi
    rcx = t219;

    // 0x1816d8bbb: imul rcx, qword ptr [rbp - 0x60]
    rcx = v12739;

    // 0x1816d8bd0: add rsi, rcx
    rsi = t220;

    // 0x1816d8bda: mov rcx, r13
    rcx = v12401;

    // 0x1816d8bee: mov rax, qword ptr [rbp - 0xd8]
    rax = v10761;

    // 0x1816d8c07: mov r8, r9
    r8 = v12597;

    // 0x1816d8c0a: or rax, r9
    rax = v12597;

    // 0x1816d8c0d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11132;

    // 0x1816d8c11: or rax, rbx
    rax = v12820;

    // 0x1816d8c1e: mov r9, qword ptr [rbp - 0x70]
    r9 = v9515;

    // 0x1816d8c29: imul rax, r9
    rax = v12844;

    // 0x1816d8c3a: mov r15, qword ptr [rbp - 0x10]
    r15 = v11306;

    // 0x1816d8c42: add r10, rdi
    r10 = v12884;

    // 0x1816d8c45: sub r9, rdi
    r9 = v12874;

    // 0x1816d8c52: add rdx, rsi
    rdx = v12904;

    // 0x1816d8c55: imul rdx, r8
    rdx = v12906;

    // 0x1816d8c6d: sub rsi, rax
    rsi = v12918;

    // 0x1816d8c81: sub rsi, rdi
    rsi = v12940;

    // 0x1816d8c91: mov r11, r12
    r11 = v12659;

    // 0x1816d8c98: or r11, r14
    r11 = v12685;

    // 0x1816d8c9f: add r9, r10
    r9 = v12888;

    // 0x1816d8ca9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v10571;

    // 0x1816d8cb0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v11161;

    // 0x1816d8ccb: lea r10, [r12 + r9]
    r10 = v13016;

    // 0x1816d8ccf: mov r15, qword ptr [rbp - 0x88]
    r15 = v9409;

    // 0x1816d8ce3: sub rbx, r15
    rbx = t221;

    // 0x1816d8ceb: mov r11, qword ptr [rbp - 0x30]
    r11 = v11774;

    // 0x1816d8cef: sub r11, r10
    r11 = t222;

    // 0x1816d8cf2: sub r11, rbx
    r11 = v13070;

    // 0x1816d8cff: add r10, r11
    r10 = t223;

    // 0x1816d8d02: add r12, r15
    r12 = t224;

    // 0x1816d8d05: add r12, r9
    r12 = v13096;

    // 0x1816d8d08: add r12, rbx
    r12 = v13104;

    // 0x1816d8d15: add r9, r12
    r9 = t225;

    // 0x1816d8d1c: add r9, r10
    r9 = v13122;

    // 0x1816d8d30: add r9, r15
    r9 = t226;

    // 0x1816d8d3a: add r13, qword ptr [rbp - 0x110]
    r13 = v9437;

    // 0x1816d8d41: sub rsi, r8
    rsi = v12962;

    // 0x1816d8d58: add rdx, rax
    rdx = v13204;

    // 0x1816d8d5b: add rdx, rdi
    rdx = v13212;

    // 0x1816d8d5e: add rdx, r8
    rdx = v13220;

    // 0x1816d8d61: add rdx, r9
    rdx = v13228;

    // 0x1816d8d71: add rax, qword ptr [rbp - 0x20]
    rax = t227;

    // 0x1816d8d75: mov r12, rcx
    r12 = v12788;

    // 0x1816d8d7f: pop rbp
    rbp = v9150;

    // 0x1803bc6de: mov rsp, r12
    rsp = v13262;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12416;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12437;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12687;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7587;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12769;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7775;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7872;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8037;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8158;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12997;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8680;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8778;

    // 0x18011fc38: mov rdi, rcx
    rdi = v13304;

    // 0x18011fc3b: movabs r8, 0x94d049bb133111eb
    r8 = 0x94d049bb133111eb;

    // 0x18011fc4a: mov r9, rdx
    r9 = v13306;

    // 0x18011fc4d: imul r9, r8
    r9 = 0x6d256758cc93324b;

    // 0x18011fc51: mov rdx, r9
    rdx = v13489;

    // 0x18011fc58: mov rcx, r9
    rcx = v13489;

    // 0x18011fc5f: mov rax, rdx
    rax = v13495;

    // 0x18011fc76: mov r10, qword ptr [rsp + 0x20]
    r10 = v13306;

    // 0x18011fc7b: xor rax, r10
    rax = 0x9986164ad711ae53;

    // 0x18011fca6: xor rbx, rcx
    rbx = 0x2059ea47db224737;

    // 0x18011fcc4: xor r14, rcx
    r14 = 0x6cc46a38a43496e2;

    // 0x18011fcdf: xor r15, rcx
    r15 = 0x7aaef037fdda0a50;

    // 0x18011fcf7: sub r12, rcx
    r12 = 0xa61544d54b49a14;

    // 0x18011fd0f: sub r13, rcx
    r13 = 0x94c83451bf64f448;

    // 0x18011fd27: sub rbp, rcx
    rbp = 0x8870961cfc642adc;

    // 0x18011fd2a: mov rcx, qword ptr [rdi + 0x10]
    rcx = 0x0;

    // 0x18011fd2e: mov rdx, qword ptr [rsp + 0x20]
    rdx = v13306;

    // 0x18011fd33: call r12
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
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
    *(uint8_t*)0x7fff001feee7 = t263;
    *(uint8_t*)0x7fff001feee6 = t264;
    *(uint8_t*)0x7fff001feee5 = t265;
    *(uint8_t*)0x7fff001feee4 = t266;
    *(uint8_t*)0x7fff001feee3 = t267;
    *(uint8_t*)0x7fff001feee2 = t268;
    *(uint8_t*)0x7fff001feee1 = t269;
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
    *(uint8_t*)0x7fff001feeff = t270;
    *(uint8_t*)0x7fff001feefe = t271;
    *(uint8_t*)0x7fff001feefd = t272;
    *(uint8_t*)0x7fff001feefc = t273;
    *(uint8_t*)0x7fff001feefb = t274;
    *(uint8_t*)0x7fff001feefa = t275;
    *(uint8_t*)0x7fff001feef9 = t276;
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
    *(uint8_t*)0x7fff001fef0f = t277;
    *(uint8_t*)0x7fff001fef0e = t278;
    *(uint8_t*)0x7fff001fef0d = t279;
    *(uint8_t*)0x7fff001fef0c = t280;
    *(uint8_t*)0x7fff001fef0b = t281;
    *(uint8_t*)0x7fff001fef0a = t282;
    *(uint8_t*)0x7fff001fef09 = t283;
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
    *(uint8_t*)0x7fff001fef37 = t284;
    *(uint8_t*)0x7fff001fef36 = t285;
    *(uint8_t*)0x7fff001fef35 = t286;
    *(uint8_t*)0x7fff001fef34 = t287;
    *(uint8_t*)0x7fff001fef33 = t288;
    *(uint8_t*)0x7fff001fef32 = t289;
    *(uint8_t*)0x7fff001fef31 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef7f = t298;
    *(uint8_t*)0x7fff001fef7e = t299;
    *(uint8_t*)0x7fff001fef7d = t300;
    *(uint8_t*)0x7fff001fef7c = t301;
    *(uint8_t*)0x7fff001fef7b = t302;
    *(uint8_t*)0x7fff001fef7a = t303;
    *(uint8_t*)0x7fff001fef79 = t304;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t305;
    *(uint8_t*)0x7fff001fefbe = t306;
    *(uint8_t*)0x7fff001fefbd = t307;
    *(uint8_t*)0x7fff001fefbc = t308;
    *(uint8_t*)0x7fff001fefbb = t309;
    *(uint8_t*)0x7fff001fefba = t310;
    *(uint8_t*)0x7fff001fefb9 = t311;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803db6e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810c743f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810c7450: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181508b86: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181508ba1: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x181508bc7: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x181508c5c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2c9049964ac233b8;

    // 0x181508c70: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x181508c88: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0x95bcdfc;

    // 0x181508c9e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2971;

    // 0x181508cac: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x65aab14422da138;

    // 0x181508cbb: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x181508cfb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x149b785da84474e0;

    // 0x181508d06: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x181508d28: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8ab37d65d0b188f6;

    // 0x181508d32: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3237;

    // 0x181508d42: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xc63f2ba57d1617ec;

    // 0x181508d48: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3269;

    // 0x181508d59: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xc63f2ba57d1617eb;

    // 0x181508d63: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3299;

    // 0x181508d91: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3369;

    // 0x181508daa: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t312;
    *(uint8_t*)0x7fff001fedae = t313;
    *(uint8_t*)0x7fff001fedad = t314;
    *(uint8_t*)0x7fff001fedac = t315;
    *(uint8_t*)0x7fff001fedab = t316;
    *(uint8_t*)0x7fff001fedaa = t317;
    *(uint8_t*)0x7fff001feda9 = t318;
    *(uint64_t*)0x7fff001feda8 = v3399;

    // 0x181508db9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t319;
    *(uint8_t*)0x7fff001feda6 = t320;
    *(uint8_t*)0x7fff001feda5 = t321;
    *(uint8_t*)0x7fff001feda4 = t322;
    *(uint8_t*)0x7fff001feda3 = t323;
    *(uint8_t*)0x7fff001feda2 = t324;
    *(uint8_t*)0x7fff001feda1 = t325;
    *(uint64_t*)0x7fff001feda0 = v3418;

    // 0x181508dc7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3445;

    // 0x181508dce: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x181508dda: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t326;
    *(uint8_t*)0x7fff001fee0e = t327;
    *(uint8_t*)0x7fff001fee0d = t328;
    *(uint8_t*)0x7fff001fee0c = t329;
    *(uint8_t*)0x7fff001fee0b = t330;
    *(uint8_t*)0x7fff001fee0a = t331;
    *(uint8_t*)0x7fff001fee09 = t332;
    *(uint64_t*)0x7fff001fee08 = v3469;

    // 0x181508de3: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3482;

    // 0x181508dec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v3495;

    // 0x181508df8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t340;
    *(uint8_t*)0x7fff001fedbe = t341;
    *(uint8_t*)0x7fff001fedbd = t342;
    *(uint8_t*)0x7fff001fedbc = t343;
    *(uint8_t*)0x7fff001fedbb = t344;
    *(uint8_t*)0x7fff001fedba = t345;
    *(uint8_t*)0x7fff001fedb9 = t346;
    *(uint64_t*)0x7fff001fedb8 = v3508;

    // 0x181508e04: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t347;
    *(uint8_t*)0x7fff001fed4e = t348;
    *(uint8_t*)0x7fff001fed4d = t349;
    *(uint8_t*)0x7fff001fed4c = t350;
    *(uint8_t*)0x7fff001fed4b = t351;
    *(uint8_t*)0x7fff001fed4a = t352;
    *(uint8_t*)0x7fff001fed49 = t353;
    *(uint64_t*)0x7fff001fed48 = v3521;

    // 0x181508e13: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v3534;

    // 0x181508e2a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v3549;

    // 0x181508e39: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t368;
    *(uint8_t*)0x7fff001fed3e = t369;
    *(uint8_t*)0x7fff001fed3d = t370;
    *(uint8_t*)0x7fff001fed3c = t371;
    *(uint8_t*)0x7fff001fed3b = t372;
    *(uint8_t*)0x7fff001fed3a = t373;
    *(uint8_t*)0x7fff001fed39 = t374;
    *(uint64_t*)0x7fff001fed38 = v3562;

    // 0x181508e48: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t375;
    *(uint8_t*)0x7fff001fed26 = t376;
    *(uint8_t*)0x7fff001fed25 = t377;
    *(uint8_t*)0x7fff001fed24 = t378;
    *(uint8_t*)0x7fff001fed23 = t379;
    *(uint8_t*)0x7fff001fed22 = t380;
    *(uint8_t*)0x7fff001fed21 = t381;
    *(uint64_t*)0x7fff001fed20 = v3575;

    // 0x181508e57: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3588;

    // 0x181508e68: mov qword ptr [rax + r11], rbx
    *(uint8_t*)0x7fff001fedf7 = t368;
    *(uint8_t*)0x7fff001fedf6 = t369;
    *(uint8_t*)0x7fff001fedf5 = t370;
    *(uint8_t*)0x7fff001fedf4 = t371;
    *(uint8_t*)0x7fff001fedf3 = t372;
    *(uint8_t*)0x7fff001fedf2 = t373;
    *(uint8_t*)0x7fff001fedf1 = t374;
    *(uint64_t*)0x7fff001fedf0 = v3562;

    // 0x181508ee5: mov qword ptr [rbx + rcx], r11
    *(uint64_t*)0x7fff001fedf0 = v3728;

    // 0x181508f34: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001fedf0 = v3822;

    // 0x181508f97: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedf0 = v3944;

    // 0x181509016: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fedf0 = v4080;

    // 0x181509082: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedf0 = v4212;

    // 0x1815090e2: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedf0 = v4320;

    // 0x181509142: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedf0 = v4428;

    // 0x18150918b: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fedf7 = t382;
    *(uint8_t*)0x7fff001fedf6 = t383;
    *(uint8_t*)0x7fff001fedf5 = t384;
    *(uint8_t*)0x7fff001fedf4 = t385;
    *(uint8_t*)0x7fff001fedf3 = t386;
    *(uint8_t*)0x7fff001fedf2 = t387;
    *(uint8_t*)0x7fff001fedf1 = t388;
    *(uint64_t*)0x7fff001fedf0 = v4519;

    // 0x1815091d1: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fedf0 = v3547;

    // 0x1815091d5: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3547;

    // 0x1815091e8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdf28e6bb272f445d;

    // 0x1815091ee: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4651;

    // 0x1815091ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdf28e6bb272f445e;

    // 0x181509257: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4723;

    // 0x1815092ea: mov qword ptr [rax + rbx], r14
    *(uint64_t*)0x7fff001fedf0 = v4899;

    // 0x18150938e: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001fedf0 = v4981;

    // 0x1815093b5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5179;

    // 0x1815093e5: mov ecx, esi
    *(bytes<0>*)<sym> = t389;

    // 0x181509414: mov ecx, esi
    *(bytes<0>*)<sym> = t390;

    // 0x181509453: mov ecx, esi
    *(bytes<0>*)<sym> = t391;

    // 0x181509492: mov ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x1815094db: mov ecx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x1815094f6: cmp r15, rax
    *(bytes<0>*)<sym> = t394;

    // 0x181509530: and edi, r14d
    *(bytes<0>*)<sym> = t395;

    // 0x181509533: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t400;
    *(uint8_t*)0x7fff001fed5a = t401;
    *(uint8_t*)0x7fff001fed59 = t402;
    *(uint64_t*)0x7fff001fed58 = v5646;

    // 0x1815095da: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5840;

    // 0x18150962d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb0a00b7176f6fc25;

    // 0x181509638: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5954;

    // 0x181509671: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6015;

    // 0x18150967f: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v6044;

    // 0x1815096c2: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1815096fb: mov ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x18150973a: mov ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x18150977f: mov ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1815097b4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t407;
    *(uint8_t*)0x7fff001fee16 = t408;
    *(uint8_t*)0x7fff001fee15 = t409;
    *(uint8_t*)0x7fff001fee14 = t410;
    *(uint8_t*)0x7fff001fee13 = t411;
    *(uint8_t*)0x7fff001fee12 = t412;
    *(uint8_t*)0x7fff001fee11 = t413;
    *(uint64_t*)0x7fff001fee10 = v6149;

    // 0x1815097bb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6421;

    // 0x181509806: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6518;

    // 0x181509815: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6547;

    // 0x181509857: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6391;

    // 0x18150991e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6859;

    // 0x181509972: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x187bad90133d328b;

    // 0x1815099e6: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7019;

    // 0x1815099ed: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v7129;

    // 0x181509a58: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7222;

    // 0x181509a69: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7242;

    // 0x181509a7a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7262;

    // 0x181509a9b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7311;

    // 0x181509aba: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t421;
    *(uint8_t*)0x7fff001fedc6 = t422;
    *(uint8_t*)0x7fff001fedc5 = t423;
    *(uint8_t*)0x7fff001fedc4 = t424;
    *(uint8_t*)0x7fff001fedc3 = t425;
    *(uint8_t*)0x7fff001fedc2 = t426;
    *(uint8_t*)0x7fff001fedc1 = t427;
    *(uint64_t*)0x7fff001fedc0 = v7360;

    // 0x181509aff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v7425;

    // 0x181509b14: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7349;

    // 0x181509b1b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t435;
    *(uint8_t*)0x7fff001feda6 = t436;
    *(uint8_t*)0x7fff001feda5 = t437;
    *(uint8_t*)0x7fff001feda4 = t438;
    *(uint8_t*)0x7fff001feda3 = t439;
    *(uint8_t*)0x7fff001feda2 = t440;
    *(uint8_t*)0x7fff001feda1 = t441;
    *(uint64_t*)0x7fff001feda0 = v7463;

    // 0x181509bf7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7576;

    // 0x181509d98: cmp r10, r14
    *(bytes<0>*)<sym> = 0xfffffdff5f7de000;

    // 0x181509da2: cmp r14, r15
    *(bytes<0>*)<sym> = 0x1c2d861b010;

    // 0x181509db0: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v8289;

    // 0x181509dba: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t449;
    *(uint8_t*)0x7fff001fee7e = t450;
    *(uint8_t*)0x7fff001fee7d = t451;
    *(uint8_t*)0x7fff001fee7c = t452;
    *(uint8_t*)0x7fff001fee7b = t453;
    *(uint8_t*)0x7fff001fee7a = t454;
    *(uint8_t*)0x7fff001fee79 = t455;
    *(uint64_t*)0x7fff001fee78 = v8302;

    // 0x181509dc2: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t456;
    *(uint8_t*)0x7fff001feebe = t457;
    *(uint8_t*)0x7fff001feebd = t458;
    *(uint8_t*)0x7fff001feebc = t459;
    *(uint8_t*)0x7fff001feebb = t460;
    *(uint8_t*)0x7fff001feeba = t461;
    *(uint8_t*)0x7fff001feeb9 = t462;
    *(uint64_t*)0x7fff001feeb8 = v8315;

    // 0x181509dcd: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t463;
    *(uint8_t*)0x7fff001feec6 = t464;
    *(uint8_t*)0x7fff001feec5 = t465;
    *(uint8_t*)0x7fff001feec4 = t466;
    *(uint8_t*)0x7fff001feec3 = t467;
    *(uint8_t*)0x7fff001feec2 = t468;
    *(uint8_t*)0x7fff001feec1 = t469;
    *(uint64_t*)0x7fff001feec0 = v8328;

    // 0x181509dd4: mov qword ptr [r14 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t470;
    *(uint8_t*)0x7fff001feefe = t471;
    *(uint8_t*)0x7fff001feefd = t472;
    *(uint8_t*)0x7fff001feefc = t473;
    *(uint8_t*)0x7fff001feefb = t474;
    *(uint8_t*)0x7fff001feefa = t475;
    *(uint8_t*)0x7fff001feef9 = t476;
    *(uint64_t*)0x7fff001feef8 = v7587;

    // 0x181509ddb: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t477;
    *(uint8_t*)0x7fff001fef0e = t478;
    *(uint8_t*)0x7fff001fef0d = t479;
    *(uint8_t*)0x7fff001fef0c = t480;
    *(uint8_t*)0x7fff001fef0b = t481;
    *(uint8_t*)0x7fff001fef0a = t482;
    *(uint8_t*)0x7fff001fef09 = t483;
    *(uint64_t*)0x7fff001fef08 = v7631;

    // 0x181509de2: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t484;
    *(uint8_t*)0x7fff001fef36 = t485;
    *(uint8_t*)0x7fff001fef35 = t486;
    *(uint8_t*)0x7fff001fef34 = t487;
    *(uint8_t*)0x7fff001fef33 = t488;
    *(uint8_t*)0x7fff001fef32 = t489;
    *(uint8_t*)0x7fff001fef31 = t490;
    *(uint64_t*)0x7fff001fef30 = v7775;

    // 0x181509de9: mov qword ptr [r14 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7872;

    // 0x181509df0: mov qword ptr [r14 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t491;
    *(uint8_t*)0x7fff001fef66 = t492;
    *(uint8_t*)0x7fff001fef65 = t493;
    *(uint8_t*)0x7fff001fef64 = t494;
    *(uint8_t*)0x7fff001fef63 = t495;
    *(uint8_t*)0x7fff001fef62 = t496;
    *(uint8_t*)0x7fff001fef61 = t497;
    *(uint64_t*)0x7fff001fef60 = v8037;

    // 0x181509dfa: mov qword ptr [r14 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t498;
    *(uint8_t*)0x7fff001fef7e = t499;
    *(uint8_t*)0x7fff001fef7d = t500;
    *(uint8_t*)0x7fff001fef7c = t501;
    *(uint8_t*)0x7fff001fef7b = t502;
    *(uint8_t*)0x7fff001fef7a = t503;
    *(uint8_t*)0x7fff001fef79 = t504;
    *(uint64_t*)0x7fff001fef78 = v8158;

    // 0x181509e90: mov qword ptr [r11 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v8568;

    // 0x181509ef8: mov qword ptr [r11 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t505;
    *(uint8_t*)0x7fff001fefbe = t506;
    *(uint8_t*)0x7fff001fefbd = t507;
    *(uint8_t*)0x7fff001fefbc = t508;
    *(uint8_t*)0x7fff001fefbb = t509;
    *(uint8_t*)0x7fff001fefba = t510;
    *(uint8_t*)0x7fff001fefb9 = t511;
    *(uint64_t*)0x7fff001fefb8 = v8680;

    // 0x181509f23: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xa9a4ae1610;

    // 0x181509f45: mov qword ptr [r11 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8778;

    // 0x181509fb3: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8892;

    // 0x181509fe8: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8947;

    // 0x1816d8021: push rbp
    *(uint8_t*)0x7fff001fee37 = t512;
    *(uint8_t*)0x7fff001fee36 = t513;
    *(uint8_t*)0x7fff001fee35 = t514;
    *(uint8_t*)0x7fff001fee34 = t515;
    *(uint8_t*)0x7fff001fee33 = t516;
    *(uint8_t*)0x7fff001fee32 = t517;
    *(uint8_t*)0x7fff001fee31 = t518;
    *(uint64_t*)0x7fff001fee30 = v9150;

    // 0x1816d803e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeade343de361dc87;

    // 0x1816d8051: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeade343de361dc88;

    // 0x1816d805a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9210;

    // 0x1816d8080: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v9225;

    // 0x1816d80ba: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4ac26c0803419eb9;

    // 0x1816d80cd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4ac26c0803419eba;

    // 0x1816d80d7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9333;

    // 0x1816d80f2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0xa6;
    *(uint8_t*)0x7fff001fedf6 = 0x8d;
    *(uint8_t*)0x7fff001fedf5 = 0xa4;
    *(uint8_t*)0x7fff001fedf4 = 0x4e;
    *(uint8_t*)0x7fff001fedf3 = 0x46;
    *(uint8_t*)0x7fff001fedf2 = 0xf0;
    *(uint8_t*)0x7fff001fedf1 = 0x38;
    *(uint64_t*)0x7fff001fedf0 = v9331;

    // 0x1816d80fc: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9372;

    // 0x1816d8114: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v9409;

    // 0x1816d8125: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t526;
    *(uint8_t*)0x7fff001fedee = t527;
    *(uint8_t*)0x7fff001feded = t528;
    *(uint8_t*)0x7fff001fedec = t529;
    *(uint8_t*)0x7fff001fedeb = t530;
    *(uint8_t*)0x7fff001fedea = t531;
    *(uint8_t*)0x7fff001fede9 = t532;
    *(uint64_t*)0x7fff001fede8 = v9424;

    // 0x1816d812e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v9437;

    // 0x1816d813a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v9450;

    // 0x1816d8146: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t540;
    *(uint8_t*)0x7fff001fed36 = t541;
    *(uint8_t*)0x7fff001fed35 = t542;
    *(uint8_t*)0x7fff001fed34 = t543;
    *(uint8_t*)0x7fff001fed33 = t544;
    *(uint8_t*)0x7fff001fed32 = t545;
    *(uint8_t*)0x7fff001fed31 = t546;
    *(uint64_t*)0x7fff001fed30 = v9463;

    // 0x1816d8155: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t547;
    *(uint8_t*)0x7fff001fedde = t548;
    *(uint8_t*)0x7fff001feddd = t549;
    *(uint8_t*)0x7fff001feddc = t550;
    *(uint8_t*)0x7fff001feddb = t551;
    *(uint8_t*)0x7fff001fedda = t552;
    *(uint8_t*)0x7fff001fedd9 = t553;
    *(uint64_t*)0x7fff001fedd8 = v9476;

    // 0x1816d8161: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t554;
    *(uint8_t*)0x7fff001fed2e = t555;
    *(uint8_t*)0x7fff001fed2d = t556;
    *(uint8_t*)0x7fff001fed2c = t557;
    *(uint8_t*)0x7fff001fed2b = t558;
    *(uint8_t*)0x7fff001fed2a = t559;
    *(uint8_t*)0x7fff001fed29 = t560;
    *(uint64_t*)0x7fff001fed28 = v9489;

    // 0x1816d8170: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v9502;

    // 0x1816d817c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9515;

    // 0x1816d8188: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t561;
    *(uint8_t*)0x7fff001fed3e = t562;
    *(uint8_t*)0x7fff001fed3d = t563;
    *(uint8_t*)0x7fff001fed3c = t564;
    *(uint8_t*)0x7fff001fed3b = t565;
    *(uint8_t*)0x7fff001fed3a = t566;
    *(uint8_t*)0x7fff001fed39 = t567;
    *(uint64_t*)0x7fff001fed38 = v9528;

    // 0x1816d81c6: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9140;

    // 0x1816d8211: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9541;

    // 0x1816d822c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x8a;

    // 0x1816d8246: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0xf3;
    *(uint8_t*)0x7fff001fede5 = 0xa4;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0x63;
    *(uint8_t*)0x7fff001fede2 = 0x1c;
    *(uint8_t*)0x7fff001fede1 = 0xd9;
    *(uint64_t*)0x7fff001fede0 = v9751;

    // 0x1816d8257: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xf1;
    *(uint8_t*)0x7fff001fed96 = 0xcd;
    *(uint8_t*)0x7fff001fed95 = 0x79;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0x25;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v9666;

    // 0x1816d826b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0x6a;
    *(uint8_t*)0x7fff001fed53 = 0xf4;
    *(uint8_t*)0x7fff001fed52 = 0x2d;
    *(uint8_t*)0x7fff001fed51 = 0x9e;
    *(uint64_t*)0x7fff001fed50 = v9802;

    // 0x1816d8275: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t568;
    *(uint8_t*)0x7fff001fee06 = t569;
    *(uint8_t*)0x7fff001fee05 = t570;
    *(uint8_t*)0x7fff001fee04 = t571;
    *(uint8_t*)0x7fff001fee03 = t572;
    *(uint8_t*)0x7fff001fee02 = t573;
    *(uint8_t*)0x7fff001fee01 = t574;
    *(uint64_t*)0x7fff001fee00 = v9422;

    // 0x1816d82d8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xcb;
    *(uint8_t*)0x7fff001fed66 = 0xed;
    *(uint8_t*)0x7fff001fed65 = 0x78;
    *(uint8_t*)0x7fff001fed64 = 0x43;
    *(uint8_t*)0x7fff001fed63 = 0x81;
    *(uint8_t*)0x7fff001fed62 = 0x25;
    *(uint8_t*)0x7fff001fed61 = 0xae;
    *(uint64_t*)0x7fff001fed60 = v9949;

    // 0x1816d82f1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9971;

    // 0x1816d835b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10092;

    // 0x1816d835f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10009;

    // 0x1816d837e: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d838f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10165;

    // 0x1816d83c9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t575;
    *(uint8_t*)0x7fff001fed86 = t576;
    *(uint8_t*)0x7fff001fed85 = t577;
    *(uint8_t*)0x7fff001fed84 = t578;
    *(uint8_t*)0x7fff001fed83 = t579;
    *(uint8_t*)0x7fff001fed82 = t580;
    *(uint8_t*)0x7fff001fed81 = t581;
    *(uint64_t*)0x7fff001fed80 = v10230;

    // 0x1816d84dd: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10554;

    // 0x1816d84ea: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xd8;
    *(uint8_t*)0x7fff001fed4e = 0x9c;
    *(uint8_t*)0x7fff001fed4d = 0x6b;
    *(uint8_t*)0x7fff001fed4c = 0x50;
    *(uint8_t*)0x7fff001fed4b = 0x6c;
    *(uint8_t*)0x7fff001fed4a = 0x45;
    *(uint8_t*)0x7fff001fed49 = 0xbe;
    *(uint64_t*)0x7fff001fed48 = v10571;

    // 0x1816d8546: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa4d13f01b825eb1d;

    // 0x1816d8589: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10761;

    // 0x1816d8623: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10940;

    // 0x1816d8674: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v11027;

    // 0x1816d8694: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf2d7011d73503165;

    // 0x1816d86c9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11132;

    // 0x1816d86d7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xc4;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x73;
    *(uint8_t*)0x7fff001fed69 = 0x71;
    *(uint64_t*)0x7fff001fed68 = v11161;

    // 0x1816d8756: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11306;

    // 0x1816d879b: mov ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1816d87cd: mov ecx, edx
    *(bytes<0>*)<sym> = t583;

    // 0x1816d87e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11475;

    // 0x1816d87f7: cmp r8, rax
    *(bytes<0>*)<sym> = t584;

    // 0x1816d8824: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1816d8843: cmp r14, rax
    *(bytes<0>*)<sym> = t586;

    // 0x1816d886d: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1816d8886: cmp r15, rax
    *(bytes<0>*)<sym> = t588;

    // 0x1816d88b0: and r15d, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x1816d88dd: mov ecx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1816d88ec: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t591;
    *(uint8_t*)0x7fff001fee06 = t592;
    *(uint8_t*)0x7fff001fee05 = t593;
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint8_t*)0x7fff001fee03 = t595;
    *(uint8_t*)0x7fff001fee02 = t596;
    *(uint8_t*)0x7fff001fee01 = t597;
    *(uint64_t*)0x7fff001fee00 = v11774;

    // 0x1816d8930: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t598;
    *(uint8_t*)0x7fff001fee16 = t599;
    *(uint8_t*)0x7fff001fee15 = t600;
    *(uint8_t*)0x7fff001fee14 = t601;
    *(uint8_t*)0x7fff001fee13 = t602;
    *(uint8_t*)0x7fff001fee12 = t603;
    *(uint8_t*)0x7fff001fee11 = t604;
    *(uint64_t*)0x7fff001fee10 = v11882;

    // 0x1816d8942: sub qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t526;
    *(uint8_t*)0x7fff001fedee = t527;
    *(uint8_t*)0x7fff001feded = t528;
    *(uint8_t*)0x7fff001fedec = t529;
    *(uint8_t*)0x7fff001fedeb = t530;
    *(uint8_t*)0x7fff001fedea = t531;
    *(uint8_t*)0x7fff001fede9 = t532;
    *(uint64_t*)0x7fff001fede8 = v9424;

    // 0x1816d899b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t605;
    *(uint8_t*)0x7fff001fedce = t606;
    *(uint8_t*)0x7fff001fedcd = t607;
    *(uint8_t*)0x7fff001fedcc = t608;
    *(uint8_t*)0x7fff001fedcb = t609;
    *(uint8_t*)0x7fff001fedca = t610;
    *(uint8_t*)0x7fff001fedc9 = t611;
    *(uint64_t*)0x7fff001fedc8 = v12045;

    // 0x1816d89d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12117;

    // 0x1816d8a30: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12224;

    // 0x1816d8a3f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v12248;

    // 0x1816d8a5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d8a99: cmp qword ptr [rbp - 0x58], rdi
    *(bytes<0>*)<sym> = v12117;

    // 0x1816d8aa0: cmp rsi, rdi
    *(bytes<0>*)<sym> = v12159;

    // 0x1816d8aae: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v12403;

    // 0x1816d8ab6: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t626;
    *(uint8_t*)0x7fff001fee7e = t627;
    *(uint8_t*)0x7fff001fee7d = t628;
    *(uint8_t*)0x7fff001fee7c = t629;
    *(uint8_t*)0x7fff001fee7b = t630;
    *(uint8_t*)0x7fff001fee7a = t631;
    *(uint8_t*)0x7fff001fee79 = t632;
    *(uint64_t*)0x7fff001fee78 = v12416;

    // 0x1816d8ac0: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t633;
    *(uint8_t*)0x7fff001feebe = t634;
    *(uint8_t*)0x7fff001feebd = t635;
    *(uint8_t*)0x7fff001feebc = t636;
    *(uint8_t*)0x7fff001feebb = t637;
    *(uint8_t*)0x7fff001feeba = t638;
    *(uint8_t*)0x7fff001feeb9 = t639;
    *(uint64_t*)0x7fff001feeb8 = v12437;

    // 0x1816d8aee: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xfffffff9d07842bf;

    // 0x1816d8b0b: cmp r12, r11
    *(bytes<0>*)<sym> = 0x320008172;

    // 0x1816d8b86: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0xd4;
    *(uint8_t*)0x7fff001feec6 = 0x99;
    *(uint8_t*)0x7fff001feec5 = 0x8f;
    *(uint8_t*)0x7fff001feec4 = 0xcb;
    *(uint8_t*)0x7fff001feec3 = 0x20;
    *(uint8_t*)0x7fff001feec2 = 0x93;
    *(uint8_t*)0x7fff001feec1 = 0xe9;
    *(uint64_t*)0x7fff001feec0 = v12687;

    // 0x1816d8bd3: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t640;
    *(uint8_t*)0x7fff001fef0e = t641;
    *(uint8_t*)0x7fff001fef0d = t642;
    *(uint8_t*)0x7fff001fef0c = t643;
    *(uint8_t*)0x7fff001fef0b = t644;
    *(uint8_t*)0x7fff001fef0a = t645;
    *(uint8_t*)0x7fff001fef09 = t646;
    *(uint64_t*)0x7fff001fef08 = v12769;

    // 0x1816d8ca2: mov qword ptr [rcx + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v12997;

    // 0x1816d8d1f: mov qword ptr [rcx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v13134;

    // 0x1816d8d33: mov qword ptr [rcx + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t654;
    *(uint8_t*)0x7fff001fefe6 = t655;
    *(uint8_t*)0x7fff001fefe5 = t656;
    *(uint8_t*)0x7fff001fefe4 = t657;
    *(uint8_t*)0x7fff001fefe3 = t658;
    *(uint8_t*)0x7fff001fefe2 = t659;
    *(uint8_t*)0x7fff001fefe1 = t660;
    *(uint64_t*)0x7fff001fefe0 = v13155;

    // 0x1803bc6e1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x1803bc6e6;

    // 0x1803bc6ee: call 0x18011fc28
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x1803bc6f3;

    // 0x18011fc28: push r15
    *(uint8_t*)0x7fff001feff7 = t661;
    *(uint8_t*)0x7fff001feff6 = t662;
    *(uint8_t*)0x7fff001feff5 = t663;
    *(uint8_t*)0x7fff001feff4 = t664;
    *(uint8_t*)0x7fff001feff3 = t665;
    *(uint8_t*)0x7fff001feff2 = t666;
    *(uint8_t*)0x7fff001feff1 = t667;
    *(uint64_t*)0x7fff001feff0 = v13312;

    // 0x18011fc2a: push r14
    *(uint8_t*)0x7fff001fefef = t668;
    *(uint8_t*)0x7fff001fefee = t669;
    *(uint8_t*)0x7fff001fefed = t670;
    *(uint8_t*)0x7fff001fefec = t671;
    *(uint8_t*)0x7fff001fefeb = t672;
    *(uint8_t*)0x7fff001fefea = t673;
    *(uint8_t*)0x7fff001fefe9 = t674;
    *(uint64_t*)0x7fff001fefe8 = v13316;

    // 0x18011fc2c: push r13
    *(uint8_t*)0x7fff001fefe7 = t675;
    *(uint8_t*)0x7fff001fefe6 = t676;
    *(uint8_t*)0x7fff001fefe5 = t677;
    *(uint8_t*)0x7fff001fefe4 = t678;
    *(uint8_t*)0x7fff001fefe3 = t679;
    *(uint8_t*)0x7fff001fefe2 = t680;
    *(uint8_t*)0x7fff001fefe1 = t681;
    *(uint64_t*)0x7fff001fefe0 = v13336;

    // 0x18011fc2e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13326;

    // 0x18011fc30: push rsi
    *(uint8_t*)0x7fff001fefd7 = t682;
    *(uint8_t*)0x7fff001fefd6 = t683;
    *(uint8_t*)0x7fff001fefd5 = t684;
    *(uint8_t*)0x7fff001fefd4 = t685;
    *(uint8_t*)0x7fff001fefd3 = t686;
    *(uint8_t*)0x7fff001fefd2 = t687;
    *(uint8_t*)0x7fff001fefd1 = t688;
    *(uint64_t*)0x7fff001fefd0 = v13332;

    // 0x18011fc31: push rdi
    *(uint8_t*)0x7fff001fefcf = t689;
    *(uint8_t*)0x7fff001fefce = t690;
    *(uint8_t*)0x7fff001fefcd = t691;
    *(uint8_t*)0x7fff001fefcc = t692;
    *(uint8_t*)0x7fff001fefcb = t693;
    *(uint8_t*)0x7fff001fefca = t694;
    *(uint8_t*)0x7fff001fefc9 = t695;
    *(uint64_t*)0x7fff001fefc8 = v13290;

    // 0x18011fc32: push rbp
    *(uint8_t*)0x7fff001fefc7 = t696;
    *(uint8_t*)0x7fff001fefc6 = t697;
    *(uint8_t*)0x7fff001fefc5 = t698;
    *(uint8_t*)0x7fff001fefc4 = t699;
    *(uint8_t*)0x7fff001fefc3 = t700;
    *(uint8_t*)0x7fff001fefc2 = t701;
    *(uint8_t*)0x7fff001fefc1 = t702;
    *(uint64_t*)0x7fff001fefc0 = v13346;

    // 0x18011fc33: push rbx
    *(uint8_t*)0x7fff001fefbf = t703;
    *(uint8_t*)0x7fff001fefbe = t704;
    *(uint8_t*)0x7fff001fefbd = t705;
    *(uint8_t*)0x7fff001fefbc = t706;
    *(uint8_t*)0x7fff001fefbb = t707;
    *(uint8_t*)0x7fff001fefba = t708;
    *(uint8_t*)0x7fff001fefb9 = t709;
    *(uint64_t*)0x7fff001fefb8 = v13324;

    // 0x18011fc45: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = 0xd4;
    *(uint8_t*)0x7fff001fefb6 = 0x99;
    *(uint8_t*)0x7fff001fefb5 = 0x8f;
    *(uint8_t*)0x7fff001fefb4 = 0xcb;
    *(uint8_t*)0x7fff001fefb3 = 0x20;
    *(uint8_t*)0x7fff001fefb2 = 0x93;
    *(uint8_t*)0x7fff001fefb1 = 0xe9;
    *(uint64_t*)0x7fff001fefb0 = v13306;

    // 0x18011fc65: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18011fd33: call r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x11;
    *(uint8_t*)0x7fff001fef89 = 0xfd;
    *(uint64_t*)0x7fff001fef88 = 0x18011fd36;

    // 0xa61544d54b4a822: add byte ptr [rax], al
    *(uint8_t*)0x9986164ad711ae53 = 0x98;
```
