# Devirtualized pseudocode — chain driver_14047b8d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047b8d4` |
| seed | `0x4d819891aacafd1` |
| insns_emulated | `3868` |
| expected_insns | `1190` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d67ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 6520 |
| stmts after lifting | 2475 |
| constant-only writes before fold | 1499 |
| constant-only writes after fold  | 1499 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 837 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x7fff001ff050
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d67ee
```

## CSE common sub-expressions

```
    t1 = (v3085 + v3035)
    t2 = (v2826 - v3924)
    t3 = (v3926 - v3964)
    t4 = (v3979 + v3971)
    t5 = (v3964 + v3924)
    t6 = (v3993 + v3989)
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
   t61 = (v6546 + v6496)
   t62 = (v6675 - v6667)
   t63 = (v6970 - v5892)
   t64 = (v7004 + v6996)
   t65 = (v6667 + v6093)
   t66 = (v7127 - v7175)
   t67 = (v7191 * v7193)
   t68 = (v7209 - v7195)
   t69 = (v7231 + v7233)
   t70 = (v7183 - v7233)
   t71 = (v7253 - v7171)
   t72 = (v7261 - v7195)
   t73 = (v7373 - v7375)
   t74 = (v7377 + v7366)
   t75 = (v7393 - v7375)
   t76 = (v7430 | v7412)
   t77 = (v7444 * v7395)
   t78 = (v7385 - v7446)
   t79 = (v7458 + v7450)
   t80 = (v7446 + v7375)
   t81 = (v7395 - v7446)
   t82 = zext<?>(v7529)
   t83 = zext<?>(v7537)
   t84 = zext<?>(v7552)
   t85 = zext<?>(v7555)
   t86 = zext<?>(v7563)
   t87 = (v7578 >> 0x16)
   t88 = zext<?>(v7587)
   t89 = zext<?>(v7590)
   t90 = zext<?>(v7607)
   t91 = zext<?>(v7610)
   t92 = concat(0x0, (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7662)
   t94 = zext<?>(v7678)
   t95 = zext<?>(v7687)
   t96 = (v7679 << 0x16)
   t97 = (v7527 >> 0x2c)
   t98 = zext<?>(v7725)
   t99 = (0x95a35 + (v7803 + v7805))
  t100 = concat(0x0, (((~(v7797) & ~(v7801)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7861)
  t102 = zext<?>(v7870)
  t103 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7895)
  t105 = zext<?>(v7903)
  t106 = zext<?>(v7911)
  t107 = zext<?>(v7920)
  t108 = zext<?>(v7937)
  t109 = (v7946 & v7702)
  t110 = (v7938 << 0x2c)
  t111 = (v7948 | v7955)
  t112 = (v7989 - v7962)
  t113 = (v7991 * v7982)
  t114 = (v7999 + v7962)
  t115 = (v8097 * v5786)
  t116 = (v8073 + v8099)
  t117 = (v8089 - v8099)
  t118 = (v8081 - v8099)
  t119 = concat(extract<63:8>(v8192), 0x0)
  t120 = (v8190 - v8196)
  t121 = (v8198 * v7982)
  t122 = (v8206 + v8196)
  t123 = (v8447 | v8067)
  t124 = (v8449 * v8439)
  t125 = (v8470 - v8460)
  t126 = (v8427 + v8472)
  t127 = (v8439 - v8494)
  t128 = (v8510 - v8480)
  t129 = (v8752 * v5786)
  t130 = (v8742 - v8760)
  t131 = (v8772 + v8764)
  t132 = (v8794 + v8786)
  t133 = (v8816 + v8808)
  t134 = (v8838 + v8830)
  t135 = (v8860 + v8760)
  t136 = (v8908 + v8900)
  t137 = (v8910 + v7807)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v3087)
  t223 = extract<55:48>(v3087)
  t224 = extract<47:40>(v3087)
  t225 = extract<39:32>(v3087)
  t226 = extract<31:24>(v3087)
  t227 = extract<23:16>(v3087)
  t228 = extract<15:8>(v3087)
  t229 = extract<63:56>(v3924)
  t230 = extract<55:48>(v3924)
  t231 = extract<47:40>(v3924)
  t232 = extract<39:32>(v3924)
  t233 = extract<31:24>(v3924)
  t234 = extract<23:16>(v3924)
  t235 = extract<15:8>(v3924)
  t236 = extract<63:56>(v3947)
  t237 = extract<55:48>(v3947)
  t238 = extract<47:40>(v3947)
  t239 = extract<39:32>(v3947)
  t240 = extract<31:24>(v3947)
  t241 = extract<23:16>(v3947)
  t242 = extract<15:8>(v3947)
  t243 = extract<63:56>(v4001)
  t244 = extract<55:48>(v4001)
  t245 = extract<47:40>(v4001)
  t246 = extract<39:32>(v4001)
  t247 = extract<31:24>(v4001)
  t248 = extract<23:16>(v4001)
  t249 = extract<15:8>(v4001)
  t250 = extract<63:56>(v5397)
  t251 = extract<55:48>(v5397)
  t252 = extract<47:40>(v5397)
  t253 = extract<39:32>(v5397)
  t254 = extract<31:24>(v5397)
  t255 = extract<23:16>(v5397)
  t256 = extract<15:8>(v5397)
  t257 = (extract<31:0>(v5743) & 0x1)
  t258 = extract<63:56>(v5786)
  t259 = extract<55:48>(v5786)
  t260 = extract<47:40>(v5786)
  t261 = extract<39:32>(v5786)
  t262 = extract<31:24>(v5785)
  t263 = extract<23:16>(v5785)
  t264 = extract<15:8>(v5785)
  t265 = extract<63:56>(v6108)
  t266 = extract<55:48>(v6108)
  t267 = extract<47:40>(v6108)
  t268 = extract<39:32>(v6108)
  t269 = extract<31:24>(v6108)
  t270 = extract<23:16>(v6108)
  t271 = extract<15:8>(v6108)
  t272 = extract<63:56>(v6121)
  t273 = extract<55:48>(v6121)
  t274 = extract<47:40>(v6121)
  t275 = extract<39:32>(v6121)
  t276 = extract<31:24>(v6121)
  t277 = extract<23:16>(v6121)
  t278 = extract<15:8>(v6121)
  t279 = extract<63:56>(v6134)
  t280 = extract<55:48>(v6134)
  t281 = extract<47:40>(v6134)
  t282 = extract<39:32>(v6134)
  t283 = extract<31:24>(v6134)
  t284 = extract<23:16>(v6134)
  t285 = extract<15:8>(v6134)
  t286 = extract<63:56>(v6147)
  t287 = extract<55:48>(v6147)
  t288 = extract<47:40>(v6147)
  t289 = extract<39:32>(v6147)
  t290 = extract<31:24>(v6147)
  t291 = extract<23:16>(v6147)
  t292 = extract<15:8>(v6147)
  t293 = extract<63:56>(v6160)
  t294 = extract<55:48>(v6160)
  t295 = extract<47:40>(v6160)
  t296 = extract<39:32>(v6160)
  t297 = extract<31:24>(v6160)
  t298 = extract<23:16>(v6160)
  t299 = extract<15:8>(v6160)
  t300 = extract<63:56>(v6173)
  t301 = extract<55:48>(v6173)
  t302 = extract<47:40>(v6173)
  t303 = extract<39:32>(v6173)
  t304 = extract<31:24>(v6173)
  t305 = extract<23:16>(v6173)
  t306 = extract<15:8>(v6173)
  t307 = extract<63:56>(v6212)
  t308 = extract<55:48>(v6212)
  t309 = extract<47:40>(v6212)
  t310 = extract<39:32>(v6212)
  t311 = extract<31:24>(v6212)
  t312 = extract<23:16>(v6212)
  t313 = extract<15:8>(v6212)
  t314 = extract<63:56>(v7059)
  t315 = extract<55:48>(v7059)
  t316 = extract<47:40>(v7059)
  t317 = extract<39:32>(v7059)
  t318 = extract<31:24>(v7059)
  t319 = extract<23:16>(v7059)
  t320 = extract<15:8>(v7059)
  t321 = extract<63:56>(v7412)
  t322 = extract<55:48>(v7412)
  t323 = extract<47:40>(v7412)
  t324 = extract<39:32>(v7412)
  t325 = extract<63:56>(v7504)
  t326 = extract<55:48>(v7504)
  t327 = extract<47:40>(v7504)
  t328 = extract<39:32>(v7504)
  t329 = extract<31:24>(v7504)
  t330 = extract<23:16>(v7504)
  t331 = extract<15:8>(v7504)
  t332 = extract<31:0>(v7527)
  t333 = (v7552 & 0x3fffff)
  t334 = (v7537 & 0x3fffff)
  t335 = extract<31:0>(v7580)
  t336 = (v7587 & 0x3fffff)
  t337 = -(v7563)
  t338 = (v7607 & 0x3fffff)
  t339 = -(extract<31:0>(v7650))
  t340 = (0x3fffff & v7678)
  t341 = extract<31:0>(v7716)
  t342 = (v7687 - v7662)
  t343 = extract<63:56>(v7807)
  t344 = extract<55:48>(v7807)
  t345 = extract<47:40>(v7807)
  t346 = extract<39:32>(v7807)
  t347 = extract<31:24>(v7807)
  t348 = extract<23:16>(v7807)
  t349 = extract<15:8>(v7807)
  t350 = extract<63:56>(v7356)
  t351 = extract<55:48>(v7356)
  t352 = extract<47:40>(v7356)
  t353 = extract<39:32>(v7356)
  t354 = extract<31:24>(v7356)
  t355 = extract<23:16>(v7356)
  t356 = extract<15:8>(v7356)
  t357 = extract<63:56>(v7844)
  t358 = extract<55:48>(v7844)
  t359 = extract<47:40>(v7844)
  t360 = extract<39:32>(v7844)
  t361 = extract<31:24>(v7844)
  t362 = extract<23:16>(v7844)
  t363 = extract<15:8>(v7844)
  t364 = (v7610 + extract<31:0>(v7650))
  t365 = -(v7861)
  t366 = (v7870 & 0x3fffff)
  t367 = (extract<31:0>(v7893) & extract<31:0>(v7650))
  t368 = (v7895 | extract<31:0>(v7859))
  t369 = (v7903 + v7725)
  t370 = (v7920 - v7911)
  t371 = extract<63:56>(v8003)
  t372 = extract<55:48>(v8003)
  t373 = extract<47:40>(v8003)
  t374 = extract<39:32>(v8003)
  t375 = extract<31:24>(v8003)
  t376 = extract<23:16>(v8003)
  t377 = extract<15:8>(v8003)
  t378 = extract<63:56>(v8171)
  t379 = extract<55:48>(v8171)
  t380 = extract<47:40>(v8171)
  t381 = extract<39:32>(v8171)
  t382 = extract<31:24>(v8171)
  t383 = extract<23:16>(v8171)
  t384 = extract<15:8>(v8171)
  t385 = extract<63:56>(v8210)
  t386 = extract<55:48>(v8210)
  t387 = extract<47:40>(v8210)
  t388 = extract<39:32>(v8210)
  t389 = extract<31:24>(v8210)
  t390 = extract<23:16>(v8210)
  t391 = extract<15:8>(v8210)
  t392 = extract<63:56>(v8592)
  t393 = extract<55:48>(v8592)
  t394 = extract<47:40>(v8592)
  t395 = extract<39:32>(v8592)
  t396 = extract<31:24>(v8592)
  t397 = extract<23:16>(v8592)
  t398 = extract<15:8>(v8592)
  t399 = extract<7:0>(v8984)
  t400 = (0x2 * extract<7:0>(v8984))
  t401 = (0x3 * extract<7:0>(v8984))
  t402 = (0x4 * extract<7:0>(v8984))
  t403 = (0x5 * extract<7:0>(v8984))
  t404 = (0x6 * extract<7:0>(v8984))
  t405 = (0x7 * extract<7:0>(v8984))
  t406 = (0x8 * extract<7:0>(v8984))
  t407 = (0x9 * extract<7:0>(v8984))
  t408 = (0xa * extract<7:0>(v8984))
  t409 = (0xb * extract<7:0>(v8984))
  t410 = (0xc * extract<7:0>(v8984))
  t411 = (0xd * extract<7:0>(v8984))
  t412 = (0xe * extract<7:0>(v8984))
  t413 = (0xf * extract<7:0>(v8984))
  t414 = (0x10 * extract<7:0>(v8984))
  t415 = (0x11 * extract<7:0>(v8984))
  t416 = (0x12 * extract<7:0>(v8984))
  t417 = (0x13 * extract<7:0>(v8984))
  t418 = (0x14 * extract<7:0>(v8984))
  t419 = (0x15 * extract<7:0>(v8984))
  t420 = (0x16 * extract<7:0>(v8984))
  t421 = (0x17 * extract<7:0>(v8984))
  t422 = (0x18 * extract<7:0>(v8984))
  t423 = (0x19 * extract<7:0>(v8984))
  t424 = (0x1a * extract<7:0>(v8984))
  t425 = (0x1b * extract<7:0>(v8984))
  t426 = (0x1c * extract<7:0>(v8984))
  t427 = (0x1d * extract<7:0>(v8984))
  t428 = (0x1e * extract<7:0>(v8984))
  t429 = (0x1f * extract<7:0>(v8984))
  t430 = (0x20 * extract<7:0>(v8984))
  t431 = (0x21 * extract<7:0>(v8984))
  t432 = (0x22 * extract<7:0>(v8984))
  t433 = (0x23 * extract<7:0>(v8984))
  t434 = (0x24 * extract<7:0>(v8984))
  t435 = (0x25 * extract<7:0>(v8984))
  t436 = (0x26 * extract<7:0>(v8984))
  t437 = (0x27 * extract<7:0>(v8984))
  t438 = (0x28 * extract<7:0>(v8984))
  t439 = (0x29 * extract<7:0>(v8984))
  t440 = (0x2a * extract<7:0>(v8984))
  t441 = (0x2b * extract<7:0>(v8984))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a048c6: mov rax, qword ptr [r12]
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

    // 0x141051db2: mov rsi, rdx
    rsi = v3202;

    // 0x141051dcb: mov r8, rdx
    r8 = v3236;

    // 0x141051de2: sub rcx, rsi
    rcx = v3260;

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

    // 0x141051f88: imul rax, rcx
    rax = v3849;

    // 0x141051f9d: mov rax, qword ptr [rbp - 0x78]
    rax = v3202;

    // 0x141051fa1: add rax, r9
    rax = v2826;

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

    // 0x141052063: mov r9, rdx
    r9 = v3830;

    // 0x141052069: sub rax, rcx
    rax = v4110;

    // 0x141052079: mov rax, qword ptr [rsi + 0xa8]
    rax = v2315;

    // 0x141052087: add r8, rcx
    r8 = v4149;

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

    // 0x14105228b: mov rax, qword ptr [rbp - 0x68]
    rax = v3087;

    // 0x14105228f: sub rax, rcx
    rax = v4959;

    // 0x141052292: sub rax, rdx
    rax = t7;

    // 0x141052295: mov rsi, rax
    rsi = v4969;

    // 0x14105229c: add rdx, rcx
    rdx = v4979;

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
    rdx = v6475;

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
    r8 = t61;

    // 0x141052835: mov rdi, rbx
    rdi = v6506;

    // 0x141052838: xor rdi, rdx
    rdi = v6567;

    // 0x14105283f: mov rcx, rdi
    rcx = v6578;

    // 0x141052846: mov r9, rdi
    r9 = v6578;

    // 0x14105287a: add r11, r15
    r11 = v5892;

    // 0x141052887: sub rsi, r11
    rsi = t62;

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
    rax = t63;

    // 0x1410529a3: sub rax, qword ptr [rbp - 0xd8]
    rax = v6972;

    // 0x1410529aa: sub rax, r8
    rax = v6980;

    // 0x1410529ad: sub rax, rsi
    rax = v6988;

    // 0x1410529ba: add rcx, rax
    rcx = t64;

    // 0x1410529bd: add r11, qword ptr [rbp - 0x70]
    r11 = t65;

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
    r12 = t66;

    // 0x141052a3c: mov rsi, r12
    rsi = v7183;

    // 0x141052a3f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5786;

    // 0x141052a43: imul rsi, r14
    rsi = t67;

    // 0x141052a47: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5030;

    // 0x141052a4e: sub r8, rdx
    r8 = v7199;

    // 0x141052a54: sub r8, rsi
    r8 = t68;

    // 0x141052a57: mov r15, qword ptr [rbp - 0x48]
    r15 = v5983;

    // 0x141052a5f: lea rcx, [rdx + rax]
    rcx = v7171;

    // 0x141052a63: lea rdi, [rsi + r8]
    rdi = v7195;

    // 0x141052a67: add rcx, rdi
    rcx = t69;

    // 0x141052a6a: sub r12, rdi
    r12 = t70;

    // 0x141052a6d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5397;

    // 0x141052a74: sub rdi, rdx
    rdi = v7251;

    // 0x141052a77: sub rdi, rax
    rdi = t71;

    // 0x141052a7a: sub rdi, rsi
    rdi = t72;

    // 0x141052a7d: sub rdi, r8
    rdi = v7269;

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
    rcx = t73;

    // 0x141052ace: add rcx, rax
    rcx = t74;

    // 0x141052ad1: mov r8, qword ptr [rbp - 0x18]
    r8 = v6108;

    // 0x141052ad5: sub r8, r11
    r8 = t75;

    // 0x141052ad8: mov r10, rbx
    r10 = v7169;

    // 0x141052adb: or r10, r15
    r10 = v7403;

    // 0x141052ade: or r14, r9
    r14 = v7193;

    // 0x141052ae8: or r10, rdx
    r10 = v7405;

    // 0x141052aeb: or r10, r14
    r10 = t76;

    // 0x141052aee: mov rax, r10
    rax = v7437;

    // 0x141052af1: imul rax, r8
    rax = t77;

    // 0x141052af5: sub rcx, rax
    rcx = t78;

    // 0x141052b02: add rdx, rcx
    rdx = t79;

    // 0x141052b05: lea rcx, [rax + r11]
    rcx = t80;

    // 0x141052b09: sub r8, rax
    r8 = t81;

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
    rax = t82;

    // 0x141052b35: lea r9d, [r14 + r15]
    r9 = t83;

    // 0x141052b39: mov ecx, r9d
    rcx = t83;

    // 0x141052b44: mov edi, r15d
    rdi = t84;

    // 0x141052b47: and edi, esi
    rdi = t85;

    // 0x141052b49: and ecx, esi
    rcx = t86;

    // 0x141052b4e: mov r11, r15
    r11 = v7527;

    // 0x141052b51: shr r11, 0x16
    r11 = t87;

    // 0x141052b55: mov ebx, r11d
    rbx = t88;

    // 0x141052b58: and ebx, esi
    rbx = t89;

    // 0x141052b5a: mov r8, r14
    r8 = v7523;

    // 0x141052b61: lea eax, [r8 + r11]
    rax = t90;

    // 0x141052b65: or r11d, r8d
    r11 = t91;

    // 0x141052b75: seta r13b
    r13 = t92;

    // 0x141052b79: add eax, edx
    rax = t90;

    // 0x141052b7b: mov ecx, eax
    rcx = t90;

    // 0x141052b7d: and ecx, esi
    rcx = t93;

    // 0x141052b82: sub eax, r13d
    rax = t94;

    // 0x141052b85: and esi, eax
    rsi = t95;

    // 0x141052b87: shl rax, 0x16
    rax = t96;

    // 0x141052b8b: or r9, rax
    r9 = v7695;

    // 0x141052b92: shr r15, 0x2c
    r15 = t97;

    // 0x141052b99: or edi, r15d
    rdi = t98;

    // 0x141052bc4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7059;

    // 0x141052bcb: lea rdx, [r8 + rcx + 0x95a35]
    rdx = t99;

    // 0x141052bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141052be5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7504;

    // 0x141052bed: mov r12, rcx
    r12 = v7820;

    // 0x141052bf0: seta al
    rax = t100;

    // 0x141052bf3: add r11d, r13d
    r11 = t101;

    // 0x141052bf6: neg r11d
    r11 = t102;

    // 0x141052c02: sete cl
    rcx = t103;

    // 0x141052c05: and ecx, r13d
    rcx = t104;

    // 0x141052c08: or ecx, eax
    rcx = t105;

    // 0x141052c0a: add ecx, edi
    rcx = t106;

    // 0x141052c0c: add r14d, r15d
    r14 = t107;

    // 0x141052c0f: add r14d, ebx
    r14 = t107;

    // 0x141052c12: sub r14d, ecx
    r14 = t108;

    // 0x141052c1f: and rcx, r9
    rcx = t109;

    // 0x141052c22: shl r14, 0x2c
    r14 = t110;

    // 0x141052c26: or rcx, r14
    rcx = t111;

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
    rdx = t112;

    // 0x141052c44: imul rdx, rax
    rdx = t113;

    // 0x141052c48: add rdx, rcx
    rdx = t114;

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
    r9 = t115;

    // 0x141052caa: add rdx, r9
    rdx = t116;

    // 0x141052cad: sub rcx, r9
    rcx = t117;

    // 0x141052cb0: sub rdi, r9
    rdi = t118;

    // 0x141052cb3: mov r14, qword ptr [rbp - 0x48]
    r14 = v5983;

    // 0x141052cbb: add rdx, rcx
    rdx = v8103;

    // 0x141052cbe: sub rdi, rcx
    rdi = v8119;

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
    rcx = t119;

    // 0x141052cec: sub rdx, rcx
    rdx = t120;

    // 0x141052cef: imul rdx, rax
    rdx = t121;

    // 0x141052cf3: add rdx, rcx
    rdx = t122;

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

    // 0x141052d70: mul rcx
    rax = v8235;

    // 0x141052d73: imul rcx, r10
    rcx = v8247;

    // 0x141052d77: add rcx, rdx
    rcx = v8366;

    // 0x141052daa: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6212;

    // 0x141052db1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6256;

    // 0x141052db8: sub rdi, rdx
    rdi = v8435;

    // 0x141052dbb: mov rax, qword ptr [rbp - 0xb0]
    rax = v7412;

    // 0x141052dc2: or rax, r15
    rax = t123;

    // 0x141052dc5: imul rax, rdi
    rax = t124;

    // 0x141052dc9: add rdx, rax
    rdx = v8456;

    // 0x141052dcc: mov r10, rax
    r10 = v8456;

    // 0x141052dcf: mov rax, qword ptr [rbp - 0x78]
    rax = v4136;

    // 0x141052dd3: sub rax, rdx
    rax = t125;

    // 0x141052dd6: mov r9, rdx
    r9 = v8460;

    // 0x141052dd9: add rcx, rax
    rcx = t126;

    // 0x141052de0: add r10, rcx
    r10 = v8468;

    // 0x141052de3: sub rdi, r10
    rdi = t127;

    // 0x141052de6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6147;

    // 0x141052ded: sub rdx, r9
    rdx = t128;

    // 0x141052df0: lea rax, [r9 + rcx]
    rax = v8480;

    // 0x141052df4: sub rdx, rcx
    rdx = v8512;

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
    rdx = t129;

    // 0x141052ecc: sub rcx, rdx
    rcx = t130;

    // 0x141052ed9: add rdi, rcx
    rdi = t131;

    // 0x141052ee0: sub rcx, rdi
    rcx = v8764;

    // 0x141052eed: add r9, rcx
    r9 = t132;

    // 0x141052ef4: sub rcx, r9
    rcx = v8786;

    // 0x141052f01: add r10, rcx
    r10 = t133;

    // 0x141052f08: sub rcx, r10
    rcx = v8808;

    // 0x141052f15: add r11, rcx
    r11 = t134;

    // 0x141052f1c: add r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x141052f26: add r8, rdx
    r8 = t135;

    // 0x141052f29: add r8, rdi
    r8 = v8868;

    // 0x141052f2c: add r8, r9
    r8 = v8876;

    // 0x141052f2f: add r8, r10
    r8 = v8884;

    // 0x141052f32: add r8, r11
    r8 = v8892;

    // 0x141052f3f: add rax, r8
    rax = t136;

    // 0x141052f42: add rax, qword ptr [rbp - 0x10]
    rax = t137;

    // 0x141052f4d: pop rbp
    rbp = v2057;

    // 0x1403b4110: mov rsp, r12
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

    // 0x1403b4120: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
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

    // 0x14047b8eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a048d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a048e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141051c4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141051c80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x10e8d5623d3931ce;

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
    *(uint8_t*)0x7fff001fedcf = t222;
    *(uint8_t*)0x7fff001fedce = t223;
    *(uint8_t*)0x7fff001fedcd = t224;
    *(uint8_t*)0x7fff001fedcc = t225;
    *(uint8_t*)0x7fff001fedcb = t226;
    *(uint8_t*)0x7fff001fedca = t227;
    *(uint8_t*)0x7fff001fedc9 = t228;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x141051d61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa39b739115583339;

    // 0x141051d64: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141051d74: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa39b73911558333a;

    // 0x141051d7a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x32;
    *(uint8_t*)0x7fff001fedb6 = 0x6b;
    *(uint8_t*)0x7fff001fedb5 = 0x28;
    *(uint8_t*)0x7fff001fedb4 = 0x36;
    *(uint8_t*)0x7fff001fedb3 = 0x5d;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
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
    *(bytes<0>*)<sym> = 0x6d8ac6d3fec4de4c;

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
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v3903;

    // 0x141051fbc: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t229;
    *(uint8_t*)0x7fff001fed8e = t230;
    *(uint8_t*)0x7fff001fed8d = t231;
    *(uint8_t*)0x7fff001fed8c = t232;
    *(uint8_t*)0x7fff001fed8b = t233;
    *(uint8_t*)0x7fff001fed8a = t234;
    *(uint8_t*)0x7fff001fed89 = t235;
    *(uint64_t*)0x7fff001fed88 = v3924;

    // 0x141051fca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t236;
    *(uint8_t*)0x7fff001fed86 = t237;
    *(uint8_t*)0x7fff001fed85 = t238;
    *(uint8_t*)0x7fff001fed84 = t239;
    *(uint8_t*)0x7fff001fed83 = t240;
    *(uint8_t*)0x7fff001fed82 = t241;
    *(uint8_t*)0x7fff001fed81 = t242;
    *(uint64_t*)0x7fff001fed80 = v3947;

    // 0x141051ff8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t243;
    *(uint8_t*)0x7fff001fed6e = t244;
    *(uint8_t*)0x7fff001fed6d = t245;
    *(uint8_t*)0x7fff001fed6c = t246;
    *(uint8_t*)0x7fff001fed6b = t247;
    *(uint8_t*)0x7fff001fed6a = t248;
    *(uint8_t*)0x7fff001fed69 = t249;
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
    *(uint8_t*)0x7fff001fed1f = 0x19;
    *(uint8_t*)0x7fff001fed1e = 0x9;
    *(uint8_t*)0x7fff001fed1d = 0xb7;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0xc3;
    *(uint8_t*)0x7fff001fed19 = 0x4f;
    *(uint64_t*)0x7fff001fed18 = v4301;

    // 0x141052108: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x94;
    *(uint8_t*)0x7fff001fee2a = 0xfe;
    *(uint8_t*)0x7fff001fee29 = 0xa6;
    *(uint32_t*)0x7fff001fee28 = 0x94fea6ab;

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
    *(uint8_t*)0x7fff001fed2f = 0x2;
    *(uint8_t*)0x7fff001fed2e = 0x10;
    *(uint8_t*)0x7fff001fed2d = 0x1b;
    *(uint8_t*)0x7fff001fed2c = 0x73;
    *(uint8_t*)0x7fff001fed2b = 0xc4;
    *(uint8_t*)0x7fff001fed2a = 0x9d;
    *(uint8_t*)0x7fff001fed29 = 0x53;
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
    *(uint8_t*)0x7fff001fed4f = t250;
    *(uint8_t*)0x7fff001fed4e = t251;
    *(uint8_t*)0x7fff001fed4d = t252;
    *(uint8_t*)0x7fff001fed4c = t253;
    *(uint8_t*)0x7fff001fed4b = t254;
    *(uint8_t*)0x7fff001fed4a = t255;
    *(uint8_t*)0x7fff001fed49 = t256;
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
    *(bytes<0>*)<sym> = t257;

    // 0x14105254f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t258;
    *(uint8_t*)0x7fff001fee0e = t259;
    *(uint8_t*)0x7fff001fee0d = t260;
    *(uint8_t*)0x7fff001fee0c = t261;
    *(uint8_t*)0x7fff001fee0b = t262;
    *(uint8_t*)0x7fff001fee0a = t263;
    *(uint8_t*)0x7fff001fee09 = t264;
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
    *(uint8_t*)0x7fff001fee1f = t265;
    *(uint8_t*)0x7fff001fee1e = t266;
    *(uint8_t*)0x7fff001fee1d = t267;
    *(uint8_t*)0x7fff001fee1c = t268;
    *(uint8_t*)0x7fff001fee1b = t269;
    *(uint8_t*)0x7fff001fee1a = t270;
    *(uint8_t*)0x7fff001fee19 = t271;
    *(uint64_t*)0x7fff001fee18 = v6108;

    // 0x141052664: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t272;
    *(uint8_t*)0x7fff001fed3e = t273;
    *(uint8_t*)0x7fff001fed3d = t274;
    *(uint8_t*)0x7fff001fed3c = t275;
    *(uint8_t*)0x7fff001fed3b = t276;
    *(uint8_t*)0x7fff001fed3a = t277;
    *(uint8_t*)0x7fff001fed39 = t278;
    *(uint64_t*)0x7fff001fed38 = v6121;

    // 0x141052672: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t279;
    *(uint8_t*)0x7fff001fed36 = t280;
    *(uint8_t*)0x7fff001fed35 = t281;
    *(uint8_t*)0x7fff001fed34 = t282;
    *(uint8_t*)0x7fff001fed33 = t283;
    *(uint8_t*)0x7fff001fed32 = t284;
    *(uint8_t*)0x7fff001fed31 = t285;
    *(uint64_t*)0x7fff001fed30 = v6134;

    // 0x141052680: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t286;
    *(uint8_t*)0x7fff001fecf6 = t287;
    *(uint8_t*)0x7fff001fecf5 = t288;
    *(uint8_t*)0x7fff001fecf4 = t289;
    *(uint8_t*)0x7fff001fecf3 = t290;
    *(uint8_t*)0x7fff001fecf2 = t291;
    *(uint8_t*)0x7fff001fecf1 = t292;
    *(uint64_t*)0x7fff001fecf0 = v6147;

    // 0x14105268e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t293;
    *(uint8_t*)0x7fff001fed26 = t294;
    *(uint8_t*)0x7fff001fed25 = t295;
    *(uint8_t*)0x7fff001fed24 = t296;
    *(uint8_t*)0x7fff001fed23 = t297;
    *(uint8_t*)0x7fff001fed22 = t298;
    *(uint8_t*)0x7fff001fed21 = t299;
    *(uint64_t*)0x7fff001fed20 = v6160;

    // 0x14105269c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t300;
    *(uint8_t*)0x7fff001fed46 = t301;
    *(uint8_t*)0x7fff001fed45 = t302;
    *(uint8_t*)0x7fff001fed44 = t303;
    *(uint8_t*)0x7fff001fed43 = t304;
    *(uint8_t*)0x7fff001fed42 = t305;
    *(uint8_t*)0x7fff001fed41 = t306;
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
    *(uint8_t*)0x7fff001fecff = t307;
    *(uint8_t*)0x7fff001fecfe = t308;
    *(uint8_t*)0x7fff001fecfd = t309;
    *(uint8_t*)0x7fff001fecfc = t310;
    *(uint8_t*)0x7fff001fecfb = t311;
    *(uint8_t*)0x7fff001fecfa = t312;
    *(uint8_t*)0x7fff001fecf9 = t313;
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
    *(uint64_t*)0x7fff001fecc0 = v6330;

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
    *(uint8_t*)0x7fff001fecc7 = 0x19;
    *(uint8_t*)0x7fff001fecc6 = 0x9;
    *(uint8_t*)0x7fff001fecc5 = 0xb7;
    *(uint8_t*)0x7fff001fecc4 = 0x22;
    *(uint128_t*)0x7fff001fecc0 = 0x1909b722f2c34f59;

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
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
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
    *(uint8_t*)0x7fff001fecc3 = 0x94;
    *(uint8_t*)0x7fff001fecc2 = 0xfe;
    *(uint8_t*)0x7fff001fecc1 = 0xa6;
    *(uint32_t*)0x7fff001fecc0 = 0x94fea6ab;

    // 0x1410528fe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3aef20a4762497c3;

    // 0x141052946: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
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
    *(uint8_t*)0x7fff001fed8f = t314;
    *(uint8_t*)0x7fff001fed8e = t315;
    *(uint8_t*)0x7fff001fed8d = t316;
    *(uint8_t*)0x7fff001fed8c = t317;
    *(uint8_t*)0x7fff001fed8b = t318;
    *(uint8_t*)0x7fff001fed8a = t319;
    *(uint8_t*)0x7fff001fed89 = t320;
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
    *(uint8_t*)0x7fff001fed87 = t321;
    *(uint8_t*)0x7fff001fed86 = t322;
    *(uint8_t*)0x7fff001fed85 = t323;
    *(uint8_t*)0x7fff001fed84 = t324;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v7412;

    // 0x141052b20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t325;
    *(uint8_t*)0x7fff001fee1e = t326;
    *(uint8_t*)0x7fff001fee1d = t327;
    *(uint8_t*)0x7fff001fee1c = t328;
    *(uint8_t*)0x7fff001fee1b = t329;
    *(uint8_t*)0x7fff001fee1a = t330;
    *(uint8_t*)0x7fff001fee19 = t331;
    *(uint64_t*)0x7fff001fee18 = v7504;

    // 0x141052b32: or eax, r15d
    *(bytes<0>*)<sym> = t332;

    // 0x141052b35: lea r9d, [r14 + r15]
    *(bytes<0>*)<sym> = t332;

    // 0x141052b44: mov edi, r15d
    *(bytes<0>*)<sym> = t332;

    // 0x141052b47: and edi, esi
    *(bytes<0>*)<sym> = t333;

    // 0x141052b49: and ecx, esi
    *(bytes<0>*)<sym> = t334;

    // 0x141052b55: mov ebx, r11d
    *(bytes<0>*)<sym> = t335;

    // 0x141052b58: and ebx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x141052b61: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t335;

    // 0x141052b65: or r11d, r8d
    *(bytes<0>*)<sym> = t335;

    // 0x141052b6a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052b72: cmp r9d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x141052b7d: and ecx, esi
    *(bytes<0>*)<sym> = t338;

    // 0x141052b82: sub eax, r13d
    *(bytes<0>*)<sym> = t339;

    // 0x141052b85: and esi, eax
    *(bytes<0>*)<sym> = t340;

    // 0x141052b99: or edi, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x141052b9e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052ba8: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052bb8: cmp esi, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x141052bd3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v7807;

    // 0x141052bde: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v7807;

    // 0x141052be1: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v7356;

    // 0x141052be9: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v7844;

    // 0x141052bf3: add r11d, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x141052bf6: neg r11d
    *(bytes<0>*)<sym> = t365;

    // 0x141052bfb: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t366;

    // 0x141052c05: and ecx, r13d
    *(bytes<0>*)<sym> = t367;

    // 0x141052c08: or ecx, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141052c0a: add ecx, edi
    *(bytes<0>*)<sym> = t369;

    // 0x141052c0c: add r14d, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x141052c12: sub r14d, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x141052c4b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v8003;

    // 0x141052cd5: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v8171;

    // 0x141052cf6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x1403b4113: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4118;

    // 0x1403b4120: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4124;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t399;
    *(uint8_t*)0x2101b73c49d537c = t399;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t400;
    *(uint8_t*)0x2101b73c49d537c = t400;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t401;
    *(uint8_t*)0x2101b73c49d537c = t401;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t402;
    *(uint8_t*)0x2101b73c49d537c = t402;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t403;
    *(uint8_t*)0x2101b73c49d537c = t403;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t404;
    *(uint8_t*)0x2101b73c49d537c = t404;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t405;
    *(uint8_t*)0x2101b73c49d537c = t405;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t406;
    *(uint8_t*)0x2101b73c49d537c = t406;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t407;
    *(uint8_t*)0x2101b73c49d537c = t407;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t408;
    *(uint8_t*)0x2101b73c49d537c = t408;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t409;
    *(uint8_t*)0x2101b73c49d537c = t409;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t410;
    *(uint8_t*)0x2101b73c49d537c = t410;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t411;
    *(uint8_t*)0x2101b73c49d537c = t411;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t412;
    *(uint8_t*)0x2101b73c49d537c = t412;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t413;
    *(uint8_t*)0x2101b73c49d537c = t413;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t414;
    *(uint8_t*)0x2101b73c49d537c = t414;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t415;
    *(uint8_t*)0x2101b73c49d537c = t415;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t416;
    *(uint8_t*)0x2101b73c49d537c = t416;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t417;
    *(uint8_t*)0x2101b73c49d537c = t417;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t418;
    *(uint8_t*)0x2101b73c49d537c = t418;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t419;
    *(uint8_t*)0x2101b73c49d537c = t419;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t420;
    *(uint8_t*)0x2101b73c49d537c = t420;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t421;
    *(uint8_t*)0x2101b73c49d537c = t421;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t422;
    *(uint8_t*)0x2101b73c49d537c = t422;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t423;
    *(uint8_t*)0x2101b73c49d537c = t423;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t424;
    *(uint8_t*)0x2101b73c49d537c = t424;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t425;
    *(uint8_t*)0x2101b73c49d537c = t425;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t426;
    *(uint8_t*)0x2101b73c49d537c = t426;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t427;
    *(uint8_t*)0x2101b73c49d537c = t427;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t428;
    *(uint8_t*)0x2101b73c49d537c = t428;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t429;
    *(uint8_t*)0x2101b73c49d537c = t429;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t430;
    *(uint8_t*)0x2101b73c49d537c = t430;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t431;
    *(uint8_t*)0x2101b73c49d537c = t431;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t432;
    *(uint8_t*)0x2101b73c49d537c = t432;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t433;
    *(uint8_t*)0x2101b73c49d537c = t433;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t434;
    *(uint8_t*)0x2101b73c49d537c = t434;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t435;
    *(uint8_t*)0x2101b73c49d537c = t435;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t436;
    *(uint8_t*)0x2101b73c49d537c = t436;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t437;
    *(uint8_t*)0x2101b73c49d537c = t437;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t438;
    *(uint8_t*)0x2101b73c49d537c = t438;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t439;
    *(uint8_t*)0x2101b73c49d537c = t439;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t440;
    *(uint8_t*)0x2101b73c49d537c = t440;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t441;
    *(uint8_t*)0x2101b73c49d537c = t441;
```
