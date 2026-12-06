# Devirtualized pseudocode — chain driver_14049f875

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f875` |
| seed | `0xadf39f89dd58b96a` |
| insns_emulated | `4000` |
| expected_insns | `1604` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x123c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1514 |
| raw mem_writes | 6084 |
| stmts after lifting | 7598 |
| constant-only writes before fold | 6443 |
| constant-only writes after fold  | 6443 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 5769 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x123e
```

## CSE common sub-expressions

```
    t1 = (v4759 - v4713)
    t2 = (v4761 - v4755)
    t3 = (v4769 + v4781)
    t4 = (v4845 - v4781)
    t5 = (v4861 + v4853)
    t6 = (v5618 ^ v5614)
    t7 = (v5620 * v5614)
    t8 = (v5631 >> 0x3c)
    t9 = (v5640 >> 0x20)
   t10 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t11 = (v5649 ^ v5627)
   t12 = (v5665 ^ v5663)
   t13 = (v5667 * v5663)
   t14 = (v5678 >> 0x3c)
   t15 = (v5687 >> 0x20)
   t16 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t17 = (v5656 * v5614)
   t18 = (v5696 ^ v5674)
   t19 = (v5707 * v5663)
   t20 = (v5703 ^ v5714)
   t21 = (v5727 ^ v5725)
   t22 = (v5729 * v5725)
   t23 = (v5740 >> 0x3c)
   t24 = (v5749 >> 0x20)
   t25 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
   t26 = (v5765 ^ v5718)
   t27 = (v5758 ^ v5736)
   t28 = (v5774 * v5725)
   t29 = (v5781 ^ v5714)
   t30 = (v5792 ^ v5785)
   t31 = (v5794 | v5767)
   t32 = (v5810 ^ v5808)
   t33 = (v5814 * v5808)
   t34 = (v5825 >> 0x3c)
   t35 = (v5834 >> 0x20)
   t36 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t37 = (v5843 ^ v5821)
   t38 = (v5850 * v5808)
   t39 = (v5857 ^ v5714)
   t40 = (v5868 ^ v5861)
   t41 = (v5870 | v5801)
   t42 = concat(0x0, ((v6011 == 1) ? 0x1 : 0x0))
   t43 = (v6017 ^ v6015)
   t44 = (v6019 * v6015)
   t45 = (v6030 >> 0x3c)
   t46 = (v6039 >> 0x20)
   t47 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
   t48 = zext<?>(v6055)
   t49 = (v6048 ^ v6026)
   t50 = (v6074 * v6015)
   t51 = (v6081 ^ v5714)
   t52 = (v6092 - v5995)
   t53 = (v6112 ^ v6108)
   t54 = (v6114 * v6108)
   t55 = (v6125 >> 0x3c)
   t56 = (v6134 >> 0x20)
   t57 = (v6136 >> (zext<64>(extract<7:0>(v6127)) & 0x3f))
   t58 = (v6150 + v6100)
   t59 = (v6152 * v6056)
   t60 = (v6160 + v5995)
   t61 = (v6177 - v6164)
   t62 = (v6143 ^ v6121)
   t63 = (v6195 * v6108)
   t64 = (v6208 ^ v6206)
   t65 = (v6210 * v6206)
   t66 = (v6221 >> 0x3c)
   t67 = (v6230 >> 0x20)
   t68 = (v6232 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
   t69 = (v6239 ^ v6217)
   t70 = (v6246 * v6206)
   t71 = (v6253 ^ v6202)
   t72 = (v6266 ^ v6264)
   t73 = (v6268 * v6264)
   t74 = (v6279 >> 0x3c)
   t75 = (v6288 >> 0x20)
   t76 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
   t77 = (v6304 ^ v6257)
   t78 = (v6297 ^ v6275)
   t79 = (v6313 * v6264)
   t80 = (v6320 ^ v6202)
   t81 = (v6331 ^ v6324)
   t82 = (v6333 | v6306)
   t83 = (v6349 ^ v6347)
   t84 = (v6351 * v6347)
   t85 = (v6362 >> 0x3c)
   t86 = (v6371 >> 0x20)
   t87 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
   t88 = (v6380 ^ v6358)
   t89 = (v6387 * v6347)
   t90 = (v6394 ^ v6202)
   t91 = (v6405 ^ v6398)
   t92 = (v6407 | v6340)
   t93 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
   t94 = (v6110 ^ v6462)
   t95 = (v6464 * v6462)
   t96 = (v6475 >> 0x3c)
   t97 = (v6484 >> 0x20)
   t98 = (v6486 >> (zext<64>(extract<7:0>(v6477)) & 0x3f))
   t99 = (v6493 ^ v6471)
  t100 = (v6500 * v6462)
  t101 = (v6507 ^ v6202)
  t102 = (v6518 - v5995)
  t103 = (v6526 - v6160)
  t104 = (v6550 + v6542)
  t105 = (v6576 + v6164)
  t106 = (v6600 + v6592)
  t107 = (v6633 - v6635)
  t108 = (v6645 | v5982)
  t109 = (v6637 * v6647)
  t110 = -(v6635)
  t111 = (v6671 - v6665)
  t112 = (v6635 + v6691)
  t113 = -(v6691)
  t114 = (v7315 - v7106)
  t115 = (v7325 + v7106)
  t116 = (v7522 | v6056)
  t117 = (v7574 * v7594)
  t118 = (v7582 + v7612)
  t119 = (v7774 * v7639)
  t120 = (v7787 - v7783)
  t121 = (v7781 - v7783)
  t122 = (v8412 & 0xffffffffffffff00)
  t123 = (v8454 | v8414)
  t124 = (v8456 * v8463)
  t125 = (v8469 * v8421)
  t126 = (v8465 + v8471)
  t127 = (v8498 * v8410)
  t128 = (v8471 - v8494)
  t129 = (v8500 + v8504)
  t130 = (v8421 * v8818)
  t131 = (v8820 + v8524)
  t132 = (v9400 * v9407)
  t133 = (v9409 + v9413)
  t134 = (v9439 + v9413)
  t135 = (v9869 * v9876)
  t136 = (v9890 + v9413)
  t137 = (v9906 - v8524)
  t138 = (v9930 - v9926)
  t139 = (v9431 + v9938)
  t140 = (v9459 - v9938)
  t141 = (v9954 + v9970)
  t142 = (v9962 - v9970)
  t143 = (v9982 * v9990)
  t144 = (v9992 + v9974)
  t145 = zext<?>(v10017)
  t146 = (v10020 * v10018)
  t147 = (v10048 * v10044)
  t148 = (v10054 * v10046)
  t149 = (v10046 * v10065)
  t150 = (v10022 + v10050)
  t151 = (v10071 + v10050)
  t152 = (v10105 + v10097)
  t153 = (v10189 * v9990)
  t154 = (v10199 + v10181)
  t155 = (v10231 * v10224)
  t156 = (v10239 + v10233)
  t157 = (v10241 * v10015)
  t158 = (v10268 * v10237)
  t159 = (v10197 | v9924)
  t160 = (v10299 | v4240)
  t161 = (v10327 * v10319)
  t162 = (v10361 * v10365)
  t163 = (v10373 * v10313)
  t164 = (v10367 * v10379)
  t165 = (v10396 * v10313)
  t166 = (v10313 * v10379)
  t167 = (v10492 + v10398)
  t168 = (v10494 + v10369)
  t169 = (v10534 + v10406)
  t170 = (v10556 - v10552)
  t171 = (v10398 + v7753)
  t172 = (v10580 * v10582)
  t173 = (v10588 - v10584)
  t174 = (v10596 + v10369)
  t175 = (v10612 + v10381)
  t176 = (v10604 - v10552)
  t177 = (v10620 + v10552)
  t178 = (v10564 - v10584)
  t179 = (v10636 + v10584)
  t180 = (v10838 * v10582)
  t181 = (v10826 - v10846)
  t182 = (v10858 + v10850)
  t183 = (v10880 + v10872)
  t184 = (v10910 + v10846)
  t185 = (v10942 + v10934)
  t186 = (v10944 + v6614)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v3321)
  t272 = extract<55:48>(v3321)
  t273 = extract<47:40>(v3321)
  t274 = extract<39:32>(v3321)
  t275 = extract<31:24>(v3321)
  t276 = extract<23:16>(v3321)
  t277 = extract<15:8>(v3321)
  t278 = extract<63:56>(v3334)
  t279 = extract<55:48>(v3334)
  t280 = extract<47:40>(v3334)
  t281 = extract<39:32>(v3334)
  t282 = extract<31:24>(v3334)
  t283 = extract<23:16>(v3334)
  t284 = extract<15:8>(v3334)
  t285 = extract<63:56>(v3349)
  t286 = extract<55:48>(v3349)
  t287 = extract<47:40>(v3349)
  t288 = extract<39:32>(v3349)
  t289 = extract<31:24>(v3349)
  t290 = extract<23:16>(v3349)
  t291 = extract<15:8>(v3349)
  t292 = extract<63:56>(v3362)
  t293 = extract<55:48>(v3362)
  t294 = extract<47:40>(v3362)
  t295 = extract<39:32>(v3362)
  t296 = extract<31:24>(v3362)
  t297 = extract<23:16>(v3362)
  t298 = extract<15:8>(v3362)
  t299 = extract<63:56>(v3388)
  t300 = extract<55:48>(v3388)
  t301 = extract<47:40>(v3388)
  t302 = extract<39:32>(v3388)
  t303 = extract<31:24>(v3388)
  t304 = extract<23:16>(v3388)
  t305 = extract<15:8>(v3388)
  t306 = extract<63:56>(v3401)
  t307 = extract<55:48>(v3401)
  t308 = extract<47:40>(v3401)
  t309 = extract<39:32>(v3401)
  t310 = extract<31:24>(v3401)
  t311 = extract<23:16>(v3401)
  t312 = extract<15:8>(v3401)
  t313 = extract<63:56>(v3414)
  t314 = extract<55:48>(v3414)
  t315 = extract<47:40>(v3414)
  t316 = extract<39:32>(v3414)
  t317 = extract<31:24>(v3414)
  t318 = extract<23:16>(v3414)
  t319 = extract<15:8>(v3414)
  t320 = extract<63:56>(v3427)
  t321 = extract<55:48>(v3427)
  t322 = extract<47:40>(v3427)
  t323 = extract<39:32>(v3427)
  t324 = extract<31:24>(v3427)
  t325 = extract<23:16>(v3427)
  t326 = extract<15:8>(v3427)
  t327 = extract<63:56>(v3440)
  t328 = extract<55:48>(v3440)
  t329 = extract<47:40>(v3440)
  t330 = extract<39:32>(v3440)
  t331 = extract<31:24>(v3440)
  t332 = extract<23:16>(v3440)
  t333 = extract<15:8>(v3440)
  t334 = extract<63:56>(v3453)
  t335 = extract<55:48>(v3453)
  t336 = extract<47:40>(v3453)
  t337 = extract<39:32>(v3453)
  t338 = extract<31:24>(v3453)
  t339 = extract<23:16>(v3453)
  t340 = extract<15:8>(v3453)
  t341 = (extract<31:0>(v6013) & 0x1)
  t342 = extract<63:56>(v6056)
  t343 = extract<55:48>(v6056)
  t344 = extract<47:40>(v6056)
  t345 = extract<39:32>(v6056)
  t346 = extract<31:24>(v6055)
  t347 = extract<23:16>(v6055)
  t348 = extract<15:8>(v6055)
  t349 = extract<63:56>(v6164)
  t350 = extract<55:48>(v6164)
  t351 = extract<47:40>(v6164)
  t352 = extract<39:32>(v6164)
  t353 = extract<31:24>(v6164)
  t354 = extract<23:16>(v6164)
  t355 = extract<15:8>(v6164)
  t356 = extract<63:56>(v6614)
  t357 = extract<55:48>(v6614)
  t358 = extract<47:40>(v6614)
  t359 = extract<39:32>(v6614)
  t360 = extract<31:24>(v6614)
  t361 = extract<23:16>(v6614)
  t362 = extract<15:8>(v6614)
  t363 = extract<63:56>(v6647)
  t364 = extract<55:48>(v6647)
  t365 = extract<47:40>(v6647)
  t366 = extract<39:32>(v6647)
  t367 = extract<31:24>(v6647)
  t368 = extract<23:16>(v6647)
  t369 = extract<15:8>(v6647)
  t370 = extract<63:56>(v6732)
  t371 = extract<55:48>(v6732)
  t372 = extract<47:40>(v6732)
  t373 = extract<39:32>(v6732)
  t374 = extract<31:24>(v6732)
  t375 = extract<23:16>(v6732)
  t376 = extract<15:8>(v6732)
  t377 = extract<63:56>(v7329)
  t378 = extract<55:48>(v7329)
  t379 = extract<47:40>(v7329)
  t380 = extract<39:32>(v7329)
  t381 = extract<31:24>(v7329)
  t382 = extract<23:16>(v7329)
  t383 = extract<15:8>(v7329)
  t384 = extract<63:56>(v7594)
  t385 = extract<55:48>(v7594)
  t386 = extract<47:40>(v7594)
  t387 = extract<39:32>(v7594)
  t388 = extract<31:24>(v7594)
  t389 = extract<23:16>(v7594)
  t390 = extract<15:8>(v7594)
  t391 = extract<63:56>(v7616)
  t392 = extract<55:48>(v7616)
  t393 = extract<47:40>(v7616)
  t394 = extract<39:32>(v7616)
  t395 = extract<31:24>(v7616)
  t396 = extract<23:16>(v7616)
  t397 = extract<15:8>(v7616)
  t398 = extract<63:56>(v7845)
  t399 = extract<55:48>(v7845)
  t400 = extract<47:40>(v7845)
  t401 = extract<39:32>(v7845)
  t402 = extract<31:24>(v7845)
  t403 = extract<23:16>(v7845)
  t404 = extract<15:8>(v7845)
  t405 = extract<63:56>(v8414)
  t406 = extract<55:48>(v8414)
  t407 = extract<47:40>(v8414)
  t408 = extract<39:32>(v8414)
  t409 = extract<31:24>(v8414)
  t410 = extract<23:16>(v8414)
  t411 = extract<15:8>(v8414)
  t412 = extract<63:56>(v8475)
  t413 = extract<55:48>(v8475)
  t414 = extract<47:40>(v8475)
  t415 = extract<39:32>(v8475)
  t416 = extract<31:24>(v8475)
  t417 = extract<23:16>(v8475)
  t418 = extract<15:8>(v8475)
  t419 = extract<63:56>(v8524)
  t420 = extract<55:48>(v8524)
  t421 = extract<47:40>(v8524)
  t422 = extract<39:32>(v8524)
  t423 = extract<31:24>(v8524)
  t424 = extract<23:16>(v8524)
  t425 = extract<15:8>(v8524)
  t426 = extract<63:56>(v8543)
  t427 = extract<55:48>(v8543)
  t428 = extract<47:40>(v8543)
  t429 = extract<39:32>(v8543)
  t430 = extract<31:24>(v8543)
  t431 = extract<23:16>(v8543)
  t432 = extract<15:8>(v8543)
  t433 = extract<63:56>(v8824)
  t434 = extract<55:48>(v8824)
  t435 = extract<47:40>(v8824)
  t436 = extract<39:32>(v8824)
  t437 = extract<31:24>(v8824)
  t438 = extract<23:16>(v8824)
  t439 = extract<15:8>(v8824)
  t440 = extract<63:56>(v9789)
  t441 = extract<55:48>(v9789)
  t442 = extract<47:40>(v9789)
  t443 = extract<39:32>(v9789)
  t444 = extract<31:24>(v9789)
  t445 = extract<23:16>(v9789)
  t446 = extract<15:8>(v9789)
  t447 = extract<63:56>(v9802)
  t448 = extract<55:48>(v9802)
  t449 = extract<47:40>(v9802)
  t450 = extract<39:32>(v9802)
  t451 = extract<31:24>(v9802)
  t452 = extract<23:16>(v9802)
  t453 = extract<15:8>(v9802)
  t454 = extract<63:56>(v9815)
  t455 = extract<55:48>(v9815)
  t456 = extract<47:40>(v9815)
  t457 = extract<39:32>(v9815)
  t458 = extract<31:24>(v9815)
  t459 = extract<23:16>(v9815)
  t460 = extract<15:8>(v9815)
  t461 = extract<63:56>(v9828)
  t462 = extract<55:48>(v9828)
  t463 = extract<47:40>(v9828)
  t464 = extract<39:32>(v9828)
  t465 = extract<31:24>(v9828)
  t466 = extract<23:16>(v9828)
  t467 = extract<15:8>(v9828)
  t468 = extract<63:56>(v9841)
  t469 = extract<55:48>(v9841)
  t470 = extract<47:40>(v9841)
  t471 = extract<39:32>(v9841)
  t472 = extract<31:24>(v9841)
  t473 = extract<23:16>(v9841)
  t474 = extract<15:8>(v9841)
  t475 = extract<63:56>(v9996)
  t476 = extract<55:48>(v9996)
  t477 = extract<47:40>(v9996)
  t478 = extract<39:32>(v9996)
  t479 = extract<31:24>(v9996)
  t480 = extract<23:16>(v9996)
  t481 = extract<15:8>(v9996)
  t482 = extract<31:0>(v10015)
  t483 = extract<63:56>(v10203)
  t484 = extract<55:48>(v10203)
  t485 = extract<47:40>(v10203)
  t486 = extract<39:32>(v10203)
  t487 = extract<31:24>(v10203)
  t488 = extract<23:16>(v10203)
  t489 = extract<15:8>(v10203)
  t490 = extract<63:56>(v10249)
  t491 = extract<55:48>(v10249)
  t492 = extract<47:40>(v10249)
  t493 = extract<39:32>(v10249)
  t494 = extract<31:24>(v10249)
  t495 = extract<23:16>(v10249)
  t496 = extract<15:8>(v10249)
  t497 = extract<63:56>(v10280)
  t498 = extract<55:48>(v10280)
  t499 = extract<47:40>(v10280)
  t500 = extract<39:32>(v10280)
  t501 = extract<31:24>(v10280)
  t502 = extract<23:16>(v10280)
  t503 = extract<15:8>(v10280)
  t504 = extract<63:56>(v10338)
  t505 = extract<55:48>(v10338)
  t506 = extract<47:40>(v10338)
  t507 = extract<39:32>(v10338)
  t508 = extract<31:24>(v10338)
  t509 = extract<23:16>(v10338)
  t510 = extract<15:8>(v10338)
  t511 = extract<63:56>(v10381)
  t512 = extract<55:48>(v10381)
  t513 = extract<47:40>(v10381)
  t514 = extract<39:32>(v10381)
  t515 = extract<31:24>(v10381)
  t516 = extract<23:16>(v10381)
  t517 = extract<15:8>(v10381)
  t518 = extract<63:56>(v10688)
  t519 = extract<55:48>(v10688)
  t520 = extract<47:40>(v10688)
  t521 = extract<39:32>(v10688)
  t522 = extract<31:24>(v10688)
  t523 = extract<23:16>(v10688)
  t524 = extract<15:8>(v10688)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140179bad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8658b: mov rbp, rsp
    rbp = v2770;

    // 0x140f86595: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140f8659d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f865a9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f865d0: mov r15, rdx
    r15 = v2835;

    // 0x140f865f1: mov r8, r12
    r8 = v2673;

    // 0x140f86601: mov r12, rcx
    r12 = v2882;

    // 0x140f86616: mov rdi, rax
    rdi = v2903;

    // 0x140f86619: mov r9, rax
    r9 = v2903;

    // 0x140f8661c: xor rdi, rsi
    rdi = v2905;

    // 0x140f86623: mov rcx, rdi
    rcx = v2918;

    // 0x140f8662a: mov rax, rdi
    rax = v2918;

    // 0x140f8663e: mov r11, r9
    r11 = v2909;

    // 0x140f86641: xor r11, r10
    r11 = v2947;

    // 0x140f86648: mov rcx, r11
    rcx = v2958;

    // 0x140f8664f: mov rbx, r11
    rbx = v2958;

    // 0x140f86681: mov r10, r9
    r10 = v2909;

    // 0x140f86684: xor r10, rdi
    r10 = v3025;

    // 0x140f8668b: mov rcx, r10
    rcx = v3036;

    // 0x140f86692: mov r11, r10
    r11 = v3036;

    // 0x140f866b7: imul rdx, r15
    rdx = v2870;

    // 0x140f866bd: or rcx, rsi
    rcx = v3018;

    // 0x140f866d5: mov r10, r9
    r10 = v2909;

    // 0x140f866dc: xor r10, rsi
    r10 = v3134;

    // 0x140f866e3: mov rcx, r10
    rcx = v3156;

    // 0x140f866ea: mov r11, r10
    r11 = v3156;

    // 0x140f86717: mov r11, rcx
    r11 = v3230;

    // 0x140f86724: mov r10, r9
    r10 = v2909;

    // 0x140f86727: xor r10, rsi
    r10 = v3234;

    // 0x140f8672e: mov rcx, r10
    rcx = v3245;

    // 0x140f86735: mov r9, r10
    r9 = v3245;

    // 0x140f86757: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x140f8675f: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x140f8676e: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x140f86779: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x140f86784: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x140f86792: mov rax, qword ptr [r8 + 0xf8]
    rax = v2053;

    // 0x140f867a0: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x140f867ae: mov rax, qword ptr [r8 + 0x120]
    rax = v2057;

    // 0x140f867bc: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x140f867ca: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x140f867d8: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x140f867f5: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x140f86825: add rsi, rcx
    rsi = v3490;

    // 0x140f8683e: or rax, rdx
    rax = v3498;

    // 0x140f8684b: imul rcx, r15
    rcx = v3588;

    // 0x140f8687c: mov r8, rcx
    r8 = v3600;

    // 0x140f8689d: mov rbx, rdi
    rbx = v3347;

    // 0x140f86924: mov rdi, rsi
    rdi = v3817;

    // 0x140f8692e: mov rcx, rdi
    rcx = v3931;

    // 0x140f86935: mov rax, rdi
    rax = v3931;

    // 0x140f86953: mov r13, rsi
    r13 = v3817;

    // 0x140f8695d: mov rcx, r13
    rcx = v3989;

    // 0x140f86964: mov r15, r13
    r15 = v3989;

    // 0x140f8698f: mov rdx, rsi
    rdx = v3817;

    // 0x140f86999: mov rcx, rdx
    rcx = v4056;

    // 0x140f869a0: mov rdi, rdx
    rdi = v4056;

    // 0x140f869d2: mov rcx, rsi
    rcx = v4121;

    // 0x140f869d9: mov rdi, rsi
    rdi = v4121;

    // 0x140f86a26: or r11, qword ptr [rbp - 0x30]
    r11 = v4240;

    // 0x140f86a2a: imul r12, r11
    r12 = v3625;

    // 0x140f86a31: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x140f86a3b: mov r15, qword ptr [rbp - 8]
    r15 = v2837;

    // 0x140f86a3f: imul r9, r15
    r9 = v4264;

    // 0x140f86a54: mov r12, rcx
    r12 = v4272;

    // 0x140f86a7c: mov r10, rax
    r10 = v4306;

    // 0x140f86a7f: mov rbx, rax
    rbx = v4306;

    // 0x140f86a82: xor r10, r9
    r10 = v4337;

    // 0x140f86a89: mov rcx, r10
    rcx = v4350;

    // 0x140f86a90: mov rdi, r10
    rdi = v4350;

    // 0x140f86ab8: mov r9, rbx
    r9 = v4341;

    // 0x140f86abb: xor r9, rsi
    r9 = v4400;

    // 0x140f86ac2: mov rcx, r9
    rcx = v4411;

    // 0x140f86ac9: mov r10, r9
    r10 = v4411;

    // 0x140f86ae7: mov r9, rbx
    r9 = v4341;

    // 0x140f86aea: mov r14, rbx
    r14 = v4341;

    // 0x140f86aed: xor r9, rsi
    r9 = v4458;

    // 0x140f86af4: mov rcx, r9
    rcx = v4471;

    // 0x140f86afb: mov rbx, r9
    rbx = v4471;

    // 0x140f86b2d: mov rdi, r14
    rdi = v4462;

    // 0x140f86b30: mov r13, r14
    r13 = v4462;

    // 0x140f86b3a: xor rdi, rsi
    rdi = v4538;

    // 0x140f86b41: mov rcx, rdi
    rcx = v4562;

    // 0x140f86b48: mov r9, rdi
    r9 = v4562;

    // 0x140f86b84: or rcx, rdx
    rcx = v4502;

    // 0x140f86b87: or rcx, rsi
    rcx = v4631;

    // 0x140f86ba6: or r11, rcx
    r11 = v4253;

    // 0x140f86ba9: imul rax, r11
    rax = v4381;

    // 0x140f86bb4: mov rcx, rsi
    rcx = v4709;

    // 0x140f86bc7: imul rcx, r15
    rcx = v4723;

    // 0x140f86bcf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2882;

    // 0x140f86bd6: imul rdx, r11
    rdx = v4747;

    // 0x140f86bda: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3427;

    // 0x140f86be1: sub rcx, r9
    rcx = t1;

    // 0x140f86be8: sub rcx, rdx
    rcx = t2;

    // 0x140f86beb: mov r9, rdx
    r9 = v4755;

    // 0x140f86bee: imul rcx, r15
    rcx = v4771;

    // 0x140f86bf2: add rax, rcx
    rax = t3;

    // 0x140f86bff: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2807;

    // 0x140f86c32: sub rdx, rcx
    rdx = t4;

    // 0x140f86c3f: add rcx, rdx
    rcx = t5;

    // 0x140f86c57: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x140f86c7e: imul rdx, r15
    rdx = v4906;

    // 0x140f86c9c: mov r11, rcx
    r11 = v4964;

    // 0x140f86cac: mov r15, rdi
    r15 = v4795;

    // 0x140f86cb6: sub rax, r12
    rax = v4985;

    // 0x140f86cd4: mov rsi, r13
    rsi = v4542;

    // 0x140f86cd7: xor rsi, rdx
    rsi = v5022;

    // 0x140f86cde: mov rcx, rsi
    rcx = v5033;

    // 0x140f86ce5: mov rax, rsi
    rax = v5033;

    // 0x140f86cf9: mov r13, qword ptr [rbp - 0x120]
    r13 = v3515;

    // 0x140f86d00: sub rax, r13
    rax = v5073;

    // 0x140f86d0d: mov rdi, r8
    rdi = v4743;

    // 0x140f86d10: xor rdi, rsi
    rdi = v5090;

    // 0x140f86d17: mov rcx, rdi
    rcx = v5101;

    // 0x140f86d1e: mov rdx, rdi
    rdx = v5101;

    // 0x140f86d35: mov r10, rcx
    r10 = v5132;

    // 0x140f86d4d: mov rdi, r8
    rdi = v4743;

    // 0x140f86d50: xor rdi, rsi
    rdi = v5164;

    // 0x140f86d57: mov rcx, rdi
    rcx = v5175;

    // 0x140f86d5e: mov rax, rdi
    rax = v5175;

    // 0x140f86d65: shr rax, cl
    rax = v5190;

    // 0x140f86d7c: mov rdi, r8
    rdi = v4743;

    // 0x140f86d7f: xor rdi, rsi
    rdi = v5222;

    // 0x140f86d86: mov rcx, rdi
    rcx = v5233;

    // 0x140f86d8d: mov r9, rdi
    r9 = v5233;

    // 0x140f86dce: add r14, r12
    r14 = v4875;

    // 0x140f86de2: sub rax, r13
    rax = v5347;

    // 0x140f86df3: mov r9, r10
    r9 = v5140;

    // 0x140f86df6: sub r9, rax
    r9 = v5369;

    // 0x140f86e14: mov r10, r8
    r10 = v4743;

    // 0x140f86e17: mov rbx, r8
    rbx = v4743;

    // 0x140f86e21: xor r10, rdi
    r10 = v5399;

    // 0x140f86e28: mov rcx, r10
    rcx = v5423;

    // 0x140f86e2f: mov r11, r10
    r11 = v5423;

    // 0x140f86e56: mov r8, rdi
    r8 = v5487;

    // 0x140f86e63: mov r10, rbx
    r10 = v5403;

    // 0x140f86e66: xor r10, rdi
    r10 = v5491;

    // 0x140f86e6d: mov rcx, r10
    rcx = v5502;

    // 0x140f86e74: mov r11, r10
    r11 = v5502;

    // 0x140f86e92: add r9, rax
    r9 = v5365;

    // 0x140f86e95: sub r11, r13
    r11 = v5560;

    // 0x140f86e9f: mov rax, r11
    rax = v5575;

    // 0x140f86ea2: sub rax, r9
    rax = v5594;

    // 0x140f86ebc: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3349;

    // 0x140f86ec3: mov rax, rdx
    rax = v5616;

    // 0x140f86ec6: xor rax, rdi
    rax = t6;

    // 0x140f86ec9: imul rax, rdi
    rax = t7;

    // 0x140f86ecd: mov rcx, rax
    rcx = v5627;

    // 0x140f86ed0: shr rcx, 0x3c
    rcx = t8;

    // 0x140f86ed4: mov rsi, rax
    rsi = v5627;

    // 0x140f86ed7: shr rsi, 0x20
    rsi = t9;

    // 0x140f86edb: shr rsi, cl
    rsi = t10;

    // 0x140f86ede: xor rsi, rax
    rsi = t11;

    // 0x140f86eeb: mov r11, rdx
    r11 = v5616;

    // 0x140f86eee: xor r11, r10
    r11 = t12;

    // 0x140f86ef1: imul r11, r10
    r11 = t13;

    // 0x140f86ef5: mov rcx, r11
    rcx = v5674;

    // 0x140f86ef8: shr rcx, 0x3c
    rcx = t14;

    // 0x140f86efc: mov rax, r11
    rax = v5674;

    // 0x140f86eff: shr rax, 0x20
    rax = t15;

    // 0x140f86f03: shr rax, cl
    rax = t16;

    // 0x140f86f06: imul rsi, rdi
    rsi = t17;

    // 0x140f86f0a: xor rax, r11
    rax = t18;

    // 0x140f86f0d: imul rax, r10
    rax = t19;

    // 0x140f86f11: xor rsi, rax
    rsi = t20;

    // 0x140f86f1e: mov r10, rdx
    r10 = v5616;

    // 0x140f86f21: xor r10, rdi
    r10 = t21;

    // 0x140f86f24: imul r10, rdi
    r10 = t22;

    // 0x140f86f28: mov rcx, r10
    rcx = v5736;

    // 0x140f86f2b: shr rcx, 0x3c
    rcx = t23;

    // 0x140f86f2f: mov r11, r10
    r11 = v5736;

    // 0x140f86f32: shr r11, 0x20
    r11 = t24;

    // 0x140f86f36: shr r11, cl
    r11 = t25;

    // 0x140f86f43: xor rcx, rsi
    rcx = t26;

    // 0x140f86f46: xor r11, r10
    r11 = t27;

    // 0x140f86f49: imul r11, rdi
    r11 = t28;

    // 0x140f86f4d: xor r11, rax
    r11 = t29;

    // 0x140f86f5a: xor rsi, r11
    rsi = t30;

    // 0x140f86f5d: or rsi, rcx
    rsi = t31;

    // 0x140f86f6a: mov r10, rdx
    r10 = v5616;

    // 0x140f86f6d: mov r14, rdx
    r14 = v5616;

    // 0x140f86f70: xor r10, rdi
    r10 = t32;

    // 0x140f86f73: imul r10, rdi
    r10 = t33;

    // 0x140f86f77: mov rcx, r10
    rcx = v5821;

    // 0x140f86f7a: shr rcx, 0x3c
    rcx = t34;

    // 0x140f86f7e: mov r11, r10
    r11 = v5821;

    // 0x140f86f81: shr r11, 0x20
    r11 = t35;

    // 0x140f86f85: shr r11, cl
    r11 = t36;

    // 0x140f86f88: xor r11, r10
    r11 = t37;

    // 0x140f86f8b: imul r11, rdi
    r11 = t38;

    // 0x140f86f8f: xor r11, rax
    r11 = t39;

    // 0x140f86f9c: xor rcx, r11
    rcx = t40;

    // 0x140f86fa3: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3303;

    // 0x140f86faa: sub r10, r13
    r10 = v5881;

    // 0x140f86fb4: sub r10, r9
    r10 = v5883;

    // 0x140f86fb7: sub r10, r12
    r10 = v5902;

    // 0x140f86fd3: mov r8, qword ptr [rbp - 8]
    r8 = v2837;

    // 0x140f86fe1: add r15, r12
    r15 = v5877;

    // 0x140f86fe4: add r15, r10
    r15 = v5939;

    // 0x140f86ff1: sub r13, r15
    r13 = v5972;

    // 0x140f86ffc: imul r13, rdx
    r13 = v5974;

    // 0x140f87002: or rcx, rsi
    rcx = t41;

    // 0x140f87005: sete bl
    rbx = t42;

    // 0x140f87012: mov r11, r14
    r11 = v5812;

    // 0x140f87015: xor r11, rdi
    r11 = t43;

    // 0x140f87018: imul r11, rdi
    r11 = t44;

    // 0x140f8701c: mov rcx, r11
    rcx = v6026;

    // 0x140f8701f: shr rcx, 0x3c
    rcx = t45;

    // 0x140f87023: mov rsi, r11
    rsi = v6026;

    // 0x140f87026: shr rsi, 0x20
    rsi = t46;

    // 0x140f8702a: shr rsi, cl
    rsi = t47;

    // 0x140f8702d: and ebx, r8d
    rbx = t48;

    // 0x140f87034: xor rsi, r11
    rsi = t49;

    // 0x140f87037: imul rsi, rdi
    rsi = t50;

    // 0x140f8703b: xor rsi, rax
    rsi = t51;

    // 0x140f8703e: sub rsi, r15
    rsi = v6085;

    // 0x140f87041: sub rsi, r13
    rsi = t52;

    // 0x140f8704e: mov r8, qword ptr [rbp - 0x80]
    r8 = v3362;

    // 0x140f87052: mov r14, r8
    r14 = v6110;

    // 0x140f87055: xor r14, rdi
    r14 = t53;

    // 0x140f87058: imul r14, rdi
    r14 = t54;

    // 0x140f8705c: mov rcx, r14
    rcx = v6121;

    // 0x140f8705f: shr rcx, 0x3c
    rcx = t55;

    // 0x140f87063: mov rdx, r14
    rdx = v6121;

    // 0x140f87066: shr rdx, 0x20
    rdx = t56;

    // 0x140f8706a: shr rdx, cl
    rdx = t57;

    // 0x140f87077: add r12, rsi
    r12 = t58;

    // 0x140f8707a: imul r12, rbx
    r12 = t59;

    // 0x140f8707e: lea rax, [r12 + r13]
    rax = t60;

    // 0x140f87090: sub r11, rax
    r11 = t61;

    // 0x140f87093: sub r11, r15
    r11 = v6179;

    // 0x140f87096: xor rdx, r14
    rdx = t62;

    // 0x140f87099: imul rdx, rdi
    rdx = t63;

    // 0x140f870a7: mov rax, r8
    rax = v6110;

    // 0x140f870aa: xor rax, r14
    rax = t64;

    // 0x140f870ad: imul rax, r14
    rax = t65;

    // 0x140f870b1: mov rcx, rax
    rcx = v6217;

    // 0x140f870b4: shr rcx, 0x3c
    rcx = t66;

    // 0x140f870b8: mov rdi, rax
    rdi = v6217;

    // 0x140f870bb: shr rdi, 0x20
    rdi = t67;

    // 0x140f870bf: shr rdi, cl
    rdi = t68;

    // 0x140f870c2: xor rdi, rax
    rdi = t69;

    // 0x140f870c5: imul rdi, r14
    rdi = t70;

    // 0x140f870c9: xor rdi, rdx
    rdi = t71;

    // 0x140f870d6: mov rax, r8
    rax = v6110;

    // 0x140f870d9: xor rax, rsi
    rax = t72;

    // 0x140f870dc: imul rax, rsi
    rax = t73;

    // 0x140f870e0: mov rcx, rax
    rcx = v6275;

    // 0x140f870e3: shr rcx, 0x3c
    rcx = t74;

    // 0x140f870e7: mov r14, rax
    r14 = v6275;

    // 0x140f870ea: shr r14, 0x20
    r14 = t75;

    // 0x140f870ee: shr r14, cl
    r14 = t76;

    // 0x140f870fb: xor rcx, rdi
    rcx = t77;

    // 0x140f870fe: xor r14, rax
    r14 = t78;

    // 0x140f87101: imul r14, rsi
    r14 = t79;

    // 0x140f87105: xor r14, rdx
    r14 = t80;

    // 0x140f87112: xor rdi, r14
    rdi = t81;

    // 0x140f87115: or rdi, rcx
    rdi = t82;

    // 0x140f87122: mov rsi, r8
    rsi = v6110;

    // 0x140f87125: xor rsi, rax
    rsi = t83;

    // 0x140f87128: imul rsi, rax
    rsi = t84;

    // 0x140f8712c: mov rcx, rsi
    rcx = v6358;

    // 0x140f8712f: shr rcx, 0x3c
    rcx = t85;

    // 0x140f87133: mov r14, rsi
    r14 = v6358;

    // 0x140f87136: shr r14, 0x20
    r14 = t86;

    // 0x140f8713a: shr r14, cl
    r14 = t87;

    // 0x140f8713d: xor r14, rsi
    r14 = t88;

    // 0x140f87140: imul r14, rax
    r14 = t89;

    // 0x140f87144: xor r14, rdx
    r14 = t90;

    // 0x140f87151: xor rax, r14
    rax = t91;

    // 0x140f87154: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4826;

    // 0x140f87164: mov r14, rcx
    r14 = v6425;

    // 0x140f8716e: or rax, rdi
    rax = t92;

    // 0x140f87176: sete bl
    rbx = t93;

    // 0x140f87185: xor r8, rdi
    r8 = t94;

    // 0x140f87188: imul r8, rdi
    r8 = t95;

    // 0x140f8718c: mov rcx, r8
    rcx = v6471;

    // 0x140f8718f: shr rcx, 0x3c
    rcx = t96;

    // 0x140f87193: mov rsi, r8
    rsi = v6471;

    // 0x140f87196: shr rsi, 0x20
    rsi = t97;

    // 0x140f8719a: shr rsi, cl
    rsi = t98;

    // 0x140f8719d: xor rsi, r8
    rsi = t99;

    // 0x140f871a0: imul rsi, rdi
    rsi = t100;

    // 0x140f871a4: xor rsi, rdx
    rsi = t101;

    // 0x140f871a7: sub rsi, r15
    rsi = v6511;

    // 0x140f871aa: sub rsi, r13
    rsi = t102;

    // 0x140f871ad: sub rsi, r12
    rsi = t103;

    // 0x140f871b0: sub rsi, r11
    rsi = v6534;

    // 0x140f871bd: add rax, rsi
    rax = t104;

    // 0x140f871c0: add r9, qword ptr [rbp - 0x148]
    r9 = v3530;

    // 0x140f871c7: add r9, qword ptr [rbp - 0xb0]
    r9 = v6560;

    // 0x140f871ce: add r9, r10
    r9 = v6568;

    // 0x140f871d1: add r9, qword ptr [rbp - 8]
    r9 = t105;

    // 0x140f871d5: add r9, r11
    r9 = v6584;

    // 0x140f871e2: add rcx, r9
    rcx = t106;

    // 0x140f871e9: add rcx, rax
    rcx = v6602;

    // 0x140f871f0: mov rax, qword ptr [rbp - 0x140]
    rax = v3440;

    // 0x140f871f7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3321;

    // 0x140f871fb: sub rax, rdx
    rax = t107;

    // 0x140f871fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6056;

    // 0x140f87202: or rcx, qword ptr [rbp - 0x10]
    rcx = t108;

    // 0x140f8720a: imul rax, rcx
    rax = t109;

    // 0x140f8720e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4875;

    // 0x140f87212: sub rcx, rdx
    rcx = t110;

    // 0x140f87215: sub rcx, rax
    rcx = t111;

    // 0x140f8721c: add rcx, rax
    rcx = v6665;

    // 0x140f8721f: add rdx, rcx
    rdx = t112;

    // 0x140f87222: neg rcx
    rcx = t113;

    // 0x140f87229: mov r15, rbx
    r15 = v6455;

    // 0x140f87233: add rcx, rdx
    rcx = v6699;

    // 0x140f87242: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x140f87246: mov r11, r13
    r11 = v6753;

    // 0x140f8724c: mov rbx, r13
    rbx = v6753;

    // 0x140f8725d: mov rdx, rax
    rdx = v6780;

    // 0x140f8726b: mov rcx, r10
    rcx = v6793;

    // 0x140f87279: add rcx, r8
    rcx = v6806;

    // 0x140f8727c: mov r9, rcx
    r9 = v6810;

    // 0x140f8727f: add rcx, rdx
    rcx = v6786;

    // 0x140f8729c: add r14, r14
    r14 = v6846;

    // 0x140f872a4: add rcx, rsi
    rcx = v6861;

    // 0x140f872a7: mov rdi, rcx
    rdi = v6863;

    // 0x140f872aa: sub rcx, r14
    rcx = v6863;

    // 0x140f872c8: mov r11, r13
    r11 = v6753;

    // 0x140f872e8: mov r12, rdx
    r12 = v6837;

    // 0x140f87347: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3869;

    // 0x140f8734f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4680;

    // 0x140f87356: mov rax, qword ptr [rbp - 0xd0]
    rax = v4240;

    // 0x140f8735d: or rcx, rax
    rcx = v7123;

    // 0x140f87364: imul rcx, rdi
    rcx = v7115;

    // 0x140f8739f: mov rax, qword ptr [rbp - 0x70]
    rax = v2909;

    // 0x140f873a3: mov rdi, rax
    rdi = v7175;

    // 0x140f873a6: xor rdi, rsi
    rdi = v7173;

    // 0x140f873ad: mov rcx, rdi
    rcx = v7186;

    // 0x140f873b4: mov r9, rdi
    r9 = v7186;

    // 0x140f873cb: mov r9, rax
    r9 = v7175;

    // 0x140f873ce: xor r9, r11
    r9 = v7222;

    // 0x140f873d5: mov rcx, r9
    rcx = v7233;

    // 0x140f873dc: mov r10, r9
    r10 = v7233;

    // 0x140f873f3: mov r9, r11
    r9 = v7277;

    // 0x140f873f6: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x140f8740a: or rcx, r15
    rcx = v7301;

    // 0x140f8740d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3334;

    // 0x140f87414: sub rsi, r12
    rsi = t114;

    // 0x140f87417: imul rsi, rcx
    rsi = v7317;

    // 0x140f8741b: add rsi, r12
    rsi = t115;

    // 0x140f87425: mov r14, qword ptr [rbp - 0x110]
    r14 = v3347;

    // 0x140f8742c: mov rsi, r14
    rsi = v7348;

    // 0x140f87432: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5531;

    // 0x140f87439: mov rdi, r11
    rdi = v7360;

    // 0x140f874ad: mov r10, qword ptr [rbp - 0x100]
    r10 = v6425;

    // 0x140f874b4: mov rax, qword ptr [rbp - 0x10]
    rax = v5982;

    // 0x140f874b8: or rax, r10
    rax = v7520;

    // 0x140f874bb: or rax, qword ptr [rbp - 0x50]
    rax = t116;

    // 0x140f874bf: mov r8, rdx
    r8 = v7155;

    // 0x140f874c5: sub r9, rdi
    r9 = v7510;

    // 0x140f874c8: sub rsi, rdi
    rsi = v7352;

    // 0x140f874cb: add r8, rdi
    r8 = v7538;

    // 0x140f874ce: imul r9, qword ptr [rbp - 0x30]
    r9 = v7546;

    // 0x140f874d9: mov rdx, rax
    rdx = v7529;

    // 0x140f874dc: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6455;

    // 0x140f874e3: or rdx, r9
    rdx = v7590;

    // 0x140f874ea: imul rsi, rdx
    rsi = t117;

    // 0x140f874ee: add r8, rsi
    r8 = t118;

    // 0x140f874f8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4875;

    // 0x140f874fc: mov rax, qword ptr [rbp - 0x88]
    rax = v3349;

    // 0x140f87503: sub rax, rdi
    rax = v7637;

    // 0x140f87508: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3212;

    // 0x140f8750f: or rdx, qword ptr [rbp - 0xc0]
    rdx = v3114;

    // 0x140f8751a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4631;

    // 0x140f87521: or rdx, qword ptr [rbp - 0xa0]
    rdx = v4502;

    // 0x140f87528: or rdx, qword ptr [rbp - 0xa8]
    rdx = v4593;

    // 0x140f87532: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4240;

    // 0x140f8753e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4663;

    // 0x140f87550: mov r8, rsi
    r8 = v7663;

    // 0x140f8757d: mov rdx, r8
    rdx = v7716;

    // 0x140f87580: or rdx, qword ptr [rbp - 0x78]
    rdx = v6647;

    // 0x140f87584: mov r8, rax
    r8 = v7639;

    // 0x140f87587: imul rdx, rax
    rdx = t119;

    // 0x140f8758b: sub rsi, rdi
    rsi = v7753;

    // 0x140f8758e: add rdi, rdx
    rdi = v7783;

    // 0x140f87591: sub rsi, rdx
    rsi = t120;

    // 0x140f87594: sub r8, rdx
    r8 = t121;

    // 0x140f8759b: add rdi, rsi
    rdi = v7795;

    // 0x140f8759e: mov rax, r8
    rax = v7811;

    // 0x140f875a1: sub rax, rsi
    rax = v7831;

    // 0x140f875a8: add rax, rdi
    rax = v7823;

    // 0x140f875b2: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x140f875b9: imul rax, rcx
    rax = v7866;

    // 0x140f875c4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3635;

    // 0x140f875df: mov r11, rcx
    r11 = v7897;

    // 0x140f87618: mov rdx, rax
    rdx = v8019;

    // 0x140f87622: mov rcx, rdx
    rcx = v8037;

    // 0x140f87629: mov rsi, rdx
    rsi = v8037;

    // 0x140f87640: mov r9, rax
    r9 = v8019;

    // 0x140f8764a: mov rcx, r9
    rcx = v8084;

    // 0x140f87651: mov rdx, r9
    rdx = v8084;

    // 0x140f87673: mov r8, rax
    r8 = v8019;

    // 0x140f8767d: mov rcx, r8
    rcx = v8146;

    // 0x140f87684: mov r9, r8
    r9 = v8146;

    // 0x140f876c6: mov rcx, rax
    rcx = v8227;

    // 0x140f876cd: mov r8, rax
    r8 = v8227;

    // 0x140f87700: mov r8, qword ptr [rbp - 0x70]
    r8 = v2909;

    // 0x140f87704: mov rsi, r8
    rsi = v8301;

    // 0x140f87707: xor rsi, rdx
    rsi = v8299;

    // 0x140f8770e: mov rcx, rsi
    rcx = v8312;

    // 0x140f87715: mov rdi, rsi
    rdi = v8312;

    // 0x140f8772e: mov rdi, r8
    rdi = v8301;

    // 0x140f87731: xor rdi, rsi
    rdi = v8352;

    // 0x140f87738: mov rcx, rdi
    rcx = v8363;

    // 0x140f8773b: mov r8, rdi
    r8 = v8363;

    // 0x140f87746: shr rdi, cl
    rdi = v8378;

    // 0x140f87752: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3388;

    // 0x140f87759: mov rcx, rdx
    rcx = v8410;

    // 0x140f8775c: and rcx, 0xffffffffffffff00
    rcx = t122;

    // 0x140f87763: or rax, rcx
    rax = v8414;

    // 0x140f87779: or r12, rcx
    r12 = t123;

    // 0x140f87786: imul r12, rsi
    r12 = t124;

    // 0x140f87794: imul rdi, rax
    rdi = t125;

    // 0x140f87798: add r12, rdi
    r12 = t126;

    // 0x140f8779f: imul r12, qword ptr [rbp - 0x30]
    r12 = v8475;

    // 0x140f877ae: imul rcx, rdx
    rcx = t127;

    // 0x140f877b2: sub rdi, r12
    rdi = t128;

    // 0x140f877b5: add rcx, rdi
    rcx = t129;

    // 0x140f877bc: add r12, rcx
    r12 = v8494;

    // 0x140f877c6: sub rdi, rcx
    rdi = v8504;

    // 0x140f877da: mov r8, qword ptr [rbp - 0x108]
    r8 = v4462;

    // 0x140f877e1: mov rsi, r8
    rsi = v8564;

    // 0x140f877e4: xor rsi, rdx
    rsi = v8562;

    // 0x140f877eb: mov rcx, rsi
    rcx = v8575;

    // 0x140f877f2: mov r9, rsi
    r9 = v8575;

    // 0x140f87806: xor r8, rdi
    r8 = v8604;

    // 0x140f8780d: mov rcx, r8
    rcx = v8613;

    // 0x140f87814: mov r10, r8
    r10 = v8613;

    // 0x140f87825: mov rdx, r9
    rdx = v8649;

    // 0x140f878a8: imul rax, rbx
    rax = t130;

    // 0x140f878ac: add rax, r12
    rax = t131;

    // 0x140f878be: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3347;

    // 0x140f87902: mov r10, qword ptr [rbp - 0x118]
    r10 = v3635;

    // 0x140f87963: mov rdi, rax
    rdi = v9105;

    // 0x140f8796d: mov rcx, rdi
    rcx = v9123;

    // 0x140f87974: mov rsi, rdi
    rsi = v9123;

    // 0x140f8798f: mov r8, rax
    r8 = v9105;

    // 0x140f87999: mov rcx, r8
    rcx = v9174;

    // 0x140f879a0: mov rdx, r8
    rdx = v9174;

    // 0x140f879be: mov r9, rax
    r9 = v9105;

    // 0x140f879c8: mov rcx, r9
    rcx = v9232;

    // 0x140f879cf: mov rdi, r9
    rdi = v9232;

    // 0x140f87a01: mov rcx, rax
    rcx = v9297;

    // 0x140f87a08: mov r8, rax
    r8 = v9297;

    // 0x140f87a3f: mov rax, qword ptr [rbp - 0x178]
    rax = v7386;

    // 0x140f87a46: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7920;

    // 0x140f87a57: mov r14, qword ptr [rbp - 0x98]
    r14 = v8414;

    // 0x140f87a5e: or r12, r14
    r12 = v9398;

    // 0x140f87a6b: imul r12, rax
    r12 = t132;

    // 0x140f87a6f: mov r13, qword ptr [rbp - 0x170]
    r13 = v8543;

    // 0x140f87a76: add r12, r13
    r12 = t133;

    // 0x140f87a79: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4680;

    // 0x140f87a84: mov rbx, qword ptr [rbp - 0x168]
    rbx = v8824;

    // 0x140f87a8b: add rbx, r12
    rbx = v9429;

    // 0x140f87a8e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3388;

    // 0x140f87a95: add rdx, r13
    rdx = t134;

    // 0x140f87a98: sub rdx, r12
    rdx = v9441;

    // 0x140f87a9b: mov rax, rdx
    rax = v9449;

    // 0x140f87a9e: mov r10, rdx
    r10 = v9449;

    // 0x140f87aaf: mov r11, qword ptr [rbp - 0x180]
    r11 = v7447;

    // 0x140f87abb: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4935;

    // 0x140f87ac2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5309;

    // 0x140f87ac9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5328;

    // 0x140f87ae5: mov rdx, r11
    rdx = v9507;

    // 0x140f87aef: mov rcx, rdx
    rcx = v9525;

    // 0x140f87af6: mov rsi, rdx
    rsi = v9525;

    // 0x140f87b0d: mov r9, r11
    r9 = v9507;

    // 0x140f87b17: mov rcx, r9
    rcx = v9572;

    // 0x140f87b1e: mov rdx, r9
    rdx = v9572;

    // 0x140f87b40: mov r8, r11
    r8 = v9507;

    // 0x140f87b4a: mov rcx, r8
    rcx = v9634;

    // 0x140f87b51: mov r9, r8
    r9 = v9634;

    // 0x140f87b8c: mov r9, r11
    r9 = v9507;

    // 0x140f87b96: mov rcx, r9
    rcx = v9717;

    // 0x140f87b9d: mov r8, r9
    r8 = v9717;

    // 0x140f87bc3: mov r11, qword ptr [rbp - 0x130]
    r11 = v2878;

    // 0x140f87bca: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6614;

    // 0x140f87bd1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6732;

    // 0x140f87bdc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7329;

    // 0x140f87be7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7616;

    // 0x140f87bf2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7845;

    // 0x140f87bfd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7878;

    // 0x140f87c0b: or rcx, r14
    rcx = v9398;

    // 0x140f87c18: imul rcx, rdx
    rcx = t135;

    // 0x140f87c1c: sub rcx, r12
    rcx = v9878;

    // 0x140f87c1f: sub rcx, rax
    rcx = v9882;

    // 0x140f87c22: add rcx, r13
    rcx = t136;

    // 0x140f87c25: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8475;

    // 0x140f87c29: sub rdx, qword ptr [rbp - 0xa0]
    rdx = t137;

    // 0x140f87c30: sub rdx, r12
    rdx = v9908;

    // 0x140f87c33: mov r13, qword ptr [rbp - 0x30]
    r13 = v3274;

    // 0x140f87c37: imul rcx, r13
    rcx = v9898;

    // 0x140f87c3b: sub rdx, rax
    rdx = v9916;

    // 0x140f87c3e: add rax, rcx
    rax = v9926;

    // 0x140f87c41: sub rdx, rcx
    rdx = t138;

    // 0x140f87c44: add rbx, rax
    rbx = t139;

    // 0x140f87c47: sub r10, rax
    r10 = t140;

    // 0x140f87c4a: imul rdx, r13
    rdx = v9946;

    // 0x140f87c4e: add rbx, rdx
    rbx = t141;

    // 0x140f87c51: sub r10, rdx
    r10 = t142;

    // 0x140f87c54: mov r14, qword ptr [rbp - 0x10]
    r14 = v7594;

    // 0x140f87c58: imul r10, r14
    r10 = t143;

    // 0x140f87c5c: add r10, rbx
    r10 = t144;

    // 0x140f87c66: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3414;

    // 0x140f87c6d: mov eax, r9d
    rax = t145;

    // 0x140f87c7a: imul rcx, rax
    rcx = t146;

    // 0x140f87c7e: mov rax, qword ptr [rbp - 0xb8]
    rax = v8673;

    // 0x140f87ca3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3401;

    // 0x140f87caa: mov rdi, rdx
    rdi = v10046;

    // 0x140f87cad: imul rdi, rax
    rdi = t147;

    // 0x140f87cb4: imul rax, rdx
    rax = t148;

    // 0x140f87cc2: imul rdx, r8
    rdx = t149;

    // 0x140f87cca: add rcx, rdi
    rcx = t150;

    // 0x140f87ccd: add rsi, rdi
    rsi = t151;

    // 0x140f87cd0: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4663;

    // 0x140f87cdb: sub rsi, rcx
    rsi = v10083;

    // 0x140f87ce8: add rdi, rsi
    rdi = t152;

    // 0x140f87ceb: mov r10, r15
    r10 = v9423;

    // 0x140f87cf2: add rdi, rcx
    rdi = v10093;

    // 0x140f87cf5: sub rax, rdi
    rax = v10061;

    // 0x140f87cf8: mov rcx, rax
    rcx = v10129;

    // 0x140f87cfb: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5531;

    // 0x140f87d06: add rdi, rcx
    rdi = v10141;

    // 0x140f87d09: sub rax, rcx
    rax = v10129;

    // 0x140f87d0c: add rdx, rdi
    rdx = v10067;

    // 0x140f87d16: add rdx, rdi
    rdx = v10161;

    // 0x140f87d19: sub rax, rdi
    rax = v10153;

    // 0x140f87d1c: mov rsi, r14
    rsi = v9990;

    // 0x140f87d1f: imul rax, r14
    rax = t153;

    // 0x140f87d23: add rax, rdx
    rax = t154;

    // 0x140f87d2d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7716;

    // 0x140f87d31: or rcx, r14
    rcx = v9990;

    // 0x140f87d3e: imul rax, rcx
    rax = t155;

    // 0x140f87d42: mov rdx, rcx
    rdx = v10224;

    // 0x140f87d4f: add rcx, rax
    rcx = t156;

    // 0x140f87d52: imul rcx, r9
    rcx = t157;

    // 0x140f87d5d: mov rax, qword ptr [rbp - 0x138]
    rax = v3427;

    // 0x140f87d64: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4743;

    // 0x140f87d6b: sub rax, rcx
    rax = v10264;

    // 0x140f87d6e: imul rax, rdx
    rax = t158;

    // 0x140f87d72: add rax, rcx
    rax = v10276;

    // 0x140f87d7c: or rsi, r13
    rsi = t159;

    // 0x140f87d7f: or rsi, qword ptr [rbp - 0xd0]
    rsi = t160;

    // 0x140f87d86: mov r8, qword ptr [rbp - 0x140]
    r8 = v3440;

    // 0x140f87d8d: mov rax, r8
    rax = v10313;

    // 0x140f87d90: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4462;

    // 0x140f87d97: sub rax, rcx
    rax = v10315;

    // 0x140f87d9a: or rsi, rbx
    rsi = v10306;

    // 0x140f87d9d: imul rsi, rax
    rsi = t161;

    // 0x140f87da1: add rsi, rcx
    rsi = v10334;

    // 0x140f87dab: mov r14, qword ptr [rbp - 0x68]
    r14 = v7125;

    // 0x140f87daf: mov rax, r14
    rax = v10357;

    // 0x140f87db2: imul rax, r8
    rax = v10313;

    // 0x140f87dc0: mov rsi, rax
    rsi = v10361;

    // 0x140f87dc3: imul rax, rdx
    rax = t162;

    // 0x140f87dcb: imul rcx, r8
    rcx = t163;

    // 0x140f87dd9: imul rsi, rdi
    rsi = t164;

    // 0x140f87de5: imul rdx, r8
    rdx = t165;

    // 0x140f87de9: imul r8, rdi
    r8 = t166;

    // 0x140f87ded: mov r15, r8
    r15 = v10402;

    // 0x140f87dfa: sub rdi, qword ptr [rbp - 0x120]
    rdi = v10408;

    // 0x140f87e05: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5132;

    // 0x140f87e09: sub rsi, rdi
    rsi = v10422;

    // 0x140f87e14: add rsi, rdi
    rsi = v10418;

    // 0x140f87e1b: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v5575;

    // 0x140f87e22: sub r8, rsi
    r8 = v10466;

    // 0x140f87e3c: imul r9, r14
    r9 = v10486;

    // 0x140f87e40: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3453;

    // 0x140f87e47: add r13, rdx
    r13 = t167;

    // 0x140f87e4a: add r13, rax
    r13 = t168;

    // 0x140f87e66: mov r14, rax
    r14 = v10369;

    // 0x140f87e69: sub r14, rbx
    r14 = v10532;

    // 0x140f87e6c: add r14, r15
    r14 = t169;

    // 0x140f87e6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3274;

    // 0x140f87e73: imul r14, rsi
    r14 = v10542;

    // 0x140f87e77: sub r13, rbx
    r13 = v10502;

    // 0x140f87e7a: sub r13, r14
    r13 = t170;

    // 0x140f87e7d: add rdx, qword ptr [rbp - 0x18]
    rdx = t171;

    // 0x140f87e81: mov r15, r13
    r15 = v10564;

    // 0x140f87e84: mov r12, qword ptr [rbp - 0x78]
    r12 = v6647;

    // 0x140f87e88: imul r15, r12
    r15 = t172;

    // 0x140f87e8c: sub rdx, rbx
    rdx = v10572;

    // 0x140f87e8f: sub rdx, r15
    rdx = t173;

    // 0x140f87e92: add rdx, rax
    rdx = t174;

    // 0x140f87e95: add rbx, rcx
    rbx = v10375;

    // 0x140f87e98: add rbx, qword ptr [rbp - 0x28]
    rbx = t175;

    // 0x140f87e9c: sub rdx, r14
    rdx = t176;

    // 0x140f87e9f: add rbx, r14
    rbx = t177;

    // 0x140f87ea2: sub r13, r15
    r13 = t178;

    // 0x140f87ea5: add rbx, r15
    rbx = t179;

    // 0x140f87ea8: mov r10, qword ptr [rbp - 0x100]
    r10 = v6425;

    // 0x140f87eb3: sub r13, rdx
    r13 = v10644;

    // 0x140f87eb6: add rbx, rdx
    rbx = v10652;

    // 0x140f87eb9: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6455;

    // 0x140f87ec4: add rbx, r13
    rbx = v10674;

    // 0x140f87ec7: mov r15, qword ptr [rbp - 0x130]
    r15 = v2878;

    // 0x140f87ed5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5883;

    // 0x140f87edc: sub rcx, rdi
    rcx = v10709;

    // 0x140f87edf: sub rcx, qword ptr [rbp - 0x40]
    rcx = v10711;

    // 0x140f87ee3: sub rcx, r11
    rcx = v10719;

    // 0x140f87ef3: mov rax, qword ptr [rbp - 0x148]
    rax = v3530;

    // 0x140f87efa: add rax, qword ptr [rbp - 0x10]
    rax = v10745;

    // 0x140f87efe: add rax, r11
    rax = v10747;

    // 0x140f87f01: mov rdx, rax
    rdx = v10755;

    // 0x140f87f15: add rax, rcx
    rax = v10767;

    // 0x140f87f1f: mov rax, qword ptr [rbp - 0x68]
    rax = v7125;

    // 0x140f87f2d: imul rax, rcx
    rax = v10800;

    // 0x140f87f31: sub r9, r8
    r9 = v10488;

    // 0x140f87f3b: sub r9, rcx
    r9 = v10806;

    // 0x140f87f3e: mov rdi, rcx
    rdi = v10822;

    // 0x140f87f4e: imul rcx, r12
    rcx = t180;

    // 0x140f87f52: sub r9, rcx
    r9 = t181;

    // 0x140f87f5f: add rdx, r9
    rdx = t182;

    // 0x140f87f66: sub r9, rdx
    r9 = v10850;

    // 0x140f87f73: add rsi, r9
    rsi = t183;

    // 0x140f87f81: add rax, r8
    rax = v10894;

    // 0x140f87f84: add rax, rdi
    rax = v10902;

    // 0x140f87f87: add rax, rcx
    rax = t184;

    // 0x140f87f8a: add rax, rdx
    rax = v10918;

    // 0x140f87f8d: add rax, rsi
    rax = v10926;

    // 0x140f87f9a: add rcx, rax
    rcx = t185;

    // 0x140f87f9d: add rcx, qword ptr [rbp - 0x80]
    rcx = t186;

    // 0x140f87fa1: mov r12, r15
    r12 = v10696;

    // 0x140f87fab: pop rbp
    rbp = v2057;

    // 0x1403e36eb: mov rsp, r12
    rsp = v10960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9802;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9815;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9828;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9841;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9854;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9996;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10203;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10249;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10280;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10338;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10688;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e36fb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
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
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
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

    // 0x14049f88c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140179bbe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140179bcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f8658a: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f865a5: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x140f865ca: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2845e13cb5105a7a;

    // 0x140f865dd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2841;

    // 0x140f86604: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140f866b3: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x140f866c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3114;

    // 0x140f866d8: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2909;

    // 0x140f8670d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3212;

    // 0x140f86742: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3274;

    // 0x140f86750: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v3303;

    // 0x140f8675b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t271;
    *(uint8_t*)0x7fff001fedce = t272;
    *(uint8_t*)0x7fff001fedcd = t273;
    *(uint8_t*)0x7fff001fedcc = t274;
    *(uint8_t*)0x7fff001fedcb = t275;
    *(uint8_t*)0x7fff001fedca = t276;
    *(uint8_t*)0x7fff001fedc9 = t277;
    *(uint64_t*)0x7fff001fedc8 = v3321;

    // 0x140f86763: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v3334;

    // 0x140f86772: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t285;
    *(uint8_t*)0x7fff001fedae = t286;
    *(uint8_t*)0x7fff001fedad = t287;
    *(uint8_t*)0x7fff001fedac = t288;
    *(uint8_t*)0x7fff001fedab = t289;
    *(uint8_t*)0x7fff001fedaa = t290;
    *(uint8_t*)0x7fff001feda9 = t291;
    *(uint64_t*)0x7fff001feda8 = v3349;

    // 0x140f86780: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v3362;

    // 0x140f8678b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3375;

    // 0x140f86799: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t299;
    *(uint8_t*)0x7fff001fed0e = t300;
    *(uint8_t*)0x7fff001fed0d = t301;
    *(uint8_t*)0x7fff001fed0c = t302;
    *(uint8_t*)0x7fff001fed0b = t303;
    *(uint8_t*)0x7fff001fed0a = t304;
    *(uint8_t*)0x7fff001fed09 = t305;
    *(uint64_t*)0x7fff001fed08 = v3388;

    // 0x140f867a7: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t306;
    *(uint8_t*)0x7fff001fec7e = t307;
    *(uint8_t*)0x7fff001fec7d = t308;
    *(uint8_t*)0x7fff001fec7c = t309;
    *(uint8_t*)0x7fff001fec7b = t310;
    *(uint8_t*)0x7fff001fec7a = t311;
    *(uint8_t*)0x7fff001fec79 = t312;
    *(uint64_t*)0x7fff001fec78 = v3401;

    // 0x140f867b5: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t313;
    *(uint8_t*)0x7fff001fec86 = t314;
    *(uint8_t*)0x7fff001fec85 = t315;
    *(uint8_t*)0x7fff001fec84 = t316;
    *(uint8_t*)0x7fff001fec83 = t317;
    *(uint8_t*)0x7fff001fec82 = t318;
    *(uint8_t*)0x7fff001fec81 = t319;
    *(uint64_t*)0x7fff001fec80 = v3414;

    // 0x140f867c3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t320;
    *(uint8_t*)0x7fff001fecfe = t321;
    *(uint8_t*)0x7fff001fecfd = t322;
    *(uint8_t*)0x7fff001fecfc = t323;
    *(uint8_t*)0x7fff001fecfb = t324;
    *(uint8_t*)0x7fff001fecfa = t325;
    *(uint8_t*)0x7fff001fecf9 = t326;
    *(uint64_t*)0x7fff001fecf8 = v3427;

    // 0x140f867d1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t327;
    *(uint8_t*)0x7fff001fecf6 = t328;
    *(uint8_t*)0x7fff001fecf5 = t329;
    *(uint8_t*)0x7fff001fecf4 = t330;
    *(uint8_t*)0x7fff001fecf3 = t331;
    *(uint8_t*)0x7fff001fecf2 = t332;
    *(uint8_t*)0x7fff001fecf1 = t333;
    *(uint64_t*)0x7fff001fecf0 = v3440;

    // 0x140f867df: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t334;
    *(uint8_t*)0x7fff001fec76 = t335;
    *(uint8_t*)0x7fff001fec75 = t336;
    *(uint8_t*)0x7fff001fec74 = t337;
    *(uint8_t*)0x7fff001fec73 = t338;
    *(uint8_t*)0x7fff001fec72 = t339;
    *(uint8_t*)0x7fff001fec71 = t340;
    *(uint64_t*)0x7fff001fec70 = v3453;

    // 0x140f867e6: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2878;

    // 0x140f867ed: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140f8681e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3515;

    // 0x140f86828: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xd8;
    *(uint8_t*)0x7fff001fecee = 0xb4;
    *(uint8_t*)0x7fff001feced = 0xbf;
    *(uint8_t*)0x7fff001fecec = 0xd2;
    *(uint8_t*)0x7fff001feceb = 0xd;
    *(uint8_t*)0x7fff001fecea = 0xbf;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v3530;

    // 0x140f86833: cmp rdx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f86884: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140f8688a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140f868a0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3347;

    // 0x140f868be: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3635;

    // 0x140f868cf: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfff07c00;

    // 0x140f868dc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f86905: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3869;

    // 0x140f86a1f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4240;

    // 0x140f86b12: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4502;

    // 0x140f86b33: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4462;

    // 0x140f86b5f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4593;

    // 0x140f86b7d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4631;

    // 0x140f86b8e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4663;

    // 0x140f86b9f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4680;

    // 0x140f86c03: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfe4f2f0f7eeb2e4f;

    // 0x140f86c19: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfe4f2f0f7eeb2e50;

    // 0x140f86c85: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xf0;
    *(uint64_t*)0x7fff001fec98 = v4935;

    // 0x140f86cb9: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4875;

    // 0x140f86d38: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5132;

    // 0x140f86dbb: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4826;

    // 0x140f86dc3: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5309;

    // 0x140f86dd1: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5328;

    // 0x140f86e1a: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4743;

    // 0x140f86e4f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd16e436d3dc4a5ee;

    // 0x140f86e81: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5531;

    // 0x140f86e98: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x41;
    *(uint8_t*)0x7fff001fec8e = 0xd1;
    *(uint8_t*)0x7fff001fec8d = 0xfd;
    *(uint8_t*)0x7fff001fec8c = 0x9d;
    *(uint8_t*)0x7fff001fec8b = 0x21;
    *(uint8_t*)0x7fff001fec8a = 0x38;
    *(uint8_t*)0x7fff001fec89 = 0x9f;
    *(uint64_t*)0x7fff001fec88 = v5575;

    // 0x140f86fad: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0xd6;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0xb7;
    *(uint8_t*)0x7fff001fed43 = 0x7d;
    *(uint8_t*)0x7fff001fed42 = 0xa1;
    *(uint8_t*)0x7fff001fed41 = 0x56;
    *(uint64_t*)0x7fff001fed40 = v5883;

    // 0x140f86fba: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v5877;

    // 0x140f86ff8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5982;

    // 0x140f8702d: and ebx, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x140f87030: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t342;
    *(uint8_t*)0x7fff001fede6 = t343;
    *(uint8_t*)0x7fff001fede5 = t344;
    *(uint8_t*)0x7fff001fede4 = t345;
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint64_t*)0x7fff001fede0 = v6056;

    // 0x140f87082: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t349;
    *(uint8_t*)0x7fff001fee2e = t350;
    *(uint8_t*)0x7fff001fee2d = t351;
    *(uint8_t*)0x7fff001fee2c = t352;
    *(uint8_t*)0x7fff001fee2b = t353;
    *(uint8_t*)0x7fff001fee2a = t354;
    *(uint8_t*)0x7fff001fee29 = t355;
    *(uint64_t*)0x7fff001fee28 = v6164;

    // 0x140f87167: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6425;

    // 0x140f871ec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v6614;

    // 0x140f87206: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v6647;

    // 0x140f8722c: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6455;

    // 0x140f87236: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v6732;

    // 0x140f872f2: cmp r8, r9
    *(bytes<0>*)<sym> = v6806;

    // 0x140f872f9: cmp rdx, r9
    *(bytes<0>*)<sym> = v6837;

    // 0x140f8730b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87326: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7125;

    // 0x140f8741e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v7329;

    // 0x140f8744c: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint32_t*)0x7fff001fedd8 = 0x400;

    // 0x140f87456: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xbc;
    *(uint8_t*)0x7fff001fecba = 0xb8;
    *(uint8_t*)0x7fff001fecb9 = 0x6b;
    *(uint64_t*)0x7fff001fecb8 = v7386;

    // 0x140f87480: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7447;

    // 0x140f87487: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x400;

    // 0x140f874e6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v7594;

    // 0x140f874f1: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t391;
    *(uint8_t*)0x7fff001feda6 = t392;
    *(uint8_t*)0x7fff001feda5 = t393;
    *(uint8_t*)0x7fff001feda4 = t394;
    *(uint8_t*)0x7fff001feda3 = t395;
    *(uint8_t*)0x7fff001feda2 = t396;
    *(uint8_t*)0x7fff001feda1 = t397;
    *(uint64_t*)0x7fff001feda0 = v7616;

    // 0x140f87556: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7716;

    // 0x140f87579: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x6;
    *(uint8_t*)0x7fff001fee1e = 0x13;
    *(uint8_t*)0x7fff001fee1d = 0x28;
    *(uint8_t*)0x7fff001fee1c = 0x63;
    *(uint8_t*)0x7fff001fee1b = 0xa7;
    *(uint8_t*)0x7fff001fee1a = 0x6b;
    *(uint8_t*)0x7fff001fee19 = 0xb5;
    *(uint64_t*)0x7fff001fee18 = v7753;

    // 0x140f875ab: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t398;
    *(uint8_t*)0x7fff001fedae = t399;
    *(uint8_t*)0x7fff001fedad = t400;
    *(uint8_t*)0x7fff001fedac = t401;
    *(uint8_t*)0x7fff001fedab = t402;
    *(uint8_t*)0x7fff001fedaa = t403;
    *(uint8_t*)0x7fff001feda9 = t404;
    *(uint64_t*)0x7fff001feda8 = v7845;

    // 0x140f875c0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7878;

    // 0x140f875db: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v7920;

    // 0x140f875e6: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140f875f0: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f875f5: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint32_t*)0x7fff001fed70 = 0x400;

    // 0x140f87604: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140f87766: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t405;
    *(uint8_t*)0x7fff001fed9e = t406;
    *(uint8_t*)0x7fff001fed9d = t407;
    *(uint8_t*)0x7fff001fed9c = t408;
    *(uint8_t*)0x7fff001fed9b = t409;
    *(uint8_t*)0x7fff001fed9a = t410;
    *(uint8_t*)0x7fff001fed99 = t411;
    *(uint64_t*)0x7fff001fed98 = v8414;

    // 0x140f8779b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t412;
    *(uint8_t*)0x7fff001fedc6 = t413;
    *(uint8_t*)0x7fff001fedc5 = t414;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint8_t*)0x7fff001fedc3 = t416;
    *(uint8_t*)0x7fff001fedc2 = t417;
    *(uint8_t*)0x7fff001fedc1 = t418;
    *(uint64_t*)0x7fff001fedc0 = v8475;

    // 0x140f877bf: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v8524;

    // 0x140f877c9: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t426;
    *(uint8_t*)0x7fff001fecc6 = t427;
    *(uint8_t*)0x7fff001fecc5 = t428;
    *(uint8_t*)0x7fff001fecc4 = t429;
    *(uint8_t*)0x7fff001fecc3 = t430;
    *(uint8_t*)0x7fff001fecc2 = t431;
    *(uint8_t*)0x7fff001fecc1 = t432;
    *(uint64_t*)0x7fff001fecc0 = v8543;

    // 0x140f87828: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x6d;
    *(uint8_t*)0x7fff001fed8e = 0x88;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x50;
    *(uint64_t*)0x7fff001fed88 = v8649;

    // 0x140f87836: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xe4;
    *(uint8_t*)0x7fff001fed7e = 0xce;
    *(uint8_t*)0x7fff001fed7d = 0xc2;
    *(uint8_t*)0x7fff001fed7c = 0xea;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0x29;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v8673;

    // 0x140f87885: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140f878af: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t433;
    *(uint8_t*)0x7fff001fecce = t434;
    *(uint8_t*)0x7fff001feccd = t435;
    *(uint8_t*)0x7fff001feccc = t436;
    *(uint8_t*)0x7fff001feccb = t437;
    *(uint8_t*)0x7fff001fecca = t438;
    *(uint8_t*)0x7fff001fecc9 = t439;
    *(uint64_t*)0x7fff001fecc8 = v8824;

    // 0x140f878cc: cmp r12d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f878d7: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140f87925: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87948: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f87aa9: cmp ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f87ad0: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v9487;

    // 0x140f87bce: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v9789;

    // 0x140f87bd8: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v9802;

    // 0x140f87be3: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v9815;

    // 0x140f87bee: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t461;
    *(uint8_t*)0x7fff001fee8e = t462;
    *(uint8_t*)0x7fff001fee8d = t463;
    *(uint8_t*)0x7fff001fee8c = t464;
    *(uint8_t*)0x7fff001fee8b = t465;
    *(uint8_t*)0x7fff001fee8a = t466;
    *(uint8_t*)0x7fff001fee89 = t467;
    *(uint64_t*)0x7fff001fee88 = v9828;

    // 0x140f87bf9: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v9841;

    // 0x140f87c01: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9854;

    // 0x140f87c5f: mov qword ptr [r11 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t475;
    *(uint8_t*)0x7fff001fef3e = t476;
    *(uint8_t*)0x7fff001fef3d = t477;
    *(uint8_t*)0x7fff001fef3c = t478;
    *(uint8_t*)0x7fff001fef3b = t479;
    *(uint8_t*)0x7fff001fef3a = t480;
    *(uint8_t*)0x7fff001fef39 = t481;
    *(uint64_t*)0x7fff001fef38 = v9996;

    // 0x140f87c6d: mov eax, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x140f87d26: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v10203;

    // 0x140f87d56: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
    *(uint64_t*)0x7fff001fef60 = v10249;

    // 0x140f87d75: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v10280;

    // 0x140f87da4: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
    *(uint64_t*)0x7fff001fef98 = v10338;

    // 0x140f87ddd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v10381;

    // 0x140f87e10: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10432;

    // 0x140f87e17: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10447;

    // 0x140f87ece: mov qword ptr [r15 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v10688;

    // 0x140f87f18: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb8;
    *(uint8_t*)0x7fff001fefde = 0xd7;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x6f;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v10779;

    // 0x1403e36ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1403e36f3;

    // 0x1403e36fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1403e36ff;

    // 0x123c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
