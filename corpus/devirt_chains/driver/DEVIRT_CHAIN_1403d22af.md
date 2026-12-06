# Devirtualized pseudocode — chain driver_1403d22af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d22af` |
| seed | `0x71f5d2108beebf1` |
| insns_emulated | `2012` |
| expected_insns | `1951` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403aa5c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1753 |
| raw mem_writes | 2185 |
| stmts after lifting | 3938 |
| constant-only writes before fold | 2574 |
| constant-only writes after fold  | 2574 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 1862 |
| CSE duplicate RHS avoided | 17 |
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
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2805)
    t2 = (v2928 - v2805)
    t3 = (v2921 + v2930)
    t4 = (v2954 + v2946)
    t5 = (v3049 + v2930)
    t6 = (v3106 + v3087)
    t7 = (v4450 ^ v4448)
    t8 = (v4452 * v4448)
    t9 = (v4463 >> 0x3c)
   t10 = (v4472 >> 0x20)
   t11 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t12 = (v4490 ^ v4488)
   t13 = (v4492 * v4488)
   t14 = (v4503 >> 0x3c)
   t15 = (v4512 >> 0x20)
   t16 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t17 = (v4481 ^ v4459)
   t18 = (v4528 * v4448)
   t19 = (v4521 ^ v4499)
   t20 = (v4539 * v4488)
   t21 = (v4535 ^ v4546)
   t22 = (v4557 ^ v4550)
   t23 = (v4568 ^ v4566)
   t24 = (v4570 * v4566)
   t25 = (v4581 >> 0x3c)
   t26 = (v4590 >> 0x20)
   t27 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t28 = (v4599 ^ v4577)
   t29 = (v4606 * v4566)
   t30 = (v4613 ^ v4546)
   t31 = (v4624 ^ v4617)
   t32 = (v4626 | v4559)
   t33 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
   t34 = (v4689 ^ v4687)
   t35 = (v4691 * v4687)
   t36 = (v4702 >> 0x3c)
   t37 = (v4711 >> 0x20)
   t38 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t39 = (v4720 ^ v4698)
   t40 = (v4727 * v4687)
   t41 = (v4734 ^ v4546)
   t42 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t43 = (v3715 ^ v4775)
   t44 = (v4777 * v4775)
   t45 = (v4788 >> 0x3c)
   t46 = (v4797 >> 0x20)
   t47 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t48 = (v4806 ^ v4784)
   t49 = (v4831 * v4775)
   t50 = (v4838 ^ v4546)
   t51 = (v4878 + v4870)
   t52 = (v4902 ^ v4900)
   t53 = (v4904 * v4900)
   t54 = (v4915 >> 0x3c)
   t55 = (v4924 >> 0x20)
   t56 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t57 = (v4933 ^ v4911)
   t58 = (v4949 ^ v4947)
   t59 = (v4951 * v4947)
   t60 = (v4962 >> 0x3c)
   t61 = (v4971 >> 0x20)
   t62 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t63 = (v4940 * v4900)
   t64 = (v4980 ^ v4958)
   t65 = (v4991 * v4947)
   t66 = (v4998 ^ v4987)
   t67 = (v5011 ^ v5009)
   t68 = (v5013 * v5009)
   t69 = (v5024 >> 0x3c)
   t70 = (v5033 >> 0x20)
   t71 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
   t72 = (v5049 ^ v5002)
   t73 = (v5042 ^ v5020)
   t74 = (v5058 * v5009)
   t75 = (v5065 ^ v4987)
   t76 = (v5076 ^ v5069)
   t77 = (v5078 | v5051)
   t78 = concat(extract<63:8>(v5121), ((v5126 == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v5121), 0x0)
   t80 = (v5150 ^ v5137)
   t81 = (v5152 * v5137)
   t82 = (v5163 >> 0x3c)
   t83 = (v5172 >> 0x20)
   t84 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t85 = (v5181 ^ v5159)
   t86 = (v5188 * v5137)
   t87 = (v5195 ^ v4987)
   t88 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t89 = (v3730 ^ v5227)
   t90 = (v5229 * v5227)
   t91 = (v5240 >> 0x3c)
   t92 = (v5249 >> 0x20)
   t93 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t94 = (v5258 ^ v5236)
   t95 = (v5287 * v5227)
   t96 = (v5294 ^ v4987)
   t97 = (v5321 + v5313)
   t98 = (v5335 ^ v5331)
   t99 = (v5337 * v5331)
  t100 = (v5348 >> 0x3c)
  t101 = (v5357 >> 0x20)
  t102 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t103 = (v5375 ^ v5373)
  t104 = (v5377 * v5373)
  t105 = (v5388 >> 0x3c)
  t106 = (v5397 >> 0x20)
  t107 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t108 = (v5366 ^ v5344)
  t109 = (v5413 * v5331)
  t110 = (v5406 ^ v5384)
  t111 = (v5424 * v5373)
  t112 = (v5431 ^ v5420)
  t113 = (v5442 ^ v5435)
  t114 = (v5453 ^ v5451)
  t115 = (v5455 * v5451)
  t116 = (v5466 >> 0x3c)
  t117 = (v5475 >> 0x20)
  t118 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t119 = (v5484 ^ v5462)
  t120 = (v5491 * v5451)
  t121 = (v5498 ^ v5420)
  t122 = (v5509 ^ v5502)
  t123 = (v5520 ^ v5518)
  t124 = (v5524 * v5518)
  t125 = (v5535 >> 0x3c)
  t126 = (v5544 >> 0x20)
  t127 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t128 = (v5511 | v5444)
  t129 = (v5553 ^ v5531)
  t130 = (v5567 * v5518)
  t131 = (v5574 ^ v5420)
  t132 = (v5585 ^ v5578)
  t133 = (v5587 | v5560)
  t134 = concat(0x0, ((v5640 == 1) ? 0x1 : 0x0))
  t135 = (v5655 ^ v5653)
  t136 = (v5657 * v5653)
  t137 = (v5668 >> 0x3c)
  t138 = (v5677 >> 0x20)
  t139 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t140 = (v5686 ^ v5664)
  t141 = (v5693 * v5653)
  t142 = (v5700 ^ v5420)
  t143 = (v5743 + v5735)
  t144 = (v5858 - v5856)
  t145 = (v5817 ^ v3730)
  t146 = (v5868 - v5856)
  t147 = (v5875 - v5914)
  t148 = (v5860 - v5914)
  t149 = (v5914 + v5856)
  t150 = (v6171 - v5856)
  t151 = (v6181 + v5856)
  t152 = (v6067 + v4842)
  t153 = (v6410 + v6402)
  t154 = zext<?>(v6687)
  t155 = zext<?>(v6838)
  t156 = zext<?>(v6899)
  t157 = zext<?>(v6930)
  t158 = zext<?>(v6961)
  t159 = zext<?>(v7292)
  t160 = zext<?>(v7383)
  t161 = -(v11463)
  t162 = (v11516 - v11523)
  t163 = -(v11523)
  t164 = (v11599 & v11463)
  t165 = (v11601 + v11601)
  t166 = (v11463 + v11616)
  t167 = (v11618 - v11608)
  t168 = (v11620 & v11630)
  t169 = (v11639 >> 0x29)
  t170 = (v11648 >> 0x28)
  t171 = zext<?>(v11657)
  t172 = zext<?>(v11673)
  t173 = (v11622 & v11630)
  t174 = zext<?>(v11697)
  t175 = zext<?>(v11723)
  t176 = (v11724 << 0x29)
  t177 = (v11732 | v11682)
  t178 = (v11746 - v11748)
  t179 = -(v11748)
  t180 = (v12050 >> 0x7)
  t181 = (v12059 & v12052)
  t182 = zext<?>(v12068)
  t183 = zext<?>(v12071)
  t184 = zext<?>(v12079)
  t185 = (v12080 | v12061)
  t186 = (v12094 << 0x28)
  t187 = zext<?>(v12103)
  t188 = (v12104 << 0x21)
  t189 = (v12111 | v12096)
  t190 = (v12125 & v12118)
  t191 = (v12134 + v12118)
  t192 = (v12118 & v12134)
  t193 = (v12136 - v12145)
  t194 = (v12147 & v12157)
  t195 = (v12166 >> 0x29)
  t196 = (v12087 >> 0x1)
  t197 = zext<?>(v12182)
  t198 = zext<?>(v12185)
  t199 = zext<?>(v12201)
  t200 = (v12149 & v12157)
  t201 = zext<?>(v12225)
  t202 = (v12226 << 0x29)
  t203 = (v12234 | v12210)
  t204 = concat(extract<63:8>(v12127), 0xe8)
  t205 = concat(extract<63:8>(v12134), 0x1)
  t206 = concat(extract<63:8>(v12127), 0xe9)
  t207 = concat(extract<63:8>(v12186), 0x1)
  t208 = -(v12241)
  t209 = (v12321 + v12241)
  t210 = (v12398 - v12436)
  t211 = (v12438 + v12429)
  t212 = -(v12436)
  t213 = -(v11739)
  t214 = (v12676 + v11739)
  t215 = -(v12690)
  t216 = (v12702 + v12690)
  t217 = (v12727 - v12725)
  t218 = concat(extract<63:8>(v11739), 0xe8)
  t219 = concat(extract<63:8>(v11739), 0xe9)
  t220 = concat(extract<63:8>(v12714), 0x1)
  t221 = (v12909 + v12725)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2968)
  t307 = extract<55:48>(v2968)
  t308 = extract<47:40>(v2968)
  t309 = extract<39:32>(v2968)
  t310 = extract<31:24>(v2968)
  t311 = extract<23:16>(v2968)
  t312 = extract<15:8>(v2968)
  t313 = extract<63:56>(v3676)
  t314 = extract<55:48>(v3676)
  t315 = extract<47:40>(v3676)
  t316 = extract<39:32>(v3676)
  t317 = extract<31:24>(v3676)
  t318 = extract<23:16>(v3676)
  t319 = extract<15:8>(v3676)
  t320 = extract<63:56>(v3689)
  t321 = extract<55:48>(v3689)
  t322 = extract<47:40>(v3689)
  t323 = extract<39:32>(v3689)
  t324 = extract<31:24>(v3689)
  t325 = extract<23:16>(v3689)
  t326 = extract<15:8>(v3689)
  t327 = extract<63:56>(v3702)
  t328 = extract<55:48>(v3702)
  t329 = extract<47:40>(v3702)
  t330 = extract<39:32>(v3702)
  t331 = extract<31:24>(v3702)
  t332 = extract<23:16>(v3702)
  t333 = extract<15:8>(v3702)
  t334 = extract<63:56>(v3717)
  t335 = extract<55:48>(v3717)
  t336 = extract<47:40>(v3717)
  t337 = extract<39:32>(v3717)
  t338 = extract<31:24>(v3717)
  t339 = extract<23:16>(v3717)
  t340 = extract<15:8>(v3717)
  t341 = extract<63:56>(v3732)
  t342 = extract<55:48>(v3732)
  t343 = extract<47:40>(v3732)
  t344 = extract<39:32>(v3732)
  t345 = extract<31:24>(v3732)
  t346 = extract<23:16>(v3732)
  t347 = extract<15:8>(v3732)
  t348 = (v4745 - v4752)
  t349 = extract<63:56>(v4842)
  t350 = extract<55:48>(v4842)
  t351 = extract<47:40>(v4842)
  t352 = extract<39:32>(v4842)
  t353 = extract<31:24>(v4842)
  t354 = extract<23:16>(v4842)
  t355 = extract<15:8>(v4842)
  t356 = extract<63:56>(v3730)
  t357 = extract<55:48>(v3730)
  t358 = extract<47:40>(v3730)
  t359 = extract<39:32>(v3730)
  t360 = extract<31:24>(v3730)
  t361 = extract<23:16>(v3730)
  t362 = extract<15:8>(v3730)
  t363 = (v5199 - v5206)
  t364 = extract<63:56>(v5987)
  t365 = extract<55:48>(v5987)
  t366 = extract<47:40>(v5987)
  t367 = extract<39:32>(v5987)
  t368 = extract<31:24>(v5987)
  t369 = extract<23:16>(v5987)
  t370 = extract<15:8>(v5987)
  t371 = extract<63:56>(v6185)
  t372 = extract<55:48>(v6185)
  t373 = extract<47:40>(v6185)
  t374 = extract<39:32>(v6185)
  t375 = extract<31:24>(v6185)
  t376 = extract<23:16>(v6185)
  t377 = extract<15:8>(v6185)
  t378 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6341, v6342, v6343, v6344, v6345, v6346, v6347, v6348)
  t379 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t380 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t381 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6260, v6261, v6262, v6263, v6264, v6265, v6266, v6267)
  t382 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t383 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t384 = concat(v6003, v6004, v6005, v6006, v6007, v6008, v6009, v6010, v5992, v5993, v5994, v5995, v5996, v5997, v5998, v5999)
  t385 = extract<63:56>(v6597)
  t386 = extract<55:48>(v6597)
  t387 = extract<47:40>(v6597)
  t388 = extract<39:32>(v6597)
  t389 = extract<31:24>(v6597)
  t390 = extract<23:16>(v6597)
  t391 = extract<15:8>(v6597)
  t392 = extract<63:56>(v7533)
  t393 = extract<55:48>(v7533)
  t394 = extract<47:40>(v7533)
  t395 = extract<39:32>(v7533)
  t396 = extract<31:24>(v7533)
  t397 = extract<23:16>(v7533)
  t398 = extract<15:8>(v7533)
  t399 = extract<63:56>(v7701)
  t400 = extract<55:48>(v7701)
  t401 = extract<47:40>(v7701)
  t402 = extract<39:32>(v7701)
  t403 = extract<31:24>(v7701)
  t404 = extract<23:16>(v7701)
  t405 = extract<15:8>(v7701)
  t406 = extract<63:56>(v7742)
  t407 = extract<55:48>(v7742)
  t408 = extract<47:40>(v7742)
  t409 = extract<39:32>(v7742)
  t410 = extract<31:24>(v7742)
  t411 = extract<23:16>(v7742)
  t412 = extract<15:8>(v7742)
  t413 = extract<63:56>(v7768)
  t414 = extract<55:48>(v7768)
  t415 = extract<47:40>(v7768)
  t416 = extract<39:32>(v7768)
  t417 = extract<31:24>(v7768)
  t418 = extract<23:16>(v7768)
  t419 = extract<15:8>(v7768)
  t420 = extract<63:56>(v7807)
  t421 = extract<55:48>(v7807)
  t422 = extract<47:40>(v7807)
  t423 = extract<39:32>(v7807)
  t424 = extract<31:24>(v7807)
  t425 = extract<23:16>(v7807)
  t426 = extract<15:8>(v7807)
  t427 = extract<63:56>(v11580)
  t428 = extract<55:48>(v11580)
  t429 = extract<47:40>(v11580)
  t430 = extract<39:32>(v11580)
  t431 = extract<31:24>(v11580)
  t432 = extract<23:16>(v11580)
  t433 = extract<15:8>(v11580)
  t434 = (extract<31:0>(v11650) & 0x2370f3)
  t435 = (v11632 - v11616)
  t436 = (extract<31:0>(v11641) + zext<?>(v11667))
  t437 = (v11632 - v11682)
  t438 = (v11673 - (v11657 + zext<?>(v11691)))
  t439 = (v11697 + 0x11b879)
  t440 = extract<31:0>(v12048)
  t441 = (v12068 & 0xfff80)
  t442 = (v12071 >> 0x7)
  t443 = (extract<31:0>(v12048) & 0x7f)
  t444 = extract<31:0>(v12168)
  t445 = (v12182 & extract<31:0>(v12175))
  t446 = (v12159 - v12127)
  t447 = ((extract<31:0>(v12168) + extract<31:0>(v12175)) + zext<?>(v12195))
  t448 = (v12159 - v12210)
  t449 = (v12201 - (v12185 + zext<?>(v12219)))
  t450 = extract<63:56>(v12325)
  t451 = extract<55:48>(v12325)
  t452 = extract<47:40>(v12325)
  t453 = extract<39:32>(v12325)
  t454 = extract<31:24>(v12325)
  t455 = extract<23:16>(v12325)
  t456 = extract<15:8>(v12325)
  t457 = extract<63:56>(v12770)
  t458 = extract<55:48>(v12770)
  t459 = extract<47:40>(v12770)
  t460 = extract<39:32>(v12770)
  t461 = extract<31:24>(v12770)
  t462 = extract<23:16>(v12770)
  t463 = extract<15:8>(v12770)
  t464 = extract<63:56>(v11830)
  t465 = extract<55:48>(v11830)
  t466 = extract<47:40>(v11830)
  t467 = extract<39:32>(v11830)
  t468 = extract<31:24>(v11830)
  t469 = extract<23:16>(v11830)
  t470 = extract<15:8>(v11830)
  t471 = extract<63:56>(v12805)
  t472 = extract<55:48>(v12805)
  t473 = extract<47:40>(v12805)
  t474 = extract<39:32>(v12805)
  t475 = extract<31:24>(v12805)
  t476 = extract<23:16>(v12805)
  t477 = extract<15:8>(v12805)
  t478 = extract<63:56>(v12510)
  t479 = extract<55:48>(v12510)
  t480 = extract<47:40>(v12510)
  t481 = extract<39:32>(v12510)
  t482 = extract<31:24>(v12510)
  t483 = extract<23:16>(v12510)
  t484 = extract<15:8>(v12510)
  t485 = extract<63:56>(v12688)
  t486 = extract<55:48>(v12688)
  t487 = extract<47:40>(v12688)
  t488 = extract<39:32>(v12688)
  t489 = extract<31:24>(v12688)
  t490 = extract<23:16>(v12688)
  t491 = extract<15:8>(v12688)
  t492 = extract<63:56>(v12714)
  t493 = extract<55:48>(v12714)
  t494 = extract<47:40>(v12714)
  t495 = extract<39:32>(v12714)
  t496 = extract<31:24>(v12714)
  t497 = extract<23:16>(v12714)
  t498 = extract<15:8>(v12714)
  t499 = extract<63:56>(v12913)
  t500 = extract<55:48>(v12913)
  t501 = extract<47:40>(v12913)
  t502 = extract<39:32>(v12913)
  t503 = extract<31:24>(v12913)
  t504 = extract<23:16>(v12913)
  t505 = extract<15:8>(v12913)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171c41a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141782735: mov rbp, rsp
    rbp = v2770;

    // 0x14178273f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14178274b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141782753: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141782778: mov rax, r15
    rax = v2839;

    // 0x14178277b: sub rax, rcx
    rax = t1;

    // 0x141782782: lea r10, [rax + rcx]
    r10 = v2805;

    // 0x1417827b0: mov rdi, rsi
    rdi = v2904;

    // 0x1417827c4: mov rsi, r9
    rsi = v2792;

    // 0x1417827c7: sub rsi, rcx
    rsi = t2;

    // 0x1417827ca: add rdx, rsi
    rdx = t3;

    // 0x1417827cd: sub rdx, rax
    rdx = v2938;

    // 0x1417827da: add rcx, rdx
    rcx = t4;

    // 0x1417827e1: add r10, rcx
    r10 = v2855;

    // 0x141782826: mov r10, r8
    r10 = v2807;

    // 0x14178282d: add rdx, rsi
    rdx = t5;

    // 0x141782830: sub rdx, rax
    rdx = v3069;

    // 0x141782833: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14178283b: sub rdx, rcx
    rdx = v3077;

    // 0x14178284c: add r12, rdx
    r12 = t6;

    // 0x14178284f: mov rdx, rax
    rdx = v3085;

    // 0x141782886: add r9, rcx
    r9 = v3138;

    // 0x1417828c2: mov rax, r9
    rax = v3157;

    // 0x1417828c9: mov r11, r9
    r11 = v3157;

    // 0x141782910: mov r13, r9
    r13 = v3157;

    // 0x141782983: mov rax, rcx
    rax = v3529;

    // 0x141782996: mov r11, qword ptr [rbp - 0x28]
    r11 = v2904;

    // 0x1417829a8: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x1417829af: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1417829b3: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x1417829c4: sub rax, rcx
    rax = v3607;

    // 0x1417829d4: add rcx, r8
    rcx = v3171;

    // 0x1417829e9: add rsi, rdx
    rsi = v3651;

    // 0x1417829ec: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1417829f3: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x1417829fe: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141782a09: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x141782a14: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141782a1b: mov rdx, qword ptr [r9 + 0x150]
    rdx = v2403;

    // 0x141782a29: mov r13, qword ptr [r9 + 0x158]
    r13 = v2059;

    // 0x141782a30: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x141782a3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2968;

    // 0x141782a53: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x141782a5a: mov rdx, r15
    rdx = v3769;

    // 0x141782a6d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2826;

    // 0x141782a78: add rcx, rsi
    rcx = v3803;

    // 0x141782a9d: mov rdx, r15
    rdx = v3769;

    // 0x141782ab7: add rcx, rsi
    rcx = v3867;

    // 0x141782adc: mov rdx, r15
    rdx = v3769;

    // 0x141782af6: add rcx, rsi
    rcx = v3931;

    // 0x141782b1b: mov rdx, r15
    rdx = v3769;

    // 0x141782b35: add rcx, rsi
    rcx = v3995;

    // 0x141782b71: add rcx, rdx
    rcx = v4053;

    // 0x141782b8c: mov rdi, rcx
    rdi = v4075;

    // 0x141782b8f: mov r8, rcx
    r8 = v4075;

    // 0x141782b92: xor rdi, rdx
    rdi = v4077;

    // 0x141782b99: mov rcx, rdi
    rcx = v4090;

    // 0x141782ba0: mov rsi, rdi
    rsi = v4090;

    // 0x141782bb7: mov r9, r8
    r9 = v4081;

    // 0x141782bba: mov r10, r8
    r10 = v4081;

    // 0x141782bbd: xor r9, rdi
    r9 = v4126;

    // 0x141782bc4: mov rcx, r9
    rcx = v4139;

    // 0x141782bcb: mov r8, r9
    r8 = v4139;

    // 0x141782bed: mov r9, r10
    r9 = v4130;

    // 0x141782bf0: mov rbx, r10
    rbx = v4130;

    // 0x141782bf3: xor r9, rdx
    r9 = v4190;

    // 0x141782bfa: mov rcx, r9
    rcx = v4203;

    // 0x141782c01: mov r10, r9
    r10 = v4203;

    // 0x141782c39: mov r9, rbx
    r9 = v4194;

    // 0x141782c43: xor r9, rdx
    r9 = v4269;

    // 0x141782c4a: mov rcx, r9
    rcx = v4291;

    // 0x141782c51: mov r10, r9
    r10 = v4291;

    // 0x141782c84: mov r9, rbx
    r9 = v4194;

    // 0x141782c87: xor r9, r8
    r9 = v4363;

    // 0x141782c8e: mov rcx, r9
    rcx = v4374;

    // 0x141782c95: mov r10, r9
    r10 = v4374;

    // 0x141782cc4: mov rbx, rcx
    rbx = v4442;

    // 0x141782cd1: mov r8, rax
    r8 = v3715;

    // 0x141782cd4: xor r8, rdi
    r8 = t7;

    // 0x141782cd7: imul r8, rdi
    r8 = t8;

    // 0x141782cdb: mov rcx, r8
    rcx = v4459;

    // 0x141782cde: shr rcx, 0x3c
    rcx = t9;

    // 0x141782ce2: mov rdx, r8
    rdx = v4459;

    // 0x141782ce5: shr rdx, 0x20
    rdx = t10;

    // 0x141782ce9: shr rdx, cl
    rdx = t11;

    // 0x141782cf6: mov r10, rax
    r10 = v3715;

    // 0x141782cf9: xor r10, r9
    r10 = t12;

    // 0x141782cfc: imul r10, r9
    r10 = t13;

    // 0x141782d00: mov rcx, r10
    rcx = v4499;

    // 0x141782d03: shr rcx, 0x3c
    rcx = t14;

    // 0x141782d07: mov rsi, r10
    rsi = v4499;

    // 0x141782d0a: shr rsi, 0x20
    rsi = t15;

    // 0x141782d0e: shr rsi, cl
    rsi = t16;

    // 0x141782d11: xor rdx, r8
    rdx = t17;

    // 0x141782d14: imul rdx, rdi
    rdx = t18;

    // 0x141782d18: xor rsi, r10
    rsi = t19;

    // 0x141782d1b: imul rsi, r9
    rsi = t20;

    // 0x141782d1f: xor rdx, rsi
    rdx = t21;

    // 0x141782d2c: xor r8, rdx
    r8 = t22;

    // 0x141782d39: mov rdi, rax
    rdi = v3715;

    // 0x141782d3c: xor rdi, rdx
    rdi = t23;

    // 0x141782d3f: imul rdi, rdx
    rdi = t24;

    // 0x141782d43: mov rcx, rdi
    rcx = v4577;

    // 0x141782d46: shr rcx, 0x3c
    rcx = t25;

    // 0x141782d4a: mov r9, rdi
    r9 = v4577;

    // 0x141782d4d: shr r9, 0x20
    r9 = t26;

    // 0x141782d51: shr r9, cl
    r9 = t27;

    // 0x141782d54: xor r9, rdi
    r9 = t28;

    // 0x141782d57: imul r9, rdx
    r9 = t29;

    // 0x141782d5b: xor r9, rsi
    r9 = t30;

    // 0x141782d68: xor rcx, r9
    rcx = t31;

    // 0x141782d7f: sub rdi, rbx
    rdi = v4653;

    // 0x141782d8a: or rcx, r8
    rcx = t32;

    // 0x141782d8d: sete dl
    rdx = t33;

    // 0x141782d9a: mov r9, rax
    r9 = v3715;

    // 0x141782d9d: xor r9, r8
    r9 = t34;

    // 0x141782da0: imul r9, r8
    r9 = t35;

    // 0x141782da4: mov rcx, r9
    rcx = v4698;

    // 0x141782da7: shr rcx, 0x3c
    rcx = t36;

    // 0x141782dab: mov r10, r9
    r10 = v4698;

    // 0x141782dae: shr r10, 0x20
    r10 = t37;

    // 0x141782db2: shr r10, cl
    r10 = t38;

    // 0x141782db5: xor r10, r9
    r10 = t39;

    // 0x141782db8: imul r10, r8
    r10 = t40;

    // 0x141782dbf: xor r10, rsi
    r10 = t41;

    // 0x141782dd1: sete dl
    rdx = t42;

    // 0x141782dd4: mov r9, rdx
    r9 = v4769;

    // 0x141782de5: xor rax, r8
    rax = t43;

    // 0x141782de8: imul rax, r8
    rax = t44;

    // 0x141782dec: mov rcx, rax
    rcx = v4784;

    // 0x141782def: shr rcx, 0x3c
    rcx = t45;

    // 0x141782df3: mov r10, rax
    r10 = v4784;

    // 0x141782df6: shr r10, 0x20
    r10 = t46;

    // 0x141782dfa: shr r10, cl
    r10 = t47;

    // 0x141782e04: xor r10, rax
    r10 = t48;

    // 0x141782e07: imul r10, r8
    r10 = t49;

    // 0x141782e0b: xor r10, rsi
    r10 = t50;

    // 0x141782e12: add rdi, rbx
    rdi = v4446;

    // 0x141782e15: mov rax, r10
    rax = v4842;

    // 0x141782e18: sub rax, rdi
    rax = v4868;

    // 0x141782e25: add r8, rax
    r8 = t51;

    // 0x141782e2c: add r8, rdi
    r8 = v4860;

    // 0x141782e39: mov rsi, r13
    rsi = v3730;

    // 0x141782e3c: xor rsi, rdx
    rsi = t52;

    // 0x141782e3f: imul rsi, rdx
    rsi = t53;

    // 0x141782e43: mov rcx, rsi
    rcx = v4911;

    // 0x141782e46: shr rcx, 0x3c
    rcx = t54;

    // 0x141782e4a: mov rax, rsi
    rax = v4911;

    // 0x141782e4d: shr rax, 0x20
    rax = t55;

    // 0x141782e51: shr rax, cl
    rax = t56;

    // 0x141782e54: xor rax, rsi
    rax = t57;

    // 0x141782e61: mov r9, r13
    r9 = v3730;

    // 0x141782e64: xor r9, rdi
    r9 = t58;

    // 0x141782e67: imul r9, rdi
    r9 = t59;

    // 0x141782e6b: mov rcx, r9
    rcx = v4958;

    // 0x141782e6e: shr rcx, 0x3c
    rcx = t60;

    // 0x141782e72: mov rsi, r9
    rsi = v4958;

    // 0x141782e75: shr rsi, 0x20
    rsi = t61;

    // 0x141782e79: shr rsi, cl
    rsi = t62;

    // 0x141782e7c: imul rax, rdx
    rax = t63;

    // 0x141782e80: xor rsi, r9
    rsi = t64;

    // 0x141782e83: imul rsi, rdi
    rsi = t65;

    // 0x141782e87: xor rsi, rax
    rsi = t66;

    // 0x141782e94: mov rdi, r13
    rdi = v3730;

    // 0x141782e97: xor rdi, rdx
    rdi = t67;

    // 0x141782e9a: imul rdi, rdx
    rdi = t68;

    // 0x141782e9e: mov rcx, rdi
    rcx = v5020;

    // 0x141782ea1: shr rcx, 0x3c
    rcx = t69;

    // 0x141782ea5: mov r9, rdi
    r9 = v5020;

    // 0x141782ea8: shr r9, 0x20
    r9 = t70;

    // 0x141782eac: shr r9, cl
    r9 = t71;

    // 0x141782eb9: xor rcx, rsi
    rcx = t72;

    // 0x141782ebc: xor r9, rdi
    r9 = t73;

    // 0x141782ebf: imul r9, rdx
    r9 = t74;

    // 0x141782ec3: xor r9, rax
    r9 = t75;

    // 0x141782ed0: xor rdx, r9
    rdx = t76;

    // 0x141782ee3: sub rbx, r8
    rbx = v5094;

    // 0x141782ef2: or rdx, rcx
    rdx = t77;

    // 0x141782ef5: sete dl
    rdx = t78;

    // 0x141782ef8: and dl, r11b
    rdx = t79;

    // 0x141782f09: mov r9, r13
    r9 = v3730;

    // 0x141782f0c: xor r9, rsi
    r9 = t80;

    // 0x141782f0f: imul r9, rsi
    r9 = t81;

    // 0x141782f13: mov rcx, r9
    rcx = v5159;

    // 0x141782f16: shr rcx, 0x3c
    rcx = t82;

    // 0x141782f1a: mov r10, r9
    r10 = v5159;

    // 0x141782f1d: shr r10, 0x20
    r10 = t83;

    // 0x141782f21: shr r10, cl
    r10 = t84;

    // 0x141782f24: xor r10, r9
    r10 = t85;

    // 0x141782f27: imul r10, rsi
    r10 = t86;

    // 0x141782f2b: xor r10, rax
    r10 = t87;

    // 0x141782f3d: sete sil
    rsi = t88;

    // 0x141782f41: mov r11, rsi
    r11 = v5223;

    // 0x141782f4e: xor r13, rsi
    r13 = t89;

    // 0x141782f51: imul r13, rsi
    r13 = t90;

    // 0x141782f55: mov rcx, r13
    rcx = v5236;

    // 0x141782f58: shr rcx, 0x3c
    rcx = t91;

    // 0x141782f5c: mov r10, r13
    r10 = v5236;

    // 0x141782f5f: shr r10, 0x20
    r10 = t92;

    // 0x141782f63: shr r10, cl
    r10 = t93;

    // 0x141782f6c: mov r15, r11
    r15 = v5267;

    // 0x141782f73: xor r10, r13
    r10 = t94;

    // 0x141782f76: imul r10, rsi
    r10 = t95;

    // 0x141782f7a: xor r10, rax
    r10 = t96;

    // 0x141782f7d: sub r10, r8
    r10 = v5298;

    // 0x141782f80: sub r10, rbx
    r10 = v5305;

    // 0x141782f8d: add rdi, r10
    rdi = t97;

    // 0x141782f9a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141782f9e: mov rdx, rsi
    rdx = v5333;

    // 0x141782fa1: xor rdx, rax
    rdx = t98;

    // 0x141782fa4: imul rdx, rax
    rdx = t99;

    // 0x141782fa8: mov rcx, rdx
    rcx = v5344;

    // 0x141782fab: shr rcx, 0x3c
    rcx = t100;

    // 0x141782faf: mov r10, rdx
    r10 = v5344;

    // 0x141782fb2: shr r10, 0x20
    r10 = t101;

    // 0x141782fb6: shr r10, cl
    r10 = t102;

    // 0x141782fc3: mov r11, rsi
    r11 = v5333;

    // 0x141782fc6: xor r11, r9
    r11 = t103;

    // 0x141782fc9: imul r11, r9
    r11 = t104;

    // 0x141782fcd: mov rcx, r11
    rcx = v5384;

    // 0x141782fd0: shr rcx, 0x3c
    rcx = t105;

    // 0x141782fd4: mov r12, r11
    r12 = v5384;

    // 0x141782fd7: shr r12, 0x20
    r12 = t106;

    // 0x141782fdb: shr r12, cl
    r12 = t107;

    // 0x141782fde: xor r10, rdx
    r10 = t108;

    // 0x141782fe1: imul r10, rax
    r10 = t109;

    // 0x141782fe5: xor r12, r11
    r12 = t110;

    // 0x141782fe8: imul r12, r9
    r12 = t111;

    // 0x141782fec: xor r12, r10
    r12 = t112;

    // 0x141782ff9: xor rax, r12
    rax = t113;

    // 0x141783006: mov r9, rsi
    r9 = v5333;

    // 0x141783009: xor r9, rdx
    r9 = t114;

    // 0x14178300c: imul r9, rdx
    r9 = t115;

    // 0x141783010: mov rcx, r9
    rcx = v5462;

    // 0x141783013: shr rcx, 0x3c
    rcx = t116;

    // 0x141783017: mov r11, r9
    r11 = v5462;

    // 0x14178301a: shr r11, 0x20
    r11 = t117;

    // 0x14178301e: shr r11, cl
    r11 = t118;

    // 0x141783021: xor r11, r9
    r11 = t119;

    // 0x141783024: imul r11, rdx
    r11 = t120;

    // 0x141783028: xor r11, r10
    r11 = t121;

    // 0x141783035: xor r12, r11
    r12 = t122;

    // 0x141783042: mov r9, rsi
    r9 = v5333;

    // 0x141783045: mov r13, rsi
    r13 = v5333;

    // 0x141783048: xor r9, rdx
    r9 = t123;

    // 0x14178304b: imul r9, rdx
    r9 = t124;

    // 0x14178304f: mov rcx, r9
    rcx = v5531;

    // 0x141783052: shr rcx, 0x3c
    rcx = t125;

    // 0x141783056: mov r11, r9
    r11 = v5531;

    // 0x141783059: shr r11, 0x20
    r11 = t126;

    // 0x14178305d: shr r11, cl
    r11 = t127;

    // 0x141783060: or r12, rax
    r12 = t128;

    // 0x141783063: xor r11, r9
    r11 = t129;

    // 0x141783066: imul r11, rdx
    r11 = t130;

    // 0x14178306a: xor r11, r10
    r11 = t131;

    // 0x141783077: xor rcx, r11
    rcx = t132;

    // 0x14178307e: mov rax, qword ptr [rbp - 8]
    rax = v3034;

    // 0x14178308c: add rdx, r8
    rdx = v4892;

    // 0x141783099: sub rsi, rdx
    rsi = v5619;

    // 0x1417830a4: or rcx, r12
    rcx = t133;

    // 0x1417830ad: sete r11b
    r11 = t134;

    // 0x1417830be: mov rax, r13
    rax = v5522;

    // 0x1417830c1: xor rax, r12
    rax = t135;

    // 0x1417830c4: imul rax, r12
    rax = t136;

    // 0x1417830c8: mov rcx, rax
    rcx = v5664;

    // 0x1417830cb: shr rcx, 0x3c
    rcx = t137;

    // 0x1417830cf: mov r13, rax
    r13 = v5664;

    // 0x1417830d2: shr r13, 0x20
    r13 = t138;

    // 0x1417830d6: shr r13, cl
    r13 = t139;

    // 0x1417830d9: xor r13, rax
    r13 = t140;

    // 0x1417830dc: imul r13, r12
    r13 = t141;

    // 0x1417830e0: xor r13, r10
    r13 = t142;

    // 0x1417830e3: sub r13, r8
    r13 = v5704;

    // 0x1417830e6: sub r13, rbx
    r13 = v5711;

    // 0x1417830e9: sub r13, rdi
    r13 = v5719;

    // 0x1417830ec: sub r13, rsi
    r13 = v5727;

    // 0x1417830f9: add rax, r13
    rax = t143;

    // 0x1417830fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3663;

    // 0x141783100: add rdx, rbx
    rdx = v5753;

    // 0x141783103: add rdx, rsi
    rdx = v5755;

    // 0x141783117: add rcx, rax
    rcx = v5773;

    // 0x14178311a: mov r10, rcx
    r10 = v5785;

    // 0x141783145: mov rax, r14
    rax = v3575;

    // 0x14178315c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141783160: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3676;

    // 0x141783167: sub rdx, rsi
    rdx = t144;

    // 0x14178316a: xor rcx, qword ptr [rbp - 0x38]
    rcx = t145;

    // 0x14178316e: sub rcx, rsi
    rcx = t146;

    // 0x141783179: mov r8, qword ptr [rbp - 0x30]
    r8 = v2874;

    // 0x14178317d: or r8, rdi
    r8 = v5894;

    // 0x141783180: or r8, qword ptr [rbp - 0x10]
    r8 = v5896;

    // 0x141783184: mov rax, r8
    rax = v5903;

    // 0x141783187: mov r13, r8
    r13 = v5903;

    // 0x14178318a: imul rax, rdx
    rax = v5860;

    // 0x14178318e: sub rcx, rax
    rcx = t147;

    // 0x141783191: sub rdx, rax
    rdx = t148;

    // 0x141783194: add rax, rsi
    rax = t149;

    // 0x14178319b: add rax, rcx
    rax = v5934;

    // 0x14178319e: sub rdx, rcx
    rdx = v5926;

    // 0x1417831a1: mov rcx, r11
    rcx = v5646;

    // 0x1417831ac: add rdx, rax
    rdx = v5946;

    // 0x1417831af: mov rax, rdx
    rax = v5979;

    // 0x1417831b2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1417831bd: mov r10, rdx
    r10 = v5989;

    // 0x1417831c0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3689;

    // 0x1417831c7: mov r11, qword ptr [rbp - 0x90]
    r11 = v4013;

    // 0x1417831ce: sub rax, r11
    rax = v6015;

    // 0x1417831d1: or r9, rcx
    r9 = v5962;

    // 0x1417831d4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4813;

    // 0x1417831d8: mov r14, rdx
    r14 = v6034;

    // 0x1417831db: mov r12, qword ptr [rbp - 0x68]
    r12 = v4635;

    // 0x1417831df: or r14, r12
    r14 = v6038;

    // 0x1417831e2: mov r8, rbx
    r8 = v5753;

    // 0x14178320b: or r12, qword ptr [rbp - 0x20]
    r12 = v5104;

    // 0x14178320f: or r12, rdx
    r12 = v6034;

    // 0x141783212: mov rdx, r9
    rdx = v6027;

    // 0x141783219: or r12, r9
    r12 = v6027;

    // 0x14178321c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5267;

    // 0x141783220: or r12, r9
    r12 = v6123;

    // 0x141783227: add rax, r11
    rax = v6017;

    // 0x14178322e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3004;

    // 0x141783235: or rax, rdi
    rax = v6155;

    // 0x141783238: or rax, qword ptr [rbp - 0x58]
    rax = v6157;

    // 0x14178323c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3732;

    // 0x141783243: sub rdi, rsi
    rdi = t150;

    // 0x141783246: imul rax, rdi
    rax = v6173;

    // 0x14178324a: add rax, rsi
    rax = t151;

    // 0x14178324d: mov rdi, rsi
    rdi = v5856;

    // 0x141783250: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3949;

    // 0x141783257: sub rdi, rsi
    rdi = v6193;

    // 0x14178325e: add rdi, rsi
    rdi = v6195;

    // 0x141783268: or r13, rdx
    r13 = v5912;

    // 0x14178326b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3085;

    // 0x141783272: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3529;

    // 0x14178327c: imul rdi, r13
    rdi = v6239;

    // 0x14178328a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3717;

    // 0x141783291: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3821;

    // 0x141783298: sub r11, rsi
    r11 = v6270;

    // 0x14178329f: add r11, rsi
    r11 = v6272;

    // 0x1417832a9: mov r11, qword ptr [rbp - 0x38]
    r11 = v3730;

    // 0x1417832ad: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3885;

    // 0x1417832b4: sub r11, rdx
    r11 = v6305;

    // 0x1417832bb: add r11, rdx
    r11 = v6307;

    // 0x1417832cc: mov rax, qword ptr [rbp - 0x88]
    rax = v4194;

    // 0x1417832d3: sub r15, rax
    r15 = v5829;

    // 0x1417832e7: add rdi, rax
    rdi = v6351;

    // 0x1417832f1: add r8, qword ptr [rbp - 0x70]
    r8 = t152;

    // 0x1417832f5: sub r8, rcx
    r8 = v6394;

    // 0x141783302: add rdx, r8
    rdx = t153;

    // 0x14178330a: add rcx, qword ptr [rbp - 8]
    rcx = v5838;

    // 0x14178331b: add rsi, rdx
    rsi = v6434;

    // 0x141783325: add rbx, qword ptr [rbp - 0x78]
    rbx = v6059;

    // 0x141783330: or r9, qword ptr [rbp - 0x20]
    r9 = v5104;

    // 0x141783361: add rcx, rdx
    rcx = v6507;

    // 0x141783368: sub rdx, rcx
    rdx = v6503;

    // 0x14178336b: mov rsi, rdx
    rsi = v6521;

    // 0x141783378: add rdx, rsi
    rdx = v6531;

    // 0x141783380: add rax, qword ptr [rbp - 0x50]
    rax = v3586;

    // 0x141783384: add rax, rcx
    rax = v6545;

    // 0x141783387: add rax, rdx
    rax = v6553;

    // 0x14178339b: mov r12, r10
    r12 = v6013;

    // 0x1417833a5: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6442;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6461;

    // 0x14038d65a: mov rsp, r12
    rsp = v6587;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;

    // 0x14038d691: mov r12, rsp
    r12 = v7406;

    // 0x141ccb8dd: mov rbp, rsp
    rbp = v7498;

    // 0x141ccb8e7: mov rax, qword ptr [r12]
    rax = v7438;

    // 0x141ccb8f2: mov rax, qword ptr [r12 + 8]
    rax = v5987;

    // 0x141ccb8fe: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v7459;

    // 0x141ccb974: mov rax, rdx
    rax = v7640;

    // 0x141ccb990: imul rsi, r11
    rsi = v7660;

    // 0x141ccb997: mov rbx, rdi
    rbx = v7590;

    // 0x141ccb99d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141ccb9c9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ccb9e7: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141ccba14: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6185;

    // 0x141ccba4d: mov rsi, rdx
    rsi = v7640;

    // 0x141ccba60: imul rdi, r11
    rdi = v7867;

    // 0x141ccba85: mov rsi, rdx
    rsi = v7640;

    // 0x141ccba98: imul rdi, r11
    rdi = v7929;

    // 0x141ccbabd: mov rsi, rdx
    rsi = v7640;

    // 0x141ccbad0: imul rdi, r11
    rdi = v7991;

    // 0x141ccbae7: mov rsi, rdx
    rsi = v7640;

    // 0x141ccbafa: imul rdi, r11
    rdi = v8040;

    // 0x141ccbb78: mov rdx, r10
    rdx = v8185;

    // 0x141ccbb8e: imul rax, r11
    rax = v8098;

    // 0x141ccbb96: imul rsi, r11
    rsi = v8207;

    // 0x141ccbbb8: mov rax, r15
    rax = v7740;

    // 0x141ccbbbe: mov r8, r10
    r8 = v8185;

    // 0x141ccbbd1: mov r11, qword ptr [rbp - 0x18]
    r11 = v7609;

    // 0x141ccbbe9: sub rdx, rsi
    rdx = v8326;

    // 0x141ccbbf9: mov r15, r13
    r15 = v7588;

    // 0x141ccbc00: add rdi, rsi
    rdi = v8313;

    // 0x141ccbc52: mov r13, r11
    r13 = v8311;

    // 0x141ccbc59: sub rcx, rdx
    rcx = v8434;

    // 0x141ccbc6d: add r11, rdx
    r11 = v8444;

    // 0x141ccbca4: sub rcx, rdx
    rcx = v8526;

    // 0x141ccbcc4: mov r14, r8
    r14 = v8291;

    // 0x141ccbcc7: add r14, rdx
    r14 = v8569;

    // 0x141ccbcca: sub rcx, rdx
    rcx = v8561;

    // 0x141ccbcd5: add r14, rsi
    r14 = v8571;

    // 0x141ccbcdf: sub rcx, rsi
    rcx = v8579;

    // 0x141ccbcef: mov rdx, rax
    rdx = v8631;

    // 0x141ccbd27: mov rsi, rcx
    rsi = v8691;

    // 0x141ccbd2f: mov r9, qword ptr [rbp - 0x98]
    r9 = v7755;

    // 0x141ccbd36: mov r8, r9
    r8 = v8703;

    // 0x141ccbd43: mov rax, rdi
    rax = v8358;

    // 0x141ccbd46: lea rcx, [rdi + rbp]
    rcx = v7510;

    // 0x141ccbd64: lea rax, [r11 + rbp]
    rax = v7510;

    // 0x141ccbd9a: mov rax, r10
    rax = v8859;

    // 0x141ccbdac: add rax, rcx
    rax = v8872;

    // 0x141ccbdb6: mov rcx, rdi
    rcx = v8895;

    // 0x141ccbdbd: add rcx, rax
    rcx = v8887;

    // 0x141ccbe06: mov rsi, rcx
    rsi = v8908;

    // 0x141ccbe31: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7781;

    // 0x141ccbe38: mov r12, qword ptr [rbp - 0x28]
    r12 = v8060;

    // 0x141ccbe48: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8127;

    // 0x141ccbe4f: mov rax, qword ptr [rbp - 0x90]
    rax = v8157;

    // 0x141ccbe56: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8215;

    // 0x141ccbe81: mov r12, qword ptr [rbp - 0x98]
    r12 = v7755;

    // 0x141ccbe88: mov rdx, r12
    rdx = v9197;

    // 0x141ccbead: mov rdx, r14
    rdx = v8936;

    // 0x141ccbeb6: mov rax, qword ptr [rbp - 0x58]
    rax = v8918;

    // 0x141ccbed2: mov r8, qword ptr [rbp - 0x38]
    r8 = v8253;

    // 0x141ccbf3f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8654;

    // 0x141ccbf4a: add rcx, qword ptr [rbp - 0x70]
    rcx = v9503;

    // 0x141ccbf51: mov rdx, rcx
    rdx = v9511;

    // 0x141ccbf73: add rax, rcx
    rax = v9541;

    // 0x141ccbf84: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7714;

    // 0x141ccbf8b: mov rsi, rbx
    rsi = v9574;

    // 0x141ccbf8e: xor rsi, rdx
    rsi = v9572;

    // 0x141ccbf95: mov rcx, rsi
    rcx = v9585;

    // 0x141ccbf9c: mov rax, rsi
    rax = v9585;

    // 0x141ccbfb3: mov r8, rbx
    r8 = v9574;

    // 0x141ccbfb6: xor r8, rdi
    r8 = v9621;

    // 0x141ccbfbd: mov rcx, r8
    rcx = v9632;

    // 0x141ccbfc4: mov rsi, r8
    rsi = v9632;

    // 0x141ccbfe6: mov r8, rbx
    r8 = v9574;

    // 0x141ccbfe9: xor r8, rdi
    r8 = v9683;

    // 0x141ccbff0: mov rcx, r8
    rcx = v9694;

    // 0x141ccbff7: mov r9, r8
    r9 = v9694;

    // 0x141ccc02f: mov r8, rbx
    r8 = v9574;

    // 0x141ccc032: xor r8, rsi
    r8 = v9760;

    // 0x141ccc039: mov rcx, r8
    rcx = v9771;

    // 0x141ccc040: mov r9, r8
    r9 = v9771;

    // 0x141ccc074: mov r8, rbx
    r8 = v9574;

    // 0x141ccc077: xor r8, rdi
    r8 = v9843;

    // 0x141ccc07e: mov rcx, r8
    rcx = v9854;

    // 0x141ccc085: mov r9, r8
    r9 = v9854;

    // 0x141ccc0a8: mov rax, qword ptr [rbp - 0x48]
    rax = v8732;

    // 0x141ccc0ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8770;

    // 0x141ccc0b0: mov r9, qword ptr [rcx + rax]
    r9 = v9113;

    // 0x141ccc0c4: mov r8, r9
    r8 = v9922;

    // 0x141ccc0ce: mov rcx, r8
    rcx = v9944;

    // 0x141ccc0d5: mov rsi, r8
    rsi = v9944;

    // 0x141ccc0f4: mov r8, r9
    r8 = v9922;

    // 0x141ccc0f7: mov r10, r9
    r10 = v9922;

    // 0x141ccc101: mov rcx, r8
    rcx = v10001;

    // 0x141ccc108: mov rax, r8
    rax = v10001;

    // 0x141ccc129: mov r9, rcx
    r9 = v10050;

    // 0x141ccc13a: mov rsi, r10
    rsi = v9992;

    // 0x141ccc144: mov rcx, rsi
    rcx = v10081;

    // 0x141ccc14b: mov r8, rsi
    r8 = v10081;

    // 0x141ccc16c: mov r8, rcx
    r8 = v10130;

    // 0x141ccc173: mov r13, qword ptr [rbp - 0xb0]
    r13 = v7546;

    // 0x141ccc186: mov r11, qword ptr [rbp - 0x18]
    r11 = v7609;

    // 0x141ccc19b: sub rsi, rdi
    rsi = v10187;

    // 0x141ccc1a2: mov rcx, r9
    rcx = v10057;

    // 0x141ccc1b5: mov r9, r10
    r9 = v9992;

    // 0x141ccc1b8: mov r14, r10
    r14 = v9992;

    // 0x141ccc1c9: mov rcx, r9
    rcx = v10236;

    // 0x141ccc1d0: mov r10, r9
    r10 = v10236;

    // 0x141ccc1e1: mov rcx, r11
    rcx = v10167;

    // 0x141ccc207: mov r10, rdx
    r10 = v10318;

    // 0x141ccc218: mov r8, r14
    r8 = v10216;

    // 0x141ccc222: mov rcx, r8
    rcx = v10349;

    // 0x141ccc229: mov r9, r8
    r9 = v10349;

    // 0x141ccc23d: add rsi, rdi
    rsi = v9973;

    // 0x141ccc240: sub r9, rsi
    r9 = v10389;

    // 0x141ccc25e: mov r8, r12
    r8 = v9197;

    // 0x141ccc261: xor r8, rax
    r8 = v10426;

    // 0x141ccc268: mov rcx, r8
    rcx = v10437;

    // 0x141ccc26f: mov rdi, r8
    rdi = v10437;

    // 0x141ccc279: add r15, rsi
    r15 = v10396;

    // 0x141ccc28d: mov r8, r12
    r8 = v9197;

    // 0x141ccc290: xor r8, rsi
    r8 = v10485;

    // 0x141ccc297: mov rcx, r8
    rcx = v10496;

    // 0x141ccc29e: mov rax, r8
    rax = v10496;

    // 0x141ccc2bf: mov r9, rcx
    r9 = v10545;

    // 0x141ccc2d0: mov rdi, r12
    rdi = v9197;

    // 0x141ccc2d3: xor rdi, rsi
    rdi = v10565;

    // 0x141ccc2da: mov rcx, rdi
    rcx = v10576;

    // 0x141ccc2e1: mov r8, rdi
    r8 = v10576;

    // 0x141ccc309: mov r8, qword ptr [rbp - 0x30]
    r8 = v8352;

    // 0x141ccc31a: sub rdi, r15
    rdi = v10654;

    // 0x141ccc328: mov rcx, r9
    rcx = v10552;

    // 0x141ccc33f: mov r9, r12
    r9 = v9197;

    // 0x141ccc342: xor r9, r8
    r9 = v10699;

    // 0x141ccc349: mov rcx, r9
    rcx = v10710;

    // 0x141ccc350: mov r10, r9
    r10 = v10710;

    // 0x141ccc394: mov r8, r12
    r8 = v9197;

    // 0x141ccc397: xor r8, rsi
    r8 = v10801;

    // 0x141ccc39e: mov rcx, r8
    rcx = v10812;

    // 0x141ccc3a5: mov r9, r8
    r9 = v10812;

    // 0x141ccc3c0: mov rax, r9
    rax = v10852;

    // 0x141ccc3c3: sub rax, r15
    rax = v10870;

    // 0x141ccc3c6: sub rax, rdi
    rax = v10872;

    // 0x141ccc3e0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7794;

    // 0x141ccc3e7: mov r10, rdx
    r10 = v10900;

    // 0x141ccc3ea: xor r10, r9
    r10 = v10898;

    // 0x141ccc3f1: mov rcx, r10
    rcx = v10911;

    // 0x141ccc3f8: mov rsi, r10
    rsi = v10911;

    // 0x141ccc40c: mov r14, rdx
    r14 = v10900;

    // 0x141ccc40f: xor r14, r11
    r14 = v10940;

    // 0x141ccc416: mov rcx, r14
    rcx = v10951;

    // 0x141ccc41d: mov rax, r14
    rax = v10951;

    // 0x141ccc424: shr rax, cl
    rax = v10966;

    // 0x141ccc44f: mov r9, rdx
    r9 = v10900;

    // 0x141ccc452: xor r9, rsi
    r9 = v11018;

    // 0x141ccc459: mov rcx, r9
    rcx = v11029;

    // 0x141ccc460: mov r11, r9
    r11 = v11029;

    // 0x141ccc467: shr r11, cl
    r11 = v11044;

    // 0x141ccc488: mov r14, qword ptr [rbp - 0x10]
    r14 = v8383;

    // 0x141ccc493: add rsi, r15
    rsi = v10466;

    // 0x141ccc4a0: sub r9, rsi
    r9 = v11110;

    // 0x141ccc4c3: mov r14, rdx
    r14 = v10900;

    // 0x141ccc4c6: xor r14, r11
    r14 = v11153;

    // 0x141ccc4cd: mov rcx, r14
    rcx = v11164;

    // 0x141ccc4d4: mov r12, r14
    r12 = v11164;

    // 0x141ccc4f7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8787;

    // 0x141ccc4fb: mov r11, qword ptr [rbp - 0x88]
    r11 = v8814;

    // 0x141ccc502: mov rcx, qword ptr [r11 + rcx]
    rcx = v9113;

    // 0x141ccc51a: mov r12, rdx
    r12 = v10900;

    // 0x141ccc51d: xor r12, r11
    r12 = v11247;

    // 0x141ccc524: mov rcx, r12
    rcx = v11258;

    // 0x141ccc52b: mov rdx, r12
    rdx = v11258;

    // 0x141ccc53b: mov r10, rbx
    r10 = v11289;

    // 0x141ccc54f: mov rax, rdx
    rax = v11309;

    // 0x141ccc552: sub rax, r15
    rax = v11327;

    // 0x141ccc555: sub rax, rdi
    rax = v11329;

    // 0x141ccc558: sub rax, r8
    rax = v11337;

    // 0x141ccc55b: sub rax, r9
    rax = v11345;

    // 0x141ccc56b: add rsi, qword ptr [rbp - 0xf0]
    rsi = v7520;

    // 0x141ccc572: add rsi, r9
    rsi = v11371;

    // 0x141ccc582: mov rsi, rax
    rsi = v11389;

    // 0x141ccc585: mov rbx, r13
    rbx = v10150;

    // 0x141ccc590: mov r15, qword ptr [rbp - 0x108]
    r15 = v9992;

    // 0x141ccc597: mov rax, r15
    rax = v11418;

    // 0x141ccc5a8: add rsi, rdx
    rsi = v11397;

    // 0x141ccc5af: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7533;

    // 0x141ccc5b6: sub rax, rdi
    rax = t161;

    // 0x141ccc5b9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10318;

    // 0x141ccc5bd: or rcx, qword ptr [rbp - 0x40]
    rcx = v10169;

    // 0x141ccc5c5: mov r8, rcx
    r8 = v11475;

    // 0x141ccc5c8: mov r13, qword ptr [rbp - 0x30]
    r13 = v10783;

    // 0x141ccc5cc: or r13, qword ptr [rbp - 0x38]
    r13 = v10664;

    // 0x141ccc5d8: mov rdx, r15
    rdx = v11418;

    // 0x141ccc5de: add rax, rdi
    rax = v11463;

    // 0x141ccc5e1: sub rdx, rax
    rdx = t162;

    // 0x141ccc5e8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7727;

    // 0x141ccc5ec: sub rcx, rax
    rcx = t163;

    // 0x141ccc5ef: sub rcx, rdx
    rcx = v11545;

    // 0x141ccc5f2: add rdx, rax
    rdx = v11523;

    // 0x141ccc5f5: or r10, qword ptr [rbp - 0x28]
    r10 = v11120;

    // 0x141ccc5fd: add rdx, rcx
    rdx = v11561;

    // 0x141ccc611: and rcx, rdi
    rcx = t164;

    // 0x141ccc614: add rcx, rcx
    rcx = t165;

    // 0x141ccc621: lea rax, [rdi + rdx]
    rax = t166;

    // 0x141ccc625: mov rsi, rax
    rsi = v11618;

    // 0x141ccc628: sub rax, rcx
    rax = t167;

    // 0x141ccc635: and rsi, r9
    rsi = t168;

    // 0x141ccc638: mov r14, rdi
    r14 = v11463;

    // 0x141ccc63b: shr r14, 0x29
    r14 = t169;

    // 0x141ccc63f: mov rcx, rdi
    rcx = v11463;

    // 0x141ccc642: shr rcx, 0x28
    rcx = t170;

    // 0x141ccc646: and ecx, 0x2370f3
    rcx = t171;

    // 0x141ccc64f: adc r14d, 0
    r14 = t172;

    // 0x141ccc653: and rax, r9
    rax = t173;

    // 0x141ccc659: sbb r14d, ecx
    r14 = t174;

    // 0x141ccc65c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8602;

    // 0x141ccc663: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8829;

    // 0x141ccc66a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9553;

    // 0x141ccc672: add r14d, 0x11b879
    r14 = t175;

    // 0x141ccc679: shl r14, 0x29
    r14 = t176;

    // 0x141ccc67d: or r14, rax
    r14 = t177;

    // 0x141ccc680: mov rax, r14
    rax = v11739;

    // 0x141ccc683: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7701;

    // 0x141ccc68a: sub rax, rcx
    rax = t178;

    // 0x141ccc698: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7781;

    // 0x141ccc69f: sub r11, rcx
    r11 = t179;

    // 0x141ccc6a2: sub r11, rax
    r11 = v11775;

    // 0x141ccc6a9: add r11, rax
    r11 = v11769;

    // 0x141ccc6ac: lea rax, [r11 + rcx]
    rax = v11748;

    // 0x141ccc6b7: mov r12, r10
    r12 = v11569;

    // 0x141ccc6be: add r11, rax
    r11 = v11803;

    // 0x141ccc6ce: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7714;

    // 0x141ccc6d5: sub rax, rbx
    rax = v11840;

    // 0x141ccc6e5: mov rcx, r15
    rcx = v11418;

    // 0x141ccc6e8: or rcx, rbx
    rcx = v11867;

    // 0x141ccc6eb: lea rax, [r15 + rbx]
    rax = v11418;

    // 0x141ccc6ef: mov r9, rax
    r9 = v11876;

    // 0x141ccc703: mov r10, r15
    r10 = v11418;

    // 0x141ccc70c: mov rcx, rbx
    rcx = v11847;

    // 0x141ccc713: mov rdi, r15
    rdi = v11418;

    // 0x141ccc72f: or rdi, rax
    rdi = v11953;

    // 0x141ccc732: mov r8, rdi
    r8 = v11983;

    // 0x141ccc735: sub r8, rbx
    r8 = v11990;

    // 0x141ccc738: sub r8, rsi
    r8 = v11992;

    // 0x141ccc73f: add r8, rsi
    r8 = v11888;

    // 0x141ccc742: add rbx, r8
    rbx = v12012;

    // 0x141ccc74c: add r8, rbx
    r8 = v12020;

    // 0x141ccc74f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7701;

    // 0x141ccc756: mov rax, r10
    rax = v12048;

    // 0x141ccc759: shr rax, 7
    rax = t180;

    // 0x141ccc767: and rdx, rax
    rdx = t181;

    // 0x141ccc76a: mov esi, r10d
    rsi = t182;

    // 0x141ccc76d: and esi, 0xfff80
    rsi = t183;

    // 0x141ccc773: shr esi, 7
    rsi = t184;

    // 0x141ccc776: or rsi, rdx
    rsi = t185;

    // 0x141ccc779: mov rax, rsi
    rax = v12087;

    // 0x141ccc77c: shl rax, 0x28
    rax = t186;

    // 0x141ccc780: and r10d, 0x7f
    r10 = t187;

    // 0x141ccc784: shl r10, 0x21
    r10 = t188;

    // 0x141ccc788: or r10, rax
    r10 = t189;

    // 0x141ccc795: and rdx, r10
    rdx = t190;

    // 0x141ccc798: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7807;

    // 0x141ccc79f: lea r9, [rcx + r10]
    r9 = t191;

    // 0x141ccc7a3: and r10, rcx
    r10 = t192;

    // 0x141ccc7a6: mov rax, r10
    rax = v12138;

    // 0x141ccc7a9: mov r10, r9
    r10 = v12136;

    // 0x141ccc7ac: sub r9, rax
    r9 = t193;

    // 0x141ccc7b9: and r10, r12
    r10 = t194;

    // 0x141ccc7bc: mov rax, rcx
    rax = v12134;

    // 0x141ccc7bf: shr rax, 0x29
    rax = t195;

    // 0x141ccc7c3: shr rsi, 1
    rsi = t196;

    // 0x141ccc7c6: mov ebx, eax
    rbx = t197;

    // 0x141ccc7c8: and ebx, esi
    rbx = t198;

    // 0x141ccc7cd: adc eax, esi
    rax = t199;

    // 0x141ccc7cf: and r9, r12
    r9 = t200;

    // 0x141ccc7d5: sbb eax, ebx
    rax = t201;

    // 0x141ccc7d7: shl rax, 0x29
    rax = t202;

    // 0x141ccc7db: or rax, r9
    rax = t203;

    // 0x141ccc7de: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10294;

    // 0x141ccc7e6: mov r9, r13
    r9 = v11490;

    // 0x141ccc7e9: or r9, qword ptr [rbp - 0x10]
    r9 = v11569;

    // 0x141ccc7ed: mov dl, byte ptr [rbp - 0x48]
    rdx = t204;

    // 0x141ccc7f0: mov cl, byte ptr [rbp - 1]
    rcx = t205;

    // 0x141ccc7f3: or dl, cl
    rdx = t206;

    // 0x141ccc7f9: setne bl
    rbx = t207;

    // 0x141ccc7fc: or bl, cl
    rbx = t207;

    // 0x141ccc7fe: and bl, dl
    rbx = t207;

    // 0x141ccc804: mov r10, r12
    r10 = v12300;

    // 0x141ccc807: or r10, r9
    r10 = v12302;

    // 0x141ccc80a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7727;

    // 0x141ccc80e: sub rcx, rax
    rcx = t208;

    // 0x141ccc811: imul rcx, r10
    rcx = v12313;

    // 0x141ccc815: add rcx, rax
    rcx = t209;

    // 0x141ccc81c: mov rcx, r15
    rcx = v11418;

    // 0x141ccc852: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7742;

    // 0x141ccc859: sub r15, rcx
    r15 = t210;

    // 0x141ccc85c: add r15, rax
    r15 = t211;

    // 0x141ccc85f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11486;

    // 0x141ccc86a: sub rdi, rcx
    rdi = t212;

    // 0x141ccc86d: sub rdi, r15
    rdi = v12460;

    // 0x141ccc874: add rdi, r15
    rdi = v12456;

    // 0x141ccc877: add rcx, rdi
    rcx = v12436;

    // 0x141ccc87d: mov r15, qword ptr [rbp - 0x10]
    r15 = v11569;

    // 0x141ccc885: add rdi, rcx
    rdi = v12488;

    // 0x141ccc8ad: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7755;

    // 0x141ccc8b4: add rdx, rcx
    rdx = v12537;

    // 0x141ccc8b7: or r13, r12
    r13 = v12300;

    // 0x141ccc8ba: imul r13, rdx
    r13 = v12547;

    // 0x141ccc8dc: add rbx, rcx
    rbx = v12600;

    // 0x141ccc8df: mov rax, qword ptr [rbp - 0x158]
    rax = v7820;

    // 0x141ccc8e6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8127;

    // 0x141ccc8ed: sub rcx, rax
    rcx = v12614;

    // 0x141ccc8f4: mov r15, qword ptr [rbp - 0x160]
    r15 = v7768;

    // 0x141ccc8fb: sub r15, rax
    r15 = v12628;

    // 0x141ccc8fe: add rax, rcx
    rax = v12624;

    // 0x141ccc901: sub r15, rcx
    r15 = v12630;

    // 0x141ccc908: add r15, rax
    r15 = v12638;

    // 0x141ccc90b: mov rax, qword ptr [rbp - 0xa0]
    rax = v7781;

    // 0x141ccc912: sub rax, r14
    rax = t213;

    // 0x141ccc915: imul rax, r10
    rax = v12668;

    // 0x141ccc919: add rax, r14
    rax = t214;

    // 0x141ccc91c: mov r9, rax
    r9 = v12680;

    // 0x141ccc91f: mov rax, qword ptr [rbp - 0xd0]
    rax = v7533;

    // 0x141ccc926: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7794;

    // 0x141ccc92d: sub rcx, rax
    rcx = t215;

    // 0x141ccc930: imul rcx, r10
    rcx = v12694;

    // 0x141ccc934: add rcx, rax
    rcx = t216;

    // 0x141ccc937: mov rax, rcx
    rax = v12706;

    // 0x141ccc93a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10759;

    // 0x141ccc945: mov r13, qword ptr [rbp - 0x118]
    r13 = v11232;

    // 0x141ccc94c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7807;

    // 0x141ccc953: sub rcx, r13
    rcx = t217;

    // 0x141ccc959: mov r14b, byte ptr [rbp - 0x48]
    r14 = t218;

    // 0x141ccc95d: or r14b, dl
    r14 = t219;

    // 0x141ccc964: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7415;

    // 0x141ccc96b: mov r10, qword ptr [rbp - 0x20]
    r10 = v11444;

    // 0x141ccc972: mov r10, qword ptr [rbp - 0x100]
    r10 = v11580;

    // 0x141ccc985: mov r8, qword ptr [rbp - 0x50]
    r8 = v12325;

    // 0x141ccc9b3: mov r9, rsi
    r9 = v12755;

    // 0x141ccc9b6: setne al
    rax = t220;

    // 0x141ccc9b9: or al, dl
    rax = t220;

    // 0x141ccc9c7: or rax, qword ptr [rbp - 0x10]
    rax = v12895;

    // 0x141ccc9cb: imul rax, rcx
    rax = v12729;

    // 0x141ccc9cf: add rax, r13
    rax = t221;

    // 0x141ccc9d9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10852;

    // 0x141ccc9e0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11309;

    // 0x141ccc9fe: mov rdx, rcx
    rdx = v12954;

    // 0x141ccca0e: mov r11, qword ptr [rbp - 0x110]
    r11 = v11296;

    // 0x141ccca19: add rcx, rax
    rcx = v12966;

    // 0x141ccca2d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10169;

    // 0x141ccca54: add rcx, r10
    rcx = v13021;

    // 0x141ccca5c: sub r10, rcx
    r10 = v13017;

    // 0x141ccca69: add rdx, r10
    rdx = v13043;

    // 0x141ccca71: sub r10, rdx
    r10 = v13035;

    // 0x141ccca7e: lea rdi, [r10 + rsi]
    rdi = v13065;

    // 0x141ccca87: sub r10, rdi
    r10 = v13057;

    // 0x141ccca94: add r8, r10
    r8 = v13081;

    // 0x141ccca9c: sub r10, r8
    r10 = v13073;

    // 0x141ccca9f: add r10, rsi
    r10 = v13065;

    // 0x141cccaa6: add rax, qword ptr [rbp - 0xe8]
    rax = v7740;

    // 0x141cccaad: add rax, rcx
    rax = v13115;

    // 0x141cccab0: add rax, rdx
    rax = v13123;

    // 0x141cccab3: add rax, rdi
    rax = v13131;

    // 0x141cccab6: add rax, r8
    rax = v13139;

    // 0x141cccab9: add rax, r10
    rax = v13147;

    // 0x141cccacd: mov r12, r9
    r12 = v12873;

    // 0x141cccad7: pop rbp
    rbp = v6597;

    // 0x1403aa5b0: mov rsp, r12
    rsp = v13181;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12770;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11830;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12040;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12805;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12510;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12604;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12658;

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
    rbx = v12688;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12714;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12913;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403aa5c0: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d22c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171c42b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171c43c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141782734: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141782747: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141782767: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf06f9dedba67e8d0;

    // 0x14178276d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x141782792: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8952c60c3b826287;

    // 0x141782799: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x1417827a9: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8952c60c3b826288;

    // 0x1417827b3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x1417827e4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v2968;

    // 0x1417827f4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4bef6fd0c62353e3;

    // 0x1417827fb: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3004;

    // 0x14178280e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4bef6fd0c62353e4;

    // 0x141782815: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x141782829: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14178283e: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141782852: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3085;

    // 0x1417828d9: cmp edx, 0xcb11ac
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417828e6: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782924: cmp edx, 0xa353f1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178292f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782944: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782953: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178297c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3529;

    // 0x1417829ba: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3586;

    // 0x1417829ef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3663;

    // 0x1417829f7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v3676;

    // 0x141782a02: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t320;
    *(uint8_t*)0x7fff001fed8e = t321;
    *(uint8_t*)0x7fff001fed8d = t322;
    *(uint8_t*)0x7fff001fed8c = t323;
    *(uint8_t*)0x7fff001fed8b = t324;
    *(uint8_t*)0x7fff001fed8a = t325;
    *(uint8_t*)0x7fff001fed89 = t326;
    *(uint64_t*)0x7fff001fed88 = v3689;

    // 0x141782a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t327;
    *(uint8_t*)0x7fff001fedf6 = t328;
    *(uint8_t*)0x7fff001fedf5 = t329;
    *(uint8_t*)0x7fff001fedf4 = t330;
    *(uint8_t*)0x7fff001fedf3 = t331;
    *(uint8_t*)0x7fff001fedf2 = t332;
    *(uint8_t*)0x7fff001fedf1 = t333;
    *(uint64_t*)0x7fff001fedf0 = v3702;

    // 0x141782a22: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t334;
    *(uint8_t*)0x7fff001fed6e = t335;
    *(uint8_t*)0x7fff001fed6d = t336;
    *(uint8_t*)0x7fff001fed6c = t337;
    *(uint8_t*)0x7fff001fed6b = t338;
    *(uint8_t*)0x7fff001fed6a = t339;
    *(uint8_t*)0x7fff001fed69 = t340;
    *(uint64_t*)0x7fff001fed68 = v3717;

    // 0x141782a37: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t341;
    *(uint8_t*)0x7fff001fed76 = t342;
    *(uint8_t*)0x7fff001fed75 = t343;
    *(uint8_t*)0x7fff001fed74 = t344;
    *(uint8_t*)0x7fff001fed73 = t345;
    *(uint8_t*)0x7fff001fed72 = t346;
    *(uint8_t*)0x7fff001fed71 = t347;
    *(uint64_t*)0x7fff001fed70 = v3732;

    // 0x141782a42: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3655;

    // 0x141782a89: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3821;

    // 0x141782ac8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3885;

    // 0x141782b07: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3949;

    // 0x141782b46: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4013;

    // 0x141782c3c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4194;

    // 0x141782cb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90fb438c92bae3ae;

    // 0x141782d71: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4635;

    // 0x141782d82: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4446;

    // 0x141782dce: cmp r10, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x141782e00: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4813;

    // 0x141782e0e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t349;
    *(uint8_t*)0x7fff001fedc6 = t350;
    *(uint8_t*)0x7fff001fedc5 = t351;
    *(uint8_t*)0x7fff001fedc4 = t352;
    *(uint8_t*)0x7fff001fedc3 = t353;
    *(uint8_t*)0x7fff001fedc2 = t354;
    *(uint8_t*)0x7fff001fedc1 = t355;
    *(uint64_t*)0x7fff001fedc0 = v4842;

    // 0x141782eea: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5104;

    // 0x141782f05: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x141782f3a: cmp r10, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x141782f6f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5267;

    // 0x14178311d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5785;

    // 0x141783158: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5838;

    // 0x1417831a4: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5646;

    // 0x1417831b6: mov qword ptr [rdx], r10
    *(uint64_t*)0x7fff001fee40 = v5793;

    // 0x1417831b9: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v5987;

    // 0x141783215: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6027;

    // 0x14178322a: mov qword ptr [r10 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v6136;

    // 0x141783261: mov qword ptr [r10 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v6209;

    // 0x141783283: mov qword ptr [r10 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6251;

    // 0x1417832a2: mov qword ptr [r10 + 0x150], r11
    *(uint64_t*)0x7fff001fef90 = v6286;

    // 0x1417832be: mov qword ptr [r10 + 0x158], r11
    *(uint64_t*)0x7fff001fef98 = v6321;

    // 0x1417832c5: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v6185;

    // 0x1417832ea: mov qword ptr [r10 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6375;

    // 0x14178331e: mov qword ptr [r10 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6442;

    // 0x141783329: mov qword ptr [r10 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v6461;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6601;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t378;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v6341;
    *(uint8_t*)0x7fff001ff02e = v6342;
    *(uint8_t*)0x7fff001ff02d = v6343;
    *(uint8_t*)0x7fff001ff02c = v6344;
    *(uint8_t*)0x7fff001ff02b = v6345;
    *(uint8_t*)0x7fff001ff02a = v6346;
    *(uint8_t*)0x7fff001ff029 = v6347;
    *(uint128_t*)0x7fff001ff028 = v6687;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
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
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v6838;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v6899;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t381;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v6260;
    *(uint8_t*)0x7fff001fefae = v6261;
    *(uint8_t*)0x7fff001fefad = v6262;
    *(uint8_t*)0x7fff001fefac = v6263;
    *(uint8_t*)0x7fff001fefab = v6264;
    *(uint8_t*)0x7fff001fefaa = v6265;
    *(uint8_t*)0x7fff001fefa9 = v6266;
    *(uint128_t*)0x7fff001fefa8 = v6930;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t382;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v6961;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef48 = 0x2;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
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
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t383;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v7292;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t384;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v6003;
    *(uint8_t*)0x7fff001feec6 = v6004;
    *(uint8_t*)0x7fff001feec5 = v6005;
    *(uint8_t*)0x7fff001feec4 = v6006;
    *(uint8_t*)0x7fff001feec3 = v6007;
    *(uint8_t*)0x7fff001feec2 = v6008;
    *(uint8_t*)0x7fff001feec1 = v6009;
    *(uint8_t*)0x7fff001feebf = v5992;
    *(uint8_t*)0x7fff001feebe = v5993;
    *(uint8_t*)0x7fff001feebd = v5994;
    *(uint8_t*)0x7fff001feebc = v5995;
    *(uint8_t*)0x7fff001feebb = v5996;
    *(uint8_t*)0x7fff001feeba = v5997;
    *(uint8_t*)0x7fff001feeb9 = v5998;
    *(uint128_t*)0x7fff001feeb8 = v7383;

    // 0x141e3b3d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v7438;

    // 0x141e3b3e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = 0x56;
    *(uint8_t*)0x7fff001ff05e = 0x28;
    *(uint8_t*)0x7fff001ff05d = 0x46;
    *(uint8_t*)0x7fff001ff05c = 0xad;
    *(uint8_t*)0x7fff001ff05b = 0x7c;
    *(uint8_t*)0x7fff001ff05a = 0x6;
    *(uint8_t*)0x7fff001ff059 = 0x98;
    *(uint64_t*)0x7fff001ff058 = v7459;

    // 0x141ccb8dc: push rbp
    *(uint8_t*)0x7fff001feea7 = t385;
    *(uint8_t*)0x7fff001feea6 = t386;
    *(uint8_t*)0x7fff001feea5 = t387;
    *(uint8_t*)0x7fff001feea4 = t388;
    *(uint8_t*)0x7fff001feea3 = t389;
    *(uint8_t*)0x7fff001feea2 = t390;
    *(uint8_t*)0x7fff001feea1 = t391;
    *(uint64_t*)0x7fff001feea0 = v6597;

    // 0x141ccb8eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fedb7 = 0x98;
    *(uint8_t*)0x7fff001fedb6 = 0x7f;
    *(uint8_t*)0x7fff001fedb5 = 0xae;
    *(uint8_t*)0x7fff001fedb4 = 0x43;
    *(uint8_t*)0x7fff001fedb3 = 0x5e;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0x6a;
    *(uint64_t*)0x7fff001fedb0 = v7520;

    // 0x141ccb8f7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fedd7 = t392;
    *(uint8_t*)0x7fff001fedd6 = t393;
    *(uint8_t*)0x7fff001fedd5 = t394;
    *(uint8_t*)0x7fff001fedd4 = t395;
    *(uint8_t*)0x7fff001fedd3 = t396;
    *(uint8_t*)0x7fff001fedd2 = t397;
    *(uint8_t*)0x7fff001fedd1 = t398;
    *(uint64_t*)0x7fff001fedd0 = v7533;

    // 0x141ccb91d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xddba1754a304f57d;

    // 0x141ccb920: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee9e = 0x1;

    // 0x141ccb931: cmp r9, rax
    *(bytes<0>*)<sym> = 0xddba1754a304f57e;

    // 0x141ccb94c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea3391a459e4350a;

    // 0x141ccb953: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee88 = v7609;

    // 0x141ccb961: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea3391a459e43509;

    // 0x141ccb967: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee9f = 0x1;

    // 0x141ccb9a2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fedcf = t399;
    *(uint8_t*)0x7fff001fedce = t400;
    *(uint8_t*)0x7fff001fedcd = t401;
    *(uint8_t*)0x7fff001fedcc = t402;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v7701;

    // 0x141ccb9ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7714;

    // 0x141ccb9bd: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fee50 = v7727;

    // 0x141ccb9d1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fed57 = t406;
    *(uint8_t*)0x7fff001fed56 = t407;
    *(uint8_t*)0x7fff001fed55 = t408;
    *(uint8_t*)0x7fff001fed54 = t409;
    *(uint8_t*)0x7fff001fed53 = t410;
    *(uint8_t*)0x7fff001fed52 = t411;
    *(uint8_t*)0x7fff001fed51 = t412;
    *(uint64_t*)0x7fff001fed50 = v7742;

    // 0x141ccb9e0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7755;

    // 0x141ccb9ef: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fed47 = t413;
    *(uint8_t*)0x7fff001fed46 = t414;
    *(uint8_t*)0x7fff001fed45 = t415;
    *(uint8_t*)0x7fff001fed44 = t416;
    *(uint8_t*)0x7fff001fed43 = t417;
    *(uint8_t*)0x7fff001fed42 = t418;
    *(uint8_t*)0x7fff001fed41 = t419;
    *(uint64_t*)0x7fff001fed40 = v7768;

    // 0x141ccb9fe: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7781;

    // 0x141ccba0d: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7794;

    // 0x141ccba1c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v7807;

    // 0x141ccba2b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7820;

    // 0x141ccba3c: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fedff = t413;
    *(uint8_t*)0x7fff001fedfe = t414;
    *(uint8_t*)0x7fff001fedfd = t415;
    *(uint8_t*)0x7fff001fedfc = t416;
    *(uint8_t*)0x7fff001fedfb = t417;
    *(uint8_t*)0x7fff001fedfa = t418;
    *(uint8_t*)0x7fff001fedf9 = t419;
    *(uint64_t*)0x7fff001fedf8 = v7768;

    // 0x141ccba74: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fedf8 = v7714;

    // 0x141ccbaac: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fedf8 = v7727;

    // 0x141ccbb04: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee78 = v8060;

    // 0x141ccbb32: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v7691;

    // 0x141ccbb3c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feddf = 0x1f;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x38;
    *(uint8_t*)0x7fff001feddc = 0x39;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0xa9;
    *(uint8_t*)0x7fff001fedd9 = 0xa9;
    *(uint64_t*)0x7fff001fedd8 = v8127;

    // 0x141ccbb5d: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001fee10 = v8157;

    // 0x141ccbb92: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fee20 = v8215;

    // 0x141ccbb9d: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v7740;

    // 0x141ccbba7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fee68 = v8253;

    // 0x141ccbc10: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x8b6245d135dc3514;

    // 0x141ccbc21: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fedf8 = v7794;

    // 0x141ccbccd: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee70 = v8352;

    // 0x141ccbcd8: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v8602;

    // 0x141ccbcfc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0x28;
    *(uint8_t*)0x7fff001fedf5 = 0x46;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x6;
    *(uint8_t*)0x7fff001fedf1 = 0x98;
    *(uint64_t*)0x7fff001fedf0 = v7546;

    // 0x141ccbd06: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fee28 = v8654;

    // 0x141ccbd51: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xed;
    *(uint64_t*)0x7fff001fee58 = v8732;

    // 0x141ccbd58: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee90 = v8383;

    // 0x141ccbd60: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fee60 = v8770;

    // 0x141ccbd6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee80 = v8787;

    // 0x141ccbd79: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001fee18 = v8814;

    // 0x141ccbd84: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8829;

    // 0x141ccbd8f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fee30 = v8844;

    // 0x141ccbda8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fee40 = v8872;

    // 0x141ccbdcd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fee48 = v8918;

    // 0x141ccbdd4: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v7415;

    // 0x141ccbe12: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fee38 = 0x0;

    // 0x141ccbe21: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbe3c: mov qword ptr [r15 + r12], r13
    *(uint64_t*)0x7fff001fedf8 = v9082;

    // 0x141ccbe40: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3de19b;

    // 0x141ccbe5a: mov qword ptr [rdx + r13], rax
    *(uint64_t*)0x7fff001fedf8 = v9115;

    // 0x141ccbeba: cmp qword ptr [rbp - 0x60], rax
    *(bytes<0>*)<sym> = v8872;

    // 0x141ccbec2: cmp r14, rax
    *(bytes<0>*)<sym> = v8936;

    // 0x141ccbed6: mov qword ptr [rax + r8], r13
    *(uint64_t*)0x7fff001fedf8 = v9113;

    // 0x141ccbef2: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbf00: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccbf15: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x766ba0;

    // 0x141ccbf38: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee17 = 0xb3;
    *(uint8_t*)0x7fff001fee16 = 0x38;
    *(uint8_t*)0x7fff001fee15 = 0x3b;
    *(uint8_t*)0x7fff001fee14 = 0x35;
    *(uint8_t*)0x7fff001fee13 = 0xd0;
    *(uint8_t*)0x7fff001fee12 = 0x3d;
    *(uint8_t*)0x7fff001fee11 = 0xe1;
    *(uint64_t*)0x7fff001fee10 = v9483;

    // 0x141ccbf76: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee27 = 0xe1;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x38;
    *(uint8_t*)0x7fff001fee24 = 0xb8;
    *(uint8_t*)0x7fff001fee23 = 0xa2;
    *(uint8_t*)0x7fff001fee22 = 0x9c;
    *(uint8_t*)0x7fff001fee21 = 0x39;
    *(uint64_t*)0x7fff001fee20 = v9553;

    // 0x141ccc0a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x98b71ad68e56757c;

    // 0x141ccc12c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee2f = 0xe4;
    *(uint8_t*)0x7fff001fee2e = 0xce;
    *(uint8_t*)0x7fff001fee2d = 0x39;
    *(uint8_t*)0x7fff001fee2c = 0x14;
    *(uint8_t*)0x7fff001fee2b = 0x18;
    *(uint8_t*)0x7fff001fee2a = 0x39;
    *(uint8_t*)0x7fff001fee29 = 0xe9;
    *(uint64_t*)0x7fff001fee28 = v10050;

    // 0x141ccc16f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee37 = 0x80;
    *(uint8_t*)0x7fff001fee36 = 0xc0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xb9;
    *(uint8_t*)0x7fff001fee33 = 0xca;
    *(uint8_t*)0x7fff001fee32 = 0xa1;
    *(uint8_t*)0x7fff001fee31 = 0x9b;
    *(uint64_t*)0x7fff001fee30 = v10130;

    // 0x141ccc18d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10169;

    // 0x141ccc1bb: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x39;
    *(uint8_t*)0x7fff001fed9b = 0x7b;
    *(uint8_t*)0x7fff001fed9a = 0xa9;
    *(uint8_t*)0x7fff001fed99 = 0xa9;
    *(uint64_t*)0x7fff001fed98 = v9992;

    // 0x141ccc1f6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee4f = 0x34;
    *(uint8_t*)0x7fff001fee4e = 0x9e;
    *(uint8_t*)0x7fff001fee4d = 0x97;
    *(uint8_t*)0x7fff001fee4c = 0x58;
    *(uint8_t*)0x7fff001fee4b = 0xc3;
    *(uint8_t*)0x7fff001fee4a = 0xa4;
    *(uint8_t*)0x7fff001fee49 = 0x7a;
    *(uint64_t*)0x7fff001fee48 = v10294;

    // 0x141ccc20a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10318;

    // 0x141ccc2c2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee3f = 0xff;
    *(uint8_t*)0x7fff001fee3e = 0x28;
    *(uint8_t*)0x7fff001fee3d = 0x78;
    *(uint8_t*)0x7fff001fee3c = 0xb1;
    *(uint8_t*)0x7fff001fee3b = 0x85;
    *(uint8_t*)0x7fff001fee3a = 0xa4;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = v10545;

    // 0x141ccc302: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0x1c;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0xed;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v10625;

    // 0x141ccc320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10664;

    // 0x141ccc371: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe2;
    *(uint8_t*)0x7fff001fed86 = 0xf4;
    *(uint8_t*)0x7fff001fed85 = 0xa4;
    *(uint8_t*)0x7fff001fed84 = 0xd6;
    *(uint8_t*)0x7fff001fed83 = 0xcc;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0x75;
    *(uint64_t*)0x7fff001fed80 = v10759;

    // 0x141ccc386: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10783;

    // 0x141ccc3b9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed7f = 0x7a;
    *(uint8_t*)0x7fff001fed7e = 0x85;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xf0;
    *(uint8_t*)0x7fff001fed7b = 0xf6;
    *(uint8_t*)0x7fff001fed7a = 0x1e;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v10852;

    // 0x141ccc4a7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11120;

    // 0x141ccc4f4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd3abd9ef486fb4a7;

    // 0x141ccc506: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0x39;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0xa9;
    *(uint64_t*)0x7fff001fed88 = v11232;

    // 0x141ccc548: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee1f = 0xd2;
    *(uint8_t*)0x7fff001fee1e = 0xdd;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0xf7;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0xfc;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v11309;

    // 0x141ccc59d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11296;

    // 0x141ccc5ab: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee87 = 0xaa;
    *(uint8_t*)0x7fff001fee86 = 0xc4;
    *(uint8_t*)0x7fff001fee85 = 0x33;
    *(uint8_t*)0x7fff001fee84 = 0x7a;
    *(uint8_t*)0x7fff001fee83 = 0x97;
    *(uint8_t*)0x7fff001fee82 = 0xe4;
    *(uint8_t*)0x7fff001fee81 = 0xc9;
    *(uint64_t*)0x7fff001fee80 = v11444;

    // 0x141ccc600: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v11580;

    // 0x141ccc646: and ecx, 0x2370f3
    *(bytes<0>*)<sym> = t434;

    // 0x141ccc64c: cmp rsi, rdx
    *(bytes<0>*)<sym> = t435;

    // 0x141ccc64f: adc r14d, 0
    *(bytes<0>*)<sym> = t436;

    // 0x141ccc656: cmp rsi, rax
    *(bytes<0>*)<sym> = t437;

    // 0x141ccc659: sbb r14d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x141ccc66e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x38;
    *(uint8_t*)0x7fff001fedfc = 0xb8;
    *(uint8_t*)0x7fff001fedfb = 0xa2;
    *(uint8_t*)0x7fff001fedfa = 0x9c;
    *(uint8_t*)0x7fff001fedf9 = 0x39;
    *(uint64_t*)0x7fff001fedf8 = v11710;

    // 0x141ccc672: add r14d, 0x11b879
    *(bytes<0>*)<sym> = t439;

    // 0x141ccc68d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11486;

    // 0x141ccc6ba: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11569;

    // 0x141ccc71e: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccc726: cmp r9, rax
    *(bytes<0>*)<sym> = v11903;

    // 0x141ccc76a: mov esi, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x141ccc76d: and esi, 0xfff80
    *(bytes<0>*)<sym> = t441;

    // 0x141ccc773: shr esi, 7
    *(bytes<0>*)<sym> = t442;

    // 0x141ccc780: and r10d, 0x7f
    *(bytes<0>*)<sym> = t443;

    // 0x141ccc7c6: mov ebx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x141ccc7c8: and ebx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141ccc7ca: cmp r10, rdx
    *(bytes<0>*)<sym> = t446;

    // 0x141ccc7cd: adc eax, esi
    *(bytes<0>*)<sym> = t447;

    // 0x141ccc7d2: cmp r10, r9
    *(bytes<0>*)<sym> = t448;

    // 0x141ccc7d5: sbb eax, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x141ccc818: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee57 = t450;
    *(uint8_t*)0x7fff001fee56 = t451;
    *(uint8_t*)0x7fff001fee55 = t452;
    *(uint8_t*)0x7fff001fee54 = t453;
    *(uint8_t*)0x7fff001fee53 = t454;
    *(uint8_t*)0x7fff001fee52 = t455;
    *(uint8_t*)0x7fff001fee51 = t456;
    *(uint64_t*)0x7fff001fee50 = v12325;

    // 0x141ccc83b: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xfffffe397ba9a9fe;

    // 0x141ccc846: cmp rbx, r15
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ccc96f: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001feebf = 0xaa;
    *(uint8_t*)0x7fff001feebe = 0xc4;
    *(uint8_t*)0x7fff001feebd = 0x33;
    *(uint8_t*)0x7fff001feebc = 0x7a;
    *(uint8_t*)0x7fff001feebb = 0x97;
    *(uint8_t*)0x7fff001feeba = 0xe4;
    *(uint8_t*)0x7fff001feeb9 = 0xc9;
    *(uint64_t*)0x7fff001feeb8 = v12757;

    // 0x141ccc979: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v12770;

    // 0x141ccc97d: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001feeef = t464;
    *(uint8_t*)0x7fff001feeee = t465;
    *(uint8_t*)0x7fff001feeed = t466;
    *(uint8_t*)0x7fff001feeec = t467;
    *(uint8_t*)0x7fff001feeeb = t468;
    *(uint8_t*)0x7fff001feeea = t469;
    *(uint8_t*)0x7fff001feee9 = t470;
    *(uint64_t*)0x7fff001feee8 = v11830;

    // 0x141ccc981: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12040;

    // 0x141ccc989: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
    *(uint64_t*)0x7fff001fef40 = v12805;

    // 0x141ccc990: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fefa7 = t478;
    *(uint8_t*)0x7fff001fefa6 = t479;
    *(uint8_t*)0x7fff001fefa5 = t480;
    *(uint8_t*)0x7fff001fefa4 = t481;
    *(uint8_t*)0x7fff001fefa3 = t482;
    *(uint8_t*)0x7fff001fefa2 = t483;
    *(uint8_t*)0x7fff001fefa1 = t484;
    *(uint64_t*)0x7fff001fefa0 = v12510;

    // 0x141ccc997: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12604;

    // 0x141ccc99e: mov qword ptr [rsi + 0x100], r15
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12658;

    // 0x141ccc9a5: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001ff00f = t485;
    *(uint8_t*)0x7fff001ff00e = t486;
    *(uint8_t*)0x7fff001ff00d = t487;
    *(uint8_t*)0x7fff001ff00c = t488;
    *(uint8_t*)0x7fff001ff00b = t489;
    *(uint8_t*)0x7fff001ff00a = t490;
    *(uint8_t*)0x7fff001ff009 = t491;
    *(uint64_t*)0x7fff001ff008 = v12688;

    // 0x141ccc9ac: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001ff017 = t492;
    *(uint8_t*)0x7fff001ff016 = t493;
    *(uint8_t*)0x7fff001ff015 = t494;
    *(uint8_t*)0x7fff001ff014 = t495;
    *(uint8_t*)0x7fff001ff013 = t496;
    *(uint8_t*)0x7fff001ff012 = t497;
    *(uint8_t*)0x7fff001ff011 = t498;
    *(uint64_t*)0x7fff001ff010 = v12714;

    // 0x141ccc9d2: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t499;
    *(uint8_t*)0x7fff001ff02e = t500;
    *(uint8_t*)0x7fff001ff02d = t501;
    *(uint8_t*)0x7fff001ff02c = t502;
    *(uint8_t*)0x7fff001ff02b = t503;
    *(uint8_t*)0x7fff001ff02a = t504;
    *(uint8_t*)0x7fff001ff029 = t505;
    *(uint64_t*)0x7fff001ff028 = v12913;

    // 0x141ccca1c: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001ff057 = 0xa5;
    *(uint8_t*)0x7fff001ff056 = 0xe0;
    *(uint8_t*)0x7fff001ff055 = 0xb6;
    *(uint8_t*)0x7fff001ff054 = 0x13;
    *(uint8_t*)0x7fff001ff053 = 0xbb;
    *(uint8_t*)0x7fff001ff052 = 0xb7;
    *(uint8_t*)0x7fff001ff051 = 0x6d;
    *(uint64_t*)0x7fff001ff050 = v12980;

    // 0x1403aa5b3: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3a;
    *(uint8_t*)0x7fff001feeb1 = 0xa5;
    *(uint64_t*)0x7fff001feeb0 = 0x1403aa5b8;
```
