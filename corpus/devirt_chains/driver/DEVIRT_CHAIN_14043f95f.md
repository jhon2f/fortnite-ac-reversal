# Devirtualized pseudocode — chain driver_14043f95f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f95f` |
| seed | `0xe8121df0b80c0b23` |
| insns_emulated | `3850` |
| expected_insns | `1150` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6463 |
| stmts after lifting | 2535 |
| constant-only writes before fold | 1404 |
| constant-only writes after fold  | 1404 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 851 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c57
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3351 * v3137)
    t3 = (v3368 * v3137)
    t4 = zext<?>(v3385)
    t5 = concat(extract<63:8>(v3386), 0x1)
    t6 = (v3397 + v3353)
    t7 = zext<?>(v4216)
    t8 = zext<?>(v4225)
    t9 = zext<?>(v4240)
   t10 = zext<?>(v4249)
   t11 = zext<?>(v4258)
   t12 = zext<?>(v4271)
   t13 = (v6279 ^ v6281)
   t14 = (v6283 * v6281)
   t15 = (v6294 >> 0x3c)
   t16 = (v6303 >> 0x20)
   t17 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
   t18 = (v6312 ^ v6290)
   t19 = (v6329 * v6281)
   t20 = (v6342 ^ v6340)
   t21 = (v6344 * v6340)
   t22 = (v6355 >> 0x3c)
   t23 = (v6364 >> 0x20)
   t24 = (v6366 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
   t25 = (v6373 ^ v6351)
   t26 = (v6380 * v6340)
   t27 = (v6387 ^ v6336)
   t28 = (v6400 ^ v6398)
   t29 = (v6402 * v6398)
   t30 = (v6413 >> 0x3c)
   t31 = (v6422 >> 0x20)
   t32 = (v6424 >> (zext<64>(extract<7:0>(v6415)) & 0x3f))
   t33 = (v6438 ^ v6391)
   t34 = (v6431 ^ v6409)
   t35 = (v6447 * v6398)
   t36 = (v6454 ^ v6336)
   t37 = (v6465 ^ v6458)
   t38 = (v6467 | v6440)
   t39 = (v6483 ^ v6481)
   t40 = (v6485 * v6481)
   t41 = (v6496 >> 0x3c)
   t42 = (v6505 >> 0x20)
   t43 = (v6507 >> (zext<64>(extract<7:0>(v6498)) & 0x3f))
   t44 = (v6514 ^ v6492)
   t45 = (v6521 * v6481)
   t46 = (v6528 ^ v6336)
   t47 = (v6539 ^ v6532)
   t48 = (v6541 | v6474)
   t49 = concat(0x0, ((v6612 == 1) ? 0x1 : 0x0))
   t50 = (v6277 ^ v6616)
   t51 = (v6618 * v6616)
   t52 = (v6629 >> 0x3c)
   t53 = (v6638 >> 0x20)
   t54 = (v6640 >> (zext<64>(extract<7:0>(v6631)) & 0x3f))
   t55 = zext<?>(v6671)
   t56 = (v6647 ^ v6625)
   t57 = (v6679 * v6616)
   t58 = (v6686 ^ v6336)
   t59 = (v6690 - v5817)
   t60 = (v6708 - v5932)
   t61 = (v6724 - v6596)
   t62 = (v6740 + v6732)
   t63 = (v6742 * v6672)
   t64 = (v6768 + v6776)
   t65 = (v6803 - v6843)
   t66 = (v6851 + v6871)
   t67 = (v6843 + v6871)
   t68 = (v6859 - v6871)
   t69 = -(v6883)
   t70 = (v6875 + v6911)
   t71 = (v6891 - v6911)
   t72 = (v6899 - v6911)
   t73 = (v6947 + v6971)
   t74 = (v6983 - v6971)
   t75 = (v6985 * v6672)
   t76 = (v6993 + v6975)
   t77 = (v7027 * v7029)
   t78 = (v7029 - v7037)
   t79 = (v7039 + v7054)
   t80 = (v7020 + v7058)
   t81 = (v7031 - v7062)
   t82 = (v7070 - v7035)
   t83 = (v7078 + v7054)
   t84 = (v7102 - v7062)
   t85 = (v7109 - v7094)
   t86 = (v7125 + v7117)
   t87 = (v7039 - v7058)
   t88 = (v7135 - v7094)
   t89 = (v7143 - v7151)
   t90 = (v7155 + v7054)
   t91 = (v7173 - v7062)
   t92 = (v7180 - v7094)
   t93 = (v7194 - v7151)
   t94 = (v7218 + v7210)
   t95 = (v7058 + v7037)
   t96 = (v7228 + v7094)
   t97 = (v7236 + v7151)
   t98 = (v7252 - v7270)
   t99 = (v7260 + v7270)
  t100 = (v7290 + v7282)
  t101 = (v7274 * v6672)
  t102 = (v7292 + v7311)
  t103 = (v6672 | v7268)
  t104 = (v7344 * v7468)
  t105 = (v7444 + v7475)
  t106 = (v7507 - v7500)
  t107 = (v7517 + v7509)
  t108 = (v7500 + v7536)
  t109 = (v7542 - v7549)
  t110 = (v7565 + v7557)
  t111 = (v7536 + v7577)
  t112 = (v7519 - v7581)
  t113 = (v7607 - v7549)
  t114 = (v7614 - v7577)
  t115 = (v7638 + v7630)
  t116 = (v7577 + v7549)
  t117 = (v7656 - v7674)
  t118 = (v7664 + v7674)
  t119 = (v7694 + v7686)
  t120 = (v7678 * v7704)
  t121 = (v7696 + v7706)
  t122 = (v7468 * v3370)
  t123 = (v7864 + v3353)
  t124 = (v7887 - v7889)
  t125 = (v7891 + v7899)
  t126 = (v7909 - v8017)
  t127 = (v8056 - v8042)
  t128 = (v8042 + v8074)
  t129 = (v8030 - v8089)
  t130 = (v8234 * v8230)
  t131 = (v8240 * v8230)
  t132 = (v8236 + v8228)
  t133 = (v8256 - v8254)
  t134 = (v8266 + v8258)
  t135 = (v8268 + v8242)
  t136 = (v8246 + v8284)
  t137 = (v8242 - v8284)
  t138 = (v8296 * v7361)
  t139 = (v8304 + v8288)
  t140 = (v8339 - v8042)
  t141 = (v8347 - v8074)
  t142 = (v8365 + v8089)
  t143 = (v8391 - v8409)
  t144 = (v8399 + v8409)
  t145 = (v8413 * v8429)
  t146 = (v8421 + v8431)
  t147 = (v8476 * v8429)
  t148 = (v8488 + v8496)
  t149 = (v8521 + v6690)
  t150 = (v8580 * v8429)
  t151 = (v8632 + v8588)
  t152 = (v8648 + v8640)
  t153 = (v8650 + v6780)
  t154 = (v8901 * v8899)
  t155 = (v8907 >> 0x20)
  t156 = (v8916 >> 0x3c)
  t157 = (v8909 >> (zext<64>(extract<7:0>(v8918)) & 0x3f))
  t158 = (v8925 ^ v8903)
  t159 = (v8932 * v8899)
  t160 = (v8939 ^ v8893)
  t161 = (v8950 * v8943)
  t162 = (v8956 ^ v8952)
  t163 = (v8958 * v8891)
  t164 = (v8969 * v8943)
  t165 = -(v8971)
  t166 = (v8987 * v8943)
  t167 = -(v8989)
  t168 = (v9005 * v8943)
  t169 = (v9011 ^ v8893)
  t170 = (v9013 ^ v9007)
  t171 = (v8895 * v8943)
  t172 = (v9047 - v9043)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v3018)
  t258 = extract<55:48>(v3018)
  t259 = extract<47:40>(v3018)
  t260 = extract<39:32>(v3018)
  t261 = extract<31:24>(v3018)
  t262 = extract<23:16>(v3018)
  t263 = extract<15:8>(v3018)
  t264 = extract<63:56>(v3047)
  t265 = extract<55:48>(v3047)
  t266 = extract<47:40>(v3047)
  t267 = extract<39:32>(v3047)
  t268 = extract<31:24>(v3047)
  t269 = extract<23:16>(v3047)
  t270 = extract<15:8>(v3047)
  t271 = extract<63:56>(v3085)
  t272 = extract<55:48>(v3085)
  t273 = extract<47:40>(v3085)
  t274 = extract<39:32>(v3085)
  t275 = extract<31:24>(v3085)
  t276 = extract<23:16>(v3085)
  t277 = extract<15:8>(v3085)
  t278 = extract<63:56>(v3100)
  t279 = extract<55:48>(v3100)
  t280 = extract<47:40>(v3100)
  t281 = extract<39:32>(v3100)
  t282 = extract<31:24>(v3100)
  t283 = extract<23:16>(v3100)
  t284 = extract<15:8>(v3100)
  t285 = extract<63:56>(v3139)
  t286 = extract<55:48>(v3139)
  t287 = extract<47:40>(v3139)
  t288 = extract<39:32>(v3139)
  t289 = extract<31:24>(v3139)
  t290 = extract<23:16>(v3139)
  t291 = extract<15:8>(v3139)
  t292 = extract<63:56>(v3152)
  t293 = extract<55:48>(v3152)
  t294 = extract<47:40>(v3152)
  t295 = extract<39:32>(v3152)
  t296 = extract<31:24>(v3152)
  t297 = extract<23:16>(v3152)
  t298 = extract<15:8>(v3152)
  t299 = extract<63:56>(v3165)
  t300 = extract<55:48>(v3165)
  t301 = extract<47:40>(v3165)
  t302 = extract<39:32>(v3165)
  t303 = extract<31:24>(v3165)
  t304 = extract<23:16>(v3165)
  t305 = extract<15:8>(v3165)
  t306 = extract<63:56>(v3353)
  t307 = extract<55:48>(v3353)
  t308 = extract<47:40>(v3353)
  t309 = extract<39:32>(v3353)
  t310 = extract<31:24>(v3353)
  t311 = extract<23:16>(v3353)
  t312 = extract<15:8>(v3353)
  t313 = extract<63:56>(v3370)
  t314 = extract<55:48>(v3370)
  t315 = extract<47:40>(v3370)
  t316 = extract<39:32>(v3370)
  t317 = extract<31:24>(v3370)
  t318 = extract<23:16>(v3370)
  t319 = extract<15:8>(v3370)
  t320 = extract<31:0>(v2896)
  t321 = extract<63:56>(v3401)
  t322 = extract<55:48>(v3401)
  t323 = extract<47:40>(v3401)
  t324 = extract<39:32>(v3401)
  t325 = extract<31:24>(v3401)
  t326 = extract<23:16>(v3401)
  t327 = extract<15:8>(v3401)
  t328 = (0x8d52fe46 - extract<31:0>(v4214))
  t329 = (v4216 + 0x1cbdb2ec)
  t330 = (extract<31:0>(v4238) - extract<31:0>(v4214))
  t331 = (v4240 - v4225)
  t332 = (v4225 + extract<31:0>(v4214))
  t333 = (v4249 + v4258)
  t334 = extract<31:24>(v4271)
  t335 = extract<23:16>(v4271)
  t336 = extract<15:8>(v4271)
  t337 = extract<7:0>(v4271)
  t338 = (extract<31:0>(v6614) & 0x1)
  t339 = extract<63:56>(v6690)
  t340 = extract<55:48>(v6690)
  t341 = extract<47:40>(v6690)
  t342 = extract<39:32>(v6690)
  t343 = extract<31:24>(v6690)
  t344 = extract<23:16>(v6690)
  t345 = extract<15:8>(v6690)
  t346 = extract<63:56>(v6780)
  t347 = extract<55:48>(v6780)
  t348 = extract<47:40>(v6780)
  t349 = extract<39:32>(v6780)
  t350 = extract<31:24>(v6780)
  t351 = extract<23:16>(v6780)
  t352 = extract<15:8>(v6780)
  t353 = extract<63:56>(v6997)
  t354 = extract<55:48>(v6997)
  t355 = extract<47:40>(v6997)
  t356 = extract<39:32>(v6997)
  t357 = extract<31:24>(v6997)
  t358 = extract<23:16>(v6997)
  t359 = extract<15:8>(v6997)
  t360 = extract<63:56>(v6672)
  t361 = extract<55:48>(v6672)
  t362 = extract<47:40>(v6672)
  t363 = extract<39:32>(v6672)
  t364 = extract<31:24>(v6671)
  t365 = extract<23:16>(v6671)
  t366 = extract<15:8>(v6671)
  t367 = extract<63:56>(v7361)
  t368 = extract<55:48>(v7361)
  t369 = extract<47:40>(v7361)
  t370 = extract<39:32>(v7361)
  t371 = extract<31:24>(v7361)
  t372 = extract<23:16>(v7361)
  t373 = extract<15:8>(v7361)
  t374 = extract<63:56>(v7403)
  t375 = extract<55:48>(v7403)
  t376 = extract<47:40>(v7403)
  t377 = extract<39:32>(v7403)
  t378 = extract<31:24>(v7403)
  t379 = extract<23:16>(v7403)
  t380 = extract<15:8>(v7403)
  t381 = extract<63:56>(v7416)
  t382 = extract<55:48>(v7416)
  t383 = extract<47:40>(v7416)
  t384 = extract<39:32>(v7416)
  t385 = extract<31:24>(v7416)
  t386 = extract<23:16>(v7416)
  t387 = extract<15:8>(v7416)
  t388 = extract<63:56>(v7315)
  t389 = extract<55:48>(v7315)
  t390 = extract<47:40>(v7315)
  t391 = extract<39:32>(v7315)
  t392 = extract<31:24>(v7315)
  t393 = extract<23:16>(v7315)
  t394 = extract<15:8>(v7315)
  t395 = extract<63:56>(v7479)
  t396 = extract<55:48>(v7479)
  t397 = extract<47:40>(v7479)
  t398 = extract<39:32>(v7479)
  t399 = extract<31:24>(v7479)
  t400 = extract<23:16>(v7479)
  t401 = extract<15:8>(v7479)
  t402 = extract<63:56>(v7710)
  t403 = extract<55:48>(v7710)
  t404 = extract<47:40>(v7710)
  t405 = extract<39:32>(v7710)
  t406 = extract<31:24>(v7710)
  t407 = extract<23:16>(v7710)
  t408 = extract<15:8>(v7710)
  t409 = extract<63:56>(v7868)
  t410 = extract<55:48>(v7868)
  t411 = extract<47:40>(v7868)
  t412 = extract<39:32>(v7868)
  t413 = extract<31:24>(v7868)
  t414 = extract<23:16>(v7868)
  t415 = extract<15:8>(v7868)
  t416 = extract<63:56>(v8074)
  t417 = extract<55:48>(v8074)
  t418 = extract<47:40>(v8074)
  t419 = extract<39:32>(v8074)
  t420 = extract<31:24>(v8074)
  t421 = extract<23:16>(v8074)
  t422 = extract<15:8>(v8074)
  t423 = extract<63:56>(v8089)
  t424 = extract<55:48>(v8089)
  t425 = extract<47:40>(v8089)
  t426 = extract<39:32>(v8089)
  t427 = extract<31:24>(v8089)
  t428 = extract<23:16>(v8089)
  t429 = extract<15:8>(v8089)
  t430 = extract<63:56>(v8102)
  t431 = extract<55:48>(v8102)
  t432 = extract<47:40>(v8102)
  t433 = extract<39:32>(v8102)
  t434 = extract<31:24>(v8102)
  t435 = extract<23:16>(v8102)
  t436 = extract<15:8>(v8102)
  t437 = extract<63:56>(v8308)
  t438 = extract<55:48>(v8308)
  t439 = extract<47:40>(v8308)
  t440 = extract<39:32>(v8308)
  t441 = extract<31:24>(v8308)
  t442 = extract<23:16>(v8308)
  t443 = extract<15:8>(v8308)
  t444 = extract<63:56>(v8435)
  t445 = extract<55:48>(v8435)
  t446 = extract<47:40>(v8435)
  t447 = extract<39:32>(v8435)
  t448 = extract<31:24>(v8435)
  t449 = extract<23:16>(v8435)
  t450 = extract<15:8>(v8435)
  t451 = extract<63:56>(v8500)
  t452 = extract<55:48>(v8500)
  t453 = extract<47:40>(v8500)
  t454 = extract<39:32>(v8500)
  t455 = extract<31:24>(v8500)
  t456 = extract<23:16>(v8500)
  t457 = extract<15:8>(v8500)
  t458 = extract<63:56>(v8529)
  t459 = extract<55:48>(v8529)
  t460 = extract<47:40>(v8529)
  t461 = extract<39:32>(v8529)
  t462 = extract<31:24>(v8529)
  t463 = extract<23:16>(v8529)
  t464 = extract<15:8>(v8529)
  t465 = extract<63:56>(v8728)
  t466 = extract<55:48>(v8728)
  t467 = extract<47:40>(v8728)
  t468 = extract<39:32>(v8728)
  t469 = extract<31:24>(v8728)
  t470 = extract<23:16>(v8728)
  t471 = extract<15:8>(v8728)
  t472 = extract<63:56>(v8704)
  t473 = extract<55:48>(v8704)
  t474 = extract<47:40>(v8704)
  t475 = extract<39:32>(v8704)
  t476 = extract<31:24>(v8704)
  t477 = extract<23:16>(v8704)
  t478 = extract<15:8>(v8704)
  t479 = extract<63:56>(v8726)
  t480 = extract<55:48>(v8726)
  t481 = extract<47:40>(v8726)
  t482 = extract<39:32>(v8726)
  t483 = extract<31:24>(v8726)
  t484 = extract<23:16>(v8726)
  t485 = extract<15:8>(v8726)
  t486 = extract<63:56>(v8702)
  t487 = extract<55:48>(v8702)
  t488 = extract<47:40>(v8702)
  t489 = extract<39:32>(v8702)
  t490 = extract<31:24>(v8702)
  t491 = extract<23:16>(v8702)
  t492 = extract<15:8>(v8702)
  t493 = extract<63:56>(v8712)
  t494 = extract<55:48>(v8712)
  t495 = extract<47:40>(v8712)
  t496 = extract<39:32>(v8712)
  t497 = extract<31:24>(v8712)
  t498 = extract<23:16>(v8712)
  t499 = extract<15:8>(v8712)
  t500 = extract<63:56>(v8744)
  t501 = extract<55:48>(v8744)
  t502 = extract<47:40>(v8744)
  t503 = extract<39:32>(v8744)
  t504 = extract<31:24>(v8744)
  t505 = extract<23:16>(v8744)
  t506 = extract<15:8>(v8744)
  t507 = extract<63:56>(v8734)
  t508 = extract<55:48>(v8734)
  t509 = extract<47:40>(v8734)
  t510 = extract<39:32>(v8734)
  t511 = extract<31:24>(v8734)
  t512 = extract<23:16>(v8734)
  t513 = extract<15:8>(v8734)
  t514 = extract<63:56>(v8742)
  t515 = extract<55:48>(v8742)
  t516 = extract<47:40>(v8742)
  t517 = extract<39:32>(v8742)
  t518 = extract<31:24>(v8742)
  t519 = extract<23:16>(v8742)
  t520 = extract<15:8>(v8742)
  t521 = extract<63:56>(v8748)
  t522 = extract<55:48>(v8748)
  t523 = extract<47:40>(v8748)
  t524 = extract<39:32>(v8748)
  t525 = extract<31:24>(v8748)
  t526 = extract<23:16>(v8748)
  t527 = extract<15:8>(v8748)
  t528 = extract<7:0>(v9049)
  t529 = (0x2 * extract<7:0>(v9049))
  t530 = (0x3 * extract<7:0>(v9049))
  t531 = (0x4 * extract<7:0>(v9049))
  t532 = (0x5 * extract<7:0>(v9049))
  t533 = (0x6 * extract<7:0>(v9049))
  t534 = (0x7 * extract<7:0>(v9049))
  t535 = (0x8 * extract<7:0>(v9049))
  t536 = (0x9 * extract<7:0>(v9049))
  t537 = (0xa * extract<7:0>(v9049))
  t538 = (0xb * extract<7:0>(v9049))
  t539 = (0xc * extract<7:0>(v9049))
  t540 = (0xd * extract<7:0>(v9049))
  t541 = (0xe * extract<7:0>(v9049))
  t542 = (0xf * extract<7:0>(v9049))
  t543 = (0x10 * extract<7:0>(v9049))
  t544 = (0x11 * extract<7:0>(v9049))
  t545 = (0x12 * extract<7:0>(v9049))
  t546 = (0x13 * extract<7:0>(v9049))
  t547 = (0x14 * extract<7:0>(v9049))
  t548 = (0x15 * extract<7:0>(v9049))
  t549 = (0x16 * extract<7:0>(v9049))
  t550 = (0x17 * extract<7:0>(v9049))
  t551 = (0x18 * extract<7:0>(v9049))
  t552 = (0x19 * extract<7:0>(v9049))
  t553 = (0x1a * extract<7:0>(v9049))
  t554 = (0x1b * extract<7:0>(v9049))
  t555 = (0x1c * extract<7:0>(v9049))
  t556 = (0x1d * extract<7:0>(v9049))
  t557 = (0x1e * extract<7:0>(v9049))
  t558 = (0x1f * extract<7:0>(v9049))
  t559 = (0x20 * extract<7:0>(v9049))
  t560 = (0x21 * extract<7:0>(v9049))
  t561 = (0x22 * extract<7:0>(v9049))
  t562 = (0x23 * extract<7:0>(v9049))
  t563 = (0x24 * extract<7:0>(v9049))
  t564 = (0x25 * extract<7:0>(v9049))
  t565 = (0x26 * extract<7:0>(v9049))
  t566 = (0x27 * extract<7:0>(v9049))
  t567 = (0x28 * extract<7:0>(v9049))
  t568 = (0x29 * extract<7:0>(v9049))
  t569 = (0x2a * extract<7:0>(v9049))
  t570 = (0x2b * extract<7:0>(v9049))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018c9f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14217adb3: mov rbp, rsp
    rbp = v2770;

    // 0x14217adbd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14217adc8: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14217adef: mov rdi, rcx
    rdi = v2833;

    // 0x14217adf2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14217ae01: mov rsi, rcx
    rsi = v2839;

    // 0x14217ae1b: imul rax, rdi
    rax = v2872;

    // 0x14217ae1f: mov r10, rdi
    r10 = v2835;

    // 0x14217ae2f: setb bl
    rbx = t1;

    // 0x14217ae68: imul rdx, rdi
    rdx = v2948;

    // 0x14217ae6c: mov r13, rdi
    r13 = v2919;

    // 0x14217ae82: mov r9, rdi
    r9 = v2979;

    // 0x14217aea5: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14217aeb4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14217aec0: imul rdi, r9
    rdi = v3010;

    // 0x14217aed3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14217aedf: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14217aee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14217aefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14217af09: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14217af11: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14217af1d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14217af2c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14217af5d: mov rdi, rcx
    rdi = v3202;

    // 0x14217af74: mov r12, r10
    r12 = v2884;

    // 0x14217af77: imul rax, r10
    rax = v3233;

    // 0x14217af9b: imul rdi, r13
    rdi = v3274;

    // 0x14217afc2: mov r10, r15
    r10 = v3098;

    // 0x14217afc8: imul r8, r9
    r8 = v3313;

    // 0x14217afd9: imul rsi, rdx
    rsi = t2;

    // 0x14217afee: imul rdi, rdx
    rdi = t3;

    // 0x14217aff9: mov edx, ebx
    rdx = t4;

    // 0x14217affb: or dl, r9b
    rdx = t5;

    // 0x14217b001: imul rdx, rdi
    rdx = v3370;

    // 0x14217b005: add rdx, rsi
    rdx = t6;

    // 0x14217b023: mov rdx, rcx
    rdx = v3202;

    // 0x14217b036: imul rbx, r12
    rbx = v3443;

    // 0x14217b05a: mov rcx, r13
    rcx = v2960;

    // 0x14217b05d: imul rdx, r13
    rdx = v3482;

    // 0x14217b087: imul rsi, r9
    rsi = v3523;

    // 0x14217b08b: mov r8, r9
    r8 = v2981;

    // 0x14217b0b9: mov r9, rdx
    r9 = v3574;

    // 0x14217b0c9: mov rsi, rdx
    rsi = v3613;

    // 0x14217b0e9: mov r14, rsi
    r14 = v3621;

    // 0x14217b0ec: mov r15, rsi
    r15 = v3621;

    // 0x14217b0f6: imul r14, r13
    r14 = v3650;

    // 0x14217b0fa: mov rax, rdx
    rax = v3642;

    // 0x14217b0fd: mov rdi, rdx
    rdi = v3642;

    // 0x14217b10a: imul rax, r8
    rax = v3684;

    // 0x14217b11b: mov r13, r9
    r13 = v3609;

    // 0x14217b128: mov r8, rdx
    r8 = v3698;

    // 0x14217b142: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2837;

    // 0x14217b16d: imul r9, r12
    r9 = v3805;

    // 0x14217b191: imul rdx, rcx
    rdx = v3844;

    // 0x14217b1bb: mov r10, qword ptr [rbp - 0x28]
    r10 = v2981;

    // 0x14217b1bf: imul rsi, r10
    rsi = v3883;

    // 0x14217b1c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3124;

    // 0x14217b1e1: mov r13, rdx
    r13 = v3933;

    // 0x14217b1e4: imul r13, r12
    r13 = v3952;

    // 0x14217b1ec: mov rax, r15
    rax = v3652;

    // 0x14217b1f2: mov rsi, rcx
    rsi = v3490;

    // 0x14217b1f5: imul rax, rcx
    rax = v3971;

    // 0x14217b1f9: mov rdx, rdi
    rdx = v3671;

    // 0x14217b205: add r13, rax
    r13 = v3981;

    // 0x14217b208: imul rdx, r10
    rdx = v3995;

    // 0x14217b220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3202;

    // 0x14217b234: imul rdi, r12
    rdi = v4063;

    // 0x14217b258: imul rcx, rsi
    rcx = v4102;

    // 0x14217b25c: mov r8, rsi
    r8 = v3979;

    // 0x14217b283: mov r15, qword ptr [rbp - 0x20]
    r15 = v3329;

    // 0x14217b28d: imul rdx, r10
    rdx = v4154;

    // 0x14217b291: mov rsi, r10
    rsi = v3907;

    // 0x14217b2a3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3152;

    // 0x14217b2aa: sub eax, r10d
    rax = t7;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    rax = t8;

    // 0x14217b2b2: imul eax, r8d
    rax = t8;

    // 0x14217b2b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3139;

    // 0x14217b2ba: sub ecx, r10d
    rcx = t9;

    // 0x14217b2bd: sub ecx, eax
    rcx = t10;

    // 0x14217b2bf: add eax, r10d
    rax = t11;

    // 0x14217b2c2: imul ecx, esi
    rcx = t10;

    // 0x14217b2c5: add ecx, eax
    rcx = t12;

    // 0x14217b2ee: mov r12, qword ptr [rbp - 0x10]
    r12 = v3124;

    // 0x14217b2f2: mov rax, r12
    rax = v4316;

    // 0x14217b2f5: xor rax, rdi
    rax = v4314;

    // 0x14217b2fc: mov rcx, rax
    rcx = v4327;

    // 0x14217b303: mov rdx, rax
    rdx = v4327;

    // 0x14217b327: mov r10, r12
    r10 = v4316;

    // 0x14217b32a: xor r10, rax
    r10 = v4373;

    // 0x14217b331: mov rcx, r10
    rcx = v4384;

    // 0x14217b338: mov r13, r10
    r13 = v4384;

    // 0x14217b35a: mov r15, r12
    r15 = v4316;

    // 0x14217b35d: xor r15, rax
    r15 = v4435;

    // 0x14217b364: mov rcx, r15
    rcx = v4446;

    // 0x14217b36b: mov r10, r15
    r10 = v4446;

    // 0x14217b3a8: or rdx, rcx
    rdx = v4477;

    // 0x14217b3b8: mov r10, r12
    r10 = v4316;

    // 0x14217b3bb: xor r10, rdx
    r10 = v4536;

    // 0x14217b3c2: mov rcx, r10
    rcx = v4547;

    // 0x14217b3c9: mov r15, r10
    r15 = v4547;

    // 0x14217b416: imul rsi, rcx
    rsi = v4358;

    // 0x14217b41d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3241;

    // 0x14217b421: imul rax, r15
    rax = v4661;

    // 0x14217b456: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3979;

    // 0x14217b45a: imul rsi, rbx
    rsi = v4696;

    // 0x14217b46e: mov rcx, rdi
    rcx = v4513;

    // 0x14217b47b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2981;

    // 0x14217b47f: imul rdx, rdi
    rdx = v4737;

    // 0x14217b4b7: imul rax, r15
    rax = v4824;

    // 0x14217b4db: imul rdx, rbx
    rdx = v4863;

    // 0x14217b4ec: mov r14, r11
    r14 = v2805;

    // 0x14217b516: imul rsi, rdi
    rsi = v4904;

    // 0x14217b52e: mov rsi, r12
    rsi = v4316;

    // 0x14217b531: xor rsi, rax
    rsi = v4961;

    // 0x14217b538: mov rcx, rsi
    rcx = v4972;

    // 0x14217b53f: mov rdx, rsi
    rdx = v4972;

    // 0x14217b553: mov r8, r12
    r8 = v4316;

    // 0x14217b556: mov r11, r12
    r11 = v4316;

    // 0x14217b559: xor r8, rdi
    r8 = v5001;

    // 0x14217b560: mov rcx, r8
    rcx = v5014;

    // 0x14217b567: mov r10, r8
    r10 = v5014;

    // 0x14217b599: mov rdi, r12
    rdi = v4316;

    // 0x14217b59c: xor rdi, rsi
    rdi = v5082;

    // 0x14217b5a3: mov rcx, rdi
    rcx = v5093;

    // 0x14217b5aa: mov r8, rdi
    r8 = v5093;

    // 0x14217b5d5: mov r8, r12
    r8 = v4316;

    // 0x14217b5d8: xor r8, rsi
    r8 = v5149;

    // 0x14217b5df: mov rcx, r8
    rcx = v5160;

    // 0x14217b5e6: mov r10, r8
    r10 = v5160;

    // 0x14217b61a: mov r8, r12
    r8 = v4316;

    // 0x14217b61d: xor r8, rdi
    r8 = v5232;

    // 0x14217b624: mov rcx, r8
    rcx = v5243;

    // 0x14217b62b: mov r10, r8
    r10 = v5243;

    // 0x14217b651: mov r10, rdx
    r10 = v5307;

    // 0x14217b65e: mov r8, r12
    r8 = v4316;

    // 0x14217b661: xor r8, rdi
    r8 = v5311;

    // 0x14217b668: mov rcx, r8
    rcx = v5322;

    // 0x14217b66f: mov rdx, r8
    rdx = v5322;

    // 0x14217b676: shr rdx, cl
    rdx = v5337;

    // 0x14217b683: mov r12, qword ptr [rbp - 0x18]
    r12 = v4023;

    // 0x14217b6a3: mov r8, r11
    r8 = v5005;

    // 0x14217b6a6: xor r8, rdi
    r8 = v5395;

    // 0x14217b6ad: mov rcx, r8
    rcx = v5406;

    // 0x14217b6b4: mov rsi, r8
    rsi = v5406;

    // 0x14217b6bb: shr rsi, cl
    rsi = v5421;

    // 0x14217b6d2: mov r8, r11
    r8 = v5005;

    // 0x14217b6d5: xor r8, rdi
    r8 = v5453;

    // 0x14217b6dc: mov rcx, r8
    rcx = v5464;

    // 0x14217b6e3: mov r9, r8
    r9 = v5464;

    // 0x14217b71e: mov r8, r11
    r8 = v5005;

    // 0x14217b721: xor r8, rdi
    r8 = v5536;

    // 0x14217b728: mov rcx, r8
    rcx = v5547;

    // 0x14217b72f: mov r9, r8
    r9 = v5547;

    // 0x14217b75f: mov r8, r15
    r8 = v4669;

    // 0x14217b765: mov rdi, rcx
    rdi = v5620;

    // 0x14217b776: mov r9, r11
    r9 = v5005;

    // 0x14217b779: xor r9, rdx
    r9 = v5640;

    // 0x14217b780: mov rcx, r9
    rcx = v5651;

    // 0x14217b787: mov rsi, r9
    rsi = v5651;

    // 0x14217b791: mov r10, qword ptr [rbp - 0x30]
    r10 = v4621;

    // 0x14217b7b4: sub rdx, rax
    rdx = v5729;

    // 0x14217b7b7: imul rdx, rdi
    rdx = v5731;

    // 0x14217b7bb: add rdx, rax
    rdx = v5739;

    // 0x14217b7be: mov rax, rsi
    rax = v5711;

    // 0x14217b7db: mov r15, qword ptr [rbp - 0x58]
    r15 = v3180;

    // 0x14217b7df: mov rsi, r15
    rsi = v5773;

    // 0x14217b7e2: xor rsi, rax
    rsi = v5771;

    // 0x14217b7e9: mov rcx, rsi
    rcx = v5784;

    // 0x14217b7f0: mov rdi, rsi
    rdi = v5784;

    // 0x14217b7fa: imul r13, r10
    r13 = v5763;

    // 0x14217b812: mov rsi, r15
    rsi = v5773;

    // 0x14217b815: mov r8, r15
    r8 = v5773;

    // 0x14217b818: xor rsi, rdx
    rsi = v5836;

    // 0x14217b81f: mov rcx, rsi
    rcx = v5849;

    // 0x14217b826: mov rax, rsi
    rax = v5849;

    // 0x14217b83a: mov r15, r14
    r15 = v4884;

    // 0x14217b857: imul r14, rcx
    r14 = v5924;

    // 0x14217b882: mov rdx, r8
    rdx = v5840;

    // 0x14217b885: xor r8, rdi
    r8 = v5972;

    // 0x14217b88c: mov rcx, r8
    rcx = v5983;

    // 0x14217b893: mov r9, r8
    r9 = v5983;

    // 0x14217b8ca: mov r9, rdx
    r9 = v5974;

    // 0x14217b8cd: mov rbx, rdx
    rbx = v5974;

    // 0x14217b8d0: xor r9, r8
    r9 = v6066;

    // 0x14217b8d7: mov rcx, r9
    rcx = v6079;

    // 0x14217b8de: mov r10, r9
    r10 = v6079;

    // 0x14217b8f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v4186;

    // 0x14217b8f6: mov edx, dword ptr [rbp - 0x80]
    rdx = t12;

    // 0x14217b927: mov r10, rcx
    r10 = v6170;

    // 0x14217b938: mov rdi, rbx
    rdi = v6070;

    // 0x14217b93b: xor rdi, rsi
    rdi = v6190;

    // 0x14217b942: mov rcx, rdi
    rcx = v6201;

    // 0x14217b949: mov rdx, rdi
    rdx = v6201;

    // 0x14217b961: mov rsi, rdx
    rsi = v6241;

    // 0x14217b96a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3085;

    // 0x14217b96e: mov rdi, r8
    rdi = v6277;

    // 0x14217b97b: xor rdi, r9
    rdi = t13;

    // 0x14217b97e: imul rdi, r9
    rdi = t14;

    // 0x14217b982: mov rcx, rdi
    rcx = v6290;

    // 0x14217b985: shr rcx, 0x3c
    rcx = t15;

    // 0x14217b989: mov rdx, rdi
    rdx = v6290;

    // 0x14217b98c: shr rdx, 0x20
    rdx = t16;

    // 0x14217b990: shr rdx, cl
    rdx = t17;

    // 0x14217b9a0: xor rdx, rdi
    rdx = t18;

    // 0x14217b9a3: imul rdx, r9
    rdx = t19;

    // 0x14217b9b1: mov r9, r8
    r9 = v6277;

    // 0x14217b9b4: xor r9, rdi
    r9 = t20;

    // 0x14217b9b7: imul r9, rdi
    r9 = t21;

    // 0x14217b9bb: mov rcx, r9
    rcx = v6351;

    // 0x14217b9be: shr rcx, 0x3c
    rcx = t22;

    // 0x14217b9c2: mov rsi, r9
    rsi = v6351;

    // 0x14217b9c5: shr rsi, 0x20
    rsi = t23;

    // 0x14217b9c9: shr rsi, cl
    rsi = t24;

    // 0x14217b9cc: xor rsi, r9
    rsi = t25;

    // 0x14217b9cf: imul rsi, rdi
    rsi = t26;

    // 0x14217b9d3: xor rsi, rdx
    rsi = t27;

    // 0x14217b9e0: mov r9, r8
    r9 = v6277;

    // 0x14217b9e3: xor r9, rdi
    r9 = t28;

    // 0x14217b9e6: imul r9, rdi
    r9 = t29;

    // 0x14217b9ea: mov rcx, r9
    rcx = v6409;

    // 0x14217b9ed: shr rcx, 0x3c
    rcx = t30;

    // 0x14217b9f1: mov rbx, r9
    rbx = v6409;

    // 0x14217b9f4: shr rbx, 0x20
    rbx = t31;

    // 0x14217b9f8: shr rbx, cl
    rbx = t32;

    // 0x14217ba05: xor rcx, rsi
    rcx = t33;

    // 0x14217ba08: xor rbx, r9
    rbx = t34;

    // 0x14217ba0b: imul rbx, rdi
    rbx = t35;

    // 0x14217ba0f: xor rbx, rdx
    rbx = t36;

    // 0x14217ba1c: xor rdi, rbx
    rdi = t37;

    // 0x14217ba1f: or rdi, rcx
    rdi = t38;

    // 0x14217ba2c: mov r9, r8
    r9 = v6277;

    // 0x14217ba2f: xor r9, rsi
    r9 = t39;

    // 0x14217ba32: imul r9, rsi
    r9 = t40;

    // 0x14217ba36: mov rcx, r9
    rcx = v6492;

    // 0x14217ba39: shr rcx, 0x3c
    rcx = t41;

    // 0x14217ba3d: mov rbx, r9
    rbx = v6492;

    // 0x14217ba40: shr rbx, 0x20
    rbx = t42;

    // 0x14217ba44: shr rbx, cl
    rbx = t43;

    // 0x14217ba47: xor rbx, r9
    rbx = t44;

    // 0x14217ba4a: imul rbx, rsi
    rbx = t45;

    // 0x14217ba4e: xor rbx, rdx
    rbx = t46;

    // 0x14217ba5b: xor rcx, rbx
    rcx = t47;

    // 0x14217ba65: mov r10, qword ptr [rbp - 0x28]
    r10 = v2981;

    // 0x14217ba6c: lea r9, [r14 + r11]
    r9 = v5932;

    // 0x14217ba87: imul rsi, rax
    rsi = v6575;

    // 0x14217ba8e: or rcx, rdi
    rcx = t48;

    // 0x14217ba91: sete r12b
    r12 = t49;

    // 0x14217ba9f: xor r8, rdi
    r8 = t50;

    // 0x14217baa2: imul r8, rdi
    r8 = t51;

    // 0x14217baa6: mov rcx, r8
    rcx = v6625;

    // 0x14217baa9: shr rcx, 0x3c
    rcx = t52;

    // 0x14217baad: mov rax, r8
    rax = v6625;

    // 0x14217bab0: shr rax, 0x20
    rax = t53;

    // 0x14217bab4: shr rax, cl
    rax = t54;

    // 0x14217bac1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4777;

    // 0x14217bac8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4942;

    // 0x14217bad3: and r12d, r10d
    r12 = t55;

    // 0x14217bad6: xor rax, r8
    rax = t56;

    // 0x14217bad9: imul rax, rdi
    rax = t57;

    // 0x14217badd: xor rax, rdx
    rax = t58;

    // 0x14217bae7: sub rax, r13
    rax = t59;

    // 0x14217baea: sub rax, r14
    rax = t60;

    // 0x14217baed: sub rax, r11
    rax = v6716;

    // 0x14217baf0: sub rax, rsi
    rax = t61;

    // 0x14217bafd: add rcx, rax
    rcx = t62;

    // 0x14217bb17: imul rcx, r12
    rcx = t63;

    // 0x14217bb1b: add rax, rcx
    rax = t64;

    // 0x14217bb22: mov r13, qword ptr [rbp - 0x38]
    r13 = v3018;

    // 0x14217bb26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3180;

    // 0x14217bb2a: sub r13, rdx
    r13 = v6799;

    // 0x14217bb2d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5366;

    // 0x14217bb31: mov rax, rdi
    rax = v6811;

    // 0x14217bb38: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3139;

    // 0x14217bb3c: sub rcx, rdx
    rcx = v6819;

    // 0x14217bb3f: sub rcx, rax
    rcx = v6821;

    // 0x14217bb42: mov r10, qword ptr [rbp - 0x18]
    r10 = v5620;

    // 0x14217bb46: imul rcx, r10
    rcx = v6829;

    // 0x14217bb4a: add rcx, rax
    rcx = v6839;

    // 0x14217bb4d: add rdx, rcx
    rdx = v6843;

    // 0x14217bb50: sub r13, rcx
    r13 = t65;

    // 0x14217bb53: mov rax, r13
    rax = v6859;

    // 0x14217bb56: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5682;

    // 0x14217bb5a: imul rax, rbx
    rax = v6867;

    // 0x14217bb5e: add rdx, rax
    rdx = t66;

    // 0x14217bb61: add rcx, rax
    rcx = t67;

    // 0x14217bb64: sub r13, rax
    r13 = t68;

    // 0x14217bb67: neg rcx
    rcx = t69;

    // 0x14217bb6a: mov rax, rcx
    rax = v6899;

    // 0x14217bb6d: mov r11, qword ptr [rbp - 0x20]
    r11 = v5904;

    // 0x14217bb71: imul rax, r11
    rax = v6907;

    // 0x14217bb75: add rdx, rax
    rdx = t70;

    // 0x14217bb78: sub r13, rax
    r13 = t71;

    // 0x14217bb7b: sub rcx, rax
    rcx = t72;

    // 0x14217bb7e: mov rax, r13
    rax = v6923;

    // 0x14217bb81: mov r8, qword ptr [rbp - 0x40]
    r8 = v6170;

    // 0x14217bb89: add rdx, rax
    rdx = v6915;

    // 0x14217bb8c: sub rcx, rax
    rcx = v6931;

    // 0x14217bb8f: sub r13, rax
    r13 = v6923;

    // 0x14217bb92: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6955;

    // 0x14217bb97: add rdx, rcx
    rdx = t73;

    // 0x14217bb9a: mov rax, r13
    rax = v6963;

    // 0x14217bb9d: sub rax, rcx
    rax = t74;

    // 0x14217bba0: imul rax, r12
    rax = t75;

    // 0x14217bba4: add rax, rdx
    rax = t76;

    // 0x14217bbb5: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4884;

    // 0x14217bbc9: mov rax, qword ptr [rbp - 0xf8]
    rax = v3047;

    // 0x14217bbd0: imul r9, rax
    r9 = t77;

    // 0x14217bbd4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2837;

    // 0x14217bbdc: sub rax, rcx
    rax = t78;

    // 0x14217bbdf: or r10, rdi
    r10 = v6837;

    // 0x14217bbec: lea rdx, [rax + rdi]
    rdx = t79;

    // 0x14217bbf0: imul rdx, r10
    rdx = v7056;

    // 0x14217bbf4: add r15, rdx
    r15 = t80;

    // 0x14217bbf7: sub r9, r15
    r9 = t81;

    // 0x14217bbfa: sub r9, rsi
    r9 = t82;

    // 0x14217bbfd: add r9, rdi
    r9 = t83;

    // 0x14217bc00: imul r9, rbx
    r9 = v7086;

    // 0x14217bc04: mov r13, rbx
    r13 = v6869;

    // 0x14217bc14: sub rbx, r15
    rbx = t84;

    // 0x14217bc17: sub rbx, r9
    rbx = t85;

    // 0x14217bc24: add rsi, rbx
    rsi = t86;

    // 0x14217bc27: sub rax, rdx
    rax = t87;

    // 0x14217bc2a: sub rax, r9
    rax = t88;

    // 0x14217bc2d: imul rsi, r11
    rsi = v7127;

    // 0x14217bc31: sub rax, rsi
    rax = t89;

    // 0x14217bc34: add rax, rdi
    rax = t90;

    // 0x14217bc44: sub rdi, r15
    rdi = t91;

    // 0x14217bc47: mov rbx, rax
    rbx = v7163;

    // 0x14217bc4e: sub rdi, r9
    rdi = t92;

    // 0x14217bc51: sub rdi, rsi
    rdi = t93;

    // 0x14217bc54: sub rdi, rbx
    rdi = v7202;

    // 0x14217bc61: add r15, rdi
    r15 = t94;

    // 0x14217bc64: add rdx, rcx
    rdx = t95;

    // 0x14217bc67: add rdx, r9
    rdx = t96;

    // 0x14217bc6a: add rdx, rsi
    rdx = t97;

    // 0x14217bc6d: sub rax, rbx
    rax = v7163;

    // 0x14217bc70: add rdx, rbx
    rdx = v7244;

    // 0x14217bc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6583;

    // 0x14217bc77: imul r15, rdi
    r15 = v7220;

    // 0x14217bc7b: sub rax, r15
    rax = t98;

    // 0x14217bc7e: add rdx, r15
    rdx = t99;

    // 0x14217bc8b: add rsi, rdx
    rsi = t100;

    // 0x14217bc92: imul rax, r12
    rax = t101;

    // 0x14217bc96: add rsi, rax
    rsi = t102;

    // 0x14217bca6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3072;

    // 0x14217bcbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6141;

    // 0x14217bccb: or r12, rdi
    r12 = t103;

    // 0x14217bcce: mov r11, r12
    r11 = v7361;

    // 0x14217bce5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14217bcec: mov r9, qword ptr [rbp - 0x28]
    r9 = v6780;

    // 0x14217bcf4: mov r9, qword ptr [rbp - 0x38]
    r9 = v6997;

    // 0x14217bd1a: or rdx, r11
    rdx = v7368;

    // 0x14217bd1d: imul rax, rdx
    rax = t104;

    // 0x14217bd21: add rsi, rax
    rsi = t105;

    // 0x14217bd36: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3100;

    // 0x14217bd3d: sub rsi, rcx
    rsi = t106;

    // 0x14217bd4a: add rax, rsi
    rax = t107;

    // 0x14217bd4d: or r10, r13
    r10 = v7047;

    // 0x14217bd50: mov rdi, r10
    rdi = v7527;

    // 0x14217bd53: imul rdi, rax
    rdi = v7519;

    // 0x14217bd64: add rcx, rdi
    rcx = t108;

    // 0x14217bd67: sub r9, rcx
    r9 = t109;

    // 0x14217bd74: add rsi, r9
    rsi = t110;

    // 0x14217bd77: mov r15, qword ptr [rbp - 0x20]
    r15 = v5904;

    // 0x14217bd7b: imul rsi, r15
    rsi = v7567;

    // 0x14217bd7f: add rdi, rsi
    rdi = t111;

    // 0x14217bd82: sub rax, rdi
    rax = t112;

    // 0x14217bd85: mov rdi, rax
    rdi = v7589;

    // 0x14217bd88: mov r8, qword ptr [rbp - 0x40]
    r8 = v6170;

    // 0x14217bd9d: sub r9, rcx
    r9 = t113;

    // 0x14217bda0: sub r9, rsi
    r9 = t114;

    // 0x14217bda3: sub r9, rdi
    r9 = v7622;

    // 0x14217bdb0: add r11, r9
    r11 = t115;

    // 0x14217bdb3: add rsi, rcx
    rsi = t116;

    // 0x14217bdb6: sub rax, rdi
    rax = v7589;

    // 0x14217bdb9: add rsi, rdi
    rsi = v7648;

    // 0x14217bdbc: mov r13, qword ptr [rbp - 0x10]
    r13 = v6583;

    // 0x14217bdc0: imul r11, r13
    r11 = v7640;

    // 0x14217bdc4: sub rax, r11
    rax = t117;

    // 0x14217bdc7: add rsi, r11
    rsi = t118;

    // 0x14217bdd4: add rcx, rsi
    rcx = t119;

    // 0x14217bdd7: mov r9, qword ptr [rbp - 0x48]
    r9 = v6672;

    // 0x14217bddb: imul rax, r9
    rax = t120;

    // 0x14217bddf: add rcx, rax
    rcx = t121;

    // 0x14217bdea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3933;

    // 0x14217bdf1: imul r10, rdi
    r10 = v7729;

    // 0x14217bdf5: mov r11, qword ptr [rbp - 0x98]
    r11 = v3621;

    // 0x14217bdfc: mov rax, r11
    rax = v7735;

    // 0x14217be02: imul rax, r15
    rax = v7739;

    // 0x14217be06: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3642;

    // 0x14217be1a: mov rax, rdi
    rax = v7771;

    // 0x14217be21: mov r15, r8
    r15 = v7599;

    // 0x14217be24: sub rcx, rax
    rcx = v7763;

    // 0x14217be27: sub rdi, rax
    rdi = v7771;

    // 0x14217be31: add rsi, rax
    rsi = v7803;

    // 0x14217be34: imul rcx, r13
    rcx = v7787;

    // 0x14217be38: mov rax, rdi
    rax = v7795;

    // 0x14217be45: add rsi, rax
    rsi = v7841;

    // 0x14217be50: imul rdx, qword ptr [rbp - 0x118]
    rdx = t122;

    // 0x14217be58: add rdx, qword ptr [rbp - 0x90]
    rdx = t123;

    // 0x14217be67: mov rax, qword ptr [rbp - 0xa0]
    rax = v3165;

    // 0x14217be6e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3609;

    // 0x14217be75: sub rax, rcx
    rax = t124;

    // 0x14217be82: add rax, rdx
    rax = t125;

    // 0x14217be85: mov rsi, rax
    rsi = v7901;

    // 0x14217bea2: mov r13, qword ptr [rbp - 0x50]
    r13 = v5366;

    // 0x14217bebc: sub rax, r13
    rax = v7920;

    // 0x14217becc: mov rax, qword ptr [rbp - 0x80]
    rax = v6241;

    // 0x14217bee1: mov rax, qword ptr [rbp - 0x18]
    rax = v5620;

    // 0x14217bee5: imul r10, rax
    r10 = v7956;

    // 0x14217bef3: add rcx, r9
    rcx = v7990;

    // 0x14217bef6: imul rcx, rax
    rcx = v7992;

    // 0x14217befa: mov r14, rcx
    r14 = v8000;

    // 0x14217bf01: lea rax, [r10 + r13]
    rax = v7986;

    // 0x14217bf09: sub rsi, rax
    rsi = t126;

    // 0x14217bf0c: mov rbx, rsi
    rbx = v8030;

    // 0x14217bf0f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5682;

    // 0x14217bf13: imul rbx, rdx
    rbx = v8038;

    // 0x14217bf17: mov rax, r11
    rax = v7735;

    // 0x14217bf1a: sub rax, r13
    rax = v8046;

    // 0x14217bf20: sub rax, rbx
    rax = t127;

    // 0x14217bf23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5904;

    // 0x14217bf27: imul rax, rcx
    rax = v8064;

    // 0x14217bf32: lea r11, [rbx + rax]
    r11 = t128;

    // 0x14217bf3d: sub rsi, r11
    rsi = t129;

    // 0x14217bf47: mov r11, rsi
    r11 = v8102;

    // 0x14217bf56: mov r12, r15
    r12 = v7785;

    // 0x14217bf69: imul rax, rdx
    rax = v8154;

    // 0x14217bf81: imul r14, rcx
    r14 = v8187;

    // 0x14217bf99: or r12, rcx
    r12 = v8072;

    // 0x14217bf9c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3152;

    // 0x14217bfa3: imul rdx, rsi
    rdx = v8228;

    // 0x14217bfb1: imul rcx, rdx
    rcx = t130;

    // 0x14217bfbf: imul rax, rdx
    rax = t131;

    // 0x14217bfc3: add rcx, rsi
    rcx = t132;

    // 0x14217bfc6: mov rdx, rsi
    rdx = v8228;

    // 0x14217bfc9: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3583;

    // 0x14217bfd0: sub rsi, rdx
    rsi = t133;

    // 0x14217bfdd: add rdx, rsi
    rdx = t134;

    // 0x14217bfe0: add rdx, rax
    rdx = t135;

    // 0x14217bfe3: imul rdx, r12
    rdx = v8276;

    // 0x14217bfe7: add rcx, rdx
    rcx = t136;

    // 0x14217bfea: sub rax, rdx
    rax = t137;

    // 0x14217bfed: imul rax, qword ptr [rbp - 0x68]
    rax = t138;

    // 0x14217bff2: add rax, rcx
    rax = t139;

    // 0x14217bff5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14217c004: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3642;

    // 0x14217c00b: sub rcx, r13
    rcx = v8329;

    // 0x14217c011: sub rcx, rbx
    rcx = t140;

    // 0x14217c014: sub rcx, qword ptr [rbp - 0x98]
    rcx = t141;

    // 0x14217c01b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3698;

    // 0x14217c026: add rdx, qword ptr [rbp - 0x90]
    rdx = t142;

    // 0x14217c02d: sub rcx, r11
    rcx = v8355;

    // 0x14217c030: mov rax, qword ptr [rbp - 0xa0]
    rax = v8102;

    // 0x14217c037: sub rax, r11
    rax = v8389;

    // 0x14217c03a: add rdx, r11
    rdx = v8373;

    // 0x14217c03d: mov r10, qword ptr [rbp - 0x10]
    r10 = v6583;

    // 0x14217c041: imul rcx, r10
    rcx = v8381;

    // 0x14217c045: sub rax, rcx
    rax = t143;

    // 0x14217c048: add rdx, rcx
    rdx = t144;

    // 0x14217c04b: mov r8, qword ptr [rbp - 0x48]
    r8 = v6672;

    // 0x14217c04f: imul rax, r8
    rax = t145;

    // 0x14217c053: add rdx, rax
    rdx = t146;

    // 0x14217c05e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2792;

    // 0x14217c065: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5711;

    // 0x14217c06c: add rcx, qword ptr [rbp - 0x18]
    rcx = v8458;

    // 0x14217c07d: mov rsi, rcx
    rsi = v8466;

    // 0x14217c08d: imul rax, r8
    rax = t147;

    // 0x14217c091: add rcx, rax
    rcx = t148;

    // 0x14217c0a9: add rax, qword ptr [rbp - 0x88]
    rax = t149;

    // 0x14217c0b8: sub r9, r15
    r9 = v8199;

    // 0x14217c0c8: imul rax, r10
    rax = v8558;

    // 0x14217c0dc: imul rcx, r8
    rcx = t150;

    // 0x14217c0e0: add rdi, qword ptr [rbp - 0x70]
    rdi = v2837;

    // 0x14217c0ef: add rdi, r15
    rdi = v8616;

    // 0x14217c0f5: add rdi, rcx
    rdi = t151;

    // 0x14217c102: add rax, rdi
    rax = t152;

    // 0x14217c105: add rax, qword ptr [rbp - 0x28]
    rax = t153;

    // 0x14217c110: pop rbp
    rbp = v2057;

    // 0x1403a0093: mov rsp, r12
    rsp = v8316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7416;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7315;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7479;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7710;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7845;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7868;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8308;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8435;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8722;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8698;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8692;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t12;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3401;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8893;

    // 0x1401c0827: imul r8, rdx
    r8 = t154;

    // 0x1401c082b: mov r13, r8
    r13 = v8903;

    // 0x1401c082e: shr r13, 0x20
    r13 = t155;

    // 0x1401c0832: mov rcx, r8
    rcx = v8903;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t156;

    // 0x1401c0839: shr r13, cl
    r13 = t157;

    // 0x1401c083c: xor r13, r8
    r13 = t158;

    // 0x1401c083f: imul r13, rdx
    r13 = t159;

    // 0x1401c0843: xor r13, rbx
    r13 = t160;

    // 0x1401c0850: imul rcx, r13
    rcx = t161;

    // 0x1401c085e: xor r14, rcx
    r14 = t162;

    // 0x1401c0861: imul r14, rax
    r14 = t163;

    // 0x1401c086f: imul rax, r13
    rax = t164;

    // 0x1401c087a: neg rax
    rax = t165;

    // 0x1401c088b: imul rax, r13
    rax = t166;

    // 0x1401c0896: neg rax
    rax = t167;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t168;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t169;

    // 0x1401c08b8: xor rbp, rax
    rbp = t170;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8985;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t171;

    // 0x1401c08d0: sub rax, r12
    rax = t172;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9020;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043f976: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018ca02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018ca13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14217adb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14217adc1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0x82;
    *(uint8_t*)0x7fff001fed6d = 0xa9;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0x4c;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14217ade9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x57a07aefa2a7d392;

    // 0x14217ae07: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2837;

    // 0x14217ae2c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3b3ed643b27d826d;

    // 0x14217ae32: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14217ae41: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3b3ed643b27d826e;

    // 0x14217ae7b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x1416fbd2c36600c2;

    // 0x14217aeaa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t257;
    *(uint8_t*)0x7fff001fedfe = t258;
    *(uint8_t*)0x7fff001fedfd = t259;
    *(uint8_t*)0x7fff001fedfc = t260;
    *(uint8_t*)0x7fff001fedfb = t261;
    *(uint8_t*)0x7fff001fedfa = t262;
    *(uint8_t*)0x7fff001fedf9 = t263;
    *(uint64_t*)0x7fff001fedf8 = v3018;

    // 0x14217aeb9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t264;
    *(uint8_t*)0x7fff001fed3e = t265;
    *(uint8_t*)0x7fff001fed3d = t266;
    *(uint8_t*)0x7fff001fed3c = t267;
    *(uint8_t*)0x7fff001fed3b = t268;
    *(uint8_t*)0x7fff001fed3a = t269;
    *(uint8_t*)0x7fff001fed39 = t270;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x14217aecc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3072;

    // 0x14217aedb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v3085;

    // 0x14217aeef: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t278;
    *(uint8_t*)0x7fff001fed26 = t279;
    *(uint8_t*)0x7fff001fed25 = t280;
    *(uint8_t*)0x7fff001fed24 = t281;
    *(uint8_t*)0x7fff001fed23 = t282;
    *(uint8_t*)0x7fff001fed22 = t283;
    *(uint8_t*)0x7fff001fed21 = t284;
    *(uint64_t*)0x7fff001fed20 = v3100;

    // 0x14217aef6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14217af05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3124;

    // 0x14217af19: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t285;
    *(uint8_t*)0x7fff001fedce = t286;
    *(uint8_t*)0x7fff001fedcd = t287;
    *(uint8_t*)0x7fff001fedcc = t288;
    *(uint8_t*)0x7fff001fedcb = t289;
    *(uint8_t*)0x7fff001fedca = t290;
    *(uint8_t*)0x7fff001fedc9 = t291;
    *(uint64_t*)0x7fff001fedc8 = v3139;

    // 0x14217af25: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t292;
    *(uint8_t*)0x7fff001fed86 = t293;
    *(uint8_t*)0x7fff001fed85 = t294;
    *(uint8_t*)0x7fff001fed84 = t295;
    *(uint8_t*)0x7fff001fed83 = t296;
    *(uint8_t*)0x7fff001fed82 = t297;
    *(uint8_t*)0x7fff001fed81 = t298;
    *(uint64_t*)0x7fff001fed80 = v3152;

    // 0x14217af34: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v3165;

    // 0x14217af49: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3180;

    // 0x14217af60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3202;

    // 0x14217afdd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t306;
    *(uint8_t*)0x7fff001feda6 = t307;
    *(uint8_t*)0x7fff001feda5 = t308;
    *(uint8_t*)0x7fff001feda4 = t309;
    *(uint8_t*)0x7fff001feda3 = t310;
    *(uint8_t*)0x7fff001feda2 = t311;
    *(uint8_t*)0x7fff001feda1 = t312;
    *(uint64_t*)0x7fff001feda0 = v3353;

    // 0x14217aff2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t313;
    *(uint8_t*)0x7fff001fed1e = t314;
    *(uint8_t*)0x7fff001fed1d = t315;
    *(uint8_t*)0x7fff001fed1c = t316;
    *(uint8_t*)0x7fff001fed1b = t317;
    *(uint8_t*)0x7fff001fed1a = t318;
    *(uint8_t*)0x7fff001fed19 = t319;
    *(uint64_t*)0x7fff001fed18 = v3370;

    // 0x14217aff9: mov edx, ebx
    *(bytes<0>*)<sym> = t320;

    // 0x14217b012: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t321;
    *(uint8_t*)0x7fff001ff03e = t322;
    *(uint8_t*)0x7fff001ff03d = t323;
    *(uint8_t*)0x7fff001ff03c = t324;
    *(uint8_t*)0x7fff001ff03b = t325;
    *(uint8_t*)0x7fff001ff03a = t326;
    *(uint8_t*)0x7fff001ff039 = t327;
    *(uint64_t*)0x7fff001ff038 = v3401;

    // 0x14217b08e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2981;

    // 0x14217b0af: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0x41;
    *(uint8_t*)0x7fff001fed15 = 0x94;
    *(uint8_t*)0x7fff001fed14 = 0xdd;
    *(uint8_t*)0x7fff001fed13 = 0x44;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xeb;
    *(uint64_t*)0x7fff001fed10 = v3583;

    // 0x14217b0ef: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3621;

    // 0x14217b100: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x87;
    *(uint8_t*)0x7fff001fed76 = 0xb6;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0xa0;
    *(uint8_t*)0x7fff001fed73 = 0xe9;
    *(uint8_t*)0x7fff001fed72 = 0xdd;
    *(uint8_t*)0x7fff001fed71 = 0xc;
    *(uint64_t*)0x7fff001fed70 = v3642;

    // 0x14217b11e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xef;
    *(uint8_t*)0x7fff001fed36 = 0xd0;
    *(uint8_t*)0x7fff001fed35 = 0xe1;
    *(uint8_t*)0x7fff001fed34 = 0x7e;
    *(uint8_t*)0x7fff001fed33 = 0x6c;
    *(uint8_t*)0x7fff001fed32 = 0xf3;
    *(uint8_t*)0x7fff001fed31 = 0x9f;
    *(uint64_t*)0x7fff001fed30 = v3609;

    // 0x14217b12b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x78;
    *(uint8_t*)0x7fff001fed7e = 0x49;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0x16;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0xf3;
    *(uint64_t*)0x7fff001fed78 = v3698;

    // 0x14217b146: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3329;

    // 0x14217b1da: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x87;
    *(uint8_t*)0x7fff001fed46 = 0xb6;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0xa0;
    *(uint8_t*)0x7fff001fed43 = 0xe9;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v3933;

    // 0x14217b1e8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3241;

    // 0x14217b20f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4023;

    // 0x14217b25f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3979;

    // 0x14217b297: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4186;

    // 0x14217b2aa: sub eax, r10d
    *(bytes<0>*)<sym> = t328;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    *(bytes<0>*)<sym> = t329;

    // 0x14217b2ba: sub ecx, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x14217b2bd: sub ecx, eax
    *(bytes<0>*)<sym> = t331;

    // 0x14217b2bf: add eax, r10d
    *(bytes<0>*)<sym> = t332;

    // 0x14217b2c5: add ecx, eax
    *(bytes<0>*)<sym> = t333;

    // 0x14217b2c7: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t334;
    *(uint8_t*)0x7fff001fedb2 = t335;
    *(uint8_t*)0x7fff001fedb1 = t336;
    *(uint32_t*)0x7fff001fedb0 = v4271;

    // 0x14217b3dd: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3740;

    // 0x14217b3f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217b402: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4621;

    // 0x14217b486: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4777;

    // 0x14217b51d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v4942;

    // 0x14217b64b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67f1ed626f7e935c;

    // 0x14217b687: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5353;

    // 0x14217b68e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5366;

    // 0x14217b768: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5620;

    // 0x14217b798: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5682;

    // 0x14217b7a6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x1b;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x81;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v5711;

    // 0x14217b83d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0x7a;
    *(uint8_t*)0x7fff001fed65 = 0x96;
    *(uint8_t*)0x7fff001fed64 = 0x1c;
    *(uint8_t*)0x7fff001fed63 = 0xc;
    *(uint8_t*)0x7fff001fed62 = 0x51;
    *(uint8_t*)0x7fff001fed61 = 0x62;
    *(uint64_t*)0x7fff001fed60 = v4884;

    // 0x14217b846: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5904;

    // 0x14217b86d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcd;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0x3;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0x88;
    *(uint8_t*)0x7fff001fed51 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v5952;

    // 0x14217b8b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x64;
    *(uint8_t*)0x7fff001fedbd = 0x13;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v6046;

    // 0x14217b8f9: mov dword ptr [rcx + r11], edx
    *(uint8_t*)0x7fff001ff023 = t334;
    *(uint8_t*)0x7fff001ff022 = t335;
    *(uint8_t*)0x7fff001ff021 = t336;
    *(uint8_t*)0x7fff001ff020 = t337;
    *(uint32_t*)0x7fff001ff020 = v4271;

    // 0x14217b914: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0xc0;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v6141;

    // 0x14217b92a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6170;

    // 0x14217b95d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x72;
    *(uint8_t*)0x7fff001fedb6 = 0x22;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xf2;
    *(uint64_t*)0x7fff001fedb0 = v6241;

    // 0x14217ba83: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6583;

    // 0x14217bacf: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6658;

    // 0x14217bad3: and r12d, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x14217bae0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t339;
    *(uint8_t*)0x7fff001fedae = t340;
    *(uint8_t*)0x7fff001fedad = t341;
    *(uint8_t*)0x7fff001fedac = t342;
    *(uint8_t*)0x7fff001fedab = t343;
    *(uint8_t*)0x7fff001fedaa = t344;
    *(uint8_t*)0x7fff001feda9 = t345;
    *(uint64_t*)0x7fff001feda8 = v6690;

    // 0x14217bb1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t346;
    *(uint8_t*)0x7fff001fee0e = t347;
    *(uint8_t*)0x7fff001fee0d = t348;
    *(uint8_t*)0x7fff001fee0c = t349;
    *(uint8_t*)0x7fff001fee0b = t350;
    *(uint8_t*)0x7fff001fee0a = t351;
    *(uint8_t*)0x7fff001fee09 = t352;
    *(uint64_t*)0x7fff001fee08 = v6780;

    // 0x14217bba7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t353;
    *(uint8_t*)0x7fff001fedfe = t354;
    *(uint8_t*)0x7fff001fedfd = t355;
    *(uint8_t*)0x7fff001fedfc = t356;
    *(uint8_t*)0x7fff001fedfb = t357;
    *(uint8_t*)0x7fff001fedfa = t358;
    *(uint8_t*)0x7fff001fedf9 = t359;
    *(uint64_t*)0x7fff001fedf8 = v6997;

    // 0x14217bc8e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t360;
    *(uint8_t*)0x7fff001fedee = t361;
    *(uint8_t*)0x7fff001feded = t362;
    *(uint8_t*)0x7fff001fedec = t363;
    *(uint8_t*)0x7fff001fedeb = t364;
    *(uint8_t*)0x7fff001fedea = t365;
    *(uint8_t*)0x7fff001fede9 = t366;
    *(uint64_t*)0x7fff001fede8 = v6672;

    // 0x14217bcd1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t367;
    *(uint8_t*)0x7fff001fedce = t368;
    *(uint8_t*)0x7fff001fedcd = t369;
    *(uint8_t*)0x7fff001fedcc = t370;
    *(uint8_t*)0x7fff001fedcb = t371;
    *(uint8_t*)0x7fff001fedca = t372;
    *(uint8_t*)0x7fff001fedc9 = t373;
    *(uint64_t*)0x7fff001fedc8 = v7361;

    // 0x14217bcf0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x14217bcf8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v7416;

    // 0x14217bcfd: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v7315;

    // 0x14217bd24: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t395;
    *(uint8_t*)0x7fff001fee8e = t396;
    *(uint8_t*)0x7fff001fee8d = t397;
    *(uint8_t*)0x7fff001fee8c = t398;
    *(uint8_t*)0x7fff001fee8b = t399;
    *(uint8_t*)0x7fff001fee8a = t400;
    *(uint8_t*)0x7fff001fee89 = t401;
    *(uint64_t*)0x7fff001fee88 = v7479;

    // 0x14217bde2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v7710;

    // 0x14217be48: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7845;

    // 0x14217be5f: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t409;
    *(uint8_t*)0x7fff001fef46 = t410;
    *(uint8_t*)0x7fff001fef45 = t411;
    *(uint8_t*)0x7fff001fef44 = t412;
    *(uint8_t*)0x7fff001fef43 = t413;
    *(uint8_t*)0x7fff001fef42 = t414;
    *(uint8_t*)0x7fff001fef41 = t415;
    *(uint64_t*)0x7fff001fef40 = v7868;

    // 0x14217befd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0x6f;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0xf2;
    *(uint64_t*)0x7fff001fedf8 = v8000;

    // 0x14217bf05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x4e;
    *(uint8_t*)0x7fff001fede6 = 0x56;
    *(uint8_t*)0x7fff001fede5 = 0x6e;
    *(uint8_t*)0x7fff001fede4 = 0x30;
    *(uint8_t*)0x7fff001fede3 = 0x3d;
    *(uint8_t*)0x7fff001fede2 = 0xe3;
    *(uint8_t*)0x7fff001fede1 = 0x17;
    *(uint64_t*)0x7fff001fede0 = v8017;

    // 0x14217bf2b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t416;
    *(uint8_t*)0x7fff001fed9e = t417;
    *(uint8_t*)0x7fff001fed9d = t418;
    *(uint8_t*)0x7fff001fed9c = t419;
    *(uint8_t*)0x7fff001fed9b = t420;
    *(uint8_t*)0x7fff001fed9a = t421;
    *(uint8_t*)0x7fff001fed99 = t422;
    *(uint64_t*)0x7fff001fed98 = v8074;

    // 0x14217bf36: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t423;
    *(uint8_t*)0x7fff001feda6 = t424;
    *(uint8_t*)0x7fff001feda5 = t425;
    *(uint8_t*)0x7fff001feda4 = t426;
    *(uint8_t*)0x7fff001feda3 = t427;
    *(uint8_t*)0x7fff001feda2 = t428;
    *(uint8_t*)0x7fff001feda1 = t429;
    *(uint64_t*)0x7fff001feda0 = v8089;

    // 0x14217bf40: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v8102;

    // 0x14217bf52: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8127;

    // 0x14217bf6d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x24;
    *(uint8_t*)0x7fff001feddd = 0xdf;
    *(uint8_t*)0x7fff001feddc = 0xa0;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v8162;

    // 0x14217bffc: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
    *(uint64_t*)0x7fff001fef98 = v8308;

    // 0x14217c056: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v8435;

    // 0x14217c094: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t451;
    *(uint8_t*)0x7fff001fefde = t452;
    *(uint8_t*)0x7fff001fefdd = t453;
    *(uint8_t*)0x7fff001fefdc = t454;
    *(uint8_t*)0x7fff001fefdb = t455;
    *(uint8_t*)0x7fff001fefda = t456;
    *(uint8_t*)0x7fff001fefd9 = t457;
    *(uint64_t*)0x7fff001fefd8 = v8500;

    // 0x14217c0b0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v8529;

    // 0x1403a0096: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1403a009b;

    // 0x1403a00a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1403a00a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v8728;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint8_t*)0x7fff001fefed = t474;
    *(uint8_t*)0x7fff001fefec = t475;
    *(uint8_t*)0x7fff001fefeb = t476;
    *(uint8_t*)0x7fff001fefea = t477;
    *(uint8_t*)0x7fff001fefe9 = t478;
    *(uint64_t*)0x7fff001fefe8 = v8704;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v8726;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v8702;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t493;
    *(uint8_t*)0x7fff001fefd6 = t494;
    *(uint8_t*)0x7fff001fefd5 = t495;
    *(uint8_t*)0x7fff001fefd4 = t496;
    *(uint8_t*)0x7fff001fefd3 = t497;
    *(uint8_t*)0x7fff001fefd2 = t498;
    *(uint8_t*)0x7fff001fefd1 = t499;
    *(uint64_t*)0x7fff001fefd0 = v8712;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t500;
    *(uint8_t*)0x7fff001fefce = t501;
    *(uint8_t*)0x7fff001fefcd = t502;
    *(uint8_t*)0x7fff001fefcc = t503;
    *(uint8_t*)0x7fff001fefcb = t504;
    *(uint8_t*)0x7fff001fefca = t505;
    *(uint8_t*)0x7fff001fefc9 = t506;
    *(uint64_t*)0x7fff001fefc8 = v8744;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t507;
    *(uint8_t*)0x7fff001fefc6 = t508;
    *(uint8_t*)0x7fff001fefc5 = t509;
    *(uint8_t*)0x7fff001fefc4 = t510;
    *(uint8_t*)0x7fff001fefc3 = t511;
    *(uint8_t*)0x7fff001fefc2 = t512;
    *(uint8_t*)0x7fff001fefc1 = t513;
    *(uint64_t*)0x7fff001fefc0 = v8734;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t514;
    *(uint8_t*)0x7fff001fefbe = t515;
    *(uint8_t*)0x7fff001fefbd = t516;
    *(uint8_t*)0x7fff001fefbc = t517;
    *(uint8_t*)0x7fff001fefbb = t518;
    *(uint8_t*)0x7fff001fefba = t519;
    *(uint8_t*)0x7fff001fefb9 = t520;
    *(uint64_t*)0x7fff001fefb8 = v8742;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t521;
    *(uint8_t*)0x7fff001fef16 = t522;
    *(uint8_t*)0x7fff001fef15 = t523;
    *(uint8_t*)0x7fff001fef14 = t524;
    *(uint8_t*)0x7fff001fef13 = t525;
    *(uint8_t*)0x7fff001fef12 = t526;
    *(uint8_t*)0x7fff001fef11 = t527;
    *(uint64_t*)0x7fff001fef10 = v8748;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;
```
