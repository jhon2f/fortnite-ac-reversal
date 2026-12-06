# Devirtualized pseudocode — chain driver_1403913db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403913db` |
| seed | `0x2283dc8c5a0f16a0` |
| insns_emulated | `3578` |
| expected_insns | `1078` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6186 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1329 |
| constant-only writes after fold  | 1329 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 658 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff070
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258d6
```

## CSE common sub-expressions

```
    t1 = (v2973 - v4099)
    t2 = (v4124 - v4099)
    t3 = (v4117 + v4126)
    t4 = (v4134 - v4111)
    t5 = (v4150 + v4142)
    t6 = (v4162 + v4126)
    t7 = (v4169 - v4111)
    t8 = (v4111 + v4099)
    t9 = (v4185 + v4187)
   t10 = (v4177 - v4187)
   t11 = (v4207 + v4199)
   t12 = (v4473 ^ v4471)
   t13 = (v4475 * v4471)
   t14 = (v4486 >> 0x3c)
   t15 = (v4495 >> 0x20)
   t16 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t17 = (v4504 ^ v4482)
   t18 = (v4530 * v4471)
   t19 = (v4545 ^ v4543)
   t20 = (v4547 * v4543)
   t21 = (v4558 >> 0x3c)
   t22 = (v4567 >> 0x20)
   t23 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t24 = (v4576 ^ v4554)
   t25 = (v4592 ^ v4590)
   t26 = (v4594 * v4590)
   t27 = (v4605 >> 0x3c)
   t28 = (v4614 >> 0x20)
   t29 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t30 = (v4583 * v4543)
   t31 = (v4623 ^ v4601)
   t32 = (v4634 * v4590)
   t33 = (v4641 ^ v4630)
   t34 = (v4654 ^ v4652)
   t35 = (v4656 * v4652)
   t36 = (v4667 >> 0x3c)
   t37 = (v4676 >> 0x20)
   t38 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t39 = (v4692 ^ v4645)
   t40 = (v4685 ^ v4663)
   t41 = (v4701 * v4652)
   t42 = (v4708 ^ v4630)
   t43 = (v4719 ^ v4712)
   t44 = (v4541 ^ v4630)
   t45 = (v4746 + v4728)
   t46 = (v4721 | v4694)
   t47 = concat(0x0, ((v4768 == 1) ? 0x1 : 0x0))
   t48 = (v3608 ^ v4772)
   t49 = (v4774 * v4772)
   t50 = (v4785 >> 0x3c)
   t51 = (v4794 >> 0x20)
   t52 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t53 = (v4803 ^ v4781)
   t54 = (v4810 * v4772)
   t55 = (v4817 ^ v4630)
   t56 = concat(0x0, ((v4836 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4842)
   t58 = (v4867 ^ v4863)
   t59 = (v4869 * v4863)
   t60 = (v4880 >> 0x3c)
   t61 = (v4889 >> 0x20)
   t62 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t63 = (v4907 ^ v4905)
   t64 = (v4909 * v4905)
   t65 = (v4920 >> 0x3c)
   t66 = (v4929 >> 0x20)
   t67 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t68 = (v4898 ^ v4876)
   t69 = (v4945 * v4863)
   t70 = (v4938 ^ v4916)
   t71 = (v4956 * v4905)
   t72 = (v4952 ^ v4963)
   t73 = (v4974 ^ v4967)
   t74 = (v4998 ^ v4996)
   t75 = (v5000 * v4996)
   t76 = (v5011 >> 0x3c)
   t77 = (v5020 >> 0x20)
   t78 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t79 = (v5029 ^ v5007)
   t80 = (v5036 * v4996)
   t81 = (v5043 ^ v4963)
   t82 = (v5054 ^ v5047)
   t83 = (v5078 ^ v5076)
   t84 = (v5080 * v5076)
   t85 = (v5091 >> 0x3c)
   t86 = (v5100 >> 0x20)
   t87 = (v5102 >> (zext<64>(extract<7:0>(v5093)) & 0x3f))
   t88 = (v5109 ^ v5087)
   t89 = (v5116 * v5076)
   t90 = (v5123 ^ v4963)
   t91 = (v5134 ^ v5127)
   t92 = (v4748 * v4850)
   t93 = (v5180 - v5156)
   t94 = (v5194 | v4983)
   t95 = (v5196 | v5143)
   t96 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5214)
   t98 = (v5237 ^ v5235)
   t99 = (v5239 * v5235)
  t100 = (v5250 >> 0x3c)
  t101 = (v5246 >> 0x20)
  t102 = (v5261 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
  t103 = (v5268 ^ v5252)
  t104 = (v5275 * v5235)
  t105 = (v5282 ^ v4963)
  t106 = (v5190 + v5156)
  t107 = (v5286 - v5293)
  t108 = (v5309 + v5301)
  t109 = (v5311 * v5222)
  t110 = (v5323 + v5293)
  t111 = (v5605 - v5367)
  t112 = (v5721 - v5367)
  t113 = (v5728 - v5628)
  t114 = (v5744 + v5736)
  t115 = (v5827 + v5367)
  t116 = (v5848 - v5840)
  t117 = (v5805 - v5367)
  t118 = (v5875 - v5628)
  t119 = (v5891 - v5871)
  t120 = (v5947 + v5899)
  t121 = concat(extract<63:8>(v5367), 0x0)
  t122 = (v6261 - v5367)
  t123 = (v6268 - v5628)
  t124 = (v6284 - v5871)
  t125 = (v6292 - v6037)
  t126 = (v6308 + v6300)
  t127 = (v5840 + v3465)
  t128 = (v6318 + v5871)
  t129 = (v6326 + v6037)
  t130 = (v6342 + v6334)
  t131 = (v6400 | v5162)
  t132 = (v6431 - v6424)
  t133 = (v6441 | v4843)
  t134 = (v6433 + v6450)
  t135 = (v6452 * v6443)
  t136 = (v6450 - v6454)
  t137 = (v6498 - v6424)
  t138 = (v6490 + v6433)
  t139 = (v6454 + v6424)
  t140 = (v6544 - v6577)
  t141 = (v6552 - v6577)
  t142 = (v6560 + v6577)
  t143 = (v6602 - v6642)
  t144 = (v6610 + v6642)
  t145 = (v6662 + v6654)
  t146 = (v6715 - v6708)
  t147 = (v6717 + v6725)
  t148 = (v6746 * v6727)
  t149 = (v6752 - v6748)
  t150 = (v6754 - v6708)
  t151 = (v6762 + v6725)
  t152 = (v6727 - v6805)
  t153 = (v6809 - v6748)
  t154 = (v6748 + v6708)
  t155 = (v6825 + v6805)
  t156 = (v6841 + v6833)
  t157 = (v6906 - v6899)
  t158 = (v6908 + v6938)
  t159 = (v6940 * v6458)
  t160 = (v6887 & v6946)
  t161 = (v6964 >> 0x22)
  t162 = zext<?>(v6984)
  t163 = zext<?>(v7000)
  t164 = zext<?>(v7024)
  t165 = (v7025 << 0x22)
  t166 = zext<?>(v7050)
  t167 = zext<?>(v7058)
  t168 = (v6938 - v6942)
  t169 = (v7081 - v6899)
  t170 = (v7040 + v7083)
  t171 = zext<?>(v7125)
  t172 = (v7158 >> 0x1a)
  t173 = zext<?>(v7167)
  t174 = zext<?>(v7170)
  t175 = concat(0x0, (((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7212)
  t178 = zext<?>(v7223)
  t179 = zext<?>(v7231)
  t180 = zext<?>(v7240)
  t181 = zext<?>(v7249)
  t182 = (v7241 << 0x1a)
  t183 = (v7061 >> 0x34)
  t184 = zext<?>(v7298)
  t185 = concat(0x0, (((~(v7315) & ~(v7319)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7323)
  t187 = concat(0x0, ((v7344 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7348)
  t189 = zext<?>(v7356)
  t190 = concat(0x0, (((~(v7373) & ~(v7377)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7398)
  t192 = zext<?>(v7407)
  t193 = concat(0x0, ((v7428 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7432)
  t195 = zext<?>(v7440)
  t196 = zext<?>(v7448)
  t197 = zext<?>(v7457)
  t198 = zext<?>(v7466)
  t199 = zext<?>(v7475)
  t200 = (v7484 & v7264)
  t201 = (v7486 + v7083)
  t202 = (v7476 << 0x34)
  t203 = (v7493 + v7501)
  t204 = (v7073 + v6908)
  t205 = (v6942 + v6899)
  t206 = (v7508 - v7110)
  t207 = (v7516 - v7110)
  t208 = (v7524 + v7110)
  t209 = (v7540 - v7558)
  t210 = (v7548 + v7558)
  t211 = (v7578 + v7570)
  t212 = (v7671 - v7673)
  t213 = (v7687 - v7673)
  t214 = (v7689 - v7683)
  t215 = (v7705 + v7683)
  t216 = (v7673 + v7709)
  t217 = -(v7709)
  t218 = (v7745 | v5056)
  t219 = (v7754 - v7756)
  t220 = concat(extract<63:8>(v7717), 0x0)
  t221 = (v7747 | v4976)
  t222 = concat(extract<63:8>(v7777), ((v7782 == 0) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v7777), (((v7782 == 0) ? 0x1 : 0x0) & 0xee))
  t224 = zext<?>(v7801)
  t225 = (v7804 | v7811)
  t226 = (v7813 * v7758)
  t227 = (v7820 + v7756)
  t228 = concat(extract<63:8>(v7594), 0x0)
  t229 = (v8069 - v8071)
  t230 = (v8081 * v8073)
  t231 = (v8089 - v8083)
  t232 = (v8071 + v8083)
  t233 = (v8073 - v8083)
  t234 = (v8109 + v8105)
  t235 = (v8117 - v8105)
  t236 = (v8166 + v4728)
  t237 = (v8193 * v8195)
  t238 = (v8201 * v8195)
  t239 = (v8207 + v8203)
  t240 = (v8209 * v6402)
  t241 = (v8203 - v8217)
  t242 = (v8229 + v8221)
  t243 = (v8221 - v8239)
  t244 = (v8251 + v8243)
  t245 = (v8273 + v8265)
  t246 = (v8265 - v8283)
  t247 = (v8295 + v8287)
  t248 = (v8197 + v3543)
  t249 = (v8309 + v8217)
  t250 = (v8317 + v8239)
  t251 = (v8333 + v8283)
  t252 = (v8357 + v8349)
  t253 = (v8359 + v7915)
  t254 = (v8541 * v8539)
  t255 = (v8547 >> 0x20)
  t256 = (v8556 >> 0x3c)
  t257 = (v8549 >> (zext<64>(extract<7:0>(v8558)) & 0x3f))
  t258 = (v8565 ^ v8543)
  t259 = (v8574 * v8539)
  t260 = (v8581 ^ v8535)
  t261 = (v8537 << 0x30)
  t262 = (v8592 | v8431)
  t263 = (v8606 * v8585)
  t264 = -(v8608)
  t265 = (v8624 * v8585)
  t266 = (v8630 ^ v8535)
  t267 = (v8632 ^ v8626)
  t268 = (v8646 * v8585)
  t269 = (v8652 - v8648)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v3478)
  t355 = extract<55:48>(v3478)
  t356 = extract<47:40>(v3478)
  t357 = extract<39:32>(v3478)
  t358 = extract<31:24>(v3478)
  t359 = extract<23:16>(v3478)
  t360 = extract<15:8>(v3478)
  t361 = extract<63:56>(v3491)
  t362 = extract<55:48>(v3491)
  t363 = extract<47:40>(v3491)
  t364 = extract<39:32>(v3491)
  t365 = extract<31:24>(v3491)
  t366 = extract<23:16>(v3491)
  t367 = extract<15:8>(v3491)
  t368 = extract<63:56>(v3517)
  t369 = extract<55:48>(v3517)
  t370 = extract<47:40>(v3517)
  t371 = extract<39:32>(v3517)
  t372 = extract<31:24>(v3517)
  t373 = extract<23:16>(v3517)
  t374 = extract<15:8>(v3517)
  t375 = extract<63:56>(v3530)
  t376 = extract<55:48>(v3530)
  t377 = extract<47:40>(v3530)
  t378 = extract<39:32>(v3530)
  t379 = extract<31:24>(v3530)
  t380 = extract<23:16>(v3530)
  t381 = extract<15:8>(v3530)
  t382 = extract<63:56>(v3556)
  t383 = extract<55:48>(v3556)
  t384 = extract<47:40>(v3556)
  t385 = extract<39:32>(v3556)
  t386 = extract<31:24>(v3556)
  t387 = extract<23:16>(v3556)
  t388 = extract<15:8>(v3556)
  t389 = extract<63:56>(v3569)
  t390 = extract<55:48>(v3569)
  t391 = extract<47:40>(v3569)
  t392 = extract<39:32>(v3569)
  t393 = extract<31:24>(v3569)
  t394 = extract<23:16>(v3569)
  t395 = extract<15:8>(v3569)
  t396 = extract<63:56>(v3582)
  t397 = extract<55:48>(v3582)
  t398 = extract<47:40>(v3582)
  t399 = extract<39:32>(v3582)
  t400 = extract<31:24>(v3582)
  t401 = extract<23:16>(v3582)
  t402 = extract<15:8>(v3582)
  t403 = extract<63:56>(v3595)
  t404 = extract<55:48>(v3595)
  t405 = extract<47:40>(v3595)
  t406 = extract<39:32>(v3595)
  t407 = extract<31:24>(v3595)
  t408 = extract<23:16>(v3595)
  t409 = extract<15:8>(v3595)
  t410 = extract<63:56>(v3636)
  t411 = extract<55:48>(v3636)
  t412 = extract<47:40>(v3636)
  t413 = extract<39:32>(v3636)
  t414 = extract<31:24>(v3636)
  t415 = extract<23:16>(v3636)
  t416 = extract<15:8>(v3636)
  t417 = extract<63:56>(v4728)
  t418 = extract<55:48>(v4728)
  t419 = extract<47:40>(v4728)
  t420 = extract<39:32>(v4728)
  t421 = extract<31:24>(v4728)
  t422 = extract<23:16>(v4728)
  t423 = extract<15:8>(v4728)
  t424 = (v4821 - v4828)
  t425 = (extract<31:0>(v4840) & extract<31:0>(v4770))
  t426 = extract<63:56>(v4843)
  t427 = extract<55:48>(v4843)
  t428 = extract<47:40>(v4843)
  t429 = extract<39:32>(v4843)
  t430 = extract<31:24>(v4842)
  t431 = extract<23:16>(v4842)
  t432 = extract<15:8>(v4842)
  t433 = extract<63:56>(v4976)
  t434 = extract<55:48>(v4976)
  t435 = extract<47:40>(v4976)
  t436 = extract<39:32>(v4976)
  t437 = extract<31:24>(v4976)
  t438 = extract<23:16>(v4976)
  t439 = extract<15:8>(v4976)
  t440 = extract<63:56>(v5056)
  t441 = extract<55:48>(v5056)
  t442 = extract<47:40>(v5056)
  t443 = extract<39:32>(v5056)
  t444 = extract<31:24>(v5056)
  t445 = extract<23:16>(v5056)
  t446 = extract<15:8>(v5056)
  t447 = extract<63:56>(v5136)
  t448 = extract<55:48>(v5136)
  t449 = extract<47:40>(v5136)
  t450 = extract<39:32>(v5136)
  t451 = extract<31:24>(v5136)
  t452 = extract<23:16>(v5136)
  t453 = extract<15:8>(v5136)
  t454 = (extract<31:0>(v5212) & 0x1)
  t455 = extract<63:56>(v5215)
  t456 = extract<55:48>(v5215)
  t457 = extract<47:40>(v5215)
  t458 = extract<39:32>(v5215)
  t459 = extract<31:24>(v5214)
  t460 = extract<23:16>(v5214)
  t461 = extract<15:8>(v5214)
  t462 = extract<63:56>(v5367)
  t463 = extract<55:48>(v5367)
  t464 = extract<47:40>(v5367)
  t465 = extract<39:32>(v5367)
  t466 = extract<31:24>(v5367)
  t467 = extract<23:16>(v5367)
  t468 = extract<15:8>(v5367)
  t469 = extract<63:56>(v6381)
  t470 = extract<55:48>(v6381)
  t471 = extract<47:40>(v6381)
  t472 = extract<39:32>(v6381)
  t473 = extract<31:24>(v6381)
  t474 = extract<23:16>(v6381)
  t475 = extract<15:8>(v6381)
  t476 = extract<63:56>(v6402)
  t477 = extract<55:48>(v6402)
  t478 = extract<47:40>(v6402)
  t479 = extract<39:32>(v6402)
  t480 = extract<31:24>(v6402)
  t481 = extract<23:16>(v6402)
  t482 = extract<15:8>(v6402)
  t483 = extract<63:56>(v6687)
  t484 = extract<55:48>(v6687)
  t485 = extract<47:40>(v6687)
  t486 = extract<39:32>(v6687)
  t487 = extract<31:24>(v6687)
  t488 = extract<23:16>(v6687)
  t489 = extract<15:8>(v6687)
  t490 = extract<63:56>(v6458)
  t491 = extract<55:48>(v6458)
  t492 = extract<47:40>(v6458)
  t493 = extract<39:32>(v6458)
  t494 = extract<31:24>(v6458)
  t495 = extract<23:16>(v6458)
  t496 = extract<15:8>(v6458)
  t497 = extract<63:56>(v6855)
  t498 = extract<55:48>(v6855)
  t499 = extract<47:40>(v6855)
  t500 = extract<39:32>(v6855)
  t501 = extract<31:24>(v6855)
  t502 = extract<23:16>(v6855)
  t503 = extract<15:8>(v6855)
  t504 = extract<63:56>(v6908)
  t505 = extract<55:48>(v6908)
  t506 = extract<47:40>(v6908)
  t507 = extract<39:32>(v6908)
  t508 = extract<31:24>(v6908)
  t509 = extract<23:16>(v6908)
  t510 = extract<15:8>(v6908)
  t511 = extract<31:0>(v6966)
  t512 = (extract<31:0>(v6966) + zext<?>(v6994))
  t513 = (v7000 - (v6984 + zext<?>(v7018)))
  t514 = extract<31:0>(v6876)
  t515 = extract<63:56>(v7083)
  t516 = extract<55:48>(v7083)
  t517 = extract<47:40>(v7083)
  t518 = extract<39:32>(v7083)
  t519 = extract<31:24>(v7083)
  t520 = extract<23:16>(v7083)
  t521 = extract<15:8>(v7083)
  t522 = (v7058 & 0x3ffffff)
  t523 = extract<31:0>(v7160)
  t524 = -(v7125)
  t525 = (v7167 + extract<31:0>(v7193))
  t526 = (v7212 & 0x3ffffff)
  t527 = (v7212 - v7170)
  t528 = (v7231 - extract<31:0>(v7210))
  t529 = (0x3ffffff & v7240)
  t530 = extract<63:56>(v7271)
  t531 = extract<55:48>(v7271)
  t532 = extract<47:40>(v7271)
  t533 = extract<39:32>(v7271)
  t534 = extract<31:24>(v7271)
  t535 = extract<23:16>(v7271)
  t536 = extract<15:8>(v7271)
  t537 = extract<31:0>(v7271)
  t538 = -(v7223)
  t539 = (extract<31:0>(v7160) + extract<31:0>(v7193))
  t540 = (v7323 & 0x3ffffff)
  t541 = (extract<31:0>(v7346) & extract<31:0>(v7193))
  t542 = (v7348 | extract<31:0>(v7321))
  t543 = (v7249 - v7223)
  t544 = (v7170 + extract<31:0>(v7210))
  t545 = -(v7398)
  t546 = (v7407 & 0x3ffffff)
  t547 = (extract<31:0>(v7430) & extract<31:0>(v7210))
  t548 = (v7432 | extract<31:0>(v7379))
  t549 = (v7440 + v7298)
  t550 = (v7457 + v7356)
  t551 = (v7466 - v7448)
  t552 = (((v7782 == 0) ? 0x1 : 0x0) & 0xee)
  t553 = zext<?>(v7800)
  t554 = extract<63:56>(v7915)
  t555 = extract<55:48>(v7915)
  t556 = extract<47:40>(v7915)
  t557 = extract<39:32>(v7915)
  t558 = extract<31:24>(v7915)
  t559 = extract<23:16>(v7915)
  t560 = extract<15:8>(v7915)
  t561 = extract<63:56>(v7928)
  t562 = extract<55:48>(v7928)
  t563 = extract<47:40>(v7928)
  t564 = extract<39:32>(v7928)
  t565 = extract<31:24>(v7928)
  t566 = extract<23:16>(v7928)
  t567 = extract<15:8>(v7928)
  t568 = extract<63:56>(v7941)
  t569 = extract<55:48>(v7941)
  t570 = extract<47:40>(v7941)
  t571 = extract<39:32>(v7941)
  t572 = extract<31:24>(v7941)
  t573 = extract<23:16>(v7941)
  t574 = extract<15:8>(v7941)
  t575 = extract<63:56>(v7594)
  t576 = extract<55:48>(v7594)
  t577 = extract<47:40>(v7594)
  t578 = extract<39:32>(v7594)
  t579 = extract<31:24>(v7594)
  t580 = extract<23:16>(v7594)
  t581 = extract<15:8>(v7594)
  t582 = extract<63:56>(v7737)
  t583 = extract<55:48>(v7737)
  t584 = extract<47:40>(v7737)
  t585 = extract<39:32>(v7737)
  t586 = extract<31:24>(v7737)
  t587 = extract<23:16>(v7737)
  t588 = extract<15:8>(v7737)
  t589 = extract<63:56>(v7824)
  t590 = extract<55:48>(v7824)
  t591 = extract<47:40>(v7824)
  t592 = extract<39:32>(v7824)
  t593 = extract<31:24>(v7824)
  t594 = extract<23:16>(v7824)
  t595 = extract<15:8>(v7824)
  t596 = extract<63:56>(v8145)
  t597 = extract<55:48>(v8145)
  t598 = extract<47:40>(v8145)
  t599 = extract<39:32>(v8145)
  t600 = extract<31:24>(v8145)
  t601 = extract<23:16>(v8145)
  t602 = extract<15:8>(v8145)
  t603 = extract<63:56>(v8174)
  t604 = extract<55:48>(v8174)
  t605 = extract<47:40>(v8174)
  t606 = extract<39:32>(v8174)
  t607 = extract<31:24>(v8174)
  t608 = extract<23:16>(v8174)
  t609 = extract<15:8>(v8174)
  t610 = extract<63:56>(v8413)
  t611 = extract<55:48>(v8413)
  t612 = extract<47:40>(v8413)
  t613 = extract<39:32>(v8413)
  t614 = extract<31:24>(v8413)
  t615 = extract<23:16>(v8413)
  t616 = extract<15:8>(v8413)
  t617 = extract<63:56>(v8421)
  t618 = extract<55:48>(v8421)
  t619 = extract<47:40>(v8421)
  t620 = extract<39:32>(v8421)
  t621 = extract<31:24>(v8421)
  t622 = extract<23:16>(v8421)
  t623 = extract<15:8>(v8421)
  t624 = extract<63:56>(v8453)
  t625 = extract<55:48>(v8453)
  t626 = extract<47:40>(v8453)
  t627 = extract<39:32>(v8453)
  t628 = extract<31:24>(v8453)
  t629 = extract<23:16>(v8453)
  t630 = extract<15:8>(v8453)
  t631 = extract<63:56>(v8451)
  t632 = extract<55:48>(v8451)
  t633 = extract<47:40>(v8451)
  t634 = extract<39:32>(v8451)
  t635 = extract<31:24>(v8451)
  t636 = extract<23:16>(v8451)
  t637 = extract<15:8>(v8451)
  t638 = extract<7:0>(v8599)
  t639 = (0x2 * extract<7:0>(v8599))
  t640 = (0x3 * extract<7:0>(v8599))
  t641 = (0x4 * extract<7:0>(v8599))
  t642 = (0x5 * extract<7:0>(v8599))
  t643 = (0x6 * extract<7:0>(v8599))
  t644 = (0x7 * extract<7:0>(v8599))
  t645 = (0x8 * extract<7:0>(v8599))
  t646 = (0x9 * extract<7:0>(v8599))
  t647 = (0xa * extract<7:0>(v8599))
  t648 = (0xb * extract<7:0>(v8599))
  t649 = (0xc * extract<7:0>(v8599))
  t650 = (0xd * extract<7:0>(v8599))
  t651 = (0xe * extract<7:0>(v8599))
  t652 = (0xf * extract<7:0>(v8599))
  t653 = (0x10 * extract<7:0>(v8599))
  t654 = (0x11 * extract<7:0>(v8599))
  t655 = (0x12 * extract<7:0>(v8599))
  t656 = (0x13 * extract<7:0>(v8599))
  t657 = (0x14 * extract<7:0>(v8599))
  t658 = (0x15 * extract<7:0>(v8599))
  t659 = (0x16 * extract<7:0>(v8599))
  t660 = (0x17 * extract<7:0>(v8599))
  t661 = (0x18 * extract<7:0>(v8599))
  t662 = (0x19 * extract<7:0>(v8599))
  t663 = (0x1a * extract<7:0>(v8599))
  t664 = (0x1b * extract<7:0>(v8599))
  t665 = (0x1c * extract<7:0>(v8599))
  t666 = (0x1d * extract<7:0>(v8599))
  t667 = (0x1e * extract<7:0>(v8599))
  t668 = (0x1f * extract<7:0>(v8599))
  t669 = (0x20 * extract<7:0>(v8599))
  t670 = (0x21 * extract<7:0>(v8599))
  t671 = (0x22 * extract<7:0>(v8599))
  t672 = (0x23 * extract<7:0>(v8599))
  t673 = (0x24 * extract<7:0>(v8599))
  t674 = (0x25 * extract<7:0>(v8599))
  t675 = (0x26 * extract<7:0>(v8599))
  t676 = (0x27 * extract<7:0>(v8599))
  t677 = (0x28 * extract<7:0>(v8599))
  t678 = (0x29 * extract<7:0>(v8599))
  t679 = (0x2a * extract<7:0>(v8599))
  t680 = (0x2b * extract<7:0>(v8599))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141af567e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ebf6c6: mov rbp, rsp
    rbp = v2783;

    // 0x140ebf6d0: mov r13, r12
    r13 = v2673;

    // 0x140ebf6d3: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140ebf71b: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x140ebf776: mov rdx, r8
    rdx = v2973;

    // 0x140ebf793: imul rdi, rax
    rdi = v3006;

    // 0x140ebf7d1: mov rax, rdi
    rax = v3093;

    // 0x140ebf7e4: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x140ebf7ff: mov rdx, rcx
    rdx = v3134;

    // 0x140ebf802: mov r15, rcx
    r15 = v3134;

    // 0x140ebf805: xor rdx, rax
    rdx = v3136;

    // 0x140ebf80c: mov rcx, rdx
    rcx = v3149;

    // 0x140ebf813: mov rsi, rdx
    rsi = v3149;

    // 0x140ebf82a: mov r11, r15
    r11 = v3140;

    // 0x140ebf82d: xor r11, rdx
    r11 = v3185;

    // 0x140ebf834: mov rcx, r11
    rcx = v3196;

    // 0x140ebf83b: mov r10, r11
    r10 = v3196;

    // 0x140ebf85d: mov rdx, r15
    rdx = v3140;

    // 0x140ebf864: xor rdx, rax
    rdx = v3247;

    // 0x140ebf86b: mov rcx, rdx
    rcx = v3269;

    // 0x140ebf872: mov r11, rdx
    r11 = v3269;

    // 0x140ebf8c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v2883;

    // 0x140ebf8cc: or rax, rcx
    rax = v3300;

    // 0x140ebf8e4: mov rdx, r15
    rdx = v3140;

    // 0x140ebf8e7: xor rdx, r10
    rdx = v3412;

    // 0x140ebf8ee: mov rcx, rdx
    rcx = v3423;

    // 0x140ebf8f5: mov rax, rdx
    rax = v3423;

    // 0x140ebf8ff: mov rcx, r13
    rcx = v2805;

    // 0x140ebf909: mov r13, qword ptr [r13]
    r13 = v2710;

    // 0x140ebf914: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x140ebf91c: mov r15, qword ptr [rcx + 0x30]
    r15 = v2050;

    // 0x140ebf92f: mov r15, qword ptr [rcx + 0x50]
    r15 = v2054;

    // 0x140ebf937: mov r15, qword ptr [rcx + 0x88]
    r15 = v2058;

    // 0x140ebf942: mov r15, qword ptr [rcx + 0xc0]
    r15 = v2390;

    // 0x140ebf950: mov r15, qword ptr [rcx + 0xe8]
    r15 = v2051;

    // 0x140ebf95e: mov r15, qword ptr [rcx + 0xf8]
    r15 = v2053;

    // 0x140ebf96c: mov r15, qword ptr [rcx + 0x100]
    r15 = v2055;

    // 0x140ebf97a: mov r15, qword ptr [rcx + 0x150]
    r15 = v2403;

    // 0x140ebf988: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x140ebf9ab: mov r15, qword ptr [rcx + 0x170]
    r15 = v2049;

    // 0x140ebf9b9: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140ebf9c7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3052;

    // 0x140ebf9ce: mov r15, qword ptr [rbp - 0x78]
    r15 = v3016;

    // 0x140ebfa0b: imul rbx, r15
    rbx = v3113;

    // 0x140ebfa1c: mov r10, qword ptr [rbp - 0x80]
    r10 = v2807;

    // 0x140ebfa43: imul rdx, r15
    rdx = v3782;

    // 0x140ebfa4a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2944;

    // 0x140ebfa4e: imul rax, rdi
    rax = v3753;

    // 0x140ebfa5e: imul rsi, rdi
    rsi = v3812;

    // 0x140ebfa7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2883;

    // 0x140ebfa8f: mov rax, rdx
    rax = v3869;

    // 0x140ebfa95: imul rax, rdi
    rax = v3890;

    // 0x140ebfaef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3543;

    // 0x140ebfaf6: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfb1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2902;

    // 0x140ebfb20: imul rdx, r14
    rdx = v4025;

    // 0x140ebfb37: imul rcx, rdi
    rcx = v4066;

    // 0x140ebfb46: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3569;

    // 0x140ebfb4d: sub r8, r9
    r8 = t1;

    // 0x140ebfb50: mov r11, qword ptr [rbp - 0x38]
    r11 = v2870;

    // 0x140ebfb54: imul r8, r11
    r8 = v4101;

    // 0x140ebfb65: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfb68: sub rcx, r9
    rcx = t2;

    // 0x140ebfb6b: add rax, rcx
    rax = t3;

    // 0x140ebfb6e: sub rax, r8
    rax = t4;

    // 0x140ebfb7b: add rdx, rax
    rdx = t5;

    // 0x140ebfb8b: add rax, rcx
    rax = t6;

    // 0x140ebfb8e: sub rax, r8
    rax = t7;

    // 0x140ebfb91: lea rcx, [r8 + r9]
    rcx = t8;

    // 0x140ebfb95: imul rdx, r14
    rdx = v4152;

    // 0x140ebfb99: add rcx, rdx
    rcx = t9;

    // 0x140ebfb9c: sub rax, rdx
    rax = t10;

    // 0x140ebfba9: add rdx, rax
    rdx = t11;

    // 0x140ebfbac: imul rdx, rdi
    rdx = v4209;

    // 0x140ebfbbe: mov rdx, r10
    rdx = v3763;

    // 0x140ebfbc4: mov r9, qword ptr [rbp - 0x48]
    r9 = v2977;

    // 0x140ebfbd8: imul rcx, r11
    rcx = v4246;

    // 0x140ebfbdf: mov r10, qword ptr [rbp - 0x10]
    r10 = v3347;

    // 0x140ebfbe6: mov r9, rcx
    r9 = v4258;

    // 0x140ebfbf6: imul rax, r14
    rax = v4280;

    // 0x140ebfc07: mov r10, rdx
    r10 = v4225;

    // 0x140ebfc23: imul rdx, rdi
    rdx = v4321;

    // 0x140ebfc4b: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfc55: sub rcx, r8
    rcx = v4387;

    // 0x140ebfc68: mov r12, r10
    r12 = v4301;

    // 0x140ebfc6e: imul rax, r14
    rax = v4408;

    // 0x140ebfc82: add rax, r8
    rax = v4435;

    // 0x140ebfc85: imul rcx, rdi
    rcx = v4449;

    // 0x140ebfc89: mov r8, rcx
    r8 = v4465;

    // 0x140ebfc96: mov rsi, r13
    rsi = v3608;

    // 0x140ebfc99: xor rsi, rdx
    rsi = t12;

    // 0x140ebfc9c: imul rsi, rdx
    rsi = t13;

    // 0x140ebfca0: mov rcx, rsi
    rcx = v4482;

    // 0x140ebfca3: shr rcx, 0x3c
    rcx = t14;

    // 0x140ebfca7: mov rdi, rsi
    rdi = v4482;

    // 0x140ebfcaa: shr rdi, 0x20
    rdi = t15;

    // 0x140ebfcae: shr rdi, cl
    rdi = t16;

    // 0x140ebfcbb: xor rdi, rsi
    rdi = t17;

    // 0x140ebfcbe: imul rdi, rdx
    rdi = t18;

    // 0x140ebfcc2: mov r9, rdi
    r9 = v4537;

    // 0x140ebfccf: mov rsi, r13
    rsi = v3608;

    // 0x140ebfcd2: xor rsi, rax
    rsi = t19;

    // 0x140ebfcd5: imul rsi, rax
    rsi = t20;

    // 0x140ebfcd9: mov rcx, rsi
    rcx = v4554;

    // 0x140ebfcdc: shr rcx, 0x3c
    rcx = t21;

    // 0x140ebfce0: mov rdx, rsi
    rdx = v4554;

    // 0x140ebfce3: shr rdx, 0x20
    rdx = t22;

    // 0x140ebfce7: shr rdx, cl
    rdx = t23;

    // 0x140ebfcea: xor rdx, rsi
    rdx = t24;

    // 0x140ebfcf7: mov r8, r13
    r8 = v3608;

    // 0x140ebfcfa: xor r8, rdi
    r8 = t25;

    // 0x140ebfcfd: imul r8, rdi
    r8 = t26;

    // 0x140ebfd01: mov rcx, r8
    rcx = v4601;

    // 0x140ebfd04: shr rcx, 0x3c
    rcx = t27;

    // 0x140ebfd08: mov rsi, r8
    rsi = v4601;

    // 0x140ebfd0b: shr rsi, 0x20
    rsi = t28;

    // 0x140ebfd0f: shr rsi, cl
    rsi = t29;

    // 0x140ebfd12: imul rdx, rax
    rdx = t30;

    // 0x140ebfd16: xor rsi, r8
    rsi = t31;

    // 0x140ebfd19: imul rsi, rdi
    rsi = t32;

    // 0x140ebfd1d: xor rsi, rdx
    rsi = t33;

    // 0x140ebfd2a: mov rdi, r13
    rdi = v3608;

    // 0x140ebfd2d: xor rdi, rax
    rdi = t34;

    // 0x140ebfd30: imul rdi, rax
    rdi = t35;

    // 0x140ebfd34: mov rcx, rdi
    rcx = v4663;

    // 0x140ebfd37: shr rcx, 0x3c
    rcx = t36;

    // 0x140ebfd3b: mov r8, rdi
    r8 = v4663;

    // 0x140ebfd3e: shr r8, 0x20
    r8 = t37;

    // 0x140ebfd42: shr r8, cl
    r8 = t38;

    // 0x140ebfd4f: xor rcx, rsi
    rcx = t39;

    // 0x140ebfd52: xor r8, rdi
    r8 = t40;

    // 0x140ebfd55: imul r8, rax
    r8 = t41;

    // 0x140ebfd59: xor r8, rdx
    r8 = t42;

    // 0x140ebfd66: xor rdi, r8
    rdi = t43;

    // 0x140ebfd69: xor r9, rdx
    r9 = t44;

    // 0x140ebfd7d: add rax, r9
    rax = t45;

    // 0x140ebfd82: or rdi, rcx
    rdi = t46;

    // 0x140ebfd85: sete sil
    rsi = t47;

    // 0x140ebfd93: xor r13, rdi
    r13 = t48;

    // 0x140ebfd96: imul r13, rdi
    r13 = t49;

    // 0x140ebfd9a: mov rcx, r13
    rcx = v4781;

    // 0x140ebfd9d: shr rcx, 0x3c
    rcx = t50;

    // 0x140ebfda1: mov r8, r13
    r8 = v4781;

    // 0x140ebfda4: shr r8, 0x20
    r8 = t51;

    // 0x140ebfda8: shr r8, cl
    r8 = t52;

    // 0x140ebfdab: xor r8, r13
    r8 = t53;

    // 0x140ebfdae: imul r8, rdi
    r8 = t54;

    // 0x140ebfdb2: xor r8, rdx
    r8 = t55;

    // 0x140ebfdc7: sete cl
    rcx = t56;

    // 0x140ebfdca: and ecx, esi
    rcx = t57;

    // 0x140ebfdcc: mov rbx, rcx
    rbx = v4843;

    // 0x140ebfddd: mov r13, qword ptr [rbp - 0x40]
    r13 = v3530;

    // 0x140ebfde1: mov r8, r13
    r8 = v4865;

    // 0x140ebfde4: xor r8, rdi
    r8 = t58;

    // 0x140ebfde7: imul r8, rdi
    r8 = t59;

    // 0x140ebfdeb: mov rcx, r8
    rcx = v4876;

    // 0x140ebfdee: shr rcx, 0x3c
    rcx = t60;

    // 0x140ebfdf2: mov rsi, r8
    rsi = v4876;

    // 0x140ebfdf5: shr rsi, 0x20
    rsi = t61;

    // 0x140ebfdf9: shr rsi, cl
    rsi = t62;

    // 0x140ebfe06: mov r10, r13
    r10 = v4865;

    // 0x140ebfe09: xor r10, r9
    r10 = t63;

    // 0x140ebfe0c: imul r10, r9
    r10 = t64;

    // 0x140ebfe10: mov rcx, r10
    rcx = v4916;

    // 0x140ebfe13: shr rcx, 0x3c
    rcx = t65;

    // 0x140ebfe17: mov rdx, r10
    rdx = v4916;

    // 0x140ebfe1a: shr rdx, 0x20
    rdx = t66;

    // 0x140ebfe1e: shr rdx, cl
    rdx = t67;

    // 0x140ebfe21: xor rsi, r8
    rsi = t68;

    // 0x140ebfe24: imul rsi, rdi
    rsi = t69;

    // 0x140ebfe28: xor rdx, r10
    rdx = t70;

    // 0x140ebfe2b: imul rdx, r9
    rdx = t71;

    // 0x140ebfe2f: xor rsi, rdx
    rsi = t72;

    // 0x140ebfe3c: xor rcx, rsi
    rcx = t73;

    // 0x140ebfe3f: mov r9, rcx
    r9 = v4976;

    // 0x140ebfe53: mov rdi, r13
    rdi = v4865;

    // 0x140ebfe56: xor rdi, rsi
    rdi = t74;

    // 0x140ebfe59: imul rdi, rsi
    rdi = t75;

    // 0x140ebfe5d: mov rcx, rdi
    rcx = v5007;

    // 0x140ebfe60: shr rcx, 0x3c
    rcx = t76;

    // 0x140ebfe64: mov r8, rdi
    r8 = v5007;

    // 0x140ebfe67: shr r8, 0x20
    r8 = t77;

    // 0x140ebfe6b: shr r8, cl
    r8 = t78;

    // 0x140ebfe6e: xor r8, rdi
    r8 = t79;

    // 0x140ebfe71: imul r8, rsi
    r8 = t80;

    // 0x140ebfe75: xor r8, rdx
    r8 = t81;

    // 0x140ebfe82: xor rcx, r8
    rcx = t82;

    // 0x140ebfe85: mov r10, rcx
    r10 = v5056;

    // 0x140ebfe99: mov rdi, r13
    rdi = v4865;

    // 0x140ebfe9c: xor rdi, rsi
    rdi = t83;

    // 0x140ebfe9f: imul rdi, rsi
    rdi = t84;

    // 0x140ebfea3: mov rcx, rdi
    rcx = v5087;

    // 0x140ebfea6: shr rcx, 0x3c
    rcx = t85;

    // 0x140ebfeaa: mov r8, rdi
    r8 = v5087;

    // 0x140ebfead: shr r8, 0x20
    r8 = t86;

    // 0x140ebfeb1: shr r8, cl
    r8 = t87;

    // 0x140ebfeb4: xor r8, rdi
    r8 = t88;

    // 0x140ebfeb7: imul r8, rsi
    r8 = t89;

    // 0x140ebfebb: xor r8, rdx
    r8 = t90;

    // 0x140ebfec8: xor rcx, r8
    rcx = t91;

    // 0x140ebfecb: mov rdi, rcx
    rdi = v5136;

    // 0x140ebfed5: imul rax, rbx
    rax = t92;

    // 0x140ebfeed: sub rsi, rax
    rsi = t93;

    // 0x140ebfef0: imul rsi, rcx
    rsi = v5182;

    // 0x140ebfef4: mov rcx, r10
    rcx = v5063;

    // 0x140ebfef7: or rcx, r9
    rcx = t94;

    // 0x140ebfefa: or rcx, rdi
    rcx = t95;

    // 0x140ebff02: sete cl
    rcx = t96;

    // 0x140ebff05: and ecx, r11d
    rcx = t97;

    // 0x140ebff08: mov r10, rcx
    r10 = v5215;

    // 0x140ebff19: mov r8, r13
    r8 = v4865;

    // 0x140ebff1c: xor r8, rdi
    r8 = t98;

    // 0x140ebff1f: imul r8, rdi
    r8 = t99;

    // 0x140ebff23: mov rcx, r8
    rcx = v5246;

    // 0x140ebff26: mov r9, r8
    r9 = v5246;

    // 0x140ebff29: shr rcx, 0x3c
    rcx = t100;

    // 0x140ebff2d: shr r8, 0x20
    r8 = t101;

    // 0x140ebff31: shr r8, cl
    r8 = t102;

    // 0x140ebff34: xor r8, r9
    r8 = t103;

    // 0x140ebff37: imul r8, rdi
    r8 = t104;

    // 0x140ebff3b: xor r8, rdx
    r8 = t105;

    // 0x140ebff3e: add rsi, rax
    rsi = t106;

    // 0x140ebff41: sub r8, rsi
    r8 = t107;

    // 0x140ebff4e: add rax, r8
    rax = t108;

    // 0x140ebff51: imul rax, r10
    rax = t109;

    // 0x140ebff55: mov r10, rax
    r10 = v5319;

    // 0x140ebff62: mov r13, qword ptr [rbp - 0x98]
    r13 = v3504;

    // 0x140ebff69: mov rdx, r13
    rdx = v5327;

    // 0x140ebff73: mov rcx, rdx
    rcx = v5338;

    // 0x140ebff7a: mov rdi, rdx
    rdi = v5338;

    // 0x140ebff84: add r10, rsi
    r10 = t110;

    // 0x140ebff98: mov rsi, r13
    rsi = v5327;

    // 0x140ebffa2: mov rcx, rsi
    rcx = v5397;

    // 0x140ebffa9: mov rdx, rsi
    rdx = v5397;

    // 0x140ebffd4: mov r8, r13
    r8 = v5327;

    // 0x140ebffde: mov rcx, r8
    rcx = v5464;

    // 0x140ebffe5: mov rsi, r8
    rsi = v5464;

    // 0x140ec0003: mov r8, r13
    r8 = v5327;

    // 0x140ec000d: mov rcx, r8
    rcx = v5522;

    // 0x140ec0014: mov r9, r8
    r9 = v5522;

    // 0x140ec004b: mov r11, r12
    r11 = v4425;

    // 0x140ec0058: sub rax, r10
    rax = t111;

    // 0x140ec0062: imul rax, rdi
    rax = v5607;

    // 0x140ec006f: mov r8, rdi
    r8 = v5646;

    // 0x140ec007c: mov rdi, r13
    rdi = v5327;

    // 0x140ec0086: mov rcx, rdi
    rcx = v5661;

    // 0x140ec008d: mov r9, rdi
    r9 = v5661;

    // 0x140ec009a: mov rbx, r8
    rbx = v5690;

    // 0x140ec00ab: sub r9, r10
    r9 = t112;

    // 0x140ec00ae: sub r9, rax
    r9 = t113;

    // 0x140ec00bb: add r8, r9
    r8 = t114;

    // 0x140ec00c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3140;

    // 0x140ec00cc: xor rsi, rdx
    rsi = v5754;

    // 0x140ec00d3: mov rcx, rsi
    rcx = v5765;

    // 0x140ec00da: mov r9, rsi
    r9 = v5765;

    // 0x140ec00f3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2944;

    // 0x140ec00fd: lea rdx, [rax + r8]
    rdx = v5628;

    // 0x140ec0105: add rdx, r10
    rdx = t115;

    // 0x140ec0112: sub r11, rdx
    r11 = t116;

    // 0x140ec011c: imul r11, rcx
    r11 = v5850;

    // 0x140ec0120: sub r9, r10
    r9 = t117;

    // 0x140ec0123: sub r9, rax
    r9 = t118;

    // 0x140ec0126: sub r9, r8
    r9 = v5883;

    // 0x140ec0129: sub r9, r11
    r9 = t119;

    // 0x140ec0136: mov r14, r13
    r14 = v5327;

    // 0x140ec0140: mov rcx, r14
    rcx = v5918;

    // 0x140ec0147: mov rsi, r14
    rsi = v5918;

    // 0x140ec015b: add rdi, r9
    rdi = t120;

    // 0x140ec016f: mov rbx, r13
    rbx = v5327;

    // 0x140ec0179: mov rcx, rbx
    rcx = v5979;

    // 0x140ec0180: mov r14, rbx
    r14 = v5979;

    // 0x140ec0198: imul rdi, r15
    rdi = v5949;

    // 0x140ec01be: mov rbx, r13
    rbx = v5327;

    // 0x140ec01c8: mov rcx, rbx
    rcx = v6075;

    // 0x140ec01cf: mov r14, rbx
    r14 = v6075;

    // 0x140ec0202: mov rbx, r13
    rbx = v5327;

    // 0x140ec020c: mov rcx, rbx
    rcx = v6149;

    // 0x140ec0213: mov r14, rbx
    r14 = v6149;

    // 0x140ec0234: sete r10b
    r10 = t121;

    // 0x140ec024d: mov rcx, r13
    rcx = v6221;

    // 0x140ec0254: mov r14, r13
    r14 = v6221;

    // 0x140ec0268: sub r14, qword ptr [rbp - 0x58]
    r14 = t122;

    // 0x140ec026c: sub r14, rax
    r14 = t123;

    // 0x140ec026f: sub r14, r8
    r14 = v6276;

    // 0x140ec0272: sub r14, r11
    r14 = t124;

    // 0x140ec0275: sub r14, rdi
    r14 = t125;

    // 0x140ec0282: add rax, r14
    rax = t126;

    // 0x140ec0285: add rdx, qword ptr [rbp - 0xb8]
    rdx = t127;

    // 0x140ec028c: add rdx, r11
    rdx = t128;

    // 0x140ec028f: add rdx, rdi
    rdx = t129;

    // 0x140ec029c: add rsi, rdx
    rsi = t130;

    // 0x140ec02b0: mov rbx, rcx
    rbx = v6368;

    // 0x140ec02b3: add rsi, rax
    rsi = v6344;

    // 0x140ec02ba: mov rax, qword ptr [rbp - 0x18]
    rax = v5215;

    // 0x140ec02be: or rax, qword ptr [rbp - 0x10]
    rax = t131;

    // 0x140ec02d0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x140ec02d7: mov r10, qword ptr [rbp - 0x30]
    r10 = v3478;

    // 0x140ec02db: sub r10, rsi
    r10 = t132;

    // 0x140ec02de: mov rcx, rax
    rcx = v6402;

    // 0x140ec02e1: or rcx, qword ptr [rbp - 0x48]
    rcx = t133;

    // 0x140ec02ef: lea rdx, [r10 + rax]
    rdx = t134;

    // 0x140ec02f3: imul rdx, rcx
    rdx = t135;

    // 0x140ec02f7: mov r11, rcx
    r11 = v6443;

    // 0x140ec02fc: mov r8, rdi
    r8 = v6422;

    // 0x140ec0305: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4086;

    // 0x140ec030c: mov rdi, r12
    rdi = v6479;

    // 0x140ec0312: sub rax, rdx
    rax = t136;

    // 0x140ec0315: mov r9, rax
    r9 = v6490;

    // 0x140ec0318: sub r9, rsi
    r9 = t137;

    // 0x140ec031b: add rdi, r9
    rdi = v6500;

    // 0x140ec0321: mov r14, r8
    r14 = v6462;

    // 0x140ec032a: mov r8, r12
    r8 = v6479;

    // 0x140ec0330: add r8, r9
    r8 = v6500;

    // 0x140ec0333: add rax, r10
    rax = t138;

    // 0x140ec0336: add rdx, rsi
    rdx = t139;

    // 0x140ec0339: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5690;

    // 0x140ec033d: or rcx, qword ptr [rbp - 0x40]
    rcx = v5615;

    // 0x140ec0341: imul rdi, rcx
    rdi = v6508;

    // 0x140ec0345: mov r10, rcx
    r10 = v6570;

    // 0x140ec034c: sub r8, rdi
    r8 = t140;

    // 0x140ec034f: sub rax, rdi
    rax = t141;

    // 0x140ec0352: add rdx, rdi
    rdx = t142;

    // 0x140ec0355: mov r9, qword ptr [rbp - 0x28]
    r9 = v6019;

    // 0x140ec0359: mov rcx, r9
    rcx = v6618;

    // 0x140ec035c: mov r15, qword ptr [rbp - 0x20]
    r15 = v5858;

    // 0x140ec0367: imul r8, rcx
    r8 = v6594;

    // 0x140ec036b: sub rax, r8
    rax = t143;

    // 0x140ec036e: add rdx, r8
    rdx = t144;

    // 0x140ec037b: add rcx, rdx
    rcx = t145;

    // 0x140ec0389: add rcx, rax
    rcx = v6664;

    // 0x140ec039d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3491;

    // 0x140ec03a1: sub rsi, rax
    rsi = t146;

    // 0x140ec03ae: add rsi, rcx
    rsi = t147;

    // 0x140ec03b8: mov rdx, r11
    rdx = v6458;

    // 0x140ec03bb: imul rdx, rsi
    rdx = t148;

    // 0x140ec03bf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x140ec03c3: sub rdi, rdx
    rdi = t149;

    // 0x140ec03c6: sub rdi, rax
    rdi = t150;

    // 0x140ec03c9: add rdi, rcx
    rdi = t151;

    // 0x140ec03cc: mov rcx, r15
    rcx = v6622;

    // 0x140ec03cf: or rcx, r10
    rcx = v6778;

    // 0x140ec03d9: imul rdi, rcx
    rdi = v6770;

    // 0x140ec03dd: sub rsi, rdi
    rsi = t152;

    // 0x140ec03e0: sub rsi, rdx
    rsi = t153;

    // 0x140ec03e3: add rdx, rax
    rdx = t154;

    // 0x140ec03e6: add rdx, rdi
    rdx = t155;

    // 0x140ec03f3: add rax, rdx
    rax = t156;

    // 0x140ec03fa: add rax, rsi
    rax = v6843;

    // 0x140ec0401: mov rcx, r12
    rcx = v6479;

    // 0x140ec0404: mov r9, qword ptr [rbp - 0x88]
    r9 = v3595;

    // 0x140ec040b: or rcx, r9
    rcx = v6876;

    // 0x140ec040e: lea rax, [r12 + r9]
    rax = v6876;

    // 0x140ec0412: mov rsi, rax
    rsi = v6885;

    // 0x140ec0425: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3556;

    // 0x140ec042c: sub rcx, r10
    rcx = t157;

    // 0x140ec0444: lea r13, [rcx + r15]
    r13 = t158;

    // 0x140ec0448: imul r13, r11
    r13 = t159;

    // 0x140ec0456: mov rdi, r12
    rdi = v6479;

    // 0x140ec045c: and rsi, rcx
    rsi = t160;

    // 0x140ec045f: mov r8, r9
    r8 = v6876;

    // 0x140ec0462: shr r8, 0x22
    r8 = t161;

    // 0x140ec0466: mov rdx, r12
    rdx = v6479;

    // 0x140ec046f: or ebx, r8d
    rbx = t162;

    // 0x140ec0475: adc edx, r8d
    rdx = t163;

    // 0x140ec047e: sbb edx, ebx
    rdx = t164;

    // 0x140ec0480: shl rdx, 0x22
    rdx = t165;

    // 0x140ec0484: add rdx, rax
    rdx = v7033;

    // 0x140ec048a: or eax, r9d
    rax = t166;

    // 0x140ec048d: lea r14d, [r12 + r9]
    r14 = t167;

    // 0x140ec0491: mov rcx, r9
    rcx = v6876;

    // 0x140ec0494: mov edi, r14d
    rdi = t167;

    // 0x140ec049a: sub r15, r13
    r15 = t168;

    // 0x140ec049d: mov rax, r15
    rax = v7073;

    // 0x140ec04a0: sub rax, r10
    rax = t169;

    // 0x140ec04aa: add rdx, rax
    rdx = t170;

    // 0x140ec04ad: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7102;

    // 0x140ec04bc: and edi, esi
    rdi = t171;

    // 0x140ec04c1: mov r9, r12
    r9 = v6479;

    // 0x140ec04ce: mov rax, rcx
    rax = v7061;

    // 0x140ec04d1: shr rax, 0x1a
    rax = t172;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    r10 = t173;

    // 0x140ec04d9: or r9d, eax
    r9 = t174;

    // 0x140ec04e1: seta r8b
    r8 = t175;

    // 0x140ec04ea: seta bl
    rbx = t176;

    // 0x140ec04ed: add r10d, r8d
    r10 = t177;

    // 0x140ec04f0: mov edi, r10d
    rdi = t177;

    // 0x140ec04f3: and edi, esi
    rdi = t178;

    // 0x140ec04f5: sub r10d, r9d
    r10 = t179;

    // 0x140ec04f8: sub r10d, ebx
    r10 = t180;

    // 0x140ec04fb: and esi, r10d
    rsi = t181;

    // 0x140ec04fe: shl r10, 0x1a
    r10 = t182;

    // 0x140ec0502: or r14, r10
    r14 = v7257;

    // 0x140ec0505: shr rcx, 0x34
    rcx = t183;

    // 0x140ec0517: or r10d, ecx
    r10 = t184;

    // 0x140ec051f: seta cl
    rcx = t185;

    // 0x140ec0522: add eax, r8d
    rax = t186;

    // 0x140ec052d: sete r11b
    r11 = t187;

    // 0x140ec0531: and r11d, r8d
    r11 = t188;

    // 0x140ec0534: or r11d, ecx
    r11 = t189;

    // 0x140ec053b: seta al
    rax = t190;

    // 0x140ec0548: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4349;

    // 0x140ec054f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4511;

    // 0x140ec055a: add r9d, ebx
    r9 = t191;

    // 0x140ec055d: neg r9d
    r9 = t192;

    // 0x140ec0569: sete cl
    rcx = t193;

    // 0x140ec056c: and ecx, ebx
    rcx = t194;

    // 0x140ec056e: or ecx, eax
    rcx = t195;

    // 0x140ec0570: add ecx, r10d
    rcx = t196;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    r12 = t197;

    // 0x140ec057a: add r12d, r11d
    r12 = t198;

    // 0x140ec057d: sub r12d, ecx
    r12 = t199;

    // 0x140ec058a: and rax, r14
    rax = t200;

    // 0x140ec058d: add rax, qword ptr [rbp - 0xc0]
    rax = t201;

    // 0x140ec0594: shl r12, 0x34
    r12 = t202;

    // 0x140ec0598: add rax, r12
    rax = t203;

    // 0x140ec059b: add r15, qword ptr [rbp - 0x90]
    r15 = t204;

    // 0x140ec05a2: add r13, qword ptr [rbp - 0x68]
    r13 = t205;

    // 0x140ec05a6: sub rax, rdx
    rax = t206;

    // 0x140ec05a9: sub r15, rdx
    r15 = t207;

    // 0x140ec05ac: add r13, rdx
    r13 = t208;

    // 0x140ec05af: mov r8, qword ptr [rbp - 0x30]
    r8 = v6624;

    // 0x140ec05b3: imul rax, r8
    rax = v7532;

    // 0x140ec05b7: sub r15, rax
    r15 = t209;

    // 0x140ec05ba: add r13, rax
    r13 = t210;

    // 0x140ec05c7: add rax, r13
    rax = t211;

    // 0x140ec05ca: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6379;

    // 0x140ec05d5: add rax, r15
    rax = v7580;

    // 0x140ec05d8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2807;

    // 0x140ec05e7: or rdx, rsi
    rdx = v7588;

    // 0x140ec05ea: mov r15, rsi
    r15 = v7588;

    // 0x140ec05ed: mov r9, qword ptr [rbp - 0x180]
    r9 = v2840;

    // 0x140ec05f4: or rdx, r9
    rdx = v7631;

    // 0x140ec05f7: or rdx, qword ptr [rbp - 0x28]
    rdx = v6019;

    // 0x140ec05fb: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3121;

    // 0x140ec0602: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3826;

    // 0x140ec0609: sub rsi, rdi
    rsi = v7647;

    // 0x140ec0610: add rdx, rdi
    rdx = v7649;

    // 0x140ec0613: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3052;

    // 0x140ec061a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3569;

    // 0x140ec0621: sub rsi, rdi
    rsi = t212;

    // 0x140ec0624: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7675;

    // 0x140ec0629: mov r13, qword ptr [rbp - 0x120]
    r13 = v3869;

    // 0x140ec0630: sub r13, rdi
    r13 = t213;

    // 0x140ec0633: sub r13, rsi
    r13 = t214;

    // 0x140ec0636: imul r13, r8
    r13 = v7697;

    // 0x140ec063a: add r13, rsi
    r13 = t215;

    // 0x140ec063d: add rdi, r13
    rdi = t216;

    // 0x140ec0640: neg r13
    r13 = t217;

    // 0x140ec0647: add r13, rdi
    r13 = v7717;

    // 0x140ec064a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5136;

    // 0x140ec0651: or rsi, qword ptr [rbp - 0xe8]
    rsi = t218;

    // 0x140ec0658: mov r8, qword ptr [rbp - 0x148]
    r8 = v3582;

    // 0x140ec065f: mov r10, qword ptr [rbp - 0x140]
    r10 = v3649;

    // 0x140ec0666: sub r8, r10
    r8 = t219;

    // 0x140ec066b: mov dil, byte ptr [rbp - 4]
    rdi = t220;

    // 0x140ec0672: or rsi, qword ptr [rbp - 0xf0]
    rsi = t221;

    // 0x140ec0679: setne sil
    rsi = t222;

    // 0x140ec067d: or sil, dil
    rsi = t222;

    // 0x140ec0680: and sil, bl
    rsi = t223;

    // 0x140ec0683: movzx esi, sil
    rsi = t224;

    // 0x140ec0687: or rsi, r15
    rsi = v7802;

    // 0x140ec068a: mov r14, qword ptr [rbp - 0x20]
    r14 = v6787;

    // 0x140ec068e: or rsi, r14
    rsi = t225;

    // 0x140ec0691: imul rsi, r8
    rsi = t226;

    // 0x140ec0695: add rsi, r10
    rsi = t227;

    // 0x140ec0698: mov r11, qword ptr [rbp - 0x150]
    r11 = v3623;

    // 0x140ec06b0: mov r10, qword ptr [rbp - 0x158]
    r10 = v3610;

    // 0x140ec06de: mov r11, qword ptr [rbp - 0x78]
    r11 = v3704;

    // 0x140ec06e2: or r11, qword ptr [rbp - 0x178]
    r11 = v3392;

    // 0x140ec06e9: mov r12, qword ptr [rbp - 0x160]
    r12 = v2805;

    // 0x140ec06f0: mov r11, qword ptr [rbp - 0x60]
    r11 = v6381;

    // 0x140ec06f8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6687;

    // 0x140ec0701: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6855;

    // 0x140ec0722: setne al
    rax = t228;

    // 0x140ec0725: or al, r9b
    rax = t228;

    // 0x140ec0728: and al, cl
    rax = t228;

    // 0x140ec072d: or rax, r8
    rax = v7890;

    // 0x140ec0738: add rax, qword ptr [rbp - 0x130]
    rax = v3931;

    // 0x140ec075e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3636;

    // 0x140ec0765: mov rax, qword ptr [rbp - 0x98]
    rax = v3504;

    // 0x140ec076c: sub rcx, rax
    rcx = t229;

    // 0x140ec076f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6458;

    // 0x140ec0776: imul rsi, rcx
    rsi = t230;

    // 0x140ec077a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4221;

    // 0x140ec0784: sub rdx, rsi
    rdx = t231;

    // 0x140ec0787: imul rdx, r14
    rdx = v8097;

    // 0x140ec078b: add rax, rsi
    rax = t232;

    // 0x140ec078e: sub rcx, rsi
    rcx = t233;

    // 0x140ec0791: add rax, rdx
    rax = t234;

    // 0x140ec0794: sub rcx, rdx
    rcx = t235;

    // 0x140ec079b: add rcx, rax
    rcx = v8125;

    // 0x140ec07b7: add rax, qword ptr [rbp - 0x108]
    rax = t236;

    // 0x140ec07d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4843;

    // 0x140ec07d4: imul rax, rcx
    rax = t237;

    // 0x140ec07e2: imul rdx, rcx
    rdx = t238;

    // 0x140ec07f0: add rcx, rdx
    rcx = t239;

    // 0x140ec07f3: imul rcx, qword ptr [rbp - 0x18]
    rcx = t240;

    // 0x140ec07f8: sub rdx, rcx
    rdx = t241;

    // 0x140ec0805: add rsi, rdx
    rsi = t242;

    // 0x140ec0808: imul rsi, qword ptr [rbp - 0x40]
    rsi = v8231;

    // 0x140ec080d: sub rdx, rsi
    rdx = t243;

    // 0x140ec081a: add rdi, rdx
    rdi = t244;

    // 0x140ec0822: sub rdx, rdi
    rdx = v8243;

    // 0x140ec082f: add r8, rdx
    r8 = t245;

    // 0x140ec0832: imul r8, qword ptr [rbp - 0x30]
    r8 = v8275;

    // 0x140ec0837: sub rdx, r8
    rdx = t246;

    // 0x140ec0844: add r9, rdx
    r9 = t247;

    // 0x140ec084b: add rax, qword ptr [rbp - 0xa8]
    rax = t248;

    // 0x140ec0852: add rax, rcx
    rax = t249;

    // 0x140ec0855: add rax, rsi
    rax = t250;

    // 0x140ec0858: add rax, rdi
    rax = v8325;

    // 0x140ec085b: add rax, r8
    rax = t251;

    // 0x140ec085e: add rax, r9
    rax = v8341;

    // 0x140ec086b: add rcx, rax
    rcx = t252;

    // 0x140ec086e: add rcx, r11
    rcx = t253;

    // 0x140ec0878: pop rbp
    rbp = v2057;

    // 0x1403f108e: mov rsp, r12
    rsp = v7913;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7928;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7941;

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
    r9 = v7594;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7663;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7737;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7824;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8145;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8407;

    // 0x14014ff7b: mov rax, rcx
    rax = v8401;

    // 0x14014ff88: mov r10, rsi
    r10 = v8535;

    // 0x14014ff8b: imul r10, r8
    r10 = t254;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8543;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t255;

    // 0x14014ff96: mov rcx, r10
    rcx = v8543;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t256;

    // 0x14014ff9d: shr rbx, cl
    rbx = t257;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8457;

    // 0x14014ffa3: xor rbx, r10
    rbx = t258;

    // 0x14014ffa6: imul rbx, r8
    rbx = t259;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t260;

    // 0x14014ffad: shl rax, 0x30
    rax = t261;

    // 0x14014ffb1: or rax, r9
    rax = t262;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t263;

    // 0x14014ffc9: neg rcx
    rcx = t264;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t265;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t266;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t267;

    // 0x14014fff8: imul rdx, rbx
    rdx = t268;

    // 0x140150003: sub r9, rdx
    r9 = t269;

    // 0x140150006: mov rdx, rax
    rdx = v8599;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x1403913f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141af568f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141af569d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141af56b2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140ebf6c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ebf6e5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2ea3b6c2272a1e3f;

    // 0x140ebf6e8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ebf6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x19bc73567856e3;

    // 0x140ebf6fe: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2840;

    // 0x140ebf711: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2ea3b6c2272a1e40;

    // 0x140ebf717: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x140ebf72e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2850163f83b1fa0c;

    // 0x140ebf734: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2902;

    // 0x140ebf742: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2850163f83b1fa0b;

    // 0x140ebf754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x19bc73567856e4;

    // 0x140ebf75b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2944;

    // 0x140ebf77c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x140ebf797: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x140ebf7a5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2883;

    // 0x140ebf7af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xee;
    *(uint8_t*)0x7fff001fed86 = 0x74;
    *(uint8_t*)0x7fff001fed85 = 0xa3;
    *(uint8_t*)0x7fff001fed84 = 0x10;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0x26;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v3052;

    // 0x140ebf7c3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xe6;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x7;
    *(uint8_t*)0x7fff001fedb4 = 0xc1;
    *(uint8_t*)0x7fff001fedb3 = 0xda;
    *(uint8_t*)0x7fff001fedb2 = 0x5;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x140ebf7eb: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3121;

    // 0x140ebf860: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3140;

    // 0x140ebf893: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3225;

    // 0x140ebf8b1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3347;

    // 0x140ebf8cf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3392;

    // 0x140ebf902: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x140ebf90d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x41;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0xcd;
    *(uint8_t*)0x7fff001fed7a = 0x32;
    *(uint8_t*)0x7fff001fed79 = 0x95;
    *(uint64_t*)0x7fff001fed78 = v3465;

    // 0x140ebf918: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t354;
    *(uint8_t*)0x7fff001fee06 = t355;
    *(uint8_t*)0x7fff001fee05 = t356;
    *(uint8_t*)0x7fff001fee04 = t357;
    *(uint8_t*)0x7fff001fee03 = t358;
    *(uint8_t*)0x7fff001fee02 = t359;
    *(uint8_t*)0x7fff001fee01 = t360;
    *(uint64_t*)0x7fff001fee00 = v3478;

    // 0x140ebf920: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v3491;

    // 0x140ebf928: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3504;

    // 0x140ebf933: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t368;
    *(uint8_t*)0x7fff001fedc6 = t369;
    *(uint8_t*)0x7fff001fedc5 = t370;
    *(uint8_t*)0x7fff001fedc4 = t371;
    *(uint8_t*)0x7fff001fedc3 = t372;
    *(uint8_t*)0x7fff001fedc2 = t373;
    *(uint8_t*)0x7fff001fedc1 = t374;
    *(uint64_t*)0x7fff001fedc0 = v3517;

    // 0x140ebf93e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t375;
    *(uint8_t*)0x7fff001fedf6 = t376;
    *(uint8_t*)0x7fff001fedf5 = t377;
    *(uint8_t*)0x7fff001fedf4 = t378;
    *(uint8_t*)0x7fff001fedf3 = t379;
    *(uint8_t*)0x7fff001fedf2 = t380;
    *(uint8_t*)0x7fff001fedf1 = t381;
    *(uint64_t*)0x7fff001fedf0 = v3530;

    // 0x140ebf949: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x140ebf957: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v3556;

    // 0x140ebf965: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v3569;

    // 0x140ebf973: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v3582;

    // 0x140ebf981: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t403;
    *(uint8_t*)0x7fff001fedae = t404;
    *(uint8_t*)0x7fff001fedad = t405;
    *(uint8_t*)0x7fff001fedac = t406;
    *(uint8_t*)0x7fff001fedab = t407;
    *(uint8_t*)0x7fff001fedaa = t408;
    *(uint8_t*)0x7fff001feda9 = t409;
    *(uint64_t*)0x7fff001feda8 = v3595;

    // 0x140ebf996: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3610;

    // 0x140ebf9a4: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3623;

    // 0x140ebf9b2: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t410;
    *(uint8_t*)0x7fff001fecc6 = t411;
    *(uint8_t*)0x7fff001fecc5 = t412;
    *(uint8_t*)0x7fff001fecc4 = t413;
    *(uint8_t*)0x7fff001fecc3 = t414;
    *(uint8_t*)0x7fff001fecc2 = t415;
    *(uint8_t*)0x7fff001fecc1 = t416;
    *(uint64_t*)0x7fff001fecc0 = v3636;

    // 0x140ebf9c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xe1;
    *(uint8_t*)0x7fff001fecf6 = 0xce;
    *(uint8_t*)0x7fff001fecf5 = 0xcb;
    *(uint8_t*)0x7fff001fecf4 = 0x6;
    *(uint8_t*)0x7fff001fecf3 = 0x4f;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v3649;

    // 0x140ebf9d2: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001fec97 = 0xd0;
    *(uint8_t*)0x7fff001fec96 = 0x73;
    *(uint8_t*)0x7fff001fec95 = 0x93;
    *(uint8_t*)0x7fff001fec94 = 0x12;
    *(uint8_t*)0x7fff001fec93 = 0x1;
    *(uint8_t*)0x7fff001fec92 = 0x7;
    *(uint8_t*)0x7fff001fec91 = 0x51;
    *(uint64_t*)0x7fff001fec90 = v3367;

    // 0x140ebf9f0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3704;

    // 0x140ebfa57: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3826;

    // 0x140ebfa62: mov word ptr [rsi + r8], ax
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint16_t*)0x7fff001feca0 = 0x0;

    // 0x140ebfa88: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3869;

    // 0x140ebfaa6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x56;
    *(uint8_t*)0x7fff001fed0e = 0x62;
    *(uint8_t*)0x7fff001fed0d = 0x12;
    *(uint8_t*)0x7fff001fed0c = 0x32;
    *(uint8_t*)0x7fff001fed0b = 0x9c;
    *(uint8_t*)0x7fff001fed0a = 0x2a;
    *(uint8_t*)0x7fff001fed09 = 0x65;
    *(uint64_t*)0x7fff001fed08 = v3904;

    // 0x140ebfabc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3931;

    // 0x140ebfac7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3950;

    // 0x140ebfadc: movdqu xmmword ptr [rax + r8], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x140ebfb3f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4086;

    // 0x140ebfc2a: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x63;
    *(uint8_t*)0x7fff001fed36 = 0x43;
    *(uint8_t*)0x7fff001fed35 = 0x9b;
    *(uint8_t*)0x7fff001fed34 = 0x22;
    *(uint8_t*)0x7fff001fed33 = 0xa1;
    *(uint8_t*)0x7fff001fed32 = 0x63;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v4349;

    // 0x140ebfc4e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4221;

    // 0x140ebfcb4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4511;

    // 0x140ebfd6c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t417;
    *(uint8_t*)0x7fff001fed2e = t418;
    *(uint8_t*)0x7fff001fed2d = t419;
    *(uint8_t*)0x7fff001fed2c = t420;
    *(uint8_t*)0x7fff001fed2b = t421;
    *(uint8_t*)0x7fff001fed2a = t422;
    *(uint8_t*)0x7fff001fed29 = t423;
    *(uint64_t*)0x7fff001fed28 = v4728;

    // 0x140ebfdbf: cmp r8, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x140ebfdca: and ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140ebfdcf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v4843;

    // 0x140ebfe42: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t433;
    *(uint8_t*)0x7fff001fed46 = t434;
    *(uint8_t*)0x7fff001fed45 = t435;
    *(uint8_t*)0x7fff001fed44 = t436;
    *(uint8_t*)0x7fff001fed43 = t437;
    *(uint8_t*)0x7fff001fed42 = t438;
    *(uint8_t*)0x7fff001fed41 = t439;
    *(uint64_t*)0x7fff001fed40 = v4976;

    // 0x140ebfe88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t440;
    *(uint8_t*)0x7fff001fed4e = t441;
    *(uint8_t*)0x7fff001fed4d = t442;
    *(uint8_t*)0x7fff001fed4c = t443;
    *(uint8_t*)0x7fff001fed4b = t444;
    *(uint8_t*)0x7fff001fed4a = t445;
    *(uint8_t*)0x7fff001fed49 = t446;
    *(uint64_t*)0x7fff001fed48 = v5056;

    // 0x140ebfece: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t447;
    *(uint8_t*)0x7fff001fed56 = t448;
    *(uint8_t*)0x7fff001fed55 = t449;
    *(uint8_t*)0x7fff001fed54 = t450;
    *(uint8_t*)0x7fff001fed53 = t451;
    *(uint8_t*)0x7fff001fed52 = t452;
    *(uint8_t*)0x7fff001fed51 = t453;
    *(uint64_t*)0x7fff001fed50 = v5136;

    // 0x140ebfedf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5162;

    // 0x140ebff05: and ecx, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x140ebff0b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v5215;

    // 0x140ec005e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5615;

    // 0x140ec009d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5690;

    // 0x140ec0101: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v5367;

    // 0x140ec0118: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5858;

    // 0x140ec0194: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6019;

    // 0x140ec01a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a57c3a2a6fe0f20;

    // 0x140ec01b0: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ec01ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x453dc978e0f53f01;

    // 0x140ec01f4: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ec0231: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9152960991535983;

    // 0x140ec0238: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ec02b6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v6381;

    // 0x140ec02c2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t476;
    *(uint8_t*)0x7fff001fee1e = t477;
    *(uint8_t*)0x7fff001fee1d = t478;
    *(uint8_t*)0x7fff001fee1c = t479;
    *(uint8_t*)0x7fff001fee1b = t480;
    *(uint8_t*)0x7fff001fee1a = t481;
    *(uint8_t*)0x7fff001fee19 = t482;
    *(uint64_t*)0x7fff001fee18 = v6402;

    // 0x140ec0348: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6570;

    // 0x140ec0363: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6624;

    // 0x140ec037e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6379;

    // 0x140ec038c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t483;
    *(uint8_t*)0x7fff001fedde = t484;
    *(uint8_t*)0x7fff001feddd = t485;
    *(uint8_t*)0x7fff001feddc = t486;
    *(uint8_t*)0x7fff001feddb = t487;
    *(uint8_t*)0x7fff001fedda = t488;
    *(uint8_t*)0x7fff001fedd9 = t489;
    *(uint64_t*)0x7fff001fedd8 = v6687;

    // 0x140ec03b1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t490;
    *(uint8_t*)0x7fff001fed66 = t491;
    *(uint8_t*)0x7fff001fed65 = t492;
    *(uint8_t*)0x7fff001fed64 = t493;
    *(uint8_t*)0x7fff001fed63 = t494;
    *(uint8_t*)0x7fff001fed62 = t495;
    *(uint8_t*)0x7fff001fed61 = t496;
    *(uint64_t*)0x7fff001fed60 = v6458;

    // 0x140ec03d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6787;

    // 0x140ec03fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t497;
    *(uint8_t*)0x7fff001fedc6 = t498;
    *(uint8_t*)0x7fff001fedc5 = t499;
    *(uint8_t*)0x7fff001fedc4 = t500;
    *(uint8_t*)0x7fff001fedc3 = t501;
    *(uint8_t*)0x7fff001fedc2 = t502;
    *(uint8_t*)0x7fff001fedc1 = t503;
    *(uint64_t*)0x7fff001fedc0 = v6855;

    // 0x140ec042f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t504;
    *(uint8_t*)0x7fff001feda6 = t505;
    *(uint8_t*)0x7fff001feda5 = t506;
    *(uint8_t*)0x7fff001feda4 = t507;
    *(uint8_t*)0x7fff001feda3 = t508;
    *(uint8_t*)0x7fff001feda2 = t509;
    *(uint8_t*)0x7fff001feda1 = t510;
    *(uint64_t*)0x7fff001feda0 = v6908;

    // 0x140ec0436: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xfe;
    *(uint8_t*)0x7fff001fedce = 0xf4;
    *(uint8_t*)0x7fff001fedcd = 0x7d;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x11;
    *(uint8_t*)0x7fff001fedca = 0x1c;
    *(uint8_t*)0x7fff001fedc9 = 0xaf;
    *(uint64_t*)0x7fff001fedc8 = v6899;

    // 0x140ec046f: or ebx, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x140ec0472: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6957;

    // 0x140ec0475: adc edx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x140ec047b: cmp rsi, rax
    *(bytes<0>*)<sym> = v6957;

    // 0x140ec047e: sbb edx, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x140ec048a: or eax, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x140ec048d: lea r14d, [r12 + r9]
    *(bytes<0>*)<sym> = t514;

    // 0x140ec04a3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t515;
    *(uint8_t*)0x7fff001fed76 = t516;
    *(uint8_t*)0x7fff001fed75 = t517;
    *(uint8_t*)0x7fff001fed74 = t518;
    *(uint8_t*)0x7fff001fed73 = t519;
    *(uint8_t*)0x7fff001fed72 = t520;
    *(uint8_t*)0x7fff001fed71 = t521;
    *(uint64_t*)0x7fff001fed70 = v7083;

    // 0x140ec04bc: and edi, esi
    *(bytes<0>*)<sym> = t522;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t523;

    // 0x140ec04d9: or r9d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x140ec04df: cmp ebx, edi
    *(bytes<0>*)<sym> = t524;

    // 0x140ec04e7: cmp r14d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x140ec04ed: add r10d, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x140ec04f3: and edi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x140ec04f5: sub r10d, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x140ec04f8: sub r10d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x140ec04fb: and esi, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x140ec0509: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t530;
    *(uint8_t*)0x7fff001fedae = t531;
    *(uint8_t*)0x7fff001fedad = t532;
    *(uint8_t*)0x7fff001fedac = t533;
    *(uint8_t*)0x7fff001fedab = t534;
    *(uint8_t*)0x7fff001fedaa = t535;
    *(uint8_t*)0x7fff001feda9 = t536;
    *(uint64_t*)0x7fff001feda8 = v7271;

    // 0x140ec0517: or r10d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x140ec051c: cmp r11d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x140ec0522: add eax, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x140ec0528: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x140ec0531: and r11d, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x140ec0534: or r11d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x140ec0539: cmp esi, edi
    *(bytes<0>*)<sym> = t543;

    // 0x140ec0556: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7385;

    // 0x140ec055a: add r9d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x140ec055d: neg r9d
    *(bytes<0>*)<sym> = t545;

    // 0x140ec0562: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t546;

    // 0x140ec056c: and ecx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x140ec056e: or ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x140ec0570: add ecx, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t537;

    // 0x140ec057a: add r12d, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x140ec057d: sub r12d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x140ec0683: movzx esi, sil
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x140ec06f4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v7915;

    // 0x140ec06fc: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v7928;

    // 0x140ec0705: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v7941;

    // 0x140ec070a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v7594;

    // 0x140ec0712: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7663;

    // 0x140ec071a: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t582;
    *(uint8_t*)0x7fff001fef3e = t583;
    *(uint8_t*)0x7fff001fef3d = t584;
    *(uint8_t*)0x7fff001fef3c = t585;
    *(uint8_t*)0x7fff001fef3b = t586;
    *(uint8_t*)0x7fff001fef3a = t587;
    *(uint8_t*)0x7fff001fef39 = t588;
    *(uint64_t*)0x7fff001fef38 = v7737;

    // 0x140ec0746: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t589;
    *(uint8_t*)0x7fff001fef46 = t590;
    *(uint8_t*)0x7fff001fef45 = t591;
    *(uint8_t*)0x7fff001fef44 = t592;
    *(uint8_t*)0x7fff001fef43 = t593;
    *(uint8_t*)0x7fff001fef42 = t594;
    *(uint8_t*)0x7fff001fef41 = t595;
    *(uint64_t*)0x7fff001fef40 = v7824;

    // 0x140ec074e: mov qword ptr [r12 + 0x168], r10
    *(uint64_t*)0x7fff001fefa8 = v8028;

    // 0x140ec0756: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8020;

    // 0x140ec079e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v8145;

    // 0x140ec07be: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v8174;

    // 0x1403f1091: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1096;

    // 0x1403f109e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1403f10a2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t610;
    *(uint8_t*)0x7fff001feff6 = t611;
    *(uint8_t*)0x7fff001feff5 = t612;
    *(uint8_t*)0x7fff001feff4 = t613;
    *(uint8_t*)0x7fff001feff3 = t614;
    *(uint8_t*)0x7fff001feff2 = t615;
    *(uint8_t*)0x7fff001feff1 = t616;
    *(uint64_t*)0x7fff001feff0 = v8413;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t617;
    *(uint8_t*)0x7fff001fefee = t618;
    *(uint8_t*)0x7fff001fefed = t619;
    *(uint8_t*)0x7fff001fefec = t620;
    *(uint8_t*)0x7fff001fefeb = t621;
    *(uint8_t*)0x7fff001fefea = t622;
    *(uint8_t*)0x7fff001fefe9 = t623;
    *(uint64_t*)0x7fff001fefe8 = v8421;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t624;
    *(uint8_t*)0x7fff001fefe6 = t625;
    *(uint8_t*)0x7fff001fefe5 = t626;
    *(uint8_t*)0x7fff001fefe4 = t627;
    *(uint8_t*)0x7fff001fefe3 = t628;
    *(uint8_t*)0x7fff001fefe2 = t629;
    *(uint8_t*)0x7fff001fefe1 = t630;
    *(uint64_t*)0x7fff001fefe0 = v8453;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v8451;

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
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;
```
