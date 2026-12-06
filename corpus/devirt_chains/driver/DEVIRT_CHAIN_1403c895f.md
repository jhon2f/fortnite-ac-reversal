# Devirtualized pseudocode — chain driver_1403c895f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c895f` |
| seed | `0xb666e1b295a89110` |
| insns_emulated | `3646` |
| expected_insns | `1190` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 6076 |
| stmts after lifting | 2475 |
| constant-only writes before fold | 1463 |
| constant-only writes after fold  | 1463 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 817 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12b6
```

## CSE common sub-expressions

```
    t1 = (v3085 + v3035)
    t2 = (v2826 - v3924)
    t3 = (v3926 - v3964)
    t4 = (v3979 + v3971)
    t5 = (v3964 + v3924)
    t6 = (v3993 + v3989)
    t7 = (v4959 - v4955)
    t8 = (v4961 - v4910)
    t9 = (v4997 + v5005)
   t10 = (v5395 ^ v5393)
   t11 = (v5399 * v5393)
   t12 = (v5410 >> 0x3c)
   t13 = (v5419 >> 0x20)
   t14 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t15 = (v5428 ^ v5406)
   t16 = (v5455 * v5393)
   t17 = (v5468 ^ v5466)
   t18 = (v5470 * v5466)
   t19 = (v5481 >> 0x3c)
   t20 = (v5490 >> 0x20)
   t21 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t22 = (v5499 ^ v5477)
   t23 = (v5506 * v5466)
   t24 = (v5513 ^ v5462)
   t25 = (v5524 ^ v5517)
   t26 = (v5535 ^ v5533)
   t27 = (v5537 * v5533)
   t28 = (v5548 >> 0x3c)
   t29 = (v5557 >> 0x20)
   t30 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t31 = (v5566 ^ v5544)
   t32 = (v5573 * v5533)
   t33 = (v5580 ^ v5462)
   t34 = (v5593 ^ v5591)
   t35 = (v5606 * v5591)
   t36 = (v5617 >> 0x3c)
   t37 = (v5626 >> 0x20)
   t38 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t39 = (v5642 ^ v5584)
   t40 = (v5644 | v5526)
   t41 = (v5635 ^ v5613)
   t42 = (v5658 * v5591)
   t43 = (v5665 ^ v5462)
   t44 = (v5676 ^ v5669)
   t45 = (v5678 | v5651)
   t46 = concat(0x0, ((v5739 == 1) ? 0x1 : 0x0))
   t47 = (v5747 ^ v5745)
   t48 = (v5749 * v5745)
   t49 = (v5760 >> 0x3c)
   t50 = (v5769 >> 0x20)
   t51 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
   t52 = zext<?>(v5785)
   t53 = (v5778 ^ v5756)
   t54 = (v5804 * v5745)
   t55 = (v5811 ^ v5462)
   t56 = (v5815 - v5822)
   t57 = (v5838 + v5830)
   t58 = (v5840 * v5786)
   t59 = (v5888 + v5822)
   t60 = (v5973 - v5892)
   t61 = concat(extract<63:8>(v5830), 0x0)
   t62 = (v6473 - v5892)
   t63 = (v6475 - v6000)
   t64 = (v6546 + v6496)
   t65 = (v6665 + v5892)
   t66 = (v6675 - v6667)
   t67 = (v6970 - v5892)
   t68 = (v6972 - v6000)
   t69 = (v6988 - v6698)
   t70 = (v7004 + v6996)
   t71 = (v6667 + v6093)
   t72 = (v7014 + v6698)
   t73 = (v7127 - v7175)
   t74 = (v7191 * v7193)
   t75 = (v7209 - v7195)
   t76 = (v7195 + v7227)
   t77 = (v7231 + v7233)
   t78 = (v7183 - v7233)
   t79 = (v7253 - v7171)
   t80 = (v7261 - v7195)
   t81 = (v7269 - v7227)
   t82 = (v7293 + v7319)
   t83 = (v7309 - v7319)
   t84 = (v7373 - v7375)
   t85 = (v7377 + v7366)
   t86 = (v7393 - v7375)
   t87 = (v7430 | v7412)
   t88 = (v7444 * v7395)
   t89 = (v7385 - v7446)
   t90 = (v7458 + v7450)
   t91 = (v7446 + v7375)
   t92 = (v7395 - v7446)
   t93 = (v7468 + v7478)
   t94 = (v7490 - v7478)
   t95 = zext<?>(v7529)
   t96 = zext<?>(v7537)
   t97 = zext<?>(v7552)
   t98 = zext<?>(v7555)
   t99 = zext<?>(v7563)
  t100 = (v7578 >> 0x16)
  t101 = zext<?>(v7587)
  t102 = zext<?>(v7590)
  t103 = zext<?>(v7607)
  t104 = zext<?>(v7610)
  t105 = concat(0x0, (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7662)
  t107 = zext<?>(v7678)
  t108 = zext<?>(v7687)
  t109 = (v7679 << 0x16)
  t110 = (v7527 >> 0x2c)
  t111 = zext<?>(v7725)
  t112 = (0x95a35 + (v7803 + v7805))
  t113 = concat(0x0, (((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7861)
  t115 = zext<?>(v7870)
  t116 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7895)
  t118 = zext<?>(v7903)
  t119 = zext<?>(v7911)
  t120 = zext<?>(v7920)
  t121 = zext<?>(v7937)
  t122 = (v7946 & v7702)
  t123 = (v7938 << 0x2c)
  t124 = (v7948 | v7955)
  t125 = (v7975 | v7437)
  t126 = (v7989 - v7962)
  t127 = (v7991 * v7982)
  t128 = (v7999 + v7962)
  t129 = (v8097 * v5786)
  t130 = (v8073 + v8099)
  t131 = (v8089 - v8099)
  t132 = (v8081 - v8099)
  t133 = (v8103 + v8129)
  t134 = (v8119 - v8129)
  t135 = (v8167 + v8133)
  t136 = concat(extract<63:8>(v8192), 0x0)
  t137 = (v8190 - v8196)
  t138 = (v8198 * v7982)
  t139 = (v8206 + v8196)
  t140 = (v8447 | v8067)
  t141 = (v8449 * v8439)
  t142 = (v8470 - v8460)
  t143 = (v8427 + v8472)
  t144 = (v8468 + v8490)
  t145 = (v8439 - v8494)
  t146 = (v8510 - v8480)
  t147 = (v8480 + v8490)
  t148 = (v8512 - v8490)
  t149 = (v8538 + v8564)
  t150 = (v8576 - v8564)
  t151 = (v8752 * v5786)
  t152 = (v8742 - v8760)
  t153 = (v8772 + v8764)
  t154 = (v8764 - v8782)
  t155 = (v8794 + v8786)
  t156 = (v8816 + v8808)
  t157 = (v8808 - v8826)
  t158 = (v8838 + v8830)
  t159 = (v8860 + v8760)
  t160 = (v8868 + v8782)
  t161 = (v8884 + v8826)
  t162 = (v8908 + v8900)
  t163 = (v8910 + v7807)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v3087)
  t249 = extract<55:48>(v3087)
  t250 = extract<47:40>(v3087)
  t251 = extract<39:32>(v3087)
  t252 = extract<31:24>(v3087)
  t253 = extract<23:16>(v3087)
  t254 = extract<15:8>(v3087)
  t255 = extract<63:56>(v3924)
  t256 = extract<55:48>(v3924)
  t257 = extract<47:40>(v3924)
  t258 = extract<39:32>(v3924)
  t259 = extract<31:24>(v3924)
  t260 = extract<23:16>(v3924)
  t261 = extract<15:8>(v3924)
  t262 = extract<63:56>(v3947)
  t263 = extract<55:48>(v3947)
  t264 = extract<47:40>(v3947)
  t265 = extract<39:32>(v3947)
  t266 = extract<31:24>(v3947)
  t267 = extract<23:16>(v3947)
  t268 = extract<15:8>(v3947)
  t269 = extract<63:56>(v4001)
  t270 = extract<55:48>(v4001)
  t271 = extract<47:40>(v4001)
  t272 = extract<39:32>(v4001)
  t273 = extract<31:24>(v4001)
  t274 = extract<23:16>(v4001)
  t275 = extract<15:8>(v4001)
  t276 = extract<63:56>(v5009)
  t277 = extract<55:48>(v5009)
  t278 = extract<47:40>(v5009)
  t279 = extract<39:32>(v5009)
  t280 = extract<31:24>(v5009)
  t281 = extract<23:16>(v5009)
  t282 = extract<15:8>(v5009)
  t283 = extract<63:56>(v5397)
  t284 = extract<55:48>(v5397)
  t285 = extract<47:40>(v5397)
  t286 = extract<39:32>(v5397)
  t287 = extract<31:24>(v5397)
  t288 = extract<23:16>(v5397)
  t289 = extract<15:8>(v5397)
  t290 = (extract<31:0>(v5743) & 0x1)
  t291 = extract<63:56>(v5786)
  t292 = extract<55:48>(v5786)
  t293 = extract<47:40>(v5786)
  t294 = extract<39:32>(v5786)
  t295 = extract<31:24>(v5785)
  t296 = extract<23:16>(v5785)
  t297 = extract<15:8>(v5785)
  t298 = extract<63:56>(v6108)
  t299 = extract<55:48>(v6108)
  t300 = extract<47:40>(v6108)
  t301 = extract<39:32>(v6108)
  t302 = extract<31:24>(v6108)
  t303 = extract<23:16>(v6108)
  t304 = extract<15:8>(v6108)
  t305 = extract<63:56>(v6121)
  t306 = extract<55:48>(v6121)
  t307 = extract<47:40>(v6121)
  t308 = extract<39:32>(v6121)
  t309 = extract<31:24>(v6121)
  t310 = extract<23:16>(v6121)
  t311 = extract<15:8>(v6121)
  t312 = extract<63:56>(v6134)
  t313 = extract<55:48>(v6134)
  t314 = extract<47:40>(v6134)
  t315 = extract<39:32>(v6134)
  t316 = extract<31:24>(v6134)
  t317 = extract<23:16>(v6134)
  t318 = extract<15:8>(v6134)
  t319 = extract<63:56>(v6147)
  t320 = extract<55:48>(v6147)
  t321 = extract<47:40>(v6147)
  t322 = extract<39:32>(v6147)
  t323 = extract<31:24>(v6147)
  t324 = extract<23:16>(v6147)
  t325 = extract<15:8>(v6147)
  t326 = extract<63:56>(v6160)
  t327 = extract<55:48>(v6160)
  t328 = extract<47:40>(v6160)
  t329 = extract<39:32>(v6160)
  t330 = extract<31:24>(v6160)
  t331 = extract<23:16>(v6160)
  t332 = extract<15:8>(v6160)
  t333 = extract<63:56>(v6173)
  t334 = extract<55:48>(v6173)
  t335 = extract<47:40>(v6173)
  t336 = extract<39:32>(v6173)
  t337 = extract<31:24>(v6173)
  t338 = extract<23:16>(v6173)
  t339 = extract<15:8>(v6173)
  t340 = extract<63:56>(v6212)
  t341 = extract<55:48>(v6212)
  t342 = extract<47:40>(v6212)
  t343 = extract<39:32>(v6212)
  t344 = extract<31:24>(v6212)
  t345 = extract<23:16>(v6212)
  t346 = extract<15:8>(v6212)
  t347 = extract<63:56>(v6000)
  t348 = extract<55:48>(v6000)
  t349 = extract<47:40>(v6000)
  t350 = extract<39:32>(v6000)
  t351 = extract<31:24>(v6000)
  t352 = extract<23:16>(v6000)
  t353 = extract<15:8>(v6000)
  t354 = extract<63:56>(v6856)
  t355 = extract<55:48>(v6856)
  t356 = extract<47:40>(v6856)
  t357 = extract<39:32>(v6856)
  t358 = extract<31:24>(v6856)
  t359 = extract<23:16>(v6856)
  t360 = extract<15:8>(v6856)
  t361 = extract<63:56>(v7059)
  t362 = extract<55:48>(v7059)
  t363 = extract<47:40>(v7059)
  t364 = extract<39:32>(v7059)
  t365 = extract<31:24>(v7059)
  t366 = extract<23:16>(v7059)
  t367 = extract<15:8>(v7059)
  t368 = extract<63:56>(v7412)
  t369 = extract<55:48>(v7412)
  t370 = extract<47:40>(v7412)
  t371 = extract<39:32>(v7412)
  t372 = extract<63:56>(v7504)
  t373 = extract<55:48>(v7504)
  t374 = extract<47:40>(v7504)
  t375 = extract<39:32>(v7504)
  t376 = extract<31:24>(v7504)
  t377 = extract<23:16>(v7504)
  t378 = extract<15:8>(v7504)
  t379 = extract<31:0>(v7527)
  t380 = (v7552 & 0x3fffff)
  t381 = (v7537 & 0x3fffff)
  t382 = extract<31:0>(v7580)
  t383 = (v7587 & 0x3fffff)
  t384 = -(v7563)
  t385 = (v7607 & 0x3fffff)
  t386 = -(extract<31:0>(v7650))
  t387 = (0x3fffff & v7678)
  t388 = extract<31:0>(v7716)
  t389 = (v7687 - v7662)
  t390 = extract<63:56>(v7807)
  t391 = extract<55:48>(v7807)
  t392 = extract<47:40>(v7807)
  t393 = extract<39:32>(v7807)
  t394 = extract<31:24>(v7807)
  t395 = extract<23:16>(v7807)
  t396 = extract<15:8>(v7807)
  t397 = extract<63:56>(v7356)
  t398 = extract<55:48>(v7356)
  t399 = extract<47:40>(v7356)
  t400 = extract<39:32>(v7356)
  t401 = extract<31:24>(v7356)
  t402 = extract<23:16>(v7356)
  t403 = extract<15:8>(v7356)
  t404 = extract<63:56>(v7844)
  t405 = extract<55:48>(v7844)
  t406 = extract<47:40>(v7844)
  t407 = extract<39:32>(v7844)
  t408 = extract<31:24>(v7844)
  t409 = extract<23:16>(v7844)
  t410 = extract<15:8>(v7844)
  t411 = (v7610 + extract<31:0>(v7650))
  t412 = -(v7861)
  t413 = (v7870 & 0x3fffff)
  t414 = (extract<31:0>(v7893) & extract<31:0>(v7650))
  t415 = (v7895 | extract<31:0>(v7859))
  t416 = (v7903 + v7725)
  t417 = (v7920 - v7911)
  t418 = extract<63:56>(v8003)
  t419 = extract<55:48>(v8003)
  t420 = extract<47:40>(v8003)
  t421 = extract<39:32>(v8003)
  t422 = extract<31:24>(v8003)
  t423 = extract<23:16>(v8003)
  t424 = extract<15:8>(v8003)
  t425 = extract<63:56>(v8171)
  t426 = extract<55:48>(v8171)
  t427 = extract<47:40>(v8171)
  t428 = extract<39:32>(v8171)
  t429 = extract<31:24>(v8171)
  t430 = extract<23:16>(v8171)
  t431 = extract<15:8>(v8171)
  t432 = extract<63:56>(v8210)
  t433 = extract<55:48>(v8210)
  t434 = extract<47:40>(v8210)
  t435 = extract<39:32>(v8210)
  t436 = extract<31:24>(v8210)
  t437 = extract<23:16>(v8210)
  t438 = extract<15:8>(v8210)
  t439 = extract<63:56>(v8592)
  t440 = extract<55:48>(v8592)
  t441 = extract<47:40>(v8592)
  t442 = extract<39:32>(v8592)
  t443 = extract<31:24>(v8592)
  t444 = extract<23:16>(v8592)
  t445 = extract<15:8>(v8592)
  t446 = extract<7:0>(v8984)
  t447 = (0x2 * extract<7:0>(v8984))
  t448 = (0x3 * extract<7:0>(v8984))
  t449 = (0x4 * extract<7:0>(v8984))
  t450 = (0x5 * extract<7:0>(v8984))
  t451 = (0x6 * extract<7:0>(v8984))
  t452 = (0x7 * extract<7:0>(v8984))
  t453 = (0x8 * extract<7:0>(v8984))
  t454 = (0x9 * extract<7:0>(v8984))
  t455 = (0xa * extract<7:0>(v8984))
  t456 = (0xb * extract<7:0>(v8984))
  t457 = (0xc * extract<7:0>(v8984))
  t458 = (0xd * extract<7:0>(v8984))
  t459 = (0xe * extract<7:0>(v8984))
  t460 = (0xf * extract<7:0>(v8984))
  t461 = (0x10 * extract<7:0>(v8984))
  t462 = (0x11 * extract<7:0>(v8984))
  t463 = (0x12 * extract<7:0>(v8984))
  t464 = (0x13 * extract<7:0>(v8984))
  t465 = (0x14 * extract<7:0>(v8984))
  t466 = (0x15 * extract<7:0>(v8984))
  t467 = (0x16 * extract<7:0>(v8984))
  t468 = (0x17 * extract<7:0>(v8984))
  t469 = (0x18 * extract<7:0>(v8984))
  t470 = (0x19 * extract<7:0>(v8984))
  t471 = (0x1a * extract<7:0>(v8984))
  t472 = (0x1b * extract<7:0>(v8984))
  t473 = (0x1c * extract<7:0>(v8984))
  t474 = (0x1d * extract<7:0>(v8984))
  t475 = (0x1e * extract<7:0>(v8984))
  t476 = (0x1f * extract<7:0>(v8984))
  t477 = (0x20 * extract<7:0>(v8984))
  t478 = (0x21 * extract<7:0>(v8984))
  t479 = (0x22 * extract<7:0>(v8984))
  t480 = (0x23 * extract<7:0>(v8984))
  t481 = (0x24 * extract<7:0>(v8984))
  t482 = (0x25 * extract<7:0>(v8984))
  t483 = (0x26 * extract<7:0>(v8984))
  t484 = (0x27 * extract<7:0>(v8984))
  t485 = (0x28 * extract<7:0>(v8984))
  t486 = (0x29 * extract<7:0>(v8984))
  t487 = (0x2a * extract<7:0>(v8984))
  t488 = (0x2b * extract<7:0>(v8984))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140110409: mov rax, qword ptr [r12]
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

    // 0x141051e49: imul rdi, r8
    rdi = v3286;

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

    // 0x141051f88: imul rax, rcx
    rax = v3849;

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

    // 0x141051fc6: imul rax, r9
    rax = v3926;

    // 0x141051fde: sub r9, r8
    r9 = t3;

    // 0x141051feb: add rax, r9
    rax = t4;

    // 0x141051fee: imul rax, rcx
    rax = v3981;

    // 0x141051ff2: add r8, r10
    r8 = t5;

    // 0x141051ff5: add r8, rax
    r8 = t6;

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

    // 0x14105208d: imul rdx, rbx
    rdx = v4128;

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

    // 0x1410520ed: imul r10, rcx
    r10 = v4289;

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
    rax = t7;

    // 0x141052292: sub rax, rdx
    rax = t8;

    // 0x141052295: mov rsi, rax
    rsi = v4969;

    // 0x1410522ac: imul rsi, qword ptr [rbp - 0x30]
    rsi = v4977;

    // 0x1410522b1: add rax, rsi
    rax = t9;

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
    r9 = t10;

    // 0x141052411: imul r9, rdi
    r9 = t11;

    // 0x141052415: mov rcx, r9
    rcx = v5406;

    // 0x141052418: shr rcx, 0x3c
    rcx = t12;

    // 0x14105241c: mov rdx, r9
    rdx = v5406;

    // 0x14105241f: shr rdx, 0x20
    rdx = t13;

    // 0x141052423: shr rdx, cl
    rdx = t14;

    // 0x141052429: mov r13, r10
    r13 = v5435;

    // 0x141052430: xor rdx, r9
    rdx = t15;

    // 0x141052433: imul rdx, rdi
    rdx = t16;

    // 0x141052441: mov rdi, r8
    rdi = v5397;

    // 0x141052444: xor rdi, rsi
    rdi = t17;

    // 0x141052447: imul rdi, rsi
    rdi = t18;

    // 0x14105244b: mov rcx, rdi
    rcx = v5477;

    // 0x14105244e: shr rcx, 0x3c
    rcx = t19;

    // 0x141052452: mov r9, rdi
    r9 = v5477;

    // 0x141052455: shr r9, 0x20
    r9 = t20;

    // 0x141052459: shr r9, cl
    r9 = t21;

    // 0x14105245c: xor r9, rdi
    r9 = t22;

    // 0x14105245f: imul r9, rsi
    r9 = t23;

    // 0x141052463: xor r9, rdx
    r9 = t24;

    // 0x141052470: xor rsi, r9
    rsi = t25;

    // 0x14105247d: mov r10, r8
    r10 = v5397;

    // 0x141052480: xor r10, r9
    r10 = t26;

    // 0x141052483: imul r10, r9
    r10 = t27;

    // 0x141052487: mov rcx, r10
    rcx = v5544;

    // 0x14105248a: shr rcx, 0x3c
    rcx = t28;

    // 0x14105248e: mov rdi, r10
    rdi = v5544;

    // 0x141052491: shr rdi, 0x20
    rdi = t29;

    // 0x141052495: shr rdi, cl
    rdi = t30;

    // 0x141052498: xor rdi, r10
    rdi = t31;

    // 0x14105249b: imul rdi, r9
    rdi = t32;

    // 0x14105249f: xor rdi, rdx
    rdi = t33;

    // 0x1410524ac: mov r10, r8
    r10 = v5397;

    // 0x1410524b6: xor r10, r9
    r10 = t34;

    // 0x1410524b9: imul r10, r9
    r10 = t35;

    // 0x1410524bd: mov rcx, r10
    rcx = v5613;

    // 0x1410524c0: shr rcx, 0x3c
    rcx = t36;

    // 0x1410524c4: mov rbx, r10
    rbx = v5613;

    // 0x1410524c7: shr rbx, 0x20
    rbx = t37;

    // 0x1410524cb: shr rbx, cl
    rbx = t38;

    // 0x1410524d8: xor rcx, rdi
    rcx = t39;

    // 0x1410524db: or rcx, rsi
    rcx = t40;

    // 0x1410524de: xor rbx, r10
    rbx = t41;

    // 0x1410524e1: imul rbx, r9
    rbx = t42;

    // 0x1410524e5: xor rbx, rdx
    rbx = t43;

    // 0x1410524f2: xor rdi, rbx
    rdi = t44;

    // 0x1410524fc: mov r13, r15
    r13 = v4916;

    // 0x1410524ff: mov r15, r12
    r15 = v4908;

    // 0x141052513: sub rsi, rax
    rsi = v5713;

    // 0x141052516: imul rsi, r9
    rsi = v5715;

    // 0x14105251d: or rdi, rcx
    rdi = t45;

    // 0x141052520: sete r9b
    r9 = t46;

    // 0x141052524: mov rbx, r9
    rbx = v5741;

    // 0x141052531: mov r9, r8
    r9 = v5397;

    // 0x141052534: xor r9, rdi
    r9 = t47;

    // 0x141052537: imul r9, rdi
    r9 = t48;

    // 0x14105253b: mov rcx, r9
    rcx = v5756;

    // 0x14105253e: shr rcx, 0x3c
    rcx = t49;

    // 0x141052542: mov r10, r9
    r10 = v5756;

    // 0x141052545: shr r10, 0x20
    r10 = t50;

    // 0x141052549: shr r10, cl
    r10 = t51;

    // 0x14105254c: and ebx, r15d
    rbx = t52;

    // 0x141052553: xor r10, r9
    r10 = t53;

    // 0x141052556: imul r10, rdi
    r10 = t54;

    // 0x14105255a: xor r10, rdx
    r10 = t55;

    // 0x14105255d: add rsi, rax
    rsi = v5723;

    // 0x141052560: sub r10, rsi
    r10 = t56;

    // 0x14105256d: add r15, r10
    r15 = t57;

    // 0x14105257a: mov rdi, r14
    rdi = v5030;

    // 0x141052584: mov rcx, rdi
    rcx = v5859;

    // 0x14105258b: mov rdx, rdi
    rdx = v5859;

    // 0x141052595: imul r15, rbx
    r15 = t58;

    // 0x141052599: add r15, rsi
    r15 = t59;

    // 0x1410525ad: mov rdi, r14
    rdi = v5030;

    // 0x1410525b7: mov rcx, rdi
    rcx = v5922;

    // 0x1410525be: mov rax, rdi
    rax = v5922;

    // 0x1410525d5: mov r11, r13
    r11 = v5691;

    // 0x1410525e2: sub rsi, r15
    rsi = t60;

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
    r10 = t61;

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
    rdx = t62;

    // 0x1410527de: mov rsi, r8
    rsi = v6000;

    // 0x1410527e8: sub rdx, r8
    rdx = t63;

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
    r8 = t64;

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
    r11 = t65;

    // 0x141052887: sub rsi, r11
    rsi = t66;

    // 0x141052891: imul rsi, rcx
    rsi = v6677;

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
    rax = t67;

    // 0x1410529a3: sub rax, qword ptr [rbp - 0xd8]
    rax = t68;

    // 0x1410529aa: sub rax, r8
    rax = v6980;

    // 0x1410529ad: sub rax, rsi
    rax = t69;

    // 0x1410529ba: add rcx, rax
    rcx = t70;

    // 0x1410529bd: add r11, qword ptr [rbp - 0x70]
    r11 = t71;

    // 0x1410529c1: add r11, rsi
    r11 = t72;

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
    r12 = t73;

    // 0x141052a3c: mov rsi, r12
    rsi = v7183;

    // 0x141052a3f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5786;

    // 0x141052a43: imul rsi, r14
    rsi = t74;

    // 0x141052a47: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5030;

    // 0x141052a4e: sub r8, rdx
    r8 = v7199;

    // 0x141052a54: sub r8, rsi
    r8 = t75;

    // 0x141052a57: mov r15, qword ptr [rbp - 0x48]
    r15 = v5983;

    // 0x141052a5b: imul r8, r15
    r8 = v7217;

    // 0x141052a5f: lea rcx, [rdx + rax]
    rcx = v7171;

    // 0x141052a63: lea rdi, [rsi + r8]
    rdi = t76;

    // 0x141052a67: add rcx, rdi
    rcx = t77;

    // 0x141052a6a: sub r12, rdi
    r12 = t78;

    // 0x141052a6d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5397;

    // 0x141052a74: sub rdi, rdx
    rdi = v7251;

    // 0x141052a77: sub rdi, rax
    rdi = t79;

    // 0x141052a7a: sub rdi, rsi
    rdi = t80;

    // 0x141052a7d: sub rdi, r8
    rdi = t81;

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

    // 0x141052a98: imul rdi, rsi
    rdi = v7301;

    // 0x141052a9c: add rcx, rdi
    rcx = t82;

    // 0x141052a9f: sub r12, rdi
    r12 = t83;

    // 0x141052aa2: mov rdi, r10
    rdi = v7057;

    // 0x141052aad: add r12, rcx
    r12 = v7323;

    // 0x141052abd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2792;

    // 0x141052ac4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6173;

    // 0x141052acb: sub rcx, r11
    rcx = t84;

    // 0x141052ace: add rcx, rax
    rcx = t85;

    // 0x141052ad1: mov r8, qword ptr [rbp - 0x18]
    r8 = v6108;

    // 0x141052ad5: sub r8, r11
    r8 = t86;

    // 0x141052ad8: mov r10, rbx
    r10 = v7169;

    // 0x141052ade: or r14, r9
    r14 = v7193;

    // 0x141052ae8: or r10, rdx
    r10 = v7405;

    // 0x141052aeb: or r10, r14
    r10 = t87;

    // 0x141052aee: mov rax, r10
    rax = v7437;

    // 0x141052af1: imul rax, r8
    rax = t88;

    // 0x141052af5: sub rcx, rax
    rcx = t89;

    // 0x141052b02: add rdx, rcx
    rdx = t90;

    // 0x141052b05: lea rcx, [rax + r11]
    rcx = t91;

    // 0x141052b09: sub r8, rax
    r8 = t92;

    // 0x141052b0c: imul rdx, rsi
    rdx = v7460;

    // 0x141052b10: add rcx, rdx
    rcx = t93;

    // 0x141052b13: mov rax, r8
    rax = v7470;

    // 0x141052b16: sub rax, rdx
    rax = t94;

    // 0x141052b1d: add rax, rcx
    rax = v7482;

    // 0x141052b24: mov r14, qword ptr [rbp - 0x10]
    r14 = v6239;

    // 0x141052b2b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6121;

    // 0x141052b32: or eax, r15d
    rax = t95;

    // 0x141052b35: lea r9d, [r14 + r15]
    r9 = t96;

    // 0x141052b39: mov ecx, r9d
    rcx = t96;

    // 0x141052b44: mov edi, r15d
    rdi = t97;

    // 0x141052b47: and edi, esi
    rdi = t98;

    // 0x141052b49: and ecx, esi
    rcx = t99;

    // 0x141052b4e: mov r11, r15
    r11 = v7527;

    // 0x141052b51: shr r11, 0x16
    r11 = t100;

    // 0x141052b55: mov ebx, r11d
    rbx = t101;

    // 0x141052b58: and ebx, esi
    rbx = t102;

    // 0x141052b5a: mov r8, r14
    r8 = v7523;

    // 0x141052b61: lea eax, [r8 + r11]
    rax = t103;

    // 0x141052b65: or r11d, r8d
    r11 = t104;

    // 0x141052b75: seta r13b
    r13 = t105;

    // 0x141052b79: add eax, edx
    rax = t103;

    // 0x141052b7b: mov ecx, eax
    rcx = t103;

    // 0x141052b7d: and ecx, esi
    rcx = t106;

    // 0x141052b82: sub eax, r13d
    rax = t107;

    // 0x141052b85: and esi, eax
    rsi = t108;

    // 0x141052b87: shl rax, 0x16
    rax = t109;

    // 0x141052b8b: or r9, rax
    r9 = v7695;

    // 0x141052b92: shr r15, 0x2c
    r15 = t110;

    // 0x141052b99: or edi, r15d
    rdi = t111;

    // 0x141052bc4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7059;

    // 0x141052bcb: lea rdx, [r8 + rcx + 0x95a35]
    rdx = t112;

    // 0x141052bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141052be5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7504;

    // 0x141052bed: mov r12, rcx
    r12 = v7820;

    // 0x141052bf0: seta al
    rax = t113;

    // 0x141052bf3: add r11d, r13d
    r11 = t114;

    // 0x141052bf6: neg r11d
    r11 = t115;

    // 0x141052c02: sete cl
    rcx = t116;

    // 0x141052c05: and ecx, r13d
    rcx = t117;

    // 0x141052c08: or ecx, eax
    rcx = t118;

    // 0x141052c0a: add ecx, edi
    rcx = t119;

    // 0x141052c0c: add r14d, r15d
    r14 = t120;

    // 0x141052c0f: add r14d, ebx
    r14 = t120;

    // 0x141052c12: sub r14d, ecx
    r14 = t121;

    // 0x141052c1f: and rcx, r9
    rcx = t122;

    // 0x141052c22: shl r14, 0x2c
    r14 = t123;

    // 0x141052c26: or rcx, r14
    rcx = t124;

    // 0x141052c29: mov r11, qword ptr [rbp - 0x20]
    r11 = v6685;

    // 0x141052c2d: mov rax, r11
    rax = v7969;

    // 0x141052c30: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7057;

    // 0x141052c34: or rax, rbx
    rax = v7971;

    // 0x141052c37: or rax, r10
    rax = t125;

    // 0x141052c3a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6134;

    // 0x141052c41: sub rdx, rcx
    rdx = t126;

    // 0x141052c44: imul rdx, rax
    rdx = t127;

    // 0x141052c48: add rdx, rcx
    rdx = t128;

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
    r9 = t129;

    // 0x141052caa: add rdx, r9
    rdx = t130;

    // 0x141052cad: sub rcx, r9
    rcx = t131;

    // 0x141052cb0: sub rdi, r9
    rdi = t132;

    // 0x141052cb3: mov r14, qword ptr [rbp - 0x48]
    r14 = v5983;

    // 0x141052cb7: imul rcx, r14
    rcx = v8111;

    // 0x141052cbb: add rdx, rcx
    rdx = t133;

    // 0x141052cbe: sub rdi, rcx
    rdi = t134;

    // 0x141052cc1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6634;

    // 0x141052cc5: mov rcx, rsi
    rcx = v8149;

    // 0x141052cc8: or rcx, r11
    rcx = v7969;

    // 0x141052ccb: or rcx, rbx
    rcx = v8153;

    // 0x141052cce: imul rdi, rcx
    rdi = v8141;

    // 0x141052cd2: add rdi, rdx
    rdi = t135;

    // 0x141052cdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6160;

    // 0x141052ce4: mov rcx, rdx
    rcx = v8190;

    // 0x141052cea: mov cl, bl
    rcx = t136;

    // 0x141052cec: sub rdx, rcx
    rdx = t137;

    // 0x141052cef: imul rdx, rax
    rdx = t138;

    // 0x141052cf3: add rdx, rcx
    rdx = t139;

    // 0x141052d08: mov rax, qword ptr [rbp - 0x120]
    rax = v6199;

    // 0x141052d0f: sub rax, rdi
    rax = v8233;

    // 0x141052d17: mov r10, qword ptr [rbp - 0x128]
    r10 = v6186;

    // 0x141052d1e: sbb r10, r9
    r10 = v8245;

    // 0x141052d21: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2794;

    // 0x141052d36: mov r13, rdx
    r13 = v8255;

    // 0x141052d39: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3236;

    // 0x141052d3f: or rcx, r11
    rcx = v8283;

    // 0x141052d59: or r11, rcx
    r11 = v8290;

    // 0x141052d6d: or rcx, r11
    rcx = v8322;

    // 0x141052d77: add rcx, rdx
    rcx = v8362;

    // 0x141052d7a: add rax, rdi
    rax = v8231;

    // 0x141052daa: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6212;

    // 0x141052db1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6256;

    // 0x141052db8: sub rdi, rdx
    rdi = v8435;

    // 0x141052dbb: mov rax, qword ptr [rbp - 0xb0]
    rax = v7412;

    // 0x141052dc2: or rax, r15
    rax = t140;

    // 0x141052dc5: imul rax, rdi
    rax = t141;

    // 0x141052dc9: add rdx, rax
    rdx = v8456;

    // 0x141052dcc: mov r10, rax
    r10 = v8456;

    // 0x141052dcf: mov rax, qword ptr [rbp - 0x78]
    rax = v4136;

    // 0x141052dd3: sub rax, rdx
    rax = t142;

    // 0x141052dd6: mov r9, rdx
    r9 = v8460;

    // 0x141052dd9: add rcx, rax
    rcx = t143;

    // 0x141052ddc: imul rcx, r14
    rcx = v8482;

    // 0x141052de0: add r10, rcx
    r10 = t144;

    // 0x141052de3: sub rdi, r10
    rdi = t145;

    // 0x141052de6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6147;

    // 0x141052ded: sub rdx, r9
    rdx = t146;

    // 0x141052df0: lea rax, [r9 + rcx]
    rax = t147;

    // 0x141052df4: sub rdx, rcx
    rdx = t148;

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

    // 0x141052e0e: imul rdx, rsi
    rdx = v8546;

    // 0x141052e12: add rax, rdx
    rax = t149;

    // 0x141052e15: mov rcx, rdi
    rcx = v8554;

    // 0x141052e18: sub rcx, rdx
    rcx = t150;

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
    rdx = t151;

    // 0x141052ecc: sub rcx, rdx
    rcx = t152;

    // 0x141052ed9: add rdi, rcx
    rdi = t153;

    // 0x141052edc: imul rdi, r14
    rdi = v8774;

    // 0x141052ee0: sub rcx, rdi
    rcx = t154;

    // 0x141052eed: add r9, rcx
    r9 = t155;

    // 0x141052ef4: sub rcx, r9
    rcx = v8786;

    // 0x141052f01: add r10, rcx
    r10 = t156;

    // 0x141052f04: imul r10, rsi
    r10 = v8818;

    // 0x141052f08: sub rcx, r10
    rcx = t157;

    // 0x141052f15: add r11, rcx
    r11 = t158;

    // 0x141052f1c: add r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x141052f26: add r8, rdx
    r8 = t159;

    // 0x141052f29: add r8, rdi
    r8 = t160;

    // 0x141052f2c: add r8, r9
    r8 = v8876;

    // 0x141052f2f: add r8, r10
    r8 = t161;

    // 0x141052f32: add r8, r11
    r8 = v8892;

    // 0x141052f3f: add rax, r8
    rax = t162;

    // 0x141052f42: add rax, qword ptr [rbp - 0x10]
    rax = t163;

    // 0x141052f4d: pop rbp
    rbp = v2057;

    // 0x14042abff: mov rsp, r12
    rsp = v7857;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7356;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7844;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v8003;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8171;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8210;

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
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8592;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042ac0f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x1403c8976: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011041a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011042b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141051c4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141051c80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc83835783b28211e;

    // 0x141051cb3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x141051cdb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x141051ce5: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x9a;
    *(uint8_t*)0x7fff001fedd5 = 0xcd;
    *(uint8_t*)0x7fff001fedd4 = 0xb1;
    *(uint8_t*)0x7fff001fedd3 = 0x70;
    *(uint8_t*)0x7fff001fedd2 = 0x4b;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v2941;

    // 0x141051cf6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2962;

    // 0x141051cfe: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2980;

    // 0x141051d02: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141051d36: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x141051d44: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3066;

    // 0x141051d53: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t248;
    *(uint8_t*)0x7fff001fedce = t249;
    *(uint8_t*)0x7fff001fedcd = t250;
    *(uint8_t*)0x7fff001fedcc = t251;
    *(uint8_t*)0x7fff001fedcb = t252;
    *(uint8_t*)0x7fff001fedca = t253;
    *(uint8_t*)0x7fff001fedc9 = t254;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x141051d61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5aead3a713472289;

    // 0x141051d64: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141051d74: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5aead3a71347228a;

    // 0x141051d7a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0xba;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0x4c;
    *(uint8_t*)0x7fff001fedb3 = 0x5b;
    *(uint8_t*)0x7fff001fedb2 = 0x12;
    *(uint8_t*)0x7fff001fedb1 = 0xf3;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x141051d84: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3150;

    // 0x141051db5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3202;

    // 0x141051dc5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x24da26e9fcb3cd9c;

    // 0x141051dce: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3236;

    // 0x141051dfd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3288;

    // 0x141051e09: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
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
    *(uint8_t*)0x7fff001fed97 = 0xb6;
    *(uint8_t*)0x7fff001fed96 = 0x55;
    *(uint8_t*)0x7fff001fed95 = 0xe6;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x9e;
    *(uint8_t*)0x7fff001fed91 = 0xd4;
    *(uint64_t*)0x7fff001fed90 = v3903;

    // 0x141051fbc: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t255;
    *(uint8_t*)0x7fff001fed8e = t256;
    *(uint8_t*)0x7fff001fed8d = t257;
    *(uint8_t*)0x7fff001fed8c = t258;
    *(uint8_t*)0x7fff001fed8b = t259;
    *(uint8_t*)0x7fff001fed8a = t260;
    *(uint8_t*)0x7fff001fed89 = t261;
    *(uint64_t*)0x7fff001fed88 = v3924;

    // 0x141051fca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t262;
    *(uint8_t*)0x7fff001fed86 = t263;
    *(uint8_t*)0x7fff001fed85 = t264;
    *(uint8_t*)0x7fff001fed84 = t265;
    *(uint8_t*)0x7fff001fed83 = t266;
    *(uint8_t*)0x7fff001fed82 = t267;
    *(uint8_t*)0x7fff001fed81 = t268;
    *(uint64_t*)0x7fff001fed80 = v3947;

    // 0x141051ff8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t269;
    *(uint8_t*)0x7fff001fed6e = t270;
    *(uint8_t*)0x7fff001fed6d = t271;
    *(uint8_t*)0x7fff001fed6c = t272;
    *(uint8_t*)0x7fff001fed6b = t273;
    *(uint8_t*)0x7fff001fed6a = t274;
    *(uint8_t*)0x7fff001fed69 = t275;
    *(uint64_t*)0x7fff001fed68 = v4001;

    // 0x141052080: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4136;

    // 0x141052094: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x7f;
    *(uint8_t*)0x7fff001fed75 = 0x96;
    *(uint8_t*)0x7fff001fed74 = 0xa4;
    *(uint8_t*)0x7fff001fed73 = 0xfb;
    *(uint8_t*)0x7fff001fed72 = 0x5;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v4171;

    // 0x1410520d6: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4245;

    // 0x1410520e3: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x19;
    *(uint8_t*)0x7fff001fecde = 0x9;
    *(uint8_t*)0x7fff001fecdd = 0xb7;
    *(uint8_t*)0x7fff001fecdc = 0x22;
    *(uint8_t*)0x7fff001fecdb = 0xf2;
    *(uint8_t*)0x7fff001fecda = 0xc3;
    *(uint8_t*)0x7fff001fecd9 = 0x4f;
    *(uint64_t*)0x7fff001fecd8 = v3821;

    // 0x1410520f4: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4301;

    // 0x141052108: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x93;
    *(uint8_t*)0x7fff001fee2a = 0xf;
    *(uint8_t*)0x7fff001fee29 = 0xd9;
    *(uint32_t*)0x7fff001fee28 = 0x930fd9db;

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
    *(uint8_t*)0x7fff001fecef = 0x2;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x1b;
    *(uint8_t*)0x7fff001fecec = 0x73;
    *(uint8_t*)0x7fff001feceb = 0xc4;
    *(uint8_t*)0x7fff001fecea = 0x9d;
    *(uint8_t*)0x7fff001fece9 = 0x53;
    *(uint64_t*)0x7fff001fece8 = v4880;

    // 0x1410522b4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v5009;

    // 0x141052399: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xc7;
    *(uint8_t*)0x7fff001fece6 = 0x5c;
    *(uint8_t*)0x7fff001fece5 = 0x48;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0xed;
    *(uint8_t*)0x7fff001fece2 = 0x6a;
    *(uint8_t*)0x7fff001fece1 = 0xde;
    *(uint64_t*)0x7fff001fece0 = v5268;

    // 0x1410523f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1abe104a6dfaafa7;

    // 0x14105242c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5435;

    // 0x1410524af: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t283;
    *(uint8_t*)0x7fff001fed4e = t284;
    *(uint8_t*)0x7fff001fed4d = t285;
    *(uint8_t*)0x7fff001fed4c = t286;
    *(uint8_t*)0x7fff001fed4b = t287;
    *(uint8_t*)0x7fff001fed4a = t288;
    *(uint8_t*)0x7fff001fed49 = t289;
    *(uint64_t*)0x7fff001fed48 = v5397;

    // 0x141052505: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5695;

    // 0x14105254c: and ebx, r15d
    *(bytes<0>*)<sym> = t290;

    // 0x14105254f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t291;
    *(uint8_t*)0x7fff001fee0e = t292;
    *(uint8_t*)0x7fff001fee0d = t293;
    *(uint8_t*)0x7fff001fee0c = t294;
    *(uint8_t*)0x7fff001fee0b = t295;
    *(uint8_t*)0x7fff001fee0a = t296;
    *(uint8_t*)0x7fff001fee09 = t297;
    *(uint64_t*)0x7fff001fee08 = v5786;

    // 0x1410525e8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5983;

    // 0x141052600: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3a6ac19fb2526be5;

    // 0x141052640: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x570824b81c290d5f;

    // 0x14105264d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xa3;
    *(uint8_t*)0x7fff001fedc6 = 0x65;
    *(uint8_t*)0x7fff001fedc5 = 0x50;
    *(uint8_t*)0x7fff001fedc4 = 0xd8;
    *(uint8_t*)0x7fff001fedc3 = 0xdb;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0x78;
    *(uint64_t*)0x7fff001fedc0 = v6093;

    // 0x141052659: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t298;
    *(uint8_t*)0x7fff001fee1e = t299;
    *(uint8_t*)0x7fff001fee1d = t300;
    *(uint8_t*)0x7fff001fee1c = t301;
    *(uint8_t*)0x7fff001fee1b = t302;
    *(uint8_t*)0x7fff001fee1a = t303;
    *(uint8_t*)0x7fff001fee19 = t304;
    *(uint64_t*)0x7fff001fee18 = v6108;

    // 0x141052664: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t305;
    *(uint8_t*)0x7fff001fed3e = t306;
    *(uint8_t*)0x7fff001fed3d = t307;
    *(uint8_t*)0x7fff001fed3c = t308;
    *(uint8_t*)0x7fff001fed3b = t309;
    *(uint8_t*)0x7fff001fed3a = t310;
    *(uint8_t*)0x7fff001fed39 = t311;
    *(uint64_t*)0x7fff001fed38 = v6121;

    // 0x141052672: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t312;
    *(uint8_t*)0x7fff001fed36 = t313;
    *(uint8_t*)0x7fff001fed35 = t314;
    *(uint8_t*)0x7fff001fed34 = t315;
    *(uint8_t*)0x7fff001fed33 = t316;
    *(uint8_t*)0x7fff001fed32 = t317;
    *(uint8_t*)0x7fff001fed31 = t318;
    *(uint64_t*)0x7fff001fed30 = v6134;

    // 0x141052680: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t319;
    *(uint8_t*)0x7fff001fecf6 = t320;
    *(uint8_t*)0x7fff001fecf5 = t321;
    *(uint8_t*)0x7fff001fecf4 = t322;
    *(uint8_t*)0x7fff001fecf3 = t323;
    *(uint8_t*)0x7fff001fecf2 = t324;
    *(uint8_t*)0x7fff001fecf1 = t325;
    *(uint64_t*)0x7fff001fecf0 = v6147;

    // 0x14105268e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t326;
    *(uint8_t*)0x7fff001fed26 = t327;
    *(uint8_t*)0x7fff001fed25 = t328;
    *(uint8_t*)0x7fff001fed24 = t329;
    *(uint8_t*)0x7fff001fed23 = t330;
    *(uint8_t*)0x7fff001fed22 = t331;
    *(uint8_t*)0x7fff001fed21 = t332;
    *(uint64_t*)0x7fff001fed20 = v6160;

    // 0x14105269c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t333;
    *(uint8_t*)0x7fff001fed46 = t334;
    *(uint8_t*)0x7fff001fed45 = t335;
    *(uint8_t*)0x7fff001fed44 = t336;
    *(uint8_t*)0x7fff001fed43 = t337;
    *(uint8_t*)0x7fff001fed42 = t338;
    *(uint8_t*)0x7fff001fed41 = t339;
    *(uint64_t*)0x7fff001fed40 = v6173;

    // 0x1410526aa: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6186;

    // 0x1410526b8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6199;

    // 0x1410526c6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t340;
    *(uint8_t*)0x7fff001fecfe = t341;
    *(uint8_t*)0x7fff001fecfd = t342;
    *(uint8_t*)0x7fff001fecfc = t343;
    *(uint8_t*)0x7fff001fecfb = t344;
    *(uint8_t*)0x7fff001fecfa = t345;
    *(uint8_t*)0x7fff001fecf9 = t346;
    *(uint64_t*)0x7fff001fecf8 = v6212;

    // 0x1410526de: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1410526f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6239;

    // 0x141052709: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6256;

    // 0x141052714: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141052725: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v5030;

    // 0x141052756: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x1403375af = 0x0;
    *(uint8_t*)0x1403375ae = 0x0;
    *(uint8_t*)0x1403375ad = 0x0;
    *(uint8_t*)0x1403375ac = 0x0;
    *(uint8_t*)0x1403375ab = 0x0;
    *(uint8_t*)0x1403375aa = 0x0;
    *(uint8_t*)0x1403375a9 = 0x0;
    *(uint64_t*)0x1403375a8 = v6330;

    // 0x14105276e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc642ece38f2566f8;

    // 0x1410527c2: movdqu xmmword ptr [rcx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1410527d1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0xc;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0xd6;
    *(uint8_t*)0x7fff001fed7a = 0x21;
    *(uint8_t*)0x7fff001fed79 = 0xac;
    *(uint64_t*)0x7fff001fed78 = v6455;

    // 0x1410527e1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v6000;

    // 0x141052868: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6634;

    // 0x14105288d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6685;

    // 0x1410528a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x790eb61aef2f2f49;

    // 0x1410528e6: mov dword ptr [rcx + r13], r10d
    *(uint8_t*)0x7fff001fecc3 = 0x93;
    *(uint8_t*)0x7fff001fecc2 = 0xf;
    *(uint8_t*)0x7fff001fecc1 = 0xd9;
    *(uint32_t*)0x7fff001fecc0 = 0x930fd9db;

    // 0x1410528fe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3aef20a4762497c3;

    // 0x141052946: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = t354;
    *(uint8_t*)0x7fff001ff00e = t355;
    *(uint8_t*)0x7fff001ff00d = t356;
    *(uint8_t*)0x7fff001ff00c = t357;
    *(uint8_t*)0x7fff001ff00b = t358;
    *(uint8_t*)0x7fff001ff00a = t359;
    *(uint8_t*)0x7fff001ff009 = t360;
    *(uint64_t*)0x7fff001ff008 = v6856;

    // 0x14105295e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd6c1b3e14d561ace;

    // 0x141052996: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0xf5;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0xad;
    *(uint8_t*)0x7fff001fed6a = 0xaf;
    *(uint8_t*)0x7fff001fed69 = 0xa8;
    *(uint64_t*)0x7fff001fed68 = v6952;

    // 0x1410529dc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v7059;

    // 0x141052aa5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7057;

    // 0x141052ae1: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t368;
    *(uint8_t*)0x7fff001fed86 = t369;
    *(uint8_t*)0x7fff001fed85 = t370;
    *(uint8_t*)0x7fff001fed84 = t371;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v7412;

    // 0x141052b20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t372;
    *(uint8_t*)0x7fff001fee1e = t373;
    *(uint8_t*)0x7fff001fee1d = t374;
    *(uint8_t*)0x7fff001fee1c = t375;
    *(uint8_t*)0x7fff001fee1b = t376;
    *(uint8_t*)0x7fff001fee1a = t377;
    *(uint8_t*)0x7fff001fee19 = t378;
    *(uint64_t*)0x7fff001fee18 = v7504;

    // 0x141052b32: or eax, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x141052b35: lea r9d, [r14 + r15]
    *(bytes<0>*)<sym> = t379;

    // 0x141052b44: mov edi, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x141052b47: and edi, esi
    *(bytes<0>*)<sym> = t380;

    // 0x141052b49: and ecx, esi
    *(bytes<0>*)<sym> = t381;

    // 0x141052b55: mov ebx, r11d
    *(bytes<0>*)<sym> = t382;

    // 0x141052b58: and ebx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x141052b61: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t382;

    // 0x141052b65: or r11d, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x141052b6a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052b72: cmp r9d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x141052b7d: and ecx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x141052b82: sub eax, r13d
    *(bytes<0>*)<sym> = t386;

    // 0x141052b85: and esi, eax
    *(bytes<0>*)<sym> = t387;

    // 0x141052b99: or edi, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x141052b9e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052ba8: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052bb8: cmp esi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x141052bd3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v7807;

    // 0x141052bde: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v7807;

    // 0x141052be1: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v7356;

    // 0x141052be9: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v7844;

    // 0x141052bf3: add r11d, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x141052bf6: neg r11d
    *(bytes<0>*)<sym> = t412;

    // 0x141052bfb: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t413;

    // 0x141052c05: and ecx, r13d
    *(bytes<0>*)<sym> = t414;

    // 0x141052c08: or ecx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x141052c0a: add ecx, edi
    *(bytes<0>*)<sym> = t416;

    // 0x141052c0c: add r14d, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x141052c12: sub r14d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x141052c4b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v8003;

    // 0x141052cd5: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
    *(uint64_t*)0x7fff001fef30 = v8171;

    // 0x141052cf6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
    *(uint64_t*)0x7fff001fef60 = v8210;

    // 0x141052d80: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8386;

    // 0x141052d88: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8378;

    // 0x141052e26: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v8592;

    // 0x141052e88: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x54;
    *(uint8_t*)0x7fff001fefde = 0x82;
    *(uint8_t*)0x7fff001fefdd = 0xee;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0xbd;
    *(uint64_t*)0x7fff001fefd8 = v8697;

    // 0x14042ac02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14042ac07;

    // 0x14042ac0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14042ac13;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;
```
