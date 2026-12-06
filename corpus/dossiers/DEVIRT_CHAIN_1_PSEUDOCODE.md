# Devirtualized pseudocode — chain 1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038d5d0` |
| seed | `0x56024adbd274fa1d` |
| insns_emulated | `5000` |
| expected_insns | `907` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd26546` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 9099 |
| stmts after lifting | 2096 |
| constant-only writes before fold | 1101 |
| constant-only writes after fold  | 1101 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rbx = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   rsi = 0x0
   rdi = 0x0
   rbp = 0x0
   rsp = 0x7fff001fefa8
    r8 = 0x0
    r9 = 0x17d7a31d5cd24612
   r10 = 0x0
   r11 = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   r14 = 0x0
   r15 = 0x0
   rip = 0x17d7a31d5cd26548
```

## CSE common sub-expressions

```
    t1 = (v2870 & v2857)
    t2 = (v2879 & v2844)
    t3 = (v2844 >> 0x25)
    t4 = (v2970 & v2857)
    t5 = (v3027 >> 0x21)
    t6 = (v3050 >> 0x22)
    t7 = zext<?>(v3069)
    t8 = (v2996 & v2857)
    t9 = (v3093 << 0x22)
   t10 = (v3078 - v3108)
   t11 = (v3110 + v3101)
   t12 = (v4470 ^ v4468)
   t13 = (v4472 * v4468)
   t14 = (v4483 >> 0x3c)
   t15 = (v4509 >> 0x2)
   t16 = zext<?>(v4520)
   t17 = (v4513 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t18 = (v4523 ^ v4479)
   t19 = (v4539 ^ v4537)
   t20 = (v4541 * v4537)
   t21 = (v4552 >> 0x3c)
   t22 = (v4561 >> 0x2)
   t23 = zext<?>(v4572)
   t24 = (v4565 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t25 = (v4530 * v4468)
   t26 = (v4575 ^ v4548)
   t27 = (v4586 * v4537)
   t28 = (v4593 ^ v4582)
   t29 = (v4606 ^ v4604)
   t30 = (v4608 * v4604)
   t31 = (v4619 >> 0x3c)
   t32 = (v4628 >> 0x2)
   t33 = zext<?>(v4639)
   t34 = (v4632 >> (zext<64>(extract<7:0>(v4621)) & 0x3f))
   t35 = (v4649 + v4597)
   t36 = (v4642 ^ v4615)
   t37 = (v4659 * v4604)
   t38 = (v4666 ^ v4582)
   t39 = (v4679 ^ v4677)
   t40 = (v4681 * v4677)
   t41 = (v4692 >> 0x3c)
   t42 = (v4701 >> 0x2)
   t43 = zext<?>(v4712)
   t44 = (v4705 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t45 = (v4722 ^ v4670)
   t46 = (v4715 ^ v4688)
   t47 = (v4731 * v4677)
   t48 = (v4738 ^ v4582)
   t49 = (v4749 ^ v4742)
   t50 = (v4751 | v4724)
   t51 = concat(0x0, ((v4770 == 1) ? 0x1 : 0x0))
   t52 = (v4776 ^ v4774)
   t53 = (v4778 * v4774)
   t54 = (v4789 >> 0x3c)
   t55 = (v4798 >> 0x2)
   t56 = zext<?>(v4809)
   t57 = (v4802 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t58 = (v4812 ^ v4785)
   t59 = (v4819 * v4774)
   t60 = (v4826 ^ v4582)
   t61 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4851)
   t63 = (v4651 * v4859)
   t64 = (v5175 - v5149)
   t65 = (v5185 + v5149)
   t66 = (v5324 - v5316)
   t67 = (v5334 + v5326)
   t68 = (v5348 - v5316)
   t69 = (v5350 - v5344)
   t70 = (v5368 ^ v5366)
   t71 = (v5370 * v5366)
   t72 = (v5381 >> 0x3c)
   t73 = (v5407 >> 0x20)
   t74 = zext<?>(v5418)
   t75 = (v5411 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t76 = (v5421 ^ v5377)
   t77 = (v5428 * v5366)
   t78 = (v5441 ^ v5439)
   t79 = (v5443 * v5439)
   t80 = (v5454 >> 0x3c)
   t81 = (v5463 >> 0x20)
   t82 = zext<?>(v5474)
   t83 = (v5467 >> (zext<64>(extract<7:0>(v5456)) & 0x3f))
   t84 = (v5477 ^ v5450)
   t85 = (v5484 * v5439)
   t86 = (v5435 ^ v5491)
   t87 = (v5502 ^ v5495)
   t88 = (v5513 ^ v5511)
   t89 = (v5515 * v5511)
   t90 = (v5526 >> 0x3c)
   t91 = (v5535 >> 0x20)
   t92 = zext<?>(v5546)
   t93 = (v5539 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
   t94 = (v5549 ^ v5522)
   t95 = (v5556 * v5511)
   t96 = (v5563 ^ v5491)
   t97 = (v5574 ^ v5567)
   t98 = (v5576 | v5504)
   t99 = concat(extract<63:8>(v5504), ((v5629 == 1) ? 0x1 : 0x0))
  t100 = (v5635 ^ v5633)
  t101 = (v5637 * v5633)
  t102 = (v5648 >> 0x3c)
  t103 = (v5657 >> 0x20)
  t104 = zext<?>(v5668)
  t105 = (v5661 >> (zext<64>(extract<7:0>(v5650)) & 0x3f))
  t106 = concat(extract<63:8>(v5504), (((v5629 == 1) ? 0x1 : 0x0) & 0x1))
  t107 = (v5671 ^ v5644)
  t108 = (v5685 * v5633)
  t109 = (v5692 ^ v5491)
  t110 = concat(0x0, ((v5711 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5718)
  t112 = zext<?>(v5721)
  t113 = (v3788 ^ v5729)
  t114 = (v5731 * v5729)
  t115 = (v5742 >> 0x3c)
  t116 = (v5751 >> 0x20)
  t117 = zext<?>(v5762)
  t118 = (v5755 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
  t119 = (v5765 ^ v5738)
  t120 = (v5772 * v5729)
  t121 = (v5779 ^ v5491)
  t122 = (v5801 - v5316)
  t123 = (v5803 - v5344)
  t124 = (v5811 - v5620)
  t125 = (v5827 + v5819)
  t126 = (v5316 + v3736)
  t127 = (v5837 + v5344)
  t128 = (v5845 + v5620)
  t129 = (v5861 + v5853)
  t130 = (v5829 * v5722)
  t131 = (v5863 + v5871)
  t132 = (v6018 - v6010)
  t133 = (v6020 + v5984)
  t134 = (v6102 * v4852)
  t135 = (v6108 + v6104)
  t136 = (v6104 - v6122)
  t137 = (v6179 + v6171)
  t138 = (v6081 - v6206)
  t139 = (v6204 - v6206)
  t140 = (v6206 + v6010)
  t141 = (v6218 - v6236)
  t142 = (v6226 + v6236)
  t143 = (v6256 + v6248)
  t144 = (v6240 * v5722)
  t145 = (v6258 + v6266)
  t146 = (v6346 - v6339)
  t147 = (v6362 - v6339)
  t148 = (v6339 + v6358)
  t149 = (v6364 - v6358)
  t150 = (v6348 - v6358)
  t151 = (v6372 + v6396)
  t152 = (v6388 - v6396)
  t153 = (v6408 * v5722)
  t154 = (v6416 + v6400)
  t155 = (v6477 * v5722)
  t156 = (v6487 + v6459)
  t157 = (v6519 | v5722)
  t158 = (v6521 | v6157)
  t159 = (v6564 - v6562)
  t160 = (v6566 * v6555)
  t161 = (v6574 + v6562)
  t162 = (v6562 - v6597)
  t163 = (v6599 * v6555)
  t164 = (v6607 + v6597)
  t165 = (v6677 - v6306)
  t166 = (v6679 + v6687)
  t167 = (v6306 + v6712)
  t168 = -(v6716)
  t169 = (v6704 + v6724)
  t170 = (v6689 - v6742)
  t171 = (v6746 - v6712)
  t172 = (v6742 + v6716)
  t173 = (v6770 + v6762)
  t174 = (v6754 * v6485)
  t175 = (v6772 + v6780)
  t176 = (v6528 * v6807)
  t177 = (v6899 * v6485)
  t178 = (v6907 + v6915)
  t179 = (v6955 * v6555)
  t180 = (v7016 * v7001)
  t181 = (v7048 - v7046)
  t182 = (v7058 + v7050)
  t183 = (v7060 * v6485)
  t184 = (v7080 + v7088)
  t185 = (v7111 * v4852)
  t186 = (v6171 - v7117)
  t187 = (v7127 + v7119)
  t188 = (v7119 - v7137)
  t189 = (v7149 + v7141)
  t190 = (v7151 * v6485)
  t191 = (v7113 + v3790)
  t192 = (v7163 + v6118)
  t193 = (v7171 + v7117)
  t194 = (v7179 + v7137)
  t195 = (v7187 + v7159)
  t196 = (v7203 + v7195)
  t197 = (v7205 + v5875)
  t198 = (v7389 * v7387)
  t199 = (v7395 >> 0x20)
  t200 = (v7404 >> 0x3c)
  t201 = (v7397 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
  t202 = (v7413 ^ v7391)
  t203 = (v7422 * v7387)
  t204 = (v7429 ^ v7383)
  t205 = (v7385 << 0x30)
  t206 = (v7440 | v7279)
  t207 = (v7454 * v7433)
  t208 = -(v7456)
  t209 = (v7472 * v7433)
  t210 = (v7478 ^ v7383)
  t211 = (v7480 ^ v7474)
  t212 = (v7494 * v7433)
  t213 = (v7500 - v7496)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2792)
  t299 = extract<55:48>(v2792)
  t300 = extract<47:40>(v2792)
  t301 = extract<39:32>(v2792)
  t302 = extract<31:24>(v2792)
  t303 = extract<23:16>(v2792)
  t304 = extract<15:8>(v2792)
  t305 = (v2972 - v2872)
  t306 = (extract<31:0>(v3052) + zext<?>(v3061))
  t307 = extract<63:56>(v3749)
  t308 = extract<55:48>(v3749)
  t309 = extract<47:40>(v3749)
  t310 = extract<39:32>(v3749)
  t311 = extract<31:24>(v3749)
  t312 = extract<23:16>(v3749)
  t313 = extract<15:8>(v3749)
  t314 = extract<63:56>(v3762)
  t315 = extract<55:48>(v3762)
  t316 = extract<47:40>(v3762)
  t317 = extract<39:32>(v3762)
  t318 = extract<31:24>(v3762)
  t319 = extract<23:16>(v3762)
  t320 = extract<15:8>(v3762)
  t321 = extract<63:56>(v3792)
  t322 = extract<55:48>(v3792)
  t323 = extract<47:40>(v3792)
  t324 = extract<39:32>(v3792)
  t325 = extract<31:24>(v3792)
  t326 = extract<23:16>(v3792)
  t327 = extract<15:8>(v3792)
  t328 = extract<63:56>(v3805)
  t329 = extract<55:48>(v3805)
  t330 = extract<47:40>(v3805)
  t331 = extract<39:32>(v3805)
  t332 = extract<31:24>(v3805)
  t333 = extract<23:16>(v3805)
  t334 = extract<15:8>(v3805)
  t335 = extract<63:56>(v3818)
  t336 = extract<55:48>(v3818)
  t337 = extract<47:40>(v3818)
  t338 = extract<39:32>(v3818)
  t339 = extract<31:24>(v3818)
  t340 = extract<23:16>(v3818)
  t341 = extract<15:8>(v3818)
  t342 = extract<63:56>(v3831)
  t343 = extract<55:48>(v3831)
  t344 = extract<47:40>(v3831)
  t345 = extract<39:32>(v3831)
  t346 = extract<31:24>(v3831)
  t347 = extract<23:16>(v3831)
  t348 = extract<15:8>(v3831)
  t349 = extract<63:56>(v3844)
  t350 = extract<55:48>(v3844)
  t351 = extract<47:40>(v3844)
  t352 = extract<39:32>(v3844)
  t353 = extract<31:24>(v3844)
  t354 = extract<23:16>(v3844)
  t355 = extract<15:8>(v3844)
  t356 = extract<63:56>(v3857)
  t357 = extract<55:48>(v3857)
  t358 = extract<47:40>(v3857)
  t359 = extract<39:32>(v3857)
  t360 = extract<31:24>(v3857)
  t361 = extract<23:16>(v3857)
  t362 = extract<15:8>(v3857)
  t363 = extract<31:0>(v4485)
  t364 = extract<31:0>(v4554)
  t365 = extract<31:0>(v4621)
  t366 = extract<31:0>(v4694)
  t367 = extract<31:0>(v4791)
  t368 = (v4830 - v4837)
  t369 = (extract<31:0>(v4849) & extract<31:0>(v4772))
  t370 = extract<63:56>(v4852)
  t371 = extract<55:48>(v4852)
  t372 = extract<47:40>(v4852)
  t373 = extract<39:32>(v4852)
  t374 = extract<31:24>(v4851)
  t375 = extract<23:16>(v4851)
  t376 = extract<15:8>(v4851)
  t377 = extract<31:0>(v5383)
  t378 = extract<31:0>(v5456)
  t379 = extract<31:0>(v5528)
  t380 = extract<31:0>(v5650)
  t381 = (v5696 - v5703)
  t382 = (((v5629 == 1) ? 0x1 : 0x0) & 0x1)
  t383 = zext<?>(v5717)
  t384 = (extract<31:0>(v5715) & v5718)
  t385 = extract<31:0>(v5744)
  t386 = extract<63:56>(v5783)
  t387 = extract<55:48>(v5783)
  t388 = extract<47:40>(v5783)
  t389 = extract<39:32>(v5783)
  t390 = extract<31:24>(v5783)
  t391 = extract<23:16>(v5783)
  t392 = extract<15:8>(v5783)
  t393 = extract<63:56>(v5875)
  t394 = extract<55:48>(v5875)
  t395 = extract<47:40>(v5875)
  t396 = extract<39:32>(v5875)
  t397 = extract<31:24>(v5875)
  t398 = extract<23:16>(v5875)
  t399 = extract<15:8>(v5875)
  t400 = extract<63:56>(v6054)
  t401 = extract<55:48>(v6054)
  t402 = extract<47:40>(v6054)
  t403 = extract<39:32>(v6054)
  t404 = extract<31:24>(v6054)
  t405 = extract<23:16>(v6054)
  t406 = extract<15:8>(v6054)
  t407 = extract<63:56>(v6118)
  t408 = extract<55:48>(v6118)
  t409 = extract<47:40>(v6118)
  t410 = extract<39:32>(v6118)
  t411 = extract<31:24>(v6118)
  t412 = extract<23:16>(v6118)
  t413 = extract<15:8>(v6118)
  t414 = extract<63:56>(v6189)
  t415 = extract<55:48>(v6189)
  t416 = extract<47:40>(v6189)
  t417 = extract<39:32>(v6189)
  t418 = extract<31:24>(v6189)
  t419 = extract<23:16>(v6189)
  t420 = extract<15:8>(v6189)
  t421 = extract<63:56>(v5883)
  t422 = extract<55:48>(v5883)
  t423 = extract<47:40>(v5883)
  t424 = extract<39:32>(v5883)
  t425 = extract<31:24>(v5883)
  t426 = extract<23:16>(v5883)
  t427 = extract<15:8>(v5883)
  t428 = extract<63:56>(v6270)
  t429 = extract<55:48>(v6270)
  t430 = extract<47:40>(v6270)
  t431 = extract<39:32>(v6270)
  t432 = extract<31:24>(v6270)
  t433 = extract<23:16>(v6270)
  t434 = extract<15:8>(v6270)
  t435 = extract<63:56>(v6420)
  t436 = extract<55:48>(v6420)
  t437 = extract<47:40>(v6420)
  t438 = extract<39:32>(v6420)
  t439 = extract<31:24>(v6420)
  t440 = extract<23:16>(v6420)
  t441 = extract<15:8>(v6420)
  t442 = extract<63:56>(v6491)
  t443 = extract<55:48>(v6491)
  t444 = extract<47:40>(v6491)
  t445 = extract<39:32>(v6491)
  t446 = extract<31:24>(v6491)
  t447 = extract<23:16>(v6491)
  t448 = extract<15:8>(v6491)
  t449 = extract<63:56>(v6578)
  t450 = extract<55:48>(v6578)
  t451 = extract<47:40>(v6578)
  t452 = extract<39:32>(v6578)
  t453 = extract<31:24>(v6578)
  t454 = extract<23:16>(v6578)
  t455 = extract<15:8>(v6578)
  t456 = extract<63:56>(v6611)
  t457 = extract<55:48>(v6611)
  t458 = extract<47:40>(v6611)
  t459 = extract<39:32>(v6611)
  t460 = extract<31:24>(v6611)
  t461 = extract<23:16>(v6611)
  t462 = extract<15:8>(v6611)
  t463 = extract<63:56>(v6784)
  t464 = extract<55:48>(v6784)
  t465 = extract<47:40>(v6784)
  t466 = extract<39:32>(v6784)
  t467 = extract<31:24>(v6784)
  t468 = extract<23:16>(v6784)
  t469 = extract<15:8>(v6784)
  t470 = extract<63:56>(v6919)
  t471 = extract<55:48>(v6919)
  t472 = extract<47:40>(v6919)
  t473 = extract<39:32>(v6919)
  t474 = extract<31:24>(v6919)
  t475 = extract<23:16>(v6919)
  t476 = extract<15:8>(v6919)
  t477 = extract<63:56>(v6938)
  t478 = extract<55:48>(v6938)
  t479 = extract<47:40>(v6938)
  t480 = extract<39:32>(v6938)
  t481 = extract<31:24>(v6938)
  t482 = extract<23:16>(v6938)
  t483 = extract<15:8>(v6938)
  t484 = extract<63:56>(v6967)
  t485 = extract<55:48>(v6967)
  t486 = extract<47:40>(v6967)
  t487 = extract<39:32>(v6967)
  t488 = extract<31:24>(v6967)
  t489 = extract<23:16>(v6967)
  t490 = extract<15:8>(v6967)
  t491 = extract<63:56>(v6819)
  t492 = extract<55:48>(v6819)
  t493 = extract<47:40>(v6819)
  t494 = extract<39:32>(v6819)
  t495 = extract<31:24>(v6819)
  t496 = extract<23:16>(v6819)
  t497 = extract<15:8>(v6819)
  t498 = extract<63:56>(v7027)
  t499 = extract<55:48>(v7027)
  t500 = extract<47:40>(v7027)
  t501 = extract<39:32>(v7027)
  t502 = extract<31:24>(v7027)
  t503 = extract<23:16>(v7027)
  t504 = extract<15:8>(v7027)
  t505 = extract<63:56>(v7092)
  t506 = extract<55:48>(v7092)
  t507 = extract<47:40>(v7092)
  t508 = extract<39:32>(v7092)
  t509 = extract<31:24>(v7092)
  t510 = extract<23:16>(v7092)
  t511 = extract<15:8>(v7092)
  t512 = extract<63:56>(v7261)
  t513 = extract<55:48>(v7261)
  t514 = extract<47:40>(v7261)
  t515 = extract<39:32>(v7261)
  t516 = extract<31:24>(v7261)
  t517 = extract<23:16>(v7261)
  t518 = extract<15:8>(v7261)
  t519 = extract<63:56>(v7269)
  t520 = extract<55:48>(v7269)
  t521 = extract<47:40>(v7269)
  t522 = extract<39:32>(v7269)
  t523 = extract<31:24>(v7269)
  t524 = extract<23:16>(v7269)
  t525 = extract<15:8>(v7269)
  t526 = extract<63:56>(v7301)
  t527 = extract<55:48>(v7301)
  t528 = extract<47:40>(v7301)
  t529 = extract<39:32>(v7301)
  t530 = extract<31:24>(v7301)
  t531 = extract<23:16>(v7301)
  t532 = extract<15:8>(v7301)
  t533 = extract<63:56>(v7299)
  t534 = extract<55:48>(v7299)
  t535 = extract<47:40>(v7299)
  t536 = extract<39:32>(v7299)
  t537 = extract<31:24>(v7299)
  t538 = extract<23:16>(v7299)
  t539 = extract<15:8>(v7299)
  t540 = extract<7:0>(v7447)
  t541 = (0x2 * extract<7:0>(v7447))
  t542 = (0x3 * extract<7:0>(v7447))
  t543 = (0x4 * extract<7:0>(v7447))
  t544 = (0x5 * extract<7:0>(v7447))
  t545 = (0x6 * extract<7:0>(v7447))
  t546 = (0x7 * extract<7:0>(v7447))
  t547 = (0x8 * extract<7:0>(v7447))
  t548 = (0x9 * extract<7:0>(v7447))
  t549 = (0xa * extract<7:0>(v7447))
  t550 = (0xb * extract<7:0>(v7447))
  t551 = (0xc * extract<7:0>(v7447))
  t552 = (0xd * extract<7:0>(v7447))
  t553 = (0xe * extract<7:0>(v7447))
  t554 = (0xf * extract<7:0>(v7447))
  t555 = (0x10 * extract<7:0>(v7447))
  t556 = (0x11 * extract<7:0>(v7447))
  t557 = (0x12 * extract<7:0>(v7447))
  t558 = (0x13 * extract<7:0>(v7447))
  t559 = (0x14 * extract<7:0>(v7447))
  t560 = (0x15 * extract<7:0>(v7447))
  t561 = (0x16 * extract<7:0>(v7447))
  t562 = (0x17 * extract<7:0>(v7447))
  t563 = (0x18 * extract<7:0>(v7447))
  t564 = (0x19 * extract<7:0>(v7447))
  t565 = (0x1a * extract<7:0>(v7447))
  t566 = (0x1b * extract<7:0>(v7447))
  t567 = (0x1c * extract<7:0>(v7447))
  t568 = (0x1d * extract<7:0>(v7447))
  t569 = (0x1e * extract<7:0>(v7447))
  t570 = (0x1f * extract<7:0>(v7447))
  t571 = (0x20 * extract<7:0>(v7447))
  t572 = (0x21 * extract<7:0>(v7447))
  t573 = (0x22 * extract<7:0>(v7447))
  t574 = (0x23 * extract<7:0>(v7447))
  t575 = (0x24 * extract<7:0>(v7447))
  t576 = (0x25 * extract<7:0>(v7447))
  t577 = (0x26 * extract<7:0>(v7447))
  t578 = (0x27 * extract<7:0>(v7447))
  t579 = (0x28 * extract<7:0>(v7447))
  t580 = (0x29 * extract<7:0>(v7447))
  t581 = (0x2a * extract<7:0>(v7447))
  t582 = (0x2b * extract<7:0>(v7447))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425c7841: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14265f4b5: mov rbp, rsp
    rbp = v2770;

    // 0x14265f4bf: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14265f4c4: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14265f4cc: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14265f4f7: mov r14, rcx
    r14 = v2829;

    // 0x14265f4fe: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14265f51b: mov rcx, r8
    rcx = v2792;

    // 0x14265f51e: and rcx, r9
    rcx = t1;

    // 0x14265f52b: mov rdx, r11
    rdx = v2794;

    // 0x14265f531: and rax, rdi
    rax = t2;

    // 0x14265f537: mov rsi, r11
    rsi = v2794;

    // 0x14265f542: shr rdi, 0x25
    rdi = t3;

    // 0x14265f54a: mov rbx, r11
    rbx = v2794;

    // 0x14265f54d: add rsi, rdi
    rsi = v2922;

    // 0x14265f550: mov rdi, rsi
    rdi = v2928;

    // 0x14265f55b: add rsi, rax
    rsi = v2897;

    // 0x14265f55e: lea r13, [rsi + r8]
    r13 = v2792;

    // 0x14265f564: mov rax, r13
    rax = v2960;

    // 0x14265f567: and rax, r9
    rax = t4;

    // 0x14265f56a: mov rdx, rsi
    rdx = v2952;

    // 0x14265f570: add rdx, rdx
    rdx = v2981;

    // 0x14265f573: sub r13, rdx
    r13 = v2960;

    // 0x14265f579: mov rdx, rsi
    rdx = v2952;

    // 0x14265f582: mov rdi, r8
    rdi = v2792;

    // 0x14265f585: shr rdi, 0x21
    rdi = t5;

    // 0x14265f58f: mov rdi, r8
    rdi = v2792;

    // 0x14265f592: shr rdi, 0x22
    rdi = t6;

    // 0x14265f599: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14265f5a1: adc edx, edi
    rdx = t7;

    // 0x14265f5a3: and r13, r9
    r13 = t8;

    // 0x14265f5a9: sbb edx, esi
    rdx = t7;

    // 0x14265f5ab: shl rdx, 0x22
    rdx = t9;

    // 0x14265f5b6: sub r13, r12
    r13 = t10;

    // 0x14265f5b9: add r13, rdx
    r13 = t11;

    // 0x14265f5bc: imul r13, r14
    r13 = v3118;

    // 0x14265f5e0: mov rax, r10
    rax = v2796;

    // 0x14265f5f7: mov rdi, rax
    rdi = v3161;

    // 0x14265f608: mov rax, r11
    rax = v3198;

    // 0x14265f60b: mov rsi, rcx
    rsi = v3067;

    // 0x14265f637: mov r14, rbx
    r14 = v2926;

    // 0x14265f63a: mov r15, rbx
    r15 = v2926;

    // 0x14265f63d: xor r15, rax
    r15 = v3263;

    // 0x14265f644: mov rdx, r15
    rdx = v3276;

    // 0x14265f653: mov rdi, r15
    rdi = v3276;

    // 0x14265f671: mov r9, r14
    r9 = v3265;

    // 0x14265f674: xor r9, rax
    r9 = v3337;

    // 0x14265f67b: mov rdx, r9
    rdx = v3348;

    // 0x14265f682: mov r15, r9
    r15 = v3348;

    // 0x14265f6bc: mov r9, r14
    r9 = v3265;

    // 0x14265f6c3: mov r15, r14
    r15 = v3265;

    // 0x14265f6c6: xor r15, r8
    r15 = v3437;

    // 0x14265f6cd: mov rsi, r15
    rsi = v3461;

    // 0x14265f6d4: mov rdx, r15
    rdx = v3461;

    // 0x14265f710: xor r9, rsi
    r9 = v3546;

    // 0x14265f717: mov rdx, r9
    rdx = v3555;

    // 0x14265f71e: mov r15, r9
    r15 = v3555;

    // 0x14265f754: mov r14, qword ptr [rbp - 0x28]
    r14 = v3392;

    // 0x14265f76c: mov rax, qword ptr [rbp - 0x18]
    rax = v3244;

    // 0x14265f770: imul rax, rcx
    rax = v3679;

    // 0x14265f777: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3685;

    // 0x14265f786: mov r9, qword ptr [rbp - 0x90]
    r9 = v3161;

    // 0x14265f7a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x14265f7a7: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x14265f7b1: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x14265f7b9: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x14265f7cf: mov r15, qword ptr [rsi + 0x88]
    r15 = v2058;

    // 0x14265f7d6: mov r8, qword ptr [rsi + 0xc0]
    r8 = v2390;

    // 0x14265f7dd: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v2051;

    // 0x14265f7eb: mov rdi, qword ptr [rsi + 0xf8]
    rdi = v2053;

    // 0x14265f7f6: mov rdi, qword ptr [rsi + 0x120]
    rdi = v2057;

    // 0x14265f801: mov rdi, qword ptr [rsi + 0x150]
    rdi = v2403;

    // 0x14265f80f: mov rdi, qword ptr [rsi + 0x158]
    rdi = v2059;

    // 0x14265f81d: mov rdi, qword ptr [rsi + 0x170]
    rdi = v2049;

    // 0x14265f83d: mov r13, r9
    r13 = v3699;

    // 0x14265f85d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2829;

    // 0x14265f861: imul rbx, r10
    rbx = v3893;

    // 0x14265f86b: imul rax, r10
    rax = v3726;

    // 0x14265f890: mov rdx, r8
    rdx = v3790;

    // 0x14265f8bf: mov r14, qword ptr [rbp - 0x70]
    r14 = v3265;

    // 0x14265f8c3: lea r9, [r14 + rsi]
    r9 = v4023;

    // 0x14265f8d4: imul rax, r10
    rax = v3967;

    // 0x14265f8d8: imul rdi, r10
    rdi = v4015;

    // 0x14265f8dc: mov r9, r14
    r9 = v4025;

    // 0x14265f8ee: or r9, rbx
    r9 = v4031;

    // 0x14265f8f7: imul r11, rcx
    r11 = v4085;

    // 0x14265f921: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3163;

    // 0x14265f925: imul r11, rbx
    r11 = v4105;

    // 0x14265f93c: imul rax, r10
    rax = v4180;

    // 0x14265f955: mov r12, r13
    r12 = v3881;

    // 0x14265f95b: mov rax, qword ptr [rbp - 0x30]
    rax = v3215;

    // 0x14265f96f: imul rsi, rcx
    rsi = v4228;

    // 0x14265f993: imul rcx, rbx
    rcx = v4267;

    // 0x14265f9be: imul rsi, r10
    rsi = v4306;

    // 0x14265f9ef: imul rsi, rbx
    rsi = v4370;

    // 0x14265fa26: imul rdi, r10
    rdi = v4409;

    // 0x14265fa45: mov r9, r15
    r9 = v3788;

    // 0x14265fa48: xor r9, rdi
    r9 = t12;

    // 0x14265fa4b: imul r9, rdi
    r9 = t13;

    // 0x14265fa4f: mov rsi, r9
    rsi = v4479;

    // 0x14265fa52: shr rsi, 0x3c
    rsi = t14;

    // 0x14265fa5f: mov rax, r9
    rax = v4479;

    // 0x14265fa64: shr rax, cl
    rax = t15;

    // 0x14265fa67: mov ecx, esi
    rcx = t16;

    // 0x14265fa69: shr rax, cl
    rax = t17;

    // 0x14265fa6c: xor rax, r9
    rax = t18;

    // 0x14265fa79: mov r11, r15
    r11 = v3788;

    // 0x14265fa7c: xor r11, r10
    r11 = t19;

    // 0x14265fa7f: imul r11, r10
    r11 = t20;

    // 0x14265fa83: mov rsi, r11
    rsi = v4548;

    // 0x14265fa86: shr rsi, 0x3c
    rsi = t21;

    // 0x14265fa8a: mov r9, r11
    r9 = v4548;

    // 0x14265fa8f: shr r9, cl
    r9 = t22;

    // 0x14265fa92: mov ecx, esi
    rcx = t23;

    // 0x14265fa94: shr r9, cl
    r9 = t24;

    // 0x14265fa97: imul rax, rdi
    rax = t25;

    // 0x14265fa9b: xor r9, r11
    r9 = t26;

    // 0x14265fa9e: imul r9, r10
    r9 = t27;

    // 0x14265faa2: xor r9, rax
    r9 = t28;

    // 0x14265faaf: mov r11, r15
    r11 = v3788;

    // 0x14265fab2: xor r11, r10
    r11 = t29;

    // 0x14265fab5: imul r11, r10
    r11 = t30;

    // 0x14265fab9: mov rsi, r11
    rsi = v4615;

    // 0x14265fabc: shr rsi, 0x3c
    rsi = t31;

    // 0x14265fac0: mov rdi, r11
    rdi = v4615;

    // 0x14265fac5: shr rdi, cl
    rdi = t32;

    // 0x14265fac8: mov ecx, esi
    rcx = t33;

    // 0x14265faca: shr rdi, cl
    rdi = t34;

    // 0x14265fad7: add r13, r9
    r13 = t35;

    // 0x14265fada: xor rdi, r11
    rdi = t36;

    // 0x14265fadd: imul rdi, r10
    rdi = t37;

    // 0x14265fae1: xor rdi, rax
    rdi = t38;

    // 0x14265faee: mov r10, r15
    r10 = v3788;

    // 0x14265faf1: xor r10, r9
    r10 = t39;

    // 0x14265faf4: imul r10, r9
    r10 = t40;

    // 0x14265faf8: mov rsi, r10
    rsi = v4688;

    // 0x14265fafb: shr rsi, 0x3c
    rsi = t41;

    // 0x14265faff: mov r11, r10
    r11 = v4688;

    // 0x14265fb04: shr r11, cl
    r11 = t42;

    // 0x14265fb07: mov ecx, esi
    rcx = t43;

    // 0x14265fb09: shr r11, cl
    r11 = t44;

    // 0x14265fb16: xor rcx, rdi
    rcx = t45;

    // 0x14265fb19: xor r11, r10
    r11 = t46;

    // 0x14265fb1c: imul r11, r9
    r11 = t47;

    // 0x14265fb20: xor r11, rax
    r11 = t48;

    // 0x14265fb2d: xor rsi, r11
    rsi = t49;

    // 0x14265fb32: or rsi, rcx
    rsi = t50;

    // 0x14265fb35: sete dil
    rdi = t51;

    // 0x14265fb43: mov r10, r15
    r10 = v3788;

    // 0x14265fb46: xor r10, r9
    r10 = t52;

    // 0x14265fb49: imul r10, r9
    r10 = t53;

    // 0x14265fb4d: mov rsi, r10
    rsi = v4785;

    // 0x14265fb50: shr rsi, 0x3c
    rsi = t54;

    // 0x14265fb54: mov r11, r10
    r11 = v4785;

    // 0x14265fb59: shr r11, cl
    r11 = t55;

    // 0x14265fb5c: mov ecx, esi
    rcx = t56;

    // 0x14265fb5e: shr r11, cl
    r11 = t57;

    // 0x14265fb61: xor r11, r10
    r11 = t58;

    // 0x14265fb64: imul r11, r9
    r11 = t59;

    // 0x14265fb68: xor r11, rax
    r11 = t60;

    // 0x14265fb7d: sete al
    rax = t61;

    // 0x14265fb80: and eax, edi
    rax = t62;

    // 0x14265fb82: mov r8, rax
    r8 = v4852;

    // 0x14265fb93: mov rdi, r14
    rdi = v4025;

    // 0x14265fb96: xor rdi, rsi
    rdi = v4872;

    // 0x14265fb9d: mov rdx, rdi
    rdx = v4883;

    // 0x14265fba4: mov rax, rdi
    rax = v4883;

    // 0x14265fbc5: mov rdi, r14
    rdi = v4025;

    // 0x14265fbc8: xor rdi, rsi
    rdi = v4929;

    // 0x14265fbcf: mov rdx, rdi
    rdx = v4940;

    // 0x14265fbd6: mov r9, rdi
    r9 = v4940;

    // 0x14265fc04: mov r9, r14
    r9 = v4025;

    // 0x14265fc07: xor r9, rdi
    r9 = v5000;

    // 0x14265fc0e: mov rdx, r9
    rdx = v5011;

    // 0x14265fc15: mov r10, r9
    r10 = v5011;

    // 0x14265fc43: mov r10, r14
    r10 = v4025;

    // 0x14265fc46: xor r10, r9
    r10 = v5071;

    // 0x14265fc4d: mov rdx, r10
    rdx = v5082;

    // 0x14265fc54: mov r11, r10
    r11 = v5082;

    // 0x14265fc7b: imul r13, r8
    r13 = t63;

    // 0x14265fc82: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3163;

    // 0x14265fc96: sub rsi, r13
    rsi = t64;

    // 0x14265fc99: imul rsi, rdx
    rsi = v5177;

    // 0x14265fca5: mov r10, rdx
    r10 = v5203;

    // 0x14265fca8: mov rax, rcx
    rax = v5155;

    // 0x14265fcb1: mov r9, rax
    r9 = v5216;

    // 0x14265fcbe: mov rdi, r14
    rdi = v4025;

    // 0x14265fcc1: xor rdi, rax
    rdi = v5225;

    // 0x14265fcc8: mov rdx, rdi
    rdx = v5236;

    // 0x14265fccf: mov r8, rdi
    r8 = v5236;

    // 0x14265fcf2: add rsi, r13
    rsi = t65;

    // 0x14265fcf5: mov rax, r8
    rax = v5298;

    // 0x14265fcf8: sub rax, rsi
    rax = t66;

    // 0x14265fd05: add r8, rax
    r8 = t67;

    // 0x14265fd08: imul r8, r10
    r8 = v5336;

    // 0x14265fd16: sub r10, rsi
    r10 = t68;

    // 0x14265fd19: sub r10, r8
    r10 = t69;

    // 0x14265fd26: mov rbx, r15
    rbx = v3788;

    // 0x14265fd29: xor rbx, r9
    rbx = t70;

    // 0x14265fd2c: imul rbx, r9
    rbx = t71;

    // 0x14265fd30: mov rdx, rbx
    rdx = v5377;

    // 0x14265fd33: shr rdx, 0x3c
    rdx = t72;

    // 0x14265fd3e: mov r11, rbx
    r11 = v5377;

    // 0x14265fd43: shr r11, cl
    r11 = t73;

    // 0x14265fd46: mov ecx, edx
    rcx = t74;

    // 0x14265fd48: shr r11, cl
    r11 = t75;

    // 0x14265fd4b: xor r11, rbx
    r11 = t76;

    // 0x14265fd4e: imul r11, r9
    r11 = t77;

    // 0x14265fd5c: mov r14, r15
    r14 = v3788;

    // 0x14265fd5f: xor r14, rbx
    r14 = t78;

    // 0x14265fd62: imul r14, rbx
    r14 = t79;

    // 0x14265fd66: mov rdx, r14
    rdx = v5450;

    // 0x14265fd69: shr rdx, 0x3c
    rdx = t80;

    // 0x14265fd6d: mov r9, r14
    r9 = v5450;

    // 0x14265fd72: shr r9, cl
    r9 = t81;

    // 0x14265fd75: mov ecx, edx
    rcx = t82;

    // 0x14265fd77: shr r9, cl
    r9 = t83;

    // 0x14265fd7a: xor r9, r14
    r9 = t84;

    // 0x14265fd7d: imul r9, rbx
    r9 = t85;

    // 0x14265fd81: xor r11, r9
    r11 = t86;

    // 0x14265fd8e: xor rbx, r11
    rbx = t87;

    // 0x14265fd9b: mov r14, r15
    r14 = v3788;

    // 0x14265fd9e: xor r14, r11
    r14 = t88;

    // 0x14265fda1: imul r14, r11
    r14 = t89;

    // 0x14265fda5: mov rdx, r14
    rdx = v5522;

    // 0x14265fda8: shr rdx, 0x3c
    rdx = t90;

    // 0x14265fdac: mov r13, r14
    r13 = v5522;

    // 0x14265fdb1: shr r13, cl
    r13 = t91;

    // 0x14265fdb4: mov ecx, edx
    rcx = t92;

    // 0x14265fdb6: shr r13, cl
    r13 = t93;

    // 0x14265fdb9: xor r13, r14
    r13 = t94;

    // 0x14265fdbc: imul r13, r11
    r13 = t95;

    // 0x14265fdc0: xor r13, r9
    r13 = t96;

    // 0x14265fdcd: xor rcx, r13
    rcx = t97;

    // 0x14265fddc: mov r13, qword ptr [rbp - 0x20]
    r13 = v2829;

    // 0x14265fdea: imul r10, rdx
    r10 = v5358;

    // 0x14265fdee: or rcx, rbx
    rcx = t98;

    // 0x14265fdf1: sete bl
    rbx = t99;

    // 0x14265fdfe: mov rdx, r15
    rdx = v3788;

    // 0x14265fe01: xor rdx, rdi
    rdx = t100;

    // 0x14265fe04: imul rdx, rdi
    rdx = t101;

    // 0x14265fe08: mov r11, rdx
    r11 = v5644;

    // 0x14265fe0b: shr r11, 0x3c
    r11 = t102;

    // 0x14265fe0f: mov r14, rdx
    r14 = v5644;

    // 0x14265fe14: shr r14, cl
    r14 = t103;

    // 0x14265fe17: mov ecx, r11d
    rcx = t104;

    // 0x14265fe1a: shr r14, cl
    r14 = t105;

    // 0x14265fe1d: and bl, r13b
    rbx = t106;

    // 0x14265fe20: xor r14, rdx
    r14 = t107;

    // 0x14265fe23: imul r14, rdi
    r14 = t108;

    // 0x14265fe27: xor r14, r9
    r14 = t109;

    // 0x14265fe3d: sete r13b
    r13 = t110;

    // 0x14265fe41: movzx ecx, bl
    rcx = t111;

    // 0x14265fe44: and r13d, ecx
    r13 = t112;

    // 0x14265fe51: xor r15, rdi
    r15 = t113;

    // 0x14265fe54: imul r15, rdi
    r15 = t114;

    // 0x14265fe58: mov rdx, r15
    rdx = v5738;

    // 0x14265fe5b: shr rdx, 0x3c
    rdx = t115;

    // 0x14265fe5f: mov r11, r15
    r11 = v5738;

    // 0x14265fe64: shr r11, cl
    r11 = t116;

    // 0x14265fe67: mov ecx, edx
    rcx = t117;

    // 0x14265fe69: shr r11, cl
    r11 = t118;

    // 0x14265fe6c: xor r11, r15
    r11 = t119;

    // 0x14265fe6f: imul r11, rdi
    r11 = t120;

    // 0x14265fe73: xor r11, r9
    r11 = t121;

    // 0x14265fe7a: mov rax, r11
    rax = v5783;

    // 0x14265fe7d: sub rax, rsi
    rax = t122;

    // 0x14265fe80: sub rax, r8
    rax = t123;

    // 0x14265fe83: sub rax, r10
    rax = t124;

    // 0x14265fe90: add rcx, rax
    rcx = t125;

    // 0x14265fe93: add rsi, qword ptr [rbp - 0x88]
    rsi = t126;

    // 0x14265fe9a: add rsi, r8
    rsi = t127;

    // 0x14265fe9d: add rsi, r10
    rsi = t128;

    // 0x14265feaa: add rax, rsi
    rax = t129;

    // 0x14265fead: imul rcx, r13
    rcx = t130;

    // 0x14265feb1: add rax, rcx
    rax = t131;

    // 0x14265feb4: mov rbx, rax
    rbx = v5875;

    // 0x14265fefa: mov r15, r12
    r15 = v4207;

    // 0x14265ff0e: mov rax, r9
    rax = v5915;

    // 0x14265ff1e: mov rdi, rdx
    rdi = v5984;

    // 0x14265ff27: mov r11, qword ptr [rbp - 0x40]
    r11 = v5157;

    // 0x14265ff2b: imul rax, r11
    rax = v5996;

    // 0x14265ff32: mov r8, qword ptr [rbp - 0x68]
    r8 = v3749;

    // 0x14265ff36: sub r8, r10
    r8 = t132;

    // 0x14265ff42: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4143;

    // 0x14265ff49: add r8, rdx
    r8 = t133;

    // 0x14265ff50: add rsi, rdi
    rsi = v5988;

    // 0x14265ff56: mov r8, qword ptr [rbp - 0x10]
    r8 = v5607;

    // 0x14265ff5a: mov r14, r8
    r14 = v6089;

    // 0x14265ff60: mov rax, r11
    rax = v6004;

    // 0x14265ff6d: imul r11, qword ptr [rbp - 0x30]
    r11 = t134;

    // 0x14265ff7c: add rcx, r11
    rcx = t135;

    // 0x14265ff7f: imul rcx, rax
    rcx = v6110;

    // 0x14265ff83: mov rdi, rcx
    rdi = v6118;

    // 0x14265ff9a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5269;

    // 0x14265ff9e: or rdx, rcx
    rdx = v6155;

    // 0x14265ffa4: sub r11, rdi
    r11 = t136;

    // 0x14265ffb1: add rax, r11
    rax = t137;

    // 0x14265ffb4: imul rax, rcx
    rax = v6181;

    // 0x14265ffbc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6054;

    // 0x14265ffc0: imul rcx, rdi
    rcx = v6204;

    // 0x14265ffc4: sub rsi, rcx
    rsi = t138;

    // 0x14265ffc7: sub rdi, rcx
    rdi = t139;

    // 0x14265ffca: add rcx, r10
    rcx = t140;

    // 0x14265ffcd: mov rax, r8
    rax = v6089;

    // 0x14265ffd0: imul rsi, r8
    rsi = v6210;

    // 0x14265ffd4: sub rdi, rsi
    rdi = t141;

    // 0x14265ffd7: add rcx, rsi
    rcx = t142;

    // 0x14265ffe4: add rsi, rcx
    rsi = t143;

    // 0x14265ffe7: imul rdi, r13
    rdi = t144;

    // 0x14265ffeb: add rsi, rdi
    rsi = t145;

    // 0x14265ffee: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x14265fff9: mov rbx, r8
    rbx = v6278;

    // 0x142660022: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3762;

    // 0x142660029: sub rdi, r9
    rdi = t146;

    // 0x14266002c: mov rcx, rdx
    rcx = v6157;

    // 0x14266002f: imul rcx, rdi
    rcx = v6348;

    // 0x142660033: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3831;

    // 0x14266003a: sub r15, r9
    r15 = t147;

    // 0x14266003d: add r9, rcx
    r9 = t148;

    // 0x142660040: sub r15, rcx
    r15 = t149;

    // 0x142660043: sub rdi, rcx
    rdi = t150;

    // 0x142660046: imul r15, rax
    r15 = v6380;

    // 0x14266004a: add r9, r15
    r9 = t151;

    // 0x14266004d: sub rdi, r15
    rdi = t152;

    // 0x142660050: imul rdi, r13
    rdi = t153;

    // 0x142660054: add rdi, r9
    rdi = t154;

    // 0x142660069: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3775;

    // 0x142660074: imul r14, rdi
    r14 = v6443;

    // 0x14266009e: mov r8, r13
    r8 = v5722;

    // 0x1426600a1: imul r14, r13
    r14 = t155;

    // 0x1426600a5: add r14, r15
    r14 = t156;

    // 0x1426600b3: mov rcx, rax
    rcx = v6234;

    // 0x1426600b6: or rcx, r13
    rcx = t157;

    // 0x1426600b9: or rcx, rdx
    rcx = t158;

    // 0x1426600c0: mov r12, rdx
    r12 = v6157;

    // 0x1426600c3: mov r14, rdx
    r14 = v6157;

    // 0x1426600cd: or r9, r13
    r9 = v5722;

    // 0x1426600d0: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2792;

    // 0x1426600d7: mov rax, qword ptr [rbp - 0x18]
    rax = v3805;

    // 0x1426600db: sub rax, r15
    rax = t159;

    // 0x1426600de: imul rax, r9
    rax = t160;

    // 0x1426600e2: add rax, r15
    rax = t161;

    // 0x1426600e9: mov rax, qword ptr [rbp - 0x80]
    rax = v3818;

    // 0x1426600ed: sub r15, rax
    r15 = t162;

    // 0x1426600f0: imul r15, r9
    r15 = t163;

    // 0x1426600f4: add r15, rax
    r15 = t164;

    // 0x1426600fb: mov rax, qword ptr [rbp - 0x28]
    rax = v4143;

    // 0x1426600ff: mov r15, rax
    r15 = v6630;

    // 0x142660124: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3792;

    // 0x14266012b: sub r13, r10
    r13 = t165;

    // 0x142660138: add r13, rdi
    r13 = t166;

    // 0x14266013f: add r15, rdi
    r15 = v6687;

    // 0x142660142: imul r12, r13
    r12 = v6689;

    // 0x142660146: add r10, r12
    r10 = t167;

    // 0x142660149: sub rax, r10
    rax = t168;

    // 0x14266014c: add r15, rax
    r15 = t169;

    // 0x14266014f: mov rax, qword ptr [rbp - 0x10]
    rax = v5607;

    // 0x142660153: imul r15, rax
    r15 = v6732;

    // 0x142660157: sub r13, r15
    r13 = t170;

    // 0x14266015a: sub r13, r12
    r13 = t171;

    // 0x14266015d: add r15, r10
    r15 = t172;

    // 0x14266016a: add rdi, r15
    rdi = t173;

    // 0x14266016d: imul r13, r8
    r13 = t174;

    // 0x142660171: add rdi, r13
    rdi = t175;

    // 0x14266017b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3265;

    // 0x14266017f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3844;

    // 0x142660186: sub r10, rdi
    r10 = v6805;

    // 0x142660189: imul rcx, r10
    rcx = t176;

    // 0x14266018d: add rcx, rdi
    rcx = v6815;

    // 0x142660190: mov r15, qword ptr [rbp - 0x48]
    r15 = v5934;

    // 0x1426601a7: imul r14, r10
    r14 = v6839;

    // 0x1426601c2: imul rdi, rax
    rdi = v6869;

    // 0x1426601c6: mov r15, rax
    r15 = v6740;

    // 0x1426601cc: add r14, rdi
    r14 = v6893;

    // 0x1426601cf: imul r10, r8
    r10 = t177;

    // 0x1426601d3: add r14, r10
    r14 = t178;

    // 0x1426601dd: mov rax, qword ptr [rbp - 0x18]
    rax = v6578;

    // 0x1426601e8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3818;

    // 0x1426601ec: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4130;

    // 0x1426601f3: sub rsi, rdi
    rsi = v6951;

    // 0x1426601f6: imul rsi, r9
    rsi = t179;

    // 0x1426601fa: add rsi, rdi
    rsi = v6963;

    // 0x14266020b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3857;

    // 0x142660212: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4192;

    // 0x142660219: sub rcx, rsi
    rcx = v6997;

    // 0x14266021f: or edx, r8d
    rdx = t112;

    // 0x142660222: imul rdx, rcx
    rdx = t180;

    // 0x142660226: add rdx, rsi
    rdx = v7023;

    // 0x142660230: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5298;

    // 0x142660234: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5783;

    // 0x142660238: sub rdx, rcx
    rdx = t181;

    // 0x142660245: add rax, rdx
    rax = t182;

    // 0x14266024f: mov rdx, rcx
    rdx = v7068;

    // 0x14266025f: imul rax, r8
    rax = t183;

    // 0x142660263: add rcx, rax
    rcx = t184;

    // 0x142660277: imul rax, qword ptr [rbp - 0x30]
    rax = t185;

    // 0x14266027c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6189;

    // 0x142660280: sub r11, rdx
    r11 = t186;

    // 0x14266028d: add rcx, r11
    rcx = t187;

    // 0x142660290: imul rcx, r15
    rcx = v7129;

    // 0x142660294: sub r11, rcx
    r11 = t188;

    // 0x1426602a1: add rsi, r11
    rsi = t189;

    // 0x1426602a4: imul rsi, r8
    rsi = t190;

    // 0x1426602a8: add rax, qword ptr [rbp - 0xa0]
    rax = t191;

    // 0x1426602af: add rax, qword ptr [rbp - 0x40]
    rax = t192;

    // 0x1426602b3: add rax, rdx
    rax = t193;

    // 0x1426602b6: add rax, rcx
    rax = t194;

    // 0x1426602b9: add rax, rsi
    rax = t195;

    // 0x1426602c6: add rcx, rax
    rcx = t196;

    // 0x1426602c9: add rcx, qword ptr [rbp - 0x98]
    rcx = t197;

    // 0x1426602d0: mov r12, rbx
    r12 = v6302;

    // 0x1426602da: pop rbp
    rbp = v2057;

    // 0x14043a5d3: mov rsp, r12
    rsp = v7221;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6270;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6420;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6491;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6611;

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
    r9 = v6784;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6919;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6938;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6967;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6819;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7027;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7255;

    // 0x14014ff7b: mov rax, rcx
    rax = v7249;

    // 0x14014ff88: mov r10, rsi
    r10 = v7383;

    // 0x14014ff8b: imul r10, r8
    r10 = t198;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7391;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t199;

    // 0x14014ff96: mov rcx, r10
    rcx = v7391;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t200;

    // 0x14014ff9d: shr rbx, cl
    rbx = t201;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7305;

    // 0x14014ffa3: xor rbx, r10
    rbx = t202;

    // 0x14014ffa6: imul rbx, r8
    rbx = t203;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t204;

    // 0x14014ffad: shl rax, 0x30
    rax = t205;

    // 0x14014ffb1: or rax, r9
    rax = t206;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t207;

    // 0x14014ffc9: neg rcx
    rcx = t208;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t209;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t210;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t211;

    // 0x14014fff8: imul rdx, rbx
    rdx = t212;

    // 0x140150003: sub r9, rdx
    r9 = t213;

    // 0x140150006: mov rdx, rax
    rdx = v7447;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x14038d5e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425c7852: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425c7863: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14265f4b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14265f4de: cmp r10, rax
    *(bytes<0>*)<sym> = 0x55d84177f90ea875;

    // 0x14265f4e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14265f4f1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x55d84177f90ea876;

    // 0x14265f4fa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x14265f506: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14265f514: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t298;
    *(uint8_t*)0x7fff001fed4e = t299;
    *(uint8_t*)0x7fff001fed4d = t300;
    *(uint8_t*)0x7fff001fed4c = t301;
    *(uint8_t*)0x7fff001fed4b = t302;
    *(uint8_t*)0x7fff001fed4a = t303;
    *(uint8_t*)0x7fff001fed49 = t304;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x14265f596: cmp rax, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x14265f5a1: adc edx, edi
    *(bytes<0>*)<sym> = t306;

    // 0x14265f5a6: cmp rax, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265f5ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0xac0f0be33db90ef9;

    // 0x14265f5dd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xac0f0be33db90efa;

    // 0x14265f5e6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3163;

    // 0x14265f5fa: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xf0;
    *(uint8_t*)0x7fff001feda6 = 0x30;
    *(uint8_t*)0x7fff001feda5 = 0xaf;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0xd6;
    *(uint8_t*)0x7fff001feda1 = 0xf5;
    *(uint64_t*)0x7fff001feda0 = v3161;

    // 0x14265f60e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3067;

    // 0x14265f615: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x14265f629: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3244;

    // 0x14265f699: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3392;

    // 0x14265f6ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265f6bf: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3265;

    // 0x14265f6ee: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3333;

    // 0x14265f6ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265f730: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x14265f749: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265f751: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x14265f7aa: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x6;
    *(uint8_t*)0x7fff001fedae = 0xc8;
    *(uint8_t*)0x7fff001fedad = 0x52;
    *(uint8_t*)0x7fff001fedac = 0xaa;
    *(uint8_t*)0x7fff001fedab = 0x75;
    *(uint8_t*)0x7fff001fedaa = 0x19;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v3736;

    // 0x14265f7b5: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t307;
    *(uint8_t*)0x7fff001fedce = t308;
    *(uint8_t*)0x7fff001fedcd = t309;
    *(uint8_t*)0x7fff001fedcc = t310;
    *(uint8_t*)0x7fff001fedcb = t311;
    *(uint8_t*)0x7fff001fedca = t312;
    *(uint8_t*)0x7fff001fedc9 = t313;
    *(uint64_t*)0x7fff001fedc8 = v3749;

    // 0x14265f7bd: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t314;
    *(uint8_t*)0x7fff001fed7e = t315;
    *(uint8_t*)0x7fff001fed7d = t316;
    *(uint8_t*)0x7fff001fed7c = t317;
    *(uint8_t*)0x7fff001fed7b = t318;
    *(uint8_t*)0x7fff001fed7a = t319;
    *(uint8_t*)0x7fff001fed79 = t320;
    *(uint64_t*)0x7fff001fed78 = v3762;

    // 0x14265f7c8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3775;

    // 0x14265f7e4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t321;
    *(uint8_t*)0x7fff001fed66 = t322;
    *(uint8_t*)0x7fff001fed65 = t323;
    *(uint8_t*)0x7fff001fed64 = t324;
    *(uint8_t*)0x7fff001fed63 = t325;
    *(uint8_t*)0x7fff001fed62 = t326;
    *(uint8_t*)0x7fff001fed61 = t327;
    *(uint64_t*)0x7fff001fed60 = v3792;

    // 0x14265f7f2: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t328;
    *(uint8_t*)0x7fff001fee1e = t329;
    *(uint8_t*)0x7fff001fee1d = t330;
    *(uint8_t*)0x7fff001fee1c = t331;
    *(uint8_t*)0x7fff001fee1b = t332;
    *(uint8_t*)0x7fff001fee1a = t333;
    *(uint8_t*)0x7fff001fee19 = t334;
    *(uint64_t*)0x7fff001fee18 = v3805;

    // 0x14265f7fd: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t335;
    *(uint8_t*)0x7fff001fedb6 = t336;
    *(uint8_t*)0x7fff001fedb5 = t337;
    *(uint8_t*)0x7fff001fedb4 = t338;
    *(uint8_t*)0x7fff001fedb3 = t339;
    *(uint8_t*)0x7fff001fedb2 = t340;
    *(uint8_t*)0x7fff001fedb1 = t341;
    *(uint64_t*)0x7fff001fedb0 = v3818;

    // 0x14265f808: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v3831;

    // 0x14265f816: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v3844;

    // 0x14265f824: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t356;
    *(uint8_t*)0x7fff001fed56 = t357;
    *(uint8_t*)0x7fff001fed55 = t358;
    *(uint8_t*)0x7fff001fed54 = t359;
    *(uint8_t*)0x7fff001fed53 = t360;
    *(uint8_t*)0x7fff001fed52 = t361;
    *(uint8_t*)0x7fff001fed51 = t362;
    *(uint64_t*)0x7fff001fed50 = v3857;

    // 0x14265f86f: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v3917;

    // 0x14265f893: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3790;

    // 0x14265f8e3: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265f912: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4130;

    // 0x14265f91d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4143;

    // 0x14265f944: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4192;

    // 0x14265fa37: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4447;

    // 0x14265fa67: mov ecx, esi
    *(bytes<0>*)<sym> = t363;

    // 0x14265fa92: mov ecx, esi
    *(bytes<0>*)<sym> = t364;

    // 0x14265fac8: mov ecx, esi
    *(bytes<0>*)<sym> = t365;

    // 0x14265fb07: mov ecx, esi
    *(bytes<0>*)<sym> = t366;

    // 0x14265fb5c: mov ecx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x14265fb75: cmp r11, rax
    *(bytes<0>*)<sym> = t368;

    // 0x14265fb80: and eax, edi
    *(bytes<0>*)<sym> = t369;

    // 0x14265fb85: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t370;
    *(uint8_t*)0x7fff001fee06 = t371;
    *(uint8_t*)0x7fff001fee05 = t372;
    *(uint8_t*)0x7fff001fee04 = t373;
    *(uint8_t*)0x7fff001fee03 = t374;
    *(uint8_t*)0x7fff001fee02 = t375;
    *(uint8_t*)0x7fff001fee01 = t376;
    *(uint64_t*)0x7fff001fee00 = v4852;

    // 0x14265fc88: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5157;

    // 0x14265fcdf: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5269;

    // 0x14265fcee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x23;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0xb3;
    *(uint8_t*)0x7fff001feddc = 0x1d;
    *(uint8_t*)0x7fff001feddb = 0xe;
    *(uint8_t*)0x7fff001fedda = 0xc;
    *(uint8_t*)0x7fff001fedd9 = 0x5d;
    *(uint64_t*)0x7fff001fedd8 = v5298;

    // 0x14265fd46: mov ecx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x14265fd75: mov ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x14265fdb4: mov ecx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x14265fde6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5607;

    // 0x14265fe17: mov ecx, r11d
    *(bytes<0>*)<sym> = t380;

    // 0x14265fe34: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x14265fe41: movzx ecx, bl
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x14265fe44: and r13d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x14265fe67: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x14265fe76: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v5783;

    // 0x14265feb7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v5875;

    // 0x14265fef6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x9f;
    *(uint8_t*)0x7fff001fedee = 0x1d;
    *(uint8_t*)0x7fff001feded = 0x6b;
    *(uint8_t*)0x7fff001fedec = 0xd1;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0x33;
    *(uint8_t*)0x7fff001fede9 = 0x13;
    *(uint64_t*)0x7fff001fede8 = v5934;

    // 0x14265ff0a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x73;
    *(uint8_t*)0x7fff001fedfe = 0xcd;
    *(uint8_t*)0x7fff001fedfd = 0x4e;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0x2;
    *(uint8_t*)0x7fff001fedfa = 0x4f;
    *(uint8_t*)0x7fff001fedf9 = 0x73;
    *(uint64_t*)0x7fff001fedf8 = v5956;

    // 0x14265ff4c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t400;
    *(uint8_t*)0x7fff001fedce = t401;
    *(uint8_t*)0x7fff001fedcd = t402;
    *(uint8_t*)0x7fff001fedcc = t403;
    *(uint8_t*)0x7fff001fedcb = t404;
    *(uint8_t*)0x7fff001fedca = t405;
    *(uint8_t*)0x7fff001fedc9 = t406;
    *(uint64_t*)0x7fff001fedc8 = v6054;

    // 0x14265ff86: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v6118;

    // 0x14265ffb8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t414;
    *(uint8_t*)0x7fff001fedd6 = t415;
    *(uint8_t*)0x7fff001fedd5 = t416;
    *(uint8_t*)0x7fff001fedd4 = t417;
    *(uint8_t*)0x7fff001fedd3 = t418;
    *(uint8_t*)0x7fff001fedd2 = t419;
    *(uint8_t*)0x7fff001fedd1 = t420;
    *(uint64_t*)0x7fff001fedd0 = v6189;

    // 0x14265fff2: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t421;
    *(uint8_t*)0x7fff001fee46 = t422;
    *(uint8_t*)0x7fff001fee45 = t423;
    *(uint8_t*)0x7fff001fee44 = t424;
    *(uint8_t*)0x7fff001fee43 = t425;
    *(uint8_t*)0x7fff001fee42 = t426;
    *(uint8_t*)0x7fff001fee41 = t427;
    *(uint64_t*)0x7fff001fee40 = v5883;

    // 0x14265fff5: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
    *(uint64_t*)0x7fff001fee48 = v6270;

    // 0x142660057: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t435;
    *(uint8_t*)0x7fff001fee76 = t436;
    *(uint8_t*)0x7fff001fee75 = t437;
    *(uint8_t*)0x7fff001fee74 = t438;
    *(uint8_t*)0x7fff001fee73 = t439;
    *(uint8_t*)0x7fff001fee72 = t440;
    *(uint8_t*)0x7fff001fee71 = t441;
    *(uint64_t*)0x7fff001fee70 = v6420;

    // 0x1426600a8: mov qword ptr [rbx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t442;
    *(uint8_t*)0x7fff001fee8e = t443;
    *(uint8_t*)0x7fff001fee8d = t444;
    *(uint8_t*)0x7fff001fee8c = t445;
    *(uint8_t*)0x7fff001fee8b = t446;
    *(uint8_t*)0x7fff001fee8a = t447;
    *(uint8_t*)0x7fff001fee89 = t448;
    *(uint64_t*)0x7fff001fee88 = v6491;

    // 0x1426600e5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t449;
    *(uint8_t*)0x7fff001fee1e = t450;
    *(uint8_t*)0x7fff001fee1d = t451;
    *(uint8_t*)0x7fff001fee1c = t452;
    *(uint8_t*)0x7fff001fee1b = t453;
    *(uint8_t*)0x7fff001fee1a = t454;
    *(uint8_t*)0x7fff001fee19 = t455;
    *(uint64_t*)0x7fff001fee18 = v6578;

    // 0x1426600f7: mov qword ptr [rbx + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v6611;

    // 0x142660174: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v6784;

    // 0x1426601d6: mov qword ptr [rbx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v6919;

    // 0x1426601e1: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v6938;

    // 0x1426601fd: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v6967;

    // 0x142660204: mov qword ptr [rbx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
    *(uint64_t*)0x7fff001fef98 = v6819;

    // 0x142660229: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v7027;

    // 0x142660266: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x14043a5d6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14043a5db;

    // 0x14043a5e3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14043a5e7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t512;
    *(uint8_t*)0x7fff001feff6 = t513;
    *(uint8_t*)0x7fff001feff5 = t514;
    *(uint8_t*)0x7fff001feff4 = t515;
    *(uint8_t*)0x7fff001feff3 = t516;
    *(uint8_t*)0x7fff001feff2 = t517;
    *(uint8_t*)0x7fff001feff1 = t518;
    *(uint64_t*)0x7fff001feff0 = v7261;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t519;
    *(uint8_t*)0x7fff001fefee = t520;
    *(uint8_t*)0x7fff001fefed = t521;
    *(uint8_t*)0x7fff001fefec = t522;
    *(uint8_t*)0x7fff001fefeb = t523;
    *(uint8_t*)0x7fff001fefea = t524;
    *(uint8_t*)0x7fff001fefe9 = t525;
    *(uint64_t*)0x7fff001fefe8 = v7269;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v7301;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v7299;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;
```
