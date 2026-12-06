# Devirtualized pseudocode — chain bdll_1803d6688

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6688` |
| seed | `0xbc6ec77dc34923db` |
| insns_emulated | `3446` |
| expected_insns | `833` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8f1a0a6ab2a6978` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 6034 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1065 |
| constant-only writes after fold  | 1065 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0xf8f1a0a6ab2a55fa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xca8f3b17669fa838
   rsp = 0x7fff001fef18
   rip = 0xf8f1a0a6ab2a697a
```

## CSE common sub-expressions

```
    t1 = (v3057 ^ v3055)
    t2 = (v3059 * v3055)
    t3 = (v3070 >> 0x3c)
    t4 = (v3079 >> 0x20)
    t5 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
    t6 = (v3088 ^ v3066)
    t7 = (v3103 * v3055)
    t8 = (v3116 ^ v3114)
    t9 = (v3118 * v3114)
   t10 = (v3129 >> 0x3c)
   t11 = (v3138 >> 0x20)
   t12 = (v3140 >> (zext<64>(extract<7:0>(v3131)) & 0x3f))
   t13 = (v3147 ^ v3125)
   t14 = (v3154 * v3114)
   t15 = (v3161 ^ v3110)
   t16 = (v3172 ^ v3165)
   t17 = (v3183 ^ v3181)
   t18 = (v3185 * v3181)
   t19 = (v3196 >> 0x3c)
   t20 = (v3205 >> 0x20)
   t21 = (v3207 >> (zext<64>(extract<7:0>(v3198)) & 0x3f))
   t22 = (v3214 ^ v3192)
   t23 = (v3221 * v3181)
   t24 = (v3228 ^ v3110)
   t25 = (v3239 ^ v3232)
   t26 = (v3241 | v3174)
   t27 = concat(0x0, ((v3260 == 1) ? 0x1 : 0x0))
   t28 = (v3266 ^ v3264)
   t29 = (v3268 * v3264)
   t30 = (v3279 >> 0x3c)
   t31 = (v3288 >> 0x20)
   t32 = (v3290 >> (zext<64>(extract<7:0>(v3281)) & 0x3f))
   t33 = (v3297 ^ v3275)
   t34 = (v3304 * v3264)
   t35 = (v3311 ^ v3110)
   t36 = concat(0x0, ((v3330 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3336)
   t38 = (v3344 * v3366)
   t39 = (v3368 + v2234)
   t40 = (v3503 ^ v3412)
   t41 = (v3036 ^ v4028)
   t42 = (v4030 * v4028)
   t43 = (v4041 >> 0x3c)
   t44 = (v4050 >> 0x20)
   t45 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t46 = (v4059 ^ v4037)
   t47 = (v4073 * v4028)
   t48 = (v4117 ^ v3110)
   t49 = (v4284 + v4121)
   t50 = (v4286 * v3337)
   t51 = (v4322 - v4294)
   t52 = (v4332 + v4294)
   t53 = (v4525 - v4532)
   t54 = (v4548 + v4540)
   t55 = (v4574 ^ v4570)
   t56 = (v4576 * v4570)
   t57 = (v4587 >> 0x3c)
   t58 = (v4596 >> 0x20)
   t59 = (v4598 >> (zext<64>(extract<7:0>(v4589)) & 0x3f))
   t60 = (v4605 ^ v4583)
   t61 = (v4621 ^ v4619)
   t62 = (v4623 * v4619)
   t63 = (v4634 >> 0x3c)
   t64 = (v4643 >> 0x20)
   t65 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t66 = (v4612 * v4570)
   t67 = (v4652 ^ v4630)
   t68 = (v4663 * v4619)
   t69 = (v4685 - v4562)
   t70 = (v4670 ^ v4659)
   t71 = concat(0x0, ((v4734 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4738)
   t73 = (v4748 ^ v4746)
   t74 = (v4750 * v4746)
   t75 = (v4761 >> 0x3c)
   t76 = (v4770 >> 0x20)
   t77 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
   t78 = (v4779 ^ v4757)
   t79 = (v4786 * v4746)
   t80 = (v4793 ^ v4659)
   t81 = concat(0x0, ((v4819 == 1) ? 0x1 : 0x0))
   t82 = (v4825 ^ v4823)
   t83 = (v4827 * v4823)
   t84 = (v4838 >> 0x3c)
   t85 = (v4847 >> 0x20)
   t86 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t87 = (v4856 ^ v4834)
   t88 = (v4863 * v4823)
   t89 = (v4870 ^ v4659)
   t90 = concat(0x0, ((v4889 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4895)
   t92 = zext<?>(v4903)
   t93 = (v4926 ^ v4924)
   t94 = (v4928 * v4924)
   t95 = (v4939 >> 0x3c)
   t96 = (v4948 >> 0x20)
   t97 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
   t98 = (v4957 ^ v4935)
   t99 = (v4964 * v4924)
  t100 = (v4971 ^ v4659)
  t101 = (v4993 - v4562)
  t102 = (v4995 - v4708)
  t103 = (v5011 + v5003)
  t104 = (v5013 * v4911)
  t105 = (v4708 + v5206)
  t106 = (v5210 + v4562)
  t107 = (v5233 - v5212)
  t108 = (v5212 + v3425)
  t109 = (v5243 + v5264)
  t110 = (v5436 - v4562)
  t111 = (v5438 - v4708)
  t112 = (v5446 - v5206)
  t113 = (v5454 - v5264)
  t114 = (v5470 + v5462)
  t115 = (v5516 - v5509)
  t116 = (v5526 + v5518)
  t117 = concat(extract<63:8>(v5264), 0x0)
  t118 = (v5576 | v4695)
  t119 = (v5585 | v5589)
  t120 = (v5620 * v5528)
  t121 = (v5633 + v5627)
  t122 = (v5673 * v5675)
  t123 = (v5683 * v5675)
  t124 = (v5689 * v5685)
  t125 = (v5691 + v5677)
  t126 = (v5703 * v5685)
  t127 = (v5736 * v5675)
  t128 = (v5742 * v5675)
  t129 = (v5738 + v5705)
  t130 = (v5728 + v5757)
  t131 = (v5705 - v5773)
  t132 = (v5790 + v5744)
  t133 = (v5695 + v5773)
  t134 = (v5814 - v5773)
  t135 = (v5798 * v5587)
  t136 = (v5806 + v5843)
  t137 = (v5822 - v5843)
  t138 = (v5872 + v5847)
  t139 = (v5895 * v5897)
  t140 = (v5903 * v5897)
  t141 = (v5909 * v5905)
  t142 = (v5911 + v5899)
  t143 = (v5932 * v5905)
  t144 = (v5948 * v5897)
  t145 = (v5954 * v5897)
  t146 = (v5950 + v5934)
  t147 = (v5940 + v5960)
  t148 = (v5934 - v5976)
  t149 = (v5980 + v5956)
  t150 = (v5960 + v3621)
  t151 = (v5915 + v5976)
  t152 = (v5996 - v5976)
  t153 = (v5988 * v5830)
  t154 = (v6004 + v6020)
  t155 = (v6012 - v6020)
  t156 = (v6040 + v6024)
  t157 = concat(extract<63:8>(v5830), 0x0)
  t158 = concat(extract<63:8>(v6024), 0x0)
  t159 = concat(extract<63:8>(v5897), 0x0)
  t160 = (v6353 * v6372)
  t161 = (v6378 * v6374)
  t162 = (v6380 + v6362)
  t163 = (v6392 * v6374)
  t164 = (v6394 + v6368)
  t165 = (v6398 + v3404)
  t166 = (v6384 + v6416)
  t167 = (v6420 - v6416)
  t168 = (v6428 - v6416)
  t169 = (v6444 * v6460)
  t170 = (v6436 + v6462)
  t171 = (v6452 - v6462)
  t172 = (v6482 + v6466)
  t173 = (v6509 * v6372)
  t174 = (v6521 + v6517)
  t175 = (v6517 - v6531)
  t176 = (v6543 + v6535)
  t177 = (v6565 + v6557)
  t178 = (v6567 * v6460)
  t179 = (v6460 | v6372)
  t180 = (v6579 * v6590)
  t181 = (v5429 - v6598)
  t182 = (v6610 + v6602)
  t183 = (v6598 + v6588)
  t184 = (v6628 + v6620)
  t185 = (v6663 - v6665)
  t186 = (v6675 + v6665)
  t187 = (v6687 - v6679)
  t188 = (v6697 + v6689)
  t189 = (v6699 * v4904)
  t190 = (v6679 + v6588)
  t191 = (v6719 + v6711)
  t192 = (v6721 + v6707)
  t193 = (v6557 - v6575)
  t194 = (v6756 + v6748)
  t195 = (v6748 - v6766)
  t196 = (v6778 + v6770)
  t197 = (v6531 + v3383)
  t198 = (v6800 + v6575)
  t199 = (v6808 + v6766)
  t200 = (v6832 + v6824)
  t201 = (v6834 + v5486)
  t202 = (v7066 * v7064)
  t203 = (v7072 >> 0x20)
  t204 = (v7081 >> 0x3c)
  t205 = (v7074 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t206 = (v7090 ^ v7068)
  t207 = (v7101 * v7064)
  t208 = (v7108 ^ v7058)
  t209 = (v7145 * v7112)
  t210 = -(v7147)
  t211 = (v7163 * v7112)
  t212 = -(v7165)
  t213 = (v7062 * v7112)
  t214 = -(v7198)
  t215 = (v7210 * v7112)
  t216 = (v7216 ^ v7058)
  t217 = (v7218 ^ v7212)
  t218 = (v7097 * v7112)
  t219 = (v7236 - v7232)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2051)
  t270 = extract<55:48>(v2051)
  t271 = extract<47:40>(v2051)
  t272 = extract<39:32>(v2051)
  t273 = extract<31:24>(v2051)
  t274 = extract<23:16>(v2051)
  t275 = extract<15:8>(v2051)
  t276 = extract<63:56>(v2247)
  t277 = extract<55:48>(v2247)
  t278 = extract<47:40>(v2247)
  t279 = extract<39:32>(v2247)
  t280 = extract<31:24>(v2247)
  t281 = extract<23:16>(v2247)
  t282 = extract<15:8>(v2247)
  t283 = extract<63:56>(v2058)
  t284 = extract<55:48>(v2058)
  t285 = extract<47:40>(v2058)
  t286 = extract<39:32>(v2058)
  t287 = extract<31:24>(v2058)
  t288 = extract<23:16>(v2058)
  t289 = extract<15:8>(v2058)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = (v3315 - v3322)
  t305 = (extract<31:0>(v3334) & extract<31:0>(v3262))
  t306 = extract<63:56>(v3337)
  t307 = extract<55:48>(v3337)
  t308 = extract<47:40>(v3337)
  t309 = extract<39:32>(v3337)
  t310 = extract<31:24>(v3336)
  t311 = extract<23:16>(v3336)
  t312 = extract<15:8>(v3336)
  t313 = extract<63:56>(v3383)
  t314 = extract<55:48>(v3383)
  t315 = extract<47:40>(v3383)
  t316 = extract<39:32>(v3383)
  t317 = extract<31:24>(v3383)
  t318 = extract<23:16>(v3383)
  t319 = extract<15:8>(v3383)
  t320 = extract<63:56>(v3438)
  t321 = extract<55:48>(v3438)
  t322 = extract<47:40>(v3438)
  t323 = extract<39:32>(v3438)
  t324 = extract<31:24>(v3438)
  t325 = extract<23:16>(v3438)
  t326 = extract<15:8>(v3438)
  t327 = extract<63:56>(v3451)
  t328 = extract<55:48>(v3451)
  t329 = extract<47:40>(v3451)
  t330 = extract<39:32>(v3451)
  t331 = extract<31:24>(v3451)
  t332 = extract<23:16>(v3451)
  t333 = extract<15:8>(v3451)
  t334 = extract<63:56>(v3464)
  t335 = extract<55:48>(v3464)
  t336 = extract<47:40>(v3464)
  t337 = extract<39:32>(v3464)
  t338 = extract<31:24>(v3464)
  t339 = extract<23:16>(v3464)
  t340 = extract<15:8>(v3464)
  t341 = extract<63:56>(v3490)
  t342 = extract<55:48>(v3490)
  t343 = extract<47:40>(v3490)
  t344 = extract<39:32>(v3490)
  t345 = extract<31:24>(v3490)
  t346 = extract<23:16>(v3490)
  t347 = extract<15:8>(v3490)
  t348 = extract<63:56>(v3621)
  t349 = extract<55:48>(v3621)
  t350 = extract<47:40>(v3621)
  t351 = extract<39:32>(v3621)
  t352 = extract<31:24>(v3621)
  t353 = extract<23:16>(v3621)
  t354 = extract<15:8>(v3621)
  t355 = extract<63:56>(v4121)
  t356 = extract<55:48>(v4121)
  t357 = extract<47:40>(v4121)
  t358 = extract<39:32>(v4121)
  t359 = extract<31:24>(v4121)
  t360 = extract<23:16>(v4121)
  t361 = extract<15:8>(v4121)
  t362 = (v4712 - v4719)
  t363 = (extract<31:0>(v4736) & 0x1)
  t364 = (v4797 - v4804)
  t365 = (v4874 - v4881)
  t366 = (extract<31:0>(v4893) & extract<31:0>(v4821))
  t367 = (v4895 & v4738)
  t368 = extract<63:56>(v4904)
  t369 = extract<55:48>(v4904)
  t370 = extract<47:40>(v4904)
  t371 = extract<39:32>(v4904)
  t372 = extract<31:24>(v4903)
  t373 = extract<23:16>(v4903)
  t374 = extract<15:8>(v4903)
  t375 = extract<63:56>(v4975)
  t376 = extract<55:48>(v4975)
  t377 = extract<47:40>(v4975)
  t378 = extract<39:32>(v4975)
  t379 = extract<31:24>(v4975)
  t380 = extract<23:16>(v4975)
  t381 = extract<15:8>(v4975)
  t382 = extract<63:56>(v5486)
  t383 = extract<55:48>(v5486)
  t384 = extract<47:40>(v5486)
  t385 = extract<39:32>(v5486)
  t386 = extract<31:24>(v5486)
  t387 = extract<23:16>(v5486)
  t388 = extract<15:8>(v5486)
  t389 = extract<63:56>(v5494)
  t390 = extract<55:48>(v5494)
  t391 = extract<47:40>(v5494)
  t392 = extract<39:32>(v5494)
  t393 = extract<31:24>(v5494)
  t394 = extract<23:16>(v5494)
  t395 = extract<15:8>(v5494)
  t396 = extract<63:56>(v5641)
  t397 = extract<55:48>(v5641)
  t398 = extract<47:40>(v5641)
  t399 = extract<39:32>(v5641)
  t400 = extract<31:24>(v5641)
  t401 = extract<23:16>(v5641)
  t402 = extract<15:8>(v5641)
  t403 = extract<63:56>(v5587)
  t404 = extract<55:48>(v5587)
  t405 = extract<47:40>(v5587)
  t406 = extract<39:32>(v5587)
  t407 = extract<31:24>(v5587)
  t408 = extract<23:16>(v5587)
  t409 = extract<15:8>(v5587)
  t410 = extract<63:56>(v5876)
  t411 = extract<55:48>(v5876)
  t412 = extract<47:40>(v5876)
  t413 = extract<39:32>(v5876)
  t414 = extract<31:24>(v5876)
  t415 = extract<23:16>(v5876)
  t416 = extract<15:8>(v5876)
  t417 = extract<63:56>(v6044)
  t418 = extract<55:48>(v6044)
  t419 = extract<47:40>(v6044)
  t420 = extract<39:32>(v6044)
  t421 = extract<31:24>(v6044)
  t422 = extract<23:16>(v6044)
  t423 = extract<15:8>(v6044)
  t424 = extract<63:56>(v6486)
  t425 = extract<55:48>(v6486)
  t426 = extract<47:40>(v6486)
  t427 = extract<39:32>(v6486)
  t428 = extract<31:24>(v6486)
  t429 = extract<23:16>(v6486)
  t430 = extract<15:8>(v6486)
  t431 = extract<63:56>(v6644)
  t432 = extract<55:48>(v6644)
  t433 = extract<47:40>(v6644)
  t434 = extract<39:32>(v6644)
  t435 = extract<31:24>(v6644)
  t436 = extract<23:16>(v6644)
  t437 = extract<15:8>(v6644)
  t438 = extract<63:56>(v6729)
  t439 = extract<55:48>(v6729)
  t440 = extract<47:40>(v6729)
  t441 = extract<39:32>(v6729)
  t442 = extract<31:24>(v6729)
  t443 = extract<23:16>(v6729)
  t444 = extract<15:8>(v6729)
  t445 = extract<63:56>(v6898)
  t446 = extract<55:48>(v6898)
  t447 = extract<47:40>(v6898)
  t448 = extract<39:32>(v6898)
  t449 = extract<31:24>(v6898)
  t450 = extract<23:16>(v6898)
  t451 = extract<15:8>(v6898)
  t452 = extract<63:56>(v6902)
  t453 = extract<55:48>(v6902)
  t454 = extract<47:40>(v6902)
  t455 = extract<39:32>(v6902)
  t456 = extract<31:24>(v6902)
  t457 = extract<23:16>(v6902)
  t458 = extract<15:8>(v6902)
  t459 = extract<63:56>(v6922)
  t460 = extract<55:48>(v6922)
  t461 = extract<47:40>(v6922)
  t462 = extract<39:32>(v6922)
  t463 = extract<31:24>(v6922)
  t464 = extract<23:16>(v6922)
  t465 = extract<15:8>(v6922)
  t466 = extract<63:56>(v6918)
  t467 = extract<55:48>(v6918)
  t468 = extract<47:40>(v6918)
  t469 = extract<39:32>(v6918)
  t470 = extract<31:24>(v6918)
  t471 = extract<23:16>(v6918)
  t472 = extract<15:8>(v6918)
  t473 = extract<63:56>(v6876)
  t474 = extract<55:48>(v6876)
  t475 = extract<47:40>(v6876)
  t476 = extract<39:32>(v6876)
  t477 = extract<31:24>(v6876)
  t478 = extract<23:16>(v6876)
  t479 = extract<15:8>(v6876)
  t480 = extract<63:56>(v6932)
  t481 = extract<55:48>(v6932)
  t482 = extract<47:40>(v6932)
  t483 = extract<39:32>(v6932)
  t484 = extract<31:24>(v6932)
  t485 = extract<23:16>(v6932)
  t486 = extract<15:8>(v6932)
  t487 = extract<63:56>(v6910)
  t488 = extract<55:48>(v6910)
  t489 = extract<47:40>(v6910)
  t490 = extract<39:32>(v6910)
  t491 = extract<31:24>(v6910)
  t492 = extract<23:16>(v6910)
  t493 = extract<15:8>(v6910)
  t494 = extract<63:56>(v7060)
  t495 = extract<55:48>(v7060)
  t496 = extract<47:40>(v7060)
  t497 = extract<39:32>(v7060)
  t498 = extract<31:24>(v7060)
  t499 = extract<23:16>(v7060)
  t500 = extract<15:8>(v7060)
  t501 = extract<63:56>(v7181)
  t502 = extract<55:48>(v7181)
  t503 = extract<47:40>(v7181)
  t504 = extract<39:32>(v7181)
  t505 = extract<31:24>(v7181)
  t506 = extract<23:16>(v7181)
  t507 = extract<15:8>(v7181)
  t508 = extract<63:56>(v7232)
  t509 = extract<55:48>(v7232)
  t510 = extract<47:40>(v7232)
  t511 = extract<39:32>(v7232)
  t512 = extract<31:24>(v7232)
  t513 = extract<23:16>(v7232)
  t514 = extract<15:8>(v7232)
  t515 = extract<7:0>(v7249)
  t516 = (0x2 * extract<7:0>(v7249))
  t517 = (0x3 * extract<7:0>(v7249))
  t518 = (0x4 * extract<7:0>(v7249))
  t519 = (0x5 * extract<7:0>(v7249))
  t520 = (0x6 * extract<7:0>(v7249))
  t521 = (0x7 * extract<7:0>(v7249))
  t522 = (0x8 * extract<7:0>(v7249))
  t523 = (0x9 * extract<7:0>(v7249))
  t524 = (0xa * extract<7:0>(v7249))
  t525 = (0xb * extract<7:0>(v7249))
  t526 = (0xc * extract<7:0>(v7249))
  t527 = (0xd * extract<7:0>(v7249))
  t528 = (0xe * extract<7:0>(v7249))
  t529 = (0xf * extract<7:0>(v7249))
  t530 = (0x10 * extract<7:0>(v7249))
  t531 = (0x11 * extract<7:0>(v7249))
  t532 = (0x12 * extract<7:0>(v7249))
  t533 = (0x13 * extract<7:0>(v7249))
  t534 = (0x14 * extract<7:0>(v7249))
  t535 = (0x15 * extract<7:0>(v7249))
  t536 = (0x16 * extract<7:0>(v7249))
  t537 = (0x17 * extract<7:0>(v7249))
  t538 = (0x18 * extract<7:0>(v7249))
  t539 = (0x19 * extract<7:0>(v7249))
  t540 = (0x1a * extract<7:0>(v7249))
  t541 = (0x1b * extract<7:0>(v7249))
  t542 = (0x1c * extract<7:0>(v7249))
  t543 = (0x1d * extract<7:0>(v7249))
  t544 = (0x1e * extract<7:0>(v7249))
  t545 = (0x1f * extract<7:0>(v7249))
  t546 = (0x20 * extract<7:0>(v7249))
  t547 = (0x21 * extract<7:0>(v7249))
  t548 = (0x22 * extract<7:0>(v7249))
  t549 = (0x23 * extract<7:0>(v7249))
  t550 = (0x24 * extract<7:0>(v7249))
  t551 = (0x25 * extract<7:0>(v7249))
  t552 = (0x26 * extract<7:0>(v7249))
  t553 = (0x27 * extract<7:0>(v7249))
  t554 = (0x28 * extract<7:0>(v7249))
  t555 = (0x29 * extract<7:0>(v7249))
  t556 = (0x2a * extract<7:0>(v7249))
  t557 = (0x2b * extract<7:0>(v7249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801729f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180830a76: mov rbp, rsp
    rbp = v2770;

    // 0x180830a80: mov r13, r12
    r13 = v2673;

    // 0x180830a83: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180830a8b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180830ac3: mov r9, rcx
    r9 = v2838;

    // 0x180830b01: mov rax, rdx
    rax = v2794;

    // 0x180830b0b: mov rcx, r14
    rcx = v2934;

    // 0x180830b1e: imul rdx, rsi
    rdx = v2954;

    // 0x180830b5b: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180830b60: imul rbx, rsi
    rbx = v3012;

    // 0x180830b64: mov r8, rsi
    r8 = v2983;

    // 0x180830b75: mov r12, r9
    r12 = v3036;

    // 0x180830b78: xor r12, r15
    r12 = t1;

    // 0x180830b7b: imul r12, r15
    r12 = t2;

    // 0x180830b7f: mov rcx, r12
    rcx = v3066;

    // 0x180830b82: shr rcx, 0x3c
    rcx = t3;

    // 0x180830b86: mov rdx, r12
    rdx = v3066;

    // 0x180830b89: shr rdx, 0x20
    rdx = t4;

    // 0x180830b8d: shr rdx, cl
    rdx = t5;

    // 0x180830b93: xor rdx, r12
    rdx = t6;

    // 0x180830b96: imul rdx, r15
    rdx = t7;

    // 0x180830ba4: mov r15, r9
    r15 = v3036;

    // 0x180830ba7: xor r15, rbx
    r15 = t8;

    // 0x180830baa: imul r15, rbx
    r15 = t9;

    // 0x180830bae: mov rcx, r15
    rcx = v3125;

    // 0x180830bb1: shr rcx, 0x3c
    rcx = t10;

    // 0x180830bb5: mov r12, r15
    r12 = v3125;

    // 0x180830bb8: shr r12, 0x20
    r12 = t11;

    // 0x180830bbc: shr r12, cl
    r12 = t12;

    // 0x180830bbf: xor r12, r15
    r12 = t13;

    // 0x180830bc2: imul r12, rbx
    r12 = t14;

    // 0x180830bc6: xor r12, rdx
    r12 = t15;

    // 0x180830bd3: xor r15, r12
    r15 = t16;

    // 0x180830be0: mov rsi, r9
    rsi = v3036;

    // 0x180830be3: xor rsi, rbx
    rsi = t17;

    // 0x180830be6: imul rsi, rbx
    rsi = t18;

    // 0x180830bea: mov rcx, rsi
    rcx = v3192;

    // 0x180830bed: shr rcx, 0x3c
    rcx = t19;

    // 0x180830bf1: mov r12, rsi
    r12 = v3192;

    // 0x180830bf4: shr r12, 0x20
    r12 = t20;

    // 0x180830bf8: shr r12, cl
    r12 = t21;

    // 0x180830bfb: xor r12, rsi
    r12 = t22;

    // 0x180830bfe: imul r12, rbx
    r12 = t23;

    // 0x180830c02: xor r12, rdx
    r12 = t24;

    // 0x180830c0f: xor rcx, r12
    rcx = t25;

    // 0x180830c14: or rcx, r15
    rcx = t26;

    // 0x180830c17: sete bl
    rbx = t27;

    // 0x180830c24: mov r15, r9
    r15 = v3036;

    // 0x180830c27: xor r15, rsi
    r15 = t28;

    // 0x180830c2a: imul r15, rsi
    r15 = t29;

    // 0x180830c2e: mov rcx, r15
    rcx = v3275;

    // 0x180830c31: shr rcx, 0x3c
    rcx = t30;

    // 0x180830c35: mov r12, r15
    r12 = v3275;

    // 0x180830c38: shr r12, 0x20
    r12 = t31;

    // 0x180830c3c: shr r12, cl
    r12 = t32;

    // 0x180830c3f: xor r12, r15
    r12 = t33;

    // 0x180830c42: imul r12, rsi
    r12 = t34;

    // 0x180830c46: xor r12, rdx
    r12 = t35;

    // 0x180830c5b: sete cl
    rcx = t36;

    // 0x180830c5e: and ecx, ebx
    rcx = t37;

    // 0x180830c60: mov rsi, rcx
    rsi = v3337;

    // 0x180830c7e: imul rsi, r15
    rsi = t38;

    // 0x180830c86: add rsi, qword ptr [r13 + 0x50]
    rsi = t39;

    // 0x180830c9e: mov r12, rsi
    r12 = v3404;

    // 0x180830ca8: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x180830cb0: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180830cbb: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180830cc6: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180830cd4: mov rax, qword ptr [r13 + 0x170]
    rax = v2411;

    // 0x180830cdf: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x180830cea: mov r11, qword ptr [r13 + 0x120]
    r11 = v2058;

    // 0x180830d03: sub rbx, r13
    rbx = v3509;

    // 0x180830d0a: imul rbx, qword ptr [rbp - 0x30]
    rbx = v3511;

    // 0x180830d37: imul rsi, rcx
    rsi = v3553;

    // 0x180830d3b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x180830d63: xor r11, r12
    r11 = t40;

    // 0x180830e33: imul r8, qword ptr [rbp - 8]
    r8 = v3893;

    // 0x180830e48: mov r14, qword ptr [rbp - 0x18]
    r14 = v2838;

    // 0x180830e4c: imul rsi, r14
    rsi = v3932;

    // 0x180830e7b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4009;

    // 0x180830e8d: xor r9, rdi
    r9 = t41;

    // 0x180830e90: imul r9, rdi
    r9 = t42;

    // 0x180830e94: mov rcx, r9
    rcx = v4037;

    // 0x180830e97: shr rcx, 0x3c
    rcx = t43;

    // 0x180830e9b: mov rsi, r9
    rsi = v4037;

    // 0x180830e9e: shr rsi, 0x20
    rsi = t44;

    // 0x180830ea2: shr rsi, cl
    rsi = t45;

    // 0x180830ea5: xor rsi, r9
    rsi = t46;

    // 0x180830ea8: mov r11, rsi
    r11 = v4066;

    // 0x180830eb5: mov r12, qword ptr [rbp - 0x58]
    r12 = v3477;

    // 0x180830eb9: mov r8, r12
    r8 = v4077;

    // 0x180830ebc: xor r8, rax
    r8 = v4075;

    // 0x180830ec3: mov rcx, r8
    rcx = v4088;

    // 0x180830eca: mov rsi, r8
    rsi = v4088;

    // 0x180830ed4: imul r11, rdi
    r11 = t47;

    // 0x180830ed8: xor r11, rdx
    r11 = t48;

    // 0x180830ef3: mov rdi, r12
    rdi = v4077;

    // 0x180830ef6: xor rdi, rax
    rdi = v4150;

    // 0x180830efd: mov rcx, rdi
    rcx = v4161;

    // 0x180830f04: mov rdx, rdi
    rdx = v4161;

    // 0x180830f22: mov rdi, r12
    rdi = v4077;

    // 0x180830f25: xor rdi, rax
    rdi = v4208;

    // 0x180830f2c: mov rcx, rdi
    rcx = v4219;

    // 0x180830f33: mov r8, rdi
    r8 = v4219;

    // 0x180830f6b: add rsi, r11
    rsi = t49;

    // 0x180830f6e: imul rsi, qword ptr [rbp - 0x48]
    rsi = t50;

    // 0x180830f76: mov r13, r10
    r13 = v2796;

    // 0x180830f79: mov r9, qword ptr [rbp - 8]
    r9 = v2870;

    // 0x180830f8e: sub rdi, rsi
    rdi = t51;

    // 0x180830f91: imul rdi, rax
    rdi = v4324;

    // 0x180830fac: mov r11, r12
    r11 = v4077;

    // 0x180830faf: xor r11, r8
    r11 = v4356;

    // 0x180830fb6: mov rcx, r11
    rcx = v4367;

    // 0x180830fbd: mov rbx, r11
    rbx = v4367;

    // 0x180830fd1: mov r10, r9
    r10 = v4407;

    // 0x180830fed: mov r9, rax
    r9 = v4450;

    // 0x180830ffa: mov r8, r12
    r8 = v4077;

    // 0x180830ffd: xor r8, rax
    r8 = v4454;

    // 0x180831004: mov rcx, r8
    rcx = v4465;

    // 0x18083100b: mov r11, r8
    r11 = v4465;

    // 0x18083102a: add rdi, rsi
    rdi = t52;

    // 0x18083102d: sub r11, rdi
    r11 = t53;

    // 0x18083103a: add r10, r11
    r10 = t54;

    // 0x180831041: add r10, rdi
    r10 = v4532;

    // 0x18083104e: mov r11, qword ptr [rbp - 0x10]
    r11 = v3490;

    // 0x180831052: mov rsi, r11
    rsi = v4572;

    // 0x180831055: xor rsi, rax
    rsi = t55;

    // 0x180831058: imul rsi, rax
    rsi = t56;

    // 0x18083105c: mov rcx, rsi
    rcx = v4583;

    // 0x18083105f: shr rcx, 0x3c
    rcx = t57;

    // 0x180831063: mov rdx, rsi
    rdx = v4583;

    // 0x180831066: shr rdx, 0x20
    rdx = t58;

    // 0x18083106a: shr rdx, cl
    rdx = t59;

    // 0x18083106d: xor rdx, rsi
    rdx = t60;

    // 0x18083107a: mov rdi, r11
    rdi = v4572;

    // 0x18083107d: xor rdi, rsi
    rdi = t61;

    // 0x180831080: imul rdi, rsi
    rdi = t62;

    // 0x180831084: mov rcx, rdi
    rcx = v4630;

    // 0x180831087: shr rcx, 0x3c
    rcx = t63;

    // 0x18083108b: mov rbx, rdi
    rbx = v4630;

    // 0x18083108e: shr rbx, 0x20
    rbx = t64;

    // 0x180831092: shr rbx, cl
    rbx = t65;

    // 0x180831095: imul rdx, rax
    rdx = t66;

    // 0x180831099: xor rbx, rdi
    rbx = t67;

    // 0x18083109c: imul rbx, rsi
    rbx = t68;

    // 0x1808310a6: mov r15, r13
    r15 = v4300;

    // 0x1808310b3: sub r9, r10
    r9 = t69;

    // 0x1808310bd: imul r9, rax
    r9 = v4687;

    // 0x1808310c1: xor rbx, rdx
    rbx = t70;

    // 0x1808310d3: sete al
    rax = t71;

    // 0x1808310d6: and eax, r14d
    rax = t72;

    // 0x1808310e3: mov rdi, r11
    rdi = v4572;

    // 0x1808310e6: xor rdi, rsi
    rdi = t73;

    // 0x1808310e9: imul rdi, rsi
    rdi = t74;

    // 0x1808310ed: mov rcx, rdi
    rcx = v4757;

    // 0x1808310f0: shr rcx, 0x3c
    rcx = t75;

    // 0x1808310f4: mov rbx, rdi
    rbx = v4757;

    // 0x1808310f7: shr rbx, 0x20
    rbx = t76;

    // 0x1808310fb: shr rbx, cl
    rbx = t77;

    // 0x1808310fe: xor rbx, rdi
    rbx = t78;

    // 0x180831101: imul rbx, rsi
    rbx = t79;

    // 0x180831105: xor rbx, rdx
    rbx = t80;

    // 0x180831117: sete sil
    rsi = t81;

    // 0x180831125: mov rbx, r11
    rbx = v4572;

    // 0x180831128: xor rbx, rdi
    rbx = t82;

    // 0x18083112b: imul rbx, rdi
    rbx = t83;

    // 0x18083112f: mov rcx, rbx
    rcx = v4834;

    // 0x180831132: shr rcx, 0x3c
    rcx = t84;

    // 0x180831136: mov r14, rbx
    r14 = v4834;

    // 0x180831139: shr r14, 0x20
    r14 = t85;

    // 0x18083113d: shr r14, cl
    r14 = t86;

    // 0x180831140: xor r14, rbx
    r14 = t87;

    // 0x180831143: imul r14, rdi
    r14 = t88;

    // 0x180831147: xor r14, rdx
    r14 = t89;

    // 0x18083115c: sete cl
    rcx = t90;

    // 0x18083115f: and ecx, esi
    rcx = t91;

    // 0x180831161: and ecx, eax
    rcx = t92;

    // 0x180831163: mov r8, rcx
    r8 = v4904;

    // 0x180831174: mov rdi, r11
    rdi = v4572;

    // 0x180831177: xor rdi, rax
    rdi = t93;

    // 0x18083117a: imul rdi, rax
    rdi = t94;

    // 0x18083117e: mov rcx, rdi
    rcx = v4935;

    // 0x180831181: shr rcx, 0x3c
    rcx = t95;

    // 0x180831185: mov rsi, rdi
    rsi = v4935;

    // 0x180831188: shr rsi, 0x20
    rsi = t96;

    // 0x18083118c: shr rsi, cl
    rsi = t97;

    // 0x18083118f: xor rsi, rdi
    rsi = t98;

    // 0x180831192: imul rsi, rax
    rsi = t99;

    // 0x180831196: xor rsi, rdx
    rsi = t100;

    // 0x1808311a0: mov rax, rsi
    rax = v4975;

    // 0x1808311a3: sub rax, r10
    rax = t101;

    // 0x1808311a6: sub rax, r9
    rax = t102;

    // 0x1808311b3: add r13, rax
    r13 = t103;

    // 0x1808311c0: mov rax, r12
    rax = v4077;

    // 0x1808311c3: xor rax, rsi
    rax = v5021;

    // 0x1808311ca: mov rcx, rax
    rcx = v5032;

    // 0x1808311d1: mov rdx, rax
    rdx = v5032;

    // 0x1808311e8: mov rbx, r12
    rbx = v4077;

    // 0x1808311eb: xor rbx, rdi
    rbx = v5068;

    // 0x1808311f2: mov rcx, rbx
    rcx = v5079;

    // 0x1808311f9: mov rax, rbx
    rax = v5079;

    // 0x18083121b: mov rdi, r12
    rdi = v4077;

    // 0x18083121e: xor rdi, rsi
    rdi = v5130;

    // 0x180831225: mov rcx, rdi
    rcx = v5141;

    // 0x18083122c: mov rbx, rdi
    rbx = v5141;

    // 0x18083125a: imul r13, r8
    r13 = t104;

    // 0x18083125e: lea rdx, [r9 + r13]
    rdx = t105;

    // 0x180831262: add rdx, r10
    rdx = t106;

    // 0x180831265: mov r14, qword ptr [rbp - 0x20]
    r14 = v2983;

    // 0x18083126c: mov r11, r15
    r11 = v4683;

    // 0x18083127c: sub rsi, rdx
    rsi = t107;

    // 0x18083127f: add rdx, qword ptr [rbp - 0x70]
    rdx = t108;

    // 0x18083128b: imul rsi, r8
    rsi = v5235;

    // 0x18083128f: add rdx, rsi
    rdx = t109;

    // 0x1808312a2: mov r15, r12
    r15 = v4077;

    // 0x1808312a5: mov r8, r12
    r8 = v4077;

    // 0x1808312a8: xor r15, rdi
    r15 = v5285;

    // 0x1808312af: mov rcx, r15
    rcx = v5298;

    // 0x1808312b6: mov r12, r15
    r12 = v5298;

    // 0x1808312ea: xor r8, r15
    r8 = v5371;

    // 0x1808312f1: mov rcx, r8
    rcx = v5380;

    // 0x1808312f8: mov r14, r8
    r14 = v5380;

    // 0x1808312ff: shr r14, cl
    r14 = v5395;

    // 0x180831311: mov rax, r14
    rax = v5429;

    // 0x180831314: sub rax, r10
    rax = t110;

    // 0x180831317: sub rax, r9
    rax = t111;

    // 0x18083131a: sub rax, r13
    rax = t112;

    // 0x18083131d: sub rax, rsi
    rax = t113;

    // 0x18083132a: add rcx, rax
    rcx = t114;

    // 0x180831331: mov r8, rdi
    r8 = v5411;

    // 0x180831334: add rcx, rdx
    rcx = v5268;

    // 0x180831337: mov rdi, rcx
    rdi = v5486;

    // 0x18083134b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3438;

    // 0x180831352: sub rdx, rax
    rdx = t115;

    // 0x18083135f: add rcx, rdx
    rcx = t116;

    // 0x180831365: mov r12, r11
    r12 = v5224;

    // 0x18083136a: mov sil, byte ptr [rbp - 0x40]
    rsi = t117;

    // 0x180831371: mov r9, qword ptr [rbp - 0x80]
    r9 = v4432;

    // 0x180831384: mov r10, qword ptr [rbp - 0x18]
    r10 = v4904;

    // 0x180831388: or r10, qword ptr [rbp - 0x30]
    r10 = t118;

    // 0x18083138c: mov rdx, r10
    rdx = v5578;

    // 0x18083138f: mov r15, r10
    r15 = v5578;

    // 0x180831392: mov r11, qword ptr [rbp - 0x10]
    r11 = v5251;

    // 0x180831396: or rdx, r11
    rdx = t119;

    // 0x180831399: or rdx, r8
    rdx = v5591;

    // 0x18083139c: mov r10, r8
    r10 = v5484;

    // 0x1808313a6: or rdx, rsi
    rdx = v5598;

    // 0x1808313a9: imul rdx, rcx
    rdx = t120;

    // 0x1808313ba: add rcx, rdx
    rcx = t121;

    // 0x1808313bd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2792;

    // 0x1808313d2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3451;

    // 0x1808313d9: imul rax, rdi
    rax = t122;

    // 0x1808313dd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3337;

    // 0x1808313e1: mov rcx, rdx
    rcx = v5681;

    // 0x1808313e4: imul rcx, rdi
    rcx = t123;

    // 0x1808313f2: imul r8, rcx
    r8 = t124;

    // 0x1808313f6: add r8, rax
    r8 = t125;

    // 0x180831403: imul rsi, rcx
    rsi = t126;

    // 0x18083142f: imul r9, rdi
    r9 = t127;

    // 0x18083143d: imul rcx, rdi
    rcx = t128;

    // 0x180831441: mov rdi, qword ptr [rbp - 8]
    rdi = v4496;

    // 0x180831445: or rdi, qword ptr [rbp - 0x38]
    rdi = v4304;

    // 0x180831449: add r9, rsi
    r9 = t129;

    // 0x18083144c: add rax, r9
    rax = t130;

    // 0x18083144f: imul rax, rdi
    rax = v5765;

    // 0x180831453: mov r13, rdi
    r13 = v5750;

    // 0x18083145a: sub rsi, rax
    rsi = t131;

    // 0x18083145d: add rsi, rcx
    rsi = t132;

    // 0x180831460: add r8, rax
    r8 = t133;

    // 0x180831463: add r9, qword ptr [rbp - 0x68]
    r9 = v5757;

    // 0x180831467: sub r9, rax
    r9 = t134;

    // 0x18083146a: mov rdi, r15
    rdi = v5587;

    // 0x180831471: imul rsi, r15
    rsi = t135;

    // 0x180831475: add r8, rsi
    r8 = t136;

    // 0x180831478: sub r9, rsi
    r9 = t137;

    // 0x18083147b: mov r15, r10
    r15 = v5605;

    // 0x18083147e: or r15, r11
    r15 = v5589;

    // 0x180831481: imul r9, r15
    r9 = v5855;

    // 0x180831485: add r9, r8
    r9 = t138;

    // 0x180831496: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3464;

    // 0x18083149d: imul rax, rsi
    rax = t139;

    // 0x1808314a1: mov rcx, rdx
    rcx = v5681;

    // 0x1808314a4: imul rcx, rsi
    rcx = t140;

    // 0x1808314b2: imul r8, rcx
    r8 = t141;

    // 0x1808314b6: add r8, rax
    r8 = t142;

    // 0x1808314d0: imul r9, rcx
    r9 = t143;

    // 0x1808314eb: imul r10, rsi
    r10 = t144;

    // 0x1808314f9: imul rcx, rsi
    rcx = t145;

    // 0x1808314fd: add r10, r9
    r10 = t146;

    // 0x180831500: add rax, r10
    rax = t147;

    // 0x180831503: imul rax, r13
    rax = v5968;

    // 0x180831507: sub r9, rax
    r9 = t148;

    // 0x18083150a: add r9, rcx
    r9 = t149;

    // 0x18083150d: add r10, qword ptr [rbp - 0xa8]
    r10 = t150;

    // 0x180831514: add r8, rax
    r8 = t151;

    // 0x180831517: sub r10, rax
    r10 = t152;

    // 0x18083151a: imul r9, rdi
    r9 = t153;

    // 0x18083151e: add r8, r9
    r8 = t154;

    // 0x180831521: sub r10, r9
    r10 = t155;

    // 0x180831524: imul r10, r15
    r10 = v6032;

    // 0x180831528: add r10, r8
    r10 = t156;

    // 0x18083152b: mov r11, qword ptr [rbp - 0x58]
    r11 = v3477;

    // 0x18083154e: setne dil
    rdi = t157;

    // 0x180831559: seta r8b
    r8 = t158;

    // 0x18083158c: setne sil
    rsi = t159;

    // 0x1808315b1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2792;

    // 0x1808315eb: or rcx, r11
    rcx = v6351;

    // 0x18083160a: mov r9, qword ptr [rbp - 0x48]
    r9 = v3337;

    // 0x18083160e: imul rcx, r9
    rcx = t160;

    // 0x18083161c: imul rax, rcx
    rax = t161;

    // 0x180831620: add rax, rdx
    rax = t162;

    // 0x18083162d: imul rdx, rcx
    rdx = t163;

    // 0x180831631: add rdx, rsi
    rdx = t164;

    // 0x180831634: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3507;

    // 0x180831638: add rcx, rdx
    rcx = v6398;

    // 0x18083163b: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6408;

    // 0x180831640: add r8, rdx
    r8 = v6398;

    // 0x180831643: add rdx, qword ptr [rbp - 0xc0]
    rdx = t165;

    // 0x18083164a: add rax, rcx
    rax = t166;

    // 0x18083164d: sub r8, rcx
    r8 = t167;

    // 0x180831650: sub rdx, rcx
    rdx = t168;

    // 0x180831653: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5587;

    // 0x180831657: imul r8, rcx
    r8 = t169;

    // 0x18083165b: add rax, r8
    rax = t170;

    // 0x18083165e: sub rdx, r8
    rdx = t171;

    // 0x180831661: imul rdx, r15
    rdx = v6474;

    // 0x180831665: add rdx, rax
    rdx = t172;

    // 0x18083166f: mov r12, rdi
    r12 = v6271;

    // 0x180831683: imul r10, r9
    r10 = t173;

    // 0x180831691: add rax, r10
    rax = t174;

    // 0x180831694: imul rax, qword ptr [rbp - 0x38]
    rax = v6523;

    // 0x180831699: sub r10, rax
    r10 = t175;

    // 0x1808316a6: add rsi, r10
    rsi = t176;

    // 0x1808316ae: sub r10, rsi
    r10 = v6535;

    // 0x1808316bb: add r8, r10
    r8 = t177;

    // 0x1808316be: imul r8, rcx
    r8 = t178;

    // 0x1808316c2: or rcx, r9
    rcx = t179;

    // 0x1808316cf: mov r9, qword ptr [rbp - 0x70]
    r9 = v3425;

    // 0x1808316d6: imul rcx, rdx
    rcx = t180;

    // 0x1808316da: sub r14, rcx
    r14 = t181;

    // 0x1808316e7: add rdx, r14
    rdx = t182;

    // 0x1808316ea: add rcx, r9
    rcx = t183;

    // 0x1808316f7: add rdi, rcx
    rdi = t184;

    // 0x1808316fa: mov r11, qword ptr [rbp - 0x78]
    r11 = v5484;

    // 0x180831702: add rdi, rdx
    rdi = v6630;

    // 0x180831717: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4121;

    // 0x18083171e: sub rcx, rdx
    rcx = t185;

    // 0x180831721: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6667;

    // 0x180831726: add rcx, rdx
    rcx = t186;

    // 0x180831729: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4975;

    // 0x180831730: sub rdi, rcx
    rdi = t187;

    // 0x18083173d: add rdx, rdi
    rdx = t188;

    // 0x180831740: imul rdx, qword ptr [rbp - 0x18]
    rdx = t189;

    // 0x180831745: add rcx, r9
    rcx = t190;

    // 0x180831752: add rdi, rcx
    rdi = t191;

    // 0x180831755: add rdi, rdx
    rdi = t192;

    // 0x180831760: sub r10, r8
    r10 = t193;

    // 0x18083176d: add rcx, r10
    rcx = t194;

    // 0x180831770: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6758;

    // 0x180831775: sub r10, rcx
    r10 = t195;

    // 0x180831782: add rdx, r10
    rdx = t196;

    // 0x180831789: add rax, qword ptr [rbp - 0xc8]
    rax = t197;

    // 0x180831790: add rax, rsi
    rax = v6792;

    // 0x180831793: add rax, r8
    rax = t198;

    // 0x180831796: add rax, rcx
    rax = t199;

    // 0x180831799: add rax, rdx
    rax = v6816;

    // 0x1808317a6: add rcx, rax
    rcx = t200;

    // 0x1808317a9: add rcx, qword ptr [rbp - 0x20]
    rcx = t201;

    // 0x1808317b4: pop rbp
    rbp = v2057;

    // 0x180403043: mov rsp, r12
    rsp = v6505;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5641;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5876;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6044;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6486;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v6892;

    // 0x1801a268a: mov rax, rcx
    rax = v6890;

    // 0x1801a26a1: mov r8, rbx
    r8 = v7058;

    // 0x1801a26a4: imul r8, rdx
    r8 = t202;

    // 0x1801a26a8: mov r13, r8
    r13 = v7068;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t203;

    // 0x1801a26af: mov rcx, r8
    rcx = v7068;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t204;

    // 0x1801a26b6: shr r13, cl
    r13 = t205;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t206;

    // 0x1801a26d0: imul r13, rdx
    r13 = t207;

    // 0x1801a26d4: xor r13, rbx
    r13 = t208;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t209;

    // 0x1801a2706: neg rax
    rax = t210;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t211;

    // 0x1801a2722: neg rax
    rax = t212;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t213;

    // 0x1801a2739: mov rdx, r9
    rdx = v7181;

    // 0x1801a273c: neg rdx
    rdx = t214;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t215;

    // 0x1801a275b: xor rsi, rbx
    rsi = t216;

    // 0x1801a275e: xor rsi, rax
    rsi = t217;

    // 0x1801a2761: imul r10, r13
    r10 = t218;

    // 0x1801a2774: sub rax, r10
    rax = t219;

    // 0x1801a2777: mov r8, rsi
    r8 = v7225;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t227;
    *(uint8_t*)0x7fff001fee7e = t228;
    *(uint8_t*)0x7fff001fee7d = t229;
    *(uint8_t*)0x7fff001fee7c = t230;
    *(uint8_t*)0x7fff001fee7b = t231;
    *(uint8_t*)0x7fff001fee7a = t232;
    *(uint8_t*)0x7fff001fee79 = t233;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t241;
    *(uint8_t*)0x7fff001feebe = t242;
    *(uint8_t*)0x7fff001feebd = t243;
    *(uint8_t*)0x7fff001feebc = t244;
    *(uint8_t*)0x7fff001feebb = t245;
    *(uint8_t*)0x7fff001feeba = t246;
    *(uint8_t*)0x7fff001feeb9 = t247;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t248;
    *(uint8_t*)0x7fff001feec6 = t249;
    *(uint8_t*)0x7fff001feec5 = t250;
    *(uint8_t*)0x7fff001feec4 = t251;
    *(uint8_t*)0x7fff001feec3 = t252;
    *(uint8_t*)0x7fff001feec2 = t253;
    *(uint8_t*)0x7fff001feec1 = t254;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t255;
    *(uint8_t*)0x7fff001feee6 = t256;
    *(uint8_t*)0x7fff001feee5 = t257;
    *(uint8_t*)0x7fff001feee4 = t258;
    *(uint8_t*)0x7fff001feee3 = t259;
    *(uint8_t*)0x7fff001feee2 = t260;
    *(uint8_t*)0x7fff001feee1 = t261;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t262;
    *(uint8_t*)0x7fff001feefe = t263;
    *(uint8_t*)0x7fff001feefd = t264;
    *(uint8_t*)0x7fff001feefc = t265;
    *(uint8_t*)0x7fff001feefb = t266;
    *(uint8_t*)0x7fff001feefa = t267;
    *(uint8_t*)0x7fff001feef9 = t268;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t269;
    *(uint8_t*)0x7fff001fef0e = t270;
    *(uint8_t*)0x7fff001fef0d = t271;
    *(uint8_t*)0x7fff001fef0c = t272;
    *(uint8_t*)0x7fff001fef0b = t273;
    *(uint8_t*)0x7fff001fef0a = t274;
    *(uint8_t*)0x7fff001fef09 = t275;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t276;
    *(uint8_t*)0x7fff001fef36 = t277;
    *(uint8_t*)0x7fff001fef35 = t278;
    *(uint8_t*)0x7fff001fef34 = t279;
    *(uint8_t*)0x7fff001fef33 = t280;
    *(uint8_t*)0x7fff001fef32 = t281;
    *(uint8_t*)0x7fff001fef31 = t282;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t290;
    *(uint8_t*)0x7fff001fef7e = t291;
    *(uint8_t*)0x7fff001fef7d = t292;
    *(uint8_t*)0x7fff001fef7c = t293;
    *(uint8_t*)0x7fff001fef7b = t294;
    *(uint8_t*)0x7fff001fef7a = t295;
    *(uint8_t*)0x7fff001fef79 = t296;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t297;
    *(uint8_t*)0x7fff001fefbe = t298;
    *(uint8_t*)0x7fff001fefbd = t299;
    *(uint8_t*)0x7fff001fefbc = t300;
    *(uint8_t*)0x7fff001fefbb = t301;
    *(uint8_t*)0x7fff001fefba = t302;
    *(uint8_t*)0x7fff001fefb9 = t303;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d669f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180172a08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180172a19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180830a75: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180830aaa: cmp r10, rax
    *(bytes<0>*)<sym> = 0x613782c98736722b;

    // 0x180830abd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x613782c98736722c;

    // 0x180830ac6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x180830ad6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaff3ff12e2d71da6;

    // 0x180830adc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2870;

    // 0x180830aea: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaff3ff12e2d71da5;

    // 0x180830af9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2906;

    // 0x180830b04: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180830b2e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e4d1c9b9e2fddc;

    // 0x180830b67: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x180830c53: cmp r12, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x180830c5e: and ecx, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x180830c63: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t306;
    *(uint8_t*)0x7fff001fedee = t307;
    *(uint8_t*)0x7fff001feded = t308;
    *(uint8_t*)0x7fff001fedec = t309;
    *(uint8_t*)0x7fff001fedeb = t310;
    *(uint8_t*)0x7fff001fedea = t311;
    *(uint8_t*)0x7fff001fede9 = t312;
    *(uint64_t*)0x7fff001fede8 = v3337;

    // 0x180830c82: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180830c8a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t313;
    *(uint8_t*)0x7fff001fed6e = t314;
    *(uint8_t*)0x7fff001fed6d = t315;
    *(uint8_t*)0x7fff001fed6c = t316;
    *(uint8_t*)0x7fff001fed6b = t317;
    *(uint8_t*)0x7fff001fed6a = t318;
    *(uint8_t*)0x7fff001fed69 = t319;
    *(uint64_t*)0x7fff001fed68 = v3383;

    // 0x180830ca1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xb6;
    *(uint8_t*)0x7fff001fed76 = 0x19;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0x7a;
    *(uint8_t*)0x7fff001fed73 = 0x17;
    *(uint8_t*)0x7fff001fed72 = 0x36;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v3404;

    // 0x180830cac: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x2d;
    *(uint8_t*)0x7fff001fedc6 = 0x4b;
    *(uint8_t*)0x7fff001fedc5 = 0xa5;
    *(uint8_t*)0x7fff001fedc4 = 0x1a;
    *(uint8_t*)0x7fff001fedc3 = 0x7b;
    *(uint8_t*)0x7fff001fedc2 = 0x8c;
    *(uint8_t*)0x7fff001fedc1 = 0x31;
    *(uint64_t*)0x7fff001fedc0 = v3425;

    // 0x180830cb4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t320;
    *(uint8_t*)0x7fff001fed9e = t321;
    *(uint8_t*)0x7fff001fed9d = t322;
    *(uint8_t*)0x7fff001fed9c = t323;
    *(uint8_t*)0x7fff001fed9b = t324;
    *(uint8_t*)0x7fff001fed9a = t325;
    *(uint8_t*)0x7fff001fed99 = t326;
    *(uint64_t*)0x7fff001fed98 = v3438;

    // 0x180830cbf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t327;
    *(uint8_t*)0x7fff001fed96 = t328;
    *(uint8_t*)0x7fff001fed95 = t329;
    *(uint8_t*)0x7fff001fed94 = t330;
    *(uint8_t*)0x7fff001fed93 = t331;
    *(uint8_t*)0x7fff001fed92 = t332;
    *(uint8_t*)0x7fff001fed91 = t333;
    *(uint64_t*)0x7fff001fed90 = v3451;

    // 0x180830ccd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t334;
    *(uint8_t*)0x7fff001fed86 = t335;
    *(uint8_t*)0x7fff001fed85 = t336;
    *(uint8_t*)0x7fff001fed84 = t337;
    *(uint8_t*)0x7fff001fed83 = t338;
    *(uint8_t*)0x7fff001fed82 = t339;
    *(uint8_t*)0x7fff001fed81 = t340;
    *(uint64_t*)0x7fff001fed80 = v3464;

    // 0x180830cdb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3477;

    // 0x180830ce6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v3490;

    // 0x180830d06: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3507;

    // 0x180830d66: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t348;
    *(uint8_t*)0x7fff001fed8e = t349;
    *(uint8_t*)0x7fff001fed8d = t350;
    *(uint8_t*)0x7fff001fed8c = t351;
    *(uint8_t*)0x7fff001fed8b = t352;
    *(uint8_t*)0x7fff001fed8a = t353;
    *(uint8_t*)0x7fff001fed89 = t354;
    *(uint64_t*)0x7fff001fed88 = v3621;

    // 0x180830d81: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x180830d8c: cmp sil, r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x180830dc3: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180830dd0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180830dde: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180830e80: mov dword ptr [rsi + rdi], ecx
    *(uint8_t*)0x7fff001fede3 = 0x89;
    *(uint8_t*)0x7fff001fede2 = 0xe5;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint8_t*)0x7fff001fede0 = 0x5f;
    *(uint32_t*)0x7fff001fede0 = 0x89e5b85f;

    // 0x180830edb: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v4121;

    // 0x180830f80: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4304;

    // 0x180830f98: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x5e;
    *(uint8_t*)0x7fff001fedae = 0xbd;
    *(uint8_t*)0x7fff001fedad = 0xcd;
    *(uint8_t*)0x7fff001fedac = 0x97;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v4336;

    // 0x180830fe6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x19;
    *(uint8_t*)0x7fff001fedb6 = 0x2f;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0xb0;
    *(uint8_t*)0x7fff001fedb2 = 0x84;
    *(uint8_t*)0x7fff001fedb1 = 0x13;
    *(uint64_t*)0x7fff001fedb0 = v4432;

    // 0x18083101c: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4496;

    // 0x1808310b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4695;

    // 0x1808310d0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x1808310d6: and eax, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x180831114: cmp rbx, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x180831154: cmp r14, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x18083115f: and ecx, esi
    *(bytes<0>*)<sym> = t366;

    // 0x180831161: and ecx, eax
    *(bytes<0>*)<sym> = t367;

    // 0x180831166: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t368;
    *(uint8_t*)0x7fff001fee1e = t369;
    *(uint8_t*)0x7fff001fee1d = t370;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint8_t*)0x7fff001fee1b = t372;
    *(uint8_t*)0x7fff001fee1a = t373;
    *(uint8_t*)0x7fff001fee19 = t374;
    *(uint64_t*)0x7fff001fee18 = v4904;

    // 0x180831199: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t375;
    *(uint8_t*)0x7fff001feda6 = t376;
    *(uint8_t*)0x7fff001feda5 = t377;
    *(uint8_t*)0x7fff001feda4 = t378;
    *(uint8_t*)0x7fff001feda3 = t379;
    *(uint8_t*)0x7fff001feda2 = t380;
    *(uint8_t*)0x7fff001feda1 = t381;
    *(uint64_t*)0x7fff001feda0 = v4975;

    // 0x180831287: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5251;

    // 0x1808312d9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdddf4b59d892bf37;

    // 0x18083133a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t382;
    *(uint8_t*)0x7fff001fee16 = t383;
    *(uint8_t*)0x7fff001fee15 = t384;
    *(uint8_t*)0x7fff001fee14 = t385;
    *(uint8_t*)0x7fff001fee13 = t386;
    *(uint8_t*)0x7fff001fee12 = t387;
    *(uint8_t*)0x7fff001fee11 = t388;
    *(uint64_t*)0x7fff001fee10 = v5486;

    // 0x18083139f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5484;

    // 0x1808313c1: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v5494;

    // 0x1808313c4: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t396;
    *(uint8_t*)0x7fff001fee7e = t397;
    *(uint8_t*)0x7fff001fee7d = t398;
    *(uint8_t*)0x7fff001fee7c = t399;
    *(uint8_t*)0x7fff001fee7b = t400;
    *(uint8_t*)0x7fff001fee7a = t401;
    *(uint8_t*)0x7fff001fee79 = t402;
    *(uint64_t*)0x7fff001fee78 = v5641;

    // 0x180831456: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5750;

    // 0x18083146d: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v5587;

    // 0x180831488: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t410;
    *(uint8_t*)0x7fff001feebe = t411;
    *(uint8_t*)0x7fff001feebd = t412;
    *(uint8_t*)0x7fff001feebc = t413;
    *(uint8_t*)0x7fff001feebb = t414;
    *(uint8_t*)0x7fff001feeba = t415;
    *(uint8_t*)0x7fff001feeb9 = t416;
    *(uint64_t*)0x7fff001feeb8 = v5876;

    // 0x18083154c: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831556: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083158a: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180831590: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808315a3: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808315ac: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808315b5: mov qword ptr [rdi + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v6044;

    // 0x180831668: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v6486;

    // 0x180831705: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t431;
    *(uint8_t*)0x7fff001fefde = t432;
    *(uint8_t*)0x7fff001fefdd = t433;
    *(uint8_t*)0x7fff001fefdc = t434;
    *(uint8_t*)0x7fff001fefdb = t435;
    *(uint8_t*)0x7fff001fefda = t436;
    *(uint8_t*)0x7fff001fefd9 = t437;
    *(uint64_t*)0x7fff001fefd8 = v6644;

    // 0x180831758: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t438;
    *(uint8_t*)0x7fff001fefe6 = t439;
    *(uint8_t*)0x7fff001fefe5 = t440;
    *(uint8_t*)0x7fff001fefe4 = t441;
    *(uint8_t*)0x7fff001fefe3 = t442;
    *(uint8_t*)0x7fff001fefe2 = t443;
    *(uint8_t*)0x7fff001fefe1 = t444;
    *(uint64_t*)0x7fff001fefe0 = v6729;

    // 0x180403046: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x18040304b;

    // 0x180403053: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x180403058;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t445;
    *(uint8_t*)0x7fff001feff6 = t446;
    *(uint8_t*)0x7fff001feff5 = t447;
    *(uint8_t*)0x7fff001feff4 = t448;
    *(uint8_t*)0x7fff001feff3 = t449;
    *(uint8_t*)0x7fff001feff2 = t450;
    *(uint8_t*)0x7fff001feff1 = t451;
    *(uint64_t*)0x7fff001feff0 = v6898;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t452;
    *(uint8_t*)0x7fff001fefee = t453;
    *(uint8_t*)0x7fff001fefed = t454;
    *(uint8_t*)0x7fff001fefec = t455;
    *(uint8_t*)0x7fff001fefeb = t456;
    *(uint8_t*)0x7fff001fefea = t457;
    *(uint8_t*)0x7fff001fefe9 = t458;
    *(uint64_t*)0x7fff001fefe8 = v6902;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t459;
    *(uint8_t*)0x7fff001fefe6 = t460;
    *(uint8_t*)0x7fff001fefe5 = t461;
    *(uint8_t*)0x7fff001fefe4 = t462;
    *(uint8_t*)0x7fff001fefe3 = t463;
    *(uint8_t*)0x7fff001fefe2 = t464;
    *(uint8_t*)0x7fff001fefe1 = t465;
    *(uint64_t*)0x7fff001fefe0 = v6922;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6912;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t466;
    *(uint8_t*)0x7fff001fefd6 = t467;
    *(uint8_t*)0x7fff001fefd5 = t468;
    *(uint8_t*)0x7fff001fefd4 = t469;
    *(uint8_t*)0x7fff001fefd3 = t470;
    *(uint8_t*)0x7fff001fefd2 = t471;
    *(uint8_t*)0x7fff001fefd1 = t472;
    *(uint64_t*)0x7fff001fefd0 = v6918;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t473;
    *(uint8_t*)0x7fff001fefce = t474;
    *(uint8_t*)0x7fff001fefcd = t475;
    *(uint8_t*)0x7fff001fefcc = t476;
    *(uint8_t*)0x7fff001fefcb = t477;
    *(uint8_t*)0x7fff001fefca = t478;
    *(uint8_t*)0x7fff001fefc9 = t479;
    *(uint64_t*)0x7fff001fefc8 = v6876;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t480;
    *(uint8_t*)0x7fff001fefc6 = t481;
    *(uint8_t*)0x7fff001fefc5 = t482;
    *(uint8_t*)0x7fff001fefc4 = t483;
    *(uint8_t*)0x7fff001fefc3 = t484;
    *(uint8_t*)0x7fff001fefc2 = t485;
    *(uint8_t*)0x7fff001fefc1 = t486;
    *(uint64_t*)0x7fff001fefc0 = v6932;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t487;
    *(uint8_t*)0x7fff001fefbe = t488;
    *(uint8_t*)0x7fff001fefbd = t489;
    *(uint8_t*)0x7fff001fefbc = t490;
    *(uint8_t*)0x7fff001fefbb = t491;
    *(uint8_t*)0x7fff001fefba = t492;
    *(uint8_t*)0x7fff001fefb9 = t493;
    *(uint64_t*)0x7fff001fefb8 = v6910;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v7060;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t501;
    *(uint8_t*)0x7fff001fef5e = t502;
    *(uint8_t*)0x7fff001fef5d = t503;
    *(uint8_t*)0x7fff001fef5c = t504;
    *(uint8_t*)0x7fff001fef5b = t505;
    *(uint8_t*)0x7fff001fef5a = t506;
    *(uint8_t*)0x7fff001fef59 = t507;
    *(uint64_t*)0x7fff001fef58 = v7181;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t508;
    *(uint8_t*)0x7fff001fefa6 = t509;
    *(uint8_t*)0x7fff001fefa5 = t510;
    *(uint8_t*)0x7fff001fefa4 = t511;
    *(uint8_t*)0x7fff001fefa3 = t512;
    *(uint8_t*)0x7fff001fefa2 = t513;
    *(uint8_t*)0x7fff001fefa1 = t514;
    *(uint64_t*)0x7fff001fefa0 = v7232;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xf8f1a0a6ab2a55fa: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t515;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t515;

    // 0xf8f1a0a6ab2a55fc: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t516;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t516;

    // 0xf8f1a0a6ab2a55fe: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t517;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t517;

    // 0xf8f1a0a6ab2a5600: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t518;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t518;

    // 0xf8f1a0a6ab2a5602: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t519;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t519;

    // 0xf8f1a0a6ab2a5604: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t520;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t520;

    // 0xf8f1a0a6ab2a5606: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t521;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t521;

    // 0xf8f1a0a6ab2a5608: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t522;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t522;

    // 0xf8f1a0a6ab2a560a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t523;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t523;

    // 0xf8f1a0a6ab2a560c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t524;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t524;

    // 0xf8f1a0a6ab2a560e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t525;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t525;

    // 0xf8f1a0a6ab2a5610: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t526;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t526;

    // 0xf8f1a0a6ab2a5612: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t527;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t527;

    // 0xf8f1a0a6ab2a5614: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t528;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t528;

    // 0xf8f1a0a6ab2a5616: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t529;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t529;

    // 0xf8f1a0a6ab2a5618: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t530;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t530;

    // 0xf8f1a0a6ab2a561a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t531;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t531;

    // 0xf8f1a0a6ab2a561c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t532;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t532;

    // 0xf8f1a0a6ab2a561e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t533;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t533;

    // 0xf8f1a0a6ab2a5620: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t534;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t534;

    // 0xf8f1a0a6ab2a5622: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t535;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t535;

    // 0xf8f1a0a6ab2a5624: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t536;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t536;

    // 0xf8f1a0a6ab2a5626: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t537;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t537;

    // 0xf8f1a0a6ab2a5628: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t538;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t538;

    // 0xf8f1a0a6ab2a562a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t539;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t539;

    // 0xf8f1a0a6ab2a562c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t540;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t540;

    // 0xf8f1a0a6ab2a562e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t541;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t541;

    // 0xf8f1a0a6ab2a5630: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t542;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t542;

    // 0xf8f1a0a6ab2a5632: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t543;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t543;

    // 0xf8f1a0a6ab2a5634: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t544;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t544;

    // 0xf8f1a0a6ab2a5636: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t545;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t545;

    // 0xf8f1a0a6ab2a5638: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t546;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t546;

    // 0xf8f1a0a6ab2a563a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t547;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t547;

    // 0xf8f1a0a6ab2a563c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t548;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t548;

    // 0xf8f1a0a6ab2a563e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t549;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t549;

    // 0xf8f1a0a6ab2a5640: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t550;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t550;

    // 0xf8f1a0a6ab2a5642: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t551;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t551;

    // 0xf8f1a0a6ab2a5644: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t552;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t552;

    // 0xf8f1a0a6ab2a5646: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t553;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t553;

    // 0xf8f1a0a6ab2a5648: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t554;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t554;

    // 0xf8f1a0a6ab2a564a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t555;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t555;

    // 0xf8f1a0a6ab2a564c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t556;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t556;

    // 0xf8f1a0a6ab2a564e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t557;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t557;
```
