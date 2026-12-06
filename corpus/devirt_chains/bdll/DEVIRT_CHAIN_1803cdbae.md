# Devirtualized pseudocode — chain bdll_1803cdbae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cdbae` |
| seed | `0x29d54f51632a9c36` |
| insns_emulated | `3544` |
| expected_insns | `858` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x371f807e272d04b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 6258 |
| stmts after lifting | 2022 |
| constant-only writes before fold | 1025 |
| constant-only writes after fold  | 1025 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x738e89063da4688c
   rcx = 0x8e55b5839fe5d653
   rdx = 0xb00c82fe580f14f8
   r12 = 0xb52c1478db32e88e
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x371f807e272d04ba
```

## CSE common sub-expressions

```
    t1 = (v2886 + v2882)
    t2 = (v2905 - v2824)
    t3 = (v2950 - v2915)
    t4 = (v2966 + v2915)
    t5 = (v3273 ^ v3271)
    t6 = (v3275 * v3271)
    t7 = (v3286 >> 0x3c)
    t8 = (v3295 >> 0x20)
    t9 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t10 = (v3304 ^ v3282)
   t11 = (v3330 * v3271)
   t12 = (v3345 ^ v3343)
   t13 = (v3349 * v3343)
   t14 = (v3360 >> 0x3c)
   t15 = (v3369 >> 0x20)
   t16 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t17 = (v3378 ^ v3356)
   t18 = (v2882 ^ v3392)
   t19 = (v3394 * v3392)
   t20 = (v3405 >> 0x3c)
   t21 = (v3414 >> 0x20)
   t22 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t23 = (v3385 * v3343)
   t24 = (v3423 ^ v3401)
   t25 = (v3434 * v3392)
   t26 = (v3441 ^ v3430)
   t27 = (v3454 ^ v3452)
   t28 = (v3469 * v3452)
   t29 = (v3480 >> 0x3c)
   t30 = (v3489 >> 0x20)
   t31 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t32 = (v3505 ^ v3445)
   t33 = (v3498 ^ v3476)
   t34 = (v3514 * v3452)
   t35 = (v3521 ^ v3430)
   t36 = (v3532 ^ v3525)
   t37 = (v3341 ^ v3430)
   t38 = (v3601 + v3583)
   t39 = (v3534 | v3507)
   t40 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t41 = (v3456 ^ v3627)
   t42 = (v3629 * v3627)
   t43 = (v3640 >> 0x3c)
   t44 = (v3649 >> 0x20)
   t45 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t46 = (v3658 ^ v3636)
   t47 = (v3665 * v3627)
   t48 = (v3672 ^ v3430)
   t49 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3697)
   t51 = (v3603 * v3705)
   t52 = (v3929 - v3903)
   t53 = (v3939 + v3903)
   t54 = (v4109 - v4127)
   t55 = (v4143 + v4135)
   t56 = (v4365 - v4165)
   t57 = (v4578 - v4165)
   t58 = (v4596 + v4588)
   t59 = (v4848 - v4840)
   t60 = (v5055 - v4367)
   t61 = (v5089 + v5081)
   t62 = (v4840 + v2792)
   t63 = (v5115 + v5107)
   t64 = (v5190 * v5186)
   t65 = (v5178 + v5192)
   t66 = (v5204 * v5188)
   t67 = (v5210 * v5188)
   t68 = (v5206 + v5221)
   t69 = (v5217 - v5221)
   t70 = zext<?>(v5298)
   t71 = zext<?>(v5301)
   t72 = zext<?>(v5309)
   t73 = zext<?>(v5320)
   t74 = zext<?>(v5325)
   t75 = zext<?>(v5333)
   t76 = zext<?>(v5342)
   t77 = zext<?>(v5345)
   t78 = zext<?>(v5354)
   t79 = (v5362 >> 0x16)
   t80 = (v5371 >> 0x15)
   t81 = zext<?>(v5380)
   t82 = concat(0x0, ((v5397 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (((~(v5414) & ~(v5418)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5439)
   t85 = zext<?>(v5450)
   t86 = zext<?>(v5455)
   t87 = zext<?>(v5463)
   t88 = zext<?>(v5472)
   t89 = zext<?>(v5481)
   t90 = (v5473 << 0x16)
   t91 = (v5355 | v5489)
   t92 = (v5503 >> 0x2c)
   t93 = (v5512 >> 0x2b)
   t94 = zext<?>(v5521)
   t95 = concat(0x0, ((v5541 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5545)
   t97 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5570)
   t99 = concat(0x0, (((~(v5587) & ~(v5591)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5595)
  t101 = zext<?>(v5604)
  t102 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5629)
  t104 = zext<?>(v5637)
  t105 = zext<?>(v5645)
  t106 = zext<?>(v5654)
  t107 = zext<?>(v5663)
  t108 = (v5672 & v5496)
  t109 = zext<?>(v5681)
  t110 = (v5682 << 0x2c)
  t111 = (v5674 | v5690)
  t112 = (v5704 - v5697)
  t113 = (v5706 * v3698)
  t114 = zext<?>(v5731)
  t115 = zext<?>(v5734)
  t116 = zext<?>(v5742)
  t117 = zext<?>(v5745)
  t118 = zext<?>(v5753)
  t119 = zext<?>(v5762)
  t120 = zext<?>(v5765)
  t121 = zext<?>(v5773)
  t122 = zext<?>(v5782)
  t123 = zext<?>(v5785)
  t124 = zext<?>(v5794)
  t125 = (v5802 >> 0x1a)
  t126 = zext<?>(v5811)
  t127 = zext<?>(v5814)
  t128 = (v5822 >> 0x19)
  t129 = zext<?>(v5831)
  t130 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5864)
  t132 = zext<?>(v5892)
  t133 = zext<?>(v5901)
  t134 = (v5902 << 0x1a)
  t135 = (v5795 | v5912)
  t136 = zext<?>(v5926)
  t137 = zext<?>(v5934)
  t138 = (v5942 >> 0x34)
  t139 = (v5296 >> 0x33)
  t140 = zext<?>(v5958)
  t141 = zext<?>(v5966)
  t142 = zext<?>(v5975)
  t143 = concat(0x0, ((v5996 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6000)
  t145 = concat(0x0, (((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6025)
  t147 = zext<?>(v6033)
  t148 = concat(extract<63:16>(v5944), (extract<15:0>(v5944) + zext<?>(v6044)))
  t149 = zext<?>(v6086)
  t150 = (v6095 & v5919)
  t151 = zext<?>(v6104)
  t152 = (v6105 << 0x34)
  t153 = (v6097 | v6113)
  t154 = (v6120 - v5697)
  t155 = (v5725 + v5697)
  t156 = (v6127 - v5725)
  t157 = (v6145 - v5725)
  t158 = (v6135 + v6157)
  t159 = (v6147 - v6157)
  t160 = (v6211 - v6204)
  t161 = (v6213 + v6221)
  t162 = (v6233 * v6223)
  t163 = -(v6235)
  t164 = (v6243 - v6204)
  t165 = (v6251 + v6221)
  t166 = (v6223 - v6267)
  t167 = (v6271 - v6235)
  t168 = (v6235 + v6204)
  t169 = (v6291 + v6267)
  t170 = (v6307 + v6299)
  t171 = (v6418 | v6231)
  t172 = (v6485 + v2792)
  t173 = (v6495 - v6487)
  t174 = (v6513 & v6509)
  t175 = (0xc + v6511)
  t176 = (v6509 & v6522)
  t177 = (v6531 >> 0x23)
  t178 = zext<?>(v6548)
  t179 = (v6549 << 0x23)
  t180 = (v6557 + v6524)
  t181 = (v6572 & v6522)
  t182 = (v6581 - v6487)
  t183 = (v6564 + v6585)
  t184 = (v6633 - v6631)
  t185 = (v6511 >> 0x22)
  t186 = zext<?>(v6673)
  t187 = (v6674 << 0x22)
  t188 = (v6682 + v6574)
  t189 = (v6689 + v6585)
  t190 = (v6741 + v6733)
  t191 = (v6770 * v6427)
  t192 = (v6772 + v6776)
  t193 = (v6975 * v6427)
  t194 = (v6981 + v6977)
  t195 = (v6977 - v6991)
  t196 = (v7003 + v6995)
  t197 = (v7025 + v7017)
  t198 = (v7047 + v7039)
  t199 = (v7069 + v7061)
  t200 = (v7091 + v7083)
  t201 = (v6778 + v6991)
  t202 = (v7153 + v7145)
  t203 = (v7155 + v5140)
  t204 = zext<?>(v7361)
  t205 = (v7368 * v7366)
  t206 = (v7374 >> 0x20)
  t207 = (v7383 >> 0x3c)
  t208 = (v7376 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t209 = (v7392 ^ v7370)
  t210 = (v7399 * v7366)
  t211 = (v7406 ^ v7364)
  t212 = (v7417 * v7410)
  t213 = (v7423 ^ v7364)
  t214 = (v7425 ^ v7419)
  t215 = (v7439 * v7410)
  t216 = (v7445 ^ v7441)
  t217 = (v7454 * v7410)
  t218 = (v7460 - v7456)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2247)
  t276 = extract<55:48>(v2247)
  t277 = extract<47:40>(v2247)
  t278 = extract<39:32>(v2247)
  t279 = extract<31:24>(v2247)
  t280 = extract<23:16>(v2247)
  t281 = extract<15:8>(v2247)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2805)
  t304 = extract<55:48>(v2805)
  t305 = extract<47:40>(v2805)
  t306 = extract<39:32>(v2805)
  t307 = extract<31:24>(v2805)
  t308 = extract<23:16>(v2805)
  t309 = extract<15:8>(v2805)
  t310 = extract<63:56>(v2982)
  t311 = extract<55:48>(v2982)
  t312 = extract<47:40>(v2982)
  t313 = extract<39:32>(v2982)
  t314 = extract<31:24>(v2982)
  t315 = extract<23:16>(v2982)
  t316 = extract<15:8>(v2982)
  t317 = extract<63:56>(v3009)
  t318 = extract<55:48>(v3009)
  t319 = extract<47:40>(v3009)
  t320 = extract<39:32>(v3009)
  t321 = extract<31:24>(v3009)
  t322 = extract<23:16>(v3009)
  t323 = extract<15:8>(v3009)
  t324 = extract<63:56>(v3022)
  t325 = extract<55:48>(v3022)
  t326 = extract<47:40>(v3022)
  t327 = extract<39:32>(v3022)
  t328 = extract<31:24>(v3022)
  t329 = extract<23:16>(v3022)
  t330 = extract<15:8>(v3022)
  t331 = extract<63:56>(v3035)
  t332 = extract<55:48>(v3035)
  t333 = extract<47:40>(v3035)
  t334 = extract<39:32>(v3035)
  t335 = extract<31:24>(v3035)
  t336 = extract<23:16>(v3035)
  t337 = extract<15:8>(v3035)
  t338 = extract<63:56>(v3052)
  t339 = extract<55:48>(v3052)
  t340 = extract<47:40>(v3052)
  t341 = extract<39:32>(v3052)
  t342 = extract<31:24>(v3052)
  t343 = extract<23:16>(v3052)
  t344 = extract<15:8>(v3052)
  t345 = extract<63:56>(v3347)
  t346 = extract<55:48>(v3347)
  t347 = extract<47:40>(v3347)
  t348 = extract<39:32>(v3347)
  t349 = extract<31:24>(v3347)
  t350 = extract<23:16>(v3347)
  t351 = extract<15:8>(v3347)
  t352 = extract<63:56>(v3564)
  t353 = extract<55:48>(v3564)
  t354 = extract<47:40>(v3564)
  t355 = extract<39:32>(v3564)
  t356 = extract<31:24>(v3564)
  t357 = extract<23:16>(v3564)
  t358 = extract<15:8>(v3564)
  t359 = extract<63:56>(v3583)
  t360 = extract<55:48>(v3583)
  t361 = extract<47:40>(v3583)
  t362 = extract<39:32>(v3583)
  t363 = extract<31:24>(v3583)
  t364 = extract<23:16>(v3583)
  t365 = extract<15:8>(v3583)
  t366 = (v3676 - v3683)
  t367 = (extract<31:0>(v3695) & extract<31:0>(v3625))
  t368 = extract<63:56>(v3698)
  t369 = extract<55:48>(v3698)
  t370 = extract<47:40>(v3698)
  t371 = extract<39:32>(v3698)
  t372 = extract<31:24>(v3697)
  t373 = extract<23:16>(v3697)
  t374 = extract<15:8>(v3697)
  t375 = extract<63:56>(v5140)
  t376 = extract<55:48>(v5140)
  t377 = extract<47:40>(v5140)
  t378 = extract<39:32>(v5140)
  t379 = extract<31:24>(v5140)
  t380 = extract<23:16>(v5140)
  t381 = extract<15:8>(v5140)
  t382 = extract<31:0>(v5296)
  t383 = (v5298 & 0x1dc2d8)
  t384 = (v5301 + v5301)
  t385 = extract<31:0>((v5296 + v5318))
  t386 = (v5320 & 0x3fffff)
  t387 = -(v5309)
  t388 = extract<31:0>((v5296 + v5334))
  t389 = (v5342 + 0x3dc2d8)
  t390 = (v5345 & 0x3fffff)
  t391 = (extract<31:0>(v5373) & 0x31f275)
  t392 = (v5325 - 0x3dc2d8)
  t393 = (v5354 - v5325)
  t394 = extract<63:56>(v5424)
  t395 = extract<55:48>(v5424)
  t396 = extract<47:40>(v5424)
  t397 = extract<39:32>(v5424)
  t398 = extract<31:24>(v5424)
  t399 = extract<23:16>(v5424)
  t400 = extract<15:8>(v5424)
  t401 = (extract<31:0>(v5364) + extract<31:0>(v5403))
  t402 = extract<31:0>((v5440 + v5448))
  t403 = (v5450 & 0x3fffff)
  t404 = (v5450 - v5380)
  t405 = (v5463 - extract<31:0>(v5420))
  t406 = (0x3fffff & v5472)
  t407 = (extract<31:0>(v5514) & 0xc98a9)
  t408 = (v5439 & 0x3fffff)
  t409 = (extract<31:0>(v5543) & extract<31:0>(v5403))
  t410 = (v5455 - 0x38f93a)
  t411 = (extract<31:0>(v5568) | v5545)
  t412 = (v5481 - v5455)
  t413 = (v5380 + extract<31:0>(v5420))
  t414 = -(v5595)
  t415 = (v5604 & 0x3fffff)
  t416 = (extract<31:0>(v5627) & extract<31:0>(v5420))
  t417 = (v5629 | extract<31:0>(v5593))
  t418 = (v5637 + v5521)
  t419 = (v5570 + extract<31:0>(v5505))
  t420 = (v5654 - v5645)
  t421 = (v5663 + 0xe4c54)
  t422 = extract<63:56>(v5706)
  t423 = extract<55:48>(v5706)
  t424 = extract<47:40>(v5706)
  t425 = extract<39:32>(v5706)
  t426 = extract<31:24>(v5706)
  t427 = extract<23:16>(v5706)
  t428 = extract<15:8>(v5706)
  t429 = (v5731 & 0x3ffffff)
  t430 = (v5742 & 0x2fc5d5)
  t431 = (v5745 + v5745)
  t432 = extract<31:0>((0x22fc5d5 + v5296))
  t433 = (v5762 & 0x3ffffff)
  t434 = -(v5753)
  t435 = extract<31:0>((v5296 + v5774))
  t436 = (v5782 + 0x22fc5d5)
  t437 = (v5785 & 0x3ffffff)
  t438 = extract<31:0>(v5804)
  t439 = (v5811 & 0x3ffffff)
  t440 = (extract<31:0>(v5824) & 0x126efab)
  t441 = (v5794 - v5765)
  t442 = (v5765 - v5734)
  t443 = ((extract<31:0>(v5804) + 0x29377d5) + zext<?>(v5858))
  t444 = extract<63:56>(v5877)
  t445 = extract<55:48>(v5877)
  t446 = extract<47:40>(v5877)
  t447 = extract<39:32>(v5877)
  t448 = extract<31:24>(v5877)
  t449 = extract<23:16>(v5877)
  t450 = extract<15:8>(v5877)
  t451 = (v5864 - v5831)
  t452 = (v5892 - extract<31:0>(v5854))
  t453 = (v5901 & 0x3ffffff)
  t454 = (v5864 & 0x3ffffff)
  t455 = (extract<31:0>(v5951) & 0x57f)
  t456 = (v5831 + extract<31:0>(v5854))
  t457 = -(v5966)
  t458 = (v5975 & 0x3ffffff)
  t459 = (extract<31:0>(v5998) & extract<31:0>(v5854))
  t460 = (v5926 - v5934)
  t461 = (extract<31:0>(v6023) | v6000)
  t462 = (v6025 + v5958)
  t463 = (v5934 - v5814)
  t464 = extract<63:56>(v6052)
  t465 = extract<55:48>(v6052)
  t466 = extract<47:40>(v6052)
  t467 = extract<39:32>(v6052)
  t468 = extract<31:24>(v6052)
  t469 = extract<23:16>(v6052)
  t470 = extract<15:8>(v6052)
  t471 = extract<63:56>(v5288)
  t472 = extract<55:48>(v5288)
  t473 = extract<47:40>(v5288)
  t474 = extract<39:32>(v5288)
  t475 = extract<31:24>(v5288)
  t476 = extract<23:16>(v5288)
  t477 = extract<15:8>(v5288)
  t478 = (extract<31:0>(v6078) - v6033)
  t479 = (v6086 + 0x2bf)
  t480 = extract<63:56>(v6181)
  t481 = extract<55:48>(v6181)
  t482 = extract<47:40>(v6181)
  t483 = extract<39:32>(v6181)
  t484 = extract<31:24>(v6181)
  t485 = extract<23:16>(v6181)
  t486 = extract<15:8>(v6181)
  t487 = extract<63:56>(v6317)
  t488 = extract<55:48>(v6317)
  t489 = extract<47:40>(v6317)
  t490 = extract<39:32>(v6317)
  t491 = extract<31:24>(v6317)
  t492 = extract<23:16>(v6317)
  t493 = extract<15:8>(v6317)
  t494 = (v6524 - v6515)
  t495 = (extract<31:0>(v6533) + zext<?>(v6542))
  t496 = (v6574 - 0xc)
  t497 = (extract<31:0>(v6658) + zext<?>(v6667))
  t498 = extract<63:56>(v6751)
  t499 = extract<55:48>(v6751)
  t500 = extract<47:40>(v6751)
  t501 = extract<39:32>(v6751)
  t502 = extract<31:24>(v6751)
  t503 = extract<23:16>(v6751)
  t504 = extract<15:8>(v6751)
  t505 = extract<63:56>(v7221)
  t506 = extract<55:48>(v7221)
  t507 = extract<47:40>(v7221)
  t508 = extract<39:32>(v7221)
  t509 = extract<31:24>(v7221)
  t510 = extract<23:16>(v7221)
  t511 = extract<15:8>(v7221)
  t512 = extract<63:56>(v7225)
  t513 = extract<55:48>(v7225)
  t514 = extract<47:40>(v7225)
  t515 = extract<39:32>(v7225)
  t516 = extract<31:24>(v7225)
  t517 = extract<23:16>(v7225)
  t518 = extract<15:8>(v7225)
  t519 = extract<63:56>(v7241)
  t520 = extract<55:48>(v7241)
  t521 = extract<47:40>(v7241)
  t522 = extract<39:32>(v7241)
  t523 = extract<31:24>(v7241)
  t524 = extract<23:16>(v7241)
  t525 = extract<15:8>(v7241)
  t526 = extract<63:56>(v7199)
  t527 = extract<55:48>(v7199)
  t528 = extract<47:40>(v7199)
  t529 = extract<39:32>(v7199)
  t530 = extract<31:24>(v7199)
  t531 = extract<23:16>(v7199)
  t532 = extract<15:8>(v7199)
  t533 = extract<63:56>(v7233)
  t534 = extract<55:48>(v7233)
  t535 = extract<47:40>(v7233)
  t536 = extract<39:32>(v7233)
  t537 = extract<31:24>(v7233)
  t538 = extract<23:16>(v7233)
  t539 = extract<15:8>(v7233)
  t540 = extract<31:0>(v7215)
  t541 = extract<7:0>(v7456)
  t542 = (0x2 * extract<7:0>(v7456))
  t543 = (0x3 * extract<7:0>(v7456))
  t544 = (0x4 * extract<7:0>(v7456))
  t545 = (0x5 * extract<7:0>(v7456))
  t546 = (0x6 * extract<7:0>(v7456))
  t547 = (0x7 * extract<7:0>(v7456))
  t548 = (0x8 * extract<7:0>(v7456))
  t549 = (0x9 * extract<7:0>(v7456))
  t550 = (0xa * extract<7:0>(v7456))
  t551 = (0xb * extract<7:0>(v7456))
  t552 = (0xc * extract<7:0>(v7456))
  t553 = (0xd * extract<7:0>(v7456))
  t554 = (0xe * extract<7:0>(v7456))
  t555 = (0xf * extract<7:0>(v7456))
  t556 = (0x10 * extract<7:0>(v7456))
  t557 = (0x11 * extract<7:0>(v7456))
  t558 = (0x12 * extract<7:0>(v7456))
  t559 = (0x13 * extract<7:0>(v7456))
  t560 = (0x14 * extract<7:0>(v7456))
  t561 = (0x15 * extract<7:0>(v7456))
  t562 = (0x16 * extract<7:0>(v7456))
  t563 = (0x17 * extract<7:0>(v7456))
  t564 = (0x18 * extract<7:0>(v7456))
  t565 = (0x19 * extract<7:0>(v7456))
  t566 = (0x1a * extract<7:0>(v7456))
  t567 = (0x1b * extract<7:0>(v7456))
  t568 = (0x1c * extract<7:0>(v7456))
  t569 = (0x1d * extract<7:0>(v7456))
  t570 = (0x1e * extract<7:0>(v7456))
  t571 = (0x1f * extract<7:0>(v7456))
  t572 = (0x20 * extract<7:0>(v7456))
  t573 = (0x21 * extract<7:0>(v7456))
  t574 = (0x22 * extract<7:0>(v7456))
  t575 = (0x23 * extract<7:0>(v7456))
  t576 = (0x24 * extract<7:0>(v7456))
  t577 = (0x25 * extract<7:0>(v7456))
  t578 = (0x26 * extract<7:0>(v7456))
  t579 = (0x27 * extract<7:0>(v7456))
  t580 = (0x28 * extract<7:0>(v7456))
  t581 = (0x29 * extract<7:0>(v7456))
  t582 = (0x2a * extract<7:0>(v7456))
  t583 = (0x2b * extract<7:0>(v7456))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180853c65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d98167: mov rbp, rsp
    rbp = v2770;

    // 0x180d98171: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d98179: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d98185: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180d9818a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180d981b1: mov r11, rdx
    r11 = v2848;

    // 0x180d981ce: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180d981ea: lea r8, [rdx + r10]
    r8 = t1;

    // 0x180d981ee: sub r8, rcx
    r8 = t2;

    // 0x180d981f1: imul r8, rdi
    r8 = v2907;

    // 0x180d98208: mov r14, rsi
    r14 = v2936;

    // 0x180d98218: sub rdx, r8
    rdx = t3;

    // 0x180d9821e: add rcx, r8
    rcx = t4;

    // 0x180d98221: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180d9822a: mov r9, r14
    r9 = v2938;

    // 0x180d98231: add rcx, rdx
    rcx = v2974;

    // 0x180d98234: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180d9823d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180d9824c: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180d9825b: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180d98263: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180d9826b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180d9827a: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180d982a0: mov rcx, rax
    rcx = v3080;

    // 0x180d982b3: mov rcx, r11
    rcx = v2850;

    // 0x180d982b6: or rcx, r9
    rcx = v2995;

    // 0x180d982b9: mov r11, r9
    r11 = v2995;

    // 0x180d982c7: mov r9, r8
    r9 = v3050;

    // 0x180d982ce: add rsi, rcx
    rsi = v3134;

    // 0x180d98306: imul r8, rdi
    r8 = v3213;

    // 0x180d98331: mov r8, r10
    r8 = v2882;

    // 0x180d98334: xor r8, rax
    r8 = t5;

    // 0x180d98337: imul r8, rax
    r8 = t6;

    // 0x180d9833b: mov rcx, r8
    rcx = v3282;

    // 0x180d9833e: shr rcx, 0x3c
    rcx = t7;

    // 0x180d98342: mov r9, r8
    r9 = v3282;

    // 0x180d98345: shr r9, 0x20
    r9 = t8;

    // 0x180d98349: shr r9, cl
    r9 = t9;

    // 0x180d9834c: add rsi, rdx
    rsi = v3259;

    // 0x180d98356: xor r9, r8
    r9 = t10;

    // 0x180d98359: imul r9, rax
    r9 = t11;

    // 0x180d9835d: mov r11, r9
    r11 = v3337;

    // 0x180d9836a: mov r8, r10
    r8 = v2882;

    // 0x180d9836d: mov rbx, r10
    rbx = v2882;

    // 0x180d98370: xor r8, rax
    r8 = t12;

    // 0x180d98373: imul r8, rax
    r8 = t13;

    // 0x180d98377: mov rcx, r8
    rcx = v3356;

    // 0x180d9837a: shr rcx, 0x3c
    rcx = t14;

    // 0x180d9837e: mov rdx, r8
    rdx = v3356;

    // 0x180d98381: shr rdx, 0x20
    rdx = t15;

    // 0x180d98385: shr rdx, cl
    rdx = t16;

    // 0x180d98388: xor rdx, r8
    rdx = t17;

    // 0x180d98395: xor r10, r9
    r10 = t18;

    // 0x180d98398: imul r10, r9
    r10 = t19;

    // 0x180d9839c: mov rcx, r10
    rcx = v3401;

    // 0x180d9839f: shr rcx, 0x3c
    rcx = t20;

    // 0x180d983a3: mov r8, r10
    r8 = v3401;

    // 0x180d983a6: shr r8, 0x20
    r8 = t21;

    // 0x180d983aa: shr r8, cl
    r8 = t22;

    // 0x180d983ad: imul rdx, rax
    rdx = t23;

    // 0x180d983b1: xor r8, r10
    r8 = t24;

    // 0x180d983b4: imul r8, r9
    r8 = t25;

    // 0x180d983b8: xor r8, rdx
    r8 = t26;

    // 0x180d983c5: mov r9, rbx
    r9 = v3347;

    // 0x180d983c8: mov rax, rbx
    rax = v3347;

    // 0x180d983d2: xor r9, rsi
    r9 = t27;

    // 0x180d983d5: imul r9, rsi
    r9 = t28;

    // 0x180d983d9: mov rcx, r9
    rcx = v3476;

    // 0x180d983dc: shr rcx, 0x3c
    rcx = t29;

    // 0x180d983e0: mov r10, r9
    r10 = v3476;

    // 0x180d983e3: shr r10, 0x20
    r10 = t30;

    // 0x180d983e7: shr r10, cl
    r10 = t31;

    // 0x180d983f4: xor rcx, r8
    rcx = t32;

    // 0x180d983f7: xor r10, r9
    r10 = t33;

    // 0x180d983fa: imul r10, rsi
    r10 = t34;

    // 0x180d983fe: xor r10, rdx
    r10 = t35;

    // 0x180d9840b: xor r8, r10
    r8 = t36;

    // 0x180d98415: sub r15, r14
    r15 = v3048;

    // 0x180d98418: imul r15, rdi
    r15 = v3552;

    // 0x180d9841c: add r15, r14
    r15 = v3560;

    // 0x180d98426: xor r11, rdx
    r11 = t37;

    // 0x180d9843a: add r14, r11
    r14 = t38;

    // 0x180d9843f: or r8, rcx
    r8 = t39;

    // 0x180d98442: sete bl
    rbx = t40;

    // 0x180d9844f: xor rax, r8
    rax = t41;

    // 0x180d98452: imul rax, r8
    rax = t42;

    // 0x180d98456: mov rcx, rax
    rcx = v3636;

    // 0x180d98459: shr rcx, 0x3c
    rcx = t43;

    // 0x180d9845d: mov r10, rax
    r10 = v3636;

    // 0x180d98460: shr r10, 0x20
    r10 = t44;

    // 0x180d98464: shr r10, cl
    r10 = t45;

    // 0x180d98467: xor r10, rax
    r10 = t46;

    // 0x180d9846a: imul r10, r8
    r10 = t47;

    // 0x180d9846e: xor r10, rdx
    r10 = t48;

    // 0x180d98483: sete cl
    rcx = t49;

    // 0x180d98486: and ecx, ebx
    rcx = t50;

    // 0x180d98488: mov rax, rcx
    rax = v3698;

    // 0x180d98499: mov r9, r13
    r9 = v3065;

    // 0x180d9849c: xor r9, r8
    r9 = v3718;

    // 0x180d984a3: mov rcx, r9
    rcx = v3729;

    // 0x180d984aa: mov rdx, r9
    rdx = v3729;

    // 0x180d984be: mov r11, r13
    r11 = v3065;

    // 0x180d984c1: xor r11, r10
    r11 = v3758;

    // 0x180d984c8: mov rcx, r11
    rcx = v3769;

    // 0x180d984cf: mov rbx, r11
    rbx = v3769;

    // 0x180d98501: mov r10, r13
    r10 = v3065;

    // 0x180d98504: xor r10, r9
    r10 = v3836;

    // 0x180d9850b: mov rcx, r10
    rcx = v3847;

    // 0x180d98512: mov r11, r10
    r11 = v3847;

    // 0x180d98533: imul r14, rax
    r14 = t51;

    // 0x180d98537: mov r15, qword ptr [rbp - 0x38]
    r15 = v2820;

    // 0x180d9854e: sub r11, r14
    r11 = t52;

    // 0x180d98551: imul r11, rax
    r11 = v3931;

    // 0x180d98565: mov r9, r13
    r9 = v3065;

    // 0x180d98568: xor r9, r8
    r9 = v3952;

    // 0x180d9856f: mov rcx, r9
    rcx = v3963;

    // 0x180d98576: mov r10, r9
    r10 = v3963;

    // 0x180d985a1: mov rsi, r8
    rsi = v4034;

    // 0x180d985ae: mov r9, r13
    r9 = v3065;

    // 0x180d985b1: xor r9, r8
    r9 = v4038;

    // 0x180d985b8: mov rcx, r9
    rcx = v4049;

    // 0x180d985bf: mov rax, r9
    rax = v4049;

    // 0x180d985c6: shr rax, cl
    rax = v4064;

    // 0x180d985e4: add r11, r14
    r11 = t53;

    // 0x180d985e7: sub rax, r11
    rax = t54;

    // 0x180d985f4: add rcx, rax
    rcx = t55;

    // 0x180d985fb: add rcx, r11
    rcx = v4127;

    // 0x180d985fe: mov r9, rcx
    r9 = v4157;

    // 0x180d9860b: mov r8, r13
    r8 = v3065;

    // 0x180d9860e: xor r8, rdi
    r8 = v4167;

    // 0x180d98615: mov rcx, r8
    rcx = v4178;

    // 0x180d9861c: mov rdx, r8
    rdx = v4178;

    // 0x180d98630: mov r11, r13
    r11 = v3065;

    // 0x180d98633: xor r11, r10
    r11 = v4207;

    // 0x180d9863a: mov rcx, r11
    rcx = v4218;

    // 0x180d98641: mov rax, r11
    rax = v4218;

    // 0x180d98673: mov r8, r13
    r8 = v3065;

    // 0x180d98676: mov rbx, r13
    rbx = v3065;

    // 0x180d98679: xor r8, rdx
    r8 = v4285;

    // 0x180d98680: mov rcx, r8
    rcx = v4298;

    // 0x180d98687: mov r10, r8
    r10 = v4298;

    // 0x180d986ab: mov rsi, qword ptr [rbp - 8]
    rsi = v2995;

    // 0x180d986bc: mov r13, r9
    r13 = v4165;

    // 0x180d986bf: sub r11, r9
    r11 = t56;

    // 0x180d986dd: mov r8, rbx
    r8 = v4289;

    // 0x180d986e0: xor r8, rdi
    r8 = v4403;

    // 0x180d986e7: mov rcx, r8
    rcx = v4414;

    // 0x180d986ee: mov r10, r8
    r10 = v4414;

    // 0x180d98718: mov r10, rsi
    r10 = v4485;

    // 0x180d98725: mov rdi, rbx
    rdi = v4289;

    // 0x180d98728: xor rdi, rsi
    rdi = v4489;

    // 0x180d9872f: mov rcx, rdi
    rcx = v4500;

    // 0x180d98736: mov r8, rdi
    r8 = v4500;

    // 0x180d9875b: mov rax, r8
    rax = v4560;

    // 0x180d9875e: sub rax, r9
    rax = t57;

    // 0x180d98761: sub rax, r11
    rax = v4580;

    // 0x180d9876e: add r9, rax
    r9 = t58;

    // 0x180d98793: mov rsi, rbx
    rsi = v4289;

    // 0x180d98796: mov rdi, rbx
    rdi = v4289;

    // 0x180d98799: xor rsi, rax
    rsi = v4629;

    // 0x180d987a0: mov rcx, rsi
    rcx = v4642;

    // 0x180d987a7: mov rdx, rsi
    rdx = v4642;

    // 0x180d987c2: mov r10, rbx
    r10 = v4289;

    // 0x180d987c5: xor r10, rsi
    r10 = v4682;

    // 0x180d987cc: mov rcx, r10
    rcx = v4693;

    // 0x180d987d3: mov rax, r10
    rax = v4693;

    // 0x180d987fe: mov rsi, rbx
    rsi = v4289;

    // 0x180d98801: xor rsi, rdx
    rsi = v4749;

    // 0x180d98808: mov rcx, rsi
    rcx = v4760;

    // 0x180d9880f: mov rbx, rsi
    rbx = v4760;

    // 0x180d98841: add rdx, r13
    rdx = v4367;

    // 0x180d9884e: sub rsi, rdx
    rsi = t59;

    // 0x180d98865: mov r14, rdi
    r14 = v4633;

    // 0x180d9886c: xor r14, r10
    r14 = v4871;

    // 0x180d98873: mov rcx, r14
    rcx = v4893;

    // 0x180d9887e: mov r12, r14
    r12 = v4893;

    // 0x180d988a9: mov r12, r10
    r12 = v4975;

    // 0x180d988ba: xor rdi, r10
    rdi = v4981;

    // 0x180d988c1: mov rcx, rdi
    rcx = v4990;

    // 0x180d988c8: mov r14, rdi
    r14 = v4990;

    // 0x180d988e3: mov rax, r14
    rax = v5037;

    // 0x180d988e6: sub rax, r13
    rax = t60;

    // 0x180d988e9: sub rax, r11
    rax = v5057;

    // 0x180d988ec: sub rax, r9
    rax = v5065;

    // 0x180d988ef: sub rax, rsi
    rax = v5073;

    // 0x180d988fc: add rcx, rax
    rcx = t61;

    // 0x180d988ff: add rdx, qword ptr [rbp - 0x30]
    rdx = t62;

    // 0x180d98903: add rdx, rsi
    rdx = v5099;

    // 0x180d98910: add rax, rdx
    rax = t63;

    // 0x180d9891b: add rax, rcx
    rax = v5117;

    // 0x180d9894a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2982;

    // 0x180d9894e: mov rax, rdx
    rax = v5188;

    // 0x180d98951: imul rax, r11
    rax = t64;

    // 0x180d98955: add rcx, rax
    rcx = t65;

    // 0x180d98962: imul rax, rdx
    rax = t66;

    // 0x180d98969: imul r11, rdx
    r11 = t67;

    // 0x180d9896d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5196;

    // 0x180d98972: add rax, rcx
    rax = t68;

    // 0x180d98975: sub r11, rcx
    r11 = t69;

    // 0x180d98978: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4377;

    // 0x180d9897c: or rcx, qword ptr [rbp - 0x48]
    rcx = v4825;

    // 0x180d98980: or rcx, qword ptr [rbp - 0x20]
    rcx = v4080;

    // 0x180d98988: mov r14, qword ptr [rbp - 0x40]
    r14 = v4531;

    // 0x180d9898c: or r14, r12
    r14 = v5019;

    // 0x180d9898f: or r14, rcx
    r14 = v5250;

    // 0x180d98996: add r11, rax
    r11 = v5225;

    // 0x180d98999: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2805;

    // 0x180d989a0: mov eax, r15d
    rax = t70;

    // 0x180d989a3: and eax, 0x1dc2d8
    rax = t71;

    // 0x180d989a8: add eax, eax
    rax = t72;

    // 0x180d989af: lea ebx, [r15 + rcx]
    rbx = t73;

    // 0x180d989b9: and ebx, r8d
    rbx = t74;

    // 0x180d989bc: neg eax
    rax = t75;

    // 0x180d989be: lea r10d, [r15 + rax]
    r10 = t76;

    // 0x180d989c2: add r10d, 0x3dc2d8
    r10 = t77;

    // 0x180d989c9: and r10d, r8d
    r10 = t78;

    // 0x180d989cc: mov rdi, r15
    rdi = v5296;

    // 0x180d989cf: shr rdi, 0x16
    rdi = t79;

    // 0x180d989d3: mov rsi, r15
    rsi = v5296;

    // 0x180d989d6: shr rsi, 0x15
    rsi = t80;

    // 0x180d989da: and esi, 0x31f275
    rsi = t81;

    // 0x180d989e4: setb al
    rax = t82;

    // 0x180d989ed: seta r9b
    r9 = t83;

    // 0x180d989fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3035;

    // 0x180d98a02: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3155;

    // 0x180d98a0d: add edi, eax
    rdi = t84;

    // 0x180d98a15: lea ebx, [rdi + r12]
    rbx = t85;

    // 0x180d98a19: mov edx, ebx
    rdx = t85;

    // 0x180d98a1b: and edx, r8d
    rdx = t86;

    // 0x180d98a1e: sub ebx, esi
    rbx = t87;

    // 0x180d98a20: sub ebx, r9d
    rbx = t88;

    // 0x180d98a23: and r8d, ebx
    r8 = t89;

    // 0x180d98a26: shl rbx, 0x16
    rbx = t90;

    // 0x180d98a2a: or r10, rbx
    r10 = t91;

    // 0x180d98a2d: mov rbx, r15
    rbx = v5296;

    // 0x180d98a30: shr rbx, 0x2c
    rbx = t92;

    // 0x180d98a34: mov r13, r15
    r13 = v5296;

    // 0x180d98a37: shr r13, 0x2b
    r13 = t93;

    // 0x180d98a3b: and r13d, 0xc98a9
    r13 = t94;

    // 0x180d98a4a: sete cl
    rcx = t95;

    // 0x180d98a4d: and ecx, eax
    rcx = t96;

    // 0x180d98a54: setb al
    rax = t97;

    // 0x180d98a57: or eax, ecx
    rax = t98;

    // 0x180d98a5e: seta cl
    rcx = t99;

    // 0x180d98a61: add esi, r9d
    rsi = t100;

    // 0x180d98a64: neg esi
    rsi = t101;

    // 0x180d98a6e: sete dl
    rdx = t102;

    // 0x180d98a71: and edx, r9d
    rdx = t103;

    // 0x180d98a74: or edx, ecx
    rdx = t104;

    // 0x180d98a76: add edx, r13d
    rdx = t105;

    // 0x180d98a79: add eax, ebx
    rax = t106;

    // 0x180d98a7b: sub eax, edx
    rax = t107;

    // 0x180d98a87: and rdx, r10
    rdx = t108;

    // 0x180d98a8a: add eax, 0xe4c54
    rax = t109;

    // 0x180d98a8f: shl rax, 0x2c
    rax = t110;

    // 0x180d98a93: or rdx, rax
    rdx = t111;

    // 0x180d98a96: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3009;

    // 0x180d98a9a: sub rdi, rdx
    rdi = t112;

    // 0x180d98aa1: imul rdi, qword ptr [rbp - 0x58]
    rdi = t113;

    // 0x180d98aab: mov r9d, r15d
    r9 = t114;

    // 0x180d98aae: and r9d, ebx
    r9 = t115;

    // 0x180d98ab1: mov eax, r15d
    rax = t116;

    // 0x180d98ab4: and eax, 0x2fc5d5
    rax = t117;

    // 0x180d98ab9: add eax, eax
    rax = t118;

    // 0x180d98abb: lea r10d, [r15 + 0x22fc5d5]
    r10 = t119;

    // 0x180d98ac2: and r10d, ebx
    r10 = t120;

    // 0x180d98ac5: neg eax
    rax = t121;

    // 0x180d98ac7: lea esi, [r15 + rax]
    rsi = t122;

    // 0x180d98acb: add esi, 0x22fc5d5
    rsi = t123;

    // 0x180d98ad1: and esi, ebx
    rsi = t124;

    // 0x180d98ad3: mov r8, r15
    r8 = v5296;

    // 0x180d98ad6: shr r8, 0x1a
    r8 = t125;

    // 0x180d98ada: mov ecx, r8d
    rcx = t126;

    // 0x180d98add: and ecx, ebx
    rcx = t127;

    // 0x180d98adf: mov r13, r15
    r13 = v5296;

    // 0x180d98ae2: shr r13, 0x19
    r13 = t128;

    // 0x180d98ae6: and r13d, 0x126efab
    r13 = t129;

    // 0x180d98af2: seta al
    rax = t130;

    // 0x180d98af8: adc r8d, 0x29377d5
    r8 = t131;

    // 0x180d98b09: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3311;

    // 0x180d98b10: mov r12, qword ptr [rbp - 0x88]
    r12 = v3564;

    // 0x180d98b1b: mov r10d, r8d
    r10 = t131;

    // 0x180d98b1e: sub r10d, r13d
    r10 = t132;

    // 0x180d98b21: sub r10d, eax
    r10 = t133;

    // 0x180d98b24: mov r9d, r10d
    r9 = t133;

    // 0x180d98b27: shl r10, 0x1a
    r10 = t134;

    // 0x180d98b2b: or rsi, r10
    rsi = t135;

    // 0x180d98b2e: and r9d, ebx
    r9 = t136;

    // 0x180d98b31: and r8d, ebx
    r8 = t137;

    // 0x180d98b34: mov rbx, r15
    rbx = v5296;

    // 0x180d98b37: shr rbx, 0x34
    rbx = t138;

    // 0x180d98b3b: shr r15, 0x33
    r15 = t139;

    // 0x180d98b3f: and r15d, 0x57f
    r15 = t140;

    // 0x180d98b46: add r13d, eax
    r13 = t141;

    // 0x180d98b49: neg r13d
    r13 = t142;

    // 0x180d98b56: sete r10b
    r10 = t143;

    // 0x180d98b5a: and r10d, eax
    r10 = t144;

    // 0x180d98b62: seta al
    rax = t145;

    // 0x180d98b65: or eax, r10d
    rax = t146;

    // 0x180d98b68: add eax, r15d
    rax = t147;

    // 0x180d98b6e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x180d98b72: mov r8, qword ptr [rbp - 8]
    r8 = v5140;

    // 0x180d98b7d: mov r11, rcx
    r11 = v6050;

    // 0x180d98b80: adc bx, 0
    rbx = t148;

    // 0x180d98b84: sub ebx, eax
    rbx = t149;

    // 0x180d98b90: and rax, rsi
    rax = t150;

    // 0x180d98b93: add ebx, 0x2bf
    rbx = t151;

    // 0x180d98b99: shl rbx, 0x34
    rbx = t152;

    // 0x180d98b9d: or rax, rbx
    rax = t153;

    // 0x180d98ba0: sub rax, rdx
    rax = t154;

    // 0x180d98ba3: lea rcx, [rdi + rdx]
    rcx = t155;

    // 0x180d98ba7: sub rax, rdi
    rax = t156;

    // 0x180d98baa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5706;

    // 0x180d98bae: sub rdx, rdi
    rdx = t157;

    // 0x180d98bb1: mov r15, qword ptr [rbp - 0x18]
    r15 = v3911;

    // 0x180d98bb5: imul rax, r15
    rax = v6137;

    // 0x180d98bb9: add rcx, rax
    rcx = t158;

    // 0x180d98bbc: sub rdx, rax
    rdx = t159;

    // 0x180d98bc3: add rdx, rcx
    rdx = v6161;

    // 0x180d98bd4: mov r9, qword ptr [rbp - 0x38]
    r9 = v2820;

    // 0x180d98bdb: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3022;

    // 0x180d98be2: sub r8, rax
    r8 = t160;

    // 0x180d98bef: add r8, rcx
    r8 = t161;

    // 0x180d98bf2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3698;

    // 0x180d98bf6: mov rdx, rdi
    rdx = v6231;

    // 0x180d98bf9: imul rdx, r8
    rdx = t162;

    // 0x180d98bfd: mov r10, qword ptr [rbp - 0x70]
    r10 = v4633;

    // 0x180d98c04: sub rsi, rdx
    rsi = t163;

    // 0x180d98c07: sub rsi, rax
    rsi = t164;

    // 0x180d98c0a: add rsi, rcx
    rsi = t165;

    // 0x180d98c0d: imul rsi, r15
    rsi = v6259;

    // 0x180d98c11: sub r8, rsi
    r8 = t166;

    // 0x180d98c14: sub r8, rdx
    r8 = t167;

    // 0x180d98c1b: add rdx, rax
    rdx = t168;

    // 0x180d98c1e: add rdx, rsi
    rdx = t169;

    // 0x180d98c2b: add rax, rdx
    rax = t170;

    // 0x180d98c2e: add rax, r8
    rax = v6309;

    // 0x180d98c43: or rax, qword ptr [rbp - 0xe0]
    rax = v2848;

    // 0x180d98c4a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3052;

    // 0x180d98c51: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3069;

    // 0x180d98c58: sub rcx, rdx
    rcx = v6356;

    // 0x180d98c5b: mov r12, qword ptr [rbp - 0x40]
    r12 = v4531;

    // 0x180d98c5f: or rax, r12
    rax = v6368;

    // 0x180d98c62: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5250;

    // 0x180d98c66: or rax, rsi
    rax = v6377;

    // 0x180d98c69: mov r14, qword ptr [rbp - 0x60]
    r14 = v5019;

    // 0x180d98c6d: or rax, r14
    rax = v6386;

    // 0x180d98c74: add rax, rdx
    rax = v6358;

    // 0x180d98c7e: mov rax, r15
    rax = v6155;

    // 0x180d98c81: or rax, rdi
    rax = t171;

    // 0x180d98c84: mov r9, rdi
    r9 = v6231;

    // 0x180d98c87: or rax, r12
    rax = v6420;

    // 0x180d98c8a: or rax, rsi
    rax = v6429;

    // 0x180d98c8d: mov rcx, r10
    rcx = v6239;

    // 0x180d98c90: sub rcx, rdx
    rcx = v6443;

    // 0x180d98c93: or rax, r14
    rax = v6436;

    // 0x180d98c96: mov r15, r14
    r15 = v6386;

    // 0x180d98c9d: add rax, rdx
    rax = v6358;

    // 0x180d98ca7: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3583;

    // 0x180d98cae: add r8, qword ptr [rbp - 0x30]
    r8 = t172;

    // 0x180d98cbc: sub rax, r8
    rax = t173;

    // 0x180d98cce: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3347;

    // 0x180d98cd5: mov rdi, r10
    rdi = v6511;

    // 0x180d98cd8: and rdi, rsi
    rdi = t174;

    // 0x180d98cdb: lea rdx, [r10 + 0xc]
    rdx = t175;

    // 0x180d98cdf: and rsi, rdx
    rsi = t176;

    // 0x180d98ce2: mov rcx, r10
    rcx = v6511;

    // 0x180d98ce5: shr rcx, 0x23
    rcx = t177;

    // 0x180d98cec: adc ecx, 0
    rcx = t178;

    // 0x180d98cef: shl rcx, 0x23
    rcx = t179;

    // 0x180d98cf3: add rcx, rsi
    rcx = t180;

    // 0x180d98d00: and rsi, rdx
    rsi = t181;

    // 0x180d98d0d: mov rdi, r8
    rdi = v6487;

    // 0x180d98d10: sub rdx, r8
    rdx = t182;

    // 0x180d98d13: add rcx, rdx
    rcx = t183;

    // 0x180d98d16: sub rcx, rax
    rcx = v6593;

    // 0x180d98d19: mov r13, qword ptr [rbp - 0x50]
    r13 = v4377;

    // 0x180d98d21: add rdi, rax
    rdi = v6583;

    // 0x180d98d24: add rdi, rcx
    rdi = v6615;

    // 0x180d98d27: mov rbx, rdi
    rbx = v6623;

    // 0x180d98d34: sub rdi, rbx
    rdi = t184;

    // 0x180d98d3b: mov r8, r14
    r8 = v6386;

    // 0x180d98d3e: mov r14, qword ptr [rbp - 0x48]
    r14 = v4825;

    // 0x180d98d42: or r8, r14
    r8 = v6649;

    // 0x180d98d45: shr r10, 0x22
    r10 = t185;

    // 0x180d98d4d: adc r10d, 0
    r10 = t186;

    // 0x180d98d51: shl r10, 0x22
    r10 = t187;

    // 0x180d98d55: add r10, rsi
    r10 = t188;

    // 0x180d98d58: add r10, rdx
    r10 = t189;

    // 0x180d98d5b: sub r10, rax
    r10 = v6697;

    // 0x180d98d5e: sub r10, rcx
    r10 = v6705;

    // 0x180d98d61: sub r10, rdi
    r10 = v6713;

    // 0x180d98d68: add rdi, rbx
    rdi = v6631;

    // 0x180d98d75: add rax, rdi
    rax = t190;

    // 0x180d98d78: add rax, r10
    rax = v6743;

    // 0x180d98d8c: imul rax, r9
    rax = t191;

    // 0x180d98d90: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2818;

    // 0x180d98d97: add rax, rcx
    rax = t192;

    // 0x180d98d9a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4109;

    // 0x180d98dbd: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4560;

    // 0x180d98dc7: sub rbx, rsi
    rbx = v6814;

    // 0x180d98de2: sub rcx, rsi
    rcx = v6848;

    // 0x180d98de5: add rsi, rdi
    rsi = v6856;

    // 0x180d98de8: sub rcx, rdi
    rcx = v6860;

    // 0x180d98deb: sub rdx, rsi
    rdx = v6840;

    // 0x180d98df2: sub rcx, rdx
    rcx = v6876;

    // 0x180d98e02: mov rcx, r8
    rcx = v6786;

    // 0x180d98e09: add rcx, rsi
    rcx = v6916;

    // 0x180d98e0c: add rcx, rdx
    rcx = v6924;

    // 0x180d98e0f: mov rdx, rcx
    rdx = v6932;

    // 0x180d98e23: add rcx, rdi
    rcx = v6944;

    // 0x180d98e37: imul rcx, r9
    rcx = t193;

    // 0x180d98e45: add rdx, rcx
    rdx = t194;

    // 0x180d98e48: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6983;

    // 0x180d98e4d: sub rcx, rdx
    rcx = t195;

    // 0x180d98e5a: add rsi, rcx
    rsi = t196;

    // 0x180d98e62: sub rcx, rsi
    rcx = v6995;

    // 0x180d98e6f: add rdi, rcx
    rdi = t197;

    // 0x180d98e76: sub rcx, rdi
    rcx = v7017;

    // 0x180d98e83: add r8, rcx
    r8 = t198;

    // 0x180d98e8a: sub rcx, r8
    rcx = v7039;

    // 0x180d98e97: add r9, rcx
    r9 = t199;

    // 0x180d98e9e: sub rcx, r9
    rcx = v7061;

    // 0x180d98eab: add r10, rcx
    r10 = t200;

    // 0x180d98eb2: add rax, rdx
    rax = t201;

    // 0x180d98eb5: add rax, rsi
    rax = v7105;

    // 0x180d98eb8: add rax, rdi
    rax = v7113;

    // 0x180d98ebb: add rax, r8
    rax = v7121;

    // 0x180d98ebe: add rax, r9
    rax = v7129;

    // 0x180d98ec1: add rax, r10
    rax = v7137;

    // 0x180d98ece: add rcx, rax
    rcx = t202;

    // 0x180d98ed1: add rcx, qword ptr [rbp - 8]
    rcx = t203;

    // 0x180d98ed5: mov r12, r11
    r12 = v6076;

    // 0x180d98edf: pop rbp
    rbp = v2057;

    // 0x1803db0a0: mov rsp, r12
    rsp = v7171;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5288;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6181;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6317;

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
    r9 = v6399;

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
    rax = v6466;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb4dc: mov rbx, r9
    rbx = v7227;

    // 0x1800cb4df: mov rsi, r8
    rsi = v7205;

    // 0x1800cb4e2: mov edi, edx
    rdi = t204;

    // 0x1800cb4e4: mov r14, rcx
    r14 = v7213;

    // 0x1800cb4f1: mov rdx, rcx
    rdx = v7213;

    // 0x1800cb4f4: imul rdx, rax
    rdx = t205;

    // 0x1800cb4f8: mov r12, rdx
    r12 = v7370;

    // 0x1800cb4fb: shr r12, 0x20
    r12 = t206;

    // 0x1800cb4ff: mov rcx, rdx
    rcx = v7370;

    // 0x1800cb502: shr rcx, 0x3c
    rcx = t207;

    // 0x1800cb506: shr r12, cl
    r12 = t208;

    // 0x1800cb509: xor r12, rdx
    r12 = t209;

    // 0x1800cb50c: imul r12, rax
    r12 = t210;

    // 0x1800cb510: xor r12, r14
    r12 = t211;

    // 0x1800cb51d: imul rax, r12
    rax = t212;

    // 0x1800cb52b: xor rcx, r14
    rcx = t213;

    // 0x1800cb52e: xor rcx, rax
    rcx = t214;

    // 0x1800cb53b: imul rax, r12
    rax = t215;

    // 0x1800cb549: xor rdx, rax
    rdx = t216;

    // 0x1800cb556: imul rax, r12
    rax = t217;

    // 0x1800cb561: sub r8, rax
    r8 = t218;

    // 0x1800cb564: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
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
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001feebf = t240;
    *(uint8_t*)0x7fff001feebe = t241;
    *(uint8_t*)0x7fff001feebd = t242;
    *(uint8_t*)0x7fff001feebc = t243;
    *(uint8_t*)0x7fff001feebb = t244;
    *(uint8_t*)0x7fff001feeba = t245;
    *(uint8_t*)0x7fff001feeb9 = t246;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t247;
    *(uint8_t*)0x7fff001feec6 = t248;
    *(uint8_t*)0x7fff001feec5 = t249;
    *(uint8_t*)0x7fff001feec4 = t250;
    *(uint8_t*)0x7fff001feec3 = t251;
    *(uint8_t*)0x7fff001feec2 = t252;
    *(uint8_t*)0x7fff001feec1 = t253;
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
    *(uint8_t*)0x7fff001feee7 = t254;
    *(uint8_t*)0x7fff001feee6 = t255;
    *(uint8_t*)0x7fff001feee5 = t256;
    *(uint8_t*)0x7fff001feee4 = t257;
    *(uint8_t*)0x7fff001feee3 = t258;
    *(uint8_t*)0x7fff001feee2 = t259;
    *(uint8_t*)0x7fff001feee1 = t260;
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
    *(uint8_t*)0x7fff001feeff = t261;
    *(uint8_t*)0x7fff001feefe = t262;
    *(uint8_t*)0x7fff001feefd = t263;
    *(uint8_t*)0x7fff001feefc = t264;
    *(uint8_t*)0x7fff001feefb = t265;
    *(uint8_t*)0x7fff001feefa = t266;
    *(uint8_t*)0x7fff001feef9 = t267;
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
    *(uint8_t*)0x7fff001fef0f = t268;
    *(uint8_t*)0x7fff001fef0e = t269;
    *(uint8_t*)0x7fff001fef0d = t270;
    *(uint8_t*)0x7fff001fef0c = t271;
    *(uint8_t*)0x7fff001fef0b = t272;
    *(uint8_t*)0x7fff001fef0a = t273;
    *(uint8_t*)0x7fff001fef09 = t274;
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
    *(uint8_t*)0x7fff001fef37 = t275;
    *(uint8_t*)0x7fff001fef36 = t276;
    *(uint8_t*)0x7fff001fef35 = t277;
    *(uint8_t*)0x7fff001fef34 = t278;
    *(uint8_t*)0x7fff001fef33 = t279;
    *(uint8_t*)0x7fff001fef32 = t280;
    *(uint8_t*)0x7fff001fef31 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef7f = t289;
    *(uint8_t*)0x7fff001fef7e = t290;
    *(uint8_t*)0x7fff001fef7d = t291;
    *(uint8_t*)0x7fff001fef7c = t292;
    *(uint8_t*)0x7fff001fef7b = t293;
    *(uint8_t*)0x7fff001fef7a = t294;
    *(uint8_t*)0x7fff001fef79 = t295;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t296;
    *(uint8_t*)0x7fff001fefbe = t297;
    *(uint8_t*)0x7fff001fefbd = t298;
    *(uint8_t*)0x7fff001fefbc = t299;
    *(uint8_t*)0x7fff001fefbb = t300;
    *(uint8_t*)0x7fff001fefba = t301;
    *(uint8_t*)0x7fff001fefb9 = t302;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cdbc5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180853c76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180853c87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d98166: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d98175: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xec;
    *(uint8_t*)0x7fff001fee06 = 0xa5;
    *(uint8_t*)0x7fff001fee05 = 0xfa;
    *(uint8_t*)0x7fff001fee04 = 0xd9;
    *(uint8_t*)0x7fff001fee03 = 0x1b;
    *(uint8_t*)0x7fff001fee02 = 0x7a;
    *(uint8_t*)0x7fff001fee01 = 0x3b;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180d9817e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x180d981ab: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x132aa237b68e111f;

    // 0x180d981b4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2848;

    // 0x180d981c7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x132aa237b68e1120;

    // 0x180d981e3: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x180d98201: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd86ea422bdd7c518;

    // 0x180d98226: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v2982;

    // 0x180d98239: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t317;
    *(uint8_t*)0x7fff001fee0e = t318;
    *(uint8_t*)0x7fff001fee0d = t319;
    *(uint8_t*)0x7fff001fee0c = t320;
    *(uint8_t*)0x7fff001fee0b = t321;
    *(uint8_t*)0x7fff001fee0a = t322;
    *(uint8_t*)0x7fff001fee09 = t323;
    *(uint64_t*)0x7fff001fee08 = v3009;

    // 0x180d98245: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t324;
    *(uint8_t*)0x7fff001fed5e = t325;
    *(uint8_t*)0x7fff001fed5d = t326;
    *(uint8_t*)0x7fff001fed5c = t327;
    *(uint8_t*)0x7fff001fed5b = t328;
    *(uint8_t*)0x7fff001fed5a = t329;
    *(uint8_t*)0x7fff001fed59 = t330;
    *(uint64_t*)0x7fff001fed58 = v3022;

    // 0x180d98254: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t331;
    *(uint8_t*)0x7fff001fed96 = t332;
    *(uint8_t*)0x7fff001fed95 = t333;
    *(uint8_t*)0x7fff001fed94 = t334;
    *(uint8_t*)0x7fff001fed93 = t335;
    *(uint8_t*)0x7fff001fed92 = t336;
    *(uint8_t*)0x7fff001fed91 = t337;
    *(uint64_t*)0x7fff001fed90 = v3035;

    // 0x180d98273: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t338;
    *(uint8_t*)0x7fff001fed4e = t339;
    *(uint8_t*)0x7fff001fed4d = t340;
    *(uint8_t*)0x7fff001fed4c = t341;
    *(uint8_t*)0x7fff001fed4b = t342;
    *(uint8_t*)0x7fff001fed4a = t343;
    *(uint8_t*)0x7fff001fed49 = t344;
    *(uint64_t*)0x7fff001fed48 = v3052;

    // 0x180d982bc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2995;

    // 0x180d982ca: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3050;

    // 0x180d982d1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x9a;
    *(uint8_t*)0x7fff001feda6 = 0x19;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0xdb;
    *(uint8_t*)0x7fff001feda3 = 0x1b;
    *(uint8_t*)0x7fff001feda2 = 0xb0;
    *(uint8_t*)0x7fff001feda1 = 0x7f;
    *(uint64_t*)0x7fff001feda0 = v3155;

    // 0x180d982e2: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x98;
    *(uint8_t*)0x7fff001fedfe = 0x90;
    *(uint8_t*)0x7fff001fedfd = 0x31;
    *(uint8_t*)0x7fff001fedfc = 0xf1;
    *(uint8_t*)0x7fff001fedfb = 0xcb;
    *(uint8_t*)0x7fff001fedfa = 0x86;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x180d9834f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x9d;
    *(uint8_t*)0x7fff001fed86 = 0x19;
    *(uint8_t*)0x7fff001fed85 = 0xcb;
    *(uint8_t*)0x7fff001fed84 = 0x40;
    *(uint8_t*)0x7fff001fed83 = 0x5b;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0x5f;
    *(uint64_t*)0x7fff001fed80 = v3311;

    // 0x180d983cb: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t345;
    *(uint8_t*)0x7fff001fed6e = t346;
    *(uint8_t*)0x7fff001fed6d = t347;
    *(uint8_t*)0x7fff001fed6c = t348;
    *(uint8_t*)0x7fff001fed6b = t349;
    *(uint8_t*)0x7fff001fed6a = t350;
    *(uint8_t*)0x7fff001fed69 = t351;
    *(uint64_t*)0x7fff001fed68 = v3347;

    // 0x180d9840e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3069;

    // 0x180d9841f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t352;
    *(uint8_t*)0x7fff001fedae = t353;
    *(uint8_t*)0x7fff001fedad = t354;
    *(uint8_t*)0x7fff001fedac = t355;
    *(uint8_t*)0x7fff001fedab = t356;
    *(uint8_t*)0x7fff001fedaa = t357;
    *(uint8_t*)0x7fff001feda9 = t358;
    *(uint64_t*)0x7fff001feda8 = v3564;

    // 0x180d98429: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v3583;

    // 0x180d9847b: cmp r10, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x180d98486: and ecx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x180d9848b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t368;
    *(uint8_t*)0x7fff001fedde = t369;
    *(uint8_t*)0x7fff001feddd = t370;
    *(uint8_t*)0x7fff001feddc = t371;
    *(uint8_t*)0x7fff001feddb = t372;
    *(uint8_t*)0x7fff001fedda = t373;
    *(uint8_t*)0x7fff001fedd9 = t374;
    *(uint64_t*)0x7fff001fedd8 = v3698;

    // 0x180d98540: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3911;

    // 0x180d9859a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9bd2f58fa182c3a2;

    // 0x180d985cf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4080;

    // 0x180d985dd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb8;
    *(uint8_t*)0x7fff001fed66 = 0x9b;
    *(uint8_t*)0x7fff001fed65 = 0x62;
    *(uint8_t*)0x7fff001fed64 = 0x59;
    *(uint8_t*)0x7fff001fed63 = 0x6c;
    *(uint8_t*)0x7fff001fed62 = 0xe5;
    *(uint8_t*)0x7fff001fed61 = 0x81;
    *(uint64_t*)0x7fff001fed60 = v4109;

    // 0x180d986c5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4377;

    // 0x180d98711: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdacace22e4a25320;

    // 0x180d98746: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4531;

    // 0x180d98754: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x7c;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0xd4;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0x12;
    *(uint8_t*)0x7fff001fed99 = 0xd3;
    *(uint64_t*)0x7fff001fed98 = v4560;

    // 0x180d98782: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc3c7bc3891329dec;

    // 0x180d98839: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4825;

    // 0x180d98868: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4633;

    // 0x180d9887a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180d988a2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf35db87168460c1e;

    // 0x180d988df: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0x9b;
    *(uint8_t*)0x7fff001fedbd = 0x46;
    *(uint8_t*)0x7fff001fedbc = 0xea;
    *(uint8_t*)0x7fff001fedbb = 0xd4;
    *(uint8_t*)0x7fff001fedba = 0xed;
    *(uint8_t*)0x7fff001fedb9 = 0x8;
    *(uint64_t*)0x7fff001fedb8 = v5037;

    // 0x180d98913: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5019;

    // 0x180d9891e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t375;
    *(uint8_t*)0x7fff001fee2e = t376;
    *(uint8_t*)0x7fff001fee2d = t377;
    *(uint8_t*)0x7fff001fee2c = t378;
    *(uint8_t*)0x7fff001fee2b = t379;
    *(uint8_t*)0x7fff001fee2a = t380;
    *(uint8_t*)0x7fff001fee29 = t381;
    *(uint64_t*)0x7fff001fee28 = v5140;

    // 0x180d98984: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5250;

    // 0x180d989a0: mov eax, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x180d989a3: and eax, 0x1dc2d8
    *(bytes<0>*)<sym> = t383;

    // 0x180d989a8: add eax, eax
    *(bytes<0>*)<sym> = t384;

    // 0x180d989af: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t385;

    // 0x180d989b9: and ebx, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x180d989bc: neg eax
    *(bytes<0>*)<sym> = t387;

    // 0x180d989be: lea r10d, [r15 + rax]
    *(bytes<0>*)<sym> = t388;

    // 0x180d989c2: add r10d, 0x3dc2d8
    *(bytes<0>*)<sym> = t389;

    // 0x180d989c9: and r10d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x180d989da: and esi, 0x31f275
    *(bytes<0>*)<sym> = t391;

    // 0x180d989e2: cmp ebx, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x180d989ea: cmp r10d, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x180d98a09: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001ff02f = t394;
    *(uint8_t*)0x7fff001ff02e = t395;
    *(uint8_t*)0x7fff001ff02d = t396;
    *(uint8_t*)0x7fff001ff02c = t397;
    *(uint8_t*)0x7fff001ff02b = t398;
    *(uint8_t*)0x7fff001ff02a = t399;
    *(uint8_t*)0x7fff001ff029 = t400;
    *(uint64_t*)0x7fff001ff028 = v5424;

    // 0x180d98a0d: add edi, eax
    *(bytes<0>*)<sym> = t401;

    // 0x180d98a15: lea ebx, [rdi + r12]
    *(bytes<0>*)<sym> = t402;

    // 0x180d98a1b: and edx, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x180d98a1e: sub ebx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x180d98a20: sub ebx, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x180d98a23: and r8d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x180d98a3b: and r13d, 0xc98a9
    *(bytes<0>*)<sym> = t407;

    // 0x180d98a44: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t408;

    // 0x180d98a4d: and ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x180d98a51: cmp edx, r12d
    *(bytes<0>*)<sym> = t410;

    // 0x180d98a57: or eax, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x180d98a5b: cmp r8d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x180d98a61: add esi, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x180d98a64: neg esi
    *(bytes<0>*)<sym> = t414;

    // 0x180d98a68: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t415;

    // 0x180d98a71: and edx, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x180d98a74: or edx, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x180d98a76: add edx, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x180d98a79: add eax, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x180d98a7b: sub eax, edx
    *(bytes<0>*)<sym> = t420;

    // 0x180d98a8a: add eax, 0xe4c54
    *(bytes<0>*)<sym> = t421;

    // 0x180d98a9d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v5706;

    // 0x180d98aab: mov r9d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x180d98aae: and r9d, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x180d98ab1: mov eax, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x180d98ab4: and eax, 0x2fc5d5
    *(bytes<0>*)<sym> = t430;

    // 0x180d98ab9: add eax, eax
    *(bytes<0>*)<sym> = t431;

    // 0x180d98abb: lea r10d, [r15 + 0x22fc5d5]
    *(bytes<0>*)<sym> = t432;

    // 0x180d98ac2: and r10d, ebx
    *(bytes<0>*)<sym> = t433;

    // 0x180d98ac5: neg eax
    *(bytes<0>*)<sym> = t434;

    // 0x180d98ac7: lea esi, [r15 + rax]
    *(bytes<0>*)<sym> = t435;

    // 0x180d98acb: add esi, 0x22fc5d5
    *(bytes<0>*)<sym> = t436;

    // 0x180d98ad1: and esi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x180d98ada: mov ecx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x180d98add: and ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x180d98ae6: and r13d, 0x126efab
    *(bytes<0>*)<sym> = t440;

    // 0x180d98aef: cmp esi, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x180d98af5: cmp r10d, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x180d98af8: adc r8d, 0x29377d5
    *(bytes<0>*)<sym> = t443;

    // 0x180d98b17: mov qword ptr [r9 + r10], r12
    *(uint8_t*)0x7fff001ff027 = t444;
    *(uint8_t*)0x7fff001ff026 = t445;
    *(uint8_t*)0x7fff001ff025 = t446;
    *(uint8_t*)0x7fff001ff024 = t447;
    *(uint8_t*)0x7fff001ff023 = t448;
    *(uint8_t*)0x7fff001ff022 = t449;
    *(uint8_t*)0x7fff001ff021 = t450;
    *(uint64_t*)0x7fff001ff020 = v5877;

    // 0x180d98b1e: sub r10d, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x180d98b21: sub r10d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x180d98b2e: and r9d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x180d98b31: and r8d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x180d98b3f: and r15d, 0x57f
    *(bytes<0>*)<sym> = t455;

    // 0x180d98b46: add r13d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x180d98b49: neg r13d
    *(bytes<0>*)<sym> = t457;

    // 0x180d98b4f: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t458;

    // 0x180d98b5a: and r10d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x180d98b5f: cmp r9d, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x180d98b65: or eax, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x180d98b68: add eax, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x180d98b6b: cmp r8d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x180d98b76: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t464;
    *(uint8_t*)0x7fff001fee46 = t465;
    *(uint8_t*)0x7fff001fee45 = t466;
    *(uint8_t*)0x7fff001fee44 = t467;
    *(uint8_t*)0x7fff001fee43 = t468;
    *(uint8_t*)0x7fff001fee42 = t469;
    *(uint8_t*)0x7fff001fee41 = t470;
    *(uint64_t*)0x7fff001fee40 = v6052;

    // 0x180d98b79: mov qword ptr [rcx + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t471;
    *(uint8_t*)0x7fff001fee7e = t472;
    *(uint8_t*)0x7fff001fee7d = t473;
    *(uint8_t*)0x7fff001fee7c = t474;
    *(uint8_t*)0x7fff001fee7b = t475;
    *(uint8_t*)0x7fff001fee7a = t476;
    *(uint8_t*)0x7fff001fee79 = t477;
    *(uint64_t*)0x7fff001fee78 = v5288;

    // 0x180d98b84: sub ebx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x180d98b93: add ebx, 0x2bf
    *(bytes<0>*)<sym> = t479;

    // 0x180d98bc6: mov qword ptr [r11 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t480;
    *(uint8_t*)0x7fff001feebe = t481;
    *(uint8_t*)0x7fff001feebd = t482;
    *(uint8_t*)0x7fff001feebc = t483;
    *(uint8_t*)0x7fff001feebb = t484;
    *(uint8_t*)0x7fff001feeba = t485;
    *(uint8_t*)0x7fff001feeb9 = t486;
    *(uint64_t*)0x7fff001feeb8 = v6181;

    // 0x180d98c31: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t487;
    *(uint8_t*)0x7fff001feec6 = t488;
    *(uint8_t*)0x7fff001feec5 = t489;
    *(uint8_t*)0x7fff001feec4 = t490;
    *(uint8_t*)0x7fff001feec3 = t491;
    *(uint8_t*)0x7fff001feec2 = t492;
    *(uint8_t*)0x7fff001feec1 = t493;
    *(uint64_t*)0x7fff001feec0 = v6317;

    // 0x180d98c77: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6399;

    // 0x180d98ca0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6466;

    // 0x180d98ce9: cmp rsi, rdi
    *(bytes<0>*)<sym> = t494;

    // 0x180d98cec: adc ecx, 0
    *(bytes<0>*)<sym> = t495;

    // 0x180d98d49: cmp rsi, 0xc
    *(bytes<0>*)<sym> = t496;

    // 0x180d98d4d: adc r10d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x180d98d7b: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v6751;

    // 0x180d98e26: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6956;

    // 0x1803db0a3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x1803db0a8;

    // 0x1803db0b0: call 0x1800cb4cf
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x1803db0b5;

    // 0x1800cb4cf: push r15
    *(uint8_t*)0x7fff001feff7 = t505;
    *(uint8_t*)0x7fff001feff6 = t506;
    *(uint8_t*)0x7fff001feff5 = t507;
    *(uint8_t*)0x7fff001feff4 = t508;
    *(uint8_t*)0x7fff001feff3 = t509;
    *(uint8_t*)0x7fff001feff2 = t510;
    *(uint8_t*)0x7fff001feff1 = t511;
    *(uint64_t*)0x7fff001feff0 = v7221;

    // 0x1800cb4d1: push r14
    *(uint8_t*)0x7fff001fefef = t512;
    *(uint8_t*)0x7fff001fefee = t513;
    *(uint8_t*)0x7fff001fefed = t514;
    *(uint8_t*)0x7fff001fefec = t515;
    *(uint8_t*)0x7fff001fefeb = t516;
    *(uint8_t*)0x7fff001fefea = t517;
    *(uint8_t*)0x7fff001fefe9 = t518;
    *(uint64_t*)0x7fff001fefe8 = v7225;

    // 0x1800cb4d3: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7235;

    // 0x1800cb4d5: push rsi
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v7241;

    // 0x1800cb4d6: push rdi
    *(uint8_t*)0x7fff001fefd7 = t526;
    *(uint8_t*)0x7fff001fefd6 = t527;
    *(uint8_t*)0x7fff001fefd5 = t528;
    *(uint8_t*)0x7fff001fefd4 = t529;
    *(uint8_t*)0x7fff001fefd3 = t530;
    *(uint8_t*)0x7fff001fefd2 = t531;
    *(uint8_t*)0x7fff001fefd1 = t532;
    *(uint64_t*)0x7fff001fefd0 = v7199;

    // 0x1800cb4d7: push rbx
    *(uint8_t*)0x7fff001fefcf = t533;
    *(uint8_t*)0x7fff001fefce = t534;
    *(uint8_t*)0x7fff001fefcd = t535;
    *(uint8_t*)0x7fff001fefcc = t536;
    *(uint8_t*)0x7fff001fefcb = t537;
    *(uint8_t*)0x7fff001fefca = t538;
    *(uint8_t*)0x7fff001fefc9 = t539;
    *(uint64_t*)0x7fff001fefc8 = v7233;

    // 0x1800cb4e2: mov edi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1800cb564: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb567;

    // 0x371f807e272cf080: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t541;
    *(uint8_t*)0x738e89063da4688c = t541;

    // 0x371f807e272cf082: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t542;
    *(uint8_t*)0x738e89063da4688c = t542;

    // 0x371f807e272cf084: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t543;
    *(uint8_t*)0x738e89063da4688c = t543;

    // 0x371f807e272cf086: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t544;
    *(uint8_t*)0x738e89063da4688c = t544;

    // 0x371f807e272cf088: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t545;
    *(uint8_t*)0x738e89063da4688c = t545;

    // 0x371f807e272cf08a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t546;
    *(uint8_t*)0x738e89063da4688c = t546;

    // 0x371f807e272cf08c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t547;
    *(uint8_t*)0x738e89063da4688c = t547;

    // 0x371f807e272cf08e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t548;
    *(uint8_t*)0x738e89063da4688c = t548;

    // 0x371f807e272cf090: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t549;
    *(uint8_t*)0x738e89063da4688c = t549;

    // 0x371f807e272cf092: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t550;
    *(uint8_t*)0x738e89063da4688c = t550;

    // 0x371f807e272cf094: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t551;
    *(uint8_t*)0x738e89063da4688c = t551;

    // 0x371f807e272cf096: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t552;
    *(uint8_t*)0x738e89063da4688c = t552;

    // 0x371f807e272cf098: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t553;
    *(uint8_t*)0x738e89063da4688c = t553;

    // 0x371f807e272cf09a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t554;
    *(uint8_t*)0x738e89063da4688c = t554;

    // 0x371f807e272cf09c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t555;
    *(uint8_t*)0x738e89063da4688c = t555;

    // 0x371f807e272cf09e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t556;
    *(uint8_t*)0x738e89063da4688c = t556;

    // 0x371f807e272cf0a0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t557;
    *(uint8_t*)0x738e89063da4688c = t557;

    // 0x371f807e272cf0a2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t558;
    *(uint8_t*)0x738e89063da4688c = t558;

    // 0x371f807e272cf0a4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t559;
    *(uint8_t*)0x738e89063da4688c = t559;

    // 0x371f807e272cf0a6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t560;
    *(uint8_t*)0x738e89063da4688c = t560;

    // 0x371f807e272cf0a8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t561;
    *(uint8_t*)0x738e89063da4688c = t561;

    // 0x371f807e272cf0aa: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t562;
    *(uint8_t*)0x738e89063da4688c = t562;

    // 0x371f807e272cf0ac: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t563;
    *(uint8_t*)0x738e89063da4688c = t563;

    // 0x371f807e272cf0ae: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t564;
    *(uint8_t*)0x738e89063da4688c = t564;

    // 0x371f807e272cf0b0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t565;
    *(uint8_t*)0x738e89063da4688c = t565;

    // 0x371f807e272cf0b2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t566;
    *(uint8_t*)0x738e89063da4688c = t566;

    // 0x371f807e272cf0b4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t567;
    *(uint8_t*)0x738e89063da4688c = t567;

    // 0x371f807e272cf0b6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t568;
    *(uint8_t*)0x738e89063da4688c = t568;

    // 0x371f807e272cf0b8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t569;
    *(uint8_t*)0x738e89063da4688c = t569;

    // 0x371f807e272cf0ba: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t570;
    *(uint8_t*)0x738e89063da4688c = t570;

    // 0x371f807e272cf0bc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t571;
    *(uint8_t*)0x738e89063da4688c = t571;

    // 0x371f807e272cf0be: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t572;
    *(uint8_t*)0x738e89063da4688c = t572;

    // 0x371f807e272cf0c0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t573;
    *(uint8_t*)0x738e89063da4688c = t573;

    // 0x371f807e272cf0c2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t574;
    *(uint8_t*)0x738e89063da4688c = t574;

    // 0x371f807e272cf0c4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t575;
    *(uint8_t*)0x738e89063da4688c = t575;

    // 0x371f807e272cf0c6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t576;
    *(uint8_t*)0x738e89063da4688c = t576;

    // 0x371f807e272cf0c8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t577;
    *(uint8_t*)0x738e89063da4688c = t577;

    // 0x371f807e272cf0ca: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t578;
    *(uint8_t*)0x738e89063da4688c = t578;

    // 0x371f807e272cf0cc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t579;
    *(uint8_t*)0x738e89063da4688c = t579;

    // 0x371f807e272cf0ce: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t580;
    *(uint8_t*)0x738e89063da4688c = t580;

    // 0x371f807e272cf0d0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t581;
    *(uint8_t*)0x738e89063da4688c = t581;

    // 0x371f807e272cf0d2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t582;
    *(uint8_t*)0x738e89063da4688c = t582;

    // 0x371f807e272cf0d4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t583;
    *(uint8_t*)0x738e89063da4688c = t583;
```
