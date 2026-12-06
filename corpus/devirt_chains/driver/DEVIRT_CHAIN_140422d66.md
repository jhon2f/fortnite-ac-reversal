# Devirtualized pseudocode — chain driver_140422d66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422d66` |
| seed | `0x5b9f62701e5172b4` |
| insns_emulated | `4000` |
| expected_insns | `1703` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33792` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1564 |
| raw mem_writes | 6159 |
| stmts after lifting | 3332 |
| constant-only writes before fold | 1932 |
| constant-only writes after fold  | 1932 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1143 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.05 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33794
```

## CSE common sub-expressions

```
    t1 = (v3509 * v3012)
    t2 = (v3528 & v3526)
    t3 = (v3537 & v3526)
    t4 = (v3546 + 0x14)
    t5 = (v3548 & v3526)
    t6 = (v3511 >> 0x22)
    t7 = zext<?>(v3588)
    t8 = zext<?>(v3622)
    t9 = (v3623 << 0x22)
   t10 = (v3556 - v3640)
   t11 = (v3642 + v3633)
   t12 = zext<?>(v4453)
   t13 = (v4475 & v4464)
   t14 = concat(0x0, (((~(v4493) & ~(v4497)) == 1) ? 0x1 : 0x0))
   t15 = (v4501 + 0x14)
   t16 = (v4503 & v4464)
   t17 = zext<?>(v4526)
   t18 = (v4527 << 0x22)
   t19 = (v4511 - v4542)
   t20 = (v4544 + v4535)
   t21 = (v5377 ^ v5373)
   t22 = (v5379 * v5373)
   t23 = (v5390 >> 0x3c)
   t24 = (v5399 >> 0x20)
   t25 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t26 = (v5408 ^ v5386)
   t27 = (v5436 * v5373)
   t28 = (v5449 ^ v5447)
   t29 = (v5451 * v5447)
   t30 = (v5462 >> 0x3c)
   t31 = (v5471 >> 0x20)
   t32 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t33 = (v5480 ^ v5458)
   t34 = (v5487 * v5447)
   t35 = (v5494 ^ v5443)
   t36 = (v5584 ^ v5577)
   t37 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
   t38 = (v5611 ^ v5609)
   t39 = (v5613 * v5609)
   t40 = (v5624 >> 0x3c)
   t41 = (v5633 >> 0x20)
   t42 = (v5635 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
   t43 = (v5642 ^ v5620)
   t44 = (v5649 * v5609)
   t45 = (v5656 ^ v5443)
   t46 = (v5678 ^ v5660)
   t47 = concat(0x0, ((v5692 == 1) ? 0x1 : 0x0))
   t48 = (v5705 ^ v5703)
   t49 = (v5707 * v5703)
   t50 = (v5718 >> 0x3c)
   t51 = (v5727 >> 0x20)
   t52 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
   t53 = (v5736 ^ v5714)
   t54 = (v5743 * v5703)
   t55 = (v5750 ^ v5443)
   t56 = (v5761 ^ v5754)
   t57 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
   t58 = (v5790 ^ v5786)
   t59 = (v5792 * v5786)
   t60 = (v5803 >> 0x3c)
   t61 = (v5812 >> 0x20)
   t62 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
   t63 = (v5821 ^ v5799)
   t64 = (v5828 * v5786)
   t65 = (v5841 ^ v5839)
   t66 = (v5843 * v5839)
   t67 = (v5854 >> 0x3c)
   t68 = (v5863 >> 0x20)
   t69 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
   t70 = (v5872 ^ v5850)
   t71 = (v5879 * v5839)
   t72 = (v5886 ^ v5835)
   t73 = (v5899 ^ v5897)
   t74 = (v5901 * v5897)
   t75 = (v5912 >> 0x3c)
   t76 = (v5921 >> 0x20)
   t77 = (v5923 >> (zext<64>(extract<7:0>(v5914)) & 0x3f))
   t78 = (v5937 ^ v5890)
   t79 = (v5930 ^ v5908)
   t80 = (v5959 * v5897)
   t81 = (v5966 ^ v5835)
   t82 = (v5988 ^ v5970)
   t83 = concat(0x0, ((v6002 == 1) ? 0x1 : 0x0))
   t84 = (v5788 ^ v6013)
   t85 = (v6015 * v6013)
   t86 = (v6026 >> 0x3c)
   t87 = (v6035 >> 0x20)
   t88 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
   t89 = (v6044 ^ v6022)
   t90 = (v6051 * v6013)
   t91 = (v6058 ^ v5835)
   t92 = (v6069 ^ v6062)
   t93 = (v5997 | v5946)
   t94 = (v5593 | v6071)
   t95 = (v6096 | v6089)
   t96 = (v6103 | v5687)
   t97 = (v6110 | v5770)
   t98 = concat(0x0, ((v6129 == 0) ? 0x1 : 0x0))
   t99 = (v6157 * v6131)
  t100 = (v6163 + v6159)
  t101 = (v6165 + v6149)
  t102 = (v6519 * v6131)
  t103 = (v6549 + v6557)
  t104 = (v6590 * v6131)
  t105 = (v6612 + v6598)
  t106 = (v6953 | v5939)
  t107 = concat(0x0, ((v6960 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6971)
  t109 = zext<?>(v6974)
  t110 = (v6975 * v6725)
  t111 = (v7003 & v6999)
  t112 = (v7030 - v6923)
  t113 = (v7001 >> 0x24)
  t114 = (v7465 - v7467)
  t115 = (v7469 + v7458)
  t116 = (v7485 - v7467)
  t117 = (v7467 + v7495)
  t118 = (v7477 - v7495)
  t119 = (v7517 + v7509)
  t120 = (v8115 ^ v8111)
  t121 = (v8117 * v8111)
  t122 = (v8128 >> 0x3c)
  t123 = (v8137 >> 0x20)
  t124 = (v8139 >> (zext<64>(extract<7:0>(v8130)) & 0x3f))
  t125 = (v8155 ^ v8153)
  t126 = (v8157 * v8153)
  t127 = (v8168 >> 0x3c)
  t128 = (v8177 >> 0x20)
  t129 = (v8179 >> (zext<64>(extract<7:0>(v8170)) & 0x3f))
  t130 = (v8146 ^ v8124)
  t131 = (v8193 * v8111)
  t132 = (v8186 ^ v8164)
  t133 = (v8204 * v8153)
  t134 = (v8200 ^ v8211)
  t135 = (v8273 ^ v8266)
  t136 = concat(0x8a04619a12ab2e, ((v8280 == 1) ? 0x1 : 0x0))
  t137 = (v8303 ^ v8301)
  t138 = (v8305 * v8301)
  t139 = (v8316 >> 0x3c)
  t140 = (v8325 >> 0x20)
  t141 = (v8327 >> (zext<64>(extract<7:0>(v8318)) & 0x3f))
  t142 = (v8334 ^ v8312)
  t143 = (v8381 * v8301)
  t144 = (v8388 ^ v8211)
  t145 = (v8399 ^ v8392)
  t146 = concat(0x1, ((v8406 == 1) ? 0x1 : 0x0))
  t147 = (v8427 ^ v8425)
  t148 = (v8429 * v8425)
  t149 = (v8440 >> 0x3c)
  t150 = (v8449 >> 0x20)
  t151 = (v8451 >> (zext<64>(extract<7:0>(v8442)) & 0x3f))
  t152 = (v8458 ^ v8436)
  t153 = (v8491 * v8425)
  t154 = (v8498 ^ v8211)
  t155 = (v8509 ^ v8502)
  t156 = concat(0x7fff001fed, ((v8516 == 1) ? 0x1 : 0x0))
  t157 = (v8537 ^ v8535)
  t158 = (v8539 * v8535)
  t159 = (v8550 >> 0x3c)
  t160 = (v8559 >> 0x20)
  t161 = (v8561 >> (zext<64>(extract<7:0>(v8552)) & 0x3f))
  t162 = (v8568 ^ v8546)
  t163 = (v8575 * v8535)
  t164 = (v8582 ^ v8211)
  t165 = (v8606 - v8264)
  t166 = (v8622 + v8614)
  t167 = (v8634 ^ v8632)
  t168 = (v8636 * v8632)
  t169 = (v8647 >> 0x3c)
  t170 = (v8656 >> 0x20)
  t171 = (v8658 >> (zext<64>(extract<7:0>(v8649)) & 0x3f))
  t172 = (v8665 ^ v8643)
  t173 = (v8672 * v8632)
  t174 = (v8679 ^ v5835)
  t175 = zext<?>(v8690)
  t176 = concat(extract<63:8>(v8691), (((v8406 == 1) ? 0x1 : 0x0) & ((v8280 == 1) ? 0x1 : 0x0)))
  t177 = concat(extract<63:8>(v8691), ((((v8406 == 1) ? 0x1 : 0x0) & ((v8280 == 1) ? 0x1 : 0x0)) & ((v8516 == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v8708)
  t179 = zext<?>(v8711)
  t180 = (v8624 * v8712)
  t181 = (v8264 + v8730)
  t182 = (v8736 + v8751)
  t183 = -(v8783)
  t184 = (v8818 - v8738)
  t185 = (v8826 - v8730)
  t186 = (v8850 + v8842)
  t187 = zext<?>(v9219)
  t188 = zext<?>(v9222)
  t189 = zext<?>(v9230)
  t190 = (v9247 ^ v9245)
  t191 = (v9249 * v9245)
  t192 = (v9260 >> 0x3c)
  t193 = (v9269 >> 0x20)
  t194 = (v9271 >> (zext<64>(extract<7:0>(v9262)) & 0x3f))
  t195 = (v9278 ^ v9256)
  t196 = (v9294 * v9245)
  t197 = (v9301 ^ v5443)
  t198 = (v9335 + v9331)
  t199 = (v9343 - v8264)
  t200 = (v9351 - v8730)
  t201 = (v9383 + v9375)
  t202 = (v9418 - v9416)
  t203 = (v9445 | v9447)
  t204 = (v9477 - v9467)
  t205 = (v9479 * v9449)
  t206 = (v9499 - v9491)
  t207 = (v9518 - v9467)
  t208 = (v9520 + v9511)
  t209 = (v9542 - v9467)
  t210 = (v9544 - v9487)
  t211 = (v9528 - v9487)
  t212 = (v9600 + v9592)
  t213 = (v9487 + v9467)
  t214 = (v9646 | v8401)
  t215 = (v9648 | v8275)
  t216 = concat(extract<63:8>(v9666), ((v9671 == 0) ? 0x1 : 0x0))
  t217 = concat(0x0, (0xbe & ((v9671 == 0) ? 0x1 : 0x0)))
  t218 = zext<?>(v9703)
  t219 = (v9704 * v3238)
  t220 = (v9712 - v9706)
  t221 = (v9706 + v3199)
  t222 = (v9740 - v9728)
  t223 = (v9758 + v9750)
  t224 = (v9776 + v9768)
  t225 = (v10061 * v9443)
  t226 = -(v10069)
  t227 = (v10053 + v10069)
  t228 = (v10089 + v10081)
  t229 = (v10180 * v10182)
  t230 = (v10354 ^ v10350)
  t231 = (v10356 * v10350)
  t232 = (v10367 >> 0x3c)
  t233 = (v10376 >> 0x20)
  t234 = (v10378 >> (zext<64>(extract<7:0>(v10369)) & 0x3f))
  t235 = zext<?>(v10398)
  t236 = zext<?>(v10406)
  t237 = (v10352 ^ v10411)
  t238 = (v10413 * v10411)
  t239 = (v10424 >> 0x3c)
  t240 = (v10433 >> 0x20)
  t241 = (v10435 >> (zext<64>(extract<7:0>(v10426)) & 0x3f))
  t242 = zext<?>(v10449)
  t243 = zext<?>(v10457)
  t244 = zext<?>(v10462)
  t245 = concat(extract<63:8>(v10463), (extract<7:0>(v10462) ^ 0xd6))
  t246 = concat(extract<63:8>(v10463), ((extract<7:0>(v10462) ^ 0xd6) + 0xa1))
  t247 = zext<?>(v10485)
  t248 = (v10541 * v8712)
  t249 = (v10549 - v10573)
  t250 = (v10557 - v10573)
  t251 = (v10565 + v10573)
  t252 = zext<?>(v10672)
  t253 = zext<?>(v10675)
  t254 = (v10690 * v10683)
  t255 = (v10696 + v10692)
  t256 = (v10698 * v10706)
  t257 = concat(0xce5af0f499a3eb, ((v8516 == 1) ? 0x1 : 0x0))
  t258 = concat(0xce5af0f499a3eb, (((v8516 == 1) ? 0x1 : 0x0) & ((v8406 == 1) ? 0x1 : 0x0)))
  t259 = concat(0xce5af0f499a3eb, ((((v8516 == 1) ? 0x1 : 0x0) & ((v8406 == 1) ? 0x1 : 0x0)) & ((v8280 == 1) ? 0x1 : 0x0)))
  t260 = zext<?>(v10769)
  t261 = zext<?>(v10774)
  t262 = zext<?>(v10802)
  t263 = zext<?>(v10810)
  t264 = concat(extract<63:8>(v10811), (((v6002 == 1) ? 0x1 : 0x0) & v6968))
  t265 = zext<?>(v10821)
  t266 = zext<?>(v10948)
  t267 = (v10949 * v10736)
  t268 = extract<127:64>((zext<?>(v10949) * 0xb54e4890d1e2c2be))
  t269 = zext<?>(v10973)
  t270 = zext<?>(v10976)
  t271 = zext<?>(v10984)
  t272 = (v11024 - v10960)
  t273 = (v11034 - (v10965 + zext<?>(v11028)))
  t274 = (v11052 + v10960)
  t275 = ((v10965 + v6331) + zext<?>(v11056))
  t276 = (v11062 + zext<?>(v11083))
  t277 = (v11132 - v11139)
  t278 = (v11149 + v11141)
  t279 = (v11173 - v11165)
  t280 = (v10706 - v11165)
  t281 = (v11197 * v9449)
  t282 = (v11211 - v11165)
  t283 = (v11226 + v11205)
  t284 = (v11242 - v11205)
  t285 = -(v11258)
  t286 = (v11304 + v11296)
  t287 = (v11395 + v11387)
  t288 = (v11397 * v11405)
  t289 = (v11419 - v11411)
  t290 = (v11411 + v2792)
  t291 = (v11437 + v11429)
  t292 = (v11528 * v11405)
  t293 = (v11520 - v11536)
  t294 = (v11562 + v11554)
  t295 = (v11584 + v11576)
  t296 = (v11614 + v11536)
  t297 = (v11654 + v11646)
  t298 = (v11656 + v10872)
  t299 = zext<?>(v11752)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v3012)
  t385 = extract<55:48>(v3012)
  t386 = extract<47:40>(v3012)
  t387 = extract<39:32>(v3012)
  t388 = extract<31:24>(v3012)
  t389 = extract<23:16>(v3012)
  t390 = extract<15:8>(v3012)
  t391 = extract<63:56>(v3050)
  t392 = extract<55:48>(v3050)
  t393 = extract<47:40>(v3050)
  t394 = extract<39:32>(v3050)
  t395 = extract<31:24>(v3050)
  t396 = extract<23:16>(v3050)
  t397 = extract<15:8>(v3050)
  t398 = extract<63:56>(v3076)
  t399 = extract<55:48>(v3076)
  t400 = extract<47:40>(v3076)
  t401 = extract<39:32>(v3076)
  t402 = extract<31:24>(v3076)
  t403 = extract<23:16>(v3076)
  t404 = extract<15:8>(v3076)
  t405 = extract<63:56>(v3102)
  t406 = extract<55:48>(v3102)
  t407 = extract<47:40>(v3102)
  t408 = extract<39:32>(v3102)
  t409 = extract<31:24>(v3102)
  t410 = extract<23:16>(v3102)
  t411 = extract<15:8>(v3102)
  t412 = extract<63:56>(v3115)
  t413 = extract<55:48>(v3115)
  t414 = extract<47:40>(v3115)
  t415 = extract<39:32>(v3115)
  t416 = extract<31:24>(v3115)
  t417 = extract<23:16>(v3115)
  t418 = extract<15:8>(v3115)
  t419 = extract<63:56>(v3128)
  t420 = extract<55:48>(v3128)
  t421 = extract<47:40>(v3128)
  t422 = extract<39:32>(v3128)
  t423 = extract<31:24>(v3128)
  t424 = extract<23:16>(v3128)
  t425 = extract<15:8>(v3128)
  t426 = extract<63:56>(v3141)
  t427 = extract<55:48>(v3141)
  t428 = extract<47:40>(v3141)
  t429 = extract<39:32>(v3141)
  t430 = extract<31:24>(v3141)
  t431 = extract<23:16>(v3141)
  t432 = extract<15:8>(v3141)
  t433 = extract<63:56>(v3180)
  t434 = extract<55:48>(v3180)
  t435 = extract<47:40>(v3180)
  t436 = extract<39:32>(v3180)
  t437 = extract<31:24>(v3180)
  t438 = extract<23:16>(v3180)
  t439 = extract<15:8>(v3180)
  t440 = extract<63:56>(v3238)
  t441 = extract<55:48>(v3238)
  t442 = extract<47:40>(v3238)
  t443 = extract<39:32>(v3238)
  t444 = extract<31:24>(v3238)
  t445 = extract<23:16>(v3238)
  t446 = extract<15:8>(v3238)
  t447 = extract<63:56>(v3511)
  t448 = extract<55:48>(v3511)
  t449 = extract<47:40>(v3511)
  t450 = extract<39:32>(v3511)
  t451 = extract<31:24>(v3511)
  t452 = extract<23:16>(v3511)
  t453 = extract<15:8>(v3511)
  t454 = extract<63:56>(v3570)
  t455 = extract<55:48>(v3570)
  t456 = extract<47:40>(v3570)
  t457 = extract<39:32>(v3570)
  t458 = extract<31:24>(v3570)
  t459 = extract<23:16>(v3570)
  t460 = extract<15:8>(v3570)
  t461 = extract<31:0>(v3570)
  t462 = (v3556 - v3539)
  t463 = (v3588 + zext<?>(v3616))
  t464 = -(v4477)
  t465 = (v4511 - 0x14)
  t466 = ((extract<31:0>(v4499) + v4453) + zext<?>(v4520))
  t467 = ((v5598 == 1) ? 0x1 : 0x0)
  t468 = extract<31:0>(v5600)
  t469 = extract<63:56>(v5443)
  t470 = extract<55:48>(v5443)
  t471 = extract<47:40>(v5443)
  t472 = extract<39:32>(v5443)
  t473 = extract<31:24>(v5443)
  t474 = extract<23:16>(v5443)
  t475 = extract<15:8>(v5443)
  t476 = ((v5692 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v5694)
  t478 = ((v5775 == 1) ? 0x1 : 0x0)
  t479 = extract<31:0>(v5777)
  t480 = extract<63:56>(v5939)
  t481 = extract<55:48>(v5939)
  t482 = extract<47:40>(v5939)
  t483 = extract<39:32>(v5939)
  t484 = extract<31:24>(v5939)
  t485 = extract<23:16>(v5939)
  t486 = extract<15:8>(v5939)
  t487 = extract<63:56>(v5835)
  t488 = extract<55:48>(v5835)
  t489 = extract<47:40>(v5835)
  t490 = extract<39:32>(v5835)
  t491 = extract<31:24>(v5835)
  t492 = extract<23:16>(v5835)
  t493 = extract<15:8>(v5835)
  t494 = ((v6002 == 1) ? 0x1 : 0x0)
  t495 = extract<31:0>(v6004)
  t496 = extract<63:56>(v6071)
  t497 = extract<55:48>(v6071)
  t498 = extract<47:40>(v6071)
  t499 = extract<39:32>(v6071)
  t500 = extract<31:24>(v6071)
  t501 = extract<23:16>(v6071)
  t502 = extract<15:8>(v6071)
  t503 = extract<31:0>(v6962)
  t504 = (v6971 & extract<31:0>(v6004))
  t505 = extract<63:56>(v6975)
  t506 = extract<55:48>(v6975)
  t507 = extract<47:40>(v6975)
  t508 = extract<39:32>(v6975)
  t509 = extract<31:24>(v6974)
  t510 = extract<23:16>(v6974)
  t511 = extract<15:8>(v6974)
  t512 = extract<63:56>(v7575)
  t513 = extract<55:48>(v7575)
  t514 = extract<47:40>(v7575)
  t515 = extract<39:32>(v7575)
  t516 = extract<31:24>(v7575)
  t517 = extract<23:16>(v7575)
  t518 = extract<15:8>(v7575)
  t519 = extract<63:56>(v8275)
  t520 = extract<55:48>(v8275)
  t521 = extract<47:40>(v8275)
  t522 = extract<39:32>(v8275)
  t523 = extract<31:24>(v8275)
  t524 = extract<23:16>(v8275)
  t525 = extract<15:8>(v8275)
  t526 = ((v8280 == 1) ? 0x1 : 0x0)
  t527 = extract<63:56>(v8401)
  t528 = extract<55:48>(v8401)
  t529 = extract<47:40>(v8401)
  t530 = extract<39:32>(v8401)
  t531 = extract<31:24>(v8401)
  t532 = extract<23:16>(v8401)
  t533 = extract<15:8>(v8401)
  t534 = extract<63:56>(v8511)
  t535 = extract<55:48>(v8511)
  t536 = extract<47:40>(v8511)
  t537 = extract<39:32>(v8511)
  t538 = extract<31:24>(v8511)
  t539 = extract<23:16>(v8511)
  t540 = extract<15:8>(v8511)
  t541 = extract<63:56>(v8586)
  t542 = extract<55:48>(v8586)
  t543 = extract<47:40>(v8586)
  t544 = extract<39:32>(v8586)
  t545 = extract<31:24>(v8586)
  t546 = extract<23:16>(v8586)
  t547 = extract<15:8>(v8586)
  t548 = extract<31:0>(v8419)
  t549 = ((((v8406 == 1) ? 0x1 : 0x0) & ((v8280 == 1) ? 0x1 : 0x0)) & ((v8516 == 1) ? 0x1 : 0x0))
  t550 = zext<?>(v8707)
  t551 = (v8708 & 0x1)
  t552 = extract<63:56>(v8712)
  t553 = extract<55:48>(v8712)
  t554 = extract<47:40>(v8712)
  t555 = extract<39:32>(v8712)
  t556 = extract<31:24>(v8711)
  t557 = extract<23:16>(v8711)
  t558 = extract<15:8>(v8711)
  t559 = extract<63:56>(v8730)
  t560 = extract<55:48>(v8730)
  t561 = extract<47:40>(v8730)
  t562 = extract<39:32>(v8730)
  t563 = extract<31:24>(v8730)
  t564 = extract<23:16>(v8730)
  t565 = extract<15:8>(v8730)
  t566 = extract<63:56>(v9084)
  t567 = extract<55:48>(v9084)
  t568 = extract<47:40>(v9084)
  t569 = extract<39:32>(v9084)
  t570 = extract<31:24>(v9084)
  t571 = extract<23:16>(v9084)
  t572 = extract<15:8>(v9084)
  t573 = (v9219 & extract<31:0>(v5600))
  t574 = (v9222 & extract<31:0>(v5777))
  t575 = extract<63:56>(v9397)
  t576 = extract<55:48>(v9397)
  t577 = extract<47:40>(v9397)
  t578 = extract<39:32>(v9397)
  t579 = extract<31:24>(v9397)
  t580 = extract<23:16>(v9397)
  t581 = extract<15:8>(v9397)
  t582 = extract<63:56>(v9449)
  t583 = extract<55:48>(v9449)
  t584 = extract<47:40>(v9449)
  t585 = extract<39:32>(v9449)
  t586 = extract<31:24>(v9449)
  t587 = extract<23:16>(v9449)
  t588 = extract<15:8>(v9449)
  t589 = (0xbe & ((v9671 == 0) ? 0x1 : 0x0))
  t590 = zext<?>(v9702)
  t591 = extract<63:56>(v9834)
  t592 = extract<55:48>(v9834)
  t593 = extract<47:40>(v9834)
  t594 = extract<39:32>(v9834)
  t595 = extract<31:24>(v9834)
  t596 = extract<23:16>(v9834)
  t597 = extract<15:8>(v9834)
  t598 = extract<63:56>(v10143)
  t599 = extract<55:48>(v10143)
  t600 = extract<47:40>(v10143)
  t601 = extract<39:32>(v10143)
  t602 = extract<31:24>(v10143)
  t603 = extract<23:16>(v10143)
  t604 = extract<15:8>(v10143)
  t605 = extract<63:56>(v10192)
  t606 = extract<55:48>(v10192)
  t607 = extract<47:40>(v10192)
  t608 = extract<39:32>(v10192)
  t609 = extract<31:24>(v10192)
  t610 = extract<23:16>(v10192)
  t611 = extract<15:8>(v10192)
  t612 = (extract<31:0>(v10363) ^ extract<31:0>(v10385))
  t613 = (0xd566dd63 * v10398)
  t614 = (extract<31:0>(v10420) ^ extract<31:0>(v10442))
  t615 = (0x22b95729 * v10449)
  t616 = (v10457 ^ v10406)
  t617 = extract<31:0>(v10477)
  t618 = ((v9671 == 0) ? 0x1 : 0x0)
  t619 = zext<?>(v10671)
  t620 = (v10672 & 0x1)
  t621 = ((((v8516 == 1) ? 0x1 : 0x0) & ((v8406 == 1) ? 0x1 : 0x0)) & ((v8280 == 1) ? 0x1 : 0x0))
  t622 = zext<?>(v10768)
  t623 = (v10769 & 0x1)
  t624 = (v10774 | 0x1)
  t625 = (((v6002 == 1) ? 0x1 : 0x0) & v6968)
  t626 = zext<?>(v10820)
  t627 = extract<63:56>(v10872)
  t628 = extract<55:48>(v10872)
  t629 = extract<47:40>(v10872)
  t630 = extract<39:32>(v10872)
  t631 = extract<31:24>(v10872)
  t632 = extract<23:16>(v10872)
  t633 = extract<15:8>(v10872)
  t634 = extract<63:56>(v9638)
  t635 = extract<55:48>(v9638)
  t636 = extract<47:40>(v9638)
  t637 = extract<39:32>(v9638)
  t638 = extract<31:24>(v9638)
  t639 = extract<23:16>(v9638)
  t640 = extract<15:8>(v9638)
  t641 = extract<63:56>(v10896)
  t642 = extract<55:48>(v10896)
  t643 = extract<47:40>(v10896)
  t644 = extract<39:32>(v10896)
  t645 = extract<31:24>(v10896)
  t646 = extract<23:16>(v10896)
  t647 = extract<15:8>(v10896)
  t648 = extract<63:56>(v10909)
  t649 = extract<55:48>(v10909)
  t650 = extract<47:40>(v10909)
  t651 = extract<39:32>(v10909)
  t652 = extract<31:24>(v10909)
  t653 = extract<23:16>(v10909)
  t654 = extract<15:8>(v10909)
  t655 = extract<63:56>(v10922)
  t656 = extract<55:48>(v10922)
  t657 = extract<47:40>(v10922)
  t658 = extract<39:32>(v10922)
  t659 = extract<31:24>(v10922)
  t660 = extract<23:16>(v10922)
  t661 = extract<15:8>(v10922)
  t662 = (0x1 | v10802)
  t663 = (v10973 & extract<31:0>(v5777))
  t664 = (v10976 & extract<31:0>(v5694))
  t665 = extract<63:56>(v10625)
  t666 = extract<55:48>(v10625)
  t667 = extract<47:40>(v10625)
  t668 = extract<39:32>(v10625)
  t669 = extract<31:24>(v10625)
  t670 = extract<23:16>(v10625)
  t671 = extract<15:8>(v10625)
  t672 = extract<63:56>(v10708)
  t673 = extract<55:48>(v10708)
  t674 = extract<47:40>(v10708)
  t675 = extract<39:32>(v10708)
  t676 = extract<31:24>(v10708)
  t677 = extract<23:16>(v10708)
  t678 = extract<15:8>(v10708)
  t679 = extract<63:56>(v11089)
  t680 = extract<55:48>(v11089)
  t681 = extract<47:40>(v11089)
  t682 = extract<39:32>(v11089)
  t683 = extract<31:24>(v11089)
  t684 = extract<23:16>(v11089)
  t685 = extract<15:8>(v11089)
  t686 = extract<63:56>(v11081)
  t687 = extract<55:48>(v11081)
  t688 = extract<47:40>(v11081)
  t689 = extract<39:32>(v11081)
  t690 = extract<31:24>(v11081)
  t691 = extract<23:16>(v11081)
  t692 = extract<15:8>(v11081)
  t693 = extract<63:56>(v11318)
  t694 = extract<55:48>(v11318)
  t695 = extract<47:40>(v11318)
  t696 = extract<39:32>(v11318)
  t697 = extract<31:24>(v11318)
  t698 = extract<23:16>(v11318)
  t699 = extract<15:8>(v11318)
  t700 = extract<63:56>(v11451)
  t701 = extract<55:48>(v11451)
  t702 = extract<47:40>(v11451)
  t703 = extract<39:32>(v11451)
  t704 = extract<31:24>(v11451)
  t705 = extract<23:16>(v11451)
  t706 = extract<15:8>(v11451)
  t707 = concat(v11109, v11110, v11111, v11112, v11113, v11114, v11115, v11116, v11120, v11121, v11122, v11123, v11124, v11125, v11126, v11127)
  t708 = extract<7:0>(v11730)
  t709 = (0x2 * extract<7:0>(v11730))
  t710 = (0x3 * extract<7:0>(v11730))
  t711 = (0x4 * extract<7:0>(v11730))
  t712 = (0x5 * extract<7:0>(v11730))
  t713 = (0x6 * extract<7:0>(v11730))
  t714 = (0x7 * extract<7:0>(v11730))
  t715 = (0x8 * extract<7:0>(v11730))
  t716 = (0x9 * extract<7:0>(v11730))
  t717 = (0xa * extract<7:0>(v11730))
  t718 = (0xb * extract<7:0>(v11730))
  t719 = (0xc * extract<7:0>(v11730))
  t720 = (0xd * extract<7:0>(v11730))
  t721 = (0xe * extract<7:0>(v11730))
  t722 = (0xf * extract<7:0>(v11730))
  t723 = (0x10 * extract<7:0>(v11730))
  t724 = (0x11 * extract<7:0>(v11730))
  t725 = (0x12 * extract<7:0>(v11730))
  t726 = (0x13 * extract<7:0>(v11730))
  t727 = (0x14 * extract<7:0>(v11730))
  t728 = (0x15 * extract<7:0>(v11730))
  t729 = (0x16 * extract<7:0>(v11730))
  t730 = (0x17 * extract<7:0>(v11730))
  t731 = (0x18 * extract<7:0>(v11730))
  t732 = (0x19 * extract<7:0>(v11730))
  t733 = (0x1a * extract<7:0>(v11730))
  t734 = (0x1b * extract<7:0>(v11730))
  t735 = (0x1c * extract<7:0>(v11730))
  t736 = (0x1d * extract<7:0>(v11730))
  t737 = (0x1e * extract<7:0>(v11730))
  t738 = (0x1f * extract<7:0>(v11730))
  t739 = (0x20 * extract<7:0>(v11730))
  t740 = (0x21 * extract<7:0>(v11730))
  t741 = (0x22 * extract<7:0>(v11730))
  t742 = (0x23 * extract<7:0>(v11730))
  t743 = (0x24 * extract<7:0>(v11730))
  t744 = (0x25 * extract<7:0>(v11730))
  t745 = (0x26 * extract<7:0>(v11730))
  t746 = (0x27 * extract<7:0>(v11730))
  t747 = (0x28 * extract<7:0>(v11730))
  t748 = (0x29 * extract<7:0>(v11730))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423de36a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407e48e6: mov rbp, rsp
    rbp = v2770;

    // 0x1407e48f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407e48fb: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1407e4903: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1407e4954: mov rdx, r11
    rdx = v2864;

    // 0x1407e4967: imul rax, rsi
    rax = v2895;

    // 0x1407e49ba: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1407e49d9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1407e49e8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1407e49f7: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1407e4a06: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1407e4a12: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1407e4a21: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1407e4a2d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1407e4a39: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1407e4a66: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1407e4a75: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1407e4aa6: add rcx, rdx
    rcx = v3193;

    // 0x1407e4ad8: mov rcx, rdi
    rcx = v3195;

    // 0x1407e4adf: mov r9, r14
    r9 = v3259;

    // 0x1407e4b12: mov r12, rdi
    r12 = v3195;

    // 0x1407e4b19: mov r8, r14
    r8 = v3259;

    // 0x1407e4b5e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2849;

    // 0x1407e4b65: imul r13, r10
    r13 = v3495;

    // 0x1407e4b73: imul rax, qword ptr [rbp - 0x98]
    rax = t1;

    // 0x1407e4b8c: mov rdx, rax
    rdx = v3511;

    // 0x1407e4b8f: and rdx, rsi
    rdx = t2;

    // 0x1407e4b92: lea rcx, [rdi + rax]
    rcx = v3511;

    // 0x1407e4b96: and rcx, rsi
    rcx = t3;

    // 0x1407e4b99: lea r12, [rdi + rax]
    r12 = v3511;

    // 0x1407e4b9d: add r12, 0x14
    r12 = t4;

    // 0x1407e4ba1: and r12, rsi
    r12 = t5;

    // 0x1407e4ba8: shr rax, 0x22
    rax = t6;

    // 0x1407e4bb0: add edi, eax
    rdi = t7;

    // 0x1407e4bbd: adc eax, edi
    rax = t8;

    // 0x1407e4bc4: shl rax, 0x22
    rax = t9;

    // 0x1407e4bcf: sub r12, r15
    r12 = t10;

    // 0x1407e4bd2: add r12, rax
    r12 = t11;

    // 0x1407e4bdf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x1407e4bf6: imul rcx, r10
    rcx = v3679;

    // 0x1407e4bfa: mov rdi, r10
    rdi = v3503;

    // 0x1407e4c0a: mov r11, rsi
    r11 = v3660;

    // 0x1407e4c31: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x1407e4c3b: mov rax, qword ptr [rbp - 0x60]
    rax = v2924;

    // 0x1407e4c5b: mov r14, r15
    r14 = v3792;

    // 0x1407e4c7c: mov rax, r15
    rax = v3792;

    // 0x1407e4cbb: mov rcx, r11
    rcx = v3702;

    // 0x1407e4ce6: mov r10, r13
    r10 = v3631;

    // 0x1407e4d0c: imul rcx, rdi
    rcx = v4065;

    // 0x1407e4d30: mov rdi, rdx
    rdi = v4008;

    // 0x1407e4de8: mov rax, r15
    rax = v3792;

    // 0x1407e4def: add eax, dword ptr [rbp - 0x10]
    rax = t12;

    // 0x1407e4df2: mov rcx, r15
    rcx = v3792;

    // 0x1407e4e02: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3511;

    // 0x1407e4e09: lea rdx, [r15 + rdi]
    rdx = v4473;

    // 0x1407e4e0d: and rdx, r8
    rdx = t13;

    // 0x1407e4e15: seta sil
    rsi = t14;

    // 0x1407e4e19: lea rcx, [r15 + rdi]
    rcx = v4473;

    // 0x1407e4e1d: add rcx, 0x14
    rcx = t15;

    // 0x1407e4e21: and rcx, r8
    rcx = t16;

    // 0x1407e4e28: adc esi, eax
    rsi = t17;

    // 0x1407e4e2a: shl rsi, 0x22
    rsi = t18;

    // 0x1407e4e35: sub rcx, rax
    rcx = t19;

    // 0x1407e4e38: add rcx, rsi
    rcx = t20;

    // 0x1407e4e3b: mov rsi, rcx
    rsi = v4552;

    // 0x1407e4e4d: mov r12, qword ptr [rbp - 0x80]
    r12 = v3775;

    // 0x1407e4ecc: mov rax, r12
    rax = v4568;

    // 0x1407e4f32: mov r15, rax
    r15 = v4904;

    // 0x1407e4f3c: mov rcx, r15
    rcx = v4919;

    // 0x1407e4f43: mov rsi, r15
    rsi = v4919;

    // 0x1407e4f5e: mov r13, rax
    r13 = v4904;

    // 0x1407e4f68: mov rcx, r13
    rcx = v4970;

    // 0x1407e4f6f: mov r14, r13
    r14 = v4970;

    // 0x1407e4f76: shr r14, cl
    r14 = v4985;

    // 0x1407e4f8d: mov r12, rax
    r12 = v4904;

    // 0x1407e4f9e: mov rcx, rax
    rcx = v5039;

    // 0x1407e4fa5: mov r13, rax
    r13 = v5039;

    // 0x1407e4fac: shr r13, cl
    r13 = v5054;

    // 0x1407e4fc3: mov r14, rsi
    r14 = v4955;

    // 0x1407e4fdd: mov r10, rax
    r10 = v5110;

    // 0x1407e5007: mov r11, qword ptr [rbp - 8]
    r11 = v2993;

    // 0x1407e5027: mov rsi, r12
    rsi = v5019;

    // 0x1407e5031: mov rcx, rsi
    rcx = v5242;

    // 0x1407e5038: mov rdi, rsi
    rdi = v5242;

    // 0x1407e503f: shr rdi, cl
    rdi = v5257;

    // 0x1407e506a: mov rbx, rcx
    rbx = v5313;

    // 0x1407e507f: mov rax, r8
    rax = v5192;

    // 0x1407e5082: mov r12, qword ptr [rbp - 0x38]
    r12 = v2805;

    // 0x1407e509d: mov r10, qword ptr [rbp - 0x58]
    r10 = v3128;

    // 0x1407e50a1: mov rsi, r10
    rsi = v5375;

    // 0x1407e50a4: xor rsi, rdx
    rsi = t21;

    // 0x1407e50a7: imul rsi, rdx
    rsi = t22;

    // 0x1407e50ab: mov rcx, rsi
    rcx = v5386;

    // 0x1407e50ae: shr rcx, 0x3c
    rcx = t23;

    // 0x1407e50b2: mov rdi, rsi
    rdi = v5386;

    // 0x1407e50b5: shr rdi, 0x20
    rdi = t24;

    // 0x1407e50b9: shr rdi, cl
    rdi = t25;

    // 0x1407e50cd: xor rdi, rsi
    rdi = t26;

    // 0x1407e50d0: imul rdi, rdx
    rdi = t27;

    // 0x1407e50de: mov rdx, r10
    rdx = v5375;

    // 0x1407e50e1: xor rdx, rax
    rdx = t28;

    // 0x1407e50e4: imul rdx, rax
    rdx = t29;

    // 0x1407e50e8: mov rcx, rdx
    rcx = v5458;

    // 0x1407e50eb: shr rcx, 0x3c
    rcx = t30;

    // 0x1407e50ef: mov rsi, rdx
    rsi = v5458;

    // 0x1407e50f2: shr rsi, 0x20
    rsi = t31;

    // 0x1407e50f6: shr rsi, cl
    rsi = t32;

    // 0x1407e50f9: xor rsi, rdx
    rsi = t33;

    // 0x1407e50fc: imul rsi, rax
    rsi = t34;

    // 0x1407e5100: mov rax, r11
    rax = v5196;

    // 0x1407e5119: sub r14, rax
    r14 = v5517;

    // 0x1407e511c: imul r14, qword ptr [rbp - 0xa0]
    r14 = v5536;

    // 0x1407e5124: lea rcx, [rax + r8]
    rcx = v5192;

    // 0x1407e5135: xor rsi, rdi
    rsi = t35;

    // 0x1407e5144: xor r13, rsi
    r13 = t36;

    // 0x1407e5147: sete al
    rax = t37;

    // 0x1407e5157: mov rdx, r10
    rdx = v5375;

    // 0x1407e515a: xor rdx, rax
    rdx = t38;

    // 0x1407e515d: imul rdx, rax
    rdx = t39;

    // 0x1407e5161: mov rcx, rdx
    rcx = v5620;

    // 0x1407e5164: shr rcx, 0x3c
    rcx = t40;

    // 0x1407e5168: mov rbx, rdx
    rbx = v5620;

    // 0x1407e516b: shr rbx, 0x20
    rbx = t41;

    // 0x1407e516f: shr rbx, cl
    rbx = t42;

    // 0x1407e5172: xor rbx, rdx
    rbx = t43;

    // 0x1407e5175: imul rbx, rax
    rbx = t44;

    // 0x1407e5179: xor rbx, rdi
    rbx = t45;

    // 0x1407e518f: xor r11, rbx
    r11 = t46;

    // 0x1407e5192: sete al
    rax = t47;

    // 0x1407e51a2: mov rdx, r10
    rdx = v5375;

    // 0x1407e51a5: xor rdx, rax
    rdx = t48;

    // 0x1407e51a8: imul rdx, rax
    rdx = t49;

    // 0x1407e51ac: mov rcx, rdx
    rcx = v5714;

    // 0x1407e51af: shr rcx, 0x3c
    rcx = t50;

    // 0x1407e51b3: mov rbx, rdx
    rbx = v5714;

    // 0x1407e51b6: shr rbx, 0x20
    rbx = t51;

    // 0x1407e51ba: shr rbx, cl
    rbx = t52;

    // 0x1407e51bd: xor rbx, rdx
    rbx = t53;

    // 0x1407e51c0: imul rbx, rax
    rbx = t54;

    // 0x1407e51c4: xor rbx, rdi
    rbx = t55;

    // 0x1407e51d3: xor r10, rbx
    r10 = t56;

    // 0x1407e51d6: sete al
    rax = t57;

    // 0x1407e51e6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3511;

    // 0x1407e51ed: mov rbx, r8
    rbx = v5788;

    // 0x1407e51f0: xor rbx, rax
    rbx = t58;

    // 0x1407e51f3: imul rbx, rax
    rbx = t59;

    // 0x1407e51f7: mov rcx, rbx
    rcx = v5799;

    // 0x1407e51fa: shr rcx, 0x3c
    rcx = t60;

    // 0x1407e51fe: mov rdi, rbx
    rdi = v5799;

    // 0x1407e5201: shr rdi, 0x20
    rdi = t61;

    // 0x1407e5205: shr rdi, cl
    rdi = t62;

    // 0x1407e5208: xor rdi, rbx
    rdi = t63;

    // 0x1407e520b: imul rdi, rax
    rdi = t64;

    // 0x1407e5219: mov r15, r8
    r15 = v5788;

    // 0x1407e521c: xor r15, rbx
    r15 = t65;

    // 0x1407e521f: imul r15, rbx
    r15 = t66;

    // 0x1407e5223: mov rcx, r15
    rcx = v5850;

    // 0x1407e5226: shr rcx, 0x3c
    rcx = t67;

    // 0x1407e522a: mov rax, r15
    rax = v5850;

    // 0x1407e522d: shr rax, 0x20
    rax = t68;

    // 0x1407e5231: shr rax, cl
    rax = t69;

    // 0x1407e5234: xor rax, r15
    rax = t70;

    // 0x1407e5237: imul rax, rbx
    rax = t71;

    // 0x1407e523b: xor rax, rdi
    rax = t72;

    // 0x1407e5248: mov rsi, r8
    rsi = v5788;

    // 0x1407e524b: xor rsi, rbx
    rsi = t73;

    // 0x1407e524e: imul rsi, rbx
    rsi = t74;

    // 0x1407e5252: mov rcx, rsi
    rcx = v5908;

    // 0x1407e5255: shr rcx, 0x3c
    rcx = t75;

    // 0x1407e5259: mov rdx, rsi
    rdx = v5908;

    // 0x1407e525c: shr rdx, 0x20
    rdx = t76;

    // 0x1407e5260: shr rdx, cl
    rdx = t77;

    // 0x1407e526d: xor rcx, rax
    rcx = t78;

    // 0x1407e5270: mov r15, rcx
    r15 = v5939;

    // 0x1407e527a: xor rdx, rsi
    rdx = t79;

    // 0x1407e527d: imul rdx, rbx
    rdx = t80;

    // 0x1407e5281: xor rdx, rdi
    rdx = t81;

    // 0x1407e5297: xor rax, rdx
    rax = t82;

    // 0x1407e529a: sete cl
    rcx = t83;

    // 0x1407e52aa: xor r8, rdx
    r8 = t84;

    // 0x1407e52ad: imul r8, rdx
    r8 = t85;

    // 0x1407e52b1: mov rcx, r8
    rcx = v6022;

    // 0x1407e52b4: shr rcx, 0x3c
    rcx = t86;

    // 0x1407e52b8: mov rbx, r8
    rbx = v6022;

    // 0x1407e52bb: shr rbx, 0x20
    rbx = t87;

    // 0x1407e52bf: shr rbx, cl
    rbx = t88;

    // 0x1407e52c2: xor rbx, r8
    rbx = t89;

    // 0x1407e52c5: imul rbx, rdx
    rbx = t90;

    // 0x1407e52c9: xor rbx, rdi
    rbx = t91;

    // 0x1407e52d6: xor rcx, rbx
    rcx = t92;

    // 0x1407e52e0: or rax, r15
    rax = t93;

    // 0x1407e52e3: or r13, rcx
    r13 = t94;

    // 0x1407e52e6: or r13, rax
    r13 = t95;

    // 0x1407e52e9: or r13, r11
    r13 = t96;

    // 0x1407e52ee: or r13, r10
    r13 = t97;

    // 0x1407e52f1: setne al
    rax = t98;

    // 0x1407e52f7: sub r9, qword ptr [rbp - 8]
    r9 = v6133;

    // 0x1407e52fe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5417;

    // 0x1407e5302: imul rdx, rax
    rdx = t99;

    // 0x1407e5310: add rcx, rdx
    rcx = t100;

    // 0x1407e5313: add rcx, r9
    rcx = t101;

    // 0x1407e5316: mov r8, qword ptr [rbp - 0x60]
    r8 = v2924;

    // 0x1407e532f: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1407e5346: mov r9, rsi
    r9 = v6202;

    // 0x1407e538f: mov rcx, rdx
    rcx = v6274;

    // 0x1407e53bb: add rdi, rsi
    rdi = v6312;

    // 0x1407e53c5: adc rcx, rdx
    rcx = v6331;

    // 0x1407e543f: mov r9, qword ptr [rbp - 0x138]
    r9 = v5346;

    // 0x1407e5446: mov rdx, r9
    rdx = v6492;

    // 0x1407e544c: mov rdi, rsi
    rdi = v6485;

    // 0x1407e5463: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x1407e5481: imul rsi, rax
    rsi = t102;

    // 0x1407e5485: add r15, rsi
    r15 = t103;

    // 0x1407e5495: mov rcx, r9
    rcx = v6492;

    // 0x1407e54a8: imul rdi, rax
    rdi = t104;

    // 0x1407e54bc: add rcx, rdi
    rcx = t105;

    // 0x1407e54dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5313;

    // 0x1407e54f4: sub rax, rsi
    rax = v6670;

    // 0x1407e5504: mov r9, qword ptr [rbp - 0x30]
    r9 = v3732;

    // 0x1407e5528: mov rdx, r10
    rdx = v6407;

    // 0x1407e552f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5517;

    // 0x1407e5533: mov r12, rbx
    r12 = v6739;

    // 0x1407e5536: sub r12, rdx
    r12 = v6741;

    // 0x1407e5540: add rdx, r10
    rdx = v6751;

    // 0x1407e554a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2849;

    // 0x1407e5551: imul r12, r13
    r12 = v6743;

    // 0x1407e5560: sub rbx, r9
    rbx = v6739;

    // 0x1407e5563: add r9, r10
    r9 = v6751;

    // 0x1407e556a: imul rbx, r13
    rbx = v6793;

    // 0x1407e559d: mov rbx, r8
    rbx = v6181;

    // 0x1407e55b5: add r10, rsi
    r10 = v6751;

    // 0x1407e55b8: imul r11, r13
    r11 = v6688;

    // 0x1407e55c8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6071;

    // 0x1407e55cf: or rcx, qword ptr [rbp - 0x120]
    rcx = t106;

    // 0x1407e55d6: sete dl
    rdx = t107;

    // 0x1407e55df: mov ecx, edx
    rcx = t108;

    // 0x1407e55e1: and ecx, dword ptr [rbp - 0x64]
    rcx = t109;

    // 0x1407e55e8: imul rcx, rax
    rcx = t110;

    // 0x1407e55ec: mov r15, rcx
    r15 = v6993;

    // 0x1407e55f9: mov r10, qword ptr [rbp - 0x58]
    r10 = v3128;

    // 0x1407e55fd: mov rax, r10
    rax = v7001;

    // 0x1407e5600: and rax, rcx
    rax = t111;

    // 0x1407e5603: mov r8, qword ptr [rbp - 0x28]
    r8 = v3089;

    // 0x1407e560d: mov rdi, rax
    rdi = v7021;

    // 0x1407e5610: mov rcx, rdx
    rcx = v7022;

    // 0x1407e5613: sub r15, rsi
    r15 = v6997;

    // 0x1407e5616: mov rdx, r8
    rdx = v7012;

    // 0x1407e5619: mov rsi, r8
    rsi = v7012;

    // 0x1407e5620: mov rax, r10
    rax = v7001;

    // 0x1407e5626: mov r8, rax
    r8 = v7051;

    // 0x1407e5629: mov r9, rdx
    r9 = v7052;

    // 0x1407e562c: sub r15, r11
    r15 = t112;

    // 0x1407e562f: shr r10, 0x24
    r10 = t113;

    // 0x1407e5633: mov rax, r10
    rax = v7068;

    // 0x1407e5644: mov r12, rbx
    r12 = v6889;

    // 0x1407e5647: add rax, r8
    rax = v7056;

    // 0x1407e5656: add rax, rdi
    rax = v7026;

    // 0x1407e5685: mov rdi, rax
    rdi = v7129;

    // 0x1407e5692: mov r11, rax
    r11 = v7129;

    // 0x1407e570d: mov rsi, rdx
    rsi = v7436;

    // 0x1407e5724: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3063;

    // 0x1407e572b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3115;

    // 0x1407e572f: sub rcx, rdx
    rcx = t114;

    // 0x1407e5732: add rcx, rax
    rcx = t115;

    // 0x1407e5735: mov rax, rsi
    rax = v7443;

    // 0x1407e5738: sub rax, rdx
    rax = t116;

    // 0x1407e573b: imul rax, r13
    rax = v7487;

    // 0x1407e573f: mov r15, r13
    r15 = v6772;

    // 0x1407e5742: add rdx, rax
    rdx = t117;

    // 0x1407e5745: sub rcx, rax
    rcx = t118;

    // 0x1407e5752: add rax, rcx
    rax = t119;

    // 0x1407e5759: mov r8, rax
    r8 = v7527;

    // 0x1407e5766: mov r10, qword ptr [rbp - 0x100]
    r10 = v3792;

    // 0x1407e576d: mov rdi, r10
    rdi = v7535;

    // 0x1407e5770: xor rdi, rsi
    rdi = v7533;

    // 0x1407e5777: mov rcx, rdi
    rcx = v7546;

    // 0x1407e577e: mov rax, rdi
    rax = v7546;

    // 0x1407e5788: add r8, rdx
    r8 = v7501;

    // 0x1407e57a3: mov rsi, r10
    rsi = v7535;

    // 0x1407e57a6: xor rsi, rdx
    rsi = v7605;

    // 0x1407e57ad: mov rcx, rsi
    rcx = v7616;

    // 0x1407e57b4: mov rdi, rsi
    rdi = v7616;

    // 0x1407e57c1: mov r9, rdi
    r9 = v7645;

    // 0x1407e57ce: mov rdi, r10
    rdi = v7535;

    // 0x1407e57d1: xor rdi, rsi
    rdi = v7654;

    // 0x1407e57d8: mov rcx, rdi
    rcx = v7665;

    // 0x1407e57df: mov r8, rdi
    r8 = v7665;

    // 0x1407e5830: mov r8, r10
    r8 = v7535;

    // 0x1407e5833: xor r8, rsi
    r8 = v7769;

    // 0x1407e583a: mov rcx, r8
    rcx = v7780;

    // 0x1407e5841: mov r9, r8
    r9 = v7780;

    // 0x1407e5881: mov r9, r10
    r9 = v7535;

    // 0x1407e5884: xor r9, rdi
    r9 = v7868;

    // 0x1407e588b: mov rcx, r9
    rcx = v7879;

    // 0x1407e5892: mov r8, r9
    r8 = v7879;

    // 0x1407e589c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3954;

    // 0x1407e58a3: mov r10, qword ptr [rbp - 0x128]
    r10 = v4073;

    // 0x1407e58d4: mov rax, qword ptr [rbp - 0x110]
    rax = v4624;

    // 0x1407e5902: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4904;

    // 0x1407e5910: mov rcx, rdi
    rcx = v7997;

    // 0x1407e5917: mov r8, rdi
    r8 = v7997;

    // 0x1407e5949: mov rax, r8
    rax = v8057;

    // 0x1407e594c: sub rax, rdx
    rax = v8079;

    // 0x1407e5961: add r13, rdx
    r13 = v8075;

    // 0x1407e596e: mov r9, qword ptr [rbp - 0x140]
    r9 = v3050;

    // 0x1407e5975: mov r8, r9
    r8 = v8113;

    // 0x1407e5978: xor r8, rsi
    r8 = t120;

    // 0x1407e597b: imul r8, rsi
    r8 = t121;

    // 0x1407e597f: mov rcx, r8
    rcx = v8124;

    // 0x1407e5982: shr rcx, 0x3c
    rcx = t122;

    // 0x1407e5986: mov rdx, r8
    rdx = v8124;

    // 0x1407e5989: shr rdx, 0x20
    rdx = t123;

    // 0x1407e598d: shr rdx, cl
    rdx = t124;

    // 0x1407e599a: mov r10, r9
    r10 = v8113;

    // 0x1407e599d: xor r10, rdi
    r10 = t125;

    // 0x1407e59a0: imul r10, rdi
    r10 = t126;

    // 0x1407e59a4: mov rcx, r10
    rcx = v8164;

    // 0x1407e59a7: shr rcx, 0x3c
    rcx = t127;

    // 0x1407e59ab: mov rax, r10
    rax = v8164;

    // 0x1407e59ae: shr rax, 0x20
    rax = t128;

    // 0x1407e59b2: shr rax, cl
    rax = t129;

    // 0x1407e59b5: xor rdx, r8
    rdx = t130;

    // 0x1407e59b8: imul rdx, rsi
    rdx = t131;

    // 0x1407e59bc: xor rax, r10
    rax = t132;

    // 0x1407e59bf: imul rax, rdi
    rax = t133;

    // 0x1407e59d4: mov r8, r15
    r8 = v7499;

    // 0x1407e59e8: sub rcx, r13
    rcx = v8250;

    // 0x1407e59eb: imul rcx, rsi
    rcx = v8252;

    // 0x1407e59ef: mov r11, rcx
    r11 = v8260;

    // 0x1407e59f2: xor rdx, rax
    rdx = t134;

    // 0x1407e59ff: xor rcx, rdx
    rcx = t135;

    // 0x1407e5a0c: sete r14b
    r14 = t136;

    // 0x1407e5a1e: mov rsi, r9
    rsi = v8113;

    // 0x1407e5a21: xor rsi, rdx
    rsi = t137;

    // 0x1407e5a24: imul rsi, rdx
    rsi = t138;

    // 0x1407e5a28: mov rcx, rsi
    rcx = v8312;

    // 0x1407e5a2b: shr rcx, 0x3c
    rcx = t139;

    // 0x1407e5a2f: mov rdi, rsi
    rdi = v8312;

    // 0x1407e5a32: shr rdi, 0x20
    rdi = t140;

    // 0x1407e5a36: shr rdi, cl
    rdi = t141;

    // 0x1407e5a39: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5550;

    // 0x1407e5a40: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6183;

    // 0x1407e5a4c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6426;

    // 0x1407e5a50: mov r10, qword ptr [rbp - 0x188]
    r10 = v6753;

    // 0x1407e5a57: mov r15, qword ptr [rbp - 0x180]
    r15 = v6774;

    // 0x1407e5a62: xor rdi, rsi
    rdi = t142;

    // 0x1407e5a65: imul rdi, rdx
    rdi = t143;

    // 0x1407e5a69: xor rdi, rax
    rdi = t144;

    // 0x1407e5a76: xor rcx, rdi
    rcx = t145;

    // 0x1407e5a80: sete r15b
    r15 = t146;

    // 0x1407e5a95: mov rsi, r9
    rsi = v8113;

    // 0x1407e5a98: xor rsi, rdx
    rsi = t147;

    // 0x1407e5a9b: imul rsi, rdx
    rsi = t148;

    // 0x1407e5a9f: mov rcx, rsi
    rcx = v8436;

    // 0x1407e5aa2: shr rcx, 0x3c
    rcx = t149;

    // 0x1407e5aa6: mov rdi, rsi
    rdi = v8436;

    // 0x1407e5aa9: shr rdi, 0x20
    rdi = t150;

    // 0x1407e5aad: shr rdi, cl
    rdi = t151;

    // 0x1407e5ab0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6464;

    // 0x1407e5ab7: mov r10, qword ptr [rbp - 0x30]
    r10 = v6801;

    // 0x1407e5abb: mov r12, qword ptr [rbp - 0x20]
    r12 = v6820;

    // 0x1407e5ac3: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6835;

    // 0x1407e5ad6: xor rdi, rsi
    rdi = t152;

    // 0x1407e5ad9: imul rdi, rdx
    rdi = t153;

    // 0x1407e5add: xor rdi, rax
    rdi = t154;

    // 0x1407e5aea: xor rcx, rdi
    rcx = t155;

    // 0x1407e5af4: sete bl
    rbx = t156;

    // 0x1407e5b07: mov rsi, r9
    rsi = v8113;

    // 0x1407e5b0a: xor rsi, rdx
    rsi = t157;

    // 0x1407e5b0d: imul rsi, rdx
    rsi = t158;

    // 0x1407e5b11: mov rcx, rsi
    rcx = v8546;

    // 0x1407e5b14: shr rcx, 0x3c
    rcx = t159;

    // 0x1407e5b18: mov rdi, rsi
    rdi = v8546;

    // 0x1407e5b1b: shr rdi, 0x20
    rdi = t160;

    // 0x1407e5b1f: shr rdi, cl
    rdi = t161;

    // 0x1407e5b22: xor rdi, rsi
    rdi = t162;

    // 0x1407e5b25: imul rdi, rdx
    rdi = t163;

    // 0x1407e5b29: xor rdi, rax
    rdi = t164;

    // 0x1407e5b30: mov rax, rdi
    rax = v8586;

    // 0x1407e5b33: sub rax, r13
    rax = v8604;

    // 0x1407e5b36: sub rax, r11
    rax = t165;

    // 0x1407e5b43: add rsi, rax
    rsi = t166;

    // 0x1407e5b50: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3511;

    // 0x1407e5b57: xor rdx, rax
    rdx = t167;

    // 0x1407e5b5a: imul rdx, rax
    rdx = t168;

    // 0x1407e5b5e: mov rcx, rdx
    rcx = v8643;

    // 0x1407e5b61: shr rcx, 0x3c
    rcx = t169;

    // 0x1407e5b65: mov r10, rdx
    r10 = v8643;

    // 0x1407e5b68: shr r10, 0x20
    r10 = t170;

    // 0x1407e5b6c: shr r10, cl
    r10 = t171;

    // 0x1407e5b6f: xor r10, rdx
    r10 = t172;

    // 0x1407e5b72: imul r10, rax
    r10 = t173;

    // 0x1407e5b76: xor r10, qword ptr [rbp - 0xe8]
    r10 = t174;

    // 0x1407e5b7d: mov eax, r15d
    rax = t175;

    // 0x1407e5b80: and al, r14b
    rax = t176;

    // 0x1407e5b83: and al, bl
    rax = t177;

    // 0x1407e5b85: movzx eax, al
    rax = t178;

    // 0x1407e5b88: and eax, r8d
    rax = t179;

    // 0x1407e5b8f: imul rsi, rax
    rsi = t180;

    // 0x1407e5b93: mov rax, qword ptr [rbp - 0x168]
    rax = v2792;

    // 0x1407e5b9a: lea rbx, [rax + r13]
    rbx = v8734;

    // 0x1407e5b9e: mov rcx, r11
    rcx = v8264;

    // 0x1407e5ba8: lea r15, [r11 + rsi]
    r15 = t181;

    // 0x1407e5bb3: add rbx, r15
    rbx = t182;

    // 0x1407e5bb6: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x1407e5bba: mov r11, qword ptr [rbp - 0x60]
    r11 = v2924;

    // 0x1407e5bc1: add r15, r13
    r15 = v8751;

    // 0x1407e5bc4: neg r15
    r15 = t183;

    // 0x1407e5bd2: mov rax, r10
    rax = v8683;

    // 0x1407e5bd5: sub rax, r13
    rax = v8816;

    // 0x1407e5bd8: sub rax, rcx
    rax = t184;

    // 0x1407e5bdb: sub rax, rsi
    rax = t185;

    // 0x1407e5bde: sub rax, r15
    rax = v8834;

    // 0x1407e5beb: add r14, rax
    r14 = t186;

    // 0x1407e5bf8: mov r9, qword ptr [rbp - 0x80]
    r9 = v3775;

    // 0x1407e5bfc: mov rsi, r9
    rsi = v8862;

    // 0x1407e5bff: xor rsi, r12
    rsi = v8860;

    // 0x1407e5c06: mov rcx, rsi
    rcx = v8873;

    // 0x1407e5c0d: mov rdi, rsi
    rdi = v8873;

    // 0x1407e5c21: mov rdx, r9
    rdx = v8862;

    // 0x1407e5c24: xor rdx, r8
    rdx = v8902;

    // 0x1407e5c2b: mov rcx, rdx
    rcx = v8913;

    // 0x1407e5c32: mov rax, rdx
    rax = v8913;

    // 0x1407e5c4a: add rbx, r15
    rbx = v8764;

    // 0x1407e5c4d: mov rcx, qword ptr [rbp - 8]
    rcx = v6975;

    // 0x1407e5c5c: add rbx, r14
    rbx = v8964;

    // 0x1407e5c84: mov rdx, r9
    rdx = v8862;

    // 0x1407e5c87: xor rdx, rax
    rdx = v9027;

    // 0x1407e5c8e: mov rcx, rdx
    rcx = v9038;

    // 0x1407e5c95: mov rsi, rdx
    rsi = v9038;

    // 0x1407e5c9f: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6874;

    // 0x1407e5cb8: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v6927;

    // 0x1407e5cbf: mov r11, qword ptr [rbp - 0x198]
    r11 = v7082;

    // 0x1407e5cc6: mov r12, qword ptr [rbp - 0x178]
    r12 = v7575;

    // 0x1407e5cfd: xor r9, rax
    r9 = v9131;

    // 0x1407e5d04: mov rcx, r9
    rcx = v9140;

    // 0x1407e5d0b: mov rdx, r9
    rdx = v9140;

    // 0x1407e5d3a: mov edx, dword ptr [rbp - 0x6c]
    rdx = t187;

    // 0x1407e5d3d: and edx, dword ptr [rbp - 0x70]
    rdx = t188;

    // 0x1407e5d40: and edx, dword ptr [rbp - 0x68]
    rdx = t189;

    // 0x1407e5d50: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3128;

    // 0x1407e5d54: xor rdi, rsi
    rdi = t190;

    // 0x1407e5d57: imul rdi, rsi
    rdi = t191;

    // 0x1407e5d5b: mov rcx, rdi
    rcx = v9256;

    // 0x1407e5d5e: shr rcx, 0x3c
    rcx = t192;

    // 0x1407e5d62: mov r11, rdi
    r11 = v9256;

    // 0x1407e5d65: shr r11, 0x20
    r11 = t193;

    // 0x1407e5d69: shr r11, cl
    r11 = t194;

    // 0x1407e5d73: xor r11, rdi
    r11 = t195;

    // 0x1407e5d76: imul r11, rsi
    r11 = t196;

    // 0x1407e5d7a: xor r11, qword ptr [rbp - 0x118]
    r11 = t197;

    // 0x1407e5d81: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2807;

    // 0x1407e5d93: sub r11, r13
    r11 = v9305;

    // 0x1407e5d96: add r11, r10
    r11 = t198;

    // 0x1407e5d99: sub r11, qword ptr [rbp - 0x170]
    r11 = t199;

    // 0x1407e5da0: sub r11, qword ptr [rbp - 0xe8]
    r11 = t200;

    // 0x1407e5da7: sub r11, r15
    r11 = v9359;

    // 0x1407e5daa: sub r11, r14
    r11 = v9367;

    // 0x1407e5db7: add rax, r11
    rax = t201;

    // 0x1407e5dbe: add rax, rbx
    rax = v8996;

    // 0x1407e5dc8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3012;

    // 0x1407e5dcf: mov rax, qword ptr [rbp - 0x50]
    rax = v6426;

    // 0x1407e5dd3: sub rax, rsi
    rax = t202;

    // 0x1407e5dd6: mov r11, qword ptr [rbp - 0x78]
    r11 = v8028;

    // 0x1407e5dda: mov rcx, r11
    rcx = v9428;

    // 0x1407e5ddd: or rcx, qword ptr [rbp - 0x10]
    rcx = v5313;

    // 0x1407e5de5: mov r14, qword ptr [rbp - 0x30]
    r14 = v8712;

    // 0x1407e5de9: mov rax, r14
    rax = v9443;

    // 0x1407e5dec: mov r13, qword ptr [rbp - 0x28]
    r13 = v8232;

    // 0x1407e5df0: or rax, r13
    rax = t203;

    // 0x1407e5df7: add rsi, rcx
    rsi = v9416;

    // 0x1407e5dfa: mov r15, qword ptr [rbp - 0x90]
    r15 = v3037;

    // 0x1407e5e01: mov r12, r15
    r12 = v9475;

    // 0x1407e5e04: sub r12, rsi
    r12 = t204;

    // 0x1407e5e07: imul r12, rax
    r12 = t205;

    // 0x1407e5e0b: add rcx, r12
    rcx = v9487;

    // 0x1407e5e18: sub rax, rcx
    rax = t206;

    // 0x1407e5e28: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x1407e5e2c: sub rdx, rsi
    rdx = t207;

    // 0x1407e5e2f: add rdx, rcx
    rdx = t208;

    // 0x1407e5e32: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8799;

    // 0x1407e5e3a: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3141;

    // 0x1407e5e41: sub rcx, rsi
    rcx = t209;

    // 0x1407e5e44: sub rcx, r12
    rcx = t210;

    // 0x1407e5e47: sub rcx, rax
    rcx = v9552;

    // 0x1407e5e4a: mov r10, qword ptr [rbp - 8]
    r10 = v8974;

    // 0x1407e5e52: mov rdi, rcx
    rdi = v9570;

    // 0x1407e5e55: sub rdx, r12
    rdx = t211;

    // 0x1407e5e58: sub rdx, rax
    rdx = v9576;

    // 0x1407e5e5b: sub rdx, rcx
    rdx = v9584;

    // 0x1407e5e68: add rcx, rdx
    rcx = t212;

    // 0x1407e5e6b: add r12, rsi
    r12 = t213;

    // 0x1407e5e6e: add r12, rax
    r12 = v9610;

    // 0x1407e5e71: add r12, rdi
    r12 = v9618;

    // 0x1407e5e78: add r12, rcx
    r12 = v9626;

    // 0x1407e5e7b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8511;

    // 0x1407e5e82: or rdx, qword ptr [rbp - 0xe0]
    rdx = t214;

    // 0x1407e5e97: or rdx, qword ptr [rbp - 0xc8]
    rdx = t215;

    // 0x1407e5e9e: setne dl
    rdx = t216;

    // 0x1407e5ea1: or dl, al
    rdx = t216;

    // 0x1407e5ea9: and cl, dl
    rcx = t217;

    // 0x1407e5ead: or al, cl
    rax = t217;

    // 0x1407e5eaf: movzx eax, al
    rax = t218;

    // 0x1407e5eb2: imul rax, qword ptr [rbp - 0x210]
    rax = t219;

    // 0x1407e5eba: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3219;

    // 0x1407e5ec1: add rcx, qword ptr [rbp - 0x58]
    rcx = v3128;

    // 0x1407e5ec5: sub rcx, rax
    rcx = t220;

    // 0x1407e5ec8: add rax, qword ptr [rbp - 0x220]
    rax = t221;

    // 0x1407e5ed3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6485;

    // 0x1407e5eda: sub rdx, rax
    rdx = t222;

    // 0x1407e5edd: sub rdx, rcx
    rdx = v9742;

    // 0x1407e5eea: add rsi, rdx
    rsi = t223;

    // 0x1407e5eed: add rax, rcx
    rax = v9728;

    // 0x1407e5efa: add rcx, rax
    rcx = t224;

    // 0x1407e5efd: mov r8, rcx
    r8 = v9778;

    // 0x1407e5f0e: mov r10, qword ptr [rbp - 0x88]
    r10 = v4904;

    // 0x1407e5f15: mov rdi, r10
    rdi = v9794;

    // 0x1407e5f1f: mov rcx, rdi
    rcx = v9805;

    // 0x1407e5f26: mov rdx, rdi
    rdx = v9805;

    // 0x1407e5f30: add r8, rsi
    r8 = v9786;

    // 0x1407e5f48: mov rcx, r10
    rcx = v9862;

    // 0x1407e5f4f: mov r8, r10
    r8 = v9862;

    // 0x1407e5fca: sub rsi, rdx
    rsi = v9973;

    // 0x1407e5fda: mov r8, qword ptr [rbp - 0x10]
    r8 = v5313;

    // 0x1407e5fe2: add rcx, rdx
    rcx = v9981;

    // 0x1407e5fef: sub rdx, rcx
    rdx = v10017;

    // 0x1407e5ff6: add rcx, r15
    rcx = v9475;

    // 0x1407e5ff9: mov rsi, rdx
    rsi = v10019;

    // 0x1407e5ffc: imul rsi, r13
    rsi = v10039;

    // 0x1407e6006: add rax, rdx
    rax = v10027;

    // 0x1407e6009: imul rax, r14
    rax = t225;

    // 0x1407e600d: sub rdx, rax
    rdx = t226;

    // 0x1407e6010: add rcx, rax
    rcx = t227;

    // 0x1407e601d: add rsi, rcx
    rsi = t228;

    // 0x1407e6020: mov rax, qword ptr [rbp - 8]
    rax = v8974;

    // 0x1407e6024: mov rcx, rax
    rcx = v10099;

    // 0x1407e6027: or rcx, rbx
    rcx = v9536;

    // 0x1407e6031: or rcx, r9
    rcx = v9287;

    // 0x1407e603f: add rsi, rdx
    rsi = v10091;

    // 0x1407e6049: or r9, rax
    r9 = v10099;

    // 0x1407e605a: mov rax, qword ptr [rbp - 0x150]
    rax = v3076;

    // 0x1407e6061: imul rcx, rax
    rcx = t229;

    // 0x1407e6069: add rcx, rax
    rcx = v10182;

    // 0x1407e607d: mov rax, qword ptr [rbp - 0x200]
    rax = v4008;

    // 0x1407e60a7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3063;

    // 0x1407e60ae: mov rcx, rdx
    rcx = v10238;

    // 0x1407e60e4: sub rsi, r9
    rsi = v10232;

    // 0x1407e60ee: sub rsi, r10
    rsi = v10284;

    // 0x1407e60f1: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v7436;

    // 0x1407e6100: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x1407e610c: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v4564;

    // 0x1407e6123: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3511;

    // 0x1407e612a: mov r13, r11
    r13 = v10352;

    // 0x1407e612d: xor r13, rdi
    r13 = t230;

    // 0x1407e6130: imul r13, rdi
    r13 = t231;

    // 0x1407e6134: mov rcx, r13
    rcx = v10363;

    // 0x1407e6137: shr rcx, 0x3c
    rcx = t232;

    // 0x1407e613b: mov rax, r13
    rax = v10363;

    // 0x1407e613e: shr rax, 0x20
    rax = t233;

    // 0x1407e6142: shr rax, cl
    rax = t234;

    // 0x1407e6153: xor r13d, eax
    r13 = t235;

    // 0x1407e6156: imul edi, r13d
    rdi = t236;

    // 0x1407e6164: xor r11, rax
    r11 = t237;

    // 0x1407e6167: imul r11, rax
    r11 = t238;

    // 0x1407e616b: mov rcx, r11
    rcx = v10420;

    // 0x1407e616e: shr rcx, 0x3c
    rcx = t239;

    // 0x1407e6172: mov r8, r11
    r8 = v10420;

    // 0x1407e6175: shr r8, 0x20
    r8 = t240;

    // 0x1407e6179: shr r8, cl
    r8 = t241;

    // 0x1407e617c: xor r11d, r8d
    r11 = t242;

    // 0x1407e617f: imul eax, r11d
    rax = t243;

    // 0x1407e6183: xor eax, edi
    rax = t244;

    // 0x1407e6185: xor al, 0xd6
    rax = t245;

    // 0x1407e6187: add al, 0xa1
    rax = t246;

    // 0x1407e6189: mov ecx, eax
    rcx = t247;

    // 0x1407e6191: add rdx, rsi
    rdx = v10304;

    // 0x1407e6194: add r14, rsi
    r14 = v10304;

    // 0x1407e6197: add r9, qword ptr [rbp - 0x150]
    r9 = v10215;

    // 0x1407e619e: add r9, r10
    r9 = v10519;

    // 0x1407e61a1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8232;

    // 0x1407e61a5: imul rbx, rsi
    rbx = v10314;

    // 0x1407e61b5: imul r15, qword ptr [rbp - 0x30]
    r15 = t248;

    // 0x1407e61ba: sub rdx, r15
    rdx = t249;

    // 0x1407e61bd: sub r14, r15
    r14 = t250;

    // 0x1407e61c0: add r9, r15
    r9 = t251;

    // 0x1407e61c8: sub r14, rdx
    r14 = v10585;

    // 0x1407e61cb: add r9, rdx
    r9 = v10593;

    // 0x1407e61d3: add r9, r14
    r9 = v10613;

    // 0x1407e61f9: movzx eax, byte ptr [rbp - 0x98]
    rax = t252;

    // 0x1407e6200: and eax, ecx
    rax = t253;

    // 0x1407e6202: or rax, qword ptr [rbp - 0x148]
    rax = v10676;

    // 0x1407e6213: imul rdx, rax
    rdx = t254;

    // 0x1407e6221: add rcx, rdx
    rcx = t255;

    // 0x1407e6224: mov r14, qword ptr [rbp - 0x238]
    r14 = v3102;

    // 0x1407e622b: imul rcx, r14
    rcx = t256;

    // 0x1407e622f: mov rax, qword ptr [rbp - 0x230]
    rax = v3167;

    // 0x1407e623d: mov r11, qword ptr [rbp - 0x240]
    r11 = v3154;

    // 0x1407e6261: mov al, byte ptr [rbp - 0x100]
    rax = t257;

    // 0x1407e6267: and al, byte ptr [rbp - 0x110]
    rax = t258;

    // 0x1407e626d: and al, byte ptr [rbp - 0x44]
    rax = t259;

    // 0x1407e6270: movzx edi, al
    rdi = t260;

    // 0x1407e6273: mov rax, qword ptr [rbp - 0xa0]
    rax = v2849;

    // 0x1407e627a: and edi, eax
    rdi = t261;

    // 0x1407e627c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2924;

    // 0x1407e6286: mov r10, qword ptr [rbp - 0x40]
    r10 = v2807;

    // 0x1407e628d: or edi, eax
    rdi = t262;

    // 0x1407e628f: mov eax, dword ptr [rbp - 0x64]
    rax = t263;

    // 0x1407e6292: and al, byte ptr [rbp - 0x138]
    rax = t264;

    // 0x1407e6298: movzx esi, al
    rsi = t265;

    // 0x1407e62a6: or edi, esi
    rdi = t262;

    // 0x1407e62aa: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v5291;

    // 0x1407e62b8: mov r8, qword ptr [rbp - 0x228]
    r8 = v2673;

    // 0x1407e62bf: mov r15, qword ptr [rbp - 0x118]
    r15 = v9397;

    // 0x1407e62cd: mov r12, qword ptr [rbp - 0x58]
    r12 = v9834;

    // 0x1407e62d5: mov r12, qword ptr [rbp - 0x90]
    r12 = v10143;

    // 0x1407e62e0: mov r12, qword ptr [rbp - 0x88]
    r12 = v10192;

    // 0x1407e62ee: mov r12, r8
    r12 = v10870;

    // 0x1407e62f9: or eax, edi
    rax = t266;

    // 0x1407e62ff: mul rdx
    rax = t267;
    rdx = t268;

    // 0x1407e6302: add rdx, r11
    rdx = v10961;

    // 0x1407e6305: mov edi, dword ptr [rbp - 0x70]
    rdi = t269;

    // 0x1407e6308: and edi, dword ptr [rbp - 0x68]
    rdi = t270;

    // 0x1407e630b: and edi, dword ptr [rbp - 0x6c]
    rdi = t271;

    // 0x1407e6324: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v6253;

    // 0x1407e632b: sub rdi, rax
    rdi = t272;

    // 0x1407e632e: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v6274;

    // 0x1407e6335: sbb r8, rdx
    r8 = t273;

    // 0x1407e6340: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v6312;

    // 0x1407e6347: add rsi, rax
    rsi = t274;

    // 0x1407e634a: adc rdx, qword ptr [rbp - 0x1d0]
    rdx = t275;

    // 0x1407e6359: add rsi, rdi
    rsi = v11054;

    // 0x1407e635c: adc rdx, r8
    rdx = t276;

    // 0x1407e6384: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3180;

    // 0x1407e638b: sub rcx, rsi
    rcx = t277;

    // 0x1407e6398: add rax, rcx
    rax = t278;

    // 0x1407e639b: mov r9, qword ptr [rbp - 0x78]
    r9 = v8028;

    // 0x1407e63a3: add rsi, rax
    rsi = v11139;

    // 0x1407e63b0: sub rcx, rsi
    rcx = t279;

    // 0x1407e63b3: mov r8, qword ptr [rbp - 0x10]
    r8 = v5313;

    // 0x1407e63bb: sub r14, rsi
    r14 = t280;

    // 0x1407e63be: sub r14, rcx
    r14 = v11189;

    // 0x1407e63c1: imul r14, qword ptr [rbp - 0x50]
    r14 = t281;

    // 0x1407e63d3: sub rdx, rsi
    rdx = t282;

    // 0x1407e63d6: add rsi, rcx
    rsi = v11165;

    // 0x1407e63d9: add rax, rcx
    rax = v11185;

    // 0x1407e63dc: sub rdx, rcx
    rdx = v11218;

    // 0x1407e63df: add rsi, r14
    rsi = t283;

    // 0x1407e63e2: add rax, r14
    rax = v11205;

    // 0x1407e63e5: sub rdx, r14
    rdx = t284;

    // 0x1407e63e8: neg rax
    rax = t285;

    // 0x1407e63eb: mov r10, qword ptr [rbp - 0x18]
    r10 = v8799;

    // 0x1407e63f3: add rsi, rax
    rsi = v11250;

    // 0x1407e63f6: sub rdx, rax
    rdx = v11266;

    // 0x1407e6403: add rax, rdx
    rax = t286;

    // 0x1407e640b: add rax, rsi
    rax = v11288;

    // 0x1407e642b: mov rsi, r9
    rsi = v11159;

    // 0x1407e642e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8057;

    // 0x1407e6435: sub rdx, rax
    rdx = v11353;

    // 0x1407e6449: add rcx, rax
    rcx = v11347;

    // 0x1407e644c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8586;

    // 0x1407e6450: sub rdx, rcx
    rdx = v11385;

    // 0x1407e645d: add rax, rdx
    rax = t287;

    // 0x1407e6460: mov r9, qword ptr [rbp - 0x30]
    r9 = v8712;

    // 0x1407e6464: imul rax, r9
    rax = t288;

    // 0x1407e6468: add rax, rcx
    rax = v11407;

    // 0x1407e6475: sub rcx, rax
    rcx = t289;

    // 0x1407e6478: add rax, qword ptr [rbp - 0x168]
    rax = t290;

    // 0x1407e6489: add rdx, rax
    rdx = t291;

    // 0x1407e6490: add rdx, rcx
    rdx = v11439;

    // 0x1407e64a5: mov rcx, rsi
    rcx = v11351;

    // 0x1407e64b6: add rax, rdx
    rax = v11478;

    // 0x1407e64bd: sub rdx, rax
    rdx = v11474;

    // 0x1407e64ca: add rsi, rdx
    rsi = v11500;

    // 0x1407e64cd: imul rsi, qword ptr [rbp - 0x28]
    rsi = v11502;

    // 0x1407e64e6: imul rdi, r9
    rdi = t292;

    // 0x1407e64ea: sub rdx, rdi
    rdx = t293;

    // 0x1407e64ed: mov r8, rdx
    r8 = v11540;

    // 0x1407e64f4: sub rdx, r8
    rdx = v11540;

    // 0x1407e6501: add r9, rdx
    r9 = t294;

    // 0x1407e6509: sub rdx, r9
    rdx = v11554;

    // 0x1407e6516: add r10, rdx
    r10 = t295;

    // 0x1407e6521: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3063;

    // 0x1407e6528: add rcx, rax
    rcx = v11598;

    // 0x1407e652e: add rcx, rdi
    rcx = t296;

    // 0x1407e6531: add rcx, r8
    rcx = v11622;

    // 0x1407e6534: add rcx, r9
    rcx = v11630;

    // 0x1407e6537: add rcx, r10
    rcx = v11638;

    // 0x1407e6544: add rax, rcx
    rax = t297;

    // 0x1407e6547: add rax, r15
    rax = t298;

    // 0x1407e6551: pop rbp
    rbp = v2057;

    // 0x14048c6c4: mov rsp, r12
    rsp = v10935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9638;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10896;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10909;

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
    r9 = v10922;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10625;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10708;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t299;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11318;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048c6d4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x140422d7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423de37b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423de38c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407e48e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407e48f4: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xba;
    *(uint8_t*)0x7fff001fecce = 0xdb;
    *(uint8_t*)0x7fff001feccd = 0x70;
    *(uint8_t*)0x7fff001feccc = 0xca;
    *(uint8_t*)0x7fff001feccb = 0x48;
    *(uint8_t*)0x7fff001fecca = 0x72;
    *(uint8_t*)0x7fff001fecc9 = 0x30;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1407e4922: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a781e803d1ac945;

    // 0x1407e4938: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a781e803d1ac946;

    // 0x1407e493f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2849;

    // 0x1407e4950: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1407e4977: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbf6f3bc69d8e1d10;

    // 0x1407e497e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2924;

    // 0x1407e498f: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x8a;
    *(uint8_t*)0x7fff001fedf6 = 0x4;
    *(uint8_t*)0x7fff001fedf5 = 0x61;
    *(uint8_t*)0x7fff001fedf4 = 0x9a;
    *(uint8_t*)0x7fff001fedf3 = 0x12;
    *(uint8_t*)0x7fff001fedf2 = 0xab;
    *(uint8_t*)0x7fff001fedf1 = 0x2e;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1407e49b6: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2993;

    // 0x1407e49bf: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t384;
    *(uint8_t*)0x7fff001fed9e = t385;
    *(uint8_t*)0x7fff001fed9d = t386;
    *(uint8_t*)0x7fff001fed9c = t387;
    *(uint8_t*)0x7fff001fed9b = t388;
    *(uint8_t*)0x7fff001fed9a = t389;
    *(uint8_t*)0x7fff001fed99 = t390;
    *(uint64_t*)0x7fff001fed98 = v3012;

    // 0x1407e49d2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3037;

    // 0x1407e49e1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t391;
    *(uint8_t*)0x7fff001fecf6 = t392;
    *(uint8_t*)0x7fff001fecf5 = t393;
    *(uint8_t*)0x7fff001fecf4 = t394;
    *(uint8_t*)0x7fff001fecf3 = t395;
    *(uint8_t*)0x7fff001fecf2 = t396;
    *(uint8_t*)0x7fff001fecf1 = t397;
    *(uint64_t*)0x7fff001fecf0 = v3050;

    // 0x1407e49f0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3063;

    // 0x1407e49ff: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t398;
    *(uint8_t*)0x7fff001fece6 = t399;
    *(uint8_t*)0x7fff001fece5 = t400;
    *(uint8_t*)0x7fff001fece4 = t401;
    *(uint8_t*)0x7fff001fece3 = t402;
    *(uint8_t*)0x7fff001fece2 = t403;
    *(uint8_t*)0x7fff001fece1 = t404;
    *(uint64_t*)0x7fff001fece0 = v3076;

    // 0x1407e4a0e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x1407e4a1a: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t405;
    *(uint8_t*)0x7fff001febfe = t406;
    *(uint8_t*)0x7fff001febfd = t407;
    *(uint8_t*)0x7fff001febfc = t408;
    *(uint8_t*)0x7fff001febfb = t409;
    *(uint8_t*)0x7fff001febfa = t410;
    *(uint8_t*)0x7fff001febf9 = t411;
    *(uint64_t*)0x7fff001febf8 = v3102;

    // 0x1407e4a29: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t412;
    *(uint8_t*)0x7fff001fedbe = t413;
    *(uint8_t*)0x7fff001fedbd = t414;
    *(uint8_t*)0x7fff001fedbc = t415;
    *(uint8_t*)0x7fff001fedbb = t416;
    *(uint8_t*)0x7fff001fedba = t417;
    *(uint8_t*)0x7fff001fedb9 = t418;
    *(uint64_t*)0x7fff001fedb8 = v3115;

    // 0x1407e4a35: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v3128;

    // 0x1407e4a41: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t426;
    *(uint8_t*)0x7fff001fec2e = t427;
    *(uint8_t*)0x7fff001fec2d = t428;
    *(uint8_t*)0x7fff001fec2c = t429;
    *(uint8_t*)0x7fff001fec2b = t430;
    *(uint8_t*)0x7fff001fec2a = t431;
    *(uint8_t*)0x7fff001fec29 = t432;
    *(uint64_t*)0x7fff001fec28 = v3141;

    // 0x1407e4a50: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3154;

    // 0x1407e4a5f: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3167;

    // 0x1407e4a6e: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t433;
    *(uint8_t*)0x7fff001febee = t434;
    *(uint8_t*)0x7fff001febed = t435;
    *(uint8_t*)0x7fff001febec = t436;
    *(uint8_t*)0x7fff001febeb = t437;
    *(uint8_t*)0x7fff001febea = t438;
    *(uint8_t*)0x7fff001febe9 = t439;
    *(uint64_t*)0x7fff001febe8 = v3180;

    // 0x1407e4a8b: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0xaf;
    *(uint8_t*)0x7fff001fec16 = 0x62;
    *(uint8_t*)0x7fff001fec15 = 0xea;
    *(uint8_t*)0x7fff001fec14 = 0x2f;
    *(uint8_t*)0x7fff001fec13 = 0x1;
    *(uint8_t*)0x7fff001fec12 = 0x32;
    *(uint8_t*)0x7fff001fec11 = 0xb6;
    *(uint64_t*)0x7fff001fec10 = v3199;

    // 0x1407e4a9f: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3219;

    // 0x1407e4aa9: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t440;
    *(uint8_t*)0x7fff001fec26 = t441;
    *(uint8_t*)0x7fff001fec25 = t442;
    *(uint8_t*)0x7fff001fec24 = t443;
    *(uint8_t*)0x7fff001fec23 = t444;
    *(uint8_t*)0x7fff001fec22 = t445;
    *(uint8_t*)0x7fff001fec21 = t446;
    *(uint64_t*)0x7fff001fec20 = v3238;

    // 0x1407e4ac9: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x2e3000;

    // 0x1407e4aed: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x166906;

    // 0x1407e4af2: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4b0b: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v2673;

    // 0x1407e4b26: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4b2f: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4b7b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t447;
    *(uint8_t*)0x7fff001fed86 = t448;
    *(uint8_t*)0x7fff001fed85 = t449;
    *(uint8_t*)0x7fff001fed84 = t450;
    *(uint8_t*)0x7fff001fed83 = t451;
    *(uint8_t*)0x7fff001fed82 = t452;
    *(uint8_t*)0x7fff001fed81 = t453;
    *(uint64_t*)0x7fff001fed80 = v3511;

    // 0x1407e4bac: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
    *(uint64_t*)0x7fff001fee20 = v3570;

    // 0x1407e4bb0: add edi, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1407e4bb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4bba: cmp r12, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x1407e4bbd: adc eax, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1407e4c2d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3732;

    // 0x1407e4c48: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3775;

    // 0x1407e4c64: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4c88: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4c90: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4cb4: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v3954;

    // 0x1407e4d10: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x59;
    *(uint8_t*)0x7fff001fed0e = 0x27;
    *(uint8_t*)0x7fff001fed0d = 0x4a;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint64_t*)0x7fff001fed08 = v4073;

    // 0x1407e4d33: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xa5;
    *(uint8_t*)0x7fff001fec32 = 0x4d;
    *(uint8_t*)0x7fff001fec31 = 0xb;
    *(uint64_t*)0x7fff001fec30 = v4008;

    // 0x1407e4d4f: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4d5a: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4d89: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4d93: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4da3: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4db0: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4ddd: mov dword ptr [rbp - 0x44], r12d
    *(uint8_t*)0x7fff001fedef = 0xa5;
    *(uint8_t*)0x7fff001fedee = 0x4d;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint32_t*)0x7fff001fedec = 0xa54d0b26;

    // 0x1407e4de1: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3792;

    // 0x1407e4def: add eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t461;

    // 0x1407e4e12: cmp rcx, rdx
    *(bytes<0>*)<sym> = t464;

    // 0x1407e4e24: cmp rcx, 0x14
    *(bytes<0>*)<sym> = t465;

    // 0x1407e4e28: adc esi, eax
    *(bytes<0>*)<sym> = t466;

    // 0x1407e4e74: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4624;

    // 0x1407e4e9b: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4ea5: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4ed8: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4564;

    // 0x1407e4eec: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4ef6: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4f04: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4f0f: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e4f90: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4904;

    // 0x1407e4fc6: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4955;

    // 0x1407e5013: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0xd7;
    *(uint8_t*)0x7fff001fec3e = 0x9f;
    *(uint8_t*)0x7fff001fec3d = 0x15;
    *(uint8_t*)0x7fff001fec3c = 0xf5;
    *(uint8_t*)0x7fff001fec3b = 0x6f;
    *(uint8_t*)0x7fff001fec3a = 0xbf;
    *(uint8_t*)0x7fff001fec39 = 0xee;
    *(uint64_t*)0x7fff001fec38 = v5211;

    // 0x1407e5059: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x8e;
    *(uint8_t*)0x7fff001fec46 = 0xa6;
    *(uint8_t*)0x7fff001fec45 = 0xd;
    *(uint8_t*)0x7fff001fec44 = 0x72;
    *(uint8_t*)0x7fff001fec43 = 0xf6;
    *(uint8_t*)0x7fff001fec42 = 0x35;
    *(uint8_t*)0x7fff001fec41 = 0xe;
    *(uint64_t*)0x7fff001fec40 = v5291;

    // 0x1407e506d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5313;

    // 0x1407e5089: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v5346;

    // 0x1407e50c9: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5417;

    // 0x1407e5107: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5500;

    // 0x1407e5115: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5517;

    // 0x1407e512b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xed;
    *(uint64_t*)0x7fff001fed38 = v5550;

    // 0x1407e514a: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t467;
    *(uint32_t*)0x7fff001fedc0 = t468;

    // 0x1407e517c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t469;
    *(uint8_t*)0x7fff001fed1e = t470;
    *(uint8_t*)0x7fff001fed1d = t471;
    *(uint8_t*)0x7fff001fed1c = t472;
    *(uint8_t*)0x7fff001fed1b = t473;
    *(uint8_t*)0x7fff001fed1a = t474;
    *(uint8_t*)0x7fff001fed19 = t475;
    *(uint64_t*)0x7fff001fed18 = v5443;

    // 0x1407e5195: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint32_t*)0x7fff001fedc4 = t477;

    // 0x1407e51d9: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t478;
    *(uint32_t*)0x7fff001fedc8 = t479;

    // 0x1407e5273: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t480;
    *(uint8_t*)0x7fff001fed16 = t481;
    *(uint8_t*)0x7fff001fed15 = t482;
    *(uint8_t*)0x7fff001fed14 = t483;
    *(uint8_t*)0x7fff001fed13 = t484;
    *(uint8_t*)0x7fff001fed12 = t485;
    *(uint8_t*)0x7fff001fed11 = t486;
    *(uint64_t*)0x7fff001fed10 = v5939;

    // 0x1407e5284: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t487;
    *(uint8_t*)0x7fff001fed4e = t488;
    *(uint8_t*)0x7fff001fed4d = t489;
    *(uint8_t*)0x7fff001fed4c = t490;
    *(uint8_t*)0x7fff001fed4b = t491;
    *(uint8_t*)0x7fff001fed4a = t492;
    *(uint8_t*)0x7fff001fed49 = t493;
    *(uint64_t*)0x7fff001fed48 = v5835;

    // 0x1407e529d: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t494;
    *(uint32_t*)0x7fff001fedcc = t495;

    // 0x1407e52d9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t496;
    *(uint8_t*)0x7fff001fed2e = t497;
    *(uint8_t*)0x7fff001fed2d = t498;
    *(uint8_t*)0x7fff001fed2c = t499;
    *(uint8_t*)0x7fff001fed2b = t500;
    *(uint8_t*)0x7fff001fed2a = t501;
    *(uint8_t*)0x7fff001fed29 = t502;
    *(uint64_t*)0x7fff001fed28 = v6071;

    // 0x1407e531e: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6183;

    // 0x1407e5349: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x31;
    *(uint8_t*)0x7fff001fec76 = 0xa5;
    *(uint8_t*)0x7fff001fec75 = 0xf;
    *(uint8_t*)0x7fff001fec74 = 0xb;
    *(uint8_t*)0x7fff001fec73 = 0x66;
    *(uint8_t*)0x7fff001fec72 = 0x5c;
    *(uint8_t*)0x7fff001fec71 = 0x14;
    *(uint64_t*)0x7fff001fec70 = v6202;

    // 0x1407e5374: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x6;
    *(uint8_t*)0x7fff001fec5e = 0xed;
    *(uint8_t*)0x7fff001fec5d = 0x34;
    *(uint8_t*)0x7fff001fec5c = 0x94;
    *(uint8_t*)0x7fff001fec5b = 0xbd;
    *(uint8_t*)0x7fff001fec5a = 0x32;
    *(uint8_t*)0x7fff001fec59 = 0x94;
    *(uint64_t*)0x7fff001fec58 = v6253;

    // 0x1407e5388: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6274;

    // 0x1407e53a9: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x4a;
    *(uint8_t*)0x7fff001fec6e = 0xb1;
    *(uint8_t*)0x7fff001fec6d = 0xb7;
    *(uint8_t*)0x7fff001fec6c = 0x6f;
    *(uint8_t*)0x7fff001fec6b = 0x2e;
    *(uint8_t*)0x7fff001fec6a = 0x1d;
    *(uint8_t*)0x7fff001fec69 = 0x3d;
    *(uint64_t*)0x7fff001fec68 = v6312;

    // 0x1407e53b4: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xff;
    *(uint8_t*)0x7fff001fec66 = 0xff;
    *(uint8_t*)0x7fff001fec65 = 0xff;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint64_t*)0x7fff001fec60 = v6331;

    // 0x1407e53be: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x4a;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0xb7;
    *(uint8_t*)0x7fff001fed64 = 0x6f;
    *(uint8_t*)0x7fff001fed63 = 0x2e;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v6350;

    // 0x1407e53c8: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6369;

    // 0x1407e5406: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6426;

    // 0x1407e542b: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6464;

    // 0x1407e544f: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0xd3;
    *(uint8_t*)0x7fff001fec7e = 0xad;
    *(uint8_t*)0x7fff001fec7d = 0x65;
    *(uint8_t*)0x7fff001fec7c = 0x45;
    *(uint8_t*)0x7fff001fec7b = 0x9f;
    *(uint8_t*)0x7fff001fec7a = 0x6e;
    *(uint8_t*)0x7fff001fec79 = 0x71;
    *(uint64_t*)0x7fff001fec78 = v6485;

    // 0x1407e5543: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xeb;
    *(uint64_t*)0x7fff001feca8 = v6753;

    // 0x1407e5555: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x1;
    *(uint64_t*)0x7fff001fecb0 = v6774;

    // 0x1407e5566: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6801;

    // 0x1407e556e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6820;

    // 0x1407e5576: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6835;

    // 0x1407e558c: mov dword ptr [rbp - 0x154], edi
    *(uint8_t*)0x7fff001fecdf = 0x12;
    *(uint8_t*)0x7fff001fecde = 0xab;
    *(uint8_t*)0x7fff001fecdd = 0xa5;
    *(uint8_t*)0x7fff001fecdc = 0x82;
    *(uint32_t*)0x7fff001fecdc = 0x12aba582;

    // 0x1407e5596: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6874;

    // 0x1407e55af: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x2b;
    *(uint8_t*)0x7fff001fecda = 0x4f;
    *(uint8_t*)0x7fff001fecd9 = 0xd5;
    *(uint8_t*)0x7fff001fecd8 = 0x4a;
    *(uint32_t*)0x7fff001fecd8 = 0x2b4fd54a;

    // 0x1407e55bf: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v6927;

    // 0x1407e55d9: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = t503;

    // 0x1407e55df: mov ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1407e55e1: and ecx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t504;

    // 0x1407e55e4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t505;
    *(uint8_t*)0x7fff001fee2e = t506;
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2c = t508;
    *(uint8_t*)0x7fff001fee2b = t509;
    *(uint8_t*)0x7fff001fee2a = t510;
    *(uint8_t*)0x7fff001fee29 = t511;
    *(uint64_t*)0x7fff001fee28 = v6975;

    // 0x1407e563d: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7082;

    // 0x1407e56a3: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e56a9: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x7ba3261c;

    // 0x1407e56cd: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e56d8: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e56e9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x306395c4;

    // 0x1407e5710: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x98;
    *(uint8_t*)0x7fff001fec86 = 0x31;
    *(uint8_t*)0x7fff001fec85 = 0xca;
    *(uint8_t*)0x7fff001fec84 = 0xe2;
    *(uint8_t*)0x7fff001fec83 = 0x7b;
    *(uint8_t*)0x7fff001fec82 = 0xa3;
    *(uint8_t*)0x7fff001fec81 = 0x26;
    *(uint64_t*)0x7fff001fec80 = v7436;

    // 0x1407e578b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t512;
    *(uint8_t*)0x7fff001fecbe = t513;
    *(uint8_t*)0x7fff001fecbd = t514;
    *(uint8_t*)0x7fff001fecbc = t515;
    *(uint8_t*)0x7fff001fecbb = t516;
    *(uint8_t*)0x7fff001fecba = t517;
    *(uint8_t*)0x7fff001fecb9 = t518;
    *(uint64_t*)0x7fff001fecb8 = v7575;

    // 0x1407e57f7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0x5a;
    *(uint8_t*)0x7fff001fed15 = 0xec;
    *(uint8_t*)0x7fff001fed14 = 0x1b;
    *(uint8_t*)0x7fff001fed13 = 0x9f;
    *(uint8_t*)0x7fff001fed12 = 0x1c;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v7709;

    // 0x1407e5820: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1407e5868: mov dword ptr [rbp - 0x15c], esi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint32_t*)0x7fff001fecd4 = 0x1;

    // 0x1407e58ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfba6d87438b908fa;

    // 0x1407e58ee: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x1407e592c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8028;

    // 0x1407e593e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x9b;
    *(uint8_t*)0x7fff001fed06 = 0x48;
    *(uint8_t*)0x7fff001fed05 = 0xb1;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0xad;
    *(uint8_t*)0x7fff001fed02 = 0x26;
    *(uint8_t*)0x7fff001fed01 = 0xd2;
    *(uint64_t*)0x7fff001fed00 = v8057;

    // 0x1407e59da: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8232;

    // 0x1407e5a02: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t519;
    *(uint8_t*)0x7fff001fed6e = t520;
    *(uint8_t*)0x7fff001fed6d = t521;
    *(uint8_t*)0x7fff001fed6c = t522;
    *(uint8_t*)0x7fff001fed6b = t523;
    *(uint8_t*)0x7fff001fed6a = t524;
    *(uint8_t*)0x7fff001fed69 = t525;
    *(uint64_t*)0x7fff001fed68 = v8275;

    // 0x1407e5a10: mov byte ptr [rbp - 0x44], r14b
    *(uint8_t*)0x7fff001fedec = t526;
    *(uint8_t*)0x7fff001fedec = t526;

    // 0x1407e5a47: movups xmmword ptr [r10 + rcx], xmm1
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint8_t*)0x7fff001fed78 = 0xff;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff4ab1b76f2e1d3d42;

    // 0x1407e5a5e: mov qword ptr [r15 + r10], rcx
    *(uint64_t*)0x7fff001fed70 = v8364;

    // 0x1407e5a79: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t527;
    *(uint8_t*)0x7fff001fed56 = t528;
    *(uint8_t*)0x7fff001fed55 = t529;
    *(uint8_t*)0x7fff001fed54 = t530;
    *(uint8_t*)0x7fff001fed53 = t531;
    *(uint8_t*)0x7fff001fed52 = t532;
    *(uint8_t*)0x7fff001fed51 = t533;
    *(uint64_t*)0x7fff001fed50 = v8401;

    // 0x1407e5abf: mov qword ptr [r12 + r10], rcx
    *(uint8_t*)0x7fff001fed77 = 0xca;
    *(uint8_t*)0x7fff001fed76 = 0xd6;
    *(uint8_t*)0x7fff001fed75 = 0x48;
    *(uint8_t*)0x7fff001fed74 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v8465;

    // 0x1407e5ad1: mov word ptr [rcx + rbx], r10w
    *(uint16_t*)0x7fff001fed70 = 0xa582;

    // 0x1407e5aed: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t534;
    *(uint8_t*)0x7fff001fed5e = t535;
    *(uint8_t*)0x7fff001fed5d = t536;
    *(uint8_t*)0x7fff001fed5c = t537;
    *(uint8_t*)0x7fff001fed5b = t538;
    *(uint8_t*)0x7fff001fed5a = t539;
    *(uint8_t*)0x7fff001fed59 = t540;
    *(uint64_t*)0x7fff001fed58 = v8511;

    // 0x1407e5b2c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t541;
    *(uint8_t*)0x7fff001fee16 = t542;
    *(uint8_t*)0x7fff001fee15 = t543;
    *(uint8_t*)0x7fff001fee14 = t544;
    *(uint8_t*)0x7fff001fee13 = t545;
    *(uint8_t*)0x7fff001fee12 = t546;
    *(uint8_t*)0x7fff001fee11 = t547;
    *(uint64_t*)0x7fff001fee10 = v8586;

    // 0x1407e5b7d: mov eax, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1407e5b85: movzx eax, al
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x1407e5b88: and eax, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x1407e5b8b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v8712;

    // 0x1407e5ba1: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0xed;
    *(uint8_t*)0x7fff001fecc6 = 0x5c;
    *(uint8_t*)0x7fff001fecc5 = 0x23;
    *(uint8_t*)0x7fff001fecc4 = 0x98;
    *(uint8_t*)0x7fff001fecc3 = 0x38;
    *(uint8_t*)0x7fff001fecc2 = 0x69;
    *(uint8_t*)0x7fff001fecc1 = 0x2f;
    *(uint64_t*)0x7fff001fecc0 = v8264;

    // 0x1407e5bac: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t559;
    *(uint8_t*)0x7fff001fed4e = t560;
    *(uint8_t*)0x7fff001fed4d = t561;
    *(uint8_t*)0x7fff001fed4c = t562;
    *(uint8_t*)0x7fff001fed4b = t563;
    *(uint8_t*)0x7fff001fed4a = t564;
    *(uint8_t*)0x7fff001fed49 = t565;
    *(uint64_t*)0x7fff001fed48 = v8730;

    // 0x1407e5bca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8799;

    // 0x1407e5c54: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8974;

    // 0x1407e5c6c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb0145f83e5980b61;

    // 0x1407e5cb4: mov dword ptr [rcx + r12], r11d
    *(uint8_t*)0x7fff001fed73 = 0x2b;
    *(uint8_t*)0x7fff001fed72 = 0x4f;
    *(uint8_t*)0x7fff001fed71 = 0xd5;
    *(uint32_t*)0x7fff001fed70 = 0x2b4fd54a;

    // 0x1407e5ccd: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = t566;
    *(uint8_t*)0x7fff001ff00e = t567;
    *(uint8_t*)0x7fff001ff00d = t568;
    *(uint8_t*)0x7fff001ff00c = t569;
    *(uint8_t*)0x7fff001ff00b = t570;
    *(uint8_t*)0x7fff001ff00a = t571;
    *(uint8_t*)0x7fff001ff009 = t572;
    *(uint64_t*)0x7fff001ff008 = v9084;

    // 0x1407e5ce5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbfa342d46df10c54;

    // 0x1407e5d2f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff645be32612d795;

    // 0x1407e5d3a: mov edx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t477;

    // 0x1407e5d3d: and edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t573;

    // 0x1407e5d40: and edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t574;

    // 0x1407e5dc1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t575;
    *(uint8_t*)0x7fff001fed1e = t576;
    *(uint8_t*)0x7fff001fed1d = t577;
    *(uint8_t*)0x7fff001fed1c = t578;
    *(uint8_t*)0x7fff001fed1b = t579;
    *(uint8_t*)0x7fff001fed1a = t580;
    *(uint8_t*)0x7fff001fed19 = t581;
    *(uint64_t*)0x7fff001fed18 = v9397;

    // 0x1407e5df3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t582;
    *(uint8_t*)0x7fff001fede6 = t583;
    *(uint8_t*)0x7fff001fede5 = t584;
    *(uint8_t*)0x7fff001fede4 = t585;
    *(uint8_t*)0x7fff001fede3 = t586;
    *(uint8_t*)0x7fff001fede2 = t587;
    *(uint8_t*)0x7fff001fede1 = t588;
    *(uint64_t*)0x7fff001fede0 = v9449;

    // 0x1407e5eaf: movzx eax, al
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x1407e5f33: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t591;
    *(uint8_t*)0x7fff001fedde = t592;
    *(uint8_t*)0x7fff001feddd = t593;
    *(uint8_t*)0x7fff001feddc = t594;
    *(uint8_t*)0x7fff001feddb = t595;
    *(uint8_t*)0x7fff001fedda = t596;
    *(uint8_t*)0x7fff001fedd9 = t597;
    *(uint64_t*)0x7fff001fedd8 = v9834;

    // 0x1407e602a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9287;

    // 0x1407e6034: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10121;

    // 0x1407e6042: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t598;
    *(uint8_t*)0x7fff001feda6 = t599;
    *(uint8_t*)0x7fff001feda5 = t600;
    *(uint8_t*)0x7fff001feda4 = t601;
    *(uint8_t*)0x7fff001feda3 = t602;
    *(uint8_t*)0x7fff001feda2 = t603;
    *(uint8_t*)0x7fff001feda1 = t604;
    *(uint64_t*)0x7fff001feda0 = v10143;

    // 0x1407e604c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10162;

    // 0x1407e606c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t605;
    *(uint8_t*)0x7fff001fedae = t606;
    *(uint8_t*)0x7fff001fedad = t607;
    *(uint8_t*)0x7fff001fedac = t608;
    *(uint8_t*)0x7fff001fedab = t609;
    *(uint8_t*)0x7fff001fedaa = t610;
    *(uint8_t*)0x7fff001feda9 = t611;
    *(uint64_t*)0x7fff001feda8 = v10192;

    // 0x1407e6088: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xd;
    *(uint8_t*)0x7fff001fece6 = 0xdd;
    *(uint8_t*)0x7fff001fece5 = 0x3a;
    *(uint8_t*)0x7fff001fece4 = 0xfb;
    *(uint8_t*)0x7fff001fece3 = 0x4f;
    *(uint8_t*)0x7fff001fece2 = 0xd4;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v10215;

    // 0x1407e6153: xor r13d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1407e6156: imul edi, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x1407e617c: xor r11d, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x1407e617f: imul eax, r11d
    *(bytes<0>*)<sym> = t615;

    // 0x1407e6183: xor eax, edi
    *(bytes<0>*)<sym> = t616;

    // 0x1407e6189: mov ecx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x1407e61f9: movzx eax, byte ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x1407e6200: and eax, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x1407e6270: movzx edi, al
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1407e627a: and edi, eax
    *(bytes<0>*)<sym> = t623;

    // 0x1407e628d: or edi, eax
    *(bytes<0>*)<sym> = t624;

    // 0x1407e628f: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t495;

    // 0x1407e6298: movzx esi, al
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x1407e62c6: mov qword ptr [r8], r15
    *(uint8_t*)0x7fff001fee47 = t627;
    *(uint8_t*)0x7fff001fee46 = t628;
    *(uint8_t*)0x7fff001fee45 = t629;
    *(uint8_t*)0x7fff001fee44 = t630;
    *(uint8_t*)0x7fff001fee43 = t631;
    *(uint8_t*)0x7fff001fee42 = t632;
    *(uint8_t*)0x7fff001fee41 = t633;
    *(uint64_t*)0x7fff001fee40 = v10872;

    // 0x1407e62c9: mov qword ptr [r8 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t634;
    *(uint8_t*)0x7fff001fee4e = t635;
    *(uint8_t*)0x7fff001fee4d = t636;
    *(uint8_t*)0x7fff001fee4c = t637;
    *(uint8_t*)0x7fff001fee4b = t638;
    *(uint8_t*)0x7fff001fee4a = t639;
    *(uint8_t*)0x7fff001fee49 = t640;
    *(uint64_t*)0x7fff001fee48 = v9638;

    // 0x1407e62d1: mov qword ptr [r8 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t641;
    *(uint8_t*)0x7fff001fee76 = t642;
    *(uint8_t*)0x7fff001fee75 = t643;
    *(uint8_t*)0x7fff001fee74 = t644;
    *(uint8_t*)0x7fff001fee73 = t645;
    *(uint8_t*)0x7fff001fee72 = t646;
    *(uint8_t*)0x7fff001fee71 = t647;
    *(uint64_t*)0x7fff001fee70 = v10896;

    // 0x1407e62dc: mov qword ptr [r8 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t648;
    *(uint8_t*)0x7fff001fee8e = t649;
    *(uint8_t*)0x7fff001fee8d = t650;
    *(uint8_t*)0x7fff001fee8c = t651;
    *(uint8_t*)0x7fff001fee8b = t652;
    *(uint8_t*)0x7fff001fee8a = t653;
    *(uint8_t*)0x7fff001fee89 = t654;
    *(uint64_t*)0x7fff001fee88 = v10909;

    // 0x1407e62e7: mov qword ptr [r8 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t655;
    *(uint8_t*)0x7fff001fef2e = t656;
    *(uint8_t*)0x7fff001fef2d = t657;
    *(uint8_t*)0x7fff001fef2c = t658;
    *(uint8_t*)0x7fff001fef2b = t659;
    *(uint8_t*)0x7fff001fef2a = t660;
    *(uint8_t*)0x7fff001fef29 = t661;
    *(uint64_t*)0x7fff001fef28 = v10922;

    // 0x1407e62f9: or eax, edi
    *(bytes<0>*)<sym> = t662;

    // 0x1407e6305: mov edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t468;

    // 0x1407e6308: and edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t663;

    // 0x1407e630b: and edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t664;

    // 0x1407e6351: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v10625;

    // 0x1407e635f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t672;
    *(uint8_t*)0x7fff001fef3e = t673;
    *(uint8_t*)0x7fff001fef3d = t674;
    *(uint8_t*)0x7fff001fef3c = t675;
    *(uint8_t*)0x7fff001fef3b = t676;
    *(uint8_t*)0x7fff001fef3a = t677;
    *(uint8_t*)0x7fff001fef39 = t678;
    *(uint64_t*)0x7fff001fef38 = v10708;

    // 0x1407e6367: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t679;
    *(uint8_t*)0x7fff001fefae = t680;
    *(uint8_t*)0x7fff001fefad = t681;
    *(uint8_t*)0x7fff001fefac = t682;
    *(uint8_t*)0x7fff001fefab = t683;
    *(uint8_t*)0x7fff001fefaa = t684;
    *(uint8_t*)0x7fff001fefa9 = t685;
    *(uint64_t*)0x7fff001fefa8 = v11089;

    // 0x1407e636f: mov qword ptr [r12 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t686;
    *(uint8_t*)0x7fff001fefa6 = t687;
    *(uint8_t*)0x7fff001fefa5 = t688;
    *(uint8_t*)0x7fff001fefa4 = t689;
    *(uint8_t*)0x7fff001fefa3 = t690;
    *(uint8_t*)0x7fff001fefa2 = t691;
    *(uint8_t*)0x7fff001fefa1 = t692;
    *(uint64_t*)0x7fff001fefa0 = v11081;

    // 0x1407e640e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t693;
    *(uint8_t*)0x7fff001fefb6 = t694;
    *(uint8_t*)0x7fff001fefb5 = t695;
    *(uint8_t*)0x7fff001fefb4 = t696;
    *(uint8_t*)0x7fff001fefb3 = t697;
    *(uint8_t*)0x7fff001fefb2 = t698;
    *(uint8_t*)0x7fff001fefb1 = t699;
    *(uint64_t*)0x7fff001fefb0 = v11318;

    // 0x1407e6493: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v11451;

    // 0x14048c6c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14048c6cc;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t707;

    // 0x14048c6d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14048c6d8;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t708;
    *(uint8_t*)0x9831cae27ba3261c = t708;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t709;
    *(uint8_t*)0x9831cae27ba3261c = t709;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t710;
    *(uint8_t*)0x9831cae27ba3261c = t710;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t711;
    *(uint8_t*)0x9831cae27ba3261c = t711;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t712;
    *(uint8_t*)0x9831cae27ba3261c = t712;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t713;
    *(uint8_t*)0x9831cae27ba3261c = t713;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t714;
    *(uint8_t*)0x9831cae27ba3261c = t714;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t715;
    *(uint8_t*)0x9831cae27ba3261c = t715;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t716;
    *(uint8_t*)0x9831cae27ba3261c = t716;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t717;
    *(uint8_t*)0x9831cae27ba3261c = t717;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t718;
    *(uint8_t*)0x9831cae27ba3261c = t718;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t719;
    *(uint8_t*)0x9831cae27ba3261c = t719;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t720;
    *(uint8_t*)0x9831cae27ba3261c = t720;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t721;
    *(uint8_t*)0x9831cae27ba3261c = t721;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t722;
    *(uint8_t*)0x9831cae27ba3261c = t722;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t723;
    *(uint8_t*)0x9831cae27ba3261c = t723;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t724;
    *(uint8_t*)0x9831cae27ba3261c = t724;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t725;
    *(uint8_t*)0x9831cae27ba3261c = t725;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t726;
    *(uint8_t*)0x9831cae27ba3261c = t726;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t727;
    *(uint8_t*)0x9831cae27ba3261c = t727;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t728;
    *(uint8_t*)0x9831cae27ba3261c = t728;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t729;
    *(uint8_t*)0x9831cae27ba3261c = t729;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t730;
    *(uint8_t*)0x9831cae27ba3261c = t730;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t731;
    *(uint8_t*)0x9831cae27ba3261c = t731;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t732;
    *(uint8_t*)0x9831cae27ba3261c = t732;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t733;
    *(uint8_t*)0x9831cae27ba3261c = t733;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t734;
    *(uint8_t*)0x9831cae27ba3261c = t734;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t735;
    *(uint8_t*)0x9831cae27ba3261c = t735;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t736;
    *(uint8_t*)0x9831cae27ba3261c = t736;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t737;
    *(uint8_t*)0x9831cae27ba3261c = t737;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t738;
    *(uint8_t*)0x9831cae27ba3261c = t738;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t739;
    *(uint8_t*)0x9831cae27ba3261c = t739;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t740;
    *(uint8_t*)0x9831cae27ba3261c = t740;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t741;
    *(uint8_t*)0x9831cae27ba3261c = t741;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t742;
    *(uint8_t*)0x9831cae27ba3261c = t742;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t743;
    *(uint8_t*)0x9831cae27ba3261c = t743;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t744;
    *(uint8_t*)0x9831cae27ba3261c = t744;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t745;
    *(uint8_t*)0x9831cae27ba3261c = t745;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t746;
    *(uint8_t*)0x9831cae27ba3261c = t746;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t747;
    *(uint8_t*)0x9831cae27ba3261c = t747;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t748;
    *(uint8_t*)0x9831cae27ba3261c = t748;
```
