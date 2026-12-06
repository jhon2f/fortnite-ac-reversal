# Devirtualized pseudocode — chain driver_1403b009f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b009f` |
| seed | `0x1b6bda31d03b83f9` |
| insns_emulated | `1367` |
| expected_insns | `1306` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e8f7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1181 |
| raw mem_writes | 1665 |
| stmts after lifting | 2846 |
| constant-only writes before fold | 1691 |
| constant-only writes after fold  | 1691 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1201 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3550 ^ v3548)
    t2 = (v3552 * v3548)
    t3 = (v3563 >> 0x3c)
    t4 = (v3572 >> 0x20)
    t5 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
    t6 = (v3590 ^ v3588)
    t7 = (v3592 * v3588)
    t8 = (v3603 >> 0x3c)
    t9 = (v3612 >> 0x20)
   t10 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t11 = (v3581 ^ v3559)
   t12 = (v3628 * v3548)
   t13 = (v3621 ^ v3599)
   t14 = (v3639 * v3588)
   t15 = (v3646 ^ v3635)
   t16 = (v3657 ^ v3650)
   t17 = (v3668 ^ v3666)
   t18 = (v3670 * v3666)
   t19 = (v3681 >> 0x3c)
   t20 = (v3690 >> 0x20)
   t21 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t22 = (v3699 ^ v3677)
   t23 = (v3706 * v3666)
   t24 = (v3713 ^ v3635)
   t25 = (v3724 ^ v3717)
   t26 = (v3726 | v3659)
   t27 = concat(extract<63:8>(v3677), ((v3772 == 1) ? 0x1 : 0x0))
   t28 = (v3789 ^ v3776)
   t29 = (v3791 * v3776)
   t30 = (v3802 >> 0x3c)
   t31 = (v3811 >> 0x20)
   t32 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t33 = (v3820 ^ v3798)
   t34 = (v3827 * v3776)
   t35 = (v3834 ^ v3635)
   t36 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t37 = (v3467 ^ v3871)
   t38 = (v3873 * v3871)
   t39 = (v3884 >> 0x3c)
   t40 = (v3893 >> 0x20)
   t41 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t42 = (v3902 ^ v3880)
   t43 = (v3929 * v3871)
   t44 = (v3936 ^ v3635)
   t45 = (v3987 + v3979)
   t46 = (v4506 ^ v4502)
   t47 = (v4508 * v4502)
   t48 = (v4519 >> 0x3c)
   t49 = (v4528 >> 0x20)
   t50 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t51 = (v4537 ^ v4515)
   t52 = (v4589 * v4502)
   t53 = (v4600 ^ v4602)
   t54 = (v4604 * v4602)
   t55 = (v4615 >> 0x3c)
   t56 = (v4624 >> 0x20)
   t57 = (v4626 >> (zext<64>(extract<7:0>(v4617)) & 0x3f))
   t58 = (v4633 ^ v4611)
   t59 = (v4640 * v4602)
   t60 = (v4596 ^ v4647)
   t61 = (v4658 ^ v4660)
   t62 = (v4662 * v4660)
   t63 = (v4673 >> 0x3c)
   t64 = (v4682 >> 0x20)
   t65 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t66 = (v4698 ^ v4651)
   t67 = (v4691 ^ v4669)
   t68 = (v4707 * v4660)
   t69 = (v4714 ^ v4647)
   t70 = (v4725 ^ v4718)
   t71 = (v4727 | v4700)
   t72 = concat(extract<63:8>(v4718), ((v4769 == 1) ? 0x1 : 0x0))
   t73 = (v4773 ^ v4775)
   t74 = (v4777 * v4775)
   t75 = (v4788 >> 0x3c)
   t76 = (v4797 >> 0x20)
   t77 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t78 = concat(extract<63:8>(v4718), 0x0)
   t79 = (v4806 ^ v4784)
   t80 = (v4820 * v4775)
   t81 = (v4827 ^ v4647)
   t82 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
   t83 = (v4504 ^ v4857)
   t84 = (v4859 * v4857)
   t85 = (v4870 >> 0x3c)
   t86 = (v4879 >> 0x20)
   t87 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t88 = (v4888 ^ v4866)
   t89 = (v4904 * v4857)
   t90 = (v4911 ^ v4647)
   t91 = (v4956 + v4948)
   t92 = (v5030 | v5026)
   t93 = (v5026 + v5028)
   t94 = (v5039 - v5032)
   t95 = (v5059 & v5057)
   t96 = (v5047 & v5057)
   t97 = concat(0x0, (((~(v5084) & ~(v5088)) == 1) ? 0x1 : 0x0))
   t98 = (v5049 & v5057)
   t99 = zext<?>(v5107)
  t100 = (v5108 << 0x25)
  t101 = (v5116 | v5092)
  t102 = (v5145 - v5123)
  t103 = (v5171 + v5123)
  t104 = (v5231 >> 0x2d)
  t105 = (v5028 - v5233)
  t106 = (v5259 + v5233)
  t107 = zext<?>(v5282)
  t108 = (v5285 - v5283)
  t109 = (v5295 + v5283)
  t110 = (v5407 + v5399)
  t111 = (v4915 + v3428)
  t112 = (v5430 - v5187)
  t113 = (v5458 + v5450)
  t114 = zext<?>(v5783)
  t115 = zext<?>(v5844)
  t116 = zext<?>(v5935)
  t117 = zext<?>(v5996)
  t118 = zext<?>(v6027)
  t119 = zext<?>(v6058)
  t120 = zext<?>(v6239)
  t121 = zext<?>(v6330)
  t122 = zext<?>(v6391)
  t123 = zext<?>(v6482)
  t124 = (v7377 ^ v7375)
  t125 = (v7379 * v7375)
  t126 = (v7390 >> 0x3c)
  t127 = (v7399 >> 0x20)
  t128 = (v7401 >> (zext<64>(extract<7:0>(v7392)) & 0x3f))
  t129 = (v7417 ^ v7415)
  t130 = (v7419 * v7415)
  t131 = (v7430 >> 0x3c)
  t132 = (v7439 >> 0x20)
  t133 = (v7441 >> (zext<64>(extract<7:0>(v7432)) & 0x3f))
  t134 = (v7408 ^ v7386)
  t135 = (v7455 * v7375)
  t136 = (v7448 ^ v7426)
  t137 = (v7466 * v7415)
  t138 = (v7473 ^ v7462)
  t139 = (v7484 ^ v7477)
  t140 = (v7495 ^ v7493)
  t141 = (v7497 * v7493)
  t142 = (v7508 >> 0x3c)
  t143 = (v7517 >> 0x20)
  t144 = (v7519 >> (zext<64>(extract<7:0>(v7510)) & 0x3f))
  t145 = (v7526 ^ v7504)
  t146 = (v7533 * v7493)
  t147 = (v7540 ^ v7462)
  t148 = (v7551 ^ v7544)
  t149 = (v7553 | v7486)
  t150 = concat(extract<63:8>(v7504), ((v7599 == 1) ? 0x1 : 0x0))
  t151 = (v7616 ^ v7603)
  t152 = (v7618 * v7603)
  t153 = (v7629 >> 0x3c)
  t154 = (v7638 >> 0x20)
  t155 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t156 = (v7647 ^ v7625)
  t157 = (v7654 * v7603)
  t158 = concat(0x0, (0x1 & ((v7599 == 1) ? 0x1 : 0x0)))
  t159 = (v7661 ^ v7462)
  t160 = concat(0x0, ((v7694 == 1) ? 0x1 : 0x0))
  t161 = (v7294 ^ v7698)
  t162 = (v7700 * v7698)
  t163 = (v7711 >> 0x3c)
  t164 = (v7720 >> 0x20)
  t165 = (v7722 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t166 = zext<?>(v7737)
  t167 = zext<?>(v7740)
  t168 = (v7729 ^ v7707)
  t169 = (v7759 * v7698)
  t170 = (v7766 ^ v7462)
  t171 = (v7807 - v7590)
  t172 = (v7817 + v7809)
  t173 = (v7819 * v7741)
  t174 = (v8117 + v7831)
  t175 = (v8127 - v8119)
  t176 = (v8309 - v8119)
  t177 = (v8316 - v8137)
  t178 = (v8336 ^ v8332)
  t179 = (v8338 * v8332)
  t180 = (v8349 >> 0x3c)
  t181 = (v8358 >> 0x20)
  t182 = (v8360 >> (zext<64>(extract<7:0>(v8351)) & 0x3f))
  t183 = (v8374 + v8324)
  t184 = (v8388 + v8119)
  t185 = (v8409 - v8401)
  t186 = (v8367 ^ v8345)
  t187 = (v8419 * v8332)
  t188 = (v8430 ^ v8432)
  t189 = (v8434 * v8432)
  t190 = (v8445 >> 0x3c)
  t191 = (v8454 >> 0x20)
  t192 = (v8456 >> (zext<64>(extract<7:0>(v8447)) & 0x3f))
  t193 = (v8463 ^ v8441)
  t194 = (v8470 * v8432)
  t195 = (v8426 ^ v8477)
  t196 = (v8488 ^ v8490)
  t197 = (v8492 * v8490)
  t198 = (v8503 >> 0x3c)
  t199 = (v8512 >> 0x20)
  t200 = (v8514 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
  t201 = (v8528 ^ v8481)
  t202 = (v8521 ^ v8499)
  t203 = (v8537 * v8490)
  t204 = (v8544 ^ v8477)
  t205 = (v8555 ^ v8548)
  t206 = (v8557 | v8530)
  t207 = concat(extract<63:8>(v8548), ((v8599 == 1) ? 0x1 : 0x0))
  t208 = (v8603 ^ v8605)
  t209 = (v8607 * v8605)
  t210 = (v8618 >> 0x3c)
  t211 = (v8627 >> 0x20)
  t212 = (v8629 >> (zext<64>(extract<7:0>(v8620)) & 0x3f))
  t213 = concat(extract<63:8>(v8548), 0x0)
  t214 = (v8636 ^ v8614)
  t215 = (v8650 * v8605)
  t216 = (v8657 ^ v8477)
  t217 = concat(0x0, ((v8683 == 1) ? 0x1 : 0x0))
  t218 = (v8334 ^ v8687)
  t219 = (v8689 * v8687)
  t220 = (v8700 >> 0x3c)
  t221 = (v8709 >> 0x20)
  t222 = (v8711 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t223 = (v8718 ^ v8696)
  t224 = (v8734 * v8687)
  t225 = (v8741 ^ v8477)
  t226 = (v8752 - v8119)
  t227 = (v8754 - v8137)
  t228 = (v8786 + v8778)
  t229 = (v8802 + v7827)
  t230 = (v8810 + v8388)
  t231 = (v8826 + v8838)
  t232 = (v8860 | v8856)
  t233 = (v8856 + v8858)
  t234 = (v8869 - v8862)
  t235 = (v8889 & v8887)
  t236 = (v8877 & v8887)
  t237 = concat(0x0, (((~(v8914) & ~(v8918)) == 1) ? 0x1 : 0x0))
  t238 = (v8879 & v8887)
  t239 = zext<?>(v8937)
  t240 = (v8938 << 0x25)
  t241 = (v8946 | v8922)
  t242 = (v8975 - v8953)
  t243 = (v9001 + v8953)
  t244 = (v9061 >> 0x11)
  t245 = (v8858 - v9063)
  t246 = (v9089 + v9063)
  t247 = zext<?>(v9112)
  t248 = (v9115 - v9113)
  t249 = (v9125 + v9113)
  t250 = (v9227 - v9223)
  t251 = (v9237 + v9229)
  t252 = (v9239 * v9247)
  t253 = (v9247 | v9221)
  t254 = (v8745 + v7255)
  t255 = (v9203 * v9253)
  t256 = (v9260 - v9017)
  t257 = (v9272 - v9268)
  t258 = (v9288 + v9280)
  t259 = (v9268 + v9017)
  t260 = (v9306 + v9298)
  t261 = (v9359 + v9249)
  t262 = (v9395 * v9253)
  t263 = (v9253 * v9401)
  t264 = (v9407 + v9403)
  t265 = (v9403 - v9417)
  t266 = (v9429 + v9421)
  t267 = (v9443 + v8838)
  t268 = (v9451 + 0x18543)
  t269 = (v9397 + v9339)
  t270 = (v9465 + v9417)
  t271 = (v9497 + v9489)
  t272 = (v9499 + v8848)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v3441)
  t358 = extract<55:48>(v3441)
  t359 = extract<47:40>(v3441)
  t360 = extract<39:32>(v3441)
  t361 = extract<31:24>(v3441)
  t362 = extract<23:16>(v3441)
  t363 = extract<15:8>(v3441)
  t364 = extract<63:56>(v3454)
  t365 = extract<55:48>(v3454)
  t366 = extract<47:40>(v3454)
  t367 = extract<39:32>(v3454)
  t368 = extract<31:24>(v3454)
  t369 = extract<23:16>(v3454)
  t370 = extract<15:8>(v3454)
  t371 = extract<63:56>(v3467)
  t372 = extract<55:48>(v3467)
  t373 = extract<47:40>(v3467)
  t374 = extract<39:32>(v3467)
  t375 = extract<31:24>(v3467)
  t376 = extract<23:16>(v3467)
  t377 = extract<15:8>(v3467)
  t378 = (v3845 - v3852)
  t379 = extract<63:56>(v3947)
  t380 = extract<55:48>(v3947)
  t381 = extract<47:40>(v3947)
  t382 = extract<39:32>(v3947)
  t383 = extract<31:24>(v3947)
  t384 = extract<23:16>(v3947)
  t385 = extract<15:8>(v3947)
  t386 = (v4831 - v4838)
  t387 = (v5061 - v5068)
  t388 = (v5068 - v5092)
  t389 = (extract<31:0>(v5090) - zext<?>(v5101))
  t390 = extract<63:56>(v5175)
  t391 = extract<55:48>(v5175)
  t392 = extract<47:40>(v5175)
  t393 = extract<39:32>(v5175)
  t394 = extract<31:24>(v5175)
  t395 = extract<23:16>(v5175)
  t396 = extract<15:8>(v5175)
  t397 = extract<63:56>(v5263)
  t398 = extract<55:48>(v5263)
  t399 = extract<47:40>(v5263)
  t400 = extract<39:32>(v5263)
  t401 = extract<31:24>(v5263)
  t402 = extract<23:16>(v5263)
  t403 = extract<15:8>(v5263)
  t404 = extract<31:0>(v5143)
  t405 = extract<63:56>(v5299)
  t406 = extract<55:48>(v5299)
  t407 = extract<47:40>(v5299)
  t408 = extract<39:32>(v5299)
  t409 = extract<31:24>(v5299)
  t410 = extract<23:16>(v5299)
  t411 = extract<15:8>(v5299)
  t412 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t413 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t414 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t415 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t416 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5351, v5352, v5353, v5354, v5355, v5356, v5357, v5358)
  t417 = concat(v5308, v5309, v5310, v5311, v5312, v5313, v5314, v5315, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t418 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t419 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t420 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5272, v5273, v5274, v5275, v5276, v5277, v5278, v5279)
  t421 = concat(v5241, v5242, v5243, v5244, v5245, v5246, v5247, v5248, v5206, v5207, v5208, v5209, v5210, v5211, v5212, v5213)
  t422 = extract<63:56>(v5693)
  t423 = extract<55:48>(v5693)
  t424 = extract<47:40>(v5693)
  t425 = extract<39:32>(v5693)
  t426 = extract<31:24>(v5693)
  t427 = extract<23:16>(v5693)
  t428 = extract<15:8>(v5693)
  t429 = extract<63:56>(v7268)
  t430 = extract<55:48>(v7268)
  t431 = extract<47:40>(v7268)
  t432 = extract<39:32>(v7268)
  t433 = extract<31:24>(v7268)
  t434 = extract<23:16>(v7268)
  t435 = extract<15:8>(v7268)
  t436 = extract<63:56>(v7281)
  t437 = extract<55:48>(v7281)
  t438 = extract<47:40>(v7281)
  t439 = extract<39:32>(v7281)
  t440 = extract<31:24>(v7281)
  t441 = extract<23:16>(v7281)
  t442 = extract<15:8>(v7281)
  t443 = extract<63:56>(v7294)
  t444 = extract<55:48>(v7294)
  t445 = extract<47:40>(v7294)
  t446 = extract<39:32>(v7294)
  t447 = extract<31:24>(v7294)
  t448 = extract<23:16>(v7294)
  t449 = extract<15:8>(v7294)
  t450 = (v7672 - v7679)
  t451 = (0x1 & ((v7599 == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v7736)
  t453 = (extract<31:0>(v7696) & v7737)
  t454 = extract<63:56>(v7741)
  t455 = extract<55:48>(v7741)
  t456 = extract<47:40>(v7741)
  t457 = extract<39:32>(v7741)
  t458 = extract<31:24>(v7740)
  t459 = extract<23:16>(v7740)
  t460 = extract<15:8>(v7740)
  t461 = extract<63:56>(v7777)
  t462 = extract<55:48>(v7777)
  t463 = extract<47:40>(v7777)
  t464 = extract<39:32>(v7777)
  t465 = extract<31:24>(v7777)
  t466 = extract<23:16>(v7777)
  t467 = extract<15:8>(v7777)
  t468 = extract<63:56>(v7827)
  t469 = extract<55:48>(v7827)
  t470 = extract<47:40>(v7827)
  t471 = extract<39:32>(v7827)
  t472 = extract<31:24>(v7827)
  t473 = extract<23:16>(v7827)
  t474 = extract<15:8>(v7827)
  t475 = extract<63:56>(v8388)
  t476 = extract<55:48>(v8388)
  t477 = extract<47:40>(v8388)
  t478 = extract<39:32>(v8388)
  t479 = extract<31:24>(v8388)
  t480 = extract<23:16>(v8388)
  t481 = extract<15:8>(v8388)
  t482 = (v8661 - v8668)
  t483 = (v8891 - v8898)
  t484 = (v8898 - v8922)
  t485 = (extract<31:0>(v8920) - zext<?>(v8931))
  t486 = extract<63:56>(v8848)
  t487 = extract<55:48>(v8848)
  t488 = extract<47:40>(v8848)
  t489 = extract<39:32>(v8848)
  t490 = extract<31:24>(v8848)
  t491 = extract<23:16>(v8848)
  t492 = extract<15:8>(v8848)
  t493 = extract<63:56>(v9005)
  t494 = extract<55:48>(v9005)
  t495 = extract<47:40>(v9005)
  t496 = extract<39:32>(v9005)
  t497 = extract<31:24>(v9005)
  t498 = extract<23:16>(v9005)
  t499 = extract<15:8>(v9005)
  t500 = extract<63:56>(v9093)
  t501 = extract<55:48>(v9093)
  t502 = extract<47:40>(v9093)
  t503 = extract<39:32>(v9093)
  t504 = extract<31:24>(v9093)
  t505 = extract<23:16>(v9093)
  t506 = extract<15:8>(v9093)
  t507 = extract<31:0>(v8973)
  t508 = extract<63:56>(v9129)
  t509 = extract<55:48>(v9129)
  t510 = extract<47:40>(v9129)
  t511 = extract<39:32>(v9129)
  t512 = extract<31:24>(v9129)
  t513 = extract<23:16>(v9129)
  t514 = extract<15:8>(v9129)
  t515 = extract<63:56>(v9320)
  t516 = extract<55:48>(v9320)
  t517 = extract<47:40>(v9320)
  t518 = extract<39:32>(v9320)
  t519 = extract<31:24>(v9320)
  t520 = extract<23:16>(v9320)
  t521 = extract<15:8>(v9320)
  t522 = extract<63:56>(v9367)
  t523 = extract<55:48>(v9367)
  t524 = extract<47:40>(v9367)
  t525 = extract<39:32>(v9367)
  t526 = extract<31:24>(v9367)
  t527 = extract<23:16>(v9367)
  t528 = extract<15:8>(v9367)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018a429: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14016762c: mov rbp, rsp
    rbp = v2770;

    // 0x140167636: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14016763e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14016764d: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140167655: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1401676e0: mov r9, rdx
    r9 = v2930;

    // 0x14016771a: mov r15, rcx
    r15 = v2978;

    // 0x140167727: mov r10, rbx
    r10 = v2807;

    // 0x14016772a: mov r14, rbx
    r14 = v2807;

    // 0x14016772d: xor r14, r11
    r14 = v2988;

    // 0x140167734: mov rcx, r14
    rcx = v3001;

    // 0x14016773b: mov rbx, r14
    rbx = v3001;

    // 0x140167742: shr rbx, cl
    rbx = v3016;

    // 0x14016775d: mov r14, r10
    r14 = v2990;

    // 0x140167760: xor r14, r8
    r14 = v3060;

    // 0x140167767: mov rcx, r14
    rcx = v3071;

    // 0x14016776e: mov r11, r14
    r11 = v3071;

    // 0x140167799: mov r15, r10
    r15 = v2990;

    // 0x14016779c: xor r15, r14
    r15 = v3128;

    // 0x1401677a3: mov rcx, r15
    rcx = v3139;

    // 0x1401677aa: mov rbx, r15
    rbx = v3139;

    // 0x1401677c8: mov r15, r10
    r15 = v2990;

    // 0x1401677cf: xor r15, r14
    r15 = v3186;

    // 0x1401677d6: mov rcx, r15
    rcx = v3208;

    // 0x1401677dd: mov rdx, r12
    rdx = v2673;

    // 0x1401677e0: mov r12, r15
    r12 = v3208;

    // 0x14016785d: mov r15, r10
    r15 = v2990;

    // 0x140167860: xor r15, r14
    r15 = v3377;

    // 0x140167867: mov rcx, r15
    rcx = v3388;

    // 0x14016786e: mov r12, r15
    r12 = v3388;

    // 0x14016787f: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x140167886: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x14016788e: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x140167899: mov r9, qword ptr [rdx + 0xe8]
    r9 = v2051;

    // 0x1401678a4: mov rax, qword ptr [rbp - 0x10]
    rax = v2892;

    // 0x1401678d1: mov r10, rcx
    r10 = v3523;

    // 0x1401678f1: mov r11, r9
    r11 = v3467;

    // 0x1401678f4: xor r11, r8
    r11 = t1;

    // 0x1401678f7: imul r11, r8
    r11 = t2;

    // 0x1401678fb: mov rcx, r11
    rcx = v3559;

    // 0x1401678fe: shr rcx, 0x3c
    rcx = t3;

    // 0x140167902: mov rsi, r11
    rsi = v3559;

    // 0x140167905: shr rsi, 0x20
    rsi = t4;

    // 0x140167909: shr rsi, cl
    rsi = t5;

    // 0x140167916: mov r14, r9
    r14 = v3467;

    // 0x140167919: xor r14, rbx
    r14 = t6;

    // 0x14016791c: imul r14, rbx
    r14 = t7;

    // 0x140167920: mov rcx, r14
    rcx = v3599;

    // 0x140167923: shr rcx, 0x3c
    rcx = t8;

    // 0x140167927: mov r15, r14
    r15 = v3599;

    // 0x14016792a: shr r15, 0x20
    r15 = t9;

    // 0x14016792e: shr r15, cl
    r15 = t10;

    // 0x140167931: xor rsi, r11
    rsi = t11;

    // 0x140167934: imul rsi, r8
    rsi = t12;

    // 0x140167938: xor r15, r14
    r15 = t13;

    // 0x14016793b: imul r15, rbx
    r15 = t14;

    // 0x14016793f: xor r15, rsi
    r15 = t15;

    // 0x14016794c: xor r8, r15
    r8 = t16;

    // 0x140167959: mov rbx, r9
    rbx = v3467;

    // 0x14016795c: xor rbx, r11
    rbx = t17;

    // 0x14016795f: imul rbx, r11
    rbx = t18;

    // 0x140167963: mov rcx, rbx
    rcx = v3677;

    // 0x140167966: shr rcx, 0x3c
    rcx = t19;

    // 0x14016796a: mov r14, rbx
    r14 = v3677;

    // 0x14016796d: shr r14, 0x20
    r14 = t20;

    // 0x140167971: shr r14, cl
    r14 = t21;

    // 0x140167974: xor r14, rbx
    r14 = t22;

    // 0x140167977: imul r14, r11
    r14 = t23;

    // 0x14016797b: xor r14, rsi
    r14 = t24;

    // 0x140167988: xor rcx, r14
    rcx = t25;

    // 0x1401679a1: sub r11, r10
    r11 = v3753;

    // 0x1401679a8: or rcx, r8
    rcx = t26;

    // 0x1401679ab: sete bl
    rbx = t27;

    // 0x1401679bc: mov r14, r9
    r14 = v3467;

    // 0x1401679bf: xor r14, r8
    r14 = t28;

    // 0x1401679c2: imul r14, r8
    r14 = t29;

    // 0x1401679c6: mov rcx, r14
    rcx = v3798;

    // 0x1401679c9: shr rcx, 0x3c
    rcx = t30;

    // 0x1401679cd: mov r15, r14
    r15 = v3798;

    // 0x1401679d0: shr r15, 0x20
    r15 = t31;

    // 0x1401679d4: shr r15, cl
    r15 = t32;

    // 0x1401679d7: xor r15, r14
    r15 = t33;

    // 0x1401679da: imul r15, r8
    r15 = t34;

    // 0x1401679e1: xor r15, rsi
    r15 = t35;

    // 0x1401679f3: sete al
    rax = t36;

    // 0x140167a00: xor r9, rbx
    r9 = t37;

    // 0x140167a03: imul r9, rbx
    r9 = t38;

    // 0x140167a07: mov rcx, r9
    rcx = v3880;

    // 0x140167a0a: shr rcx, 0x3c
    rcx = t39;

    // 0x140167a0e: mov rdx, r9
    rdx = v3880;

    // 0x140167a11: shr rdx, 0x20
    rdx = t40;

    // 0x140167a15: shr rdx, cl
    rdx = t41;

    // 0x140167a25: xor rdx, r9
    rdx = t42;

    // 0x140167a28: imul rdx, rbx
    rdx = t43;

    // 0x140167a2c: xor rdx, rsi
    rdx = t44;

    // 0x140167a2f: sub rdx, r10
    rdx = v3940;

    // 0x140167a3a: mov rcx, rdx
    rcx = v3947;

    // 0x140167a3d: sub rcx, r11
    rcx = v3977;

    // 0x140167a4a: add rdx, rcx
    rdx = t45;

    // 0x140167a51: mov r12, rdx
    r12 = v3997;

    // 0x140167a7a: mov r9, qword ptr [rbp - 0x30]
    r9 = v2990;

    // 0x140167a7e: mov rbx, r9
    rbx = v4046;

    // 0x140167a81: xor rbx, rdi
    rbx = v4044;

    // 0x140167a88: mov rcx, rbx
    rcx = v4057;

    // 0x140167a8f: mov rsi, rbx
    rsi = v4057;

    // 0x140167a99: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3327;

    // 0x140167aa1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3290;

    // 0x140167aa9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3030;

    // 0x140167aad: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3346;

    // 0x140167ac6: mov rdi, r9
    rdi = v4046;

    // 0x140167ac9: mov rbx, r9
    rbx = v4046;

    // 0x140167acc: xor rdi, rdx
    rdi = v4129;

    // 0x140167ad3: mov rcx, rdi
    rcx = v4142;

    // 0x140167ada: mov rax, rdi
    rax = v4142;

    // 0x140167af8: mov rdi, r9
    rdi = v4046;

    // 0x140167afb: xor rdi, rdx
    rdi = v4189;

    // 0x140167b02: mov rcx, rdi
    rcx = v4200;

    // 0x140167b09: mov r9, rdi
    r9 = v4200;

    // 0x140167b49: add r14, r12
    r14 = v4001;

    // 0x140167b56: sub r10, r14
    r10 = v4297;

    // 0x140167b6d: mov rdi, rbx
    rdi = v4133;

    // 0x140167b70: xor rbx, rsi
    rbx = v4320;

    // 0x140167b77: mov rcx, rbx
    rcx = v4331;

    // 0x140167b7e: mov r13, rbx
    r13 = v4331;

    // 0x140167ba7: mov r8, rdx
    r8 = v4402;

    // 0x140167bb4: mov rsi, rdi
    rsi = v4322;

    // 0x140167bb7: xor rsi, rdx
    rsi = v4406;

    // 0x140167bbe: mov rcx, rsi
    rcx = v4417;

    // 0x140167bc5: mov r13, rsi
    r13 = v4417;

    // 0x140167bd6: mov rdi, r8
    rdi = v4448;

    // 0x140167be7: sub r13, r14
    r13 = v4479;

    // 0x140167bea: sub r13, r10
    r13 = v4486;

    // 0x140167bf7: mov r8, qword ptr [rbp - 0x38]
    r8 = v3441;

    // 0x140167bfb: mov rbx, r8
    rbx = v4504;

    // 0x140167bfe: xor rbx, rax
    rbx = t46;

    // 0x140167c01: imul rbx, rax
    rbx = t47;

    // 0x140167c05: mov rcx, rbx
    rcx = v4515;

    // 0x140167c08: shr rcx, 0x3c
    rcx = t48;

    // 0x140167c0c: mov rdx, rbx
    rdx = v4515;

    // 0x140167c0f: shr rdx, 0x20
    rdx = t49;

    // 0x140167c13: shr rdx, cl
    rdx = t50;

    // 0x140167c2f: add rcx, r14
    rcx = v4289;

    // 0x140167c3c: sub r13, rcx
    r13 = v4579;

    // 0x140167c3f: xor rdx, rbx
    rdx = t51;

    // 0x140167c42: imul rdx, rax
    rdx = t52;

    // 0x140167c46: mov rbx, r8
    rbx = v4504;

    // 0x140167c53: xor rbx, r15
    rbx = t53;

    // 0x140167c56: imul rbx, r15
    rbx = t54;

    // 0x140167c5a: mov rcx, rbx
    rcx = v4611;

    // 0x140167c5d: shr rcx, 0x3c
    rcx = t55;

    // 0x140167c61: mov rsi, rbx
    rsi = v4611;

    // 0x140167c64: shr rsi, 0x20
    rsi = t56;

    // 0x140167c68: shr rsi, cl
    rsi = t57;

    // 0x140167c6b: xor rsi, rbx
    rsi = t58;

    // 0x140167c6e: imul rsi, r15
    rsi = t59;

    // 0x140167c72: xor rdx, rsi
    rdx = t60;

    // 0x140167c75: mov rax, r8
    rax = v4504;

    // 0x140167c82: xor rax, r15
    rax = t61;

    // 0x140167c85: imul rax, r15
    rax = t62;

    // 0x140167c89: mov rcx, rax
    rcx = v4669;

    // 0x140167c8c: shr rcx, 0x3c
    rcx = t63;

    // 0x140167c90: mov rbx, rax
    rbx = v4669;

    // 0x140167c93: shr rbx, 0x20
    rbx = t64;

    // 0x140167c97: shr rbx, cl
    rbx = t65;

    // 0x140167ca4: xor rcx, rdx
    rcx = t66;

    // 0x140167ca7: xor rbx, rax
    rbx = t67;

    // 0x140167caa: imul rbx, r15
    rbx = t68;

    // 0x140167cae: xor rbx, rsi
    rbx = t69;

    // 0x140167cbb: xor rax, rbx
    rax = t70;

    // 0x140167cbe: mov r12, qword ptr [rbp - 0x60]
    r12 = v2809;

    // 0x140167cc5: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2842;

    // 0x140167cd7: or rax, rcx
    rax = t71;

    // 0x140167cda: sete bl
    rbx = t72;

    // 0x140167cdd: mov r15, r8
    r15 = v4504;

    // 0x140167cea: xor r15, rdx
    r15 = t73;

    // 0x140167ced: imul r15, rdx
    r15 = t74;

    // 0x140167cf1: mov rcx, r15
    rcx = v4784;

    // 0x140167cf4: shr rcx, 0x3c
    rcx = t75;

    // 0x140167cf8: mov rax, r15
    rax = v4784;

    // 0x140167cfb: shr rax, 0x20
    rax = t76;

    // 0x140167cff: shr rax, cl
    rax = t77;

    // 0x140167d02: and bl, dil
    rbx = t78;

    // 0x140167d05: xor rax, r15
    rax = t79;

    // 0x140167d08: imul rax, rdx
    rax = t80;

    // 0x140167d0c: xor rax, rsi
    rax = t81;

    // 0x140167d1f: sete r15b
    r15 = t82;

    // 0x140167d2d: xor r8, rdi
    r8 = t83;

    // 0x140167d30: imul r8, rdi
    r8 = t84;

    // 0x140167d34: mov rcx, r8
    rcx = v4866;

    // 0x140167d37: shr rcx, 0x3c
    rcx = t85;

    // 0x140167d3b: mov rdx, r8
    rdx = v4866;

    // 0x140167d3e: shr rdx, 0x20
    rdx = t86;

    // 0x140167d42: shr rdx, cl
    rdx = t87;

    // 0x140167d4b: xor rdx, r8
    rdx = t88;

    // 0x140167d4e: imul rdx, rdi
    rdx = t89;

    // 0x140167d52: xor rdx, rsi
    rdx = t90;

    // 0x140167d55: mov rax, rdx
    rax = v4915;

    // 0x140167d58: sub rax, r14
    rax = v4922;

    // 0x140167d5b: sub rax, r10
    rax = v4924;

    // 0x140167d5e: sub rax, r9
    rax = v4932;

    // 0x140167d61: sub rax, r13
    rax = v4940;

    // 0x140167d6e: add rcx, rax
    rcx = t91;

    // 0x140167d71: mov rax, qword ptr [rbp - 0x40]
    rax = v3428;

    // 0x140167d75: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3527;

    // 0x140167d79: lea rdi, [rsi + rax]
    rdi = v4966;

    // 0x140167d7d: add r11, rdi
    r11 = v4970;

    // 0x140167d80: add r11, qword ptr [rbp - 0x70]
    r11 = v4972;

    // 0x140167d84: add r11, qword ptr [rbp - 0x58]
    r11 = v4980;

    // 0x140167d88: add r11, r13
    r11 = v4988;

    // 0x140167d9c: add r11, rcx
    r11 = v5010;

    // 0x140167da9: mov rax, qword ptr [rbp - 0x90]
    rax = v3454;

    // 0x140167db0: mov rcx, rax
    rcx = v5028;

    // 0x140167db3: or rcx, rsi
    rcx = t92;

    // 0x140167db6: add rsi, rax
    rsi = t93;

    // 0x140167db9: mov r8, rsi
    r8 = v5039;

    // 0x140167dbc: sub rsi, rcx
    rsi = t94;

    // 0x140167dc9: mov rbx, rax
    rbx = v5028;

    // 0x140167dcc: and rbx, r9
    rbx = t95;

    // 0x140167dcf: and r8, r9
    r8 = t96;

    // 0x140167dd7: seta cl
    rcx = t97;

    // 0x140167dda: and rsi, r9
    rsi = t98;

    // 0x140167de0: sbb ecx, 0
    rcx = t99;

    // 0x140167de3: shl rcx, 0x25
    rcx = t100;

    // 0x140167de7: or rcx, rsi
    rcx = t101;

    // 0x140167dea: mov r8, r12
    r8 = v4734;

    // 0x140167df5: mov r10, qword ptr [rbp - 0x38]
    r10 = v3441;

    // 0x140167df9: mov r12, r10
    r12 = v5143;

    // 0x140167dfc: sub r12, rcx
    r12 = t102;

    // 0x140167e07: or r9, r15
    r9 = v5157;

    // 0x140167e0a: imul r12, r9
    r12 = v5147;

    // 0x140167e0e: add r12, rcx
    r12 = t103;

    // 0x140167e1b: mov rcx, r8
    rcx = v5130;

    // 0x140167e2e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3221;

    // 0x140167e3e: mov r8, rax
    r8 = v5028;

    // 0x140167e41: shr r8, cl
    r8 = t104;

    // 0x140167e48: sub rax, r8
    rax = t105;

    // 0x140167e4b: imul rax, r9
    rax = v5251;

    // 0x140167e4f: add rax, r8
    rax = t106;

    // 0x140167e56: mov ecx, r10d
    rcx = t107;

    // 0x140167e59: mov r8, qword ptr [rbp - 0x80]
    r8 = v3467;

    // 0x140167e5d: sub r8, rcx
    r8 = t108;

    // 0x140167e60: imul r8, r9
    r8 = v5287;

    // 0x140167e64: add r8, rcx
    r8 = t109;

    // 0x140167e6e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2990;

    // 0x140167e86: imul rcx, r9
    rcx = v5330;

    // 0x140167e95: mov r12, r14
    r12 = v5203;

    // 0x140167eaf: sub r9, qword ptr [rbp - 0x10]
    r9 = v5381;

    // 0x140167eb3: mov rax, qword ptr [rbp - 0x98]
    rax = v3735;

    // 0x140167ebe: mov r8, qword ptr [rbp - 0x68]
    r8 = v3947;

    // 0x140167ec2: sub r8, r9
    r8 = v5397;

    // 0x140167ecf: add rbx, r8
    rbx = t110;

    // 0x140167ed2: mov r8, qword ptr [rbp - 0x88]
    r8 = v3911;

    // 0x140167edd: or r8, rax
    r8 = v5391;

    // 0x140167ee0: add rdx, qword ptr [rbp - 0x40]
    rdx = t111;

    // 0x140167ee8: sub rdx, rsi
    rdx = t112;

    // 0x140167eeb: sub rdx, rcx
    rdx = v5442;

    // 0x140167ef8: add r10, rdx
    r10 = t113;

    // 0x140167efb: add rcx, rsi
    rcx = v5187;

    // 0x140167f0f: add rdx, r10
    rdx = v5478;

    // 0x140167f19: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2794;

    // 0x140167f23: add rdi, r9
    rdi = v5511;

    // 0x140167f33: add rcx, rbx
    rcx = v5529;

    // 0x140167f3d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4448;

    // 0x140167f41: or rsi, qword ptr [rbp - 0x28]
    rsi = v4274;

    // 0x140167f6b: add rdx, r8
    rdx = v5577;

    // 0x140167f72: sub r8, rdx
    r8 = v5573;

    // 0x140167f7f: add rsi, r8
    rsi = v5599;

    // 0x140167f87: sub r8, rsi
    r8 = v5591;

    // 0x140167f8a: lea rax, [r8 + r13]
    rax = v5008;

    // 0x140167f98: add rcx, r10
    rcx = v5509;

    // 0x140167f9b: add rcx, rdx
    rcx = v5635;

    // 0x140167f9e: add rcx, rsi
    rcx = v5643;

    // 0x140167fa1: add rcx, rax
    rcx = v5651;

    // 0x140167fbb: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5490;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5537;

    // 0x14038d534: mov rsp, r12
    rsp = v5361;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;
    zmm0 = t121;
    zmm0 = t122;
    zmm0 = t123;

    // 0x14038d56b: mov r12, rsp
    r12 = v6505;

    // 0x14016762c: mov rbp, rsp
    rbp = v6597;

    // 0x140167655: mov r13, qword ptr [r12 + 0x198]
    r13 = v6558;

    // 0x1401676e0: mov r9, rdx
    r9 = v6757;

    // 0x14016771a: mov r15, rcx
    r15 = v6805;

    // 0x140167727: mov r10, rbx
    r10 = v6634;

    // 0x14016772a: mov r14, rbx
    r14 = v6634;

    // 0x14016772d: xor r14, r11
    r14 = v6815;

    // 0x140167734: mov rcx, r14
    rcx = v6828;

    // 0x14016773b: mov rbx, r14
    rbx = v6828;

    // 0x140167742: shr rbx, cl
    rbx = v6843;

    // 0x14016775d: mov r14, r10
    r14 = v6817;

    // 0x140167760: xor r14, r8
    r14 = v6887;

    // 0x140167767: mov rcx, r14
    rcx = v6898;

    // 0x14016776e: mov r11, r14
    r11 = v6898;

    // 0x140167799: mov r15, r10
    r15 = v6817;

    // 0x14016779c: xor r15, r14
    r15 = v6955;

    // 0x1401677a3: mov rcx, r15
    rcx = v6966;

    // 0x1401677aa: mov rbx, r15
    rbx = v6966;

    // 0x1401677c8: mov r15, r10
    r15 = v6817;

    // 0x1401677cf: xor r15, r14
    r15 = v7013;

    // 0x1401677d6: mov rcx, r15
    rcx = v7035;

    // 0x1401677dd: mov rdx, r12
    rdx = v6514;

    // 0x1401677e0: mov r12, r15
    r12 = v7035;

    // 0x14016785d: mov r15, r10
    r15 = v6817;

    // 0x140167860: xor r15, r14
    r15 = v7204;

    // 0x140167867: mov rcx, r15
    rcx = v7215;

    // 0x14016786e: mov r12, r15
    r12 = v7215;

    // 0x14016787f: mov rcx, qword ptr [rdx]
    rcx = v6537;

    // 0x140167886: mov rcx, qword ptr [rdx + 8]
    rcx = v5175;

    // 0x14016788e: mov rcx, qword ptr [rdx + 0x30]
    rcx = v5263;

    // 0x140167899: mov r9, qword ptr [rdx + 0xe8]
    r9 = v5299;

    // 0x1401678a4: mov rax, qword ptr [rbp - 0x10]
    rax = v6719;

    // 0x1401678d1: mov r10, rcx
    r10 = v7350;

    // 0x1401678f1: mov r11, r9
    r11 = v7294;

    // 0x1401678f4: xor r11, r8
    r11 = t124;

    // 0x1401678f7: imul r11, r8
    r11 = t125;

    // 0x1401678fb: mov rcx, r11
    rcx = v7386;

    // 0x1401678fe: shr rcx, 0x3c
    rcx = t126;

    // 0x140167902: mov rsi, r11
    rsi = v7386;

    // 0x140167905: shr rsi, 0x20
    rsi = t127;

    // 0x140167909: shr rsi, cl
    rsi = t128;

    // 0x140167916: mov r14, r9
    r14 = v7294;

    // 0x140167919: xor r14, rbx
    r14 = t129;

    // 0x14016791c: imul r14, rbx
    r14 = t130;

    // 0x140167920: mov rcx, r14
    rcx = v7426;

    // 0x140167923: shr rcx, 0x3c
    rcx = t131;

    // 0x140167927: mov r15, r14
    r15 = v7426;

    // 0x14016792a: shr r15, 0x20
    r15 = t132;

    // 0x14016792e: shr r15, cl
    r15 = t133;

    // 0x140167931: xor rsi, r11
    rsi = t134;

    // 0x140167934: imul rsi, r8
    rsi = t135;

    // 0x140167938: xor r15, r14
    r15 = t136;

    // 0x14016793b: imul r15, rbx
    r15 = t137;

    // 0x14016793f: xor r15, rsi
    r15 = t138;

    // 0x14016794c: xor r8, r15
    r8 = t139;

    // 0x140167959: mov rbx, r9
    rbx = v7294;

    // 0x14016795c: xor rbx, r11
    rbx = t140;

    // 0x14016795f: imul rbx, r11
    rbx = t141;

    // 0x140167963: mov rcx, rbx
    rcx = v7504;

    // 0x140167966: shr rcx, 0x3c
    rcx = t142;

    // 0x14016796a: mov r14, rbx
    r14 = v7504;

    // 0x14016796d: shr r14, 0x20
    r14 = t143;

    // 0x140167971: shr r14, cl
    r14 = t144;

    // 0x140167974: xor r14, rbx
    r14 = t145;

    // 0x140167977: imul r14, r11
    r14 = t146;

    // 0x14016797b: xor r14, rsi
    r14 = t147;

    // 0x140167988: xor rcx, r14
    rcx = t148;

    // 0x1401679a1: sub r11, r10
    r11 = v7580;

    // 0x1401679a4: imul r11, rax
    r11 = v7582;

    // 0x1401679a8: or rcx, r8
    rcx = t149;

    // 0x1401679ab: sete bl
    rbx = t150;

    // 0x1401679bc: mov r14, r9
    r14 = v7294;

    // 0x1401679bf: xor r14, r8
    r14 = t151;

    // 0x1401679c2: imul r14, r8
    r14 = t152;

    // 0x1401679c6: mov rcx, r14
    rcx = v7625;

    // 0x1401679c9: shr rcx, 0x3c
    rcx = t153;

    // 0x1401679cd: mov r15, r14
    r15 = v7625;

    // 0x1401679d0: shr r15, 0x20
    r15 = t154;

    // 0x1401679d4: shr r15, cl
    r15 = t155;

    // 0x1401679d7: xor r15, r14
    r15 = t156;

    // 0x1401679da: imul r15, r8
    r15 = t157;

    // 0x1401679de: and dil, bl
    rdi = t158;

    // 0x1401679e1: xor r15, rsi
    r15 = t159;

    // 0x1401679f3: sete al
    rax = t160;

    // 0x140167a00: xor r9, rbx
    r9 = t161;

    // 0x140167a03: imul r9, rbx
    r9 = t162;

    // 0x140167a07: mov rcx, r9
    rcx = v7707;

    // 0x140167a0a: shr rcx, 0x3c
    rcx = t163;

    // 0x140167a0e: mov rdx, r9
    rdx = v7707;

    // 0x140167a11: shr rdx, 0x20
    rdx = t164;

    // 0x140167a15: shr rdx, cl
    rdx = t165;

    // 0x140167a18: movzx ecx, dil
    rcx = t166;

    // 0x140167a1c: and eax, ecx
    rax = t167;

    // 0x140167a25: xor rdx, r9
    rdx = t168;

    // 0x140167a28: imul rdx, rbx
    rdx = t169;

    // 0x140167a2c: xor rdx, rsi
    rdx = t170;

    // 0x140167a2f: sub rdx, r10
    rdx = v7770;

    // 0x140167a3a: mov rcx, rdx
    rcx = v7777;

    // 0x140167a3d: sub rcx, r11
    rcx = t171;

    // 0x140167a4a: add rdx, rcx
    rdx = t172;

    // 0x140167a4d: imul rdx, rax
    rdx = t173;

    // 0x140167a51: mov r12, rdx
    r12 = v7827;

    // 0x140167a7a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6817;

    // 0x140167a7e: mov rbx, r9
    rbx = v7876;

    // 0x140167a81: xor rbx, rdi
    rbx = v7874;

    // 0x140167a88: mov rcx, rbx
    rcx = v7887;

    // 0x140167a8f: mov rsi, rbx
    rsi = v7887;

    // 0x140167a99: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7154;

    // 0x140167aa1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7117;

    // 0x140167aa9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6857;

    // 0x140167aad: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7173;

    // 0x140167ac6: mov rdi, r9
    rdi = v7876;

    // 0x140167ac9: mov rbx, r9
    rbx = v7876;

    // 0x140167acc: xor rdi, rdx
    rdi = v7959;

    // 0x140167ad3: mov rcx, rdi
    rcx = v7972;

    // 0x140167ada: mov rax, rdi
    rax = v7972;

    // 0x140167af8: mov rdi, r9
    rdi = v7876;

    // 0x140167afb: xor rdi, rdx
    rdi = v8019;

    // 0x140167b02: mov rcx, rdi
    rcx = v8030;

    // 0x140167b09: mov r9, rdi
    r9 = v8030;

    // 0x140167b45: lea r14, [r10 + r11]
    r14 = v7590;

    // 0x140167b49: add r14, r12
    r14 = t174;

    // 0x140167b56: sub r10, r14
    r10 = t175;

    // 0x140167b59: imul r10, rsi
    r10 = v8129;

    // 0x140167b6d: mov rdi, rbx
    rdi = v7963;

    // 0x140167b70: xor rbx, rsi
    rbx = v8150;

    // 0x140167b77: mov rcx, rbx
    rcx = v8161;

    // 0x140167b7e: mov r13, rbx
    r13 = v8161;

    // 0x140167ba7: mov r8, rdx
    r8 = v8232;

    // 0x140167bb4: mov rsi, rdi
    rsi = v8152;

    // 0x140167bb7: xor rsi, rdx
    rsi = v8236;

    // 0x140167bbe: mov rcx, rsi
    rcx = v8247;

    // 0x140167bc5: mov r13, rsi
    r13 = v8247;

    // 0x140167bd6: mov rdi, r8
    rdi = v8278;

    // 0x140167be7: sub r13, r14
    r13 = t176;

    // 0x140167bea: sub r13, r10
    r13 = t177;

    // 0x140167bf7: mov r8, qword ptr [rbp - 0x38]
    r8 = v7268;

    // 0x140167bfb: mov rbx, r8
    rbx = v8334;

    // 0x140167bfe: xor rbx, rax
    rbx = t178;

    // 0x140167c01: imul rbx, rax
    rbx = t179;

    // 0x140167c05: mov rcx, rbx
    rcx = v8345;

    // 0x140167c08: shr rcx, 0x3c
    rcx = t180;

    // 0x140167c0c: mov rdx, rbx
    rdx = v8345;

    // 0x140167c0f: shr rdx, 0x20
    rdx = t181;

    // 0x140167c13: shr rdx, cl
    rdx = t182;

    // 0x140167c20: add r9, r13
    r9 = t183;

    // 0x140167c27: lea rcx, [r10 + r9]
    rcx = v8137;

    // 0x140167c2f: add rcx, r14
    rcx = t184;

    // 0x140167c3c: sub r13, rcx
    r13 = t185;

    // 0x140167c3f: xor rdx, rbx
    rdx = t186;

    // 0x140167c42: imul rdx, rax
    rdx = t187;

    // 0x140167c46: mov rbx, r8
    rbx = v8334;

    // 0x140167c53: xor rbx, r15
    rbx = t188;

    // 0x140167c56: imul rbx, r15
    rbx = t189;

    // 0x140167c5a: mov rcx, rbx
    rcx = v8441;

    // 0x140167c5d: shr rcx, 0x3c
    rcx = t190;

    // 0x140167c61: mov rsi, rbx
    rsi = v8441;

    // 0x140167c64: shr rsi, 0x20
    rsi = t191;

    // 0x140167c68: shr rsi, cl
    rsi = t192;

    // 0x140167c6b: xor rsi, rbx
    rsi = t193;

    // 0x140167c6e: imul rsi, r15
    rsi = t194;

    // 0x140167c72: xor rdx, rsi
    rdx = t195;

    // 0x140167c75: mov rax, r8
    rax = v8334;

    // 0x140167c82: xor rax, r15
    rax = t196;

    // 0x140167c85: imul rax, r15
    rax = t197;

    // 0x140167c89: mov rcx, rax
    rcx = v8499;

    // 0x140167c8c: shr rcx, 0x3c
    rcx = t198;

    // 0x140167c90: mov rbx, rax
    rbx = v8499;

    // 0x140167c93: shr rbx, 0x20
    rbx = t199;

    // 0x140167c97: shr rbx, cl
    rbx = t200;

    // 0x140167ca4: xor rcx, rdx
    rcx = t201;

    // 0x140167ca7: xor rbx, rax
    rbx = t202;

    // 0x140167caa: imul rbx, r15
    rbx = t203;

    // 0x140167cae: xor rbx, rsi
    rbx = t204;

    // 0x140167cbb: xor rax, rbx
    rax = t205;

    // 0x140167cbe: mov r12, qword ptr [rbp - 0x60]
    r12 = v6636;

    // 0x140167cc5: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6669;

    // 0x140167cd7: or rax, rcx
    rax = t206;

    // 0x140167cda: sete bl
    rbx = t207;

    // 0x140167cdd: mov r15, r8
    r15 = v8334;

    // 0x140167cea: xor r15, rdx
    r15 = t208;

    // 0x140167ced: imul r15, rdx
    r15 = t209;

    // 0x140167cf1: mov rcx, r15
    rcx = v8614;

    // 0x140167cf4: shr rcx, 0x3c
    rcx = t210;

    // 0x140167cf8: mov rax, r15
    rax = v8614;

    // 0x140167cfb: shr rax, 0x20
    rax = t211;

    // 0x140167cff: shr rax, cl
    rax = t212;

    // 0x140167d02: and bl, dil
    rbx = t213;

    // 0x140167d05: xor rax, r15
    rax = t214;

    // 0x140167d08: imul rax, rdx
    rax = t215;

    // 0x140167d0c: xor rax, rsi
    rax = t216;

    // 0x140167d1f: sete r15b
    r15 = t217;

    // 0x140167d2d: xor r8, rdi
    r8 = t218;

    // 0x140167d30: imul r8, rdi
    r8 = t219;

    // 0x140167d34: mov rcx, r8
    rcx = v8696;

    // 0x140167d37: shr rcx, 0x3c
    rcx = t220;

    // 0x140167d3b: mov rdx, r8
    rdx = v8696;

    // 0x140167d3e: shr rdx, 0x20
    rdx = t221;

    // 0x140167d42: shr rdx, cl
    rdx = t222;

    // 0x140167d4b: xor rdx, r8
    rdx = t223;

    // 0x140167d4e: imul rdx, rdi
    rdx = t224;

    // 0x140167d52: xor rdx, rsi
    rdx = t225;

    // 0x140167d55: mov rax, rdx
    rax = v8745;

    // 0x140167d58: sub rax, r14
    rax = t226;

    // 0x140167d5b: sub rax, r10
    rax = t227;

    // 0x140167d5e: sub rax, r9
    rax = v8762;

    // 0x140167d61: sub rax, r13
    rax = v8770;

    // 0x140167d6e: add rcx, rax
    rcx = t228;

    // 0x140167d71: mov rax, qword ptr [rbp - 0x40]
    rax = v7255;

    // 0x140167d75: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7354;

    // 0x140167d79: lea rdi, [rsi + rax]
    rdi = v8796;

    // 0x140167d80: add r11, qword ptr [rbp - 0x70]
    r11 = t229;

    // 0x140167d84: add r11, qword ptr [rbp - 0x58]
    r11 = t230;

    // 0x140167d88: add r11, r13
    r11 = v8818;

    // 0x140167d99: add r11, r13
    r11 = t231;

    // 0x140167d9c: add r11, rcx
    r11 = v8840;

    // 0x140167da9: mov rax, qword ptr [rbp - 0x90]
    rax = v7281;

    // 0x140167db0: mov rcx, rax
    rcx = v8858;

    // 0x140167db3: or rcx, rsi
    rcx = t232;

    // 0x140167db6: add rsi, rax
    rsi = t233;

    // 0x140167db9: mov r8, rsi
    r8 = v8869;

    // 0x140167dbc: sub rsi, rcx
    rsi = t234;

    // 0x140167dc9: mov rbx, rax
    rbx = v8858;

    // 0x140167dcc: and rbx, r9
    rbx = t235;

    // 0x140167dcf: and r8, r9
    r8 = t236;

    // 0x140167dd7: seta cl
    rcx = t237;

    // 0x140167dda: and rsi, r9
    rsi = t238;

    // 0x140167de0: sbb ecx, 0
    rcx = t239;

    // 0x140167de3: shl rcx, 0x25
    rcx = t240;

    // 0x140167de7: or rcx, rsi
    rcx = t241;

    // 0x140167dea: mov r8, r12
    r8 = v8564;

    // 0x140167df5: mov r10, qword ptr [rbp - 0x38]
    r10 = v7268;

    // 0x140167df9: mov r12, r10
    r12 = v8973;

    // 0x140167dfc: sub r12, rcx
    r12 = t242;

    // 0x140167e07: or r9, r15
    r9 = v8987;

    // 0x140167e0a: imul r12, r9
    r12 = v8977;

    // 0x140167e0e: add r12, rcx
    r12 = t243;

    // 0x140167e1b: mov rcx, r8
    rcx = v8960;

    // 0x140167e2e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7048;

    // 0x140167e3e: mov r8, rax
    r8 = v8858;

    // 0x140167e41: shr r8, cl
    r8 = t244;

    // 0x140167e48: sub rax, r8
    rax = t245;

    // 0x140167e4b: imul rax, r9
    rax = v9081;

    // 0x140167e4f: add rax, r8
    rax = t246;

    // 0x140167e56: mov ecx, r10d
    rcx = t247;

    // 0x140167e59: mov r8, qword ptr [rbp - 0x80]
    r8 = v7294;

    // 0x140167e5d: sub r8, rcx
    r8 = t248;

    // 0x140167e60: imul r8, r9
    r8 = v9117;

    // 0x140167e64: add r8, rcx
    r8 = t249;

    // 0x140167e6e: mov r8, qword ptr [rbp - 0x30]
    r8 = v6817;

    // 0x140167e86: imul rcx, r9
    rcx = v9160;

    // 0x140167e95: mov r12, r14
    r12 = v9033;

    // 0x140167eaf: sub r9, qword ptr [rbp - 0x10]
    r9 = v9211;

    // 0x140167eb3: mov rax, qword ptr [rbp - 0x98]
    rax = v7562;

    // 0x140167eba: imul r9, rax
    r9 = v9213;

    // 0x140167ebe: mov r8, qword ptr [rbp - 0x68]
    r8 = v7777;

    // 0x140167ec2: sub r8, r9
    r8 = t250;

    // 0x140167ecf: add rbx, r8
    rbx = t251;

    // 0x140167ed2: mov r8, qword ptr [rbp - 0x88]
    r8 = v7741;

    // 0x140167ed9: imul rbx, r8
    rbx = t252;

    // 0x140167edd: or r8, rax
    r8 = t253;

    // 0x140167ee0: add rdx, qword ptr [rbp - 0x40]
    rdx = t254;

    // 0x140167ee4: imul rcx, r8
    rcx = t255;

    // 0x140167ee8: sub rdx, rsi
    rdx = t256;

    // 0x140167eeb: sub rdx, rcx
    rdx = t257;

    // 0x140167ef8: add r10, rdx
    r10 = t258;

    // 0x140167efb: add rcx, rsi
    rcx = t259;

    // 0x140167f08: add rdx, rcx
    rdx = t260;

    // 0x140167f0f: add rdx, r10
    rdx = v9308;

    // 0x140167f19: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6621;

    // 0x140167f33: add rcx, rbx
    rcx = t261;

    // 0x140167f3d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8278;

    // 0x140167f41: or rsi, qword ptr [rbp - 0x28]
    rsi = v8104;

    // 0x140167f4f: imul rcx, r8
    rcx = t262;

    // 0x140167f5d: imul r8, rax
    r8 = t263;

    // 0x140167f6b: add rdx, r8
    rdx = t264;

    // 0x140167f6e: imul rdx, rsi
    rdx = v9409;

    // 0x140167f72: sub r8, rdx
    r8 = t265;

    // 0x140167f7f: add rsi, r8
    rsi = t266;

    // 0x140167f87: sub r8, rsi
    r8 = v9421;

    // 0x140167f8a: lea rax, [r8 + r13]
    rax = t267;

    // 0x140167f8e: add rax, 0x18543
    rax = t268;

    // 0x140167f98: add rcx, r10
    rcx = t269;

    // 0x140167f9b: add rcx, rdx
    rcx = t270;

    // 0x140167f9e: add rcx, rsi
    rcx = v9473;

    // 0x140167fa1: add rcx, rax
    rcx = v9481;

    // 0x140167fae: add rax, rcx
    rax = t271;

    // 0x140167fb1: add rax, r11
    rax = t272;

    // 0x140167fbb: pop rbp
    rbp = v5693;

    // 0x1403e8f6e: mov rsp, r12
    rsp = v9191;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9005;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9093;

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
    r9 = v9129;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9172;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e8f7e: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403b00b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018a43a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018a44b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14016762b: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140167646: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x140167667: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x570c45d4528276b9;

    // 0x14016767a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x570c45d4528276ba;

    // 0x1401676bf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x140167748: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3030;

    // 0x1401677cb: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x14016780e: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2842;

    // 0x14016781a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3290;

    // 0x14016782b: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x9;
    *(uint8_t*)0x7fff001fed8e = 0x6e;
    *(uint8_t*)0x7fff001fed8d = 0x22;
    *(uint8_t*)0x7fff001fed8c = 0x37;
    *(uint8_t*)0x7fff001fed8b = 0xe2;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0x66;
    *(uint64_t*)0x7fff001fed88 = v3307;

    // 0x14016783f: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3327;

    // 0x140167847: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3346;

    // 0x140167878: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3221;

    // 0x140167882: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3428;

    // 0x14016788a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v3441;

    // 0x140167892: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t364;
    *(uint8_t*)0x7fff001feda6 = t365;
    *(uint8_t*)0x7fff001feda5 = t366;
    *(uint8_t*)0x7fff001feda4 = t367;
    *(uint8_t*)0x7fff001feda3 = t368;
    *(uint8_t*)0x7fff001feda2 = t369;
    *(uint8_t*)0x7fff001feda1 = t370;
    *(uint64_t*)0x7fff001feda0 = v3454;

    // 0x1401678a8: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fede0 = v3471;

    // 0x1401678c0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3d4507405ea54531;

    // 0x1401678e0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1a66d6184dc332e;

    // 0x140167990: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3735;

    // 0x1401679b8: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x1401679f0: cmp r15, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x140167a1e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3911;

    // 0x140167a32: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v3947;

    // 0x140167a36: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3527;

    // 0x140167a54: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3997;

    // 0x140167a65: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x140167a69: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x70188f477024863e;

    // 0x140167aa5: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fede0 = v4086;

    // 0x140167ab1: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fede0 = v4103;

    // 0x140167b41: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4274;

    // 0x140167ba1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x956dc27275547296;

    // 0x140167bd9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4448;

    // 0x140167c2b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4558;

    // 0x140167ccf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4747;

    // 0x140167d1c: cmp rax, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x140167dd4: cmp rbx, r8
    *(bytes<0>*)<sym> = t387;

    // 0x140167ddd: cmp r8, rsi
    *(bytes<0>*)<sym> = t388;

    // 0x140167de0: sbb ecx, 0
    *(bytes<0>*)<sym> = t389;

    // 0x140167e35: mov qword ptr [r14], r11
    *(uint64_t*)0x7fff001fee40 = v5018;

    // 0x140167e44: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v5175;

    // 0x140167e52: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v5263;

    // 0x140167e56: mov ecx, r10d
    *(bytes<0>*)<sym> = t404;

    // 0x140167e67: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v5299;

    // 0x140167e8e: mov qword ptr [r14 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5342;

    // 0x140167f12: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5490;

    // 0x140167f36: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5537;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5697;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t412;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v2625;
    *(uint8_t*)0x7fff001fefee = v2626;
    *(uint8_t*)0x7fff001fefed = v2627;
    *(uint8_t*)0x7fff001fefec = v2628;
    *(uint8_t*)0x7fff001fefeb = v2629;
    *(uint8_t*)0x7fff001fefea = v2630;
    *(uint8_t*)0x7fff001fefe9 = v2631;
    *(uint128_t*)0x7fff001fefe8 = v5783;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t413;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5844;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t414;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5935;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t415;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v5996;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t416;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5351;
    *(uint8_t*)0x7fff001fef6e = v5352;
    *(uint8_t*)0x7fff001fef6d = v5353;
    *(uint8_t*)0x7fff001fef6c = v5354;
    *(uint8_t*)0x7fff001fef6b = v5355;
    *(uint8_t*)0x7fff001fef6a = v5356;
    *(uint8_t*)0x7fff001fef69 = v5357;
    *(uint128_t*)0x7fff001fef68 = v6027;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t417;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5308;
    *(uint8_t*)0x7fff001fef66 = v5309;
    *(uint8_t*)0x7fff001fef65 = v5310;
    *(uint8_t*)0x7fff001fef64 = v5311;
    *(uint8_t*)0x7fff001fef63 = v5312;
    *(uint8_t*)0x7fff001fef62 = v5313;
    *(uint8_t*)0x7fff001fef61 = v5314;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6058;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6239;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t419;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6330;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t420;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5272;
    *(uint8_t*)0x7fff001feeae = v5273;
    *(uint8_t*)0x7fff001feead = v5274;
    *(uint8_t*)0x7fff001feeac = v5275;
    *(uint8_t*)0x7fff001feeab = v5276;
    *(uint8_t*)0x7fff001feeaa = v5277;
    *(uint8_t*)0x7fff001feea9 = v5278;
    *(uint128_t*)0x7fff001feea8 = v6391;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t421;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5241;
    *(uint8_t*)0x7fff001fee86 = v5242;
    *(uint8_t*)0x7fff001fee85 = v5243;
    *(uint8_t*)0x7fff001fee84 = v5244;
    *(uint8_t*)0x7fff001fee83 = v5245;
    *(uint8_t*)0x7fff001fee82 = v5246;
    *(uint8_t*)0x7fff001fee81 = v5247;
    *(uint8_t*)0x7fff001fee7f = v5206;
    *(uint8_t*)0x7fff001fee7e = v5207;
    *(uint8_t*)0x7fff001fee7d = v5208;
    *(uint8_t*)0x7fff001fee7c = v5209;
    *(uint8_t*)0x7fff001fee7b = v5210;
    *(uint8_t*)0x7fff001fee7a = v5211;
    *(uint8_t*)0x7fff001fee79 = v5212;
    *(uint128_t*)0x7fff001fee78 = v6482;

    // 0x1401dd969: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6537;

    // 0x1401dd97a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6558;

    // 0x14016762b: push rbp
    *(uint8_t*)0x7fff001fee67 = t422;
    *(uint8_t*)0x7fff001fee66 = t423;
    *(uint8_t*)0x7fff001fee65 = t424;
    *(uint8_t*)0x7fff001fee64 = t425;
    *(uint8_t*)0x7fff001fee63 = t426;
    *(uint8_t*)0x7fff001fee62 = t427;
    *(uint8_t*)0x7fff001fee61 = t428;
    *(uint64_t*)0x7fff001fee60 = v5693;

    // 0x140167646: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v6621;

    // 0x140167667: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf65d991ce920fca5;

    // 0x14016766a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee5f = 0x1;

    // 0x14016767a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf65d991ce920fca6;

    // 0x1401676bf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee50 = v6719;

    // 0x140167748: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee38 = v6857;

    // 0x1401677cb: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v6817;

    // 0x14016780e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6669;

    // 0x14016781a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee40 = v7117;

    // 0x14016782b: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fedbf = 0xe9;
    *(uint8_t*)0x7fff001fedbe = 0x80;
    *(uint8_t*)0x7fff001fedbd = 0x91;
    *(uint8_t*)0x7fff001fedbc = 0x8f;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0x90;
    *(uint8_t*)0x7fff001fedb9 = 0xe0;
    *(uint64_t*)0x7fff001fedb8 = v7134;

    // 0x14016783f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fee1f = 0xa8;
    *(uint8_t*)0x7fff001fee1e = 0xc1;
    *(uint8_t*)0x7fff001fee1d = 0x5c;
    *(uint8_t*)0x7fff001fee1c = 0x39;
    *(uint8_t*)0x7fff001fee1b = 0x6f;
    *(uint8_t*)0x7fff001fee1a = 0x1e;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v7154;

    // 0x140167847: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee48 = v7173;

    // 0x140167878: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7048;

    // 0x140167882: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = 0x43;
    *(uint8_t*)0x7fff001fee26 = 0xba;
    *(uint8_t*)0x7fff001fee25 = 0xaa;
    *(uint8_t*)0x7fff001fee24 = 0xd;
    *(uint8_t*)0x7fff001fee23 = 0x5f;
    *(uint8_t*)0x7fff001fee22 = 0x86;
    *(uint8_t*)0x7fff001fee21 = 0x5b;
    *(uint64_t*)0x7fff001fee20 = v7255;

    // 0x14016788a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee2f = t429;
    *(uint8_t*)0x7fff001fee2e = t430;
    *(uint8_t*)0x7fff001fee2d = t431;
    *(uint8_t*)0x7fff001fee2c = t432;
    *(uint8_t*)0x7fff001fee2b = t433;
    *(uint8_t*)0x7fff001fee2a = t434;
    *(uint8_t*)0x7fff001fee29 = t435;
    *(uint64_t*)0x7fff001fee28 = v7268;

    // 0x140167892: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v7281;

    // 0x1401678a8: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fee10 = v7298;

    // 0x1401678c0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3d4507405ea54531;

    // 0x1401678e0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x90f7c0aa1b7ab91a;

    // 0x140167990: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7562;

    // 0x1401679b8: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v7294;

    // 0x1401679f0: cmp r15, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x140167a18: movzx ecx, dil
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x140167a1c: and eax, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x140167a1e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = v7741;

    // 0x140167a32: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v7777;

    // 0x140167a36: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7354;

    // 0x140167a54: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v7827;

    // 0x140167a65: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee07 = 0xc9;
    *(uint8_t*)0x7fff001fee06 = 0x20;
    *(uint8_t*)0x7fff001fee05 = 0x4f;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0xf4;
    *(uint8_t*)0x7fff001fee02 = 0x85;
    *(uint8_t*)0x7fff001fee01 = 0xf7;
    *(uint64_t*)0x7fff001fee00 = v6636;

    // 0x140167a69: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf69e29006c30c2a;

    // 0x140167aa5: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fee10 = v7916;

    // 0x140167ab1: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fee17 = 0xcd;
    *(uint8_t*)0x7fff001fee16 = 0x79;
    *(uint8_t*)0x7fff001fee15 = 0xb;
    *(uint8_t*)0x7fff001fee14 = 0xc;
    *(uint8_t*)0x7fff001fee13 = 0x64;
    *(uint8_t*)0x7fff001fee12 = 0xd3;
    *(uint8_t*)0x7fff001fee11 = 0x4c;
    *(uint64_t*)0x7fff001fee10 = v7933;

    // 0x140167b41: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v8104;

    // 0x140167ba1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x956dc27275547296;

    // 0x140167bd9: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8278;

    // 0x140167c2b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v8388;

    // 0x140167ccf: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8577;

    // 0x140167d1c: cmp rax, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x140167dd4: cmp rbx, r8
    *(bytes<0>*)<sym> = t483;

    // 0x140167ddd: cmp r8, rsi
    *(bytes<0>*)<sym> = t484;

    // 0x140167de0: sbb ecx, 0
    *(bytes<0>*)<sym> = t485;

    // 0x140167e35: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee7f = t486;
    *(uint8_t*)0x7fff001fee7e = t487;
    *(uint8_t*)0x7fff001fee7d = t488;
    *(uint8_t*)0x7fff001fee7c = t489;
    *(uint8_t*)0x7fff001fee7b = t490;
    *(uint8_t*)0x7fff001fee7a = t491;
    *(uint8_t*)0x7fff001fee79 = t492;
    *(uint64_t*)0x7fff001fee78 = v8848;

    // 0x140167e44: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee87 = t493;
    *(uint8_t*)0x7fff001fee86 = t494;
    *(uint8_t*)0x7fff001fee85 = t495;
    *(uint8_t*)0x7fff001fee84 = t496;
    *(uint8_t*)0x7fff001fee83 = t497;
    *(uint8_t*)0x7fff001fee82 = t498;
    *(uint8_t*)0x7fff001fee81 = t499;
    *(uint64_t*)0x7fff001fee80 = v9005;

    // 0x140167e52: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001feeaf = t500;
    *(uint8_t*)0x7fff001feeae = t501;
    *(uint8_t*)0x7fff001feead = t502;
    *(uint8_t*)0x7fff001feeac = t503;
    *(uint8_t*)0x7fff001feeab = t504;
    *(uint8_t*)0x7fff001feeaa = t505;
    *(uint8_t*)0x7fff001feea9 = t506;
    *(uint64_t*)0x7fff001feea8 = v9093;

    // 0x140167e56: mov ecx, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x140167e67: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef67 = t508;
    *(uint8_t*)0x7fff001fef66 = t509;
    *(uint8_t*)0x7fff001fef65 = t510;
    *(uint8_t*)0x7fff001fef64 = t511;
    *(uint8_t*)0x7fff001fef63 = t512;
    *(uint8_t*)0x7fff001fef62 = t513;
    *(uint8_t*)0x7fff001fef61 = t514;
    *(uint64_t*)0x7fff001fef60 = v9129;

    // 0x140167e8e: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9172;

    // 0x140167f12: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t515;
    *(uint8_t*)0x7fff001ff016 = t516;
    *(uint8_t*)0x7fff001ff015 = t517;
    *(uint8_t*)0x7fff001ff014 = t518;
    *(uint8_t*)0x7fff001ff013 = t519;
    *(uint8_t*)0x7fff001ff012 = t520;
    *(uint8_t*)0x7fff001ff011 = t521;
    *(uint64_t*)0x7fff001ff010 = v9320;

    // 0x140167f36: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff01f = t522;
    *(uint8_t*)0x7fff001ff01e = t523;
    *(uint8_t*)0x7fff001ff01d = t524;
    *(uint8_t*)0x7fff001ff01c = t525;
    *(uint8_t*)0x7fff001ff01b = t526;
    *(uint8_t*)0x7fff001ff01a = t527;
    *(uint8_t*)0x7fff001ff019 = t528;
    *(uint64_t*)0x7fff001ff018 = v9367;

    // 0x1403e8f71: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x3e;
    *(uint8_t*)0x7fff001fee71 = 0x8f;
    *(uint64_t*)0x7fff001fee70 = 0x1403e8f76;
```
