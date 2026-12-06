# Devirtualized pseudocode — chain bdll_1803d0415

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0415` |
| seed | `0x8a7d47604e68a769` |
| insns_emulated | `4000` |
| expected_insns | `1341` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd6c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1307 |
| raw mem_writes | 6521 |
| stmts after lifting | 7828 |
| constant-only writes before fold | 6590 |
| constant-only writes after fold  | 6590 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 6089 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd6c2
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2822)
    t2 = (v2951 - v2857)
    t3 = (v3343 ^ v3341)
    t4 = (v3347 * v3341)
    t5 = (v3358 >> 0x3c)
    t6 = (v3367 >> 0x20)
    t7 = (v3369 >> (zext<64>(extract<7:0>(v3360)) & 0x3f))
    t8 = (v3376 ^ v3354)
    t9 = (v3392 ^ v3390)
   t10 = (v3394 * v3390)
   t11 = (v3405 >> 0x3c)
   t12 = (v3414 >> 0x20)
   t13 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t14 = (v3383 * v3341)
   t15 = (v3423 ^ v3401)
   t16 = (v3434 * v3390)
   t17 = (v3441 ^ v3430)
   t18 = (v3454 ^ v3452)
   t19 = (v3467 * v3452)
   t20 = (v3478 >> 0x3c)
   t21 = (v3487 >> 0x20)
   t22 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t23 = (v3503 ^ v3445)
   t24 = (v3496 ^ v3474)
   t25 = (v3512 * v3452)
   t26 = (v3519 ^ v3430)
   t27 = (v3530 ^ v3523)
   t28 = (v3532 | v3505)
   t29 = (v3548 ^ v3546)
   t30 = (v3550 * v3546)
   t31 = (v3561 >> 0x3c)
   t32 = (v3570 >> 0x20)
   t33 = (v3572 >> (zext<64>(extract<7:0>(v3563)) & 0x3f))
   t34 = (v3579 ^ v3557)
   t35 = (v3586 * v3546)
   t36 = (v3593 ^ v3430)
   t37 = (v3679 ^ v3597)
   t38 = (v3681 | v3539)
   t39 = concat(0x0, ((v3697 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v3703)
   t41 = (v3726 * v3711)
   t42 = (v3951 - v3778)
   t43 = (v3961 + v3778)
   t44 = (v3987 - v3985)
   t45 = -(v3985)
   t46 = (v4170 - v3778)
   t47 = (v4177 - v3961)
   t48 = (v4185 - v4005)
   t49 = (v4201 + v4193)
   t50 = (v3997 - v4252)
   t51 = (v4313 + v4265)
   t52 = (v4591 + v4589)
   t53 = (v4730 - v3778)
   t54 = (v4777 - v3961)
   t55 = (v4785 - v4005)
   t56 = (v4817 + v4809)
   t57 = (v3778 + v4597)
   t58 = (v4827 + v3961)
   t59 = (v4835 + v4252)
   t60 = (v4859 + v4851)
   t61 = (v4599 - v4892)
   t62 = (v4902 + v4894)
   t63 = (v4934 - v4927)
   t64 = (v4936 + v4957)
   t65 = (v4980 * v4959)
   t66 = (v4986 - v4982)
   t67 = (v4988 - v4944)
   t68 = (v4996 + v4957)
   t69 = (v5034 - v5016)
   t70 = (v5044 + v5036)
   t71 = (v4973 * v5046)
   t72 = (v5067 - v5054)
   t73 = (v5083 + v5075)
   t74 = (v5122 * v4971)
   t75 = -(v5130)
   t76 = (v5142 + v5134)
   t77 = (v5093 | v4971)
   t78 = (v5134 - v5156)
   t79 = (v5221 + v5213)
   t80 = (v5213 - v5233)
   t81 = (v5258 + v5248)
   t82 = (v5176 | v5299)
   t83 = (v5322 * v5315)
   t84 = (v5185 + v5324)
   t85 = (v4959 - v5360)
   t86 = (v5362 - v4982)
   t87 = (v4982 + v4927)
   t88 = (v5378 + v5360)
   t89 = (v5394 + v5386)
   t90 = (v5396 + v5411)
   t91 = (v5046 - v5054)
   t92 = (v5434 - v5110)
   t93 = (v5054 + v5016)
   t94 = (v5454 + v5110)
   t95 = (v5470 + v5462)
   t96 = (v5472 + v5450)
   t97 = (v5529 - v5522)
   t98 = (v5531 * v5315)
   t99 = (v5539 + v5522)
  t100 = concat(extract<63:8>(v5315), 0x1)
  t101 = concat(extract<63:8>(v5315), 0x97)
  t102 = (v5851 + v5843)
  t103 = (v5873 + v5865)
  t104 = (v5130 + v3660)
  t105 = (v5887 + v5152)
  t106 = (v5895 + v5233)
  t107 = (v5935 + v5927)
  t108 = (v5937 + v4873)
  t109 = (v6139 * v6126)
  t110 = extract<127:64>((zext<?>(v6139) * 0x9316fe2f799acd3b))
  t111 = (v6124 * v6057)
  t112 = (v6142 + v6146)
  t113 = (v6126 * v5988)
  t114 = (v6158 + v6150)
  t115 = (v6162 + zext<?>(v6172))
  t116 = (v6208 * v5988)
  t117 = (v6214 * v6227)
  t118 = extract<127:64>((zext<?>(v6214) * 0x904cdcb9b1e2f3e1))
  t119 = (v6230 + v6210)
  t120 = (v6234 + zext<?>(v6246))
  t121 = (v6284 ^ v6282)
  t122 = (v6288 * v6282)
  t123 = (v6299 >> 0x3c)
  t124 = (v6308 >> 0x20)
  t125 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t126 = (v6317 ^ v6295)
  t127 = (v6333 ^ v6331)
  t128 = (v6335 * v6331)
  t129 = (v6346 >> 0x3c)
  t130 = (v6355 >> 0x20)
  t131 = (v6357 >> (zext<64>(extract<7:0>(v6348)) & 0x3f))
  t132 = (v6324 * v6282)
  t133 = (v6364 ^ v6342)
  t134 = (v6375 * v6331)
  t135 = (v6388 ^ v6386)
  t136 = (v6390 * v6386)
  t137 = (v6401 >> 0x3c)
  t138 = (v6410 >> 0x20)
  t139 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
  t140 = (v6419 ^ v6397)
  t141 = (v6426 * v6386)
  t142 = (v6382 ^ v6371)
  t143 = (v6455 + v6437)
  t144 = (v6433 ^ v6371)
  t145 = concat(extract<63:8>(v5110), ((v6480 == 1) ? 0x1 : 0x0))
  t146 = (v6503 ^ v6488)
  t147 = (v6505 * v6488)
  t148 = (v6516 >> 0x3c)
  t149 = (v6525 >> 0x20)
  t150 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t151 = (v6534 ^ v6512)
  t152 = (v6541 * v6488)
  t153 = (v6548 ^ v6371)
  t154 = concat(0x0, ((v6574 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6578)
  t156 = (v6590 ^ v6588)
  t157 = (v6592 * v6588)
  t158 = (v6603 >> 0x3c)
  t159 = (v6612 >> 0x20)
  t160 = (v6614 >> (zext<64>(extract<7:0>(v6605)) & 0x3f))
  t161 = (v6621 ^ v6599)
  t162 = (v6628 * v6588)
  t163 = (v6635 ^ v6371)
  t164 = concat(extract<63:8>(v6646), (((v6574 == 1) ? 0x1 : 0x0) & ((v6480 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, ((v6670 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6732)
  t167 = zext<?>(v6847)
  t168 = zext<?>(v6850)
  t169 = (v6457 * v6851)
  t170 = (v6920 - v6869)
  t171 = (v6930 + v6869)
  t172 = (v7205 - v7212)
  t173 = (v7239 + v7220)
  t174 = (v7398 - v7315)
  t175 = (v7698 - v7315)
  t176 = (v7729 + v7721)
  t177 = (v8021 - v8013)
  t178 = (v8179 - v7315)
  t179 = (v8218 + v8210)
  t180 = (v8013 + v6672)
  t181 = (v8255 + v8247)
  t182 = (v8294 * v8290)
  t183 = extract<127:64>((zext<?>(v8294) * 0x6ce901d0866532c5))
  t184 = (v8303 * v8292)
  t185 = (v8297 + v8305)
  t186 = (v8290 * v8317)
  t187 = (v8319 + v8309)
  t188 = zext<?>(v8367)
  t189 = concat(extract<63:8>(v8368), (((v6670 == 1) ? 0x1 : 0x0) & ((v6480 == 1) ? 0x1 : 0x0)))
  t190 = zext<?>(v8378)
  t191 = zext<?>(v8381)
  t192 = zext<?>(v8384)
  t193 = zext<?>(v8392)
  t194 = (v8475 * v6170)
  t195 = extract<127:64>((zext<?>(v8475) * zext<?>(v6170)))
  t196 = (v8482 * v8468)
  t197 = (v8478 + v8484)
  t198 = (v8477 + v8301)
  t199 = ((v8488 + v8323) + zext<?>(v8498))
  t200 = (v8652 - v8551)
  t201 = (v8662 + v8654)
  t202 = (v8705 | v6851)
  t203 = (v8744 * v8737)
  t204 = (v8750 + v8746)
  t205 = (v8752 * v8760)
  t206 = (v8777 * v8317)
  t207 = (v8779 + v6057)
  t208 = (v8783 * v8737)
  t209 = (v8795 * v8317)
  t210 = (v8791 + v8797)
  t211 = (v8932 * v8801)
  t212 = (v8801 * v8938)
  t213 = extract<127:64>((zext<?>(v8801) * 0x6fb323464e1d0c1f))
  t214 = (v8947 + v8934)
  t215 = (v8957 * v8468)
  t216 = (v8963 * v6244)
  t217 = extract<127:64>((zext<?>(v8963) * zext<?>(v6244)))
  t218 = (v8966 + v8959)
  t219 = (v8965 + v8945)
  t220 = ((v8970 + v8949) + zext<?>(v8980))
  t221 = (v9016 + v9018)
  t222 = (v9020 + v6437)
  t223 = (v9038 & v9036)
  t224 = (0xc + v8760)
  t225 = (v9047 & v9036)
  t226 = (v9028 * v9056)
  t227 = (v8760 >> 0x24)
  t228 = zext<?>(v9077)
  t229 = (v9078 << 0x24)
  t230 = (v9086 | v9049)
  t231 = (v9093 - v9058)
  t232 = (v9108 + v9100)
  t233 = (v9140 * v9056)
  t234 = (v9142 + v9124)
  t235 = (v9018 - v9058)
  t236 = (v9186 + v9178)
  t237 = (v9204 + v9196)
  t238 = (v9257 + v9162)
  t239 = (v9292 * v9056)
  t240 = (v9298 + v9294)
  t241 = (v9294 - v9308)
  t242 = (v9320 + v9312)
  t243 = (v9342 + v9334)
  t244 = (v9364 + v9356)
  t245 = (v9386 + v9378)
  t246 = (v9408 + v9400)
  t247 = (v9146 + v9308)
  t248 = (v9470 + v9462)
  t249 = (v9472 + v8269)
  t250 = zext<?>(v9526)
  t251 = zext<?>(v9573)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2247)
  t309 = extract<55:48>(v2247)
  t310 = extract<47:40>(v2247)
  t311 = extract<39:32>(v2247)
  t312 = extract<31:24>(v2247)
  t313 = extract<23:16>(v2247)
  t314 = extract<15:8>(v2247)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2805)
  t337 = extract<55:48>(v2805)
  t338 = extract<47:40>(v2805)
  t339 = extract<39:32>(v2805)
  t340 = extract<31:24>(v2805)
  t341 = extract<23:16>(v2805)
  t342 = extract<15:8>(v2805)
  t343 = extract<63:56>(v2853)
  t344 = extract<55:48>(v2853)
  t345 = extract<47:40>(v2853)
  t346 = extract<39:32>(v2853)
  t347 = extract<31:24>(v2853)
  t348 = extract<23:16>(v2853)
  t349 = extract<15:8>(v2853)
  t350 = extract<63:56>(v3011)
  t351 = extract<55:48>(v3011)
  t352 = extract<47:40>(v3011)
  t353 = extract<39:32>(v3011)
  t354 = extract<31:24>(v3011)
  t355 = extract<23:16>(v3011)
  t356 = extract<15:8>(v3011)
  t357 = extract<63:56>(v3345)
  t358 = extract<55:48>(v3345)
  t359 = extract<47:40>(v3345)
  t360 = extract<39:32>(v3345)
  t361 = extract<31:24>(v3345)
  t362 = extract<23:16>(v3345)
  t363 = extract<15:8>(v3345)
  t364 = (extract<31:0>(v3701) & 0x1)
  t365 = extract<63:56>(v3704)
  t366 = extract<55:48>(v3704)
  t367 = extract<47:40>(v3704)
  t368 = extract<39:32>(v3704)
  t369 = extract<31:24>(v3703)
  t370 = extract<23:16>(v3703)
  t371 = extract<15:8>(v3703)
  t372 = extract<63:56>(v4252)
  t373 = extract<55:48>(v4252)
  t374 = extract<47:40>(v4252)
  t375 = extract<39:32>(v4252)
  t376 = extract<31:24>(v4252)
  t377 = extract<23:16>(v4252)
  t378 = extract<15:8>(v4252)
  t379 = extract<63:56>(v4601)
  t380 = extract<55:48>(v4601)
  t381 = extract<47:40>(v4601)
  t382 = extract<39:32>(v4601)
  t383 = extract<31:24>(v4601)
  t384 = extract<23:16>(v4601)
  t385 = extract<15:8>(v4601)
  t386 = extract<63:56>(v4614)
  t387 = extract<55:48>(v4614)
  t388 = extract<47:40>(v4614)
  t389 = extract<39:32>(v4614)
  t390 = extract<31:24>(v4614)
  t391 = extract<23:16>(v4614)
  t392 = extract<15:8>(v4614)
  t393 = extract<63:56>(v4873)
  t394 = extract<55:48>(v4873)
  t395 = extract<47:40>(v4873)
  t396 = extract<39:32>(v4873)
  t397 = extract<31:24>(v4873)
  t398 = extract<23:16>(v4873)
  t399 = extract<15:8>(v4873)
  t400 = extract<63:56>(v4904)
  t401 = extract<55:48>(v4904)
  t402 = extract<47:40>(v4904)
  t403 = extract<39:32>(v4904)
  t404 = extract<31:24>(v4904)
  t405 = extract<23:16>(v4904)
  t406 = extract<15:8>(v4904)
  t407 = extract<63:56>(v5095)
  t408 = extract<55:48>(v5095)
  t409 = extract<47:40>(v5095)
  t410 = extract<39:32>(v5095)
  t411 = extract<31:24>(v5095)
  t412 = extract<23:16>(v5095)
  t413 = extract<15:8>(v5095)
  t414 = extract<63:56>(v5152)
  t415 = extract<55:48>(v5152)
  t416 = extract<47:40>(v5152)
  t417 = extract<39:32>(v5152)
  t418 = extract<31:24>(v5152)
  t419 = extract<23:16>(v5152)
  t420 = extract<15:8>(v5152)
  t421 = extract<63:56>(v5233)
  t422 = extract<55:48>(v5233)
  t423 = extract<47:40>(v5233)
  t424 = extract<39:32>(v5233)
  t425 = extract<31:24>(v5233)
  t426 = extract<23:16>(v5233)
  t427 = extract<15:8>(v5233)
  t428 = extract<63:56>(v5336)
  t429 = extract<55:48>(v5336)
  t430 = extract<47:40>(v5336)
  t431 = extract<39:32>(v5336)
  t432 = extract<31:24>(v5336)
  t433 = extract<23:16>(v5336)
  t434 = extract<15:8>(v5336)
  t435 = extract<63:56>(v5328)
  t436 = extract<55:48>(v5328)
  t437 = extract<47:40>(v5328)
  t438 = extract<39:32>(v5328)
  t439 = extract<31:24>(v5328)
  t440 = extract<23:16>(v5328)
  t441 = extract<15:8>(v5328)
  t442 = extract<63:56>(v5415)
  t443 = extract<55:48>(v5415)
  t444 = extract<47:40>(v5415)
  t445 = extract<39:32>(v5415)
  t446 = extract<31:24>(v5415)
  t447 = extract<23:16>(v5415)
  t448 = extract<15:8>(v5415)
  t449 = extract<63:56>(v5480)
  t450 = extract<55:48>(v5480)
  t451 = extract<47:40>(v5480)
  t452 = extract<39:32>(v5480)
  t453 = extract<31:24>(v5480)
  t454 = extract<23:16>(v5480)
  t455 = extract<15:8>(v5480)
  t456 = extract<63:56>(v5543)
  t457 = extract<55:48>(v5543)
  t458 = extract<47:40>(v5543)
  t459 = extract<39:32>(v5543)
  t460 = extract<31:24>(v5543)
  t461 = extract<23:16>(v5543)
  t462 = extract<15:8>(v5543)
  t463 = extract<63:56>(v5961)
  t464 = extract<55:48>(v5961)
  t465 = extract<47:40>(v5961)
  t466 = extract<39:32>(v5961)
  t467 = extract<31:24>(v5961)
  t468 = extract<23:16>(v5961)
  t469 = extract<15:8>(v5961)
  t470 = extract<63:56>(v6057)
  t471 = extract<55:48>(v6057)
  t472 = extract<47:40>(v6057)
  t473 = extract<39:32>(v6057)
  t474 = extract<31:24>(v6057)
  t475 = extract<23:16>(v6057)
  t476 = extract<15:8>(v6057)
  t477 = extract<63:56>(v6170)
  t478 = extract<55:48>(v6170)
  t479 = extract<47:40>(v6170)
  t480 = extract<39:32>(v6170)
  t481 = extract<31:24>(v6170)
  t482 = extract<23:16>(v6170)
  t483 = extract<15:8>(v6170)
  t484 = extract<63:56>(v6189)
  t485 = extract<55:48>(v6189)
  t486 = extract<47:40>(v6189)
  t487 = extract<39:32>(v6189)
  t488 = extract<31:24>(v6189)
  t489 = extract<23:16>(v6189)
  t490 = extract<15:8>(v6189)
  t491 = extract<63:56>(v5988)
  t492 = extract<55:48>(v5988)
  t493 = extract<47:40>(v5988)
  t494 = extract<39:32>(v5988)
  t495 = extract<31:24>(v5988)
  t496 = extract<23:16>(v5988)
  t497 = extract<15:8>(v5988)
  t498 = extract<63:56>(v6244)
  t499 = extract<55:48>(v6244)
  t500 = extract<47:40>(v6244)
  t501 = extract<39:32>(v6244)
  t502 = extract<31:24>(v6244)
  t503 = extract<23:16>(v6244)
  t504 = extract<15:8>(v6244)
  t505 = extract<63:56>(v6263)
  t506 = extract<55:48>(v6263)
  t507 = extract<47:40>(v6263)
  t508 = extract<39:32>(v6263)
  t509 = extract<31:24>(v6263)
  t510 = extract<23:16>(v6263)
  t511 = extract<15:8>(v6263)
  t512 = extract<63:56>(v6437)
  t513 = extract<55:48>(v6437)
  t514 = extract<47:40>(v6437)
  t515 = extract<39:32>(v6437)
  t516 = extract<31:24>(v6437)
  t517 = extract<23:16>(v6437)
  t518 = extract<15:8>(v6437)
  t519 = (v6465 - v6472)
  t520 = ((v6480 == 1) ? 0x1 : 0x0)
  t521 = extract<63:56>(v6286)
  t522 = extract<55:48>(v6286)
  t523 = extract<47:40>(v6286)
  t524 = extract<39:32>(v6286)
  t525 = extract<31:24>(v6286)
  t526 = extract<23:16>(v6286)
  t527 = extract<15:8>(v6286)
  t528 = (v6552 - v6559)
  t529 = extract<31:0>(v6576)
  t530 = ((v6574 == 1) ? 0x1 : 0x0)
  t531 = (v6639 - v6655)
  t532 = extract<63:56>(v6672)
  t533 = extract<55:48>(v6672)
  t534 = extract<47:40>(v6672)
  t535 = extract<39:32>(v6672)
  t536 = extract<31:24>(v6672)
  t537 = extract<23:16>(v6672)
  t538 = extract<15:8>(v6672)
  t539 = extract<63:56>(v6698)
  t540 = extract<55:48>(v6698)
  t541 = extract<47:40>(v6698)
  t542 = extract<39:32>(v6698)
  t543 = extract<31:24>(v6698)
  t544 = extract<23:16>(v6698)
  t545 = extract<15:8>(v6698)
  t546 = extract<63:56>(v6711)
  t547 = extract<55:48>(v6711)
  t548 = extract<47:40>(v6711)
  t549 = extract<39:32>(v6711)
  t550 = extract<31:24>(v6711)
  t551 = extract<23:16>(v6711)
  t552 = extract<15:8>(v6711)
  t553 = extract<31:0>(v6730)
  t554 = (((v6574 == 1) ? 0x1 : 0x0) & ((v6480 == 1) ? 0x1 : 0x0))
  t555 = zext<?>(v6846)
  t556 = (v6847 & v6732)
  t557 = extract<63:56>(v6851)
  t558 = extract<55:48>(v6851)
  t559 = extract<47:40>(v6851)
  t560 = extract<39:32>(v6851)
  t561 = extract<31:24>(v6850)
  t562 = extract<23:16>(v6850)
  t563 = extract<15:8>(v6850)
  t564 = extract<63:56>(v8269)
  t565 = extract<55:48>(v8269)
  t566 = extract<47:40>(v8269)
  t567 = extract<39:32>(v8269)
  t568 = extract<31:24>(v8269)
  t569 = extract<23:16>(v8269)
  t570 = extract<15:8>(v8269)
  t571 = (((v6670 == 1) ? 0x1 : 0x0) & ((v6480 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v8377)
  t573 = (v8381 & v8378)
  t574 = (v8384 | 0x1)
  t575 = extract<63:56>(v8277)
  t576 = extract<55:48>(v8277)
  t577 = extract<47:40>(v8277)
  t578 = extract<39:32>(v8277)
  t579 = extract<31:24>(v8277)
  t580 = extract<23:16>(v8277)
  t581 = extract<15:8>(v8277)
  t582 = extract<63:56>(v8496)
  t583 = extract<55:48>(v8496)
  t584 = extract<47:40>(v8496)
  t585 = extract<39:32>(v8496)
  t586 = extract<31:24>(v8496)
  t587 = extract<23:16>(v8496)
  t588 = extract<15:8>(v8496)
  t589 = extract<63:56>(v8504)
  t590 = extract<55:48>(v8504)
  t591 = extract<47:40>(v8504)
  t592 = extract<39:32>(v8504)
  t593 = extract<31:24>(v8504)
  t594 = extract<23:16>(v8504)
  t595 = extract<15:8>(v8504)
  t596 = extract<63:56>(v8762)
  t597 = extract<55:48>(v8762)
  t598 = extract<47:40>(v8762)
  t599 = extract<39:32>(v8762)
  t600 = extract<31:24>(v8762)
  t601 = extract<23:16>(v8762)
  t602 = extract<15:8>(v8762)
  t603 = extract<63:56>(v8803)
  t604 = extract<55:48>(v8803)
  t605 = extract<47:40>(v8803)
  t606 = extract<39:32>(v8803)
  t607 = extract<31:24>(v8803)
  t608 = extract<23:16>(v8803)
  t609 = extract<15:8>(v8803)
  t610 = extract<63:56>(v8978)
  t611 = extract<55:48>(v8978)
  t612 = extract<47:40>(v8978)
  t613 = extract<39:32>(v8978)
  t614 = extract<31:24>(v8978)
  t615 = extract<23:16>(v8978)
  t616 = extract<15:8>(v8978)
  t617 = extract<63:56>(v8986)
  t618 = extract<55:48>(v8986)
  t619 = extract<47:40>(v8986)
  t620 = extract<39:32>(v8986)
  t621 = extract<31:24>(v8986)
  t622 = extract<23:16>(v8986)
  t623 = extract<15:8>(v8986)
  t624 = (v9049 - v9040)
  t625 = (extract<31:0>(v9062) + zext<?>(v9071))
  t626 = extract<63:56>(v9220)
  t627 = extract<55:48>(v9220)
  t628 = extract<47:40>(v9220)
  t629 = extract<39:32>(v9220)
  t630 = extract<31:24>(v9220)
  t631 = extract<23:16>(v9220)
  t632 = extract<15:8>(v9220)
  t633 = extract<63:56>(v9273)
  t634 = extract<55:48>(v9273)
  t635 = extract<47:40>(v9273)
  t636 = extract<39:32>(v9273)
  t637 = extract<31:24>(v9273)
  t638 = extract<23:16>(v9273)
  t639 = extract<15:8>(v9273)
  t640 = concat(v8537, v8538, v8539, v8540, v8541, v8542, v8543, v8544, v8526, v8527, v8528, v8529, v8530, v8531, v8532, v8533)
  t641 = concat(v9006, v9007, v9008, v9009, v9010, v9011, v9012, v9013, v8995, v8996, v8997, v8998, v8999, v9000, v9001, v9002)
  t642 = extract<63:56>(v9537)
  t643 = extract<55:48>(v9537)
  t644 = extract<47:40>(v9537)
  t645 = extract<39:32>(v9537)
  t646 = extract<31:24>(v9537)
  t647 = extract<23:16>(v9537)
  t648 = extract<15:8>(v9537)
  t649 = extract<63:56>(v9541)
  t650 = extract<55:48>(v9541)
  t651 = extract<47:40>(v9541)
  t652 = extract<39:32>(v9541)
  t653 = extract<31:24>(v9541)
  t654 = extract<23:16>(v9541)
  t655 = extract<15:8>(v9541)
  t656 = extract<63:56>(v9557)
  t657 = extract<55:48>(v9557)
  t658 = extract<47:40>(v9557)
  t659 = extract<39:32>(v9557)
  t660 = extract<31:24>(v9557)
  t661 = extract<23:16>(v9557)
  t662 = extract<15:8>(v9557)
  t663 = extract<63:56>(v9514)
  t664 = extract<55:48>(v9514)
  t665 = extract<47:40>(v9514)
  t666 = extract<39:32>(v9514)
  t667 = extract<31:24>(v9514)
  t668 = extract<23:16>(v9514)
  t669 = extract<15:8>(v9514)
  t670 = extract<63:56>(v9549)
  t671 = extract<55:48>(v9549)
  t672 = extract<47:40>(v9549)
  t673 = extract<39:32>(v9549)
  t674 = extract<31:24>(v9549)
  t675 = extract<23:16>(v9549)
  t676 = extract<15:8>(v9549)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18161737d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e0229f: mov rbp, rsp
    rbp = v2783;

    // 0x180e022a9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e022bd: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180e022cc: sub rax, rdi
    rax = t1;

    // 0x180e022d8: imul rcx, rax
    rcx = v2824;

    // 0x180e022dc: mov r8, rcx
    r8 = v2853;

    // 0x180e022f5: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180e02334: sub rcx, r8
    rcx = t2;

    // 0x180e02337: mov r9, rcx
    r9 = v2959;

    // 0x180e02344: mov r8, r14
    r8 = v2889;

    // 0x180e02347: xor r8, rdi
    r8 = v2969;

    // 0x180e0234e: mov rcx, r8
    rcx = v2980;

    // 0x180e02355: mov rsi, r8
    rsi = v2980;

    // 0x180e02362: imul r9, rcx
    r9 = v2967;

    // 0x180e0237b: mov r8, r14
    r8 = v2889;

    // 0x180e0237e: xor r8, rdi
    r8 = v3037;

    // 0x180e02385: mov rcx, r8
    rcx = v3048;

    // 0x180e0238c: mov r9, r8
    r9 = v3048;

    // 0x180e023b7: mov r9, r14
    r9 = v2889;

    // 0x180e023ba: xor r9, rdi
    r9 = v3104;

    // 0x180e023c1: mov rcx, r9
    rcx = v3115;

    // 0x180e023c8: mov r10, r9
    r10 = v3115;

    // 0x180e023fc: mov r9, r14
    r9 = v2889;

    // 0x180e023ff: xor r9, r8
    r9 = v3187;

    // 0x180e02406: mov rcx, r9
    rcx = v3198;

    // 0x180e0240d: mov r10, r9
    r10 = v3198;

    // 0x180e0243d: mov r9, r14
    r9 = v2889;

    // 0x180e02440: xor r9, r8
    r9 = v3264;

    // 0x180e02447: mov rcx, r9
    rcx = v3275;

    // 0x180e0244e: mov r10, r9
    r10 = v3275;

    // 0x180e02471: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e02480: mov r9, rcx
    r9 = v3339;

    // 0x180e02483: mov r13, rcx
    r13 = v3339;

    // 0x180e02486: xor r9, r8
    r9 = t3;

    // 0x180e02489: imul r9, r8
    r9 = t4;

    // 0x180e0248d: mov rcx, r9
    rcx = v3354;

    // 0x180e02490: shr rcx, 0x3c
    rcx = t5;

    // 0x180e02494: mov rdi, r9
    rdi = v3354;

    // 0x180e02497: shr rdi, 0x20
    rdi = t6;

    // 0x180e0249b: shr rdi, cl
    rdi = t7;

    // 0x180e0249e: xor rdi, r9
    rdi = t8;

    // 0x180e024ab: mov r11, r13
    r11 = v3345;

    // 0x180e024ae: xor r11, r10
    r11 = t9;

    // 0x180e024b1: imul r11, r10
    r11 = t10;

    // 0x180e024b5: mov rcx, r11
    rcx = v3401;

    // 0x180e024b8: shr rcx, 0x3c
    rcx = t11;

    // 0x180e024bc: mov r9, r11
    r9 = v3401;

    // 0x180e024bf: shr r9, 0x20
    r9 = t12;

    // 0x180e024c3: shr r9, cl
    r9 = t13;

    // 0x180e024c6: imul rdi, r8
    rdi = t14;

    // 0x180e024ca: xor r9, r11
    r9 = t15;

    // 0x180e024cd: imul r9, r10
    r9 = t16;

    // 0x180e024d1: xor r9, rdi
    r9 = t17;

    // 0x180e024de: mov r10, r13
    r10 = v3345;

    // 0x180e024e5: xor r10, r8
    r10 = t18;

    // 0x180e024e8: imul r10, r8
    r10 = t19;

    // 0x180e024ec: mov rcx, r10
    rcx = v3474;

    // 0x180e024ef: shr rcx, 0x3c
    rcx = t20;

    // 0x180e024f3: mov r11, r10
    r11 = v3474;

    // 0x180e024f6: shr r11, 0x20
    r11 = t21;

    // 0x180e024fa: shr r11, cl
    r11 = t22;

    // 0x180e02507: xor rcx, r9
    rcx = t23;

    // 0x180e0250a: xor r11, r10
    r11 = t24;

    // 0x180e0250d: imul r11, r8
    r11 = t25;

    // 0x180e02511: xor r11, rdi
    r11 = t26;

    // 0x180e0251e: xor r8, r11
    r8 = t27;

    // 0x180e02521: or r8, rcx
    r8 = t28;

    // 0x180e0252e: mov r10, r13
    r10 = v3345;

    // 0x180e02531: xor r10, r9
    r10 = t29;

    // 0x180e02534: imul r10, r9
    r10 = t30;

    // 0x180e02538: mov rcx, r10
    rcx = v3557;

    // 0x180e0253b: shr rcx, 0x3c
    rcx = t31;

    // 0x180e0253f: mov r11, r10
    r11 = v3557;

    // 0x180e02542: shr r11, 0x20
    r11 = t32;

    // 0x180e02546: shr r11, cl
    r11 = t33;

    // 0x180e02549: xor r11, r10
    r11 = t34;

    // 0x180e0254c: imul r11, r9
    r11 = t35;

    // 0x180e02550: xor r11, rdi
    r11 = t36;

    // 0x180e02588: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e0259e: xor rcx, r11
    rcx = t37;

    // 0x180e025a5: or rcx, r8
    rcx = t38;

    // 0x180e025ad: setne cl
    rcx = t39;

    // 0x180e025b0: and ecx, edx
    rcx = t40;

    // 0x180e025b2: mov r10, rcx
    r10 = v3704;

    // 0x180e025c6: sub r13, rsi
    r13 = v3724;

    // 0x180e025d3: mov r8, r14
    r8 = v2889;

    // 0x180e025d6: xor r8, rdi
    r8 = v3734;

    // 0x180e025dd: mov rcx, r8
    rcx = v3745;

    // 0x180e025e4: mov r9, r8
    r9 = v3745;

    // 0x180e025ee: imul r13, r10
    r13 = t41;

    // 0x180e025f2: add r13, rsi
    r13 = v3774;

    // 0x180e02606: mov r8, r14
    r8 = v2889;

    // 0x180e02609: xor r8, rdi
    r8 = v3797;

    // 0x180e02610: mov rcx, r8
    rcx = v3808;

    // 0x180e02617: mov rsi, r8
    rsi = v3808;

    // 0x180e02635: mov r8, r14
    r8 = v2889;

    // 0x180e02638: xor r8, rdi
    r8 = v3855;

    // 0x180e0263f: mov rcx, r8
    rcx = v3866;

    // 0x180e02646: mov r10, r8
    r10 = v3866;

    // 0x180e0268b: sub r8, r13
    r8 = t42;

    // 0x180e0268e: imul r8, rdx
    r8 = v3953;

    // 0x180e0269b: lea rdx, [r8 + r13]
    rdx = t43;

    // 0x180e026a9: sub r12, rdx
    r12 = t44;

    // 0x180e026ac: neg rdx
    rdx = t45;

    // 0x180e026af: imul r12, rdi
    r12 = v3989;

    // 0x180e026c3: mov rdi, r14
    rdi = v2889;

    // 0x180e026c6: xor rdi, rsi
    rdi = v4018;

    // 0x180e026cd: mov rcx, rdi
    rcx = v4029;

    // 0x180e026d4: mov r10, rdi
    r10 = v4029;

    // 0x180e02704: mov r10, rcx
    r10 = v4099;

    // 0x180e02718: mov rsi, r14
    rsi = v2889;

    // 0x180e0271b: xor rsi, rax
    rsi = v4119;

    // 0x180e02722: mov rcx, rsi
    rcx = v4130;

    // 0x180e02729: mov rdi, rsi
    rdi = v4130;

    // 0x180e0273d: sub rdi, r13
    rdi = t46;

    // 0x180e02740: sub rdi, r8
    rdi = t47;

    // 0x180e02743: sub rdi, r12
    rdi = t48;

    // 0x180e02750: add r11, rdi
    r11 = t49;

    // 0x180e0277d: lea rax, [r12 + r11]
    rax = v4005;

    // 0x180e02785: sub rdx, rax
    rdx = t50;

    // 0x180e02792: mov r10, r14
    r10 = v2889;

    // 0x180e02795: xor r10, rdi
    r10 = v4273;

    // 0x180e0279c: mov rcx, r10
    rcx = v4284;

    // 0x180e027a3: mov rax, r10
    rax = v4284;

    // 0x180e027b7: add r9, rdx
    r9 = t51;

    // 0x180e027cb: mov rdi, r14
    rdi = v2889;

    // 0x180e027ce: xor rdi, rdx
    rdi = v4334;

    // 0x180e027d5: mov rcx, rdi
    rcx = v4345;

    // 0x180e027dc: mov r10, rdi
    r10 = v4345;

    // 0x180e02807: mov r10, r14
    r10 = v2889;

    // 0x180e0280a: xor r10, rdi
    r10 = v4401;

    // 0x180e02811: mov rcx, r10
    rcx = v4412;

    // 0x180e02818: mov rbx, r10
    rbx = v4412;

    // 0x180e0285a: mov r10, r14
    r10 = v2889;

    // 0x180e02864: xor r10, rdi
    r10 = v4503;

    // 0x180e0286b: mov rcx, r10
    rcx = v4525;

    // 0x180e02872: mov rbx, r10
    rbx = v4525;

    // 0x180e0289d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2853;

    // 0x180e028a1: lea rcx, [rsi + rcx]
    rcx = t52;

    // 0x180e028a5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x180e028a9: mov r10, qword ptr [rsi]
    r10 = v2710;

    // 0x180e028ac: mov r15, qword ptr [rsi + 0x38]
    r15 = v2050;

    // 0x180e028b0: mov rdi, qword ptr [rsi + 0x80]
    rdi = v2049;

    // 0x180e028be: mov rdi, qword ptr [rsi + 0xc8]
    rdi = v2051;

    // 0x180e028da: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3011;

    // 0x180e028f4: mov rbx, rsi
    rbx = v4661;

    // 0x180e02905: xor r14, rsi
    r14 = v4681;

    // 0x180e0290c: mov rcx, r14
    rcx = v4690;

    // 0x180e02913: mov rdx, r14
    rdx = v4690;

    // 0x180e02942: sub rdx, r13
    rdx = t53;

    // 0x180e02945: sub rdx, r8
    rdx = t54;

    // 0x180e02948: sub rdx, r12
    rdx = t55;

    // 0x180e0294b: sub rdx, r11
    rdx = v4793;

    // 0x180e0294e: sub rdx, r9
    rdx = v4801;

    // 0x180e0295b: add rax, rdx
    rax = t56;

    // 0x180e0295e: add r13, r10
    r13 = t57;

    // 0x180e02961: add r13, r8
    r13 = t58;

    // 0x180e02964: add r13, qword ptr [rbp - 0x20]
    r13 = t59;

    // 0x180e02968: add r13, r9
    r13 = v4843;

    // 0x180e02975: add rcx, r13
    rcx = t60;

    // 0x180e0297c: add rcx, rax
    rcx = v4861;

    // 0x180e02983: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3624;

    // 0x180e0298a: sub r15, rdx
    r15 = t61;

    // 0x180e02997: add rax, r15
    rax = t62;

    // 0x180e029a8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2820;

    // 0x180e029af: mov r14, qword ptr [rbp - 0x30]
    r14 = v3345;

    // 0x180e029b3: sub r14, rax
    r14 = t63;

    // 0x180e029b6: mov r8, rax
    r8 = v4927;

    // 0x180e029c7: add r14, rax
    r14 = t64;

    // 0x180e029ca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3304;

    // 0x180e029d1: mov r13, rsi
    r13 = v4967;

    // 0x180e029d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3704;

    // 0x180e029db: or r13, r12
    r13 = v4971;

    // 0x180e029de: mov rbx, r13
    rbx = v4973;

    // 0x180e029e1: imul rbx, r14
    rbx = t65;

    // 0x180e029e5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x180e029e9: sub rcx, rbx
    rcx = t66;

    // 0x180e029ec: sub rcx, r8
    rcx = t67;

    // 0x180e029ef: add rcx, rax
    rcx = t68;

    // 0x180e029f2: mov r9, rcx
    r9 = v5004;

    // 0x180e02a06: mov r15, qword ptr [rbp - 0x90]
    r15 = v4601;

    // 0x180e02a0d: sub r15, r8
    r15 = t69;

    // 0x180e02a1a: add r10, r15
    r10 = t70;

    // 0x180e02a1d: imul r13, r10
    r13 = t71;

    // 0x180e02a31: sub rax, r13
    rax = t72;

    // 0x180e02a3e: add r15, rax
    r15 = t73;

    // 0x180e02a41: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3938;

    // 0x180e02a48: imul r9, rcx
    r9 = v5012;

    // 0x180e02a50: imul r15, rcx
    r15 = v5085;

    // 0x180e02a6c: add r8, r9
    r8 = v5120;

    // 0x180e02a6f: imul r8, r12
    r8 = t74;

    // 0x180e02a73: sub r9, r8
    r9 = t75;

    // 0x180e02a80: add rdi, r9
    rdi = t76;

    // 0x180e02a83: imul rdi, rcx
    rdi = v5144;

    // 0x180e02a87: mov r11, rdi
    r11 = v5152;

    // 0x180e02a8e: or rcx, r12
    rcx = t77;

    // 0x180e02a91: or rcx, rsi
    rcx = v5169;

    // 0x180e02aac: or rdx, qword ptr [rbp - 0x38]
    rdx = v2927;

    // 0x180e02ab0: sub r9, r11
    r9 = t78;

    // 0x180e02abd: add rax, r9
    rax = t79;

    // 0x180e02ac0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3967;

    // 0x180e02ac4: imul rax, rsi
    rax = v5223;

    // 0x180e02acc: sub r9, rax
    r9 = t80;

    // 0x180e02acf: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x180e02add: add r11, r9
    r11 = t81;

    // 0x180e02ae0: mov rax, qword ptr [rbp - 0xb0]
    rax = v4099;

    // 0x180e02aef: or rax, rsi
    rax = v5231;

    // 0x180e02af2: or rdx, rax
    rdx = v5285;

    // 0x180e02af5: or rax, qword ptr [rbp - 0x58]
    rax = v5285;

    // 0x180e02af9: or rcx, rax
    rcx = t82;

    // 0x180e02afc: mov r11, qword ptr [rbp - 0x78]
    r11 = v4661;

    // 0x180e02b00: or rcx, r11
    rcx = v5306;

    // 0x180e02b03: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4904;

    // 0x180e02b07: imul rsi, rcx
    rsi = t83;

    // 0x180e02b0b: add rdi, rsi
    rdi = t84;

    // 0x180e02b0e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4873;

    // 0x180e02b1b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5095;

    // 0x180e02b1f: sub r14, rsi
    r14 = t85;

    // 0x180e02b22: sub r14, rbx
    r14 = t86;

    // 0x180e02b25: add rbx, qword ptr [rbp - 0x68]
    rbx = t87;

    // 0x180e02b29: add rbx, rsi
    rbx = t88;

    // 0x180e02b36: add rsi, rbx
    rsi = t89;

    // 0x180e02b39: or rax, r11
    rax = v5299;

    // 0x180e02b3c: imul r14, rax
    r14 = v5370;

    // 0x180e02b40: add rsi, r14
    rsi = t90;

    // 0x180e02b48: sub r10, r13
    r10 = t91;

    // 0x180e02b4b: sub r10, r15
    r10 = t92;

    // 0x180e02b4e: imul r10, rax
    r10 = v5442;

    // 0x180e02b52: add r13, qword ptr [rbp - 0x70]
    r13 = t93;

    // 0x180e02b56: add r13, r15
    r13 = t94;

    // 0x180e02b63: add rax, r13
    rax = t95;

    // 0x180e02b66: add rax, r10
    rax = t96;

    // 0x180e02b7b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2820;

    // 0x180e02b8f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4627;

    // 0x180e02b99: mov rax, qword ptr [rbp - 0xa0]
    rax = v4614;

    // 0x180e02ba0: sub rax, rsi
    rax = t97;

    // 0x180e02ba3: imul rax, rcx
    rax = t98;

    // 0x180e02ba7: add rax, rsi
    rax = t99;

    // 0x180e02bb7: mov cl, byte ptr [rbp - 1]
    rcx = t100;

    // 0x180e02bba: or cl, al
    rcx = t101;

    // 0x180e02bc2: or rax, r11
    rax = v5577;

    // 0x180e02bcf: imul rcx, rax
    rcx = v5591;

    // 0x180e02be0: imul rax, rdi
    rax = v5520;

    // 0x180e02bf6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2889;

    // 0x180e02c01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4642;

    // 0x180e02c05: sub rcx, rsi
    rcx = v5624;

    // 0x180e02c0c: sub rax, rsi
    rax = v5626;

    // 0x180e02c0f: add rsi, rdx
    rsi = v5640;

    // 0x180e02c12: sub rax, rdx
    rax = v5644;

    // 0x180e02c15: sub rcx, rdx
    rcx = v5632;

    // 0x180e02c18: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4477;

    // 0x180e02c20: add rsi, rax
    rsi = v5678;

    // 0x180e02c23: sub rcx, rax
    rcx = v5668;

    // 0x180e02c2a: mov r10, r11
    r10 = v5313;

    // 0x180e02c2d: add rcx, rsi
    rcx = v5682;

    // 0x180e02c42: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3967;

    // 0x180e02c46: imul rax, rdx
    rax = v5723;

    // 0x180e02c54: imul rcx, rdx
    rcx = v5731;

    // 0x180e02c69: mov r11, qword ptr [rbp - 0x80]
    r11 = v4597;

    // 0x180e02c6d: sub rcx, rdx
    rcx = v5733;

    // 0x180e02c83: add rax, rdx
    rax = v5779;

    // 0x180e02c97: add rcx, rsi
    rcx = v5797;

    // 0x180e02ca2: mov rax, qword ptr [rbp - 0x88]
    rax = v4758;

    // 0x180e02cb1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5270;

    // 0x180e02cb5: sub r9, rdx
    r9 = v5248;

    // 0x180e02cc2: add rax, r9
    rax = t102;

    // 0x180e02cc9: sub r9, rax
    r9 = v5843;

    // 0x180e02cd6: add rcx, r9
    rcx = t103;

    // 0x180e02cdd: add r8, qword ptr [rbp - 0xd8]
    r8 = t104;

    // 0x180e02ce4: add r8, qword ptr [rbp - 0x30]
    r8 = t105;

    // 0x180e02ce8: add r8, qword ptr [rbp - 0x18]
    r8 = t106;

    // 0x180e02cec: add r8, rdx
    r8 = v5903;

    // 0x180e02cef: add r8, rax
    r8 = v5911;

    // 0x180e02cf2: add r8, rcx
    r8 = v5919;

    // 0x180e02cff: add rax, r8
    rax = t107;

    // 0x180e02d02: add rax, qword ptr [rbp - 0x10]
    rax = t108;

    // 0x180e02d0d: pop rbp
    rbp = v2057;

    // 0x180ce2215: mov rbp, rsp
    rbp = v5966;

    // 0x180ce221f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180ce2227: mov r14, qword ptr [r12 + 0x198]
    r14 = v5809;

    // 0x180ce2273: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180ce22b3: add rsi, rax
    rsi = v6001;

    // 0x180ce22ce: mov rax, r9
    rax = v6057;

    // 0x180ce22d1: mul r8
    rax = t109;
    rdx = t110;

    // 0x180ce22d4: imul rcx, r9
    rcx = t111;

    // 0x180ce22d8: add rdx, rcx
    rdx = t112;

    // 0x180ce22db: imul r8, rdi
    r8 = t113;

    // 0x180ce22df: add r8, rdx
    r8 = t114;

    // 0x180ce22e2: add rax, qword ptr [r12 + 0x68]
    rax = v6141;

    // 0x180ce22ee: adc r8, qword ptr [r12 + 0x70]
    r8 = t115;

    // 0x180ce2304: imul rcx, rdi
    rcx = t116;

    // 0x180ce2308: mov rax, rdi
    rax = v5988;

    // 0x180ce231c: mul rdx
    rax = t117;
    rdx = t118;

    // 0x180ce231f: add rdx, rcx
    rdx = t119;

    // 0x180ce2322: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ce232a: add rax, qword ptr [r12 + 0x180]
    rax = v6229;

    // 0x180ce2339: adc rdx, qword ptr [r12 + 0x188]
    rdx = t120;

    // 0x180ce2352: mov rdi, rcx
    rdi = v6242;

    // 0x180ce2355: mov r9, rcx
    r9 = v6242;

    // 0x180ce2358: xor rdi, rax
    rdi = t121;

    // 0x180ce235b: imul rdi, rax
    rdi = t122;

    // 0x180ce235f: mov rcx, rdi
    rcx = v6295;

    // 0x180ce2362: shr rcx, 0x3c
    rcx = t123;

    // 0x180ce2366: mov rdx, rdi
    rdx = v6295;

    // 0x180ce2369: shr rdx, 0x20
    rdx = t124;

    // 0x180ce236d: shr rdx, cl
    rdx = t125;

    // 0x180ce2370: xor rdx, rdi
    rdx = t126;

    // 0x180ce237d: mov r8, r9
    r8 = v6286;

    // 0x180ce2380: xor r8, rdi
    r8 = t127;

    // 0x180ce2383: imul r8, rdi
    r8 = t128;

    // 0x180ce2387: mov rcx, r8
    rcx = v6342;

    // 0x180ce238a: shr rcx, 0x3c
    rcx = t129;

    // 0x180ce238e: mov r10, r8
    r10 = v6342;

    // 0x180ce2391: shr r10, 0x20
    r10 = t130;

    // 0x180ce2395: shr r10, cl
    r10 = t131;

    // 0x180ce2398: imul rdx, rax
    rdx = t132;

    // 0x180ce239c: xor r10, r8
    r10 = t133;

    // 0x180ce239f: imul r10, rdi
    r10 = t134;

    // 0x180ce23ad: mov rdi, r9
    rdi = v6286;

    // 0x180ce23b0: xor rdi, rax
    rdi = t135;

    // 0x180ce23b3: imul rdi, rax
    rdi = t136;

    // 0x180ce23b7: mov rcx, rdi
    rcx = v6397;

    // 0x180ce23ba: shr rcx, 0x3c
    rcx = t137;

    // 0x180ce23be: mov r8, rdi
    r8 = v6397;

    // 0x180ce23c1: shr r8, 0x20
    r8 = t138;

    // 0x180ce23c5: shr r8, cl
    r8 = t139;

    // 0x180ce23c8: xor r8, rdi
    r8 = t140;

    // 0x180ce23cb: imul r8, rax
    r8 = t141;

    // 0x180ce23cf: xor r10, rdx
    r10 = t142;

    // 0x180ce23e3: add r11, r10
    r11 = t143;

    // 0x180ce23e6: xor r8, rdx
    r8 = t144;

    // 0x180ce23f6: sete r15b
    r15 = t145;

    // 0x180ce2408: mov r10, r9
    r10 = v6286;

    // 0x180ce2412: mov r8, r9
    r8 = v6286;

    // 0x180ce2415: xor r8, rdi
    r8 = t146;

    // 0x180ce2418: imul r8, rdi
    r8 = t147;

    // 0x180ce241c: mov rcx, r8
    rcx = v6512;

    // 0x180ce241f: shr rcx, 0x3c
    rcx = t148;

    // 0x180ce2423: mov r9, r8
    r9 = v6512;

    // 0x180ce2426: shr r9, 0x20
    r9 = t149;

    // 0x180ce242a: shr r9, cl
    r9 = t150;

    // 0x180ce242d: xor r9, r8
    r9 = t151;

    // 0x180ce2430: imul r9, rdi
    r9 = t152;

    // 0x180ce2434: xor r9, rdx
    r9 = t153;

    // 0x180ce2446: sete dil
    rdi = t154;

    // 0x180ce244a: mov r13d, edi
    r13 = t155;

    // 0x180ce245a: mov r8, r10
    r8 = v6490;

    // 0x180ce245d: xor r8, rdi
    r8 = t156;

    // 0x180ce2460: imul r8, rdi
    r8 = t157;

    // 0x180ce2464: mov rcx, r8
    rcx = v6599;

    // 0x180ce2467: shr rcx, 0x3c
    rcx = t158;

    // 0x180ce246b: mov r9, r8
    r9 = v6599;

    // 0x180ce246e: shr r9, 0x20
    r9 = t159;

    // 0x180ce2472: shr r9, cl
    r9 = t160;

    // 0x180ce2475: xor r9, r8
    r9 = t161;

    // 0x180ce2478: imul r9, rdi
    r9 = t162;

    // 0x180ce247c: xor r9, rdx
    r9 = t163;

    // 0x180ce247f: mov edx, r13d
    rdx = t155;

    // 0x180ce2482: and dl, r15b
    rdx = t164;

    // 0x180ce2494: mov rcx, qword ptr [r12]
    rcx = v5336;

    // 0x180ce249c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180ce24a8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5415;

    // 0x180ce24b4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5480;

    // 0x180ce24c3: mov r15, qword ptr [r12 + 0x170]
    r15 = v5704;

    // 0x180ce24d9: sete dil
    rdi = t165;

    // 0x180ce24dd: mov eax, edi
    rax = t166;

    // 0x180ce24ec: mov r8, r9
    r8 = v6728;

    // 0x180ce24ef: xor r8, rdi
    r8 = v6742;

    // 0x180ce24f6: mov rcx, r8
    rcx = v6753;

    // 0x180ce24fd: mov rsi, r8
    rsi = v6753;

    // 0x180ce2518: mov r8, r9
    r8 = v6728;

    // 0x180ce251b: mov r13, r9
    r13 = v6728;

    // 0x180ce251e: xor r8, rdi
    r8 = v6793;

    // 0x180ce2525: mov rcx, r8
    rcx = v6806;

    // 0x180ce252c: mov r9, r8
    r9 = v6806;

    // 0x180ce253d: movzx ecx, dl
    rcx = t167;

    // 0x180ce2540: and ecx, eax
    rcx = t168;

    // 0x180ce2546: imul r11, rcx
    r11 = t169;

    // 0x180ce256f: sub rdx, r11
    rdx = t170;

    // 0x180ce2572: imul rdx, rcx
    rdx = v6922;

    // 0x180ce2596: mov r8, r13
    r8 = v6797;

    // 0x180ce2599: xor r8, rdi
    r8 = v6957;

    // 0x180ce25a0: mov rcx, r8
    rcx = v6968;

    // 0x180ce25a7: mov r9, r8
    r9 = v6968;

    // 0x180ce25ae: shr r9, cl
    r9 = v6983;

    // 0x180ce25db: mov r8, r13
    r8 = v6797;

    // 0x180ce25e5: xor r8, rbx
    r8 = v7041;

    // 0x180ce25ec: mov rcx, r8
    rcx = v7063;

    // 0x180ce25f3: mov r9, r8
    r9 = v7063;

    // 0x180ce2631: mov r8, r13
    r8 = v6797;

    // 0x180ce2634: xor r8, rdi
    r8 = v7154;

    // 0x180ce263b: mov rcx, r8
    rcx = v7165;

    // 0x180ce2642: mov r10, r8
    r10 = v7165;

    // 0x180ce2656: add rdx, r11
    rdx = t171;

    // 0x180ce2659: sub r10, rdx
    r10 = t172;

    // 0x180ce266a: add r12, r10
    r12 = t173;

    // 0x180ce2673: mov r8, rax
    r8 = v7251;

    // 0x180ce2684: mov rdi, r15
    rdi = v6724;

    // 0x180ce2687: xor rdi, rsi
    rdi = v7271;

    // 0x180ce268e: mov rcx, rdi
    rcx = v7282;

    // 0x180ce2695: mov rax, rdi
    rax = v7282;

    // 0x180ce26a3: add r12, rdx
    r12 = v7212;

    // 0x180ce26b7: mov rsi, r15
    rsi = v6724;

    // 0x180ce26ba: xor rsi, rdx
    rsi = v7334;

    // 0x180ce26c1: mov rcx, rsi
    rcx = v7345;

    // 0x180ce26c8: mov rdi, rsi
    rdi = v7345;

    // 0x180ce26cf: shr rdi, cl
    rdi = v7360;

    // 0x180ce26d9: mov r11, r14
    r11 = v5990;

    // 0x180ce26f0: sub rdx, r12
    rdx = t174;

    // 0x180ce26fe: mov r9, rdx
    r9 = v7421;

    // 0x180ce2721: mov rsi, r15
    rsi = v6724;

    // 0x180ce2724: xor rsi, rdx
    rsi = v7450;

    // 0x180ce272b: mov rcx, rsi
    rcx = v7461;

    // 0x180ce2732: mov rdi, rsi
    rdi = v7461;

    // 0x180ce2764: mov rsi, r15
    rsi = v6724;

    // 0x180ce2767: xor rsi, rdx
    rsi = v7527;

    // 0x180ce276e: mov rcx, rsi
    rcx = v7538;

    // 0x180ce2775: mov rdi, rsi
    rdi = v7538;

    // 0x180ce27b3: mov rdi, r15
    rdi = v6724;

    // 0x180ce27b6: xor rdi, rsi
    rdi = v7629;

    // 0x180ce27bd: mov rcx, rdi
    rcx = v7640;

    // 0x180ce27c4: mov r8, rdi
    r8 = v7640;

    // 0x180ce27df: mov rax, r8
    rax = v7680;

    // 0x180ce27e2: sub rax, r12
    rax = t175;

    // 0x180ce27e5: mov r14, r9
    r14 = v7425;

    // 0x180ce27ec: sub rax, r9
    rax = v7700;

    // 0x180ce27f9: add r9, rax
    r9 = t176;

    // 0x180ce2816: mov rdi, r11
    rdi = v7385;

    // 0x180ce282e: mov rsi, r15
    rsi = v6724;

    // 0x180ce2831: xor rsi, rdx
    rsi = v7795;

    // 0x180ce2838: mov rcx, rsi
    rcx = v7806;

    // 0x180ce283f: mov rax, rsi
    rax = v7806;

    // 0x180ce285a: mov rsi, r15
    rsi = v6724;

    // 0x180ce285d: xor rsi, rdx
    rsi = v7846;

    // 0x180ce2864: mov rcx, rsi
    rcx = v7857;

    // 0x180ce286b: mov rbx, rsi
    rbx = v7857;

    // 0x180ce2896: mov rsi, r15
    rsi = v6724;

    // 0x180ce2899: xor rsi, rdx
    rsi = v7913;

    // 0x180ce28a0: mov rcx, rsi
    rcx = v7924;

    // 0x180ce28a7: mov rbx, rsi
    rbx = v7924;

    // 0x180ce28de: add rdx, r12
    rdx = v7315;

    // 0x180ce28eb: sub rsi, rdx
    rsi = t177;

    // 0x180ce2903: mov r11, r15
    r11 = v6724;

    // 0x180ce2906: xor r11, rdi
    r11 = v8044;

    // 0x180ce290d: mov rcx, r11
    rcx = v8055;

    // 0x180ce2914: mov r14, r11
    r14 = v8055;

    // 0x180ce2949: mov r11, r15
    r11 = v6724;

    // 0x180ce294c: xor r11, rdi
    r11 = v8128;

    // 0x180ce2953: mov rcx, r11
    rcx = v8139;

    // 0x180ce295a: mov r14, r11
    r14 = v8139;

    // 0x180ce296e: sub r14, r12
    r14 = t178;

    // 0x180ce2971: sub r14, qword ptr [rbp - 0x10]
    r14 = v8186;

    // 0x180ce2975: sub r14, r9
    r14 = v8194;

    // 0x180ce2978: sub r14, rsi
    r14 = v8202;

    // 0x180ce2985: add rax, r14
    rax = t179;

    // 0x180ce298c: mov r14, r13
    r14 = v8126;

    // 0x180ce2992: add rdx, qword ptr [rbp - 0x70]
    rdx = t180;

    // 0x180ce2996: add rdx, rsi
    rdx = v8239;

    // 0x180ce29a3: add rcx, rdx
    rcx = t181;

    // 0x180ce29aa: add rcx, rax
    rcx = v8257;

    // 0x180ce29ad: mov r9, rcx
    r9 = v8269;

    // 0x180ce29be: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6057;

    // 0x180ce29c2: mov rax, rdi
    rax = v8292;

    // 0x180ce29c5: mul rsi
    rax = t182;
    rdx = t183;

    // 0x180ce29c8: mov rcx, rax
    rcx = v8296;

    // 0x180ce29d5: imul rax, rdi
    rax = t184;

    // 0x180ce29d9: add rdx, rax
    rdx = t185;

    // 0x180ce29dc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5988;

    // 0x180ce29e3: imul rsi, r8
    rsi = t186;

    // 0x180ce29e7: add rsi, rdx
    rsi = t187;

    // 0x180ce29ef: mov r11, qword ptr [rbp - 0x78]
    r11 = v7385;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    rax = t188;

    // 0x180ce2a05: and al, byte ptr [rbp - 3]
    rax = t189;

    // 0x180ce2a08: movzx eax, al
    rax = t190;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    rdi = t191;

    // 0x180ce2a0e: and edi, eax
    rdi = t192;

    // 0x180ce2a10: or edi, ebx
    rdi = t193;

    // 0x180ce2a22: or r10d, edi
    r10 = t193;

    // 0x180ce2a36: or r10d, r14d
    r10 = t193;

    // 0x180ce2a39: or r10d, edx
    r10 = t193;

    // 0x180ce2a3c: mov rax, r10
    rax = v8468;

    // 0x180ce2a3f: mul qword ptr [rbp - 0xb8]
    rax = t194;
    rdx = t195;

    // 0x180ce2a46: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6189;

    // 0x180ce2a4d: imul rdi, r10
    rdi = t196;

    // 0x180ce2a51: add rdx, rdi
    rdx = t197;

    // 0x180ce2a54: add rax, rcx
    rax = t198;

    // 0x180ce2a57: adc rdx, rsi
    rdx = t199;

    // 0x180ce2a5a: mov r12, qword ptr [rbp - 0x80]
    r12 = v5256;

    // 0x180ce2a76: mov rcx, r11
    rcx = v8333;

    // 0x180ce2a84: or rcx, qword ptr [rbp - 0xc8]
    rcx = v6090;

    // 0x180ce2a8b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6698;

    // 0x180ce2a92: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6797;

    // 0x180ce2a99: sub rdx, rsi
    rdx = v8576;

    // 0x180ce2a9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7741;

    // 0x180ce2aa0: or rdi, qword ptr [rbp - 0x48]
    rdi = v7408;

    // 0x180ce2aa4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7993;

    // 0x180ce2aa8: or rcx, rbx
    rcx = v8597;

    // 0x180ce2aab: or rcx, r14
    rcx = v8232;

    // 0x180ce2aae: or rcx, rdi
    rcx = v8590;

    // 0x180ce2ab1: mov r11, qword ptr [rbp - 0x40]
    r11 = v7251;

    // 0x180ce2ab5: or rcx, r11
    rcx = v8620;

    // 0x180ce2abc: add rdx, rsi
    rdx = v8578;

    // 0x180ce2ac4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6711;

    // 0x180ce2acb: sub rsi, rax
    rsi = t200;

    // 0x180ce2ad8: add rdx, rsi
    rdx = t201;

    // 0x180ce2aec: add rcx, rdx
    rcx = v8678;

    // 0x180ce2af7: mov r9, qword ptr [rbp - 0x58]
    r9 = v6902;

    // 0x180ce2afb: or r9, qword ptr [rbp - 0x60]
    r9 = t202;

    // 0x180ce2aff: or r9, rdi
    r9 = v8707;

    // 0x180ce2b02: mov rcx, rbx
    rcx = v8597;

    // 0x180ce2b05: or rcx, r14
    rcx = v8232;

    // 0x180ce2b08: or rcx, r9
    rcx = v8714;

    // 0x180ce2b0b: or rcx, r11
    rcx = v8730;

    // 0x180ce2b18: imul rdx, rcx
    rdx = t203;

    // 0x180ce2b26: add rsi, rdx
    rsi = t204;

    // 0x180ce2b29: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6286;

    // 0x180ce2b30: imul rsi, r13
    rsi = t205;

    // 0x180ce2b46: imul rdx, r8
    rdx = t206;

    // 0x180ce2b4a: add rdx, qword ptr [rbp - 0x68]
    rdx = t207;

    // 0x180ce2b4e: imul rdx, rcx
    rdx = t208;

    // 0x180ce2b5c: imul rcx, r8
    rcx = t209;

    // 0x180ce2b60: mov rax, r8
    rax = v8317;

    // 0x180ce2b63: add rdx, rcx
    rdx = t210;

    // 0x180ce2b80: or r9, r11
    r9 = v8714;

    // 0x180ce2b91: mov rcx, r9
    rcx = v8837;

    // 0x180ce2b98: add rcx, rsi
    rcx = v8826;

    // 0x180ce2bb1: add rdx, r9
    rdx = v8857;

    // 0x180ce2bb4: add r15, r9
    r15 = v8857;

    // 0x180ce2bbb: add rcx, rdx
    rcx = v8887;

    // 0x180ce2bbe: sub r15, rdx
    r15 = v8879;

    // 0x180ce2bc5: mov r11, r14
    r11 = v8232;

    // 0x180ce2bc8: add r15, rcx
    r15 = v8891;

    // 0x180ce2bdd: imul r8, rax
    r8 = t211;

    // 0x180ce2beb: mul rcx
    rax = t212;
    rdx = t213;

    // 0x180ce2bee: mov rcx, rax
    rcx = v8940;

    // 0x180ce2bf1: mov rsi, rdx
    rsi = v8941;

    // 0x180ce2bf4: add rsi, r8
    rsi = t214;

    // 0x180ce2bf7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6263;

    // 0x180ce2bfe: imul r8, r10
    r8 = t215;

    // 0x180ce2c02: mov rax, r10
    rax = v8468;

    // 0x180ce2c05: mul qword ptr [rbp - 0xe8]
    rax = t216;
    rdx = t217;

    // 0x180ce2c0c: add rdx, r8
    rdx = t218;

    // 0x180ce2c0f: add rax, rcx
    rax = t219;

    // 0x180ce2c12: adc rdx, rsi
    rdx = t220;

    // 0x180ce2c2f: mov r8, qword ptr [rbp - 0x70]
    r8 = v6672;

    // 0x180ce2c33: add rax, r8
    rax = t221;

    // 0x180ce2c36: add rax, qword ptr [rbp - 0xd8]
    rax = t222;

    // 0x180ce2c47: mov rdx, r13
    rdx = v8760;

    // 0x180ce2c4a: and rdx, rcx
    rdx = t223;

    // 0x180ce2c4d: lea rsi, [r13 + 0xc]
    rsi = t224;

    // 0x180ce2c51: and rsi, rcx
    rsi = t225;

    // 0x180ce2c54: mov r10, qword ptr [rbp - 0x60]
    r10 = v6851;

    // 0x180ce2c58: imul rax, r10
    rax = t226;

    // 0x180ce2c5c: shr r13, 0x24
    r13 = t227;

    // 0x180ce2c63: adc r13d, 0
    r13 = t228;

    // 0x180ce2c67: shl r13, 0x24
    r13 = t229;

    // 0x180ce2c6b: or r13, rsi
    r13 = t230;

    // 0x180ce2c6e: sub r13, rax
    r13 = t231;

    // 0x180ce2c7b: add rdx, r13
    rdx = t232;

    // 0x180ce2c8c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6685;

    // 0x180ce2c96: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7408;

    // 0x180ce2ca8: imul rcx, r10
    rcx = t233;

    // 0x180ce2cac: add rcx, rdi
    rcx = t234;

    // 0x180ce2caf: sub rdi, rsi
    rdi = v9124;

    // 0x180ce2cb2: add rsi, r8
    rsi = v9018;

    // 0x180ce2cb5: sub r8, rax
    r8 = t235;

    // 0x180ce2cb8: sub r8, rdx
    r8 = v9170;

    // 0x180ce2cc5: add r9, r8
    r9 = t236;

    // 0x180ce2cc8: add rdx, rax
    rdx = v9058;

    // 0x180ce2cd5: add rax, rdx
    rax = t237;

    // 0x180ce2cd8: mov r14, qword ptr [rbp - 0x38]
    r14 = v7993;

    // 0x180ce2ce0: add rax, r9
    rax = v9206;

    // 0x180ce2d09: add rdx, rsi
    rdx = t238;

    // 0x180ce2d0c: mov r9, qword ptr [rbp - 0x50]
    r9 = v7741;

    // 0x180ce2d14: add rdx, rax
    rdx = v9259;

    // 0x180ce2d29: imul rax, r10
    rax = t239;

    // 0x180ce2d37: add rdx, rax
    rdx = t240;

    // 0x180ce2d3a: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9300;

    // 0x180ce2d3f: sub rax, rdx
    rax = t241;

    // 0x180ce2d4c: add rsi, rax
    rsi = t242;

    // 0x180ce2d54: sub rax, rsi
    rax = v9312;

    // 0x180ce2d61: add rdi, rax
    rdi = t243;

    // 0x180ce2d68: sub rax, rdi
    rax = v9334;

    // 0x180ce2d75: add r8, rax
    r8 = t244;

    // 0x180ce2d7c: sub rax, r8
    rax = v9356;

    // 0x180ce2d89: add r9, rax
    r9 = t245;

    // 0x180ce2d90: sub rax, r9
    rax = v9378;

    // 0x180ce2d9d: add r10, rax
    r10 = t246;

    // 0x180ce2da4: add rcx, rdx
    rcx = t247;

    // 0x180ce2da7: add rcx, rsi
    rcx = v9422;

    // 0x180ce2daa: add rcx, rdi
    rcx = v9430;

    // 0x180ce2dad: add rcx, r8
    rcx = v9438;

    // 0x180ce2db0: add rcx, r9
    rcx = v9446;

    // 0x180ce2db3: add rcx, r10
    rcx = v9454;

    // 0x180ce2dc0: add rax, rcx
    rax = t248;

    // 0x180ce2dc3: add rax, qword ptr [rbp - 0x10]
    rax = t249;

    // 0x180ce2dce: pop rbp
    rbp = v5961;

    // 0x18039cabf: mov rsp, r12
    rsp = v8512;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5328;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = t250;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8633;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8686;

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
    r9 = v5543;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5607;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8762;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8803;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8913;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t251;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9531;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9529;

    // 0x180185aad: mov rdx, rcx
    rdx = v9529;

    // 0x180185ab4: mov r15, rdx
    r15 = v9682;

    // 0x180185abb: mov rcx, rdx
    rcx = v9682;

    // 0x180185ac5: xor r15, rdx
    r15 = v9704;

    // 0x180185acc: xor r15, rbx
    r15 = v9718;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v9807;

    // 0x180185b5a: xor r8, rax
    r8 = v9809;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v9829;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee7f = t259;
    *(uint8_t*)0x7fff001fee7e = t260;
    *(uint8_t*)0x7fff001fee7d = t261;
    *(uint8_t*)0x7fff001fee7c = t262;
    *(uint8_t*)0x7fff001fee7b = t263;
    *(uint8_t*)0x7fff001fee7a = t264;
    *(uint8_t*)0x7fff001fee79 = t265;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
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
    *(uint8_t*)0x7fff001feee7 = t287;
    *(uint8_t*)0x7fff001feee6 = t288;
    *(uint8_t*)0x7fff001feee5 = t289;
    *(uint8_t*)0x7fff001feee4 = t290;
    *(uint8_t*)0x7fff001feee3 = t291;
    *(uint8_t*)0x7fff001feee2 = t292;
    *(uint8_t*)0x7fff001feee1 = t293;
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
    *(uint8_t*)0x7fff001feeff = t294;
    *(uint8_t*)0x7fff001feefe = t295;
    *(uint8_t*)0x7fff001feefd = t296;
    *(uint8_t*)0x7fff001feefc = t297;
    *(uint8_t*)0x7fff001feefb = t298;
    *(uint8_t*)0x7fff001feefa = t299;
    *(uint8_t*)0x7fff001feef9 = t300;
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
    *(uint8_t*)0x7fff001fef0f = t301;
    *(uint8_t*)0x7fff001fef0e = t302;
    *(uint8_t*)0x7fff001fef0d = t303;
    *(uint8_t*)0x7fff001fef0c = t304;
    *(uint8_t*)0x7fff001fef0b = t305;
    *(uint8_t*)0x7fff001fef0a = t306;
    *(uint8_t*)0x7fff001fef09 = t307;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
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
    *(uint8_t*)0x7fff001fef37 = t308;
    *(uint8_t*)0x7fff001fef36 = t309;
    *(uint8_t*)0x7fff001fef35 = t310;
    *(uint8_t*)0x7fff001fef34 = t311;
    *(uint8_t*)0x7fff001fef33 = t312;
    *(uint8_t*)0x7fff001fef32 = t313;
    *(uint8_t*)0x7fff001fef31 = t314;
    *(uint64_t*)0x7fff001fef30 = v2247;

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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef7f = t322;
    *(uint8_t*)0x7fff001fef7e = t323;
    *(uint8_t*)0x7fff001fef7d = t324;
    *(uint8_t*)0x7fff001fef7c = t325;
    *(uint8_t*)0x7fff001fef7b = t326;
    *(uint8_t*)0x7fff001fef7a = t327;
    *(uint8_t*)0x7fff001fef79 = t328;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t329;
    *(uint8_t*)0x7fff001fefbe = t330;
    *(uint8_t*)0x7fff001fefbd = t331;
    *(uint8_t*)0x7fff001fefbc = t332;
    *(uint8_t*)0x7fff001fefbb = t333;
    *(uint8_t*)0x7fff001fefba = t334;
    *(uint8_t*)0x7fff001fefb9 = t335;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d042c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18161738e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18161739c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816173b1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e0229e: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e022b1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t336;
    *(uint8_t*)0x7fff001fedf6 = t337;
    *(uint8_t*)0x7fff001fedf5 = t338;
    *(uint8_t*)0x7fff001fedf4 = t339;
    *(uint8_t*)0x7fff001fedf3 = t340;
    *(uint8_t*)0x7fff001fedf2 = t341;
    *(uint8_t*)0x7fff001fedf1 = t342;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180e022df: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x180e022ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x17100f03155409e8;

    // 0x180e02309: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x998b32ebfa143360;

    // 0x180e0231b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x998b32ebfa14335f;

    // 0x180e02322: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2927;

    // 0x180e02366: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t350;
    *(uint8_t*)0x7fff001fee0e = t351;
    *(uint8_t*)0x7fff001fee0d = t352;
    *(uint8_t*)0x7fff001fee0c = t353;
    *(uint8_t*)0x7fff001fee0b = t354;
    *(uint8_t*)0x7fff001fee0a = t355;
    *(uint8_t*)0x7fff001fee09 = t356;
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x180e0242d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfabfecd83addacca;

    // 0x180e024e1: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t357;
    *(uint8_t*)0x7fff001fee06 = t358;
    *(uint8_t*)0x7fff001fee05 = t359;
    *(uint8_t*)0x7fff001fee04 = t360;
    *(uint8_t*)0x7fff001fee03 = t361;
    *(uint8_t*)0x7fff001fee02 = t362;
    *(uint8_t*)0x7fff001fee01 = t363;
    *(uint64_t*)0x7fff001fee00 = v3345;

    // 0x180e02560: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180e0256c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3624;

    // 0x180e0257d: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3304;

    // 0x180e0258d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3660;

    // 0x180e025b0: and ecx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x180e025b5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t365;
    *(uint8_t*)0x7fff001fed76 = t366;
    *(uint8_t*)0x7fff001fed75 = t367;
    *(uint8_t*)0x7fff001fed74 = t368;
    *(uint8_t*)0x7fff001fed73 = t369;
    *(uint8_t*)0x7fff001fed72 = t370;
    *(uint8_t*)0x7fff001fed71 = t371;
    *(uint64_t*)0x7fff001fed70 = v3704;

    // 0x180e0267a: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3938;

    // 0x180e02697: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3967;

    // 0x180e026f4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b8cf8354c32379a;

    // 0x180e02707: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4099;

    // 0x180e02761: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf770fb456a93c2d9;

    // 0x180e02772: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf770fb456a93c2da;

    // 0x180e02775: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x180e02781: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t372;
    *(uint8_t*)0x7fff001fee16 = t373;
    *(uint8_t*)0x7fff001fee15 = t374;
    *(uint8_t*)0x7fff001fee14 = t375;
    *(uint8_t*)0x7fff001fee13 = t376;
    *(uint8_t*)0x7fff001fee12 = t377;
    *(uint8_t*)0x7fff001fee11 = t378;
    *(uint64_t*)0x7fff001fee10 = v4252;

    // 0x180e02842: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4477;

    // 0x180e0285d: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v2889;

    // 0x180e02893: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x77588ce2c8ee7a54;

    // 0x180e028b7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t379;
    *(uint8_t*)0x7fff001feda6 = t380;
    *(uint8_t*)0x7fff001feda5 = t381;
    *(uint8_t*)0x7fff001feda4 = t382;
    *(uint8_t*)0x7fff001feda3 = t383;
    *(uint8_t*)0x7fff001feda2 = t384;
    *(uint8_t*)0x7fff001feda1 = t385;
    *(uint64_t*)0x7fff001feda0 = v4601;

    // 0x180e028c5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t386;
    *(uint8_t*)0x7fff001fed96 = t387;
    *(uint8_t*)0x7fff001fed95 = t388;
    *(uint8_t*)0x7fff001fed94 = t389;
    *(uint8_t*)0x7fff001fed93 = t390;
    *(uint8_t*)0x7fff001fed92 = t391;
    *(uint8_t*)0x7fff001fed91 = t392;
    *(uint64_t*)0x7fff001fed90 = v4614;

    // 0x180e028d3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4627;

    // 0x180e028e2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4642;

    // 0x180e028f7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4661;

    // 0x180e02931: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x180e0293b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4758;

    // 0x180e0297f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v4873;

    // 0x180e0299a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t400;
    *(uint8_t*)0x7fff001fee16 = t401;
    *(uint8_t*)0x7fff001fee15 = t402;
    *(uint8_t*)0x7fff001fee14 = t403;
    *(uint8_t*)0x7fff001fee13 = t404;
    *(uint8_t*)0x7fff001fee12 = t405;
    *(uint8_t*)0x7fff001fee11 = t406;
    *(uint64_t*)0x7fff001fee10 = v4904;

    // 0x180e029b9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4927;

    // 0x180e02a02: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5016;

    // 0x180e02a4c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v5095;

    // 0x180e02a8a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v5152;

    // 0x180e02ac8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v5233;

    // 0x180e02aeb: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5270;

    // 0x180e02b12: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v5336;

    // 0x180e02b16: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v5328;

    // 0x180e02b43: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v5415;

    // 0x180e02b69: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v5480;

    // 0x180e02baa: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t456;
    *(uint8_t*)0x7fff001fef0e = t457;
    *(uint8_t*)0x7fff001fef0d = t458;
    *(uint8_t*)0x7fff001fef0c = t459;
    *(uint8_t*)0x7fff001fef0b = t460;
    *(uint8_t*)0x7fff001fef0a = t461;
    *(uint8_t*)0x7fff001fef09 = t462;
    *(uint64_t*)0x7fff001fef08 = v5543;

    // 0x180e02be4: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5607;

    // 0x180e02c30: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5704;

    // 0x180e02c9a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5809;

    // 0x180e02ca9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5828;

    // 0x180ce2214: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v5961;

    // 0x180ce2267: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfabfd57b38fff6c2;

    // 0x180ce2270: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180ce2287: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1cce4124778b4dcc;

    // 0x180ce2297: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1cce4124778b4dcb;

    // 0x180ce22a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6090;

    // 0x180ce22ca: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v6057;

    // 0x180ce22e7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t477;
    *(uint8_t*)0x7fff001fed7e = t478;
    *(uint8_t*)0x7fff001fed7d = t479;
    *(uint8_t*)0x7fff001fed7c = t480;
    *(uint8_t*)0x7fff001fed7b = t481;
    *(uint8_t*)0x7fff001fed7a = t482;
    *(uint8_t*)0x7fff001fed79 = t483;
    *(uint64_t*)0x7fff001fed78 = v6170;

    // 0x180ce22f3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t484;
    *(uint8_t*)0x7fff001fed76 = t485;
    *(uint8_t*)0x7fff001fed75 = t486;
    *(uint8_t*)0x7fff001fed74 = t487;
    *(uint8_t*)0x7fff001fed73 = t488;
    *(uint8_t*)0x7fff001fed72 = t489;
    *(uint8_t*)0x7fff001fed71 = t490;
    *(uint64_t*)0x7fff001fed70 = v6189;

    // 0x180ce230b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t491;
    *(uint8_t*)0x7fff001fed8e = t492;
    *(uint8_t*)0x7fff001fed8d = t493;
    *(uint8_t*)0x7fff001fed8c = t494;
    *(uint8_t*)0x7fff001fed8b = t495;
    *(uint8_t*)0x7fff001fed8a = t496;
    *(uint8_t*)0x7fff001fed89 = t497;
    *(uint64_t*)0x7fff001fed88 = v5988;

    // 0x180ce2332: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v6244;

    // 0x180ce2341: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t505;
    *(uint8_t*)0x7fff001fed56 = t506;
    *(uint8_t*)0x7fff001fed55 = t507;
    *(uint8_t*)0x7fff001fed54 = t508;
    *(uint8_t*)0x7fff001fed53 = t509;
    *(uint8_t*)0x7fff001fed52 = t510;
    *(uint8_t*)0x7fff001fed51 = t511;
    *(uint64_t*)0x7fff001fed50 = v6263;

    // 0x180ce23d2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t512;
    *(uint8_t*)0x7fff001fed5e = t513;
    *(uint8_t*)0x7fff001fed5d = t514;
    *(uint8_t*)0x7fff001fed5c = t515;
    *(uint8_t*)0x7fff001fed5b = t516;
    *(uint8_t*)0x7fff001fed5a = t517;
    *(uint8_t*)0x7fff001fed59 = t518;
    *(uint64_t*)0x7fff001fed58 = v6437;

    // 0x180ce23f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x180ce23fa: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2d = t520;

    // 0x180ce240b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t521;
    *(uint8_t*)0x7fff001fed86 = t522;
    *(uint8_t*)0x7fff001fed85 = t523;
    *(uint8_t*)0x7fff001fed84 = t524;
    *(uint8_t*)0x7fff001fed83 = t525;
    *(uint8_t*)0x7fff001fed82 = t526;
    *(uint8_t*)0x7fff001fed81 = t527;
    *(uint64_t*)0x7fff001fed80 = v6286;

    // 0x180ce2443: cmp r9, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x180ce244a: mov r13d, edi
    *(bytes<0>*)<sym> = t529;

    // 0x180ce244d: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint32_t*)0x7fff001fee04 = t529;

    // 0x180ce2491: cmp r9, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x180ce2498: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t532;
    *(uint8_t*)0x7fff001fedc6 = t533;
    *(uint8_t*)0x7fff001fedc5 = t534;
    *(uint8_t*)0x7fff001fedc4 = t535;
    *(uint8_t*)0x7fff001fedc3 = t536;
    *(uint8_t*)0x7fff001fedc2 = t537;
    *(uint8_t*)0x7fff001fedc1 = t538;
    *(uint64_t*)0x7fff001fedc0 = v6672;

    // 0x180ce24a1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v6685;

    // 0x180ce24ad: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t539;
    *(uint8_t*)0x7fff001fed9e = t540;
    *(uint8_t*)0x7fff001fed9d = t541;
    *(uint8_t*)0x7fff001fed9c = t542;
    *(uint8_t*)0x7fff001fed9b = t543;
    *(uint8_t*)0x7fff001fed9a = t544;
    *(uint8_t*)0x7fff001fed99 = t545;
    *(uint64_t*)0x7fff001fed98 = v6698;

    // 0x180ce24bc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t546;
    *(uint8_t*)0x7fff001fed96 = t547;
    *(uint8_t*)0x7fff001fed95 = t548;
    *(uint8_t*)0x7fff001fed94 = t549;
    *(uint8_t*)0x7fff001fed93 = t550;
    *(uint8_t*)0x7fff001fed92 = t551;
    *(uint8_t*)0x7fff001fed91 = t552;
    *(uint64_t*)0x7fff001fed90 = v6711;

    // 0x180ce24dd: mov eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x180ce24df: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t553;

    // 0x180ce253d: movzx ecx, dl
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x180ce2540: and ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x180ce2542: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t557;
    *(uint8_t*)0x7fff001fedd6 = t558;
    *(uint8_t*)0x7fff001fedd5 = t559;
    *(uint8_t*)0x7fff001fedd4 = t560;
    *(uint8_t*)0x7fff001fedd3 = t561;
    *(uint8_t*)0x7fff001fedd2 = t562;
    *(uint8_t*)0x7fff001fedd1 = t563;
    *(uint64_t*)0x7fff001fedd0 = v6851;

    // 0x180ce2550: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x180ce2555: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x180ce2561: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6902;

    // 0x180ce2583: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfa5bafcbb9c9df80;

    // 0x180ce2589: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ce25c7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0ab84fda2e61ea0;

    // 0x180ce25ce: mov dword ptr [rbp - 0x20], edi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180ce25de: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6797;

    // 0x180ce261b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4bd5df0338696421;

    // 0x180ce2624: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180ce265c: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v5256;

    // 0x180ce2676: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7251;

    // 0x180ce26f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7408;

    // 0x180ce270e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x498fbcb0f1ec4370;

    // 0x180ce2714: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ce2753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6310535d6a0fd2b2;

    // 0x180ce279d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7210c1ddf2a46dee;

    // 0x180ce27a6: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ce27d8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0xa5;
    *(uint8_t*)0x7fff001feda5 = 0x34;
    *(uint8_t*)0x7fff001feda4 = 0x4b;
    *(uint8_t*)0x7fff001feda3 = 0xf7;
    *(uint8_t*)0x7fff001feda2 = 0x63;
    *(uint8_t*)0x7fff001feda1 = 0x5f;
    *(uint64_t*)0x7fff001feda0 = v7680;

    // 0x180ce27e8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7425;

    // 0x180ce2801: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7741;

    // 0x180ce2819: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x8f;
    *(uint8_t*)0x7fff001fedbe = 0x26;
    *(uint8_t*)0x7fff001fedbd = 0xe4;
    *(uint8_t*)0x7fff001fedbc = 0x2d;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0x4;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v7385;

    // 0x180ce281d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe93ca0aac8d93bfc;

    // 0x180ce28d6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7993;

    // 0x180ce2938: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bd8f79e1cd4680c;

    // 0x180ce29b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
    *(uint64_t*)0x7fff001fee20 = v8269;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t553;

    // 0x180ce2a08: movzx eax, al
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t529;

    // 0x180ce2a0e: and edi, eax
    *(bytes<0>*)<sym> = t573;

    // 0x180ce2a10: or edi, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x180ce2a5e: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t575;
    *(uint8_t*)0x7fff001fee46 = t576;
    *(uint8_t*)0x7fff001fee45 = t577;
    *(uint8_t*)0x7fff001fee44 = t578;
    *(uint8_t*)0x7fff001fee43 = t579;
    *(uint8_t*)0x7fff001fee42 = t580;
    *(uint8_t*)0x7fff001fee41 = t581;
    *(uint64_t*)0x7fff001fee40 = v8277;

    // 0x180ce2a62: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t582;
    *(uint8_t*)0x7fff001feeae = t583;
    *(uint8_t*)0x7fff001feead = t584;
    *(uint8_t*)0x7fff001feeac = t585;
    *(uint8_t*)0x7fff001feeab = t586;
    *(uint8_t*)0x7fff001feeaa = t587;
    *(uint8_t*)0x7fff001feea9 = t588;
    *(uint64_t*)0x7fff001feea8 = v8496;

    // 0x180ce2a67: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t589;
    *(uint8_t*)0x7fff001feeb6 = t590;
    *(uint8_t*)0x7fff001feeb5 = t591;
    *(uint8_t*)0x7fff001feeb4 = t592;
    *(uint8_t*)0x7fff001feeb3 = t593;
    *(uint8_t*)0x7fff001feeb2 = t594;
    *(uint8_t*)0x7fff001feeb1 = t595;
    *(uint64_t*)0x7fff001feeb0 = v8504;

    // 0x180ce2abf: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8633;

    // 0x180ce2aef: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8686;

    // 0x180ce2b34: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t596;
    *(uint8_t*)0x7fff001fef66 = t597;
    *(uint8_t*)0x7fff001fef65 = t598;
    *(uint8_t*)0x7fff001fef64 = t599;
    *(uint8_t*)0x7fff001fef63 = t600;
    *(uint8_t*)0x7fff001fef62 = t601;
    *(uint8_t*)0x7fff001fef61 = t602;
    *(uint64_t*)0x7fff001fef60 = v8762;

    // 0x180ce2b66: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t603;
    *(uint8_t*)0x7fff001fef7e = t604;
    *(uint8_t*)0x7fff001fef7d = t605;
    *(uint8_t*)0x7fff001fef7c = t606;
    *(uint8_t*)0x7fff001fef7b = t607;
    *(uint8_t*)0x7fff001fef7a = t608;
    *(uint8_t*)0x7fff001fef79 = t609;
    *(uint64_t*)0x7fff001fef78 = v8803;

    // 0x180ce2bcb: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8913;

    // 0x180ce2c15: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t610;
    *(uint8_t*)0x7fff001fefc6 = t611;
    *(uint8_t*)0x7fff001fefc5 = t612;
    *(uint8_t*)0x7fff001fefc4 = t613;
    *(uint8_t*)0x7fff001fefc3 = t614;
    *(uint8_t*)0x7fff001fefc2 = t615;
    *(uint8_t*)0x7fff001fefc1 = t616;
    *(uint64_t*)0x7fff001fefc0 = v8978;

    // 0x180ce2c1d: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t617;
    *(uint8_t*)0x7fff001fefce = t618;
    *(uint8_t*)0x7fff001fefcd = t619;
    *(uint8_t*)0x7fff001fefcc = t620;
    *(uint8_t*)0x7fff001fefcb = t621;
    *(uint8_t*)0x7fff001fefca = t622;
    *(uint8_t*)0x7fff001fefc9 = t623;
    *(uint64_t*)0x7fff001fefc8 = v8986;

    // 0x180ce2c60: cmp rsi, rdx
    *(bytes<0>*)<sym> = t624;

    // 0x180ce2c63: adc r13d, 0
    *(bytes<0>*)<sym> = t625;

    // 0x180ce2ce3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t626;
    *(uint8_t*)0x7fff001fefde = t627;
    *(uint8_t*)0x7fff001fefdd = t628;
    *(uint8_t*)0x7fff001fefdc = t629;
    *(uint8_t*)0x7fff001fefdb = t630;
    *(uint8_t*)0x7fff001fefda = t631;
    *(uint8_t*)0x7fff001fefd9 = t632;
    *(uint64_t*)0x7fff001fefd8 = v9220;

    // 0x180ce2d17: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v9273;

    // 0x18039cac2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x18039cac7;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t640;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t641;

    // 0x18039cacf: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x18039cad4;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t642;
    *(uint8_t*)0x7fff001feff6 = t643;
    *(uint8_t*)0x7fff001feff5 = t644;
    *(uint8_t*)0x7fff001feff4 = t645;
    *(uint8_t*)0x7fff001feff3 = t646;
    *(uint8_t*)0x7fff001feff2 = t647;
    *(uint8_t*)0x7fff001feff1 = t648;
    *(uint64_t*)0x7fff001feff0 = v9537;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t649;
    *(uint8_t*)0x7fff001fefee = t650;
    *(uint8_t*)0x7fff001fefed = t651;
    *(uint8_t*)0x7fff001fefec = t652;
    *(uint8_t*)0x7fff001fefeb = t653;
    *(uint8_t*)0x7fff001fefea = t654;
    *(uint8_t*)0x7fff001fefe9 = t655;
    *(uint64_t*)0x7fff001fefe8 = v9541;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9551;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v9557;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t663;
    *(uint8_t*)0x7fff001fefd6 = t664;
    *(uint8_t*)0x7fff001fefd5 = t665;
    *(uint8_t*)0x7fff001fefd4 = t666;
    *(uint8_t*)0x7fff001fefd3 = t667;
    *(uint8_t*)0x7fff001fefd2 = t668;
    *(uint8_t*)0x7fff001fefd1 = t669;
    *(uint64_t*)0x7fff001fefd0 = v9514;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t670;
    *(uint8_t*)0x7fff001fefce = t671;
    *(uint8_t*)0x7fff001fefcd = t672;
    *(uint8_t*)0x7fff001fefcc = t673;
    *(uint8_t*)0x7fff001fefcb = t674;
    *(uint8_t*)0x7fff001fefca = t675;
    *(uint8_t*)0x7fff001fefc9 = t676;
    *(uint64_t*)0x7fff001fefc8 = v9549;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dd6c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
