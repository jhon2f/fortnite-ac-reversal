# Devirtualized pseudocode — chain driver_1403d88e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d88e8` |
| seed | `0x96fbd9e535c2f8d8` |
| insns_emulated | `3621` |
| expected_insns | `1139` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1113 |
| raw mem_writes | 6092 |
| stmts after lifting | 2523 |
| constant-only writes before fold | 1152 |
| constant-only writes after fold  | 1152 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258b2
```

## CSE common sub-expressions

```
    t1 = (v3957 ^ v3953)
    t2 = (v3959 * v3953)
    t3 = (v3970 >> 0x3c)
    t4 = (v3979 >> 0x20)
    t5 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
    t6 = (v3988 ^ v3966)
    t7 = (v4004 ^ v4002)
    t8 = (v4006 * v4002)
    t9 = (v4017 >> 0x3c)
   t10 = (v4037 >> 0x20)
   t11 = (v4039 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t12 = (v3995 * v3953)
   t13 = (v4046 ^ v4013)
   t14 = (v4057 * v4002)
   t15 = (v4068 + v3044)
   t16 = (v4084 + v3612)
   t17 = (v4064 ^ v4053)
   t18 = (v4143 ^ v4136)
   t19 = concat(extract<63:8>(v4013), ((v4150 == 1) ? 0x1 : 0x0))
   t20 = (v3955 ^ v4165)
   t21 = (v4169 * v4165)
   t22 = (v4180 >> 0x3c)
   t23 = (v4189 >> 0x20)
   t24 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t25 = (v4198 ^ v4176)
   t26 = (v4209 * v4165)
   t27 = (v4216 ^ v4053)
   t28 = (v4227 ^ v4220)
   t29 = concat(extract<63:8>(v4176), ((v4234 == 1) ? 0x1 : 0x0))
   t30 = (v4167 ^ v4249)
   t31 = (v4251 * v4249)
   t32 = (v4262 >> 0x3c)
   t33 = (v4271 >> 0x20)
   t34 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t35 = (v4280 ^ v4258)
   t36 = (v4287 * v4249)
   t37 = (v4294 ^ v4053)
   t38 = concat(extract<63:8>(v4176), (((v4234 == 1) ? 0x1 : 0x0) & ((v4150 == 1) ? 0x1 : 0x0)))
   t39 = (v4312 ^ v4298)
   t40 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4341)
   t42 = (v4355 ^ v4351)
   t43 = (v4357 * v4351)
   t44 = (v4368 >> 0x3c)
   t45 = (v4377 >> 0x20)
   t46 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t47 = (v4386 ^ v4364)
   t48 = (v4410 * v4351)
   t49 = (v4423 ^ v4421)
   t50 = (v4425 * v4421)
   t51 = (v4436 >> 0x3c)
   t52 = (v4445 >> 0x20)
   t53 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t54 = (v4454 ^ v4432)
   t55 = (v4461 * v4421)
   t56 = (v4417 ^ v4468)
   t57 = (v4481 ^ v4479)
   t58 = (v4496 * v4479)
   t59 = (v4507 >> 0x3c)
   t60 = (v4516 >> 0x20)
   t61 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t62 = (v4532 ^ v4472)
   t63 = (v4525 ^ v4503)
   t64 = (v4541 * v4479)
   t65 = (v4548 ^ v4468)
   t66 = (v4559 ^ v4552)
   t67 = zext<?>(v4569)
   t68 = zext<?>(v4579)
   t69 = (v4561 | v4534)
   t70 = concat(0x0, ((v4612 == 1) ? 0x1 : 0x0))
   t71 = (v4629 ^ v4627)
   t72 = (v4631 * v4627)
   t73 = (v4642 >> 0x3c)
   t74 = (v4651 >> 0x20)
   t75 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t76 = (v4660 ^ v4638)
   t77 = (v4680 * v4627)
   t78 = (v4687 ^ v4468)
   t79 = (v4698 ^ v4691)
   t80 = concat(0x0, ((v4705 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4722)
   t82 = (v4723 | v4587)
   t83 = (v4750 * v4741)
   t84 = (v4760 - v4752)
   t85 = (v4780 + v4752)
   t86 = (v4788 + v4798)
   t87 = (v4842 * v4756)
   t88 = (v4844 - v4883)
   t89 = (v4883 + v4825)
   t90 = (v4854 - v4895)
   t91 = (v4917 - v4925)
   t92 = (v4937 + v4929)
   t93 = (v4895 + v4778)
   t94 = (v4947 + v4925)
   t95 = (v4955 + v4965)
   t96 = (v5044 * v4756)
   t97 = (v5061 - v5057)
   t98 = (v5063 + 0xffffffffffffffc8)
   t99 = (v5034 - v5057)
  t100 = (v5083 - v5079)
  t101 = (v5099 + v5091)
  t102 = (v5057 + v5010)
  t103 = (v5109 + v5079)
  t104 = (v5129 * v4756)
  t105 = (v2879 - v5137)
  t106 = (v5141 + v5125)
  t107 = (v5190 - v5137)
  t108 = (v5202 - v5198)
  t109 = (v5218 + v5210)
  t110 = (v5137 + v5010)
  t111 = (v5228 + v5198)
  t112 = (v5314 ^ v5310)
  t113 = (v5316 * v5310)
  t114 = (v5327 >> 0x3c)
  t115 = (v5336 >> 0x20)
  t116 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
  t117 = (v5345 ^ v5323)
  t118 = (v5361 ^ v5359)
  t119 = (v5363 * v5359)
  t120 = (v5374 >> 0x3c)
  t121 = (v5383 >> 0x20)
  t122 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t123 = (v5352 * v5310)
  t124 = (v5392 ^ v5370)
  t125 = (v5403 * v5359)
  t126 = (v5399 ^ v5410)
  t127 = (v5423 ^ v5421)
  t128 = (v5425 * v5421)
  t129 = (v5436 >> 0x3c)
  t130 = (v5445 >> 0x20)
  t131 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
  t132 = (v5461 ^ v5414)
  t133 = (v5454 ^ v5432)
  t134 = (v5470 * v5421)
  t135 = (v5477 ^ v5410)
  t136 = (v5488 ^ v5481)
  t137 = (v5511 * v5507)
  t138 = (v5490 | v5463)
  t139 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t140 = (v5580 ^ v5578)
  t141 = (v5582 * v5578)
  t142 = (v5593 >> 0x3c)
  t143 = (v5602 >> 0x20)
  t144 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t145 = (v5611 ^ v5589)
  t146 = (v5629 * v5578)
  t147 = (v5636 ^ v5410)
  t148 = concat(0x0, ((v5662 == 1) ? 0x1 : 0x0))
  t149 = (v5312 ^ v5668)
  t150 = (v5670 * v5668)
  t151 = (v5681 >> 0x3c)
  t152 = (v5690 >> 0x20)
  t153 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
  t154 = zext<?>(v5706)
  t155 = (v5699 ^ v5677)
  t156 = (v5725 * v5668)
  t157 = (v5732 ^ v5410)
  t158 = (v5785 + v5736)
  t159 = (v5946 * v5509)
  t160 = (v5787 + v5954)
  t161 = (v5958 * v5707)
  t162 = (v5954 - v5966)
  t163 = (v6000 + v5992)
  t164 = (v6171 + v5992)
  t165 = (v6178 - v6010)
  t166 = (v6236 + v6186)
  t167 = (v5513 + v2792)
  t168 = (v6509 + v5966)
  t169 = (v5992 - v6010)
  t170 = (v6517 + v6010)
  t171 = (v6557 + v6541)
  t172 = (v6541 - v6567)
  t173 = (v6549 + v6567)
  t174 = (v6587 + v6579)
  t175 = (v6571 + v6601)
  t176 = (v6691 | v6693)
  t177 = (v6683 * v6695)
  t178 = (v6713 + v6632)
  t179 = (v6742 & v6746)
  t180 = (v6755 | v6748)
  t181 = (v6764 * v6757)
  t182 = (v6744 - v6717)
  t183 = -(v6717)
  t184 = (v6815 - v6811)
  t185 = (v6766 - v6717)
  t186 = (v6831 - v6811)
  t187 = (v6811 + v6717)
  t188 = (v6839 - v6855)
  t189 = (v6847 + v6855)
  t190 = (v6770 | v6693)
  t191 = (v7060 | v7053)
  t192 = (v7062 | v4723)
  t193 = (v7076 - v7035)
  t194 = (v7086 * v7069)
  t195 = (v7105 - v7035)
  t196 = (v7107 - v7088)
  t197 = (v7078 - v7088)
  t198 = (v7088 + v7035)
  t199 = (v7142 + v7150)
  t200 = (v7134 - v7150)
  t201 = (v7193 - v7195)
  t202 = (v7207 | v6500)
  t203 = (v7197 * v7214)
  t204 = (v7223 + v7195)
  t205 = (v7248 - v7241)
  t206 = (v7258 + v7250)
  t207 = (v7260 * v7227)
  t208 = (v7270 + v7278)
  t209 = (v7310 - v7303)
  t210 = (v7320 + v7312)
  t211 = (v7322 * v7227)
  t212 = (v7332 + v7340)
  t213 = (v7383 | v4607)
  t214 = concat(0x0, ((v7390 == 0) ? 0x1 : 0x0))
  t215 = (v7394 | v4145)
  t216 = (v7396 | v4229)
  t217 = concat(0x0, ((v7415 == 0) ? 0x1 : 0x0))
  t218 = zext<?>(v7491)
  t219 = (v7492 | v7053)
  t220 = (v7499 | v7221)
  t221 = (v7508 * v7368)
  t222 = (v7366 - v7515)
  t223 = (v7515 + v7356)
  t224 = (v7535 + v7527)
  t225 = (v7656 - v7624)
  t226 = (v7666 * v7658)
  t227 = (v7646 & v7672)
  t228 = (v7635 >> 0x22)
  t229 = zext<?>(v7706)
  t230 = zext<?>(v7722)
  t231 = zext<?>(v7746)
  t232 = (v7747 << 0x22)
  t233 = (v7762 + v7755)
  t234 = (v7668 + v7624)
  t235 = (v7770 - v7668)
  t236 = (v7658 - v7668)
  t237 = (v7778 + v7796)
  t238 = (v7788 - v7796)
  t239 = zext<?>(v7841)
  t240 = concat(extract<63:8>(v7842), (((v4326 == 1) ? 0x1 : 0x0) & v4576))
  t241 = zext<?>(v7863)
  t242 = (v7864 | v7855)
  t243 = -(v7866)
  t244 = (v7889 * v7881)
  t245 = (v7891 + v7866)
  t246 = (v7895 - v7891)
  t247 = (v7881 - v7891)
  t248 = (v7903 + v7923)
  t249 = (v7913 - v7923)
  t250 = (v7947 * v4756)
  t251 = (v7959 + v7955)
  t252 = (v7961 * v5707)
  t253 = (v7955 - v7969)
  t254 = (v7981 + v7973)
  t255 = (v7973 - v7991)
  t256 = (v8003 + v7995)
  t257 = (v8035 + v7927)
  t258 = (v8069 - v8062)
  t259 = (v8079 + v8071)
  t260 = (v8081 * v8099)
  t261 = (v8091 + v8101)
  t262 = (v8126 - v8124)
  t263 = (v8128 * v8099)
  t264 = (v8136 + v8124)
  t265 = zext<?>(v8161)
  t266 = (v8164 - v8162)
  t267 = (v8166 * v8099)
  t268 = (v8174 + v8162)
  t269 = (v8197 - v8199)
  t270 = (v8211 * v8201)
  t271 = (v8219 - v8199)
  t272 = (v8226 - v8213)
  t273 = (v8242 + v8234)
  t274 = (v8213 + v8199)
  t275 = (v8201 - v8213)
  t276 = (v8252 + v8262)
  t277 = (v8254 - v8262)
  t278 = (v8307 * v7107)
  t279 = (v8309 + v7035)
  t280 = (v8344 * v8336)
  t281 = -(v8346)
  t282 = (v8336 - v8346)
  t283 = (v8360 + v8384)
  t284 = (v8376 - v8384)
  t285 = (v8435 + v8427)
  t286 = (v8427 - v8445)
  t287 = (v8458 + v8466)
  t288 = (v8533 * v8466)
  t289 = (v8535 + v2966)
  t290 = (v8539 + v7969)
  t291 = (v8547 + v7991)
  t292 = (v8563 + v8445)
  t293 = (v8579 + v6643)
  t294 = (v8595 + v8587)
  t295 = (v8771 * v8769)
  t296 = (v8777 >> 0x20)
  t297 = (v8786 >> 0x3c)
  t298 = (v8779 >> (zext<64>(extract<7:0>(v8788)) & 0x3f))
  t299 = (v8795 ^ v8773)
  t300 = (v8804 * v8769)
  t301 = (v8811 ^ v8765)
  t302 = (v8767 << 0x30)
  t303 = (v8822 | v8661)
  t304 = (v8836 * v8815)
  t305 = -(v8838)
  t306 = (v8854 * v8815)
  t307 = (v8860 ^ v8765)
  t308 = (v8862 ^ v8856)
  t309 = (v8876 * v8815)
  t310 = (v8882 - v8878)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v2805)
  t396 = extract<55:48>(v2805)
  t397 = extract<47:40>(v2805)
  t398 = extract<39:32>(v2805)
  t399 = extract<31:24>(v2805)
  t400 = extract<23:16>(v2805)
  t401 = extract<15:8>(v2805)
  t402 = extract<63:56>(v2818)
  t403 = extract<55:48>(v2818)
  t404 = extract<47:40>(v2818)
  t405 = extract<39:32>(v2818)
  t406 = extract<31:24>(v2818)
  t407 = extract<23:16>(v2818)
  t408 = extract<15:8>(v2818)
  t409 = extract<63:56>(v2940)
  t410 = extract<55:48>(v2940)
  t411 = extract<47:40>(v2940)
  t412 = extract<39:32>(v2940)
  t413 = extract<31:24>(v2940)
  t414 = extract<23:16>(v2940)
  t415 = extract<15:8>(v2940)
  t416 = extract<63:56>(v2953)
  t417 = extract<55:48>(v2953)
  t418 = extract<47:40>(v2953)
  t419 = extract<39:32>(v2953)
  t420 = extract<31:24>(v2953)
  t421 = extract<23:16>(v2953)
  t422 = extract<15:8>(v2953)
  t423 = extract<63:56>(v2979)
  t424 = extract<55:48>(v2979)
  t425 = extract<47:40>(v2979)
  t426 = extract<39:32>(v2979)
  t427 = extract<31:24>(v2979)
  t428 = extract<23:16>(v2979)
  t429 = extract<15:8>(v2979)
  t430 = extract<63:56>(v3005)
  t431 = extract<55:48>(v3005)
  t432 = extract<47:40>(v3005)
  t433 = extract<39:32>(v3005)
  t434 = extract<31:24>(v3005)
  t435 = extract<23:16>(v3005)
  t436 = extract<15:8>(v3005)
  t437 = extract<63:56>(v3018)
  t438 = extract<55:48>(v3018)
  t439 = extract<47:40>(v3018)
  t440 = extract<39:32>(v3018)
  t441 = extract<31:24>(v3018)
  t442 = extract<23:16>(v3018)
  t443 = extract<15:8>(v3018)
  t444 = extract<63:56>(v3031)
  t445 = extract<55:48>(v3031)
  t446 = extract<47:40>(v3031)
  t447 = extract<39:32>(v3031)
  t448 = extract<31:24>(v3031)
  t449 = extract<23:16>(v3031)
  t450 = extract<15:8>(v3031)
  t451 = extract<63:56>(v3044)
  t452 = extract<55:48>(v3044)
  t453 = extract<47:40>(v3044)
  t454 = extract<39:32>(v3044)
  t455 = extract<31:24>(v3044)
  t456 = extract<23:16>(v3044)
  t457 = extract<15:8>(v3044)
  t458 = extract<63:56>(v3057)
  t459 = extract<55:48>(v3057)
  t460 = extract<47:40>(v3057)
  t461 = extract<39:32>(v3057)
  t462 = extract<31:24>(v3057)
  t463 = extract<23:16>(v3057)
  t464 = extract<15:8>(v3057)
  t465 = extract<63:56>(v3070)
  t466 = extract<55:48>(v3070)
  t467 = extract<47:40>(v3070)
  t468 = extract<39:32>(v3070)
  t469 = extract<31:24>(v3070)
  t470 = extract<23:16>(v3070)
  t471 = extract<15:8>(v3070)
  t472 = extract<63:56>(v3519)
  t473 = extract<55:48>(v3519)
  t474 = extract<47:40>(v3519)
  t475 = extract<39:32>(v3519)
  t476 = extract<31:24>(v3519)
  t477 = extract<23:16>(v3519)
  t478 = extract<15:8>(v3519)
  t479 = extract<63:56>(v4145)
  t480 = extract<55:48>(v4145)
  t481 = extract<47:40>(v4145)
  t482 = extract<39:32>(v4145)
  t483 = extract<31:24>(v4145)
  t484 = extract<23:16>(v4145)
  t485 = extract<15:8>(v4145)
  t486 = extract<63:56>(v4229)
  t487 = extract<55:48>(v4229)
  t488 = extract<47:40>(v4229)
  t489 = extract<39:32>(v4229)
  t490 = extract<31:24>(v4229)
  t491 = extract<23:16>(v4229)
  t492 = extract<15:8>(v4229)
  t493 = extract<63:56>(v4321)
  t494 = extract<55:48>(v4321)
  t495 = extract<47:40>(v4321)
  t496 = extract<39:32>(v4321)
  t497 = extract<31:24>(v4321)
  t498 = extract<23:16>(v4321)
  t499 = extract<15:8>(v4321)
  t500 = extract<31:0>(v4339)
  t501 = ((v4326 == 1) ? 0x1 : 0x0)
  t502 = extract<63:56>(v4353)
  t503 = extract<55:48>(v4353)
  t504 = extract<47:40>(v4353)
  t505 = extract<39:32>(v4353)
  t506 = extract<31:24>(v4353)
  t507 = extract<23:16>(v4353)
  t508 = extract<15:8>(v4353)
  t509 = (((v4234 == 1) ? 0x1 : 0x0) & ((v4150 == 1) ? 0x1 : 0x0))
  t510 = zext<?>(v4568)
  t511 = extract<31:24>(v4569)
  t512 = extract<23:16>(v4569)
  t513 = extract<15:8>(v4569)
  t514 = (v4569 & v4341)
  t515 = extract<63:56>(v4580)
  t516 = extract<55:48>(v4580)
  t517 = extract<47:40>(v4580)
  t518 = extract<39:32>(v4580)
  t519 = extract<31:24>(v4579)
  t520 = extract<23:16>(v4579)
  t521 = extract<15:8>(v4579)
  t522 = extract<63:56>(v4607)
  t523 = extract<55:48>(v4607)
  t524 = extract<47:40>(v4607)
  t525 = extract<39:32>(v4607)
  t526 = extract<31:24>(v4607)
  t527 = extract<23:16>(v4607)
  t528 = extract<15:8>(v4607)
  t529 = extract<63:56>(v4088)
  t530 = extract<55:48>(v4088)
  t531 = extract<47:40>(v4088)
  t532 = extract<39:32>(v4088)
  t533 = extract<31:24>(v4088)
  t534 = extract<23:16>(v4088)
  t535 = extract<15:8>(v4088)
  t536 = extract<63:56>(v4700)
  t537 = extract<55:48>(v4700)
  t538 = extract<47:40>(v4700)
  t539 = extract<39:32>(v4700)
  t540 = extract<31:24>(v4700)
  t541 = extract<23:16>(v4700)
  t542 = extract<15:8>(v4700)
  t543 = (extract<31:0>(v4720) & extract<31:0>(v4625))
  t544 = extract<63:56>(v4723)
  t545 = extract<55:48>(v4723)
  t546 = extract<47:40>(v4723)
  t547 = extract<39:32>(v4723)
  t548 = extract<31:24>(v4722)
  t549 = extract<23:16>(v4722)
  t550 = extract<15:8>(v4722)
  t551 = extract<63:56>(v4802)
  t552 = extract<55:48>(v4802)
  t553 = extract<47:40>(v4802)
  t554 = extract<39:32>(v4802)
  t555 = extract<31:24>(v4802)
  t556 = extract<23:16>(v4802)
  t557 = extract<15:8>(v4802)
  t558 = extract<63:56>(v4756)
  t559 = extract<55:48>(v4756)
  t560 = extract<47:40>(v4756)
  t561 = extract<39:32>(v4756)
  t562 = extract<31:24>(v4756)
  t563 = extract<23:16>(v4756)
  t564 = extract<15:8>(v4756)
  t565 = (v5640 - v5647)
  t566 = (extract<31:0>(v5666) & extract<31:0>(v5576))
  t567 = extract<63:56>(v5707)
  t568 = extract<55:48>(v5707)
  t569 = extract<47:40>(v5707)
  t570 = extract<39:32>(v5707)
  t571 = extract<31:24>(v5706)
  t572 = extract<23:16>(v5706)
  t573 = extract<15:8>(v5706)
  t574 = extract<63:56>(v6643)
  t575 = extract<55:48>(v6643)
  t576 = extract<47:40>(v6643)
  t577 = extract<39:32>(v6643)
  t578 = extract<31:24>(v6643)
  t579 = extract<23:16>(v6643)
  t580 = extract<15:8>(v6643)
  t581 = extract<63:56>(v6695)
  t582 = extract<55:48>(v6695)
  t583 = extract<47:40>(v6695)
  t584 = extract<39:32>(v6695)
  t585 = extract<31:24>(v6695)
  t586 = extract<23:16>(v6695)
  t587 = extract<15:8>(v6695)
  t588 = extract<63:56>(v7069)
  t589 = extract<55:48>(v7069)
  t590 = extract<47:40>(v7069)
  t591 = extract<39:32>(v7069)
  t592 = extract<31:24>(v7069)
  t593 = extract<23:16>(v7069)
  t594 = extract<15:8>(v7069)
  t595 = extract<63:56>(v7107)
  t596 = extract<55:48>(v7107)
  t597 = extract<47:40>(v7107)
  t598 = extract<39:32>(v7107)
  t599 = extract<31:24>(v7107)
  t600 = extract<23:16>(v7107)
  t601 = extract<15:8>(v7107)
  t602 = extract<63:56>(v7227)
  t603 = extract<55:48>(v7227)
  t604 = extract<47:40>(v7227)
  t605 = extract<39:32>(v7227)
  t606 = extract<31:24>(v7227)
  t607 = extract<23:16>(v7227)
  t608 = extract<15:8>(v7227)
  t609 = extract<63:56>(v7419)
  t610 = extract<55:48>(v7419)
  t611 = extract<47:40>(v7419)
  t612 = extract<39:32>(v7419)
  t613 = extract<31:24>(v7419)
  t614 = extract<23:16>(v7419)
  t615 = extract<15:8>(v7419)
  t616 = extract<63:56>(v6879)
  t617 = extract<55:48>(v6879)
  t618 = extract<47:40>(v6879)
  t619 = extract<39:32>(v6879)
  t620 = extract<31:24>(v6879)
  t621 = extract<23:16>(v6879)
  t622 = extract<15:8>(v6879)
  t623 = extract<63:56>(v7185)
  t624 = extract<55:48>(v7185)
  t625 = extract<47:40>(v7185)
  t626 = extract<39:32>(v7185)
  t627 = extract<31:24>(v7185)
  t628 = extract<23:16>(v7185)
  t629 = extract<15:8>(v7185)
  t630 = extract<63:56>(v7229)
  t631 = extract<55:48>(v7229)
  t632 = extract<47:40>(v7229)
  t633 = extract<39:32>(v7229)
  t634 = extract<31:24>(v7229)
  t635 = extract<23:16>(v7229)
  t636 = extract<15:8>(v7229)
  t637 = extract<63:56>(v7293)
  t638 = extract<55:48>(v7293)
  t639 = extract<47:40>(v7293)
  t640 = extract<39:32>(v7293)
  t641 = extract<31:24>(v7293)
  t642 = extract<23:16>(v7293)
  t643 = extract<15:8>(v7293)
  t644 = extract<63:56>(v7344)
  t645 = extract<55:48>(v7344)
  t646 = extract<47:40>(v7344)
  t647 = extract<39:32>(v7344)
  t648 = extract<31:24>(v7344)
  t649 = extract<23:16>(v7344)
  t650 = extract<15:8>(v7344)
  t651 = (extract<31:0>(v7489) & extract<31:0>(v7392))
  t652 = extract<63:56>(v7551)
  t653 = extract<55:48>(v7551)
  t654 = extract<47:40>(v7551)
  t655 = extract<39:32>(v7551)
  t656 = extract<31:24>(v7551)
  t657 = extract<23:16>(v7551)
  t658 = extract<15:8>(v7551)
  t659 = extract<31:0>(v7690)
  t660 = (extract<31:0>(v7690) + zext<?>(v7716))
  t661 = (v7722 - (v7706 + zext<?>(v7740)))
  t662 = extract<63:56>(v7822)
  t663 = extract<55:48>(v7822)
  t664 = extract<47:40>(v7822)
  t665 = extract<39:32>(v7822)
  t666 = extract<31:24>(v7822)
  t667 = extract<23:16>(v7822)
  t668 = extract<15:8>(v7822)
  t669 = (((v4326 == 1) ? 0x1 : 0x0) & v4576)
  t670 = zext<?>(v7862)
  t671 = extract<63:56>(v8039)
  t672 = extract<55:48>(v8039)
  t673 = extract<47:40>(v8039)
  t674 = extract<39:32>(v8039)
  t675 = extract<31:24>(v8039)
  t676 = extract<23:16>(v8039)
  t677 = extract<15:8>(v8039)
  t678 = extract<63:56>(v8105)
  t679 = extract<55:48>(v8105)
  t680 = extract<47:40>(v8105)
  t681 = extract<39:32>(v8105)
  t682 = extract<31:24>(v8105)
  t683 = extract<23:16>(v8105)
  t684 = extract<15:8>(v8105)
  t685 = extract<63:56>(v8140)
  t686 = extract<55:48>(v8140)
  t687 = extract<47:40>(v8140)
  t688 = extract<39:32>(v8140)
  t689 = extract<31:24>(v8140)
  t690 = extract<23:16>(v8140)
  t691 = extract<15:8>(v8140)
  t692 = extract<31:0>(v8159)
  t693 = extract<63:56>(v8178)
  t694 = extract<55:48>(v8178)
  t695 = extract<47:40>(v8178)
  t696 = extract<39:32>(v8178)
  t697 = extract<31:24>(v8178)
  t698 = extract<23:16>(v8178)
  t699 = extract<15:8>(v8178)
  t700 = extract<63:56>(v8288)
  t701 = extract<55:48>(v8288)
  t702 = extract<47:40>(v8288)
  t703 = extract<39:32>(v8288)
  t704 = extract<31:24>(v8288)
  t705 = extract<23:16>(v8288)
  t706 = extract<15:8>(v8288)
  t707 = extract<63:56>(v8313)
  t708 = extract<55:48>(v8313)
  t709 = extract<47:40>(v8313)
  t710 = extract<39:32>(v8313)
  t711 = extract<31:24>(v8313)
  t712 = extract<23:16>(v8313)
  t713 = extract<15:8>(v8313)
  t714 = extract<63:56>(v8408)
  t715 = extract<55:48>(v8408)
  t716 = extract<47:40>(v8408)
  t717 = extract<39:32>(v8408)
  t718 = extract<31:24>(v8408)
  t719 = extract<23:16>(v8408)
  t720 = extract<15:8>(v8408)
  t721 = extract<63:56>(v8643)
  t722 = extract<55:48>(v8643)
  t723 = extract<47:40>(v8643)
  t724 = extract<39:32>(v8643)
  t725 = extract<31:24>(v8643)
  t726 = extract<23:16>(v8643)
  t727 = extract<15:8>(v8643)
  t728 = extract<63:56>(v8651)
  t729 = extract<55:48>(v8651)
  t730 = extract<47:40>(v8651)
  t731 = extract<39:32>(v8651)
  t732 = extract<31:24>(v8651)
  t733 = extract<23:16>(v8651)
  t734 = extract<15:8>(v8651)
  t735 = extract<63:56>(v8683)
  t736 = extract<55:48>(v8683)
  t737 = extract<47:40>(v8683)
  t738 = extract<39:32>(v8683)
  t739 = extract<31:24>(v8683)
  t740 = extract<23:16>(v8683)
  t741 = extract<15:8>(v8683)
  t742 = extract<63:56>(v8681)
  t743 = extract<55:48>(v8681)
  t744 = extract<47:40>(v8681)
  t745 = extract<39:32>(v8681)
  t746 = extract<31:24>(v8681)
  t747 = extract<23:16>(v8681)
  t748 = extract<15:8>(v8681)
  t749 = extract<7:0>(v8829)
  t750 = (0x2 * extract<7:0>(v8829))
  t751 = (0x3 * extract<7:0>(v8829))
  t752 = (0x4 * extract<7:0>(v8829))
  t753 = (0x5 * extract<7:0>(v8829))
  t754 = (0x6 * extract<7:0>(v8829))
  t755 = (0x7 * extract<7:0>(v8829))
  t756 = (0x8 * extract<7:0>(v8829))
  t757 = (0x9 * extract<7:0>(v8829))
  t758 = (0xa * extract<7:0>(v8829))
  t759 = (0xb * extract<7:0>(v8829))
  t760 = (0xc * extract<7:0>(v8829))
  t761 = (0xd * extract<7:0>(v8829))
  t762 = (0xe * extract<7:0>(v8829))
  t763 = (0xf * extract<7:0>(v8829))
  t764 = (0x10 * extract<7:0>(v8829))
  t765 = (0x11 * extract<7:0>(v8829))
  t766 = (0x12 * extract<7:0>(v8829))
  t767 = (0x13 * extract<7:0>(v8829))
  t768 = (0x14 * extract<7:0>(v8829))
  t769 = (0x15 * extract<7:0>(v8829))
  t770 = (0x16 * extract<7:0>(v8829))
  t771 = (0x17 * extract<7:0>(v8829))
  t772 = (0x18 * extract<7:0>(v8829))
  t773 = (0x19 * extract<7:0>(v8829))
  t774 = (0x1a * extract<7:0>(v8829))
  t775 = (0x1b * extract<7:0>(v8829))
  t776 = (0x1c * extract<7:0>(v8829))
  t777 = (0x1d * extract<7:0>(v8829))
  t778 = (0x1e * extract<7:0>(v8829))
  t779 = (0x1f * extract<7:0>(v8829))
  t780 = (0x20 * extract<7:0>(v8829))
  t781 = (0x21 * extract<7:0>(v8829))
  t782 = (0x22 * extract<7:0>(v8829))
  t783 = (0x23 * extract<7:0>(v8829))
  t784 = (0x24 * extract<7:0>(v8829))
  t785 = (0x25 * extract<7:0>(v8829))
  t786 = (0x26 * extract<7:0>(v8829))
  t787 = (0x27 * extract<7:0>(v8829))
  t788 = (0x28 * extract<7:0>(v8829))
  t789 = (0x29 * extract<7:0>(v8829))
  t790 = (0x2a * extract<7:0>(v8829))
  t791 = (0x2b * extract<7:0>(v8829))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141387b84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425d3b90: mov rbp, rsp
    rbp = v2770;

    // 0x1425d3b9a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425d3ba5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425d3bae: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425d3bba: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1425d3bc2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1425d3c05: mov rcx, r15
    rcx = v2879;

    // 0x1425d3c24: imul rdx, rdi
    rdx = v2899;

    // 0x1425d3c2e: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1425d3c3a: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1425d3c49: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425d3c55: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1425d3c64: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1425d3c70: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1425d3c7f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1425d3c8e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1425d3c9d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1425d3cac: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1425d3cbb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425d3ce5: mov rcx, r15
    rcx = v2879;

    // 0x1425d3cf8: imul rdx, rdi
    rdx = v3117;

    // 0x1425d3d1d: mov rcx, r15
    rcx = v2879;

    // 0x1425d3d30: imul rdx, rdi
    rdx = v3179;

    // 0x1425d3d55: mov rcx, r15
    rcx = v2879;

    // 0x1425d3d68: imul rdx, rdi
    rdx = v3241;

    // 0x1425d3d8d: mov rcx, r15
    rcx = v2879;

    // 0x1425d3da0: imul rdx, rdi
    rdx = v3303;

    // 0x1425d3dc5: mov rcx, r15
    rcx = v2879;

    // 0x1425d3dd8: imul rdx, rdi
    rdx = v3365;

    // 0x1425d3dfd: mov rcx, r15
    rcx = v2879;

    // 0x1425d3e10: imul rdx, rdi
    rdx = v3427;

    // 0x1425d3e35: mov rcx, r15
    rcx = v2879;

    // 0x1425d3e48: imul rdx, rdi
    rdx = v3489;

    // 0x1425d3e5c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3044;

    // 0x1425d3e74: mov rax, r15
    rax = v2879;

    // 0x1425d3e87: imul rcx, rdi
    rcx = v3553;

    // 0x1425d3eb8: mov r10, r11
    r10 = v2831;

    // 0x1425d3ef4: mov r14, qword ptr [rbp - 0x80]
    r14 = v2966;

    // 0x1425d3f17: imul rcx, rdi
    rcx = v3711;

    // 0x1425d3f1f: imul rax, rdi
    rax = v3703;

    // 0x1425d3f39: mov rdi, rdx
    rdi = v3771;

    // 0x1425d3f50: mov rdx, r9
    rdx = v3784;

    // 0x1425d3f53: mov rsi, r10
    rsi = v3610;

    // 0x1425d3f71: mov rdx, rsi
    rdx = v3788;

    // 0x1425d3f7a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2992;

    // 0x1425d3f8c: add rdx, r10
    rdx = v3880;

    // 0x1425d3fa5: imul rcx, rdi
    rcx = v3906;

    // 0x1425d3fba: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2818;

    // 0x1425d3fc1: mov r10, rdx
    r10 = v3955;

    // 0x1425d3fc4: xor r10, rax
    r10 = t1;

    // 0x1425d3fc7: imul r10, rax
    r10 = t2;

    // 0x1425d3fcb: mov rcx, r10
    rcx = v3966;

    // 0x1425d3fce: shr rcx, 0x3c
    rcx = t3;

    // 0x1425d3fd2: mov rsi, r10
    rsi = v3966;

    // 0x1425d3fd5: shr rsi, 0x20
    rsi = t4;

    // 0x1425d3fd9: shr rsi, cl
    rsi = t5;

    // 0x1425d3fdc: xor rsi, r10
    rsi = t6;

    // 0x1425d3fe9: mov rbx, rdx
    rbx = v3955;

    // 0x1425d3fec: xor rbx, r10
    rbx = t7;

    // 0x1425d3fef: imul rbx, r10
    rbx = t8;

    // 0x1425d3ff3: mov rcx, rbx
    rcx = v4013;

    // 0x1425d3ff6: shr rcx, 0x3c
    rcx = t9;

    // 0x1425d4001: mov r12, rbx
    r12 = v4013;

    // 0x1425d4004: shr r12, 0x20
    r12 = t10;

    // 0x1425d4008: shr r12, cl
    r12 = t11;

    // 0x1425d400b: imul rsi, rax
    rsi = t12;

    // 0x1425d400f: xor r12, rbx
    r12 = t13;

    // 0x1425d4012: imul r12, r10
    r12 = t14;

    // 0x1425d401a: add r13, qword ptr [rbp - 0x98]
    r13 = t15;

    // 0x1425d4021: imul r13, rdi
    r13 = v4076;

    // 0x1425d4025: add r13, qword ptr [rbp - 0x78]
    r13 = t16;

    // 0x1425d404b: mov r14, rax
    r14 = v4098;

    // 0x1425d404e: xor r12, rsi
    r12 = t17;

    // 0x1425d405b: xor rax, r12
    rax = t18;

    // 0x1425d4065: sete bl
    rbx = t19;

    // 0x1425d4072: mov rdi, rdx
    rdi = v3955;

    // 0x1425d4075: xor rdx, r12
    rdx = t20;

    // 0x1425d4078: imul rdx, r12
    rdx = t21;

    // 0x1425d407c: mov rcx, rdx
    rcx = v4176;

    // 0x1425d407f: shr rcx, 0x3c
    rcx = t22;

    // 0x1425d4083: mov rax, rdx
    rax = v4176;

    // 0x1425d4086: shr rax, 0x20
    rax = t23;

    // 0x1425d408a: shr rax, cl
    rax = t24;

    // 0x1425d4097: mov r10, qword ptr [rcx + r8]
    r10 = v3519;

    // 0x1425d409b: xor rax, rdx
    rax = t25;

    // 0x1425d409e: imul rax, r12
    rax = t26;

    // 0x1425d40a2: xor rax, rsi
    rax = t27;

    // 0x1425d40af: xor rcx, rax
    rcx = t28;

    // 0x1425d40b9: sete dl
    rdx = t29;

    // 0x1425d40c6: xor rdi, rax
    rdi = t30;

    // 0x1425d40c9: imul rdi, rax
    rdi = t31;

    // 0x1425d40cd: mov rcx, rdi
    rcx = v4258;

    // 0x1425d40d0: shr rcx, 0x3c
    rcx = t32;

    // 0x1425d40d4: mov r12, rdi
    r12 = v4258;

    // 0x1425d40d7: shr r12, 0x20
    r12 = t33;

    // 0x1425d40db: shr r12, cl
    r12 = t34;

    // 0x1425d40de: xor r12, rdi
    r12 = t35;

    // 0x1425d40e1: imul r12, rax
    r12 = t36;

    // 0x1425d40e5: xor r12, rsi
    r12 = t37;

    // 0x1425d40e8: and dl, bl
    rdx = t38;

    // 0x1425d40f6: xor rcx, r12
    rcx = t39;

    // 0x1425d4100: sete al
    rax = t40;

    // 0x1425d4103: mov edi, eax
    rdi = t41;

    // 0x1425d4115: mov r12, r10
    r12 = v4207;

    // 0x1425d4118: mov rsi, r10
    rsi = v4207;

    // 0x1425d411b: xor rsi, rax
    rsi = t42;

    // 0x1425d411e: imul rsi, rax
    rsi = t43;

    // 0x1425d4122: mov rcx, rsi
    rcx = v4364;

    // 0x1425d4125: shr rcx, 0x3c
    rcx = t44;

    // 0x1425d4129: mov rbx, rsi
    rbx = v4364;

    // 0x1425d412c: shr rbx, 0x20
    rbx = t45;

    // 0x1425d4130: shr rbx, cl
    rbx = t46;

    // 0x1425d4133: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3612;

    // 0x1425d4137: mov r8, qword ptr [rbp - 0x20]
    r8 = v3642;

    // 0x1425d413b: mov r10, qword ptr [rbp - 0x18]
    r10 = v3724;

    // 0x1425d4143: xor rbx, rsi
    rbx = t47;

    // 0x1425d4146: imul rbx, rax
    rbx = t48;

    // 0x1425d4154: mov r8, r12
    r8 = v4353;

    // 0x1425d4157: xor r8, rsi
    r8 = t49;

    // 0x1425d415a: imul r8, rsi
    r8 = t50;

    // 0x1425d415e: mov rcx, r8
    rcx = v4432;

    // 0x1425d4161: shr rcx, 0x3c
    rcx = t51;

    // 0x1425d4165: mov rax, r8
    rax = v4432;

    // 0x1425d4168: shr rax, 0x20
    rax = t52;

    // 0x1425d416c: shr rax, cl
    rax = t53;

    // 0x1425d416f: xor rax, r8
    rax = t54;

    // 0x1425d4172: imul rax, rsi
    rax = t55;

    // 0x1425d4176: xor rbx, rax
    rbx = t56;

    // 0x1425d4183: mov r8, r12
    r8 = v4353;

    // 0x1425d4186: mov r10, r12
    r10 = v4353;

    // 0x1425d4190: xor r8, rsi
    r8 = t57;

    // 0x1425d4193: imul r8, rsi
    r8 = t58;

    // 0x1425d4197: mov rcx, r8
    rcx = v4503;

    // 0x1425d419a: shr rcx, 0x3c
    rcx = t59;

    // 0x1425d419e: mov r12, r8
    r12 = v4503;

    // 0x1425d41a1: shr r12, 0x20
    r12 = t60;

    // 0x1425d41a5: shr r12, cl
    r12 = t61;

    // 0x1425d41b2: xor rcx, rbx
    rcx = t62;

    // 0x1425d41b5: xor r12, r8
    r12 = t63;

    // 0x1425d41b8: imul r12, rsi
    r12 = t64;

    // 0x1425d41bc: xor r12, rax
    r12 = t65;

    // 0x1425d41c9: xor r8, r12
    r8 = t66;

    // 0x1425d41cc: movzx edx, dl
    rdx = t67;

    // 0x1425d41d5: and edx, edi
    rdx = t68;

    // 0x1425d41d7: mov rdi, rdx
    rdi = v4580;

    // 0x1425d41e0: or r8, rcx
    r8 = t69;

    // 0x1425d41ea: sete sil
    rsi = t70;

    // 0x1425d41f8: mov r8, r10
    r8 = v4483;

    // 0x1425d41fb: xor r8, rdx
    r8 = t71;

    // 0x1425d41fe: imul r8, rdx
    r8 = t72;

    // 0x1425d4202: mov rcx, r8
    rcx = v4638;

    // 0x1425d4205: shr rcx, 0x3c
    rcx = t73;

    // 0x1425d4209: mov rbx, r8
    rbx = v4638;

    // 0x1425d420c: shr rbx, 0x20
    rbx = t74;

    // 0x1425d4210: shr rbx, cl
    rbx = t75;

    // 0x1425d4221: xor rbx, r8
    rbx = t76;

    // 0x1425d4224: imul rbx, rdx
    rbx = t77;

    // 0x1425d4228: xor rbx, rax
    rbx = t78;

    // 0x1425d4235: xor rax, rbx
    rax = t79;

    // 0x1425d4244: sete cl
    rcx = t80;

    // 0x1425d4247: and ecx, esi
    rcx = t81;

    // 0x1425d4250: or rcx, rdi
    rcx = t82;

    // 0x1425d4253: mov r8, qword ptr [rbp - 0x48]
    r8 = v4105;

    // 0x1425d425b: imul rax, rcx
    rax = t83;

    // 0x1425d425f: mov r11, rcx
    r11 = v4741;

    // 0x1425d4262: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3674;

    // 0x1425d4269: sub r9, rax
    r9 = t84;

    // 0x1425d426c: mov rcx, r14
    rcx = v4134;

    // 0x1425d426f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2966;

    // 0x1425d4276: add rcx, rax
    rcx = t85;

    // 0x1425d4279: mov r13, qword ptr [rbp - 0x28]
    r13 = v2875;

    // 0x1425d427d: imul r9, r13
    r9 = v4768;

    // 0x1425d4281: add rcx, r9
    rcx = t86;

    // 0x1425d4292: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x1425d42ba: mov rdi, r8
    rdi = v4748;

    // 0x1425d42bd: mov r9, r8
    r9 = v4748;

    // 0x1425d42d0: imul r14, r11
    r14 = t87;

    // 0x1425d42d4: sub rcx, r14
    rcx = t88;

    // 0x1425d42d7: add r14, rdx
    r14 = t89;

    // 0x1425d42da: mov r10, qword ptr [rbp - 0x30]
    r10 = v3858;

    // 0x1425d42e2: sub rsi, r14
    rsi = t90;

    // 0x1425d42e5: add rsi, r8
    rsi = v4909;

    // 0x1425d42e8: imul rcx, r13
    rcx = v4887;

    // 0x1425d42ec: sub rsi, rcx
    rsi = t91;

    // 0x1425d42f9: add rdx, rsi
    rdx = t92;

    // 0x1425d42fc: add r14, rbx
    r14 = t93;

    // 0x1425d42ff: add r14, rcx
    r14 = t94;

    // 0x1425d4302: mov r12, qword ptr [rbp - 0x10]
    r12 = v3773;

    // 0x1425d4306: imul rdx, r12
    rdx = v4939;

    // 0x1425d430a: add r14, rdx
    r14 = t95;

    // 0x1425d431a: mov rsi, r9
    rsi = v4863;

    // 0x1425d432d: mov rsi, rbx
    rsi = v4778;

    // 0x1425d4330: mov r9, rbx
    r9 = v4778;

    // 0x1425d4333: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3610;

    // 0x1425d4341: mov r8, r10
    r8 = v4903;

    // 0x1425d4344: add rsi, rdx
    rsi = v5020;

    // 0x1425d4347: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3801;

    // 0x1425d4353: imul rdx, r11
    rdx = t96;

    // 0x1425d4357: mov rcx, r15
    rcx = v2879;

    // 0x1425d435a: sub rcx, rdx
    rcx = t97;

    // 0x1425d435d: add rcx, -0x38
    rcx = t98;

    // 0x1425d4361: imul rcx, r13
    rcx = v5071;

    // 0x1425d4365: sub rsi, rdx
    rsi = t99;

    // 0x1425d4368: sub rsi, rcx
    rsi = t100;

    // 0x1425d4375: add r10, rsi
    r10 = t101;

    // 0x1425d4378: add rdx, rdi
    rdx = t102;

    // 0x1425d437b: add rdx, rcx
    rdx = t103;

    // 0x1425d4383: mov rsi, rbx
    rsi = v5042;

    // 0x1425d4389: imul rbx, r11
    rbx = t104;

    // 0x1425d438d: sub r15, rbx
    r15 = t105;

    // 0x1425d4390: add r15, rcx
    r15 = t106;

    // 0x1425d43a3: mov r11, rsi
    r11 = v5166;

    // 0x1425d43b7: add rsi, rcx
    rsi = v5159;

    // 0x1425d43ba: imul r15, r13
    r15 = v5149;

    // 0x1425d43be: sub rsi, rbx
    rsi = t107;

    // 0x1425d43c1: sub rsi, r15
    rsi = t108;

    // 0x1425d43ce: add r8, rsi
    r8 = t109;

    // 0x1425d43d1: add rbx, rdi
    rbx = t110;

    // 0x1425d43d4: add rbx, r15
    rbx = t111;

    // 0x1425d4411: imul rdi, r12
    rdi = v5272;

    // 0x1425d4422: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4353;

    // 0x1425d4429: mov r9, r12
    r9 = v5312;

    // 0x1425d442c: xor r9, rdi
    r9 = t112;

    // 0x1425d442f: imul r9, rdi
    r9 = t113;

    // 0x1425d4433: mov rcx, r9
    rcx = v5323;

    // 0x1425d4436: shr rcx, 0x3c
    rcx = t114;

    // 0x1425d443a: mov rsi, r9
    rsi = v5323;

    // 0x1425d443d: shr rsi, 0x20
    rsi = t115;

    // 0x1425d4441: shr rsi, cl
    rsi = t116;

    // 0x1425d4444: xor rsi, r9
    rsi = t117;

    // 0x1425d4451: mov r11, r12
    r11 = v5312;

    // 0x1425d4454: xor r11, r9
    r11 = t118;

    // 0x1425d4457: imul r11, r9
    r11 = t119;

    // 0x1425d445b: mov rcx, r11
    rcx = v5370;

    // 0x1425d445e: shr rcx, 0x3c
    rcx = t120;

    // 0x1425d4462: mov r15, r11
    r15 = v5370;

    // 0x1425d4465: shr r15, 0x20
    r15 = t121;

    // 0x1425d4469: shr r15, cl
    r15 = t122;

    // 0x1425d446c: imul rsi, rdi
    rsi = t123;

    // 0x1425d4470: xor r15, r11
    r15 = t124;

    // 0x1425d4473: imul r15, r9
    r15 = t125;

    // 0x1425d4477: xor rsi, r15
    rsi = t126;

    // 0x1425d4484: mov r9, r12
    r9 = v5312;

    // 0x1425d4487: xor r9, rdi
    r9 = t127;

    // 0x1425d448a: imul r9, rdi
    r9 = t128;

    // 0x1425d448e: mov rcx, r9
    rcx = v5432;

    // 0x1425d4491: shr rcx, 0x3c
    rcx = t129;

    // 0x1425d4495: mov r11, r9
    r11 = v5432;

    // 0x1425d4498: shr r11, 0x20
    r11 = t130;

    // 0x1425d449c: shr r11, cl
    r11 = t131;

    // 0x1425d44a9: xor rcx, rsi
    rcx = t132;

    // 0x1425d44ac: xor r11, r9
    r11 = t133;

    // 0x1425d44af: imul r11, rdi
    r11 = t134;

    // 0x1425d44b3: xor r11, r15
    r11 = t135;

    // 0x1425d44c0: xor rsi, r11
    rsi = t136;

    // 0x1425d44c3: mov rax, qword ptr [rbp - 0x10]
    rax = v3773;

    // 0x1425d44c7: imul r10, rax
    r10 = v5101;

    // 0x1425d44cb: imul r8, rax
    r8 = v5220;

    // 0x1425d44d9: mov r9, qword ptr [rbp - 0x18]
    r9 = v4756;

    // 0x1425d44dd: mov r11, r9
    r11 = v5509;

    // 0x1425d44e0: imul r11, rdi
    r11 = t137;

    // 0x1425d44e6: or rsi, rcx
    rsi = t138;

    // 0x1425d44f3: mov rax, qword ptr [rbp - 0x50]
    rax = v4802;

    // 0x1425d44f7: mov rcx, qword ptr [rcx + rax]
    rcx = v4395;

    // 0x1425d451a: sete dil
    rdi = t139;

    // 0x1425d4528: mov rdx, r12
    rdx = v5312;

    // 0x1425d452b: xor rdx, rax
    rdx = t140;

    // 0x1425d452e: imul rdx, rax
    rdx = t141;

    // 0x1425d4532: mov rcx, rdx
    rcx = v5589;

    // 0x1425d4535: shr rcx, 0x3c
    rcx = t142;

    // 0x1425d4539: mov rsi, rdx
    rsi = v5589;

    // 0x1425d453c: shr rsi, 0x20
    rsi = t143;

    // 0x1425d4540: shr rsi, cl
    rsi = t144;

    // 0x1425d454b: xor rsi, rdx
    rsi = t145;

    // 0x1425d454e: imul rsi, rax
    rsi = t146;

    // 0x1425d4552: xor rsi, r15
    rsi = t147;

    // 0x1425d4564: sete cl
    rcx = t148;

    // 0x1425d4567: mov r8, rcx
    r8 = v5664;

    // 0x1425d4574: xor r12, rdx
    r12 = t149;

    // 0x1425d4577: imul r12, rdx
    r12 = t150;

    // 0x1425d457b: mov rcx, r12
    rcx = v5677;

    // 0x1425d457e: shr rcx, 0x3c
    rcx = t151;

    // 0x1425d4582: mov rax, r12
    rax = v5677;

    // 0x1425d4585: shr rax, 0x20
    rax = t152;

    // 0x1425d4589: shr rax, cl
    rax = t153;

    // 0x1425d458c: and r8d, edi
    r8 = t154;

    // 0x1425d4596: xor rax, r12
    rax = t155;

    // 0x1425d4599: imul rax, rdx
    rax = t156;

    // 0x1425d459d: xor rax, r15
    rax = t157;

    // 0x1425d45aa: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2992;

    // 0x1425d45ae: mov rsi, rdi
    rsi = v5745;

    // 0x1425d45b1: xor rsi, rdx
    rsi = v5743;

    // 0x1425d45b8: mov rcx, rsi
    rcx = v5756;

    // 0x1425d45bf: mov rbx, rsi
    rbx = v5756;

    // 0x1425d45d3: add r15, rax
    r15 = t158;

    // 0x1425d45e7: mov rsi, rdi
    rsi = v5745;

    // 0x1425d45ea: xor rsi, rdx
    rsi = v5806;

    // 0x1425d45f1: mov rcx, rsi
    rcx = v5817;

    // 0x1425d45f8: mov rax, rsi
    rax = v5817;

    // 0x1425d4616: mov rsi, rdi
    rsi = v5745;

    // 0x1425d4619: mov r10, rdi
    r10 = v5745;

    // 0x1425d461c: xor rsi, rdx
    rsi = v5864;

    // 0x1425d4623: mov rcx, rsi
    rcx = v5877;

    // 0x1425d462a: mov rdi, rsi
    rdi = v5877;

    // 0x1425d4631: shr rdi, cl
    rdi = v5892;

    // 0x1425d466a: imul rax, r9
    rax = t159;

    // 0x1425d466e: add r15, rax
    r15 = t160;

    // 0x1425d4671: imul r15, r8
    r15 = t161;

    // 0x1425d4675: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x1425d4679: mov r14, qword ptr [rbp - 0x28]
    r14 = v2875;

    // 0x1425d4684: sub rax, r15
    rax = t162;

    // 0x1425d4691: add rdx, rax
    rdx = t163;

    // 0x1425d4694: imul rdx, rdi
    rdx = v6002;

    // 0x1425d46a9: mov r8, r10
    r8 = v5868;

    // 0x1425d46ac: xor r8, rdi
    r8 = v6023;

    // 0x1425d46b3: mov rcx, r8
    rcx = v6034;

    // 0x1425d46ba: mov r9, r8
    r9 = v6034;

    // 0x1425d46e4: mov r9, rsi
    r9 = v6105;

    // 0x1425d46f1: mov r8, r10
    r8 = v5868;

    // 0x1425d46f4: xor r8, rdi
    r8 = v6109;

    // 0x1425d46fb: mov rcx, r8
    rcx = v6120;

    // 0x1425d4702: mov rsi, r8
    rsi = v6120;

    // 0x1425d4713: mov r10, r9
    r10 = v6151;

    // 0x1425d4720: add rsi, rax
    rsi = t164;

    // 0x1425d4723: sub rsi, rdx
    rsi = t165;

    // 0x1425d4730: mov r13, qword ptr [rbp - 0x48]
    r13 = v5563;

    // 0x1425d4734: mov r9, r13
    r9 = v6196;

    // 0x1425d4737: xor r9, r8
    r9 = v6194;

    // 0x1425d473e: mov rcx, r9
    rcx = v6207;

    // 0x1425d4745: mov rdi, r9
    rdi = v6207;

    // 0x1425d4759: add rbx, rsi
    rbx = t166;

    // 0x1425d476d: mov r8, r13
    r8 = v6196;

    // 0x1425d4770: xor r8, rsi
    r8 = v6257;

    // 0x1425d4777: mov rcx, r8
    rcx = v6268;

    // 0x1425d477e: mov r9, r8
    r9 = v6268;

    // 0x1425d47a9: mov r14, r13
    r14 = v6196;

    // 0x1425d47ac: xor r14, r9
    r14 = v6324;

    // 0x1425d47b3: mov rcx, r14
    rcx = v6335;

    // 0x1425d47ba: mov r8, r14
    r8 = v6335;

    // 0x1425d47d8: mov r14, r13
    r14 = v6196;

    // 0x1425d47db: xor r14, r9
    r14 = v6382;

    // 0x1425d47e2: mov rcx, r14
    rcx = v6393;

    // 0x1425d47e9: mov r12, r14
    r12 = v6393;

    // 0x1425d4830: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3773;

    // 0x1425d4836: mov r8, rcx
    r8 = v6493;

    // 0x1425d483d: add r11, qword ptr [rbp - 0xc8]
    r11 = t167;

    // 0x1425d4844: add r11, r15
    r11 = t168;

    // 0x1425d4847: sub rax, rdx
    rax = t169;

    // 0x1425d484a: add r11, rdx
    r11 = t170;

    // 0x1425d484d: sub rax, rbx
    rax = v6525;

    // 0x1425d4850: add r11, rbx
    r11 = v6533;

    // 0x1425d485d: add rcx, rax
    rcx = t171;

    // 0x1425d4860: imul rcx, r8
    rcx = v6559;

    // 0x1425d4864: sub rax, rcx
    rax = t172;

    // 0x1425d4867: add r11, rcx
    r11 = t173;

    // 0x1425d4874: add rcx, r11
    rcx = t174;

    // 0x1425d4877: mov r9, rcx
    r9 = v6589;

    // 0x1425d4888: add rax, rcx
    rax = t175;

    // 0x1425d488b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2833;

    // 0x1425d4897: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5535;

    // 0x1425d48a2: add r9, rax
    r9 = v6597;

    // 0x1425d48b6: mov r9, rsi
    r9 = v6611;

    // 0x1425d48c9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4756;

    // 0x1425d48cd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5707;

    // 0x1425d48d4: or rcx, r15
    rcx = t176;

    // 0x1425d48de: imul rax, rcx
    rax = t177;

    // 0x1425d48e2: add rax, rdx
    rax = t178;

    // 0x1425d48ee: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x1425d48f2: mov r14, rdx
    r14 = v6742;

    // 0x1425d48fc: and rdx, rsi
    rdx = t179;

    // 0x1425d4902: or rcx, rdx
    rcx = t180;

    // 0x1425d490f: imul rdx, rcx
    rdx = t181;

    // 0x1425d4913: or r10, qword ptr [rbp - 0x50]
    r10 = v5974;

    // 0x1425d4917: sub r14, rax
    r14 = t182;

    // 0x1425d4923: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5550;

    // 0x1425d492a: imul r14, r10
    r14 = v6777;

    // 0x1425d492e: sub rsi, rax
    rsi = t183;

    // 0x1425d4931: sub rsi, r14
    rsi = t184;

    // 0x1425d4934: sub rdx, rax
    rdx = t185;

    // 0x1425d4937: sub rdx, r14
    rdx = t186;

    // 0x1425d493a: add r14, rax
    r14 = t187;

    // 0x1425d493d: imul rsi, r8
    rsi = v6823;

    // 0x1425d4941: sub rdx, rsi
    rdx = t188;

    // 0x1425d4944: add r14, rsi
    r14 = t189;

    // 0x1425d494b: add r14, rdx
    r14 = v6867;

    // 0x1425d4958: mov rcx, r13
    rcx = v6196;

    // 0x1425d495e: add rcx, rcx
    rcx = v6891;

    // 0x1425d4961: add rax, r13
    rax = v6887;

    // 0x1425d4964: mov rdx, rax
    rdx = v6906;

    // 0x1425d4967: sub rax, rcx
    rax = v6906;

    // 0x1425d4974: mov rcx, r13
    rcx = v6196;

    // 0x1425d497d: mov rbx, r13
    rbx = v6196;

    // 0x1425d49b7: or r10, r15
    r10 = t190;

    // 0x1425d49ba: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x1425d49be: or rdx, r10
    rdx = t191;

    // 0x1425d49c1: or rdx, qword ptr [rbp - 0xe0]
    rdx = t192;

    // 0x1425d49c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x1425d49cf: sub rcx, rbx
    rcx = t193;

    // 0x1425d49d2: mov rax, rcx
    rax = v7078;

    // 0x1425d49d5: imul rax, rdx
    rax = t194;

    // 0x1425d49d9: mov rsi, rdx
    rsi = v7069;

    // 0x1425d49e0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3057;

    // 0x1425d49e7: sub rdx, rbx
    rdx = t195;

    // 0x1425d49f1: sub rdx, rax
    rdx = t196;

    // 0x1425d49f4: sub rcx, rax
    rcx = t197;

    // 0x1425d49f7: add rax, rbx
    rax = t198;

    // 0x1425d49fa: imul rdx, r8
    rdx = v7126;

    // 0x1425d49fe: add rax, rdx
    rax = t199;

    // 0x1425d4a01: sub rcx, rdx
    rcx = t200;

    // 0x1425d4a0c: add rcx, rax
    rcx = v7154;

    // 0x1425d4a0f: mov r15, qword ptr [rbp - 0x118]
    r15 = v2907;

    // 0x1425d4a16: mov rax, qword ptr [rbp - 0xb0]
    rax = v4353;

    // 0x1425d4a1d: sub r15, rax
    r15 = t201;

    // 0x1425d4a20: mov rdi, rsi
    rdi = v7092;

    // 0x1425d4a23: or rdi, r11
    rdi = v7205;

    // 0x1425d4a26: or rdi, r8
    rdi = t202;

    // 0x1425d4a29: mov r11, r8
    r11 = v6500;

    // 0x1425d4a2c: imul r15, rdi
    r15 = t203;

    // 0x1425d4a30: mov r8, rdi
    r8 = v7214;

    // 0x1425d4a33: add r15, rax
    r15 = t204;

    // 0x1425d4a40: mov rdi, r9
    rdi = v6671;

    // 0x1425d4a46: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2940;

    // 0x1425d4a4d: sub rsi, rax
    rsi = t205;

    // 0x1425d4a5a: add rdx, rsi
    rdx = t206;

    // 0x1425d4a6a: imul rdx, r8
    rdx = t207;

    // 0x1425d4a72: add r9, rdx
    r9 = t208;

    // 0x1425d4a82: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2953;

    // 0x1425d4a89: sub rdx, rax
    rdx = t209;

    // 0x1425d4a96: add rsi, rdx
    rsi = t210;

    // 0x1425d4aa6: imul rsi, r8
    rsi = t211;

    // 0x1425d4aaa: add rdx, rsi
    rdx = t212;

    // 0x1425d4ab7: mov rax, qword ptr [rbp - 0x68]
    rax = v3610;

    // 0x1425d4adc: mov rax, qword ptr [rbp - 0xe8]
    rax = v4700;

    // 0x1425d4ae3: or rax, qword ptr [rbp - 0xf0]
    rax = t213;

    // 0x1425d4aea: setne bl
    rbx = t214;

    // 0x1425d4aed: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4321;

    // 0x1425d4af4: or r13, qword ptr [rbp - 0x108]
    r13 = t215;

    // 0x1425d4afd: or r13, qword ptr [rbp - 0x100]
    r13 = t216;

    // 0x1425d4b04: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x1425d4b0b: mov r12, qword ptr [rbp - 0x10]
    r12 = v6643;

    // 0x1425d4b2a: mov r12, r13
    r12 = v7417;

    // 0x1425d4b2d: setne al
    rax = t217;

    // 0x1425d4b30: and eax, ebx
    rax = t218;

    // 0x1425d4b32: or rax, r10
    rax = t219;

    // 0x1425d4b35: mov r15, r11
    r15 = v7221;

    // 0x1425d4b38: or rax, r11
    rax = t220;

    // 0x1425d4b3b: imul rax, rdi
    rax = t221;

    // 0x1425d4b3f: sub rsi, rax
    rsi = t222;

    // 0x1425d4b42: add rax, r8
    rax = t223;

    // 0x1425d4b4f: add rcx, rax
    rcx = t224;

    // 0x1425d4b52: mov r11, qword ptr [rbp - 0x28]
    r11 = v6599;

    // 0x1425d4b5a: add rcx, rsi
    rcx = v7537;

    // 0x1425d4b64: mov r14, qword ptr [rbp - 0x58]
    r14 = v5535;

    // 0x1425d4b68: mov rax, r14
    rax = v7570;

    // 0x1425d4b90: mov r8, qword ptr [rbp - 0x38]
    r8 = v5550;

    // 0x1425d4b94: mov rax, r8
    rax = v7631;

    // 0x1425d4b97: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2953;

    // 0x1425d4b9e: or rax, r10
    rax = v7635;

    // 0x1425d4ba1: lea r9, [r8 + r10]
    r9 = v7635;

    // 0x1425d4ba5: mov rdx, r9
    rdx = v7644;

    // 0x1425d4bab: mov rax, qword ptr [rbp - 0xc0]
    rax = v2979;

    // 0x1425d4bb2: sub rax, r14
    rax = t225;

    // 0x1425d4bb5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7069;

    // 0x1425d4bb9: imul rcx, rax
    rcx = t226;

    // 0x1425d4bc7: mov rdi, r8
    rdi = v7631;

    // 0x1425d4bcd: and rdx, rsi
    rdx = t227;

    // 0x1425d4bd0: shr r10, 0x22
    r10 = t228;

    // 0x1425d4bdb: or ebx, r10d
    rbx = t229;

    // 0x1425d4be1: adc r8d, r10d
    r8 = t230;

    // 0x1425d4bea: sbb r8d, ebx
    r8 = t231;

    // 0x1425d4bed: shl r8, 0x22
    r8 = t232;

    // 0x1425d4bf4: add r9, r8
    r9 = t233;

    // 0x1425d4bf7: lea rdx, [rcx + r14]
    rdx = t234;

    // 0x1425d4bfb: sub r9, rcx
    r9 = t235;

    // 0x1425d4bfe: sub rax, rcx
    rax = t236;

    // 0x1425d4c01: imul r9, r15
    r9 = v7780;

    // 0x1425d4c05: mov rdi, r15
    rdi = v7506;

    // 0x1425d4c08: add rdx, r9
    rdx = t237;

    // 0x1425d4c0b: sub rax, r9
    rax = t238;

    // 0x1425d4c12: add rax, rdx
    rax = v7802;

    // 0x1425d4c1c: mov eax, dword ptr [rbp - 0x9c]
    rax = t239;

    // 0x1425d4c22: and al, byte ptr [rbp - 0xa0]
    rax = t240;

    // 0x1425d4c28: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3612;

    // 0x1425d4c36: movzx eax, al
    rax = t241;

    // 0x1425d4c39: or rax, rcx
    rax = t242;

    // 0x1425d4c46: mov r10, qword ptr [rbp - 0x70]
    r10 = v2992;

    // 0x1425d4c4e: sub r10, rax
    r10 = t243;

    // 0x1425d4c51: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6695;

    // 0x1425d4c58: imul rsi, r10
    rsi = t244;

    // 0x1425d4c5c: sub rcx, rax
    rcx = t243;

    // 0x1425d4c5f: lea rdx, [rsi + rax]
    rdx = t245;

    // 0x1425d4c63: sub rcx, rsi
    rcx = t246;

    // 0x1425d4c66: sub r10, rsi
    r10 = t247;

    // 0x1425d4c69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5974;

    // 0x1425d4c6d: imul rcx, rsi
    rcx = v7905;

    // 0x1425d4c71: add rdx, rcx
    rdx = t248;

    // 0x1425d4c74: sub r10, rcx
    r10 = t249;

    // 0x1425d4c89: imul rbx, qword ptr [rbp - 0x18]
    rbx = t250;

    // 0x1425d4c98: add rax, rbx
    rax = t251;

    // 0x1425d4c9b: imul rax, qword ptr [rbp - 0xa8]
    rax = t252;

    // 0x1425d4ca3: sub rbx, rax
    rbx = t253;

    // 0x1425d4cb0: add r14, rbx
    r14 = t254;

    // 0x1425d4cb3: imul r14, rsi
    r14 = v7983;

    // 0x1425d4cb7: sub rbx, r14
    rbx = t255;

    // 0x1425d4cc4: add r15, rbx
    r15 = t256;

    // 0x1425d4cc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6158;

    // 0x1425d4cd2: or rcx, r11
    rcx = v7545;

    // 0x1425d4cd5: mov r11, rdi
    r11 = v7800;

    // 0x1425d4cd8: or rcx, rdi
    rcx = v7800;

    // 0x1425d4cdb: imul r10, rcx
    r10 = v7935;

    // 0x1425d4cdf: add r10, rdx
    r10 = t257;

    // 0x1425d4cf3: mov r13, qword ptr [rbp - 0x40]
    r13 = v2833;

    // 0x1425d4cfa: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3005;

    // 0x1425d4d01: sub rsi, rcx
    rsi = t258;

    // 0x1425d4d0e: add rdx, rsi
    rdx = t259;

    // 0x1425d4d1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v7227;

    // 0x1425d4d22: imul rdx, r8
    rdx = t260;

    // 0x1425d4d26: add rsi, rdx
    rsi = t261;

    // 0x1425d4d31: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x1425d4d38: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3018;

    // 0x1425d4d3f: sub rdx, rcx
    rdx = t262;

    // 0x1425d4d42: imul rdx, r8
    rdx = t263;

    // 0x1425d4d46: add rdx, rcx
    rdx = t264;

    // 0x1425d4d51: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3070;

    // 0x1425d4d58: mov ecx, edi
    rcx = t265;

    // 0x1425d4d5a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3031;

    // 0x1425d4d61: sub rdx, rcx
    rdx = t266;

    // 0x1425d4d64: imul rdx, r8
    rdx = t267;

    // 0x1425d4d68: add rdx, rcx
    rdx = t268;

    // 0x1425d4d73: mov r8, qword ptr [rbp - 0x98]
    r8 = v3044;

    // 0x1425d4d7a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2979;

    // 0x1425d4d81: sub r8, r9
    r8 = t269;

    // 0x1425d4d84: mov r10, qword ptr [rbp - 0x20]
    r10 = v7069;

    // 0x1425d4d88: mov rcx, r10
    rcx = v8209;

    // 0x1425d4d8b: imul rcx, r8
    rcx = t270;

    // 0x1425d4d9c: sub rdx, r9
    rdx = t271;

    // 0x1425d4d9f: sub rdx, rcx
    rdx = t272;

    // 0x1425d4dac: add rsi, rdx
    rsi = t273;

    // 0x1425d4daf: lea rdx, [rcx + r9]
    rdx = t274;

    // 0x1425d4db3: sub r8, rcx
    r8 = t275;

    // 0x1425d4db6: imul rsi, r11
    rsi = v8244;

    // 0x1425d4dba: add rdx, rsi
    rdx = t276;

    // 0x1425d4dbd: sub r8, rsi
    r8 = t277;

    // 0x1425d4dc0: mov r9, qword ptr [rbp - 0x28]
    r9 = v6599;

    // 0x1425d4dc8: add r8, rdx
    r8 = v8266;

    // 0x1425d4dd3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7227;

    // 0x1425d4dd7: imul rcx, qword ptr [rbp - 0x88]
    rcx = t278;

    // 0x1425d4ddf: add rcx, qword ptr [rbp - 0x60]
    rcx = t279;

    // 0x1425d4deb: mov rdx, rdi
    rdx = v8159;

    // 0x1425d4dee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5550;

    // 0x1425d4df2: sub rdx, rcx
    rdx = v8332;

    // 0x1425d4df5: mov rsi, r10
    rsi = v8209;

    // 0x1425d4df8: imul rsi, rdx
    rsi = t280;

    // 0x1425d4dfc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5563;

    // 0x1425d4e00: sub rdi, rcx
    rdi = v8350;

    // 0x1425d4e03: add rcx, rsi
    rcx = v8346;

    // 0x1425d4e06: sub rdi, rsi
    rdi = t281;

    // 0x1425d4e09: sub rdx, rsi
    rdx = t282;

    // 0x1425d4e0c: imul rdi, r11
    rdi = v8368;

    // 0x1425d4e10: add rcx, rdi
    rcx = t283;

    // 0x1425d4e13: sub rdx, rdi
    rdx = t284;

    // 0x1425d4e1a: add rdx, rcx
    rdx = v8388;

    // 0x1425d4e25: sub rbx, r15
    rbx = v7995;

    // 0x1425d4e32: add rcx, rbx
    rcx = t285;

    // 0x1425d4e35: imul rcx, r11
    rcx = v8437;

    // 0x1425d4e40: sub rbx, rcx
    rbx = t286;

    // 0x1425d4e4d: add rbx, rdi
    rbx = t287;

    // 0x1425d4e50: mov rdx, r9
    rdx = v8282;

    // 0x1425d4e7f: add rdx, rsi
    rdx = v8506;

    // 0x1425d4e8a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4756;

    // 0x1425d4e8e: imul rdx, rdi
    rdx = t288;

    // 0x1425d4e92: add rdx, qword ptr [rbp - 0x80]
    rdx = t289;

    // 0x1425d4e96: add rdx, rax
    rdx = t290;

    // 0x1425d4e99: add rdx, r14
    rdx = t291;

    // 0x1425d4e9c: add rdx, r15
    rdx = v8555;

    // 0x1425d4e9f: add rdx, rcx
    rdx = t292;

    // 0x1425d4ea2: add rdx, rbx
    rdx = v8571;

    // 0x1425d4ea5: add rdx, qword ptr [rbp - 0x10]
    rdx = t293;

    // 0x1425d4eb3: add rax, rdx
    rax = t294;

    // 0x1425d4ebd: pop rbp
    rbp = v2057;

    // 0x1403fff79: mov rsp, r12
    rsp = v7487;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6879;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7185;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7229;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7293;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7344;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7822;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8039;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8105;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8140;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8178;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8288;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8313;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8408;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8637;

    // 0x14014ff7b: mov rax, rcx
    rax = v8631;

    // 0x14014ff88: mov r10, rsi
    r10 = v8765;

    // 0x14014ff8b: imul r10, r8
    r10 = t295;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8773;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t296;

    // 0x14014ff96: mov rcx, r10
    rcx = v8773;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t297;

    // 0x14014ff9d: shr rbx, cl
    rbx = t298;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8687;

    // 0x14014ffa3: xor rbx, r10
    rbx = t299;

    // 0x14014ffa6: imul rbx, r8
    rbx = t300;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t301;

    // 0x14014ffad: shl rax, 0x30
    rax = t302;

    // 0x14014ffb1: or rax, r9
    rax = t303;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t304;

    // 0x14014ffc9: neg rcx
    rcx = t305;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t306;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t307;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t308;

    // 0x14014fff8: imul rdx, rbx
    rdx = t309;

    // 0x140150003: sub r9, rdx
    r9 = t310;

    // 0x140150006: mov rdx, rax
    rdx = v8829;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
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
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403d88ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141387b95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141387ba6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425d3b8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425d3b9e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0x87;
    *(uint8_t*)0x7fff001fed6c = 0x81;
    *(uint8_t*)0x7fff001fed6b = 0x73;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0xd2;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1425d3baa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1425d3bb3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t402;
    *(uint8_t*)0x7fff001feda6 = t403;
    *(uint8_t*)0x7fff001feda5 = t404;
    *(uint8_t*)0x7fff001feda4 = t405;
    *(uint8_t*)0x7fff001feda3 = t406;
    *(uint8_t*)0x7fff001feda2 = t407;
    *(uint8_t*)0x7fff001feda1 = t408;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x1425d3be1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x261ff698b01c9fcb;

    // 0x1425d3be4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425d3bf4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x261ff698b01c9fcc;

    // 0x1425d3c1d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2907;

    // 0x1425d3c33: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t409;
    *(uint8_t*)0x7fff001fed16 = t410;
    *(uint8_t*)0x7fff001fed15 = t411;
    *(uint8_t*)0x7fff001fed14 = t412;
    *(uint8_t*)0x7fff001fed13 = t413;
    *(uint8_t*)0x7fff001fed12 = t414;
    *(uint8_t*)0x7fff001fed11 = t415;
    *(uint64_t*)0x7fff001fed10 = v2940;

    // 0x1425d3c42: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t416;
    *(uint8_t*)0x7fff001fed7e = t417;
    *(uint8_t*)0x7fff001fed7d = t418;
    *(uint8_t*)0x7fff001fed7c = t419;
    *(uint8_t*)0x7fff001fed7b = t420;
    *(uint8_t*)0x7fff001fed7a = t421;
    *(uint8_t*)0x7fff001fed79 = t422;
    *(uint64_t*)0x7fff001fed78 = v2953;

    // 0x1425d3c51: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x1425d3c5d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v2979;

    // 0x1425d3c6c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x1425d3c78: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t430;
    *(uint8_t*)0x7fff001fed06 = t431;
    *(uint8_t*)0x7fff001fed05 = t432;
    *(uint8_t*)0x7fff001fed04 = t433;
    *(uint8_t*)0x7fff001fed03 = t434;
    *(uint8_t*)0x7fff001fed02 = t435;
    *(uint8_t*)0x7fff001fed01 = t436;
    *(uint64_t*)0x7fff001fed00 = v3005;

    // 0x1425d3c87: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t437;
    *(uint8_t*)0x7fff001fecfe = t438;
    *(uint8_t*)0x7fff001fecfd = t439;
    *(uint8_t*)0x7fff001fecfc = t440;
    *(uint8_t*)0x7fff001fecfb = t441;
    *(uint8_t*)0x7fff001fecfa = t442;
    *(uint8_t*)0x7fff001fecf9 = t443;
    *(uint64_t*)0x7fff001fecf8 = v3018;

    // 0x1425d3c96: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t444;
    *(uint8_t*)0x7fff001fed0e = t445;
    *(uint8_t*)0x7fff001fed0d = t446;
    *(uint8_t*)0x7fff001fed0c = t447;
    *(uint8_t*)0x7fff001fed0b = t448;
    *(uint8_t*)0x7fff001fed0a = t449;
    *(uint8_t*)0x7fff001fed09 = t450;
    *(uint64_t*)0x7fff001fed08 = v3031;

    // 0x1425d3ca5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t451;
    *(uint8_t*)0x7fff001fed9e = t452;
    *(uint8_t*)0x7fff001fed9d = t453;
    *(uint8_t*)0x7fff001fed9c = t454;
    *(uint8_t*)0x7fff001fed9b = t455;
    *(uint8_t*)0x7fff001fed9a = t456;
    *(uint8_t*)0x7fff001fed99 = t457;
    *(uint64_t*)0x7fff001fed98 = v3044;

    // 0x1425d3cb4: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t458;
    *(uint8_t*)0x7fff001fedae = t459;
    *(uint8_t*)0x7fff001fedad = t460;
    *(uint8_t*)0x7fff001fedac = t461;
    *(uint8_t*)0x7fff001fedab = t462;
    *(uint8_t*)0x7fff001fedaa = t463;
    *(uint8_t*)0x7fff001feda9 = t464;
    *(uint64_t*)0x7fff001feda8 = v3057;

    // 0x1425d3cc3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t465;
    *(uint8_t*)0x7fff001fecf6 = t466;
    *(uint8_t*)0x7fff001fecf5 = t467;
    *(uint8_t*)0x7fff001fecf4 = t468;
    *(uint8_t*)0x7fff001fecf3 = t469;
    *(uint8_t*)0x7fff001fecf2 = t470;
    *(uint8_t*)0x7fff001fecf1 = t471;
    *(uint64_t*)0x7fff001fecf0 = v3070;

    // 0x1425d3cd4: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecef = t437;
    *(uint8_t*)0x7fff001fecee = t438;
    *(uint8_t*)0x7fff001feced = t439;
    *(uint8_t*)0x7fff001fecec = t440;
    *(uint8_t*)0x7fff001feceb = t441;
    *(uint8_t*)0x7fff001fecea = t442;
    *(uint8_t*)0x7fff001fece9 = t443;
    *(uint64_t*)0x7fff001fece8 = v3018;

    // 0x1425d3d0c: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecef = t409;
    *(uint8_t*)0x7fff001fecee = t410;
    *(uint8_t*)0x7fff001feced = t411;
    *(uint8_t*)0x7fff001fecec = t412;
    *(uint8_t*)0x7fff001feceb = t413;
    *(uint8_t*)0x7fff001fecea = t414;
    *(uint8_t*)0x7fff001fece9 = t415;
    *(uint64_t*)0x7fff001fece8 = v2940;

    // 0x1425d3d44: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecef = t430;
    *(uint8_t*)0x7fff001fecee = t431;
    *(uint8_t*)0x7fff001feced = t432;
    *(uint8_t*)0x7fff001fecec = t433;
    *(uint8_t*)0x7fff001feceb = t434;
    *(uint8_t*)0x7fff001fecea = t435;
    *(uint8_t*)0x7fff001fece9 = t436;
    *(uint64_t*)0x7fff001fece8 = v3005;

    // 0x1425d3d7c: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fece8 = v2907;

    // 0x1425d3db4: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecef = t416;
    *(uint8_t*)0x7fff001fecee = t417;
    *(uint8_t*)0x7fff001feced = t418;
    *(uint8_t*)0x7fff001fecec = t419;
    *(uint8_t*)0x7fff001feceb = t420;
    *(uint8_t*)0x7fff001fecea = t421;
    *(uint8_t*)0x7fff001fece9 = t422;
    *(uint64_t*)0x7fff001fece8 = v2953;

    // 0x1425d3dec: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecef = t458;
    *(uint8_t*)0x7fff001fecee = t459;
    *(uint8_t*)0x7fff001feced = t460;
    *(uint8_t*)0x7fff001fecec = t461;
    *(uint8_t*)0x7fff001feceb = t462;
    *(uint8_t*)0x7fff001fecea = t463;
    *(uint8_t*)0x7fff001fece9 = t464;
    *(uint64_t*)0x7fff001fece8 = v3057;

    // 0x1425d3e24: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecef = t444;
    *(uint8_t*)0x7fff001fecee = t445;
    *(uint8_t*)0x7fff001feced = t446;
    *(uint8_t*)0x7fff001fecec = t447;
    *(uint8_t*)0x7fff001feceb = t448;
    *(uint8_t*)0x7fff001fecea = t449;
    *(uint8_t*)0x7fff001fece9 = t450;
    *(uint64_t*)0x7fff001fece8 = v3031;

    // 0x1425d3e63: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecef = t472;
    *(uint8_t*)0x7fff001fecee = t473;
    *(uint8_t*)0x7fff001feced = t474;
    *(uint8_t*)0x7fff001fecec = t475;
    *(uint8_t*)0x7fff001feceb = t476;
    *(uint8_t*)0x7fff001fecea = t477;
    *(uint8_t*)0x7fff001fece9 = t478;
    *(uint64_t*)0x7fff001fece8 = v3519;

    // 0x1425d3ebe: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xb6;
    *(uint8_t*)0x7fff001fedbe = 0x9e;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0x63;
    *(uint8_t*)0x7fff001fedba = 0x68;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v3612;

    // 0x1425d3edc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3642;

    // 0x1425d3efb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3674;

    // 0x1425d3f13: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x1425d3f1b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3724;

    // 0x1425d3f2f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xfc;
    *(uint8_t*)0x7fff001fedf6 = 0x57;
    *(uint8_t*)0x7fff001fedf5 = 0x9;
    *(uint8_t*)0x7fff001fedf4 = 0x81;
    *(uint8_t*)0x7fff001fedf3 = 0xd7;
    *(uint8_t*)0x7fff001fedf2 = 0x18;
    *(uint8_t*)0x7fff001fedf1 = 0x4a;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1425d3f33: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1b9ad6036f049c24;

    // 0x1425d3f56: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3610;

    // 0x1425d3f5d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3801;

    // 0x1425d3f81: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3858;

    // 0x1425d3fa9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3773;

    // 0x1425d3ffa: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1425d403a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4105;

    // 0x1425d405e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t479;
    *(uint8_t*)0x7fff001fed2e = t480;
    *(uint8_t*)0x7fff001fed2d = t481;
    *(uint8_t*)0x7fff001fed2c = t482;
    *(uint8_t*)0x7fff001fed2b = t483;
    *(uint8_t*)0x7fff001fed2a = t484;
    *(uint8_t*)0x7fff001fed29 = t485;
    *(uint64_t*)0x7fff001fed28 = v4145;

    // 0x1425d40b2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v4229;

    // 0x1425d40f9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t493;
    *(uint8_t*)0x7fff001fed3e = t494;
    *(uint8_t*)0x7fff001fed3d = t495;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint8_t*)0x7fff001fed3b = t497;
    *(uint8_t*)0x7fff001fed3a = t498;
    *(uint8_t*)0x7fff001fed39 = t499;
    *(uint64_t*)0x7fff001fed38 = v4321;

    // 0x1425d4103: mov edi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1425d4105: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t501;
    *(uint32_t*)0x7fff001fed94 = t500;

    // 0x1425d413f: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7fff001fecef = 0x49;
    *(uint8_t*)0x7fff001fecee = 0x19;
    *(uint8_t*)0x7fff001feced = 0xfc;
    *(uint8_t*)0x7fff001fecec = 0xa1;
    *(uint8_t*)0x7fff001feceb = 0xaa;
    *(uint8_t*)0x7fff001fecea = 0xe3;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v4395;

    // 0x1425d4189: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t502;
    *(uint8_t*)0x7fff001fed86 = t503;
    *(uint8_t*)0x7fff001fed85 = t504;
    *(uint8_t*)0x7fff001fed84 = t505;
    *(uint8_t*)0x7fff001fed83 = t506;
    *(uint8_t*)0x7fff001fed82 = t507;
    *(uint8_t*)0x7fff001fed81 = t508;
    *(uint64_t*)0x7fff001fed80 = v4353;

    // 0x1425d41cc: movzx edx, dl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x1425d41cf: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = t511;
    *(uint8_t*)0x7fff001fed92 = t512;
    *(uint8_t*)0x7fff001fed91 = t513;
    *(uint8_t*)0x7fff001fed90 = v4568;
    *(uint32_t*)0x7fff001fed90 = v4569;

    // 0x1425d41d5: and edx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1425d41da: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t515;
    *(uint8_t*)0x7fff001fee16 = t516;
    *(uint8_t*)0x7fff001fee15 = t517;
    *(uint8_t*)0x7fff001fee14 = t518;
    *(uint8_t*)0x7fff001fee13 = t519;
    *(uint8_t*)0x7fff001fee12 = t520;
    *(uint8_t*)0x7fff001fee11 = t521;
    *(uint64_t*)0x7fff001fee10 = v4580;

    // 0x1425d41e3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t522;
    *(uint8_t*)0x7fff001fed46 = t523;
    *(uint8_t*)0x7fff001fed45 = t524;
    *(uint8_t*)0x7fff001fed44 = t525;
    *(uint8_t*)0x7fff001fed43 = t526;
    *(uint8_t*)0x7fff001fed42 = t527;
    *(uint8_t*)0x7fff001fed41 = t528;
    *(uint64_t*)0x7fff001fed40 = v4607;

    // 0x1425d421d: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff05f = t529;
    *(uint8_t*)0x7fff001ff05e = t530;
    *(uint8_t*)0x7fff001ff05d = t531;
    *(uint8_t*)0x7fff001ff05c = t532;
    *(uint8_t*)0x7fff001ff05b = t533;
    *(uint8_t*)0x7fff001ff05a = t534;
    *(uint8_t*)0x7fff001ff059 = t535;
    *(uint64_t*)0x7fff001ff058 = v4088;

    // 0x1425d4238: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t536;
    *(uint8_t*)0x7fff001fed4e = t537;
    *(uint8_t*)0x7fff001fed4d = t538;
    *(uint8_t*)0x7fff001fed4c = t539;
    *(uint8_t*)0x7fff001fed4b = t540;
    *(uint8_t*)0x7fff001fed4a = t541;
    *(uint8_t*)0x7fff001fed49 = t542;
    *(uint64_t*)0x7fff001fed48 = v4700;

    // 0x1425d4247: and ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x1425d4249: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t544;
    *(uint8_t*)0x7fff001fed56 = t545;
    *(uint8_t*)0x7fff001fed55 = t546;
    *(uint8_t*)0x7fff001fed54 = t547;
    *(uint8_t*)0x7fff001fed53 = t548;
    *(uint8_t*)0x7fff001fed52 = t549;
    *(uint8_t*)0x7fff001fed51 = t550;
    *(uint64_t*)0x7fff001fed50 = v4723;

    // 0x1425d4284: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t551;
    *(uint8_t*)0x7fff001fede6 = t552;
    *(uint8_t*)0x7fff001fede5 = t553;
    *(uint8_t*)0x7fff001fede4 = t554;
    *(uint8_t*)0x7fff001fede3 = t555;
    *(uint8_t*)0x7fff001fede2 = t556;
    *(uint8_t*)0x7fff001fede1 = t557;
    *(uint64_t*)0x7fff001fede0 = v4802;

    // 0x1425d434f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v4756;

    // 0x1425d44fb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x49;
    *(uint8_t*)0x7fff001fedde = 0x19;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0xa1;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0xe3;
    *(uint8_t*)0x7fff001fedd9 = 0xed;
    *(uint64_t*)0x7fff001fedd8 = v5535;

    // 0x1425d450d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5550;

    // 0x1425d4516: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5563;

    // 0x1425d4543: mov qword ptr [r8 + rbx - 0xf0], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5302;

    // 0x1425d4561: cmp rsi, rax
    *(bytes<0>*)<sym> = t565;

    // 0x1425d458c: and r8d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1425d458f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t567;
    *(uint8_t*)0x7fff001fed8e = t568;
    *(uint8_t*)0x7fff001fed8d = t569;
    *(uint8_t*)0x7fff001fed8c = t570;
    *(uint8_t*)0x7fff001fed8b = t571;
    *(uint8_t*)0x7fff001fed8a = t572;
    *(uint8_t*)0x7fff001fed89 = t573;
    *(uint64_t*)0x7fff001fed88 = v5707;

    // 0x1425d4680: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5974;

    // 0x1425d46dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6bae60388e4b5ade;

    // 0x1425d481a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6158;

    // 0x1425d48a5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t574;
    *(uint8_t*)0x7fff001fee26 = t575;
    *(uint8_t*)0x7fff001fee25 = t576;
    *(uint8_t*)0x7fff001fee24 = t577;
    *(uint8_t*)0x7fff001fee23 = t578;
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee21 = t580;
    *(uint64_t*)0x7fff001fee20 = v6643;

    // 0x1425d48d7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t581;
    *(uint8_t*)0x7fff001fed66 = t582;
    *(uint8_t*)0x7fff001fed65 = t583;
    *(uint8_t*)0x7fff001fed64 = t584;
    *(uint8_t*)0x7fff001fed63 = t585;
    *(uint8_t*)0x7fff001fed62 = t586;
    *(uint8_t*)0x7fff001fed61 = t587;
    *(uint64_t*)0x7fff001fed60 = v6695;

    // 0x1425d4994: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425d499e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6935;

    // 0x1425d49b3: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0x37;
    *(uint8_t*)0x7fff001fedd5 = 0xec;
    *(uint8_t*)0x7fff001fedd4 = 0x18;
    *(uint8_t*)0x7fff001fedd3 = 0x71;
    *(uint8_t*)0x7fff001fedd2 = 0x9e;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v7035;

    // 0x1425d49dc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t588;
    *(uint8_t*)0x7fff001fee16 = t589;
    *(uint8_t*)0x7fff001fee15 = t590;
    *(uint8_t*)0x7fff001fee14 = t591;
    *(uint8_t*)0x7fff001fee13 = t592;
    *(uint8_t*)0x7fff001fee12 = t593;
    *(uint8_t*)0x7fff001fee11 = t594;
    *(uint64_t*)0x7fff001fee10 = v7069;

    // 0x1425d49ea: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t595;
    *(uint8_t*)0x7fff001fedae = t596;
    *(uint8_t*)0x7fff001fedad = t597;
    *(uint8_t*)0x7fff001fedac = t598;
    *(uint8_t*)0x7fff001fedab = t599;
    *(uint8_t*)0x7fff001fedaa = t600;
    *(uint8_t*)0x7fff001feda9 = t601;
    *(uint64_t*)0x7fff001feda8 = v7107;

    // 0x1425d4a04: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6599;

    // 0x1425d4a6e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v7227;

    // 0x1425d4b0f: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t609;
    *(uint8_t*)0x7fff001fee46 = t610;
    *(uint8_t*)0x7fff001fee45 = t611;
    *(uint8_t*)0x7fff001fee44 = t612;
    *(uint8_t*)0x7fff001fee43 = t613;
    *(uint8_t*)0x7fff001fee42 = t614;
    *(uint8_t*)0x7fff001fee41 = t615;
    *(uint64_t*)0x7fff001fee40 = v7419;

    // 0x1425d4b13: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v6879;

    // 0x1425d4b17: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t623;
    *(uint8_t*)0x7fff001fee76 = t624;
    *(uint8_t*)0x7fff001fee75 = t625;
    *(uint8_t*)0x7fff001fee74 = t626;
    *(uint8_t*)0x7fff001fee73 = t627;
    *(uint8_t*)0x7fff001fee72 = t628;
    *(uint8_t*)0x7fff001fee71 = t629;
    *(uint64_t*)0x7fff001fee70 = v7185;

    // 0x1425d4b1b: mov qword ptr [r13 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t630;
    *(uint8_t*)0x7fff001fee8e = t631;
    *(uint8_t*)0x7fff001fee8d = t632;
    *(uint8_t*)0x7fff001fee8c = t633;
    *(uint8_t*)0x7fff001fee8b = t634;
    *(uint8_t*)0x7fff001fee8a = t635;
    *(uint8_t*)0x7fff001fee89 = t636;
    *(uint64_t*)0x7fff001fee88 = v7229;

    // 0x1425d4b1f: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t637;
    *(uint8_t*)0x7fff001fee96 = t638;
    *(uint8_t*)0x7fff001fee95 = t639;
    *(uint8_t*)0x7fff001fee94 = t640;
    *(uint8_t*)0x7fff001fee93 = t641;
    *(uint8_t*)0x7fff001fee92 = t642;
    *(uint8_t*)0x7fff001fee91 = t643;
    *(uint64_t*)0x7fff001fee90 = v7293;

    // 0x1425d4b23: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t644;
    *(uint8_t*)0x7fff001feece = t645;
    *(uint8_t*)0x7fff001feecd = t646;
    *(uint8_t*)0x7fff001feecc = t647;
    *(uint8_t*)0x7fff001feecb = t648;
    *(uint8_t*)0x7fff001feeca = t649;
    *(uint8_t*)0x7fff001feec9 = t650;
    *(uint64_t*)0x7fff001feec8 = v7344;

    // 0x1425d4b30: and eax, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x1425d4b5d: mov qword ptr [r13 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t652;
    *(uint8_t*)0x7fff001feeee = t653;
    *(uint8_t*)0x7fff001feeed = t654;
    *(uint8_t*)0x7fff001feeec = t655;
    *(uint8_t*)0x7fff001feeeb = t656;
    *(uint8_t*)0x7fff001feeea = t657;
    *(uint8_t*)0x7fff001feee9 = t658;
    *(uint64_t*)0x7fff001feee8 = v7551;

    // 0x1425d4bdb: or ebx, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x1425d4bde: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7683;

    // 0x1425d4be1: adc r8d, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x1425d4be7: cmp rdx, r9
    *(bytes<0>*)<sym> = v7683;

    // 0x1425d4bea: sbb r8d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x1425d4c15: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t662;
    *(uint8_t*)0x7fff001fef2e = t663;
    *(uint8_t*)0x7fff001fef2d = t664;
    *(uint8_t*)0x7fff001fef2c = t665;
    *(uint8_t*)0x7fff001fef2b = t666;
    *(uint8_t*)0x7fff001fef2a = t667;
    *(uint8_t*)0x7fff001fef29 = t668;
    *(uint64_t*)0x7fff001fef28 = v7822;

    // 0x1425d4c1c: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t500;

    // 0x1425d4c36: movzx eax, al
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x1425d4ce2: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t671;
    *(uint8_t*)0x7fff001fef36 = t672;
    *(uint8_t*)0x7fff001fef35 = t673;
    *(uint8_t*)0x7fff001fef34 = t674;
    *(uint8_t*)0x7fff001fef33 = t675;
    *(uint8_t*)0x7fff001fef32 = t676;
    *(uint8_t*)0x7fff001fef31 = t677;
    *(uint64_t*)0x7fff001fef30 = v8039;

    // 0x1425d4d29: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t678;
    *(uint8_t*)0x7fff001fef3e = t679;
    *(uint8_t*)0x7fff001fef3d = t680;
    *(uint8_t*)0x7fff001fef3c = t681;
    *(uint8_t*)0x7fff001fef3b = t682;
    *(uint8_t*)0x7fff001fef3a = t683;
    *(uint8_t*)0x7fff001fef39 = t684;
    *(uint64_t*)0x7fff001fef38 = v8105;

    // 0x1425d4d49: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t685;
    *(uint8_t*)0x7fff001fef46 = t686;
    *(uint8_t*)0x7fff001fef45 = t687;
    *(uint8_t*)0x7fff001fef44 = t688;
    *(uint8_t*)0x7fff001fef43 = t689;
    *(uint8_t*)0x7fff001fef42 = t690;
    *(uint8_t*)0x7fff001fef41 = t691;
    *(uint64_t*)0x7fff001fef40 = v8140;

    // 0x1425d4d58: mov ecx, edi
    *(bytes<0>*)<sym> = t692;

    // 0x1425d4d6b: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t693;
    *(uint8_t*)0x7fff001fef66 = t694;
    *(uint8_t*)0x7fff001fef65 = t695;
    *(uint8_t*)0x7fff001fef64 = t696;
    *(uint8_t*)0x7fff001fef63 = t697;
    *(uint8_t*)0x7fff001fef62 = t698;
    *(uint8_t*)0x7fff001fef61 = t699;
    *(uint64_t*)0x7fff001fef60 = v8178;

    // 0x1425d4dcb: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v8288;

    // 0x1425d4de3: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v8313;

    // 0x1425d4e1d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v8408;

    // 0x1425d4e82: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8514;

    // 0x1403fff7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1403fff81;

    // 0x1403fff89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1403fff8d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v8643;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v8651;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v8683;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v8681;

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
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;
```
