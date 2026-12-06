# Devirtualized pseudocode — chain driver_14042d640

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d640` |
| seed | `0xc97ae30b48238a3e` |
| insns_emulated | `3775` |
| expected_insns | `1078` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6580 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1338 |
| constant-only writes after fold  | 1338 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff028
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a60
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
  t119 = (v5947 + v5899)
  t120 = concat(extract<63:8>(v5367), 0x0)
  t121 = (v6261 - v5367)
  t122 = (v6268 - v5628)
  t123 = (v6308 + v6300)
  t124 = (v5840 + v3465)
  t125 = (v6342 + v6334)
  t126 = (v6400 | v5162)
  t127 = (v6431 - v6424)
  t128 = (v6441 | v4843)
  t129 = (v6433 + v6450)
  t130 = (v6452 * v6443)
  t131 = (v6450 - v6454)
  t132 = (v6498 - v6424)
  t133 = (v6490 + v6433)
  t134 = (v6454 + v6424)
  t135 = (v6544 - v6577)
  t136 = (v6552 - v6577)
  t137 = (v6560 + v6577)
  t138 = (v6662 + v6654)
  t139 = (v6715 - v6708)
  t140 = (v6717 + v6725)
  t141 = (v6746 * v6727)
  t142 = (v6752 - v6748)
  t143 = (v6754 - v6708)
  t144 = (v6762 + v6725)
  t145 = (v6727 - v6805)
  t146 = (v6809 - v6748)
  t147 = (v6748 + v6708)
  t148 = (v6825 + v6805)
  t149 = (v6841 + v6833)
  t150 = (v6906 - v6899)
  t151 = (v6908 + v6938)
  t152 = (v6940 * v6458)
  t153 = (v6887 & v6946)
  t154 = (v6964 >> 0x22)
  t155 = zext<?>(v6984)
  t156 = zext<?>(v7000)
  t157 = zext<?>(v7024)
  t158 = (v7025 << 0x22)
  t159 = zext<?>(v7050)
  t160 = zext<?>(v7058)
  t161 = (v6938 - v6942)
  t162 = (v7081 - v6899)
  t163 = (v7040 + v7083)
  t164 = zext<?>(v7125)
  t165 = (v7158 >> 0x1a)
  t166 = zext<?>(v7167)
  t167 = zext<?>(v7170)
  t168 = concat(0x0, (((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v7204) & ~(v7208)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7212)
  t171 = zext<?>(v7223)
  t172 = zext<?>(v7231)
  t173 = zext<?>(v7240)
  t174 = zext<?>(v7249)
  t175 = (v7241 << 0x1a)
  t176 = (v7061 >> 0x34)
  t177 = zext<?>(v7298)
  t178 = concat(0x0, (((~(v7315) & ~(v7319)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7323)
  t180 = concat(0x0, ((v7344 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7348)
  t182 = zext<?>(v7356)
  t183 = concat(0x0, (((~(v7373) & ~(v7377)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v7398)
  t185 = zext<?>(v7407)
  t186 = concat(0x0, ((v7428 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7432)
  t188 = zext<?>(v7440)
  t189 = zext<?>(v7448)
  t190 = zext<?>(v7457)
  t191 = zext<?>(v7466)
  t192 = zext<?>(v7475)
  t193 = (v7484 & v7264)
  t194 = (v7486 + v7083)
  t195 = (v7476 << 0x34)
  t196 = (v7493 + v7501)
  t197 = (v7073 + v6908)
  t198 = (v6942 + v6899)
  t199 = (v7508 - v7110)
  t200 = (v7516 - v7110)
  t201 = (v7524 + v7110)
  t202 = (v7578 + v7570)
  t203 = (v7671 - v7673)
  t204 = (v7687 - v7673)
  t205 = (v7689 - v7683)
  t206 = (v7673 + v7709)
  t207 = -(v7709)
  t208 = (v7745 | v5056)
  t209 = (v7754 - v7756)
  t210 = concat(extract<63:8>(v7717), 0x0)
  t211 = (v7747 | v4976)
  t212 = concat(extract<63:8>(v7777), ((v7782 == 0) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v7777), (((v7782 == 0) ? 0x1 : 0x0) & 0x18))
  t214 = zext<?>(v7801)
  t215 = (v7804 | v7811)
  t216 = (v7813 * v7758)
  t217 = (v7820 + v7756)
  t218 = concat(extract<63:8>(v7594), 0x0)
  t219 = concat(extract<63:8>(v7594), 0x1)
  t220 = (v8069 - v8071)
  t221 = (v8081 * v8073)
  t222 = (v8089 - v8083)
  t223 = (v8071 + v8083)
  t224 = (v8073 - v8083)
  t225 = (v8109 + v8105)
  t226 = (v8117 - v8105)
  t227 = (v8166 + v4728)
  t228 = (v8193 * v8195)
  t229 = (v8201 * v8195)
  t230 = (v8207 + v8203)
  t231 = (v8209 * v6402)
  t232 = (v8203 - v8217)
  t233 = (v8229 + v8221)
  t234 = (v8221 - v8239)
  t235 = (v8251 + v8243)
  t236 = (v8273 + v8265)
  t237 = (v8295 + v8287)
  t238 = (v8197 + v3543)
  t239 = (v8309 + v8217)
  t240 = (v8317 + v8239)
  t241 = (v8357 + v8349)
  t242 = (v8359 + v7915)
  t243 = (v8541 * v8539)
  t244 = (v8547 >> 0x20)
  t245 = (v8556 >> 0x3c)
  t246 = (v8549 >> (zext<64>(extract<7:0>(v8558)) & 0x3f))
  t247 = (v8565 ^ v8543)
  t248 = (v8574 * v8539)
  t249 = (v8581 ^ v8535)
  t250 = (v8537 << 0x30)
  t251 = (v8592 | v8431)
  t252 = (v8606 * v8585)
  t253 = -(v8608)
  t254 = (v8624 * v8585)
  t255 = (v8630 ^ v8535)
  t256 = (v8632 ^ v8626)
  t257 = (v8646 * v8585)
  t258 = (v8652 - v8648)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v3478)
  t344 = extract<55:48>(v3478)
  t345 = extract<47:40>(v3478)
  t346 = extract<39:32>(v3478)
  t347 = extract<31:24>(v3478)
  t348 = extract<23:16>(v3478)
  t349 = extract<15:8>(v3478)
  t350 = extract<63:56>(v3491)
  t351 = extract<55:48>(v3491)
  t352 = extract<47:40>(v3491)
  t353 = extract<39:32>(v3491)
  t354 = extract<31:24>(v3491)
  t355 = extract<23:16>(v3491)
  t356 = extract<15:8>(v3491)
  t357 = extract<63:56>(v3517)
  t358 = extract<55:48>(v3517)
  t359 = extract<47:40>(v3517)
  t360 = extract<39:32>(v3517)
  t361 = extract<31:24>(v3517)
  t362 = extract<23:16>(v3517)
  t363 = extract<15:8>(v3517)
  t364 = extract<63:56>(v3530)
  t365 = extract<55:48>(v3530)
  t366 = extract<47:40>(v3530)
  t367 = extract<39:32>(v3530)
  t368 = extract<31:24>(v3530)
  t369 = extract<23:16>(v3530)
  t370 = extract<15:8>(v3530)
  t371 = extract<63:56>(v3556)
  t372 = extract<55:48>(v3556)
  t373 = extract<47:40>(v3556)
  t374 = extract<39:32>(v3556)
  t375 = extract<31:24>(v3556)
  t376 = extract<23:16>(v3556)
  t377 = extract<15:8>(v3556)
  t378 = extract<63:56>(v3569)
  t379 = extract<55:48>(v3569)
  t380 = extract<47:40>(v3569)
  t381 = extract<39:32>(v3569)
  t382 = extract<31:24>(v3569)
  t383 = extract<23:16>(v3569)
  t384 = extract<15:8>(v3569)
  t385 = extract<63:56>(v3582)
  t386 = extract<55:48>(v3582)
  t387 = extract<47:40>(v3582)
  t388 = extract<39:32>(v3582)
  t389 = extract<31:24>(v3582)
  t390 = extract<23:16>(v3582)
  t391 = extract<15:8>(v3582)
  t392 = extract<63:56>(v3595)
  t393 = extract<55:48>(v3595)
  t394 = extract<47:40>(v3595)
  t395 = extract<39:32>(v3595)
  t396 = extract<31:24>(v3595)
  t397 = extract<23:16>(v3595)
  t398 = extract<15:8>(v3595)
  t399 = extract<63:56>(v3636)
  t400 = extract<55:48>(v3636)
  t401 = extract<47:40>(v3636)
  t402 = extract<39:32>(v3636)
  t403 = extract<31:24>(v3636)
  t404 = extract<23:16>(v3636)
  t405 = extract<15:8>(v3636)
  t406 = extract<63:56>(v4728)
  t407 = extract<55:48>(v4728)
  t408 = extract<47:40>(v4728)
  t409 = extract<39:32>(v4728)
  t410 = extract<31:24>(v4728)
  t411 = extract<23:16>(v4728)
  t412 = extract<15:8>(v4728)
  t413 = (v4821 - v4828)
  t414 = (extract<31:0>(v4840) & extract<31:0>(v4770))
  t415 = extract<63:56>(v4843)
  t416 = extract<55:48>(v4843)
  t417 = extract<47:40>(v4843)
  t418 = extract<39:32>(v4843)
  t419 = extract<31:24>(v4842)
  t420 = extract<23:16>(v4842)
  t421 = extract<15:8>(v4842)
  t422 = extract<63:56>(v4976)
  t423 = extract<55:48>(v4976)
  t424 = extract<47:40>(v4976)
  t425 = extract<39:32>(v4976)
  t426 = extract<31:24>(v4976)
  t427 = extract<23:16>(v4976)
  t428 = extract<15:8>(v4976)
  t429 = extract<63:56>(v5056)
  t430 = extract<55:48>(v5056)
  t431 = extract<47:40>(v5056)
  t432 = extract<39:32>(v5056)
  t433 = extract<31:24>(v5056)
  t434 = extract<23:16>(v5056)
  t435 = extract<15:8>(v5056)
  t436 = extract<63:56>(v5136)
  t437 = extract<55:48>(v5136)
  t438 = extract<47:40>(v5136)
  t439 = extract<39:32>(v5136)
  t440 = extract<31:24>(v5136)
  t441 = extract<23:16>(v5136)
  t442 = extract<15:8>(v5136)
  t443 = (extract<31:0>(v5212) & 0x1)
  t444 = extract<63:56>(v5215)
  t445 = extract<55:48>(v5215)
  t446 = extract<47:40>(v5215)
  t447 = extract<39:32>(v5215)
  t448 = extract<31:24>(v5214)
  t449 = extract<23:16>(v5214)
  t450 = extract<15:8>(v5214)
  t451 = extract<63:56>(v5367)
  t452 = extract<55:48>(v5367)
  t453 = extract<47:40>(v5367)
  t454 = extract<39:32>(v5367)
  t455 = extract<31:24>(v5367)
  t456 = extract<23:16>(v5367)
  t457 = extract<15:8>(v5367)
  t458 = extract<63:56>(v6381)
  t459 = extract<55:48>(v6381)
  t460 = extract<47:40>(v6381)
  t461 = extract<39:32>(v6381)
  t462 = extract<31:24>(v6381)
  t463 = extract<23:16>(v6381)
  t464 = extract<15:8>(v6381)
  t465 = extract<63:56>(v6402)
  t466 = extract<55:48>(v6402)
  t467 = extract<47:40>(v6402)
  t468 = extract<39:32>(v6402)
  t469 = extract<31:24>(v6402)
  t470 = extract<23:16>(v6402)
  t471 = extract<15:8>(v6402)
  t472 = extract<63:56>(v6687)
  t473 = extract<55:48>(v6687)
  t474 = extract<47:40>(v6687)
  t475 = extract<39:32>(v6687)
  t476 = extract<31:24>(v6687)
  t477 = extract<23:16>(v6687)
  t478 = extract<15:8>(v6687)
  t479 = extract<63:56>(v6458)
  t480 = extract<55:48>(v6458)
  t481 = extract<47:40>(v6458)
  t482 = extract<39:32>(v6458)
  t483 = extract<31:24>(v6458)
  t484 = extract<23:16>(v6458)
  t485 = extract<15:8>(v6458)
  t486 = extract<63:56>(v6855)
  t487 = extract<55:48>(v6855)
  t488 = extract<47:40>(v6855)
  t489 = extract<39:32>(v6855)
  t490 = extract<31:24>(v6855)
  t491 = extract<23:16>(v6855)
  t492 = extract<15:8>(v6855)
  t493 = extract<63:56>(v6908)
  t494 = extract<55:48>(v6908)
  t495 = extract<47:40>(v6908)
  t496 = extract<39:32>(v6908)
  t497 = extract<31:24>(v6908)
  t498 = extract<23:16>(v6908)
  t499 = extract<15:8>(v6908)
  t500 = extract<31:0>(v6966)
  t501 = (extract<31:0>(v6966) + zext<?>(v6994))
  t502 = (v7000 - (v6984 + zext<?>(v7018)))
  t503 = extract<31:0>(v6876)
  t504 = extract<63:56>(v7083)
  t505 = extract<55:48>(v7083)
  t506 = extract<47:40>(v7083)
  t507 = extract<39:32>(v7083)
  t508 = extract<31:24>(v7083)
  t509 = extract<23:16>(v7083)
  t510 = extract<15:8>(v7083)
  t511 = (v7058 & 0x3ffffff)
  t512 = extract<31:0>(v7160)
  t513 = -(v7125)
  t514 = (v7167 + extract<31:0>(v7193))
  t515 = (v7212 & 0x3ffffff)
  t516 = (v7212 - v7170)
  t517 = (v7231 - extract<31:0>(v7210))
  t518 = (0x3ffffff & v7240)
  t519 = extract<63:56>(v7271)
  t520 = extract<55:48>(v7271)
  t521 = extract<47:40>(v7271)
  t522 = extract<39:32>(v7271)
  t523 = extract<31:24>(v7271)
  t524 = extract<23:16>(v7271)
  t525 = extract<15:8>(v7271)
  t526 = extract<31:0>(v7271)
  t527 = -(v7223)
  t528 = (extract<31:0>(v7160) + extract<31:0>(v7193))
  t529 = (v7323 & 0x3ffffff)
  t530 = (extract<31:0>(v7346) & extract<31:0>(v7193))
  t531 = (v7348 | extract<31:0>(v7321))
  t532 = (v7249 - v7223)
  t533 = (v7170 + extract<31:0>(v7210))
  t534 = -(v7398)
  t535 = (v7407 & 0x3ffffff)
  t536 = (extract<31:0>(v7430) & extract<31:0>(v7210))
  t537 = (v7432 | extract<31:0>(v7379))
  t538 = (v7440 + v7298)
  t539 = (v7457 + v7356)
  t540 = (v7466 - v7448)
  t541 = (((v7782 == 0) ? 0x1 : 0x0) & 0x18)
  t542 = zext<?>(v7800)
  t543 = extract<63:56>(v7915)
  t544 = extract<55:48>(v7915)
  t545 = extract<47:40>(v7915)
  t546 = extract<39:32>(v7915)
  t547 = extract<31:24>(v7915)
  t548 = extract<23:16>(v7915)
  t549 = extract<15:8>(v7915)
  t550 = extract<63:56>(v7928)
  t551 = extract<55:48>(v7928)
  t552 = extract<47:40>(v7928)
  t553 = extract<39:32>(v7928)
  t554 = extract<31:24>(v7928)
  t555 = extract<23:16>(v7928)
  t556 = extract<15:8>(v7928)
  t557 = extract<63:56>(v7941)
  t558 = extract<55:48>(v7941)
  t559 = extract<47:40>(v7941)
  t560 = extract<39:32>(v7941)
  t561 = extract<31:24>(v7941)
  t562 = extract<23:16>(v7941)
  t563 = extract<15:8>(v7941)
  t564 = extract<63:56>(v7594)
  t565 = extract<55:48>(v7594)
  t566 = extract<47:40>(v7594)
  t567 = extract<39:32>(v7594)
  t568 = extract<31:24>(v7594)
  t569 = extract<23:16>(v7594)
  t570 = extract<15:8>(v7594)
  t571 = extract<63:56>(v7737)
  t572 = extract<55:48>(v7737)
  t573 = extract<47:40>(v7737)
  t574 = extract<39:32>(v7737)
  t575 = extract<31:24>(v7737)
  t576 = extract<23:16>(v7737)
  t577 = extract<15:8>(v7737)
  t578 = extract<63:56>(v7824)
  t579 = extract<55:48>(v7824)
  t580 = extract<47:40>(v7824)
  t581 = extract<39:32>(v7824)
  t582 = extract<31:24>(v7824)
  t583 = extract<23:16>(v7824)
  t584 = extract<15:8>(v7824)
  t585 = extract<63:56>(v8145)
  t586 = extract<55:48>(v8145)
  t587 = extract<47:40>(v8145)
  t588 = extract<39:32>(v8145)
  t589 = extract<31:24>(v8145)
  t590 = extract<23:16>(v8145)
  t591 = extract<15:8>(v8145)
  t592 = extract<63:56>(v8174)
  t593 = extract<55:48>(v8174)
  t594 = extract<47:40>(v8174)
  t595 = extract<39:32>(v8174)
  t596 = extract<31:24>(v8174)
  t597 = extract<23:16>(v8174)
  t598 = extract<15:8>(v8174)
  t599 = extract<63:56>(v8413)
  t600 = extract<55:48>(v8413)
  t601 = extract<47:40>(v8413)
  t602 = extract<39:32>(v8413)
  t603 = extract<31:24>(v8413)
  t604 = extract<23:16>(v8413)
  t605 = extract<15:8>(v8413)
  t606 = extract<63:56>(v8421)
  t607 = extract<55:48>(v8421)
  t608 = extract<47:40>(v8421)
  t609 = extract<39:32>(v8421)
  t610 = extract<31:24>(v8421)
  t611 = extract<23:16>(v8421)
  t612 = extract<15:8>(v8421)
  t613 = extract<63:56>(v8453)
  t614 = extract<55:48>(v8453)
  t615 = extract<47:40>(v8453)
  t616 = extract<39:32>(v8453)
  t617 = extract<31:24>(v8453)
  t618 = extract<23:16>(v8453)
  t619 = extract<15:8>(v8453)
  t620 = extract<63:56>(v8451)
  t621 = extract<55:48>(v8451)
  t622 = extract<47:40>(v8451)
  t623 = extract<39:32>(v8451)
  t624 = extract<31:24>(v8451)
  t625 = extract<23:16>(v8451)
  t626 = extract<15:8>(v8451)
  t627 = extract<7:0>(v8599)
  t628 = (0x2 * extract<7:0>(v8599))
  t629 = (0x3 * extract<7:0>(v8599))
  t630 = (0x4 * extract<7:0>(v8599))
  t631 = (0x5 * extract<7:0>(v8599))
  t632 = (0x6 * extract<7:0>(v8599))
  t633 = (0x7 * extract<7:0>(v8599))
  t634 = (0x8 * extract<7:0>(v8599))
  t635 = (0x9 * extract<7:0>(v8599))
  t636 = (0xa * extract<7:0>(v8599))
  t637 = (0xb * extract<7:0>(v8599))
  t638 = (0xc * extract<7:0>(v8599))
  t639 = (0xd * extract<7:0>(v8599))
  t640 = (0xe * extract<7:0>(v8599))
  t641 = (0xf * extract<7:0>(v8599))
  t642 = (0x10 * extract<7:0>(v8599))
  t643 = (0x11 * extract<7:0>(v8599))
  t644 = (0x12 * extract<7:0>(v8599))
  t645 = (0x13 * extract<7:0>(v8599))
  t646 = (0x14 * extract<7:0>(v8599))
  t647 = (0x15 * extract<7:0>(v8599))
  t648 = (0x16 * extract<7:0>(v8599))
  t649 = (0x17 * extract<7:0>(v8599))
  t650 = (0x18 * extract<7:0>(v8599))
  t651 = (0x19 * extract<7:0>(v8599))
  t652 = (0x1a * extract<7:0>(v8599))
  t653 = (0x1b * extract<7:0>(v8599))
  t654 = (0x1c * extract<7:0>(v8599))
  t655 = (0x1d * extract<7:0>(v8599))
  t656 = (0x1e * extract<7:0>(v8599))
  t657 = (0x1f * extract<7:0>(v8599))
  t658 = (0x20 * extract<7:0>(v8599))
  t659 = (0x21 * extract<7:0>(v8599))
  t660 = (0x22 * extract<7:0>(v8599))
  t661 = (0x23 * extract<7:0>(v8599))
  t662 = (0x24 * extract<7:0>(v8599))
  t663 = (0x25 * extract<7:0>(v8599))
  t664 = (0x26 * extract<7:0>(v8599))
  t665 = (0x27 * extract<7:0>(v8599))
  t666 = (0x28 * extract<7:0>(v8599))
  t667 = (0x29 * extract<7:0>(v8599))
  t668 = (0x2a * extract<7:0>(v8599))
  t669 = (0x2b * extract<7:0>(v8599))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420bbbd9: mov rax, qword ptr [r12]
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

    // 0x140ebfa7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2883;

    // 0x140ebfa8f: mov rax, rdx
    rax = v3869;

    // 0x140ebfaef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3543;

    // 0x140ebfaf6: mov rcx, rsi
    rcx = v4003;

    // 0x140ebfb1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2902;

    // 0x140ebfb20: imul rdx, r14
    rdx = v4025;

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

    // 0x140ebfc27: add r9, rdx
    r9 = v4337;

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

    // 0x140ebfcb1: add r8, rax
    r8 = v4457;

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

    // 0x140ec0120: sub r9, r10
    r9 = t117;

    // 0x140ec0123: sub r9, rax
    r9 = t118;

    // 0x140ec0126: sub r9, r8
    r9 = v5883;

    // 0x140ec0129: sub r9, r11
    r9 = v5891;

    // 0x140ec0136: mov r14, r13
    r14 = v5327;

    // 0x140ec0140: mov rcx, r14
    rcx = v5918;

    // 0x140ec0147: mov rsi, r14
    rsi = v5918;

    // 0x140ec015b: add rdi, r9
    rdi = t119;

    // 0x140ec016f: mov rbx, r13
    rbx = v5327;

    // 0x140ec0179: mov rcx, rbx
    rcx = v5979;

    // 0x140ec0180: mov r14, rbx
    r14 = v5979;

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
    r10 = t120;

    // 0x140ec024d: mov rcx, r13
    rcx = v6221;

    // 0x140ec0254: mov r14, r13
    r14 = v6221;

    // 0x140ec0268: sub r14, qword ptr [rbp - 0x58]
    r14 = t121;

    // 0x140ec026c: sub r14, rax
    r14 = t122;

    // 0x140ec026f: sub r14, r8
    r14 = v6276;

    // 0x140ec0272: sub r14, r11
    r14 = v6284;

    // 0x140ec0275: sub r14, rdi
    r14 = v6292;

    // 0x140ec0282: add rax, r14
    rax = t123;

    // 0x140ec0285: add rdx, qword ptr [rbp - 0xb8]
    rdx = t124;

    // 0x140ec028c: add rdx, r11
    rdx = v6318;

    // 0x140ec028f: add rdx, rdi
    rdx = v6326;

    // 0x140ec029c: add rsi, rdx
    rsi = t125;

    // 0x140ec02b0: mov rbx, rcx
    rbx = v6368;

    // 0x140ec02b3: add rsi, rax
    rsi = v6344;

    // 0x140ec02ba: mov rax, qword ptr [rbp - 0x18]
    rax = v5215;

    // 0x140ec02be: or rax, qword ptr [rbp - 0x10]
    rax = t126;

    // 0x140ec02d0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x140ec02d7: mov r10, qword ptr [rbp - 0x30]
    r10 = v3478;

    // 0x140ec02db: sub r10, rsi
    r10 = t127;

    // 0x140ec02de: mov rcx, rax
    rcx = v6402;

    // 0x140ec02e1: or rcx, qword ptr [rbp - 0x48]
    rcx = t128;

    // 0x140ec02ef: lea rdx, [r10 + rax]
    rdx = t129;

    // 0x140ec02f3: imul rdx, rcx
    rdx = t130;

    // 0x140ec02f7: mov r11, rcx
    r11 = v6443;

    // 0x140ec02fc: mov r8, rdi
    r8 = v6422;

    // 0x140ec0305: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4086;

    // 0x140ec030c: mov rdi, r12
    rdi = v6479;

    // 0x140ec0312: sub rax, rdx
    rax = t131;

    // 0x140ec0315: mov r9, rax
    r9 = v6490;

    // 0x140ec0318: sub r9, rsi
    r9 = t132;

    // 0x140ec031b: add rdi, r9
    rdi = v6500;

    // 0x140ec0321: mov r14, r8
    r14 = v6462;

    // 0x140ec032a: mov r8, r12
    r8 = v6479;

    // 0x140ec0330: add r8, r9
    r8 = v6500;

    // 0x140ec0333: add rax, r10
    rax = t133;

    // 0x140ec0336: add rdx, rsi
    rdx = t134;

    // 0x140ec0339: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5690;

    // 0x140ec033d: or rcx, qword ptr [rbp - 0x40]
    rcx = v5615;

    // 0x140ec0341: imul rdi, rcx
    rdi = v6508;

    // 0x140ec0345: mov r10, rcx
    r10 = v6570;

    // 0x140ec034c: sub r8, rdi
    r8 = t135;

    // 0x140ec034f: sub rax, rdi
    rax = t136;

    // 0x140ec0352: add rdx, rdi
    rdx = t137;

    // 0x140ec0355: mov r9, qword ptr [rbp - 0x28]
    r9 = v6019;

    // 0x140ec0359: mov rcx, r9
    rcx = v6618;

    // 0x140ec035c: mov r15, qword ptr [rbp - 0x20]
    r15 = v5858;

    // 0x140ec0360: or rcx, r15
    rcx = v6622;

    // 0x140ec036b: sub rax, r8
    rax = v6602;

    // 0x140ec036e: add rdx, r8
    rdx = v6610;

    // 0x140ec037b: add rcx, rdx
    rcx = t138;

    // 0x140ec0389: add rcx, rax
    rcx = v6664;

    // 0x140ec039d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3491;

    // 0x140ec03a1: sub rsi, rax
    rsi = t139;

    // 0x140ec03ae: add rsi, rcx
    rsi = t140;

    // 0x140ec03b8: mov rdx, r11
    rdx = v6458;

    // 0x140ec03bb: imul rdx, rsi
    rdx = t141;

    // 0x140ec03bf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x140ec03c3: sub rdi, rdx
    rdi = t142;

    // 0x140ec03c6: sub rdi, rax
    rdi = t143;

    // 0x140ec03c9: add rdi, rcx
    rdi = t144;

    // 0x140ec03cc: mov rcx, r15
    rcx = v6622;

    // 0x140ec03cf: or rcx, r10
    rcx = v6581;

    // 0x140ec03d2: or rcx, r9
    rcx = v6780;

    // 0x140ec03d9: imul rdi, rcx
    rdi = v6770;

    // 0x140ec03dd: sub rsi, rdi
    rsi = t145;

    // 0x140ec03e0: sub rsi, rdx
    rsi = t146;

    // 0x140ec03e3: add rdx, rax
    rdx = t147;

    // 0x140ec03e6: add rdx, rdi
    rdx = t148;

    // 0x140ec03f3: add rax, rdx
    rax = t149;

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
    rcx = t150;

    // 0x140ec0444: lea r13, [rcx + r15]
    r13 = t151;

    // 0x140ec0448: imul r13, r11
    r13 = t152;

    // 0x140ec0456: mov rdi, r12
    rdi = v6479;

    // 0x140ec045c: and rsi, rcx
    rsi = t153;

    // 0x140ec045f: mov r8, r9
    r8 = v6876;

    // 0x140ec0462: shr r8, 0x22
    r8 = t154;

    // 0x140ec0466: mov rdx, r12
    rdx = v6479;

    // 0x140ec046f: or ebx, r8d
    rbx = t155;

    // 0x140ec0475: adc edx, r8d
    rdx = t156;

    // 0x140ec047e: sbb edx, ebx
    rdx = t157;

    // 0x140ec0480: shl rdx, 0x22
    rdx = t158;

    // 0x140ec0484: add rdx, rax
    rdx = v7033;

    // 0x140ec048a: or eax, r9d
    rax = t159;

    // 0x140ec048d: lea r14d, [r12 + r9]
    r14 = t160;

    // 0x140ec0491: mov rcx, r9
    rcx = v6876;

    // 0x140ec0494: mov edi, r14d
    rdi = t160;

    // 0x140ec049a: sub r15, r13
    r15 = t161;

    // 0x140ec049d: mov rax, r15
    rax = v7073;

    // 0x140ec04a0: sub rax, r10
    rax = t162;

    // 0x140ec04aa: add rdx, rax
    rdx = t163;

    // 0x140ec04ad: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7102;

    // 0x140ec04bc: and edi, esi
    rdi = t164;

    // 0x140ec04c1: mov r9, r12
    r9 = v6479;

    // 0x140ec04ce: mov rax, rcx
    rax = v7061;

    // 0x140ec04d1: shr rax, 0x1a
    rax = t165;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    r10 = t166;

    // 0x140ec04d9: or r9d, eax
    r9 = t167;

    // 0x140ec04e1: seta r8b
    r8 = t168;

    // 0x140ec04ea: seta bl
    rbx = t169;

    // 0x140ec04ed: add r10d, r8d
    r10 = t170;

    // 0x140ec04f0: mov edi, r10d
    rdi = t170;

    // 0x140ec04f3: and edi, esi
    rdi = t171;

    // 0x140ec04f5: sub r10d, r9d
    r10 = t172;

    // 0x140ec04f8: sub r10d, ebx
    r10 = t173;

    // 0x140ec04fb: and esi, r10d
    rsi = t174;

    // 0x140ec04fe: shl r10, 0x1a
    r10 = t175;

    // 0x140ec0502: or r14, r10
    r14 = v7257;

    // 0x140ec0505: shr rcx, 0x34
    rcx = t176;

    // 0x140ec0517: or r10d, ecx
    r10 = t177;

    // 0x140ec051f: seta cl
    rcx = t178;

    // 0x140ec0522: add eax, r8d
    rax = t179;

    // 0x140ec052d: sete r11b
    r11 = t180;

    // 0x140ec0531: and r11d, r8d
    r11 = t181;

    // 0x140ec0534: or r11d, ecx
    r11 = t182;

    // 0x140ec053b: seta al
    rax = t183;

    // 0x140ec0548: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4349;

    // 0x140ec054f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4511;

    // 0x140ec055a: add r9d, ebx
    r9 = t184;

    // 0x140ec055d: neg r9d
    r9 = t185;

    // 0x140ec0569: sete cl
    rcx = t186;

    // 0x140ec056c: and ecx, ebx
    rcx = t187;

    // 0x140ec056e: or ecx, eax
    rcx = t188;

    // 0x140ec0570: add ecx, r10d
    rcx = t189;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    r12 = t190;

    // 0x140ec057a: add r12d, r11d
    r12 = t191;

    // 0x140ec057d: sub r12d, ecx
    r12 = t192;

    // 0x140ec058a: and rax, r14
    rax = t193;

    // 0x140ec058d: add rax, qword ptr [rbp - 0xc0]
    rax = t194;

    // 0x140ec0594: shl r12, 0x34
    r12 = t195;

    // 0x140ec0598: add rax, r12
    rax = t196;

    // 0x140ec059b: add r15, qword ptr [rbp - 0x90]
    r15 = t197;

    // 0x140ec05a2: add r13, qword ptr [rbp - 0x68]
    r13 = t198;

    // 0x140ec05a6: sub rax, rdx
    rax = t199;

    // 0x140ec05a9: sub r15, rdx
    r15 = t200;

    // 0x140ec05ac: add r13, rdx
    r13 = t201;

    // 0x140ec05af: mov r8, qword ptr [rbp - 0x30]
    r8 = v6624;

    // 0x140ec05b7: sub r15, rax
    r15 = v7540;

    // 0x140ec05ba: add r13, rax
    r13 = v7548;

    // 0x140ec05c7: add rax, r13
    rax = t202;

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
    rdx = v7633;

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
    rsi = t203;

    // 0x140ec0624: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7675;

    // 0x140ec0629: mov r13, qword ptr [rbp - 0x120]
    r13 = v3869;

    // 0x140ec0630: sub r13, rdi
    r13 = t204;

    // 0x140ec0633: sub r13, rsi
    r13 = t205;

    // 0x140ec063a: add r13, rsi
    r13 = v7683;

    // 0x140ec063d: add rdi, r13
    rdi = t206;

    // 0x140ec0640: neg r13
    r13 = t207;

    // 0x140ec0647: add r13, rdi
    r13 = v7717;

    // 0x140ec064a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5136;

    // 0x140ec0651: or rsi, qword ptr [rbp - 0xe8]
    rsi = t208;

    // 0x140ec0658: mov r8, qword ptr [rbp - 0x148]
    r8 = v3582;

    // 0x140ec065f: mov r10, qword ptr [rbp - 0x140]
    r10 = v3649;

    // 0x140ec0666: sub r8, r10
    r8 = t209;

    // 0x140ec066b: mov dil, byte ptr [rbp - 4]
    rdi = t210;

    // 0x140ec0672: or rsi, qword ptr [rbp - 0xf0]
    rsi = t211;

    // 0x140ec0679: setne sil
    rsi = t212;

    // 0x140ec067d: or sil, dil
    rsi = t212;

    // 0x140ec0680: and sil, bl
    rsi = t213;

    // 0x140ec0683: movzx esi, sil
    rsi = t214;

    // 0x140ec0687: or rsi, r15
    rsi = v7802;

    // 0x140ec068a: mov r14, qword ptr [rbp - 0x20]
    r14 = v6787;

    // 0x140ec068e: or rsi, r14
    rsi = t215;

    // 0x140ec0691: imul rsi, r8
    rsi = t216;

    // 0x140ec0695: add rsi, r10
    rsi = t217;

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
    rax = t218;

    // 0x140ec0725: or al, r9b
    rax = t219;

    // 0x140ec0728: and al, cl
    rax = t219;

    // 0x140ec072d: or rax, r8
    rax = v8003;

    // 0x140ec0730: imul r10, rax
    r10 = v7864;

    // 0x140ec0734: imul rax, rdi
    rax = v7856;

    // 0x140ec075e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3636;

    // 0x140ec0765: mov rax, qword ptr [rbp - 0x98]
    rax = v3504;

    // 0x140ec076c: sub rcx, rax
    rcx = t220;

    // 0x140ec076f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6458;

    // 0x140ec0776: imul rsi, rcx
    rsi = t221;

    // 0x140ec077a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4221;

    // 0x140ec0784: sub rdx, rsi
    rdx = t222;

    // 0x140ec0787: imul rdx, r14
    rdx = v8097;

    // 0x140ec078b: add rax, rsi
    rax = t223;

    // 0x140ec078e: sub rcx, rsi
    rcx = t224;

    // 0x140ec0791: add rax, rdx
    rax = t225;

    // 0x140ec0794: sub rcx, rdx
    rcx = t226;

    // 0x140ec079b: add rcx, rax
    rcx = v8125;

    // 0x140ec07b7: add rax, qword ptr [rbp - 0x108]
    rax = t227;

    // 0x140ec07d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4843;

    // 0x140ec07d4: imul rax, rcx
    rax = t228;

    // 0x140ec07e2: imul rdx, rcx
    rdx = t229;

    // 0x140ec07f0: add rcx, rdx
    rcx = t230;

    // 0x140ec07f3: imul rcx, qword ptr [rbp - 0x18]
    rcx = t231;

    // 0x140ec07f8: sub rdx, rcx
    rdx = t232;

    // 0x140ec0805: add rsi, rdx
    rsi = t233;

    // 0x140ec0808: imul rsi, qword ptr [rbp - 0x40]
    rsi = v8231;

    // 0x140ec080d: sub rdx, rsi
    rdx = t234;

    // 0x140ec081a: add rdi, rdx
    rdi = t235;

    // 0x140ec0822: sub rdx, rdi
    rdx = v8243;

    // 0x140ec082f: add r8, rdx
    r8 = t236;

    // 0x140ec0837: sub rdx, r8
    rdx = v8265;

    // 0x140ec0844: add r9, rdx
    r9 = t237;

    // 0x140ec084b: add rax, qword ptr [rbp - 0xa8]
    rax = t238;

    // 0x140ec0852: add rax, rcx
    rax = t239;

    // 0x140ec0855: add rax, rsi
    rax = t240;

    // 0x140ec0858: add rax, rdi
    rax = v8325;

    // 0x140ec085b: add rax, r8
    rax = v8333;

    // 0x140ec085e: add rax, r9
    rax = v8341;

    // 0x140ec086b: add rcx, rax
    rcx = t241;

    // 0x140ec086e: add rcx, r11
    rcx = t242;

    // 0x140ec0878: pop rbp
    rbp = v2057;

    // 0x14045c980: mov rsp, r12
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
    r10 = t243;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8543;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t244;

    // 0x14014ff96: mov rcx, r10
    rcx = v8543;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t245;

    // 0x14014ff9d: shr rbx, cl
    rbx = t246;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8457;

    // 0x14014ffa3: xor rbx, r10
    rbx = t247;

    // 0x14014ffa6: imul rbx, r8
    rbx = t248;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t249;

    // 0x14014ffad: shl rax, 0x30
    rax = t250;

    // 0x14014ffb1: or rax, r9
    rax = t251;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t252;

    // 0x14014ffc9: neg rcx
    rcx = t253;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t254;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t255;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t256;

    // 0x14014fff8: imul rdx, rbx
    rdx = t257;

    // 0x140150003: sub r9, rdx
    r9 = t258;

    // 0x140150006: mov rdx, rax
    rdx = v8599;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x14042d657: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420bbbea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420bbbf8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1420bbc0d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140ebf6c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ebf6e5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1f3819d42827da69;

    // 0x140ebf6e8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ebf6f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf0ae1f855776130d;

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
    *(bytes<0>*)<sym> = 0x1f3819d42827da6a;

    // 0x140ebf717: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x140ebf72e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x18e4795184afb636;

    // 0x140ebf734: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2902;

    // 0x140ebf742: cmp r12, rax
    *(bytes<0>*)<sym> = 0x18e4795184afb635;

    // 0x140ebf754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf0ae1f855776130e;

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
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3052;

    // 0x140ebf7c3: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xd7;
    *(uint8_t*)0x7fff001fedb6 = 0x64;
    *(uint8_t*)0x7fff001fedb5 = 0x6a;
    *(uint8_t*)0x7fff001fedb4 = 0xd3;
    *(uint8_t*)0x7fff001fedb3 = 0xdb;
    *(uint8_t*)0x7fff001fedb2 = 0x2;
    *(uint8_t*)0x7fff001fedb1 = 0xbe;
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
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v3478;

    // 0x140ebf920: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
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
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v3517;

    // 0x140ebf93e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t364;
    *(uint8_t*)0x7fff001fedf6 = t365;
    *(uint8_t*)0x7fff001fedf5 = t366;
    *(uint8_t*)0x7fff001fedf4 = t367;
    *(uint8_t*)0x7fff001fedf3 = t368;
    *(uint8_t*)0x7fff001fedf2 = t369;
    *(uint8_t*)0x7fff001fedf1 = t370;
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
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v3556;

    // 0x140ebf965: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v3569;

    // 0x140ebf973: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t385;
    *(uint8_t*)0x7fff001fecee = t386;
    *(uint8_t*)0x7fff001feced = t387;
    *(uint8_t*)0x7fff001fecec = t388;
    *(uint8_t*)0x7fff001feceb = t389;
    *(uint8_t*)0x7fff001fecea = t390;
    *(uint8_t*)0x7fff001fece9 = t391;
    *(uint64_t*)0x7fff001fece8 = v3582;

    // 0x140ebf981: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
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
    *(uint8_t*)0x7fff001fecc7 = t399;
    *(uint8_t*)0x7fff001fecc6 = t400;
    *(uint8_t*)0x7fff001fecc5 = t401;
    *(uint8_t*)0x7fff001fecc4 = t402;
    *(uint8_t*)0x7fff001fecc3 = t403;
    *(uint8_t*)0x7fff001fecc2 = t404;
    *(uint8_t*)0x7fff001fecc1 = t405;
    *(uint64_t*)0x7fff001fecc0 = v3636;

    // 0x140ebf9c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0x36;
    *(uint8_t*)0x7fff001fecf5 = 0xec;
    *(uint8_t*)0x7fff001fecf4 = 0x3f;
    *(uint8_t*)0x7fff001fecf3 = 0xa4;
    *(uint8_t*)0x7fff001fecf2 = 0x61;
    *(uint8_t*)0x7fff001fecf1 = 0xe2;
    *(uint64_t*)0x7fff001fecf0 = v3649;

    // 0x140ebf9d2: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3367;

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
    *(uint16_t*)0x7fff001fec90 = 0x0;

    // 0x140ebfa88: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xf1;
    *(uint8_t*)0x7fff001fed16 = 0x54;
    *(uint8_t*)0x7fff001fed15 = 0x92;
    *(uint8_t*)0x7fff001fed14 = 0xec;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0x18;
    *(uint8_t*)0x7fff001fed11 = 0x6d;
    *(uint64_t*)0x7fff001fed10 = v3869;

    // 0x140ebfaa6: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x67;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0x20;
    *(uint8_t*)0x7fff001fed0b = 0x9d;
    *(uint8_t*)0x7fff001fed0a = 0x2d;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v3904;

    // 0x140ebfabc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x11;
    *(uint8_t*)0x7fff001fed06 = 0x74;
    *(uint8_t*)0x7fff001fed05 = 0x6c;
    *(uint8_t*)0x7fff001fed04 = 0xee;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0x3;
    *(uint8_t*)0x7fff001fed01 = 0x75;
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
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x11;
    *(uint8_t*)0x7fff001fec96 = 0x74;
    *(uint8_t*)0x7fff001fec95 = 0x6c;
    *(uint8_t*)0x7fff001fec94 = 0xee;
    *(uint8_t*)0x7fff001fec93 = 0x1;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0x75;
    *(uint128_t*)0x7fff001fec90 = 0x11746cee010375f2;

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
    *(uint8_t*)0x7fff001fed2f = t406;
    *(uint8_t*)0x7fff001fed2e = t407;
    *(uint8_t*)0x7fff001fed2d = t408;
    *(uint8_t*)0x7fff001fed2c = t409;
    *(uint8_t*)0x7fff001fed2b = t410;
    *(uint8_t*)0x7fff001fed2a = t411;
    *(uint8_t*)0x7fff001fed29 = t412;
    *(uint64_t*)0x7fff001fed28 = v4728;

    // 0x140ebfdbf: cmp r8, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x140ebfdca: and ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140ebfdcf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v4843;

    // 0x140ebfe42: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t422;
    *(uint8_t*)0x7fff001fed46 = t423;
    *(uint8_t*)0x7fff001fed45 = t424;
    *(uint8_t*)0x7fff001fed44 = t425;
    *(uint8_t*)0x7fff001fed43 = t426;
    *(uint8_t*)0x7fff001fed42 = t427;
    *(uint8_t*)0x7fff001fed41 = t428;
    *(uint64_t*)0x7fff001fed40 = v4976;

    // 0x140ebfe88: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t429;
    *(uint8_t*)0x7fff001fed4e = t430;
    *(uint8_t*)0x7fff001fed4d = t431;
    *(uint8_t*)0x7fff001fed4c = t432;
    *(uint8_t*)0x7fff001fed4b = t433;
    *(uint8_t*)0x7fff001fed4a = t434;
    *(uint8_t*)0x7fff001fed49 = t435;
    *(uint64_t*)0x7fff001fed48 = v5056;

    // 0x140ebfece: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v5136;

    // 0x140ebfedf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5162;

    // 0x140ebff05: and ecx, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x140ebff0b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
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
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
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
    *(uint8_t*)0x7fff001fedd7 = t458;
    *(uint8_t*)0x7fff001fedd6 = t459;
    *(uint8_t*)0x7fff001fedd5 = t460;
    *(uint8_t*)0x7fff001fedd4 = t461;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v6381;

    // 0x140ec02c2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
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
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v6687;

    // 0x140ec03b1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t479;
    *(uint8_t*)0x7fff001fed66 = t480;
    *(uint8_t*)0x7fff001fed65 = t481;
    *(uint8_t*)0x7fff001fed64 = t482;
    *(uint8_t*)0x7fff001fed63 = t483;
    *(uint8_t*)0x7fff001fed62 = t484;
    *(uint8_t*)0x7fff001fed61 = t485;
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
    *(uint8_t*)0x7fff001fedc7 = t486;
    *(uint8_t*)0x7fff001fedc6 = t487;
    *(uint8_t*)0x7fff001fedc5 = t488;
    *(uint8_t*)0x7fff001fedc4 = t489;
    *(uint8_t*)0x7fff001fedc3 = t490;
    *(uint8_t*)0x7fff001fedc2 = t491;
    *(uint8_t*)0x7fff001fedc1 = t492;
    *(uint64_t*)0x7fff001fedc0 = v6855;

    // 0x140ec042f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t493;
    *(uint8_t*)0x7fff001feda6 = t494;
    *(uint8_t*)0x7fff001feda5 = t495;
    *(uint8_t*)0x7fff001feda4 = t496;
    *(uint8_t*)0x7fff001feda3 = t497;
    *(uint8_t*)0x7fff001feda2 = t498;
    *(uint8_t*)0x7fff001feda1 = t499;
    *(uint64_t*)0x7fff001feda0 = v6908;

    // 0x140ec0436: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xcf;
    *(uint8_t*)0x7fff001fedce = 0x40;
    *(uint8_t*)0x7fff001fedcd = 0x10;
    *(uint8_t*)0x7fff001fedcc = 0x12;
    *(uint8_t*)0x7fff001fedcb = 0x10;
    *(uint8_t*)0x7fff001fedca = 0x1b;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v6899;

    // 0x140ec046f: or ebx, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140ec0472: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6957;

    // 0x140ec0475: adc edx, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x140ec047b: cmp rsi, rax
    *(bytes<0>*)<sym> = v6957;

    // 0x140ec047e: sbb edx, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140ec048a: or eax, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x140ec048d: lea r14d, [r12 + r9]
    *(bytes<0>*)<sym> = t503;

    // 0x140ec04a3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t504;
    *(uint8_t*)0x7fff001fed76 = t505;
    *(uint8_t*)0x7fff001fed75 = t506;
    *(uint8_t*)0x7fff001fed74 = t507;
    *(uint8_t*)0x7fff001fed73 = t508;
    *(uint8_t*)0x7fff001fed72 = t509;
    *(uint8_t*)0x7fff001fed71 = t510;
    *(uint64_t*)0x7fff001fed70 = v7083;

    // 0x140ec04bc: and edi, esi
    *(bytes<0>*)<sym> = t511;

    // 0x140ec04d5: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t512;

    // 0x140ec04d9: or r9d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x140ec04df: cmp ebx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x140ec04e7: cmp r14d, edi
    *(bytes<0>*)<sym> = t513;

    // 0x140ec04ed: add r10d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x140ec04f3: and edi, esi
    *(bytes<0>*)<sym> = t515;

    // 0x140ec04f5: sub r10d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140ec04f8: sub r10d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x140ec04fb: and esi, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x140ec0509: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v7271;

    // 0x140ec0517: or r10d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140ec051c: cmp r11d, edi
    *(bytes<0>*)<sym> = t527;

    // 0x140ec0522: add eax, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x140ec0528: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t529;

    // 0x140ec0531: and r11d, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x140ec0534: or r11d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x140ec0539: cmp esi, edi
    *(bytes<0>*)<sym> = t532;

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
    *(bytes<0>*)<sym> = t533;

    // 0x140ec055d: neg r9d
    *(bytes<0>*)<sym> = t534;

    // 0x140ec0562: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t535;

    // 0x140ec056c: and ecx, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x140ec056e: or ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x140ec0570: add ecx, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x140ec0573: add r12d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t526;

    // 0x140ec057a: add r12d, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x140ec057d: sub r12d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x140ec0683: movzx esi, sil
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x140ec06f4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v7915;

    // 0x140ec06fc: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v7928;

    // 0x140ec0705: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t557;
    *(uint8_t*)0x7fff001fee76 = t558;
    *(uint8_t*)0x7fff001fee75 = t559;
    *(uint8_t*)0x7fff001fee74 = t560;
    *(uint8_t*)0x7fff001fee73 = t561;
    *(uint8_t*)0x7fff001fee72 = t562;
    *(uint8_t*)0x7fff001fee71 = t563;
    *(uint64_t*)0x7fff001fee70 = v7941;

    // 0x140ec070a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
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
    *(uint8_t*)0x7fff001fef3f = t571;
    *(uint8_t*)0x7fff001fef3e = t572;
    *(uint8_t*)0x7fff001fef3d = t573;
    *(uint8_t*)0x7fff001fef3c = t574;
    *(uint8_t*)0x7fff001fef3b = t575;
    *(uint8_t*)0x7fff001fef3a = t576;
    *(uint8_t*)0x7fff001fef39 = t577;
    *(uint64_t*)0x7fff001fef38 = v7737;

    // 0x140ec0746: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t578;
    *(uint8_t*)0x7fff001fef46 = t579;
    *(uint8_t*)0x7fff001fef45 = t580;
    *(uint8_t*)0x7fff001fef44 = t581;
    *(uint8_t*)0x7fff001fef43 = t582;
    *(uint8_t*)0x7fff001fef42 = t583;
    *(uint8_t*)0x7fff001fef41 = t584;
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
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v8145;

    // 0x140ec07be: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v8174;

    // 0x14045c983: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14045c988;

    // 0x14045c990: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14045c994;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t599;
    *(uint8_t*)0x7fff001feff6 = t600;
    *(uint8_t*)0x7fff001feff5 = t601;
    *(uint8_t*)0x7fff001feff4 = t602;
    *(uint8_t*)0x7fff001feff3 = t603;
    *(uint8_t*)0x7fff001feff2 = t604;
    *(uint8_t*)0x7fff001feff1 = t605;
    *(uint64_t*)0x7fff001feff0 = v8413;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v8421;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v8453;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t620;
    *(uint8_t*)0x7fff001fefde = t621;
    *(uint8_t*)0x7fff001fefdd = t622;
    *(uint8_t*)0x7fff001fefdc = t623;
    *(uint8_t*)0x7fff001fefdb = t624;
    *(uint8_t*)0x7fff001fefda = t625;
    *(uint8_t*)0x7fff001fefd9 = t626;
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
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;
```
