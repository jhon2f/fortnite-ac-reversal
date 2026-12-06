# Devirtualized pseudocode — chain driver_1403dead1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dead1` |
| seed | `0x47d4e90fba999515` |
| insns_emulated | `4000` |
| expected_insns | `1190` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x92e408184cadab24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1568 |
| raw mem_writes | 8502 |
| stmts after lifting | 6356 |
| constant-only writes before fold | 4235 |
| constant-only writes after fold  | 4235 |
| byte-stores coalesced | 517 |
| stmts killed by DCE | 3314 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0xfc8c3c40595f3ee0
   rcx = 0x39fa634db6cf634a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedd8
   rip = 0x92e408184cadab26
```

## CSE common sub-expressions

```
    t1 = (v3085 + v3035)
    t2 = (v2826 - v3924)
    t3 = (v3926 - v3964)
    t4 = (v3979 + v3971)
    t5 = (v3964 + v3924)
    t6 = (v4959 - v4955)
    t7 = (v4961 - v4910)
    t8 = (v5395 ^ v5393)
    t9 = (v5399 * v5393)
   t10 = (v5410 >> 0x3c)
   t11 = (v5419 >> 0x20)
   t12 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t13 = (v5428 ^ v5406)
   t14 = (v5455 * v5393)
   t15 = (v5468 ^ v5466)
   t16 = (v5470 * v5466)
   t17 = (v5481 >> 0x3c)
   t18 = (v5490 >> 0x20)
   t19 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t20 = (v5499 ^ v5477)
   t21 = (v5506 * v5466)
   t22 = (v5513 ^ v5462)
   t23 = (v5524 ^ v5517)
   t24 = (v5535 ^ v5533)
   t25 = (v5537 * v5533)
   t26 = (v5548 >> 0x3c)
   t27 = (v5557 >> 0x20)
   t28 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t29 = (v5566 ^ v5544)
   t30 = (v5573 * v5533)
   t31 = (v5580 ^ v5462)
   t32 = (v5593 ^ v5591)
   t33 = (v5606 * v5591)
   t34 = (v5617 >> 0x3c)
   t35 = (v5626 >> 0x20)
   t36 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t37 = (v5642 ^ v5584)
   t38 = (v5644 | v5526)
   t39 = (v5635 ^ v5613)
   t40 = (v5658 * v5591)
   t41 = (v5665 ^ v5462)
   t42 = (v5676 ^ v5669)
   t43 = (v5678 | v5651)
   t44 = concat(0x0, ((v5739 == 1) ? 0x1 : 0x0))
   t45 = (v5747 ^ v5745)
   t46 = (v5749 * v5745)
   t47 = (v5760 >> 0x3c)
   t48 = (v5769 >> 0x20)
   t49 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
   t50 = zext<?>(v5785)
   t51 = (v5778 ^ v5756)
   t52 = (v5804 * v5745)
   t53 = (v5811 ^ v5462)
   t54 = (v5815 - v5822)
   t55 = (v5838 + v5830)
   t56 = (v5840 * v5786)
   t57 = (v5888 + v5822)
   t58 = (v5973 - v5892)
   t59 = concat(extract<63:8>(v5830), 0x0)
   t60 = (v6473 - v5892)
   t61 = (v6475 - v6000)
   t62 = (v6546 + v6496)
   t63 = (v6665 + v5892)
   t64 = (v6675 - v6667)
   t65 = (v6970 - v5892)
   t66 = (v6972 - v6000)
   t67 = (v7004 + v6996)
   t68 = (v6667 + v6093)
   t69 = (v7127 - v7175)
   t70 = (v7191 * v7193)
   t71 = (v7209 - v7195)
   t72 = (v7195 + v7227)
   t73 = (v7231 + v7233)
   t74 = (v7183 - v7233)
   t75 = (v7253 - v7171)
   t76 = (v7261 - v7195)
   t77 = (v7269 - v7227)
   t78 = (v7373 - v7375)
   t79 = (v7377 + v7366)
   t80 = (v7393 - v7375)
   t81 = (v7430 | v7412)
   t82 = (v7444 * v7395)
   t83 = (v7385 - v7446)
   t84 = (v7458 + v7450)
   t85 = (v7446 + v7375)
   t86 = (v7395 - v7446)
   t87 = zext<?>(v7529)
   t88 = zext<?>(v7537)
   t89 = zext<?>(v7552)
   t90 = zext<?>(v7555)
   t91 = zext<?>(v7563)
   t92 = (v7578 >> 0x16)
   t93 = zext<?>(v7587)
   t94 = zext<?>(v7590)
   t95 = zext<?>(v7607)
   t96 = zext<?>(v7610)
   t97 = concat(0x0, (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v7662)
   t99 = zext<?>(v7678)
  t100 = zext<?>(v7687)
  t101 = (v7679 << 0x16)
  t102 = (v7527 >> 0x2c)
  t103 = zext<?>(v7725)
  t104 = (0x95a35 + (v7803 + v7805))
  t105 = concat(0x0, (((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7861)
  t107 = zext<?>(v7870)
  t108 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7895)
  t110 = zext<?>(v7903)
  t111 = zext<?>(v7911)
  t112 = zext<?>(v7920)
  t113 = zext<?>(v7937)
  t114 = (v7946 & v7702)
  t115 = (v7938 << 0x2c)
  t116 = (v7948 | v7955)
  t117 = (v7989 - v7962)
  t118 = (v7991 * v7982)
  t119 = (v7999 + v7962)
  t120 = (v8097 * v5786)
  t121 = (v8073 + v8099)
  t122 = (v8089 - v8099)
  t123 = (v8081 - v8099)
  t124 = (v8103 + v8129)
  t125 = (v8119 - v8129)
  t126 = concat(extract<63:8>(v8192), 0x0)
  t127 = (v8190 - v8196)
  t128 = (v8198 * v7982)
  t129 = (v8206 + v8196)
  t130 = (v8447 | v8067)
  t131 = (v8449 * v8439)
  t132 = (v8470 - v8460)
  t133 = (v8427 + v8472)
  t134 = (v8468 + v8490)
  t135 = (v8439 - v8494)
  t136 = (v8510 - v8480)
  t137 = (v8480 + v8490)
  t138 = (v8512 - v8490)
  t139 = (v8752 * v5786)
  t140 = (v8742 - v8760)
  t141 = (v8772 + v8764)
  t142 = (v8764 - v8782)
  t143 = (v8794 + v8786)
  t144 = (v8816 + v8808)
  t145 = (v8838 + v8830)
  t146 = (v8860 + v8760)
  t147 = (v8868 + v8782)
  t148 = (v8908 + v8900)
  t149 = (v8910 + v7807)
  t150 = zext<?>(v9732)
  t151 = zext<?>(v9809)
  t152 = zext<?>(v9886)
  t153 = zext<?>(v10039)
  t154 = zext<?>(v10268)
  t155 = zext<?>(v10307)
  t156 = zext<?>(v10384)
  t157 = zext<?>(v10499)
  t158 = zext<?>(v10538)
  t159 = zext<?>(v10577)
  t160 = (v10834 ^ v10711)
  t161 = (v10843 & v10836)
  t162 = (v10836 >> 0x2a)
  t163 = zext<?>(v11717)
  t164 = zext<?>(v11794)
  t165 = zext<?>(v11871)
  t166 = zext<?>(v12024)
  t167 = zext<?>(v12253)
  t168 = zext<?>(v12292)
  t169 = zext<?>(v12369)
  t170 = zext<?>(v12484)
  t171 = zext<?>(v12523)
  t172 = zext<?>(v12562)
  t173 = (v12704 << 0x2a)
  t174 = (v12706 | v10937)
  t175 = (v12810 ^ v12713)
  t176 = zext<?>(v13772)
  t177 = zext<?>(v13849)
  t178 = zext<?>(v14268)
  t179 = zext<?>(v14345)
  t180 = zext<?>(v14460)
  t181 = (v14850 ^ v14684)
  t182 = (v15068 * v15066)
  t183 = (v15074 >> 0x20)
  t184 = (v15083 >> 0x3c)
  t185 = (v15076 >> (zext<64>(extract<7:0>(v15085)) & 0x3f))
  t186 = (v15092 ^ v15070)
  t187 = (v15099 * v15066)
  t188 = (v15106 ^ v15064)
  t189 = (v15117 * v15110)
  t190 = (v15123 ^ v15064)
  t191 = (v15125 ^ v15119)
  t192 = (v15139 * v15110)
  t193 = (v15145 ^ v15141)
  t194 = (v15154 * v15110)
  t195 = (v15160 - v15156)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v3087)
  t281 = extract<55:48>(v3087)
  t282 = extract<47:40>(v3087)
  t283 = extract<39:32>(v3087)
  t284 = extract<31:24>(v3087)
  t285 = extract<23:16>(v3087)
  t286 = extract<15:8>(v3087)
  t287 = extract<63:56>(v3924)
  t288 = extract<55:48>(v3924)
  t289 = extract<47:40>(v3924)
  t290 = extract<39:32>(v3924)
  t291 = extract<31:24>(v3924)
  t292 = extract<23:16>(v3924)
  t293 = extract<15:8>(v3924)
  t294 = extract<63:56>(v4001)
  t295 = extract<55:48>(v4001)
  t296 = extract<47:40>(v4001)
  t297 = extract<39:32>(v4001)
  t298 = extract<31:24>(v4001)
  t299 = extract<23:16>(v4001)
  t300 = extract<15:8>(v4001)
  t301 = extract<63:56>(v5397)
  t302 = extract<55:48>(v5397)
  t303 = extract<47:40>(v5397)
  t304 = extract<39:32>(v5397)
  t305 = extract<31:24>(v5397)
  t306 = extract<23:16>(v5397)
  t307 = extract<15:8>(v5397)
  t308 = (extract<31:0>(v5743) & 0x1)
  t309 = extract<63:56>(v5786)
  t310 = extract<55:48>(v5786)
  t311 = extract<47:40>(v5786)
  t312 = extract<39:32>(v5786)
  t313 = extract<31:24>(v5785)
  t314 = extract<23:16>(v5785)
  t315 = extract<15:8>(v5785)
  t316 = extract<63:56>(v6108)
  t317 = extract<55:48>(v6108)
  t318 = extract<47:40>(v6108)
  t319 = extract<39:32>(v6108)
  t320 = extract<31:24>(v6108)
  t321 = extract<23:16>(v6108)
  t322 = extract<15:8>(v6108)
  t323 = extract<63:56>(v6121)
  t324 = extract<55:48>(v6121)
  t325 = extract<47:40>(v6121)
  t326 = extract<39:32>(v6121)
  t327 = extract<31:24>(v6121)
  t328 = extract<23:16>(v6121)
  t329 = extract<15:8>(v6121)
  t330 = extract<63:56>(v6134)
  t331 = extract<55:48>(v6134)
  t332 = extract<47:40>(v6134)
  t333 = extract<39:32>(v6134)
  t334 = extract<31:24>(v6134)
  t335 = extract<23:16>(v6134)
  t336 = extract<15:8>(v6134)
  t337 = extract<63:56>(v6147)
  t338 = extract<55:48>(v6147)
  t339 = extract<47:40>(v6147)
  t340 = extract<39:32>(v6147)
  t341 = extract<31:24>(v6147)
  t342 = extract<23:16>(v6147)
  t343 = extract<15:8>(v6147)
  t344 = extract<63:56>(v6160)
  t345 = extract<55:48>(v6160)
  t346 = extract<47:40>(v6160)
  t347 = extract<39:32>(v6160)
  t348 = extract<31:24>(v6160)
  t349 = extract<23:16>(v6160)
  t350 = extract<15:8>(v6160)
  t351 = extract<63:56>(v6173)
  t352 = extract<55:48>(v6173)
  t353 = extract<47:40>(v6173)
  t354 = extract<39:32>(v6173)
  t355 = extract<31:24>(v6173)
  t356 = extract<23:16>(v6173)
  t357 = extract<15:8>(v6173)
  t358 = extract<63:56>(v6212)
  t359 = extract<55:48>(v6212)
  t360 = extract<47:40>(v6212)
  t361 = extract<39:32>(v6212)
  t362 = extract<31:24>(v6212)
  t363 = extract<23:16>(v6212)
  t364 = extract<15:8>(v6212)
  t365 = extract<63:56>(v6000)
  t366 = extract<55:48>(v6000)
  t367 = extract<47:40>(v6000)
  t368 = extract<39:32>(v6000)
  t369 = extract<31:24>(v6000)
  t370 = extract<23:16>(v6000)
  t371 = extract<15:8>(v6000)
  t372 = extract<63:56>(v7059)
  t373 = extract<55:48>(v7059)
  t374 = extract<47:40>(v7059)
  t375 = extract<39:32>(v7059)
  t376 = extract<31:24>(v7059)
  t377 = extract<23:16>(v7059)
  t378 = extract<15:8>(v7059)
  t379 = extract<63:56>(v7412)
  t380 = extract<55:48>(v7412)
  t381 = extract<47:40>(v7412)
  t382 = extract<39:32>(v7412)
  t383 = extract<63:56>(v7504)
  t384 = extract<55:48>(v7504)
  t385 = extract<47:40>(v7504)
  t386 = extract<39:32>(v7504)
  t387 = extract<31:24>(v7504)
  t388 = extract<23:16>(v7504)
  t389 = extract<15:8>(v7504)
  t390 = extract<31:0>(v7527)
  t391 = (v7552 & 0x3fffff)
  t392 = (v7537 & 0x3fffff)
  t393 = extract<31:0>(v7580)
  t394 = (v7587 & 0x3fffff)
  t395 = -(v7563)
  t396 = (v7607 & 0x3fffff)
  t397 = -(extract<31:0>(v7650))
  t398 = (0x3fffff & v7678)
  t399 = extract<31:0>(v7716)
  t400 = (v7687 - v7662)
  t401 = extract<63:56>(v7807)
  t402 = extract<55:48>(v7807)
  t403 = extract<47:40>(v7807)
  t404 = extract<39:32>(v7807)
  t405 = extract<31:24>(v7807)
  t406 = extract<23:16>(v7807)
  t407 = extract<15:8>(v7807)
  t408 = extract<63:56>(v7356)
  t409 = extract<55:48>(v7356)
  t410 = extract<47:40>(v7356)
  t411 = extract<39:32>(v7356)
  t412 = extract<31:24>(v7356)
  t413 = extract<23:16>(v7356)
  t414 = extract<15:8>(v7356)
  t415 = extract<63:56>(v7844)
  t416 = extract<55:48>(v7844)
  t417 = extract<47:40>(v7844)
  t418 = extract<39:32>(v7844)
  t419 = extract<31:24>(v7844)
  t420 = extract<23:16>(v7844)
  t421 = extract<15:8>(v7844)
  t422 = (v7610 + extract<31:0>(v7650))
  t423 = -(v7861)
  t424 = (v7870 & 0x3fffff)
  t425 = (extract<31:0>(v7893) & extract<31:0>(v7650))
  t426 = (v7895 | extract<31:0>(v7859))
  t427 = (v7903 + v7725)
  t428 = (v7920 - v7911)
  t429 = extract<63:56>(v8003)
  t430 = extract<55:48>(v8003)
  t431 = extract<47:40>(v8003)
  t432 = extract<39:32>(v8003)
  t433 = extract<31:24>(v8003)
  t434 = extract<23:16>(v8003)
  t435 = extract<15:8>(v8003)
  t436 = extract<63:56>(v8171)
  t437 = extract<55:48>(v8171)
  t438 = extract<47:40>(v8171)
  t439 = extract<39:32>(v8171)
  t440 = extract<31:24>(v8171)
  t441 = extract<23:16>(v8171)
  t442 = extract<15:8>(v8171)
  t443 = extract<63:56>(v8210)
  t444 = extract<55:48>(v8210)
  t445 = extract<47:40>(v8210)
  t446 = extract<39:32>(v8210)
  t447 = extract<31:24>(v8210)
  t448 = extract<23:16>(v8210)
  t449 = extract<15:8>(v8210)
  t450 = extract<63:56>(v8592)
  t451 = extract<55:48>(v8592)
  t452 = extract<47:40>(v8592)
  t453 = extract<39:32>(v8592)
  t454 = extract<31:24>(v8592)
  t455 = extract<23:16>(v8592)
  t456 = extract<15:8>(v8592)
  t457 = extract<63:56>(v8952)
  t458 = extract<55:48>(v8952)
  t459 = extract<47:40>(v8952)
  t460 = extract<39:32>(v8952)
  t461 = extract<31:24>(v8952)
  t462 = extract<23:16>(v8952)
  t463 = extract<15:8>(v8952)
  t464 = extract<63:56>(v8958)
  t465 = extract<55:48>(v8958)
  t466 = extract<47:40>(v8958)
  t467 = extract<39:32>(v8958)
  t468 = extract<31:24>(v8958)
  t469 = extract<23:16>(v8958)
  t470 = extract<15:8>(v8958)
  t471 = extract<63:56>(v8964)
  t472 = extract<55:48>(v8964)
  t473 = extract<47:40>(v8964)
  t474 = extract<39:32>(v8964)
  t475 = extract<31:24>(v8964)
  t476 = extract<23:16>(v8964)
  t477 = extract<15:8>(v8964)
  t478 = extract<63:56>(v8972)
  t479 = extract<55:48>(v8972)
  t480 = extract<47:40>(v8972)
  t481 = extract<39:32>(v8972)
  t482 = extract<31:24>(v8972)
  t483 = extract<23:16>(v8972)
  t484 = extract<15:8>(v8972)
  t485 = extract<63:56>(v8984)
  t486 = extract<55:48>(v8984)
  t487 = extract<47:40>(v8984)
  t488 = extract<39:32>(v8984)
  t489 = extract<31:24>(v8984)
  t490 = extract<23:16>(v8984)
  t491 = extract<15:8>(v8984)
  t492 = extract<63:56>(v9252)
  t493 = extract<55:48>(v9252)
  t494 = extract<47:40>(v9252)
  t495 = extract<39:32>(v9252)
  t496 = extract<31:24>(v9252)
  t497 = extract<23:16>(v9252)
  t498 = extract<15:8>(v9252)
  t499 = extract<63:56>(v9299)
  t500 = extract<55:48>(v9299)
  t501 = extract<47:40>(v9299)
  t502 = extract<39:32>(v9299)
  t503 = extract<31:24>(v9299)
  t504 = extract<23:16>(v9299)
  t505 = extract<15:8>(v9299)
  t506 = extract<63:56>(v9002)
  t507 = extract<55:48>(v9002)
  t508 = extract<47:40>(v9002)
  t509 = extract<39:32>(v9002)
  t510 = extract<31:24>(v9002)
  t511 = extract<23:16>(v9002)
  t512 = extract<15:8>(v9002)
  t513 = extract<63:56>(v8982)
  t514 = extract<55:48>(v8982)
  t515 = extract<47:40>(v8982)
  t516 = extract<39:32>(v8982)
  t517 = extract<31:24>(v8982)
  t518 = extract<23:16>(v8982)
  t519 = extract<15:8>(v8982)
  t520 = extract<63:56>(v9377)
  t521 = extract<55:48>(v9377)
  t522 = extract<47:40>(v9377)
  t523 = extract<39:32>(v9377)
  t524 = extract<31:24>(v9377)
  t525 = extract<23:16>(v9377)
  t526 = extract<15:8>(v9377)
  t527 = extract<63:56>(v8986)
  t528 = extract<55:48>(v8986)
  t529 = extract<47:40>(v8986)
  t530 = extract<39:32>(v8986)
  t531 = extract<31:24>(v8986)
  t532 = extract<23:16>(v8986)
  t533 = extract<15:8>(v8986)
  t534 = extract<63:56>(v8988)
  t535 = extract<55:48>(v8988)
  t536 = extract<47:40>(v8988)
  t537 = extract<39:32>(v8988)
  t538 = extract<31:24>(v8988)
  t539 = extract<23:16>(v8988)
  t540 = extract<15:8>(v8988)
  t541 = extract<63:56>(v8994)
  t542 = extract<55:48>(v8994)
  t543 = extract<47:40>(v8994)
  t544 = extract<39:32>(v8994)
  t545 = extract<31:24>(v8994)
  t546 = extract<23:16>(v8994)
  t547 = extract<15:8>(v8994)
  t548 = extract<63:56>(v9374)
  t549 = extract<55:48>(v9374)
  t550 = extract<47:40>(v9374)
  t551 = extract<39:32>(v9374)
  t552 = extract<31:24>(v9374)
  t553 = extract<23:16>(v9374)
  t554 = extract<15:8>(v9374)
  t555 = extract<63:56>(v9004)
  t556 = extract<55:48>(v9004)
  t557 = extract<47:40>(v9004)
  t558 = extract<39:32>(v9004)
  t559 = extract<31:24>(v9004)
  t560 = extract<23:16>(v9004)
  t561 = extract<15:8>(v9004)
  t562 = extract<63:56>(v9008)
  t563 = extract<55:48>(v9008)
  t564 = extract<47:40>(v9008)
  t565 = extract<39:32>(v9008)
  t566 = extract<31:24>(v9008)
  t567 = extract<23:16>(v9008)
  t568 = extract<15:8>(v9008)
  t569 = concat(v9065, v9066, v9067, v9068, v9069, v9070, v9071, v9072, v9046, v9047, v9048, v9049, v9050, v9051, v9052, v9053)
  t570 = concat(v9095, v9096, v9097, v9098, v9099, v9100, v9101, v9102, v9076, v9077, v9078, v9079, v9080, v9081, v9082, v9083)
  t571 = concat(v9136, v9137, v9138, v9139, v9140, v9141, v9142, v9143, v9125, v9126, v9127, v9128, v9129, v9130, v9131, v9132)
  t572 = concat(v9242, v9243, v9244, v9245, v9246, v9247, v9248, v9249, v9204, v9205, v9206, v9207, v9208, v9209, v9210, v9211)
  t573 = concat(v9432, v9433, v9434, v9435, v9436, v9437, v9438, v9439, v9421, v9422, v9423, v9424, v9425, v9426, v9427, v9428)
  t574 = concat(v9454, v9455, v9456, v9457, v9458, v9459, v9460, v9461, v9443, v9444, v9445, v9446, v9447, v9448, v9449, v9450)
  t575 = concat(v9495, v9496, v9497, v9498, v9499, v9500, v9501, v9502, v9476, v9477, v9478, v9479, v9480, v9481, v9482, v9483)
  t576 = concat(v9555, v9556, v9557, v9558, v9559, v9560, v9561, v9562, v9536, v9537, v9538, v9539, v9540, v9541, v9542, v9543)
  t577 = concat(v9585, v9586, v9587, v9588, v9589, v9590, v9591, v9592, v9566, v9567, v9568, v9569, v9570, v9571, v9572, v9573)
  t578 = concat(v9596, v9597, v9598, v9599, v9600, v9601, v9602, v9603, v9577, v9578, v9579, v9580, v9581, v9582, v9583, v9584)
  t579 = extract<63:56>(v10723)
  t580 = extract<55:48>(v10723)
  t581 = extract<47:40>(v10723)
  t582 = extract<39:32>(v10723)
  t583 = extract<31:24>(v10723)
  t584 = extract<23:16>(v10723)
  t585 = extract<15:8>(v10723)
  t586 = extract<63:56>(v10715)
  t587 = extract<55:48>(v10715)
  t588 = extract<47:40>(v10715)
  t589 = extract<39:32>(v10715)
  t590 = extract<31:24>(v10715)
  t591 = extract<23:16>(v10715)
  t592 = extract<15:8>(v10715)
  t593 = extract<63:56>(v10717)
  t594 = extract<55:48>(v10717)
  t595 = extract<47:40>(v10717)
  t596 = extract<39:32>(v10717)
  t597 = extract<31:24>(v10717)
  t598 = extract<23:16>(v10717)
  t599 = extract<15:8>(v10717)
  t600 = extract<63:56>(v10727)
  t601 = extract<55:48>(v10727)
  t602 = extract<47:40>(v10727)
  t603 = extract<39:32>(v10727)
  t604 = extract<31:24>(v10727)
  t605 = extract<23:16>(v10727)
  t606 = extract<15:8>(v10727)
  t607 = extract<63:56>(v10725)
  t608 = extract<55:48>(v10725)
  t609 = extract<47:40>(v10725)
  t610 = extract<39:32>(v10725)
  t611 = extract<31:24>(v10725)
  t612 = extract<23:16>(v10725)
  t613 = extract<15:8>(v10725)
  t614 = extract<63:56>(v10845)
  t615 = extract<55:48>(v10845)
  t616 = extract<47:40>(v10845)
  t617 = extract<39:32>(v10845)
  t618 = extract<31:24>(v10845)
  t619 = extract<23:16>(v10845)
  t620 = extract<15:8>(v10845)
  t621 = extract<63:56>(v10729)
  t622 = extract<55:48>(v10729)
  t623 = extract<47:40>(v10729)
  t624 = extract<39:32>(v10729)
  t625 = extract<31:24>(v10729)
  t626 = extract<23:16>(v10729)
  t627 = extract<15:8>(v10729)
  t628 = extract<63:56>(v10711)
  t629 = extract<55:48>(v10711)
  t630 = extract<47:40>(v10711)
  t631 = extract<39:32>(v10711)
  t632 = extract<31:24>(v10711)
  t633 = extract<23:16>(v10711)
  t634 = extract<15:8>(v10711)
  t635 = extract<63:56>(v10896)
  t636 = extract<55:48>(v10896)
  t637 = extract<47:40>(v10896)
  t638 = extract<39:32>(v10896)
  t639 = extract<31:24>(v10896)
  t640 = extract<23:16>(v10896)
  t641 = extract<15:8>(v10896)
  t642 = extract<63:56>(v10937)
  t643 = extract<55:48>(v10937)
  t644 = extract<47:40>(v10937)
  t645 = extract<39:32>(v10937)
  t646 = extract<31:24>(v10937)
  t647 = extract<23:16>(v10937)
  t648 = extract<15:8>(v10937)
  t649 = extract<63:56>(v10943)
  t650 = extract<55:48>(v10943)
  t651 = extract<47:40>(v10943)
  t652 = extract<39:32>(v10943)
  t653 = extract<31:24>(v10943)
  t654 = extract<23:16>(v10943)
  t655 = extract<15:8>(v10943)
  t656 = extract<63:56>(v10949)
  t657 = extract<55:48>(v10949)
  t658 = extract<47:40>(v10949)
  t659 = extract<39:32>(v10949)
  t660 = extract<31:24>(v10949)
  t661 = extract<23:16>(v10949)
  t662 = extract<15:8>(v10949)
  t663 = extract<63:56>(v10957)
  t664 = extract<55:48>(v10957)
  t665 = extract<47:40>(v10957)
  t666 = extract<39:32>(v10957)
  t667 = extract<31:24>(v10957)
  t668 = extract<23:16>(v10957)
  t669 = extract<15:8>(v10957)
  t670 = extract<63:56>(v10987)
  t671 = extract<55:48>(v10987)
  t672 = extract<47:40>(v10987)
  t673 = extract<39:32>(v10987)
  t674 = extract<31:24>(v10987)
  t675 = extract<23:16>(v10987)
  t676 = extract<15:8>(v10987)
  t677 = extract<63:56>(v10967)
  t678 = extract<55:48>(v10967)
  t679 = extract<47:40>(v10967)
  t680 = extract<39:32>(v10967)
  t681 = extract<31:24>(v10967)
  t682 = extract<23:16>(v10967)
  t683 = extract<15:8>(v10967)
  t684 = extract<63:56>(v10971)
  t685 = extract<55:48>(v10971)
  t686 = extract<47:40>(v10971)
  t687 = extract<39:32>(v10971)
  t688 = extract<31:24>(v10971)
  t689 = extract<23:16>(v10971)
  t690 = extract<15:8>(v10971)
  t691 = extract<63:56>(v10973)
  t692 = extract<55:48>(v10973)
  t693 = extract<47:40>(v10973)
  t694 = extract<39:32>(v10973)
  t695 = extract<31:24>(v10973)
  t696 = extract<23:16>(v10973)
  t697 = extract<15:8>(v10973)
  t698 = extract<63:56>(v10979)
  t699 = extract<55:48>(v10979)
  t700 = extract<47:40>(v10979)
  t701 = extract<39:32>(v10979)
  t702 = extract<31:24>(v10979)
  t703 = extract<23:16>(v10979)
  t704 = extract<15:8>(v10979)
  t705 = extract<63:56>(v11359)
  t706 = extract<55:48>(v11359)
  t707 = extract<47:40>(v11359)
  t708 = extract<39:32>(v11359)
  t709 = extract<31:24>(v11359)
  t710 = extract<23:16>(v11359)
  t711 = extract<15:8>(v11359)
  t712 = extract<63:56>(v10989)
  t713 = extract<55:48>(v10989)
  t714 = extract<47:40>(v10989)
  t715 = extract<39:32>(v10989)
  t716 = extract<31:24>(v10989)
  t717 = extract<23:16>(v10989)
  t718 = extract<15:8>(v10989)
  t719 = extract<63:56>(v10993)
  t720 = extract<55:48>(v10993)
  t721 = extract<47:40>(v10993)
  t722 = extract<39:32>(v10993)
  t723 = extract<31:24>(v10993)
  t724 = extract<23:16>(v10993)
  t725 = extract<15:8>(v10993)
  t726 = concat(v11050, v11051, v11052, v11053, v11054, v11055, v11056, v11057, v11031, v11032, v11033, v11034, v11035, v11036, v11037, v11038)
  t727 = concat(v11080, v11081, v11082, v11083, v11084, v11085, v11086, v11087, v11061, v11062, v11063, v11064, v11065, v11066, v11067, v11068)
  t728 = concat(v11121, v11122, v11123, v11124, v11125, v11126, v11127, v11128, v11110, v11111, v11112, v11113, v11114, v11115, v11116, v11117)
  t729 = concat(v11227, v11228, v11229, v11230, v11231, v11232, v11233, v11234, v11189, v11190, v11191, v11192, v11193, v11194, v11195, v11196)
  t730 = concat(v11417, v11418, v11419, v11420, v11421, v11422, v11423, v11424, v11406, v11407, v11408, v11409, v11410, v11411, v11412, v11413)
  t731 = concat(v11439, v11440, v11441, v11442, v11443, v11444, v11445, v11446, v11428, v11429, v11430, v11431, v11432, v11433, v11434, v11435)
  t732 = concat(v11480, v11481, v11482, v11483, v11484, v11485, v11486, v11487, v11461, v11462, v11463, v11464, v11465, v11466, v11467, v11468)
  t733 = concat(v11540, v11541, v11542, v11543, v11544, v11545, v11546, v11547, v11521, v11522, v11523, v11524, v11525, v11526, v11527, v11528)
  t734 = concat(v11570, v11571, v11572, v11573, v11574, v11575, v11576, v11577, v11551, v11552, v11553, v11554, v11555, v11556, v11557, v11558)
  t735 = concat(v11581, v11582, v11583, v11584, v11585, v11586, v11587, v11588, v11562, v11563, v11564, v11565, v11566, v11567, v11568, v11569)
  t736 = extract<63:56>(v12696)
  t737 = extract<55:48>(v12696)
  t738 = extract<47:40>(v12696)
  t739 = extract<39:32>(v12696)
  t740 = extract<31:24>(v12696)
  t741 = extract<23:16>(v12696)
  t742 = extract<15:8>(v12696)
  t743 = extract<63:56>(v12702)
  t744 = extract<55:48>(v12702)
  t745 = extract<47:40>(v12702)
  t746 = extract<39:32>(v12702)
  t747 = extract<31:24>(v12702)
  t748 = extract<23:16>(v12702)
  t749 = extract<15:8>(v12702)
  t750 = extract<63:56>(v12812)
  t751 = extract<55:48>(v12812)
  t752 = extract<47:40>(v12812)
  t753 = extract<39:32>(v12812)
  t754 = extract<31:24>(v12812)
  t755 = extract<23:16>(v12812)
  t756 = extract<15:8>(v12812)
  t757 = extract<63:56>(v12922)
  t758 = extract<55:48>(v12922)
  t759 = extract<47:40>(v12922)
  t760 = extract<39:32>(v12922)
  t761 = extract<31:24>(v12922)
  t762 = extract<23:16>(v12922)
  t763 = extract<15:8>(v12922)
  t764 = extract<63:56>(v12928)
  t765 = extract<55:48>(v12928)
  t766 = extract<47:40>(v12928)
  t767 = extract<39:32>(v12928)
  t768 = extract<31:24>(v12928)
  t769 = extract<23:16>(v12928)
  t770 = extract<15:8>(v12928)
  t771 = extract<63:56>(v12966)
  t772 = extract<55:48>(v12966)
  t773 = extract<47:40>(v12966)
  t774 = extract<39:32>(v12966)
  t775 = extract<31:24>(v12966)
  t776 = extract<23:16>(v12966)
  t777 = extract<15:8>(v12966)
  t778 = extract<63:56>(v12950)
  t779 = extract<55:48>(v12950)
  t780 = extract<47:40>(v12950)
  t781 = extract<39:32>(v12950)
  t782 = extract<31:24>(v12950)
  t783 = extract<23:16>(v12950)
  t784 = extract<15:8>(v12950)
  t785 = extract<63:56>(v12952)
  t786 = extract<55:48>(v12952)
  t787 = extract<47:40>(v12952)
  t788 = extract<39:32>(v12952)
  t789 = extract<31:24>(v12952)
  t790 = extract<23:16>(v12952)
  t791 = extract<15:8>(v12952)
  t792 = extract<63:56>(v12958)
  t793 = extract<55:48>(v12958)
  t794 = extract<47:40>(v12958)
  t795 = extract<39:32>(v12958)
  t796 = extract<31:24>(v12958)
  t797 = extract<23:16>(v12958)
  t798 = extract<15:8>(v12958)
  t799 = extract<63:56>(v13338)
  t800 = extract<55:48>(v13338)
  t801 = extract<47:40>(v13338)
  t802 = extract<39:32>(v13338)
  t803 = extract<31:24>(v13338)
  t804 = extract<23:16>(v13338)
  t805 = extract<15:8>(v13338)
  t806 = concat(v13059, v13060, v13061, v13062, v13063, v13064, v13065, v13066, v13040, v13041, v13042, v13043, v13044, v13045, v13046, v13047)
  t807 = concat(v13100, v13101, v13102, v13103, v13104, v13105, v13106, v13107, v13089, v13090, v13091, v13092, v13093, v13094, v13095, v13096)
  t808 = concat(v13418, v13419, v13420, v13421, v13422, v13423, v13424, v13425, v13407, v13408, v13409, v13410, v13411, v13412, v13413, v13414)
  t809 = concat(v13459, v13460, v13461, v13462, v13463, v13464, v13465, v13466, v13440, v13441, v13442, v13443, v13444, v13445, v13446, v13447)
  t810 = concat(v13519, v13520, v13521, v13522, v13523, v13524, v13525, v13526, v13500, v13501, v13502, v13503, v13504, v13505, v13506, v13507)
  t811 = extract<63:56>(v14700)
  t812 = extract<55:48>(v14700)
  t813 = extract<47:40>(v14700)
  t814 = extract<39:32>(v14700)
  t815 = extract<31:24>(v14700)
  t816 = extract<23:16>(v14700)
  t817 = extract<15:8>(v14700)
  t818 = extract<63:56>(v14688)
  t819 = extract<55:48>(v14688)
  t820 = extract<47:40>(v14688)
  t821 = extract<39:32>(v14688)
  t822 = extract<31:24>(v14688)
  t823 = extract<23:16>(v14688)
  t824 = extract<15:8>(v14688)
  t825 = extract<63:56>(v14698)
  t826 = extract<55:48>(v14698)
  t827 = extract<47:40>(v14698)
  t828 = extract<39:32>(v14698)
  t829 = extract<31:24>(v14698)
  t830 = extract<23:16>(v14698)
  t831 = extract<15:8>(v14698)
  t832 = extract<63:56>(v14702)
  t833 = extract<55:48>(v14702)
  t834 = extract<47:40>(v14702)
  t835 = extract<39:32>(v14702)
  t836 = extract<31:24>(v14702)
  t837 = extract<23:16>(v14702)
  t838 = extract<15:8>(v14702)
  t839 = extract<63:56>(v14704)
  t840 = extract<55:48>(v14704)
  t841 = extract<47:40>(v14704)
  t842 = extract<39:32>(v14704)
  t843 = extract<31:24>(v14704)
  t844 = extract<23:16>(v14704)
  t845 = extract<15:8>(v14704)
  t846 = extract<63:56>(v14852)
  t847 = extract<55:48>(v14852)
  t848 = extract<47:40>(v14852)
  t849 = extract<39:32>(v14852)
  t850 = extract<31:24>(v14852)
  t851 = extract<23:16>(v14852)
  t852 = extract<15:8>(v14852)
  t853 = extract<63:56>(v14684)
  t854 = extract<55:48>(v14684)
  t855 = extract<47:40>(v14684)
  t856 = extract<39:32>(v14684)
  t857 = extract<31:24>(v14684)
  t858 = extract<23:16>(v14684)
  t859 = extract<15:8>(v14684)
  t860 = extract<63:56>(v14960)
  t861 = extract<55:48>(v14960)
  t862 = extract<47:40>(v14960)
  t863 = extract<39:32>(v14960)
  t864 = extract<31:24>(v14960)
  t865 = extract<23:16>(v14960)
  t866 = extract<15:8>(v14960)
  t867 = extract<63:56>(v14990)
  t868 = extract<55:48>(v14990)
  t869 = extract<47:40>(v14990)
  t870 = extract<39:32>(v14990)
  t871 = extract<31:24>(v14990)
  t872 = extract<23:16>(v14990)
  t873 = extract<15:8>(v14990)
  t874 = extract<7:0>(v15156)
  t875 = (0x2 * extract<7:0>(v15156))
  t876 = (0x3 * extract<7:0>(v15156))
  t877 = (0x4 * extract<7:0>(v15156))
  t878 = (0x5 * extract<7:0>(v15156))
  t879 = (0x6 * extract<7:0>(v15156))
  t880 = (0x7 * extract<7:0>(v15156))
  t881 = (0x8 * extract<7:0>(v15156))
  t882 = (0x9 * extract<7:0>(v15156))
  t883 = (0xa * extract<7:0>(v15156))
  t884 = (0xb * extract<7:0>(v15156))
  t885 = (0xc * extract<7:0>(v15156))
  t886 = (0xd * extract<7:0>(v15156))
  t887 = (0xe * extract<7:0>(v15156))
  t888 = (0xf * extract<7:0>(v15156))
  t889 = (0x10 * extract<7:0>(v15156))
  t890 = (0x11 * extract<7:0>(v15156))
  t891 = (0x12 * extract<7:0>(v15156))
  t892 = (0x13 * extract<7:0>(v15156))
  t893 = (0x14 * extract<7:0>(v15156))
  t894 = (0x15 * extract<7:0>(v15156))
  t895 = (0x16 * extract<7:0>(v15156))
  t896 = (0x17 * extract<7:0>(v15156))
  t897 = (0x18 * extract<7:0>(v15156))
  t898 = (0x19 * extract<7:0>(v15156))
  t899 = (0x1a * extract<7:0>(v15156))
  t900 = (0x1b * extract<7:0>(v15156))
  t901 = (0x1c * extract<7:0>(v15156))
  t902 = (0x1d * extract<7:0>(v15156))
  t903 = (0x1e * extract<7:0>(v15156))
  t904 = (0x1f * extract<7:0>(v15156))
  t905 = (0x20 * extract<7:0>(v15156))
  t906 = (0x21 * extract<7:0>(v15156))
  t907 = (0x22 * extract<7:0>(v15156))
  t908 = (0x23 * extract<7:0>(v15156))
  t909 = (0x24 * extract<7:0>(v15156))
  t910 = (0x25 * extract<7:0>(v15156))
  t911 = (0x26 * extract<7:0>(v15156))
  t912 = (0x27 * extract<7:0>(v15156))
  t913 = (0x28 * extract<7:0>(v15156))
  t914 = (0x29 * extract<7:0>(v15156))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414a16fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141051c4d: mov rbp, rsp
    rbp = v2770;

    // 0x141051c57: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141051c5f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141051c86: mov r8, rcx
    r8 = v2822;

    // 0x141051c90: mov r10, r9
    r10 = v2826;

    // 0x141051c96: mov rax, r10
    rax = v2830;

    // 0x141051ca9: imul rcx, r8
    rcx = v2850;

    // 0x141051cc4: mov rax, r10
    rax = v2830;

    // 0x141051cd7: imul rcx, r8
    rcx = v2910;

    // 0x141051d16: mov rax, r10
    rax = v2830;

    // 0x141051d3a: imul rcx, r8
    rcx = v3025;

    // 0x141051d48: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141051d50: add rax, rbx
    rax = t1;

    // 0x141051d77: mov rdi, rsi
    rdi = v2794;

    // 0x141051d81: mov rsi, rcx
    rsi = v3150;

    // 0x141051d8b: mov rax, rdx
    rax = v2792;

    // 0x141051dae: imul rdx, rsi
    rdx = v3194;

    // 0x141051db2: mov rsi, rdx
    rsi = v3202;

    // 0x141051dcb: mov r8, rdx
    r8 = v3236;

    // 0x141051df2: mov rdi, rax
    rdi = v3278;

    // 0x141051df5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141051e10: mov r12, rax
    r12 = v3288;

    // 0x141051e24: mov rsi, rdx
    rsi = v3337;

    // 0x141051e32: mov rcx, r14
    rcx = v3350;

    // 0x141051e40: add rcx, r11
    rcx = v3363;

    // 0x141051e43: mov rbx, rcx
    rbx = v3367;

    // 0x141051e46: add rcx, rsi
    rcx = v3343;

    // 0x141051ead: mov r12, qword ptr [rbp - 0x98]
    r12 = v3288;

    // 0x141051eb4: mov rax, r12
    rax = v3526;

    // 0x141051eca: mov rax, r8
    rax = v3409;

    // 0x141051f58: or rdi, rax
    rdi = v3814;

    // 0x141051f65: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2794;

    // 0x141051f7f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3236;

    // 0x141051f93: add rsi, rax
    rsi = v3874;

    // 0x141051f9d: mov rax, qword ptr [rbp - 0x78]
    rax = v3202;

    // 0x141051fab: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2673;

    // 0x141051fb2: mov r10, qword ptr [rsi + 0x158]
    r10 = v2059;

    // 0x141051fb9: sub r9, r10
    r9 = t2;

    // 0x141051fc3: mov rax, rcx
    rax = v3868;

    // 0x141051fde: sub r9, r8
    r9 = t3;

    // 0x141051feb: add rax, r9
    rax = t4;

    // 0x141051ff2: add r8, r10
    r8 = t5;

    // 0x141051ff5: add r8, rax
    r8 = v3993;

    // 0x141052029: imul r8, qword ptr [rbp - 0x18]
    r8 = v4048;

    // 0x14105204e: imul rcx, qword ptr [rbp - 0x90]
    rcx = v4087;

    // 0x141052063: mov r9, rdx
    r9 = v3830;

    // 0x141052079: mov rax, qword ptr [rsi + 0xa8]
    rax = v2315;

    // 0x14105208a: mov rcx, rbx
    rcx = v3859;

    // 0x141052091: add r8, rdx
    r8 = v4157;

    // 0x1410520a0: mov r13, r12
    r13 = v3526;

    // 0x1410520a6: mov rdx, r12
    rdx = v3526;

    // 0x1410520a9: mov r10, r12
    r10 = v3526;

    // 0x1410520ba: mov rax, r8
    rax = v4219;

    // 0x1410520c8: mov rsi, r14
    rsi = v4232;

    // 0x1410520da: add rsi, rbx
    rsi = v4245;

    // 0x1410520dd: mov rbx, rsi
    rbx = v4260;

    // 0x1410520e0: add rsi, rax
    rsi = v4225;

    // 0x1410520f1: add r10, rdi
    r10 = v3821;

    // 0x141052144: mov r9, rsi
    r9 = v4270;

    // 0x14105214b: mov rdi, rsi
    rdi = v4270;

    // 0x1410521bb: mov rax, qword ptr [rbp - 0x98]
    rax = v3288;

    // 0x1410521d6: mov r9, qword ptr [rbp - 0x48]
    r9 = v4362;

    // 0x1410521da: mov rdx, r9
    rdx = v4679;

    // 0x1410521e3: mov r8, qword ptr [rbp - 0x10]
    r8 = v4344;

    // 0x141052249: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3035;

    // 0x141052250: mov r12, qword ptr [rbp - 0x18]
    r12 = v2824;

    // 0x141052254: imul rdx, r12
    rdx = v4900;

    // 0x141052262: mov r15, qword ptr [rbp - 0x80]
    r15 = v2794;

    // 0x141052269: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2962;

    // 0x141052280: mov r11, qword ptr [rbp - 0x90]
    r11 = v3150;

    // 0x141052287: imul rcx, r11
    rcx = v4945;

    // 0x14105228b: mov rax, qword ptr [rbp - 0x68]
    rax = v3087;

    // 0x14105228f: sub rax, rcx
    rax = t6;

    // 0x141052292: sub rax, rdx
    rax = t7;

    // 0x141052295: mov rsi, rax
    rsi = v4969;

    // 0x1410522b1: add rax, rsi
    rax = v4997;

    // 0x1410522bb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x1410522d0: mov rsi, r14
    rsi = v5030;

    // 0x1410522da: mov rcx, rsi
    rcx = v5043;

    // 0x1410522e1: mov rdx, rsi
    rdx = v5043;

    // 0x1410522f5: mov r8, r14
    r8 = v5030;

    // 0x1410522ff: mov rcx, r8
    rcx = v5083;

    // 0x141052306: mov r9, r8
    r9 = v5083;

    // 0x141052328: mov rdi, r14
    rdi = v5030;

    // 0x141052332: mov rcx, rdi
    rcx = v5145;

    // 0x141052339: mov rax, rdi
    rax = v5145;

    // 0x141052357: mov rdi, r14
    rdi = v5030;

    // 0x141052361: mov rcx, rdi
    rcx = v5203;

    // 0x141052368: mov r8, rdi
    r8 = v5203;

    // 0x1410523c0: mov r8, r14
    r8 = v5030;

    // 0x1410523ca: mov rcx, r8
    rcx = v5323;

    // 0x1410523d1: mov r9, r8
    r9 = v5323;

    // 0x1410523f7: mov r10, rdx
    r10 = v5387;

    // 0x1410523fa: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141052408: mov r9, rcx
    r9 = v5391;

    // 0x14105240b: mov r8, rcx
    r8 = v5391;

    // 0x14105240e: xor r9, rdi
    r9 = t8;

    // 0x141052411: imul r9, rdi
    r9 = t9;

    // 0x141052415: mov rcx, r9
    rcx = v5406;

    // 0x141052418: shr rcx, 0x3c
    rcx = t10;

    // 0x14105241c: mov rdx, r9
    rdx = v5406;

    // 0x14105241f: shr rdx, 0x20
    rdx = t11;

    // 0x141052423: shr rdx, cl
    rdx = t12;

    // 0x141052429: mov r13, r10
    r13 = v5435;

    // 0x141052430: xor rdx, r9
    rdx = t13;

    // 0x141052433: imul rdx, rdi
    rdx = t14;

    // 0x141052441: mov rdi, r8
    rdi = v5397;

    // 0x141052444: xor rdi, rsi
    rdi = t15;

    // 0x141052447: imul rdi, rsi
    rdi = t16;

    // 0x14105244b: mov rcx, rdi
    rcx = v5477;

    // 0x14105244e: shr rcx, 0x3c
    rcx = t17;

    // 0x141052452: mov r9, rdi
    r9 = v5477;

    // 0x141052455: shr r9, 0x20
    r9 = t18;

    // 0x141052459: shr r9, cl
    r9 = t19;

    // 0x14105245c: xor r9, rdi
    r9 = t20;

    // 0x14105245f: imul r9, rsi
    r9 = t21;

    // 0x141052463: xor r9, rdx
    r9 = t22;

    // 0x141052470: xor rsi, r9
    rsi = t23;

    // 0x14105247d: mov r10, r8
    r10 = v5397;

    // 0x141052480: xor r10, r9
    r10 = t24;

    // 0x141052483: imul r10, r9
    r10 = t25;

    // 0x141052487: mov rcx, r10
    rcx = v5544;

    // 0x14105248a: shr rcx, 0x3c
    rcx = t26;

    // 0x14105248e: mov rdi, r10
    rdi = v5544;

    // 0x141052491: shr rdi, 0x20
    rdi = t27;

    // 0x141052495: shr rdi, cl
    rdi = t28;

    // 0x141052498: xor rdi, r10
    rdi = t29;

    // 0x14105249b: imul rdi, r9
    rdi = t30;

    // 0x14105249f: xor rdi, rdx
    rdi = t31;

    // 0x1410524ac: mov r10, r8
    r10 = v5397;

    // 0x1410524b6: xor r10, r9
    r10 = t32;

    // 0x1410524b9: imul r10, r9
    r10 = t33;

    // 0x1410524bd: mov rcx, r10
    rcx = v5613;

    // 0x1410524c0: shr rcx, 0x3c
    rcx = t34;

    // 0x1410524c4: mov rbx, r10
    rbx = v5613;

    // 0x1410524c7: shr rbx, 0x20
    rbx = t35;

    // 0x1410524cb: shr rbx, cl
    rbx = t36;

    // 0x1410524d8: xor rcx, rdi
    rcx = t37;

    // 0x1410524db: or rcx, rsi
    rcx = t38;

    // 0x1410524de: xor rbx, r10
    rbx = t39;

    // 0x1410524e1: imul rbx, r9
    rbx = t40;

    // 0x1410524e5: xor rbx, rdx
    rbx = t41;

    // 0x1410524f2: xor rdi, rbx
    rdi = t42;

    // 0x1410524fc: mov r13, r15
    r13 = v4916;

    // 0x1410524ff: mov r15, r12
    r15 = v4908;

    // 0x141052513: sub rsi, rax
    rsi = v5713;

    // 0x141052516: imul rsi, r9
    rsi = v5715;

    // 0x14105251d: or rdi, rcx
    rdi = t43;

    // 0x141052520: sete r9b
    r9 = t44;

    // 0x141052524: mov rbx, r9
    rbx = v5741;

    // 0x141052531: mov r9, r8
    r9 = v5397;

    // 0x141052534: xor r9, rdi
    r9 = t45;

    // 0x141052537: imul r9, rdi
    r9 = t46;

    // 0x14105253b: mov rcx, r9
    rcx = v5756;

    // 0x14105253e: shr rcx, 0x3c
    rcx = t47;

    // 0x141052542: mov r10, r9
    r10 = v5756;

    // 0x141052545: shr r10, 0x20
    r10 = t48;

    // 0x141052549: shr r10, cl
    r10 = t49;

    // 0x14105254c: and ebx, r15d
    rbx = t50;

    // 0x141052553: xor r10, r9
    r10 = t51;

    // 0x141052556: imul r10, rdi
    r10 = t52;

    // 0x14105255a: xor r10, rdx
    r10 = t53;

    // 0x14105255d: add rsi, rax
    rsi = v5723;

    // 0x141052560: sub r10, rsi
    r10 = t54;

    // 0x14105256d: add r15, r10
    r15 = t55;

    // 0x14105257a: mov rdi, r14
    rdi = v5030;

    // 0x141052584: mov rcx, rdi
    rcx = v5859;

    // 0x14105258b: mov rdx, rdi
    rdx = v5859;

    // 0x141052595: imul r15, rbx
    r15 = t56;

    // 0x141052599: add r15, rsi
    r15 = t57;

    // 0x1410525ad: mov rdi, r14
    rdi = v5030;

    // 0x1410525b7: mov rcx, rdi
    rcx = v5922;

    // 0x1410525be: mov rax, rdi
    rax = v5922;

    // 0x1410525d5: mov r11, r13
    r11 = v5691;

    // 0x1410525e2: sub rsi, r15
    rsi = t58;

    // 0x1410525ec: imul rsi, rcx
    rsi = v5975;

    // 0x1410525f0: mov r8, rsi
    r8 = v5996;

    // 0x141052611: mov rsi, r14
    rsi = v5030;

    // 0x14105261b: mov rcx, rsi
    rcx = v6034;

    // 0x141052622: mov rdi, rsi
    rdi = v6034;

    // 0x141052643: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x14105264a: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141052651: mov r12, qword ptr [rcx + 8]
    r12 = v2048;

    // 0x141052655: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x14105265d: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14105266b: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141052679: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x141052687: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x141052695: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1410526bf: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1410526d7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2870;

    // 0x1410526eb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2941;

    // 0x141052701: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3066;

    // 0x141052722: mov rsi, r14
    rsi = v5030;

    // 0x141052733: mov rcx, rsi
    rcx = v6297;

    // 0x14105273a: mov rdi, rsi
    rdi = v6297;

    // 0x141052744: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3385;

    // 0x141052748: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3903;

    // 0x14105274f: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4301;

    // 0x141052771: sete r10b
    r10 = t59;

    // 0x14105278d: mov rcx, r14
    rcx = v6386;

    // 0x141052794: mov r9, r14
    r9 = v6386;

    // 0x1410527a8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3882;

    // 0x1410527b4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3947;

    // 0x1410527bb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3924;

    // 0x1410527d8: mov rdx, r9
    rdx = v6455;

    // 0x1410527db: sub rdx, r15
    rdx = t60;

    // 0x1410527de: mov rsi, r8
    rsi = v6000;

    // 0x1410527e8: sub rdx, r8
    rdx = t61;

    // 0x1410527f5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3288;

    // 0x1410527fc: mov r9, rbx
    r9 = v6506;

    // 0x1410527ff: xor r9, rdi
    r9 = v6504;

    // 0x141052806: mov rcx, r9
    rcx = v6517;

    // 0x14105280d: mov rax, r9
    rax = v6517;

    // 0x141052821: add r8, rdx
    r8 = t62;

    // 0x141052835: mov rdi, rbx
    rdi = v6506;

    // 0x141052838: xor rdi, rdx
    rdi = v6567;

    // 0x14105283f: mov rcx, rdi
    rcx = v6578;

    // 0x141052846: mov r9, rdi
    r9 = v6578;

    // 0x141052876: lea r11, [rsi + r8]
    r11 = v6483;

    // 0x14105287a: add r11, r15
    r11 = t63;

    // 0x141052887: sub rsi, r11
    rsi = t64;

    // 0x1410528b3: mov r9, rbx
    r9 = v6506;

    // 0x1410528b6: mov rdx, rbx
    rdx = v6506;

    // 0x1410528b9: xor r9, rdi
    r9 = v6723;

    // 0x1410528c0: mov rcx, r9
    rcx = v6736;

    // 0x1410528c7: mov rbx, r9
    rbx = v6736;

    // 0x1410528db: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4001;

    // 0x141052913: mov r9, rdx
    r9 = v6727;

    // 0x141052916: xor r9, rdi
    r9 = v6812;

    // 0x14105291d: mov rcx, r9
    rcx = v6823;

    // 0x141052924: mov rbx, r9
    rbx = v6823;

    // 0x141052938: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4171;

    // 0x14105293f: mov r10, qword ptr [rbp - 0x108]
    r10 = v5009;

    // 0x141052974: xor rdx, rdi
    rdx = v6903;

    // 0x14105297b: mov rcx, rdx
    rcx = v6912;

    // 0x141052982: mov r10, rdx
    r10 = v6912;

    // 0x14105299d: mov rax, r10
    rax = v6952;

    // 0x1410529a0: sub rax, r15
    rax = t65;

    // 0x1410529a3: sub rax, qword ptr [rbp - 0xd8]
    rax = t66;

    // 0x1410529aa: sub rax, r8
    rax = v6980;

    // 0x1410529ad: sub rax, rsi
    rax = v6988;

    // 0x1410529ba: add rcx, rax
    rcx = t67;

    // 0x1410529bd: add r11, qword ptr [rbp - 0x70]
    r11 = t68;

    // 0x1410529c1: add r11, rsi
    r11 = v7014;

    // 0x1410529d6: mov r10, rax
    r10 = v7046;

    // 0x1410529d9: add r11, rcx
    r11 = v7022;

    // 0x1410529ed: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2794;

    // 0x141052a03: mov r11, rdx
    r11 = v7080;

    // 0x141052a0c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6239;

    // 0x141052a13: sub r12, rdx
    r12 = v6106;

    // 0x141052a16: mov rcx, r12
    rcx = v7127;

    // 0x141052a19: mov r9, qword ptr [rbp - 0x50]
    r9 = v5435;

    // 0x141052a21: add rdx, rcx
    rdx = v7139;

    // 0x141052a24: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4136;

    // 0x141052a28: sub rsi, rdx
    rsi = v7151;

    // 0x141052a2e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5695;

    // 0x141052a32: imul rax, rbx
    rax = v7161;

    // 0x141052a36: add rcx, rax
    rcx = v7171;

    // 0x141052a39: sub r12, rcx
    r12 = t69;

    // 0x141052a3c: mov rsi, r12
    rsi = v7183;

    // 0x141052a3f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5786;

    // 0x141052a43: imul rsi, r14
    rsi = t70;

    // 0x141052a47: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5030;

    // 0x141052a4e: sub r8, rdx
    r8 = v7199;

    // 0x141052a54: sub r8, rsi
    r8 = t71;

    // 0x141052a57: mov r15, qword ptr [rbp - 0x48]
    r15 = v5983;

    // 0x141052a5b: imul r8, r15
    r8 = v7217;

    // 0x141052a5f: lea rcx, [rdx + rax]
    rcx = v7171;

    // 0x141052a63: lea rdi, [rsi + r8]
    rdi = t72;

    // 0x141052a67: add rcx, rdi
    rcx = t73;

    // 0x141052a6a: sub r12, rdi
    r12 = t74;

    // 0x141052a6d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5397;

    // 0x141052a74: sub rdi, rdx
    rdi = v7251;

    // 0x141052a77: sub rdi, rax
    rdi = t75;

    // 0x141052a7a: sub rdi, rsi
    rdi = t76;

    // 0x141052a7d: sub rdi, r8
    rdi = t77;

    // 0x141052a80: mov rax, r12
    rax = v7243;

    // 0x141052a83: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6634;

    // 0x141052a8b: add rcx, rax
    rcx = v7235;

    // 0x141052a8e: sub rdi, rax
    rdi = v7277;

    // 0x141052a91: sub r12, rax
    r12 = v7243;

    // 0x141052a94: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6685;

    // 0x141052a9c: add rcx, rdi
    rcx = v7293;

    // 0x141052a9f: sub r12, rdi
    r12 = v7309;

    // 0x141052aa2: mov rdi, r10
    rdi = v7057;

    // 0x141052aad: add r12, rcx
    r12 = v7323;

    // 0x141052abd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2792;

    // 0x141052ac4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6173;

    // 0x141052acb: sub rcx, r11
    rcx = t78;

    // 0x141052ace: add rcx, rax
    rcx = t79;

    // 0x141052ad1: mov r8, qword ptr [rbp - 0x18]
    r8 = v6108;

    // 0x141052ad5: sub r8, r11
    r8 = t80;

    // 0x141052ad8: mov r10, rbx
    r10 = v7169;

    // 0x141052ade: or r14, r9
    r14 = v7193;

    // 0x141052ae8: or r10, rdx
    r10 = v7405;

    // 0x141052aeb: or r10, r14
    r10 = t81;

    // 0x141052aee: mov rax, r10
    rax = v7437;

    // 0x141052af1: imul rax, r8
    rax = t82;

    // 0x141052af5: sub rcx, rax
    rcx = t83;

    // 0x141052b02: add rdx, rcx
    rdx = t84;

    // 0x141052b05: lea rcx, [rax + r11]
    rcx = t85;

    // 0x141052b09: sub r8, rax
    r8 = t86;

    // 0x141052b10: add rcx, rdx
    rcx = v7468;

    // 0x141052b13: mov rax, r8
    rax = v7470;

    // 0x141052b16: sub rax, rdx
    rax = v7490;

    // 0x141052b1d: add rax, rcx
    rax = v7482;

    // 0x141052b24: mov r14, qword ptr [rbp - 0x10]
    r14 = v6239;

    // 0x141052b2b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6121;

    // 0x141052b32: or eax, r15d
    rax = t87;

    // 0x141052b35: lea r9d, [r14 + r15]
    r9 = t88;

    // 0x141052b39: mov ecx, r9d
    rcx = t88;

    // 0x141052b44: mov edi, r15d
    rdi = t89;

    // 0x141052b47: and edi, esi
    rdi = t90;

    // 0x141052b49: and ecx, esi
    rcx = t91;

    // 0x141052b4e: mov r11, r15
    r11 = v7527;

    // 0x141052b51: shr r11, 0x16
    r11 = t92;

    // 0x141052b55: mov ebx, r11d
    rbx = t93;

    // 0x141052b58: and ebx, esi
    rbx = t94;

    // 0x141052b5a: mov r8, r14
    r8 = v7523;

    // 0x141052b61: lea eax, [r8 + r11]
    rax = t95;

    // 0x141052b65: or r11d, r8d
    r11 = t96;

    // 0x141052b75: seta r13b
    r13 = t97;

    // 0x141052b79: add eax, edx
    rax = t95;

    // 0x141052b7b: mov ecx, eax
    rcx = t95;

    // 0x141052b7d: and ecx, esi
    rcx = t98;

    // 0x141052b82: sub eax, r13d
    rax = t99;

    // 0x141052b85: and esi, eax
    rsi = t100;

    // 0x141052b87: shl rax, 0x16
    rax = t101;

    // 0x141052b8b: or r9, rax
    r9 = v7695;

    // 0x141052b92: shr r15, 0x2c
    r15 = t102;

    // 0x141052b99: or edi, r15d
    rdi = t103;

    // 0x141052bc4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7059;

    // 0x141052bcb: lea rdx, [r8 + rcx + 0x95a35]
    rdx = t104;

    // 0x141052bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141052be5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7504;

    // 0x141052bed: mov r12, rcx
    r12 = v7820;

    // 0x141052bf0: seta al
    rax = t105;

    // 0x141052bf3: add r11d, r13d
    r11 = t106;

    // 0x141052bf6: neg r11d
    r11 = t107;

    // 0x141052c02: sete cl
    rcx = t108;

    // 0x141052c05: and ecx, r13d
    rcx = t109;

    // 0x141052c08: or ecx, eax
    rcx = t110;

    // 0x141052c0a: add ecx, edi
    rcx = t111;

    // 0x141052c0c: add r14d, r15d
    r14 = t112;

    // 0x141052c0f: add r14d, ebx
    r14 = t112;

    // 0x141052c12: sub r14d, ecx
    r14 = t113;

    // 0x141052c1f: and rcx, r9
    rcx = t114;

    // 0x141052c22: shl r14, 0x2c
    r14 = t115;

    // 0x141052c26: or rcx, r14
    rcx = t116;

    // 0x141052c29: mov r11, qword ptr [rbp - 0x20]
    r11 = v6685;

    // 0x141052c2d: mov rax, r11
    rax = v7969;

    // 0x141052c30: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7057;

    // 0x141052c34: or rax, rbx
    rax = v7973;

    // 0x141052c37: or rax, r10
    rax = v7437;

    // 0x141052c3a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6134;

    // 0x141052c41: sub rdx, rcx
    rdx = t117;

    // 0x141052c44: imul rdx, rax
    rdx = t118;

    // 0x141052c48: add rdx, rcx
    rdx = t119;

    // 0x141052c5d: mov r9, qword ptr [rbp - 0x98]
    r9 = v3288;

    // 0x141052c72: mov rcx, r9
    rcx = v8024;

    // 0x141052c80: mov r9, qword ptr [rbp - 0x148]
    r9 = v4880;

    // 0x141052c87: add r9, rcx
    r9 = v8049;

    // 0x141052c8a: add rcx, qword ptr [rbp - 0x158]
    rcx = v3821;

    // 0x141052c91: mov r15, qword ptr [rbp - 0x58]
    r15 = v5695;

    // 0x141052c95: imul r9, r15
    r9 = v8051;

    // 0x141052c99: add rdx, r9
    rdx = v8069;

    // 0x141052ca2: mov r9, rdi
    r9 = v8081;

    // 0x141052ca5: imul r9, qword ptr [rbp - 0x28]
    r9 = t120;

    // 0x141052caa: add rdx, r9
    rdx = t121;

    // 0x141052cad: sub rcx, r9
    rcx = t122;

    // 0x141052cb0: sub rdi, r9
    rdi = t123;

    // 0x141052cb3: mov r14, qword ptr [rbp - 0x48]
    r14 = v5983;

    // 0x141052cb7: imul rcx, r14
    rcx = v8111;

    // 0x141052cbb: add rdx, rcx
    rdx = t124;

    // 0x141052cbe: sub rdi, rcx
    rdi = t125;

    // 0x141052cc1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6634;

    // 0x141052cc5: mov rcx, rsi
    rcx = v8149;

    // 0x141052cc8: or rcx, r11
    rcx = v7969;

    // 0x141052ccb: or rcx, rbx
    rcx = v7973;

    // 0x141052cd2: add rdi, rdx
    rdi = v8133;

    // 0x141052cdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6160;

    // 0x141052ce4: mov rcx, rdx
    rcx = v8190;

    // 0x141052cea: mov cl, bl
    rcx = t126;

    // 0x141052cec: sub rdx, rcx
    rdx = t127;

    // 0x141052cef: imul rdx, rax
    rdx = t128;

    // 0x141052cf3: add rdx, rcx
    rdx = t129;

    // 0x141052d08: mov rax, qword ptr [rbp - 0x120]
    rax = v6199;

    // 0x141052d17: mov r10, qword ptr [rbp - 0x128]
    r10 = v6186;

    // 0x141052d21: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2794;

    // 0x141052d36: mov r13, rdx
    r13 = v8255;

    // 0x141052d39: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3236;

    // 0x141052d3f: or rcx, r11
    rcx = v8270;

    // 0x141052d59: or r11, rcx
    r11 = v8290;

    // 0x141052d6d: or rcx, r11
    rcx = v8322;

    // 0x141052d77: add rcx, rdx
    rcx = v8362;

    // 0x141052d7a: add rax, rdi
    rax = v8231;

    // 0x141052d7d: adc rcx, r9
    rcx = v8243;

    // 0x141052daa: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6212;

    // 0x141052db1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6256;

    // 0x141052db8: sub rdi, rdx
    rdi = v8435;

    // 0x141052dbb: mov rax, qword ptr [rbp - 0xb0]
    rax = v7412;

    // 0x141052dc2: or rax, r15
    rax = t130;

    // 0x141052dc5: imul rax, rdi
    rax = t131;

    // 0x141052dc9: add rdx, rax
    rdx = v8456;

    // 0x141052dcc: mov r10, rax
    r10 = v8456;

    // 0x141052dcf: mov rax, qword ptr [rbp - 0x78]
    rax = v4136;

    // 0x141052dd3: sub rax, rdx
    rax = t132;

    // 0x141052dd6: mov r9, rdx
    r9 = v8460;

    // 0x141052dd9: add rcx, rax
    rcx = t133;

    // 0x141052ddc: imul rcx, r14
    rcx = v8482;

    // 0x141052de0: add r10, rcx
    r10 = t134;

    // 0x141052de3: sub rdi, r10
    rdi = t135;

    // 0x141052de6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6147;

    // 0x141052ded: sub rdx, r9
    rdx = t136;

    // 0x141052df0: lea rax, [r9 + rcx]
    rax = t137;

    // 0x141052df4: sub rdx, rcx
    rdx = t138;

    // 0x141052df7: mov rcx, rdi
    rcx = v8502;

    // 0x141052dfa: mov r10, rsi
    r10 = v8149;

    // 0x141052e01: add rax, rcx
    rax = v8520;

    // 0x141052e04: sub rdx, rcx
    rdx = v8522;

    // 0x141052e07: sub rdi, rcx
    rdi = v8502;

    // 0x141052e0a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6685;

    // 0x141052e12: add rax, rdx
    rax = v8538;

    // 0x141052e15: mov rcx, rdi
    rcx = v8554;

    // 0x141052e18: sub rcx, rdx
    rcx = v8576;

    // 0x141052e1b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7057;

    // 0x141052e23: add rcx, rax
    rcx = v8568;

    // 0x141052e2e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5268;

    // 0x141052e35: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6455;

    // 0x141052e50: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6952;

    // 0x141052e5a: sub rcx, rax
    rcx = v8639;

    // 0x141052e5d: mov rdi, rcx
    rdi = v8647;

    // 0x141052e71: add rdx, rax
    rdx = v8667;

    // 0x141052e85: add rax, rcx
    rax = v8685;

    // 0x141052e90: mov rax, qword ptr [rbp - 0x50]
    rax = v5435;

    // 0x141052eb0: add rax, rcx
    rax = v8728;

    // 0x141052eb3: imul rax, r15
    rax = v8730;

    // 0x141052ec7: imul rdx, qword ptr [rbp - 0x28]
    rdx = t139;

    // 0x141052ecc: sub rcx, rdx
    rcx = t140;

    // 0x141052ed9: add rdi, rcx
    rdi = t141;

    // 0x141052edc: imul rdi, r14
    rdi = v8774;

    // 0x141052ee0: sub rcx, rdi
    rcx = t142;

    // 0x141052eed: add r9, rcx
    r9 = t143;

    // 0x141052ef4: sub rcx, r9
    rcx = v8786;

    // 0x141052f01: add r10, rcx
    r10 = t144;

    // 0x141052f08: sub rcx, r10
    rcx = v8808;

    // 0x141052f15: add r11, rcx
    r11 = t145;

    // 0x141052f1c: add r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x141052f26: add r8, rdx
    r8 = t146;

    // 0x141052f29: add r8, rdi
    r8 = t147;

    // 0x141052f2c: add r8, r9
    r8 = v8876;

    // 0x141052f2f: add r8, r10
    r8 = v8884;

    // 0x141052f32: add r8, r11
    r8 = v8892;

    // 0x141052f3f: add rax, r8
    rax = t148;

    // 0x141052f42: add rax, qword ptr [rbp - 0x10]
    rax = t149;

    // 0x141052f4d: pop rbp
    rbp = v2057;

    // 0x140431e5d: mov rsp, r12
    rsp = v7857;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7356;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7844;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8003;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8171;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8210;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8592;

    // 0x14038d2f8: pop rax
    rax = v8984;

    // 0x14038d313: pop rax
    rax = v9252;

    // 0x14038d3d5: pop rbx
    rbx = v9002;

    // 0x14038d3d6: pop rax
    rax = v9299;

    // 0x1414e58c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v9361;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9677;

    // 0x14038efcd: mov rsp, r12
    rsp = v9644;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;

    // 0x14038f004: mov r12, rsp
    r12 = v9717;

    // 0x14274adb4: mov rcx, qword ptr [r12]
    rcx = v8952;

    // 0x14274adbd: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8964;

    // 0x14274adc2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8972;

    // 0x14274adda: mov r9, qword ptr [r12 + 0xf8]
    r9 = v8988;

    // 0x14274ade2: mov r10, qword ptr [r12 + 0x148]
    r10 = v9374;

    // 0x14274adea: mov r11, qword ptr [r12 + 0x150]
    r11 = v9004;

    // 0x14274adf2: mov rbx, qword ptr [r12 + 0x168]
    rbx = v9008;

    // 0x14274ae3d: xor rsi, rcx
    rsi = t160;

    // 0x14274ae4a: and rdi, rsi
    rdi = t161;

    // 0x14274ae66: shr rsi, 0x2a
    rsi = t162;

    // 0x14049046e: mov rsp, r12
    rsp = v10692;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10845;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8958;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10729;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8972;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8982;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10797;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8986;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10711;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8994;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9374;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9004;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10896;

    // 0x14038d2f8: pop rax
    rax = v10969;

    // 0x14038d313: pop rax
    rax = v11237;

    // 0x14038d3d5: pop rbx
    rbx = v10987;

    // 0x14038d3d6: pop rax
    rax = v11284;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v11346;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11662;

    // 0x14038efcd: mov rsp, r12
    rsp = v11629;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;

    // 0x14038f004: mov r12, rsp
    r12 = v11702;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10957;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v10989;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v10993;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t173;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t174;

    // 0x140063577: xor r9, rdi
    r9 = t175;

    // 0x140394d5d: mov rsp, r12
    rsp = v12677;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12812;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10949;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12766;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12768;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12852;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10971;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10973;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10979;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11359;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12742;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12766;

    // 0x14038d2f8: pop rax
    rax = v12948;

    // 0x14038d313: pop rax
    rax = v13216;

    // 0x14038d3d5: pop rbx
    rbx = v12966;

    // 0x14038d3d6: pop rax
    rax = v13263;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v13325;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13641;

    // 0x14038efcd: mov rsp, r12
    rsp = v13608;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;

    // 0x14038f004: mov r12, rsp
    r12 = v13681;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v12922;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12928;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v12950;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v12952;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v12958;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v13338;

    // 0x1417c3243: xor rdi, rdx
    rdi = t181;

    // 0x1417c3275: pop rbp
    rbp = v12958;

    // 0x14044baf9: mov rsp, r12
    rsp = v14651;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14852;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12922;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12928;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14684;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14813;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v12950;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12952;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14682;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13338;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0xc8a5c81c6d2690ff19d7708c6bcfcb99;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14996;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14940;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14940;

    // 0x1401b0898: imul rdx, rax
    rdx = t182;

    // 0x1401b089c: mov rbx, rdx
    rbx = v15070;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t183;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v15070;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t184;

    // 0x1401b08aa: shr rbx, cl
    rbx = t185;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t186;

    // 0x1401b08b0: imul rbx, rax
    rbx = t187;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t188;

    // 0x1401b08c1: imul rax, rbx
    rax = t189;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t190;

    // 0x1401b08d2: xor rcx, rax
    rcx = t191;

    // 0x1401b08df: imul rax, rbx
    rax = t192;

    // 0x1401b08ed: xor r8, rax
    r8 = t193;

    // 0x1401b08fa: imul rax, rbx
    rax = t194;

    // 0x1401b0905: sub r9, rax
    r9 = t195;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403deae8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414a170b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414a171c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141051c4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141051c80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x81825bdb6aa47e9c;

    // 0x141051cb3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x141051cdb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x141051ce5: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2941;

    // 0x141051cf6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2962;

    // 0x141051cfe: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2980;

    // 0x141051d02: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141051d36: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x141051d44: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3066;

    // 0x141051d53: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t280;
    *(uint8_t*)0x7fff001fedce = t281;
    *(uint8_t*)0x7fff001fedcd = t282;
    *(uint8_t*)0x7fff001fedcc = t283;
    *(uint8_t*)0x7fff001fedcb = t284;
    *(uint8_t*)0x7fff001fedca = t285;
    *(uint8_t*)0x7fff001fedc9 = t286;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x141051d61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1434fa0a42c38007;

    // 0x141051d74: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1434fa0a42c38008;

    // 0x141051d7a: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x141051d84: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3150;

    // 0x141051db5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3202;

    // 0x141051dc5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xde244d4d2c302b1a;

    // 0x141051dce: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3236;

    // 0x141051dfd: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3288;

    // 0x141051e09: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141051e4d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x141051e8f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051ed4: cmp r11, rbx
    *(bytes<0>*)<sym> = v3363;

    // 0x141051edb: cmp r8, rbx
    *(bytes<0>*)<sym> = v3409;

    // 0x141051f01: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x72c34f59;

    // 0x141051f1f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x32136e45;

    // 0x141051f2b: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051f38: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051f96: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3882;

    // 0x141051fa4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3903;

    // 0x141051fbc: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t287;
    *(uint8_t*)0x7fff001fed8e = t288;
    *(uint8_t*)0x7fff001fed8d = t289;
    *(uint8_t*)0x7fff001fed8c = t290;
    *(uint8_t*)0x7fff001fed8b = t291;
    *(uint8_t*)0x7fff001fed8a = t292;
    *(uint8_t*)0x7fff001fed89 = t293;
    *(uint64_t*)0x7fff001fed88 = v3924;

    // 0x141051fca: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3947;

    // 0x141051ff8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t294;
    *(uint8_t*)0x7fff001fed6e = t295;
    *(uint8_t*)0x7fff001fed6d = t296;
    *(uint8_t*)0x7fff001fed6c = t297;
    *(uint8_t*)0x7fff001fed6b = t298;
    *(uint8_t*)0x7fff001fed6a = t299;
    *(uint8_t*)0x7fff001fed69 = t300;
    *(uint64_t*)0x7fff001fed68 = v4001;

    // 0x141052080: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4136;

    // 0x141052094: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4171;

    // 0x1410520d6: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4245;

    // 0x1410520e3: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v3821;

    // 0x1410520f4: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v4301;

    // 0x141052108: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0xc4a57b5d;

    // 0x14105210e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4344;

    // 0x141052115: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4362;

    // 0x14105215a: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052163: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14105218d: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052195: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410521e7: cmp qword ptr [rbp - 0x50], r8
    *(bytes<0>*)<sym> = v4245;

    // 0x1410521f3: cmp r8, r9
    *(bytes<0>*)<sym> = v4697;

    // 0x14105220c: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14105221a: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052242: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4880;

    // 0x1410522b4: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5009;

    // 0x141052399: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v5268;

    // 0x1410523f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1abe104a6dfaafa7;

    // 0x14105242c: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5435;

    // 0x1410524af: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t301;
    *(uint8_t*)0x7fff001fed4e = t302;
    *(uint8_t*)0x7fff001fed4d = t303;
    *(uint8_t*)0x7fff001fed4c = t304;
    *(uint8_t*)0x7fff001fed4b = t305;
    *(uint8_t*)0x7fff001fed4a = t306;
    *(uint8_t*)0x7fff001fed49 = t307;
    *(uint64_t*)0x7fff001fed48 = v5397;

    // 0x141052505: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5695;

    // 0x14105254c: and ebx, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x14105254f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t309;
    *(uint8_t*)0x7fff001fee0e = t310;
    *(uint8_t*)0x7fff001fee0d = t311;
    *(uint8_t*)0x7fff001fee0c = t312;
    *(uint8_t*)0x7fff001fee0b = t313;
    *(uint8_t*)0x7fff001fee0a = t314;
    *(uint8_t*)0x7fff001fee09 = t315;
    *(uint64_t*)0x7fff001fee08 = v5786;

    // 0x1410525e8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5983;

    // 0x141052600: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3a6ac19fb2526be5;

    // 0x141052640: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x570824b81c290d5f;

    // 0x14105264d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6093;

    // 0x141052659: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t316;
    *(uint8_t*)0x7fff001fee1e = t317;
    *(uint8_t*)0x7fff001fee1d = t318;
    *(uint8_t*)0x7fff001fee1c = t319;
    *(uint8_t*)0x7fff001fee1b = t320;
    *(uint8_t*)0x7fff001fee1a = t321;
    *(uint8_t*)0x7fff001fee19 = t322;
    *(uint64_t*)0x7fff001fee18 = v6108;

    // 0x141052664: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t323;
    *(uint8_t*)0x7fff001fed3e = t324;
    *(uint8_t*)0x7fff001fed3d = t325;
    *(uint8_t*)0x7fff001fed3c = t326;
    *(uint8_t*)0x7fff001fed3b = t327;
    *(uint8_t*)0x7fff001fed3a = t328;
    *(uint8_t*)0x7fff001fed39 = t329;
    *(uint64_t*)0x7fff001fed38 = v6121;

    // 0x141052672: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v6134;

    // 0x141052680: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t337;
    *(uint8_t*)0x7fff001fecf6 = t338;
    *(uint8_t*)0x7fff001fecf5 = t339;
    *(uint8_t*)0x7fff001fecf4 = t340;
    *(uint8_t*)0x7fff001fecf3 = t341;
    *(uint8_t*)0x7fff001fecf2 = t342;
    *(uint8_t*)0x7fff001fecf1 = t343;
    *(uint64_t*)0x7fff001fecf0 = v6147;

    // 0x14105268e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t344;
    *(uint8_t*)0x7fff001fed26 = t345;
    *(uint8_t*)0x7fff001fed25 = t346;
    *(uint8_t*)0x7fff001fed24 = t347;
    *(uint8_t*)0x7fff001fed23 = t348;
    *(uint8_t*)0x7fff001fed22 = t349;
    *(uint8_t*)0x7fff001fed21 = t350;
    *(uint64_t*)0x7fff001fed20 = v6160;

    // 0x14105269c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t351;
    *(uint8_t*)0x7fff001fed46 = t352;
    *(uint8_t*)0x7fff001fed45 = t353;
    *(uint8_t*)0x7fff001fed44 = t354;
    *(uint8_t*)0x7fff001fed43 = t355;
    *(uint8_t*)0x7fff001fed42 = t356;
    *(uint8_t*)0x7fff001fed41 = t357;
    *(uint64_t*)0x7fff001fed40 = v6173;

    // 0x1410526aa: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v6186;

    // 0x1410526b8: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v6199;

    // 0x1410526c6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t358;
    *(uint8_t*)0x7fff001fecfe = t359;
    *(uint8_t*)0x7fff001fecfd = t360;
    *(uint8_t*)0x7fff001fecfc = t361;
    *(uint8_t*)0x7fff001fecfb = t362;
    *(uint8_t*)0x7fff001fecfa = t363;
    *(uint8_t*)0x7fff001fecf9 = t364;
    *(uint64_t*)0x7fff001fecf8 = v6212;

    // 0x1410526f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6239;

    // 0x141052709: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v6256;

    // 0x141052725: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v5030;

    // 0x141052756: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x1403375c7 = 0x19;
    *(uint8_t*)0x1403375c6 = 0x9;
    *(uint8_t*)0x1403375c5 = 0xb7;
    *(uint8_t*)0x1403375c4 = 0x22;
    *(uint8_t*)0x1403375c3 = 0xf2;
    *(uint8_t*)0x1403375c2 = 0xc3;
    *(uint8_t*)0x1403375c1 = 0x4f;
    *(uint64_t*)0x1403375c0 = v6330;

    // 0x14105276e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc642ece38f2566f8;

    // 0x1410527c2: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0xf = 0xc8;
    *(uint8_t*)0xe = 0xa5;
    *(uint8_t*)0xd = 0xc8;
    *(uint8_t*)0xc = 0x1c;
    *(uint8_t*)0xb = 0x6d;
    *(uint8_t*)0xa = 0x26;
    *(uint8_t*)0x9 = 0x90;
    *(uint8_t*)0x8 = 0xff;
    *(uint8_t*)0x7 = 0x19;
    *(uint8_t*)0x6 = 0xd7;
    *(uint8_t*)0x5 = 0x70;
    *(uint8_t*)0x4 = 0x8c;
    *(uint8_t*)0x3 = 0x6b;
    *(uint8_t*)0x2 = 0xcf;
    *(uint8_t*)0x1 = 0xcb;
    *(uint128_t*)0x0 = 0xc8a5c81c6d2690ff19d7708c6bcfcb99;

    // 0x1410527d1: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6455;

    // 0x1410527e1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t365;
    *(uint8_t*)0x7fff001fed5e = t366;
    *(uint8_t*)0x7fff001fed5d = t367;
    *(uint8_t*)0x7fff001fed5c = t368;
    *(uint8_t*)0x7fff001fed5b = t369;
    *(uint8_t*)0x7fff001fed5a = t370;
    *(uint8_t*)0x7fff001fed59 = t371;
    *(uint64_t*)0x7fff001fed58 = v6000;

    // 0x141052868: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6634;

    // 0x14105288d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6685;

    // 0x1410528a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x790eb61aef2f2f49;

    // 0x1410528e6: mov dword ptr [rcx + r13], r10d
    *(uint8_t*)0x13 = 0xc4;
    *(uint8_t*)0x12 = 0xa5;
    *(uint8_t*)0x11 = 0x7b;
    *(uint8_t*)0x10 = 0x5d;
    *(uint32_t*)0x10 = 0xc4a57b5d;

    // 0x1410528fe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3aef20a4762497c3;

    // 0x141052946: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v6856;

    // 0x14105295e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd6c1b3e14d561ace;

    // 0x141052996: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v6952;

    // 0x1410529dc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t372;
    *(uint8_t*)0x7fff001fed8e = t373;
    *(uint8_t*)0x7fff001fed8d = t374;
    *(uint8_t*)0x7fff001fed8c = t375;
    *(uint8_t*)0x7fff001fed8b = t376;
    *(uint8_t*)0x7fff001fed8a = t377;
    *(uint8_t*)0x7fff001fed89 = t378;
    *(uint64_t*)0x7fff001fed88 = v7059;

    // 0x141052aa5: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7057;

    // 0x141052ae1: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t379;
    *(uint8_t*)0x7fff001fed86 = t380;
    *(uint8_t*)0x7fff001fed85 = t381;
    *(uint8_t*)0x7fff001fed84 = t382;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v7412;

    // 0x141052b20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v7504;

    // 0x141052b32: or eax, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x141052b35: lea r9d, [r14 + r15]
    *(bytes<0>*)<sym> = t390;

    // 0x141052b44: mov edi, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x141052b47: and edi, esi
    *(bytes<0>*)<sym> = t391;

    // 0x141052b49: and ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x141052b55: mov ebx, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x141052b58: and ebx, esi
    *(bytes<0>*)<sym> = t394;

    // 0x141052b61: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t393;

    // 0x141052b65: or r11d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x141052b6a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052b72: cmp r9d, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x141052b7d: and ecx, esi
    *(bytes<0>*)<sym> = t396;

    // 0x141052b82: sub eax, r13d
    *(bytes<0>*)<sym> = t397;

    // 0x141052b85: and esi, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141052b99: or edi, r15d
    *(bytes<0>*)<sym> = t399;

    // 0x141052b9e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052ba8: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052bb8: cmp esi, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x141052bd3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v7807;

    // 0x141052bde: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v7807;

    // 0x141052be1: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v7356;

    // 0x141052be9: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
    *(uint64_t*)0x7fff001fee70 = v7844;

    // 0x141052bf3: add r11d, r13d
    *(bytes<0>*)<sym> = t422;

    // 0x141052bf6: neg r11d
    *(bytes<0>*)<sym> = t423;

    // 0x141052bfb: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t424;

    // 0x141052c05: and ecx, r13d
    *(bytes<0>*)<sym> = t425;

    // 0x141052c08: or ecx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x141052c0a: add ecx, edi
    *(bytes<0>*)<sym> = t427;

    // 0x141052c0c: add r14d, r15d
    *(bytes<0>*)<sym> = t399;

    // 0x141052c12: sub r14d, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x141052c4b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v8003;

    // 0x141052cd5: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t436;
    *(uint8_t*)0x7fff001fef36 = t437;
    *(uint8_t*)0x7fff001fef35 = t438;
    *(uint8_t*)0x7fff001fef34 = t439;
    *(uint8_t*)0x7fff001fef33 = t440;
    *(uint8_t*)0x7fff001fef32 = t441;
    *(uint8_t*)0x7fff001fef31 = t442;
    *(uint64_t*)0x7fff001fef30 = v8171;

    // 0x141052cf6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v8210;

    // 0x141052d80: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v8386;

    // 0x141052d88: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8378;

    // 0x141052e26: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v8592;

    // 0x141052e88: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8697;

    // 0x140431e6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140431e71;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t457;
    *(uint8_t*)0x7fff001fee3e = t458;
    *(uint8_t*)0x7fff001fee3d = t459;
    *(uint8_t*)0x7fff001fee3c = t460;
    *(uint8_t*)0x7fff001fee3b = t461;
    *(uint8_t*)0x7fff001fee3a = t462;
    *(uint8_t*)0x7fff001fee39 = t463;
    *(uint64_t*)0x7fff001fee38 = v8952;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t464;
    *(uint8_t*)0x7fff001fee66 = t465;
    *(uint8_t*)0x7fff001fee65 = t466;
    *(uint8_t*)0x7fff001fee64 = t467;
    *(uint8_t*)0x7fff001fee63 = t468;
    *(uint8_t*)0x7fff001fee62 = t469;
    *(uint8_t*)0x7fff001fee61 = t470;
    *(uint64_t*)0x7fff001fee60 = v8958;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8962;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t471;
    *(uint8_t*)0x7fff001fee86 = t472;
    *(uint8_t*)0x7fff001fee85 = t473;
    *(uint8_t*)0x7fff001fee84 = t474;
    *(uint8_t*)0x7fff001fee83 = t475;
    *(uint8_t*)0x7fff001fee82 = t476;
    *(uint8_t*)0x7fff001fee81 = t477;
    *(uint64_t*)0x7fff001fee80 = v8964;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t478;
    *(uint8_t*)0x7fff001feebe = t479;
    *(uint8_t*)0x7fff001feebd = t480;
    *(uint8_t*)0x7fff001feebc = t481;
    *(uint8_t*)0x7fff001feebb = t482;
    *(uint8_t*)0x7fff001feeba = t483;
    *(uint8_t*)0x7fff001feeb9 = t484;
    *(uint64_t*)0x7fff001feeb8 = v8972;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v8984;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9238;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t492;
    *(uint8_t*)0x7fff001fee2e = t493;
    *(uint8_t*)0x7fff001fee2d = t494;
    *(uint8_t*)0x7fff001fee2c = t495;
    *(uint8_t*)0x7fff001fee2b = t496;
    *(uint8_t*)0x7fff001fee2a = t497;
    *(uint8_t*)0x7fff001fee29 = t498;
    *(uint64_t*)0x7fff001fee28 = v9252;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9286;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v9299;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t506;
    *(uint8_t*)0x7fff001fee1e = t507;
    *(uint8_t*)0x7fff001fee1d = t508;
    *(uint8_t*)0x7fff001fee1c = t509;
    *(uint8_t*)0x7fff001fee1b = t510;
    *(uint8_t*)0x7fff001fee1a = t511;
    *(uint8_t*)0x7fff001fee19 = t512;
    *(uint64_t*)0x7fff001fee18 = v9002;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9361;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t513;
    *(uint8_t*)0x7fff001fef1e = t514;
    *(uint8_t*)0x7fff001fef1d = t515;
    *(uint8_t*)0x7fff001fef1c = t516;
    *(uint8_t*)0x7fff001fef1b = t517;
    *(uint8_t*)0x7fff001fef1a = t518;
    *(uint8_t*)0x7fff001fef19 = t519;
    *(uint64_t*)0x7fff001fef18 = v8982;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t520;
    *(uint8_t*)0x7fff001fef26 = t521;
    *(uint8_t*)0x7fff001fef25 = t522;
    *(uint8_t*)0x7fff001fef24 = t523;
    *(uint8_t*)0x7fff001fef23 = t524;
    *(uint8_t*)0x7fff001fef22 = t525;
    *(uint8_t*)0x7fff001fef21 = t526;
    *(uint64_t*)0x7fff001fef20 = v9377;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t527;
    *(uint8_t*)0x7fff001fef2e = t528;
    *(uint8_t*)0x7fff001fef2d = t529;
    *(uint8_t*)0x7fff001fef2c = t530;
    *(uint8_t*)0x7fff001fef2b = t531;
    *(uint8_t*)0x7fff001fef2a = t532;
    *(uint8_t*)0x7fff001fef29 = t533;
    *(uint64_t*)0x7fff001fef28 = v8986;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t534;
    *(uint8_t*)0x7fff001fef36 = t535;
    *(uint8_t*)0x7fff001fef35 = t536;
    *(uint8_t*)0x7fff001fef34 = t537;
    *(uint8_t*)0x7fff001fef33 = t538;
    *(uint8_t*)0x7fff001fef32 = t539;
    *(uint8_t*)0x7fff001fef31 = t540;
    *(uint64_t*)0x7fff001fef30 = v8988;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8990;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t541;
    *(uint8_t*)0x7fff001fef56 = t542;
    *(uint8_t*)0x7fff001fef55 = t543;
    *(uint8_t*)0x7fff001fef54 = t544;
    *(uint8_t*)0x7fff001fef53 = t545;
    *(uint8_t*)0x7fff001fef52 = t546;
    *(uint8_t*)0x7fff001fef51 = t547;
    *(uint64_t*)0x7fff001fef50 = v8994;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8996;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t548;
    *(uint8_t*)0x7fff001fef86 = t549;
    *(uint8_t*)0x7fff001fef85 = t550;
    *(uint8_t*)0x7fff001fef84 = t551;
    *(uint8_t*)0x7fff001fef83 = t552;
    *(uint8_t*)0x7fff001fef82 = t553;
    *(uint8_t*)0x7fff001fef81 = t554;
    *(uint64_t*)0x7fff001fef80 = v9374;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t555;
    *(uint8_t*)0x7fff001fef8e = t556;
    *(uint8_t*)0x7fff001fef8d = t557;
    *(uint8_t*)0x7fff001fef8c = t558;
    *(uint8_t*)0x7fff001fef8b = t559;
    *(uint8_t*)0x7fff001fef8a = t560;
    *(uint8_t*)0x7fff001fef89 = t561;
    *(uint64_t*)0x7fff001fef88 = v9004;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0xc8;
    *(uint8_t*)0x7fff001fef9e = 0xa5;
    *(uint8_t*)0x7fff001fef9d = 0xc8;
    *(uint8_t*)0x7fff001fef9c = 0x1c;
    *(uint8_t*)0x7fff001fef9b = 0x6d;
    *(uint8_t*)0x7fff001fef9a = 0x26;
    *(uint8_t*)0x7fff001fef99 = 0x90;
    *(uint128_t*)0x7fff001fef90 = 0xc8a5c81c6d2690ff19d7708c6bcfcb99;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t562;
    *(uint8_t*)0x7fff001fefa6 = t563;
    *(uint8_t*)0x7fff001fefa5 = t564;
    *(uint8_t*)0x7fff001fefa4 = t565;
    *(uint8_t*)0x7fff001fefa3 = t566;
    *(uint8_t*)0x7fff001fefa2 = t567;
    *(uint8_t*)0x7fff001fefa1 = t568;
    *(uint64_t*)0x7fff001fefa0 = v9008;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1414e58e3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9677;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9699;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t569;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9065;
    *(uint8_t*)0x7fff001fed9e = v9066;
    *(uint8_t*)0x7fff001fed9d = v9067;
    *(uint8_t*)0x7fff001fed9c = v9068;
    *(uint8_t*)0x7fff001fed9b = v9069;
    *(uint8_t*)0x7fff001fed9a = v9070;
    *(uint8_t*)0x7fff001fed99 = v9071;
    *(uint8_t*)0x7fff001fed97 = v9046;
    *(uint8_t*)0x7fff001fed96 = v9047;
    *(uint8_t*)0x7fff001fed95 = v9048;
    *(uint8_t*)0x7fff001fed94 = v9049;
    *(uint8_t*)0x7fff001fed93 = v9050;
    *(uint8_t*)0x7fff001fed92 = v9051;
    *(uint8_t*)0x7fff001fed91 = v9052;
    *(uint128_t*)0x7fff001fed90 = v9732;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t570;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v9095;
    *(uint8_t*)0x7fff001fedbe = v9096;
    *(uint8_t*)0x7fff001fedbd = v9097;
    *(uint8_t*)0x7fff001fedbc = v9098;
    *(uint8_t*)0x7fff001fedbb = v9099;
    *(uint8_t*)0x7fff001fedba = v9100;
    *(uint8_t*)0x7fff001fedb9 = v9101;
    *(uint8_t*)0x7fff001fedb7 = v9076;
    *(uint8_t*)0x7fff001fedb6 = v9077;
    *(uint8_t*)0x7fff001fedb5 = v9078;
    *(uint8_t*)0x7fff001fedb4 = v9079;
    *(uint8_t*)0x7fff001fedb3 = v9080;
    *(uint8_t*)0x7fff001fedb2 = v9081;
    *(uint8_t*)0x7fff001fedb1 = v9082;
    *(uint128_t*)0x7fff001fedb0 = v9809;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t571;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9136;
    *(uint8_t*)0x7fff001fedde = v9137;
    *(uint8_t*)0x7fff001feddd = v9138;
    *(uint8_t*)0x7fff001feddc = v9139;
    *(uint8_t*)0x7fff001feddb = v9140;
    *(uint8_t*)0x7fff001fedda = v9141;
    *(uint8_t*)0x7fff001fedd9 = v9142;
    *(uint8_t*)0x7fff001fedd7 = v9125;
    *(uint8_t*)0x7fff001fedd6 = v9126;
    *(uint8_t*)0x7fff001fedd5 = v9127;
    *(uint8_t*)0x7fff001fedd4 = v9128;
    *(uint8_t*)0x7fff001fedd3 = v9129;
    *(uint8_t*)0x7fff001fedd2 = v9130;
    *(uint8_t*)0x7fff001fedd1 = v9131;
    *(uint128_t*)0x7fff001fedd0 = v9886;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t572;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9242;
    *(uint8_t*)0x7fff001fee1e = v9243;
    *(uint8_t*)0x7fff001fee1d = v9244;
    *(uint8_t*)0x7fff001fee1c = v9245;
    *(uint8_t*)0x7fff001fee1b = v9246;
    *(uint8_t*)0x7fff001fee1a = v9247;
    *(uint8_t*)0x7fff001fee19 = v9248;
    *(uint8_t*)0x7fff001fee17 = v9204;
    *(uint8_t*)0x7fff001fee16 = v9205;
    *(uint8_t*)0x7fff001fee15 = v9206;
    *(uint8_t*)0x7fff001fee14 = v9207;
    *(uint8_t*)0x7fff001fee13 = v9208;
    *(uint8_t*)0x7fff001fee12 = v9209;
    *(uint8_t*)0x7fff001fee11 = v9210;
    *(uint128_t*)0x7fff001fee10 = v10039;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t573;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v9432;
    *(uint8_t*)0x7fff001fee7e = v9433;
    *(uint8_t*)0x7fff001fee7d = v9434;
    *(uint8_t*)0x7fff001fee7c = v9435;
    *(uint8_t*)0x7fff001fee7b = v9436;
    *(uint8_t*)0x7fff001fee7a = v9437;
    *(uint8_t*)0x7fff001fee79 = v9438;
    *(uint8_t*)0x7fff001fee77 = v9421;
    *(uint8_t*)0x7fff001fee76 = v9422;
    *(uint8_t*)0x7fff001fee75 = v9423;
    *(uint8_t*)0x7fff001fee74 = v9424;
    *(uint8_t*)0x7fff001fee73 = v9425;
    *(uint8_t*)0x7fff001fee72 = v9426;
    *(uint8_t*)0x7fff001fee71 = v9427;
    *(uint128_t*)0x7fff001fee70 = v10268;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t574;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9454;
    *(uint8_t*)0x7fff001fee8e = v9455;
    *(uint8_t*)0x7fff001fee8d = v9456;
    *(uint8_t*)0x7fff001fee8c = v9457;
    *(uint8_t*)0x7fff001fee8b = v9458;
    *(uint8_t*)0x7fff001fee8a = v9459;
    *(uint8_t*)0x7fff001fee89 = v9460;
    *(uint8_t*)0x7fff001fee87 = v9443;
    *(uint8_t*)0x7fff001fee86 = v9444;
    *(uint8_t*)0x7fff001fee85 = v9445;
    *(uint8_t*)0x7fff001fee84 = v9446;
    *(uint8_t*)0x7fff001fee83 = v9447;
    *(uint8_t*)0x7fff001fee82 = v9448;
    *(uint8_t*)0x7fff001fee81 = v9449;
    *(uint128_t*)0x7fff001fee80 = v10307;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t575;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9495;
    *(uint8_t*)0x7fff001feeae = v9496;
    *(uint8_t*)0x7fff001feead = v9497;
    *(uint8_t*)0x7fff001feeac = v9498;
    *(uint8_t*)0x7fff001feeab = v9499;
    *(uint8_t*)0x7fff001feeaa = v9500;
    *(uint8_t*)0x7fff001feea9 = v9501;
    *(uint8_t*)0x7fff001feea7 = v9476;
    *(uint8_t*)0x7fff001feea6 = v9477;
    *(uint8_t*)0x7fff001feea5 = v9478;
    *(uint8_t*)0x7fff001feea4 = v9479;
    *(uint8_t*)0x7fff001feea3 = v9480;
    *(uint8_t*)0x7fff001feea2 = v9481;
    *(uint8_t*)0x7fff001feea1 = v9482;
    *(uint128_t*)0x7fff001feea0 = v10384;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t576;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9555;
    *(uint8_t*)0x7fff001feede = v9556;
    *(uint8_t*)0x7fff001feedd = v9557;
    *(uint8_t*)0x7fff001feedc = v9558;
    *(uint8_t*)0x7fff001feedb = v9559;
    *(uint8_t*)0x7fff001feeda = v9560;
    *(uint8_t*)0x7fff001feed9 = v9561;
    *(uint8_t*)0x7fff001feed7 = v9536;
    *(uint8_t*)0x7fff001feed6 = v9537;
    *(uint8_t*)0x7fff001feed5 = v9538;
    *(uint8_t*)0x7fff001feed4 = v9539;
    *(uint8_t*)0x7fff001feed3 = v9540;
    *(uint8_t*)0x7fff001feed2 = v9541;
    *(uint8_t*)0x7fff001feed1 = v9542;
    *(uint128_t*)0x7fff001feed0 = v10499;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t577;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9585;
    *(uint8_t*)0x7fff001feeee = v9586;
    *(uint8_t*)0x7fff001feeed = v9587;
    *(uint8_t*)0x7fff001feeec = v9588;
    *(uint8_t*)0x7fff001feeeb = v9589;
    *(uint8_t*)0x7fff001feeea = v9590;
    *(uint8_t*)0x7fff001feee9 = v9591;
    *(uint8_t*)0x7fff001feee7 = v9566;
    *(uint8_t*)0x7fff001feee6 = v9567;
    *(uint8_t*)0x7fff001feee5 = v9568;
    *(uint8_t*)0x7fff001feee4 = v9569;
    *(uint8_t*)0x7fff001feee3 = v9570;
    *(uint8_t*)0x7fff001feee2 = v9571;
    *(uint8_t*)0x7fff001feee1 = v9572;
    *(uint128_t*)0x7fff001feee0 = v10538;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t578;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v9596;
    *(uint8_t*)0x7fff001feefe = v9597;
    *(uint8_t*)0x7fff001feefd = v9598;
    *(uint8_t*)0x7fff001feefc = v9599;
    *(uint8_t*)0x7fff001feefb = v9600;
    *(uint8_t*)0x7fff001feefa = v9601;
    *(uint8_t*)0x7fff001feef9 = v9602;
    *(uint8_t*)0x7fff001feef7 = v9577;
    *(uint8_t*)0x7fff001feef6 = v9578;
    *(uint8_t*)0x7fff001feef5 = v9579;
    *(uint8_t*)0x7fff001feef4 = v9580;
    *(uint8_t*)0x7fff001feef3 = v9581;
    *(uint8_t*)0x7fff001feef2 = v9582;
    *(uint8_t*)0x7fff001feef1 = v9583;
    *(uint128_t*)0x7fff001feef0 = v10577;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274adfa: mov qword ptr [r8 - 8], r9
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v10723;

    // 0x14274adfe: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v10715;

    // 0x14274ae02: mov qword ptr [r8 - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10713;

    // 0x14274ae06: mov qword ptr [r8 - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v10717;

    // 0x14274ae0a: mov qword ptr [r8 - 0x28], r11
    *(uint8_t*)0x7fff001fefd7 = t600;
    *(uint8_t*)0x7fff001fefd6 = t601;
    *(uint8_t*)0x7fff001fefd5 = t602;
    *(uint8_t*)0x7fff001fefd4 = t603;
    *(uint8_t*)0x7fff001fefd3 = t604;
    *(uint8_t*)0x7fff001fefd2 = t605;
    *(uint8_t*)0x7fff001fefd1 = t606;
    *(uint64_t*)0x7fff001fefd0 = v10727;

    // 0x14274ae0e: mov qword ptr [r8 - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t607;
    *(uint8_t*)0x7fff001fefce = t608;
    *(uint8_t*)0x7fff001fefcd = t609;
    *(uint8_t*)0x7fff001fefcc = t610;
    *(uint8_t*)0x7fff001fefcb = t611;
    *(uint8_t*)0x7fff001fefca = t612;
    *(uint8_t*)0x7fff001fefc9 = t613;
    *(uint64_t*)0x7fff001fefc8 = v10725;

    // 0x14274ae16: mov qword ptr [r8 - 0x68], 0xeacd96e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0xe;
    *(uint8_t*)0x7fff001fef92 = 0xac;
    *(uint8_t*)0x7fff001fef91 = 0xd9;
    *(uint64_t*)0x7fff001fef90 = 0xeacd96e;

    // 0x14274ae1e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v10797;

    // 0x14274ae2c: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x21;
    *(uint64_t*)0x7fff001fef58 = v10821;

    // 0x14274ae4d: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed97 = t614;
    *(uint8_t*)0x7fff001fed96 = t615;
    *(uint8_t*)0x7fff001fed95 = t616;
    *(uint8_t*)0x7fff001fed94 = t617;
    *(uint8_t*)0x7fff001fed93 = t618;
    *(uint8_t*)0x7fff001fed92 = t619;
    *(uint8_t*)0x7fff001fed91 = t620;
    *(uint64_t*)0x7fff001fed90 = v10845;

    // 0x14274ae51: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001feddf = t621;
    *(uint8_t*)0x7fff001fedde = t622;
    *(uint8_t*)0x7fff001feddd = t623;
    *(uint8_t*)0x7fff001feddc = t624;
    *(uint8_t*)0x7fff001feddb = t625;
    *(uint8_t*)0x7fff001fedda = t626;
    *(uint8_t*)0x7fff001fedd9 = t627;
    *(uint64_t*)0x7fff001fedd8 = v10729;

    // 0x14274ae56: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v10797;

    // 0x14274ae5e: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee8f = t628;
    *(uint8_t*)0x7fff001fee8e = t629;
    *(uint8_t*)0x7fff001fee8d = t630;
    *(uint8_t*)0x7fff001fee8c = t631;
    *(uint8_t*)0x7fff001fee8b = t632;
    *(uint8_t*)0x7fff001fee8a = t633;
    *(uint8_t*)0x7fff001fee89 = t634;
    *(uint64_t*)0x7fff001fee88 = v10711;

    // 0x14274ae6a: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feeff = t635;
    *(uint8_t*)0x7fff001feefe = t636;
    *(uint8_t*)0x7fff001feefd = t637;
    *(uint8_t*)0x7fff001feefc = t638;
    *(uint8_t*)0x7fff001feefb = t639;
    *(uint8_t*)0x7fff001feefa = t640;
    *(uint8_t*)0x7fff001feef9 = t641;
    *(uint64_t*)0x7fff001feef8 = v10896;

    // 0x14049047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = 0x140490482;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed8f = t642;
    *(uint8_t*)0x7fff001fed8e = t643;
    *(uint8_t*)0x7fff001fed8d = t644;
    *(uint8_t*)0x7fff001fed8c = t645;
    *(uint8_t*)0x7fff001fed8b = t646;
    *(uint8_t*)0x7fff001fed8a = t647;
    *(uint8_t*)0x7fff001fed89 = t648;
    *(uint64_t*)0x7fff001fed88 = v10937;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedb7 = t649;
    *(uint8_t*)0x7fff001fedb6 = t650;
    *(uint8_t*)0x7fff001fedb5 = t651;
    *(uint8_t*)0x7fff001fedb4 = t652;
    *(uint8_t*)0x7fff001fedb3 = t653;
    *(uint8_t*)0x7fff001fedb2 = t654;
    *(uint8_t*)0x7fff001fedb1 = t655;
    *(uint64_t*)0x7fff001fedb0 = v10943;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v10947;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fedd7 = t656;
    *(uint8_t*)0x7fff001fedd6 = t657;
    *(uint8_t*)0x7fff001fedd5 = t658;
    *(uint8_t*)0x7fff001fedd4 = t659;
    *(uint8_t*)0x7fff001fedd3 = t660;
    *(uint8_t*)0x7fff001fedd2 = t661;
    *(uint8_t*)0x7fff001fedd1 = t662;
    *(uint64_t*)0x7fff001fedd0 = v10949;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t663;
    *(uint8_t*)0x7fff001fee0e = t664;
    *(uint8_t*)0x7fff001fee0d = t665;
    *(uint8_t*)0x7fff001fee0c = t666;
    *(uint8_t*)0x7fff001fee0b = t667;
    *(uint8_t*)0x7fff001fee0a = t668;
    *(uint8_t*)0x7fff001fee09 = t669;
    *(uint64_t*)0x7fff001fee08 = v10957;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v10969;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v11223;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v11237;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v11271;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v11284;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t670;
    *(uint8_t*)0x7fff001fed6e = t671;
    *(uint8_t*)0x7fff001fed6d = t672;
    *(uint8_t*)0x7fff001fed6c = t673;
    *(uint8_t*)0x7fff001fed6b = t674;
    *(uint8_t*)0x7fff001fed6a = t675;
    *(uint8_t*)0x7fff001fed69 = t676;
    *(uint64_t*)0x7fff001fed68 = v10987;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v11346;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t677;
    *(uint8_t*)0x7fff001fee6e = t678;
    *(uint8_t*)0x7fff001fee6d = t679;
    *(uint8_t*)0x7fff001fee6c = t680;
    *(uint8_t*)0x7fff001fee6b = t681;
    *(uint8_t*)0x7fff001fee6a = t682;
    *(uint8_t*)0x7fff001fee69 = t683;
    *(uint64_t*)0x7fff001fee68 = v10967;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v11362;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee7f = t684;
    *(uint8_t*)0x7fff001fee7e = t685;
    *(uint8_t*)0x7fff001fee7d = t686;
    *(uint8_t*)0x7fff001fee7c = t687;
    *(uint8_t*)0x7fff001fee7b = t688;
    *(uint8_t*)0x7fff001fee7a = t689;
    *(uint8_t*)0x7fff001fee79 = t690;
    *(uint64_t*)0x7fff001fee78 = v10971;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee87 = t691;
    *(uint8_t*)0x7fff001fee86 = t692;
    *(uint8_t*)0x7fff001fee85 = t693;
    *(uint8_t*)0x7fff001fee84 = t694;
    *(uint8_t*)0x7fff001fee83 = t695;
    *(uint8_t*)0x7fff001fee82 = t696;
    *(uint8_t*)0x7fff001fee81 = t697;
    *(uint64_t*)0x7fff001fee80 = v10973;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v10975;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feea7 = t698;
    *(uint8_t*)0x7fff001feea6 = t699;
    *(uint8_t*)0x7fff001feea5 = t700;
    *(uint8_t*)0x7fff001feea4 = t701;
    *(uint8_t*)0x7fff001feea3 = t702;
    *(uint8_t*)0x7fff001feea2 = t703;
    *(uint8_t*)0x7fff001feea1 = t704;
    *(uint64_t*)0x7fff001feea0 = v10979;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feea8 = v10981;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t705;
    *(uint8_t*)0x7fff001feed6 = t706;
    *(uint8_t*)0x7fff001feed5 = t707;
    *(uint8_t*)0x7fff001feed4 = t708;
    *(uint8_t*)0x7fff001feed3 = t709;
    *(uint8_t*)0x7fff001feed2 = t710;
    *(uint8_t*)0x7fff001feed1 = t711;
    *(uint64_t*)0x7fff001feed0 = v11359;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feedf = t712;
    *(uint8_t*)0x7fff001feede = t713;
    *(uint8_t*)0x7fff001feedd = t714;
    *(uint8_t*)0x7fff001feedc = t715;
    *(uint8_t*)0x7fff001feedb = t716;
    *(uint8_t*)0x7fff001feeda = t717;
    *(uint8_t*)0x7fff001feed9 = t718;
    *(uint64_t*)0x7fff001feed8 = v10989;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x19;
    *(uint8_t*)0x7fff001feee6 = 0xd7;
    *(uint8_t*)0x7fff001feee5 = 0x70;
    *(uint8_t*)0x7fff001feee4 = 0x8c;
    *(uint8_t*)0x7fff001feee3 = 0x6b;
    *(uint8_t*)0x7fff001feee2 = 0xcf;
    *(uint8_t*)0x7fff001feee1 = 0xcb;
    *(uint128_t*)0x7fff001feee0 = 0xc8a5c81c6d2690ff19d7708c6bcfcb99;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = t719;
    *(uint8_t*)0x7fff001feef6 = t720;
    *(uint8_t*)0x7fff001feef5 = t721;
    *(uint8_t*)0x7fff001feef4 = t722;
    *(uint8_t*)0x7fff001feef3 = t723;
    *(uint8_t*)0x7fff001feef2 = t724;
    *(uint8_t*)0x7fff001feef1 = t725;
    *(uint64_t*)0x7fff001feef0 = v10993;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0xff;
    *(uint8_t*)0x7fff001fef1d = 0xff;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0xff;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xff;
    *(uint64_t*)0x7fff001fef18 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x89;
    *(uint64_t*)0x7fff001fef20 = v11662;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11684;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t726;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v11050;
    *(uint8_t*)0x7fff001fed2e = v11051;
    *(uint8_t*)0x7fff001fed2d = v11052;
    *(uint8_t*)0x7fff001fed2c = v11053;
    *(uint8_t*)0x7fff001fed2b = v11054;
    *(uint8_t*)0x7fff001fed2a = v11055;
    *(uint8_t*)0x7fff001fed29 = v11056;
    *(uint8_t*)0x7fff001fed27 = v11031;
    *(uint8_t*)0x7fff001fed26 = v11032;
    *(uint8_t*)0x7fff001fed25 = v11033;
    *(uint8_t*)0x7fff001fed24 = v11034;
    *(uint8_t*)0x7fff001fed23 = v11035;
    *(uint8_t*)0x7fff001fed22 = v11036;
    *(uint8_t*)0x7fff001fed21 = v11037;
    *(uint128_t*)0x7fff001fed20 = v11717;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t727;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v11080;
    *(uint8_t*)0x7fff001fed4e = v11081;
    *(uint8_t*)0x7fff001fed4d = v11082;
    *(uint8_t*)0x7fff001fed4c = v11083;
    *(uint8_t*)0x7fff001fed4b = v11084;
    *(uint8_t*)0x7fff001fed4a = v11085;
    *(uint8_t*)0x7fff001fed49 = v11086;
    *(uint8_t*)0x7fff001fed47 = v11061;
    *(uint8_t*)0x7fff001fed46 = v11062;
    *(uint8_t*)0x7fff001fed45 = v11063;
    *(uint8_t*)0x7fff001fed44 = v11064;
    *(uint8_t*)0x7fff001fed43 = v11065;
    *(uint8_t*)0x7fff001fed42 = v11066;
    *(uint8_t*)0x7fff001fed41 = v11067;
    *(uint128_t*)0x7fff001fed40 = v11794;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t728;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v11121;
    *(uint8_t*)0x7fff001fed6e = v11122;
    *(uint8_t*)0x7fff001fed6d = v11123;
    *(uint8_t*)0x7fff001fed6c = v11124;
    *(uint8_t*)0x7fff001fed6b = v11125;
    *(uint8_t*)0x7fff001fed6a = v11126;
    *(uint8_t*)0x7fff001fed69 = v11127;
    *(uint8_t*)0x7fff001fed67 = v11110;
    *(uint8_t*)0x7fff001fed66 = v11111;
    *(uint8_t*)0x7fff001fed65 = v11112;
    *(uint8_t*)0x7fff001fed64 = v11113;
    *(uint8_t*)0x7fff001fed63 = v11114;
    *(uint8_t*)0x7fff001fed62 = v11115;
    *(uint8_t*)0x7fff001fed61 = v11116;
    *(uint128_t*)0x7fff001fed60 = v11871;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t729;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v11227;
    *(uint8_t*)0x7fff001fedae = v11228;
    *(uint8_t*)0x7fff001fedad = v11229;
    *(uint8_t*)0x7fff001fedac = v11230;
    *(uint8_t*)0x7fff001fedab = v11231;
    *(uint8_t*)0x7fff001fedaa = v11232;
    *(uint8_t*)0x7fff001feda9 = v11233;
    *(uint8_t*)0x7fff001feda7 = v11189;
    *(uint8_t*)0x7fff001feda6 = v11190;
    *(uint8_t*)0x7fff001feda5 = v11191;
    *(uint8_t*)0x7fff001feda4 = v11192;
    *(uint8_t*)0x7fff001feda3 = v11193;
    *(uint8_t*)0x7fff001feda2 = v11194;
    *(uint8_t*)0x7fff001feda1 = v11195;
    *(uint128_t*)0x7fff001feda0 = v12024;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t730;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11417;
    *(uint8_t*)0x7fff001fee0e = v11418;
    *(uint8_t*)0x7fff001fee0d = v11419;
    *(uint8_t*)0x7fff001fee0c = v11420;
    *(uint8_t*)0x7fff001fee0b = v11421;
    *(uint8_t*)0x7fff001fee0a = v11422;
    *(uint8_t*)0x7fff001fee09 = v11423;
    *(uint8_t*)0x7fff001fee07 = v11406;
    *(uint8_t*)0x7fff001fee06 = v11407;
    *(uint8_t*)0x7fff001fee05 = v11408;
    *(uint8_t*)0x7fff001fee04 = v11409;
    *(uint8_t*)0x7fff001fee03 = v11410;
    *(uint8_t*)0x7fff001fee02 = v11411;
    *(uint8_t*)0x7fff001fee01 = v11412;
    *(uint128_t*)0x7fff001fee00 = v12253;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t731;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v11439;
    *(uint8_t*)0x7fff001fee1e = v11440;
    *(uint8_t*)0x7fff001fee1d = v11441;
    *(uint8_t*)0x7fff001fee1c = v11442;
    *(uint8_t*)0x7fff001fee1b = v11443;
    *(uint8_t*)0x7fff001fee1a = v11444;
    *(uint8_t*)0x7fff001fee19 = v11445;
    *(uint8_t*)0x7fff001fee17 = v11428;
    *(uint8_t*)0x7fff001fee16 = v11429;
    *(uint8_t*)0x7fff001fee15 = v11430;
    *(uint8_t*)0x7fff001fee14 = v11431;
    *(uint8_t*)0x7fff001fee13 = v11432;
    *(uint8_t*)0x7fff001fee12 = v11433;
    *(uint8_t*)0x7fff001fee11 = v11434;
    *(uint128_t*)0x7fff001fee10 = v12292;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v11480;
    *(uint8_t*)0x7fff001fee3e = v11481;
    *(uint8_t*)0x7fff001fee3d = v11482;
    *(uint8_t*)0x7fff001fee3c = v11483;
    *(uint8_t*)0x7fff001fee3b = v11484;
    *(uint8_t*)0x7fff001fee3a = v11485;
    *(uint8_t*)0x7fff001fee39 = v11486;
    *(uint8_t*)0x7fff001fee37 = v11461;
    *(uint8_t*)0x7fff001fee36 = v11462;
    *(uint8_t*)0x7fff001fee35 = v11463;
    *(uint8_t*)0x7fff001fee34 = v11464;
    *(uint8_t*)0x7fff001fee33 = v11465;
    *(uint8_t*)0x7fff001fee32 = v11466;
    *(uint8_t*)0x7fff001fee31 = v11467;
    *(uint128_t*)0x7fff001fee30 = v12369;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t733;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v11540;
    *(uint8_t*)0x7fff001fee6e = v11541;
    *(uint8_t*)0x7fff001fee6d = v11542;
    *(uint8_t*)0x7fff001fee6c = v11543;
    *(uint8_t*)0x7fff001fee6b = v11544;
    *(uint8_t*)0x7fff001fee6a = v11545;
    *(uint8_t*)0x7fff001fee69 = v11546;
    *(uint8_t*)0x7fff001fee67 = v11521;
    *(uint8_t*)0x7fff001fee66 = v11522;
    *(uint8_t*)0x7fff001fee65 = v11523;
    *(uint8_t*)0x7fff001fee64 = v11524;
    *(uint8_t*)0x7fff001fee63 = v11525;
    *(uint8_t*)0x7fff001fee62 = v11526;
    *(uint8_t*)0x7fff001fee61 = v11527;
    *(uint128_t*)0x7fff001fee60 = v12484;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v11570;
    *(uint8_t*)0x7fff001fee7e = v11571;
    *(uint8_t*)0x7fff001fee7d = v11572;
    *(uint8_t*)0x7fff001fee7c = v11573;
    *(uint8_t*)0x7fff001fee7b = v11574;
    *(uint8_t*)0x7fff001fee7a = v11575;
    *(uint8_t*)0x7fff001fee79 = v11576;
    *(uint8_t*)0x7fff001fee77 = v11551;
    *(uint8_t*)0x7fff001fee76 = v11552;
    *(uint8_t*)0x7fff001fee75 = v11553;
    *(uint8_t*)0x7fff001fee74 = v11554;
    *(uint8_t*)0x7fff001fee73 = v11555;
    *(uint8_t*)0x7fff001fee72 = v11556;
    *(uint8_t*)0x7fff001fee71 = v11557;
    *(uint128_t*)0x7fff001fee70 = v12523;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t735;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v11581;
    *(uint8_t*)0x7fff001fee8e = v11582;
    *(uint8_t*)0x7fff001fee8d = v11583;
    *(uint8_t*)0x7fff001fee8c = v11584;
    *(uint8_t*)0x7fff001fee8b = v11585;
    *(uint8_t*)0x7fff001fee8a = v11586;
    *(uint8_t*)0x7fff001fee89 = v11587;
    *(uint8_t*)0x7fff001fee87 = v11562;
    *(uint8_t*)0x7fff001fee86 = v11563;
    *(uint8_t*)0x7fff001fee85 = v11564;
    *(uint8_t*)0x7fff001fee84 = v11565;
    *(uint8_t*)0x7fff001fee83 = v11566;
    *(uint8_t*)0x7fff001fee82 = v11567;
    *(uint8_t*)0x7fff001fee81 = v11568;
    *(uint128_t*)0x7fff001fee80 = v12562;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef47 = t736;
    *(uint8_t*)0x7fff001fef46 = t737;
    *(uint8_t*)0x7fff001fef45 = t738;
    *(uint8_t*)0x7fff001fef44 = t739;
    *(uint8_t*)0x7fff001fef43 = t740;
    *(uint8_t*)0x7fff001fef42 = t741;
    *(uint8_t*)0x7fff001fef41 = t742;
    *(uint64_t*)0x7fff001fef40 = v12696;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fef3f = t743;
    *(uint8_t*)0x7fff001fef3e = t744;
    *(uint8_t*)0x7fff001fef3d = t745;
    *(uint8_t*)0x7fff001fef3c = t746;
    *(uint8_t*)0x7fff001fef3b = t747;
    *(uint8_t*)0x7fff001fef3a = t748;
    *(uint8_t*)0x7fff001fef39 = t749;
    *(uint64_t*)0x7fff001fef38 = v12702;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xd8;
    *(uint64_t*)0x7fff001fef30 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v12742;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12768;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0xd;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v12786;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fed20 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fed4f = t750;
    *(uint8_t*)0x7fff001fed4e = t751;
    *(uint8_t*)0x7fff001fed4d = t752;
    *(uint8_t*)0x7fff001fed4c = t753;
    *(uint8_t*)0x7fff001fed4b = t754;
    *(uint8_t*)0x7fff001fed4a = t755;
    *(uint8_t*)0x7fff001fed49 = t756;
    *(uint64_t*)0x7fff001fed48 = v12812;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001feda0 = v12766;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fee00 = v12768;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee08 = v12852;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee70 = v12742;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee88 = v12766;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x39;
    *(uint8_t*)0x7fff001feed9 = 0x4d;
    *(uint64_t*)0x7fff001feed8 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed10 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v12916;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed47 = t757;
    *(uint8_t*)0x7fff001fed46 = t758;
    *(uint8_t*)0x7fff001fed45 = t759;
    *(uint8_t*)0x7fff001fed44 = t760;
    *(uint8_t*)0x7fff001fed43 = t761;
    *(uint8_t*)0x7fff001fed42 = t762;
    *(uint8_t*)0x7fff001fed41 = t763;
    *(uint64_t*)0x7fff001fed40 = v12922;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed58 = v12926;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed67 = t764;
    *(uint8_t*)0x7fff001fed66 = t765;
    *(uint8_t*)0x7fff001fed65 = t766;
    *(uint8_t*)0x7fff001fed64 = t767;
    *(uint8_t*)0x7fff001fed63 = t768;
    *(uint8_t*)0x7fff001fed62 = t769;
    *(uint8_t*)0x7fff001fed61 = t770;
    *(uint64_t*)0x7fff001fed60 = v12928;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed98 = v12936;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed08 = v12948;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feda0 = v13202;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed08 = v13216;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedb8 = v13250;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed00 = v13263;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecff = t771;
    *(uint8_t*)0x7fff001fecfe = t772;
    *(uint8_t*)0x7fff001fecfd = t773;
    *(uint8_t*)0x7fff001fecfc = t774;
    *(uint8_t*)0x7fff001fecfb = t775;
    *(uint8_t*)0x7fff001fecfa = t776;
    *(uint8_t*)0x7fff001fecf9 = t777;
    *(uint64_t*)0x7fff001fecf8 = v12966;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedd0 = v13325;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12946;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee00 = v13341;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee0f = t778;
    *(uint8_t*)0x7fff001fee0e = t779;
    *(uint8_t*)0x7fff001fee0d = t780;
    *(uint8_t*)0x7fff001fee0c = t781;
    *(uint8_t*)0x7fff001fee0b = t782;
    *(uint8_t*)0x7fff001fee0a = t783;
    *(uint8_t*)0x7fff001fee09 = t784;
    *(uint64_t*)0x7fff001fee08 = v12950;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee17 = t785;
    *(uint8_t*)0x7fff001fee16 = t786;
    *(uint8_t*)0x7fff001fee15 = t787;
    *(uint8_t*)0x7fff001fee14 = t788;
    *(uint8_t*)0x7fff001fee13 = t789;
    *(uint8_t*)0x7fff001fee12 = t790;
    *(uint8_t*)0x7fff001fee11 = t791;
    *(uint64_t*)0x7fff001fee10 = v12952;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee18 = v12954;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee37 = t792;
    *(uint8_t*)0x7fff001fee36 = t793;
    *(uint8_t*)0x7fff001fee35 = t794;
    *(uint8_t*)0x7fff001fee34 = t795;
    *(uint8_t*)0x7fff001fee33 = t796;
    *(uint8_t*)0x7fff001fee32 = t797;
    *(uint8_t*)0x7fff001fee31 = t798;
    *(uint64_t*)0x7fff001fee30 = v12958;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v12960;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee67 = t799;
    *(uint8_t*)0x7fff001fee66 = t800;
    *(uint8_t*)0x7fff001fee65 = t801;
    *(uint8_t*)0x7fff001fee64 = t802;
    *(uint8_t*)0x7fff001fee63 = t803;
    *(uint8_t*)0x7fff001fee62 = t804;
    *(uint8_t*)0x7fff001fee61 = t805;
    *(uint64_t*)0x7fff001fee60 = v13338;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee68 = v12968;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee7f = 0xc8;
    *(uint8_t*)0x7fff001fee7e = 0xa5;
    *(uint8_t*)0x7fff001fee7d = 0xc8;
    *(uint8_t*)0x7fff001fee7c = 0x1c;
    *(uint8_t*)0x7fff001fee7b = 0x6d;
    *(uint8_t*)0x7fff001fee7a = 0x26;
    *(uint8_t*)0x7fff001fee79 = 0x90;
    *(uint8_t*)0x7fff001fee77 = 0x19;
    *(uint8_t*)0x7fff001fee76 = 0xd7;
    *(uint8_t*)0x7fff001fee75 = 0x70;
    *(uint8_t*)0x7fff001fee74 = 0x8c;
    *(uint8_t*)0x7fff001fee73 = 0x6b;
    *(uint8_t*)0x7fff001fee72 = 0xcf;
    *(uint8_t*)0x7fff001fee71 = 0xcb;
    *(uint128_t*)0x7fff001fee70 = 0xc8a5c81c6d2690ff19d7708c6bcfcb99;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xef;
    *(uint64_t*)0x7fff001fee80 = v12972;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feeb0 = v13641;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13663;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t806;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = v13059;
    *(uint8_t*)0x7fff001fec8e = v13060;
    *(uint8_t*)0x7fff001fec8d = v13061;
    *(uint8_t*)0x7fff001fec8c = v13062;
    *(uint8_t*)0x7fff001fec8b = v13063;
    *(uint8_t*)0x7fff001fec8a = v13064;
    *(uint8_t*)0x7fff001fec89 = v13065;
    *(uint8_t*)0x7fff001fec88 = v13066;
    *(uint8_t*)0x7fff001fec87 = v13040;
    *(uint8_t*)0x7fff001fec86 = v13041;
    *(uint8_t*)0x7fff001fec85 = v13042;
    *(uint8_t*)0x7fff001fec84 = v13043;
    *(uint8_t*)0x7fff001fec83 = v13044;
    *(uint8_t*)0x7fff001fec82 = v13045;
    *(uint8_t*)0x7fff001fec81 = v13046;
    *(uint128_t*)0x7fff001fec80 = v13772;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t807;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = v13100;
    *(uint8_t*)0x7fff001fecae = v13101;
    *(uint8_t*)0x7fff001fecad = v13102;
    *(uint8_t*)0x7fff001fecac = v13103;
    *(uint8_t*)0x7fff001fecab = v13104;
    *(uint8_t*)0x7fff001fecaa = v13105;
    *(uint8_t*)0x7fff001feca9 = v13106;
    *(uint8_t*)0x7fff001feca8 = v13107;
    *(uint8_t*)0x7fff001feca7 = v13089;
    *(uint8_t*)0x7fff001feca6 = v13090;
    *(uint8_t*)0x7fff001feca5 = v13091;
    *(uint8_t*)0x7fff001feca4 = v13092;
    *(uint8_t*)0x7fff001feca3 = v13093;
    *(uint8_t*)0x7fff001feca2 = v13094;
    *(uint8_t*)0x7fff001feca1 = v13095;
    *(uint128_t*)0x7fff001feca0 = v13849;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x200007fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x7fff001fef100000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t808;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v13418;
    *(uint8_t*)0x7fff001fed5e = v13419;
    *(uint8_t*)0x7fff001fed5d = v13420;
    *(uint8_t*)0x7fff001fed5c = v13421;
    *(uint8_t*)0x7fff001fed5b = v13422;
    *(uint8_t*)0x7fff001fed5a = v13423;
    *(uint8_t*)0x7fff001fed59 = v13424;
    *(uint8_t*)0x7fff001fed57 = v13407;
    *(uint8_t*)0x7fff001fed56 = v13408;
    *(uint8_t*)0x7fff001fed55 = v13409;
    *(uint8_t*)0x7fff001fed54 = v13410;
    *(uint8_t*)0x7fff001fed53 = v13411;
    *(uint8_t*)0x7fff001fed52 = v13412;
    *(uint8_t*)0x7fff001fed51 = v13413;
    *(uint128_t*)0x7fff001fed50 = v14268;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t809;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v13459;
    *(uint8_t*)0x7fff001fed7e = v13460;
    *(uint8_t*)0x7fff001fed7d = v13461;
    *(uint8_t*)0x7fff001fed7c = v13462;
    *(uint8_t*)0x7fff001fed7b = v13463;
    *(uint8_t*)0x7fff001fed7a = v13464;
    *(uint8_t*)0x7fff001fed79 = v13465;
    *(uint8_t*)0x7fff001fed77 = v13440;
    *(uint8_t*)0x7fff001fed76 = v13441;
    *(uint8_t*)0x7fff001fed75 = v13442;
    *(uint8_t*)0x7fff001fed74 = v13443;
    *(uint8_t*)0x7fff001fed73 = v13444;
    *(uint8_t*)0x7fff001fed72 = v13445;
    *(uint8_t*)0x7fff001fed71 = v13446;
    *(uint128_t*)0x7fff001fed70 = v14345;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t810;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v13519;
    *(uint8_t*)0x7fff001fedae = v13520;
    *(uint8_t*)0x7fff001fedad = v13521;
    *(uint8_t*)0x7fff001fedac = v13522;
    *(uint8_t*)0x7fff001fedab = v13523;
    *(uint8_t*)0x7fff001fedaa = v13524;
    *(uint8_t*)0x7fff001feda9 = v13525;
    *(uint8_t*)0x7fff001feda7 = v13500;
    *(uint8_t*)0x7fff001feda6 = v13501;
    *(uint8_t*)0x7fff001feda5 = v13502;
    *(uint8_t*)0x7fff001feda4 = v13503;
    *(uint8_t*)0x7fff001feda3 = v13504;
    *(uint8_t*)0x7fff001feda2 = v13505;
    *(uint8_t*)0x7fff001feda1 = v13506;
    *(uint128_t*)0x7fff001feda0 = v14460;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x19;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0x70;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0x6b;
    *(uint8_t*)0x7fff001fedba = 0xcf;
    *(uint8_t*)0x7fff001fedb9 = 0xcb;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x19d7708c6bcfcb9900007fff001fef30;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0xc8;
    *(uint8_t*)0x7fff001fedc6 = 0xa5;
    *(uint8_t*)0x7fff001fedc5 = 0xc8;
    *(uint8_t*)0x7fff001fedc4 = 0x1c;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0x26;
    *(uint8_t*)0x7fff001fedc1 = 0x90;
    *(uint128_t*)0x7fff001fedc0 = 0x7fff001fef08c8a5c81c6d2690ff;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec57 = t792;
    *(uint8_t*)0x7fff001fec56 = t793;
    *(uint8_t*)0x7fff001fec55 = t794;
    *(uint8_t*)0x7fff001fec54 = t795;
    *(uint8_t*)0x7fff001fec53 = t796;
    *(uint8_t*)0x7fff001fec52 = t797;
    *(uint8_t*)0x7fff001fec51 = t798;
    *(uint64_t*)0x7fff001fec50 = v12958;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feed7 = t811;
    *(uint8_t*)0x7fff001feed6 = t812;
    *(uint8_t*)0x7fff001feed5 = t813;
    *(uint8_t*)0x7fff001feed4 = t814;
    *(uint8_t*)0x7fff001feed3 = t815;
    *(uint8_t*)0x7fff001feed2 = t816;
    *(uint8_t*)0x7fff001feed1 = t817;
    *(uint64_t*)0x7fff001feed0 = v14700;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001feecf = t818;
    *(uint8_t*)0x7fff001feece = t819;
    *(uint8_t*)0x7fff001feecd = t820;
    *(uint8_t*)0x7fff001feecc = t821;
    *(uint8_t*)0x7fff001feecb = t822;
    *(uint8_t*)0x7fff001feeca = t823;
    *(uint8_t*)0x7fff001feec9 = t824;
    *(uint64_t*)0x7fff001feec8 = v14688;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001feec7 = t825;
    *(uint8_t*)0x7fff001feec6 = t826;
    *(uint8_t*)0x7fff001feec5 = t827;
    *(uint8_t*)0x7fff001feec4 = t828;
    *(uint8_t*)0x7fff001feec3 = t829;
    *(uint8_t*)0x7fff001feec2 = t830;
    *(uint8_t*)0x7fff001feec1 = t831;
    *(uint64_t*)0x7fff001feec0 = v14698;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v14686;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v14690;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v14706;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001feea7 = t832;
    *(uint8_t*)0x7fff001feea6 = t833;
    *(uint8_t*)0x7fff001feea5 = t834;
    *(uint8_t*)0x7fff001feea4 = t835;
    *(uint8_t*)0x7fff001feea3 = t836;
    *(uint8_t*)0x7fff001feea2 = t837;
    *(uint8_t*)0x7fff001feea1 = t838;
    *(uint64_t*)0x7fff001feea0 = v14702;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee9f = t839;
    *(uint8_t*)0x7fff001fee9e = t840;
    *(uint8_t*)0x7fff001fee9d = t841;
    *(uint8_t*)0x7fff001fee9c = t842;
    *(uint8_t*)0x7fff001fee9b = t843;
    *(uint8_t*)0x7fff001fee9a = t844;
    *(uint8_t*)0x7fff001fee99 = t845;
    *(uint64_t*)0x7fff001fee98 = v14704;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v14708;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0xe;
    *(uint8_t*)0x7fff001fee92 = 0xac;
    *(uint8_t*)0x7fff001fee91 = 0xc8;
    *(uint64_t*)0x7fff001fee90 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v14813;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x1b;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v14837;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec67 = t846;
    *(uint8_t*)0x7fff001fec66 = t847;
    *(uint8_t*)0x7fff001fec65 = t848;
    *(uint8_t*)0x7fff001fec64 = t849;
    *(uint8_t*)0x7fff001fec63 = t850;
    *(uint8_t*)0x7fff001fec62 = t851;
    *(uint8_t*)0x7fff001fec61 = t852;
    *(uint64_t*)0x7fff001fec60 = v14852;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fece7 = t853;
    *(uint8_t*)0x7fff001fece6 = t854;
    *(uint8_t*)0x7fff001fece5 = t855;
    *(uint8_t*)0x7fff001fece4 = t856;
    *(uint8_t*)0x7fff001fece3 = t857;
    *(uint8_t*)0x7fff001fece2 = t858;
    *(uint8_t*)0x7fff001fece1 = t859;
    *(uint64_t*)0x7fff001fece0 = v14684;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v14813;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14682;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0xbb;
    *(uint64_t*)0x7fff001fec58 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = t860;
    *(uint8_t*)0x7fff001fee16 = t861;
    *(uint8_t*)0x7fff001fee15 = t862;
    *(uint8_t*)0x7fff001fee14 = t863;
    *(uint8_t*)0x7fff001fee13 = t864;
    *(uint8_t*)0x7fff001fee12 = t865;
    *(uint8_t*)0x7fff001fee11 = t866;
    *(uint64_t*)0x7fff001fee10 = v14960;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v14992;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee07 = t867;
    *(uint8_t*)0x7fff001fee06 = t868;
    *(uint8_t*)0x7fff001fee05 = t869;
    *(uint8_t*)0x7fff001fee04 = t870;
    *(uint8_t*)0x7fff001fee03 = t871;
    *(uint8_t*)0x7fff001fee02 = t872;
    *(uint8_t*)0x7fff001fee01 = t873;
    *(uint64_t*)0x7fff001fee00 = v14990;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x92e408184cad9c52: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t874;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t874;

    // 0x92e408184cad9c54: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t875;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t875;

    // 0x92e408184cad9c56: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t876;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t876;

    // 0x92e408184cad9c58: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t877;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t877;

    // 0x92e408184cad9c5a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t878;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t878;

    // 0x92e408184cad9c5c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t879;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t879;

    // 0x92e408184cad9c5e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t880;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t880;

    // 0x92e408184cad9c60: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t881;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t881;

    // 0x92e408184cad9c62: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t882;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t882;

    // 0x92e408184cad9c64: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t883;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t883;

    // 0x92e408184cad9c66: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t884;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t884;

    // 0x92e408184cad9c68: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t885;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t885;

    // 0x92e408184cad9c6a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t886;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t886;

    // 0x92e408184cad9c6c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t887;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t887;

    // 0x92e408184cad9c6e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t888;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t888;

    // 0x92e408184cad9c70: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t889;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t889;

    // 0x92e408184cad9c72: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t890;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t890;

    // 0x92e408184cad9c74: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t891;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t891;

    // 0x92e408184cad9c76: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t892;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t892;

    // 0x92e408184cad9c78: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t893;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t893;

    // 0x92e408184cad9c7a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t894;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t894;

    // 0x92e408184cad9c7c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t895;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t895;

    // 0x92e408184cad9c7e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t896;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t896;

    // 0x92e408184cad9c80: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t897;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t897;

    // 0x92e408184cad9c82: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t898;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t898;

    // 0x92e408184cad9c84: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t899;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t899;

    // 0x92e408184cad9c86: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t900;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t900;

    // 0x92e408184cad9c88: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t901;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t901;

    // 0x92e408184cad9c8a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t902;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t902;

    // 0x92e408184cad9c8c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t903;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t903;

    // 0x92e408184cad9c8e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t904;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t904;

    // 0x92e408184cad9c90: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t905;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t905;

    // 0x92e408184cad9c92: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t906;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t906;

    // 0x92e408184cad9c94: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t907;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t907;

    // 0x92e408184cad9c96: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t908;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t908;

    // 0x92e408184cad9c98: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t909;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t909;

    // 0x92e408184cad9c9a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t910;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t910;

    // 0x92e408184cad9c9c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t911;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t911;

    // 0x92e408184cad9c9e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t912;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t912;

    // 0x92e408184cad9ca0: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t913;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t913;

    // 0x92e408184cad9ca2: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t914;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t914;
```
