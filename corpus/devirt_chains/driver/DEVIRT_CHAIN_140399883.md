# Devirtualized pseudocode — chain driver_140399883

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399883` |
| seed | `0xf0606a0eb398b93c` |
| insns_emulated | `3208` |
| expected_insns | `793` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001662` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 764 |
| raw mem_writes | 5663 |
| stmts after lifting | 1803 |
| constant-only writes before fold | 860 |
| constant-only writes after fold  | 860 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 410 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001664
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3315)
    t2 = (v3345 >> 0x18)
    t3 = zext<?>(v3381)
    t4 = zext<?>(v3389)
    t5 = (v3397 >> 0x19)
    t6 = zext<?>(v3424)
    t7 = concat(0x0, (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3467)
    t9 = zext<?>(v3480)
   t10 = zext<?>(v3504)
   t11 = (v3496 << 0x19)
   t12 = (v3390 | v3512)
   t13 = (v3313 >> 0x31)
   t14 = (v3549 >> 0x32)
   t15 = concat(0x0, (((~(v3588) & ~(v3592)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3596)
   t17 = concat(0x0, ((v3617 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3621)
   t19 = zext<?>(v3629)
   t20 = zext<?>(v3708)
   t21 = zext<?>(v3741)
   t22 = (v3750 << 0x32)
   t23 = (v3765 & v3519)
   t24 = (v3767 | v3758)
   t25 = (v3801 - v3774)
   t26 = (v3817 + v3809)
   t27 = (v3864 & v3838)
   t28 = (v3851 >> 0x1f)
   t29 = (v3873 & v3838)
   t30 = (v4095 >> 0x3e)
   t31 = (v4275 - v4293)
   t32 = (v4314 - v4316)
   t33 = (v4293 + v4316)
   t34 = (v4340 ^ v4338)
   t35 = (v4342 * v4338)
   t36 = (v4353 >> 0x3c)
   t37 = (v4362 >> 0x20)
   t38 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t39 = (v4378 + v4326)
   t40 = (v4371 ^ v4349)
   t41 = (v4390 * v4338)
   t42 = (v4403 ^ v4401)
   t43 = (v4405 * v4401)
   t44 = (v4416 >> 0x3c)
   t45 = (v4425 >> 0x20)
   t46 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t47 = (v4434 ^ v4412)
   t48 = (v4441 * v4401)
   t49 = (v4397 ^ v4448)
   t50 = (v4461 ^ v4459)
   t51 = (v4463 * v4459)
   t52 = (v4474 >> 0x3c)
   t53 = (v4483 >> 0x20)
   t54 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t55 = (v4499 + v4452)
   t56 = (v4492 ^ v4470)
   t57 = (v4509 * v4459)
   t58 = (v4516 ^ v4448)
   t59 = (v4529 ^ v4527)
   t60 = (v4531 * v4527)
   t61 = (v4542 >> 0x3c)
   t62 = (v4551 >> 0x20)
   t63 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t64 = (v4567 ^ v4520)
   t65 = (v4560 ^ v4538)
   t66 = (v4576 * v4527)
   t67 = (v4583 ^ v4448)
   t68 = (v4594 ^ v4587)
   t69 = (v4646 + v4627)
   t70 = (v4596 | v4569)
   t71 = concat(0x0, ((v4679 == 1) ? 0x1 : 0x0))
   t72 = (v4336 ^ v4683)
   t73 = (v4685 * v4683)
   t74 = (v4696 >> 0x3c)
   t75 = (v4705 >> 0x20)
   t76 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t77 = (v4714 ^ v4692)
   t78 = (v4721 * v4683)
   t79 = (v4728 ^ v4448)
   t80 = concat(0x0, ((v4754 == 1) ? 0x1 : 0x0))
   t81 = (v4764 ^ v4762)
   t82 = (v4768 * v4762)
   t83 = (v4779 >> 0x3c)
   t84 = (v4788 >> 0x20)
   t85 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t86 = zext<?>(v4851)
   t87 = (v4797 ^ v4775)
   t88 = (v4870 * v4762)
   t89 = (v4883 ^ v4881)
   t90 = (v4885 * v4881)
   t91 = (v4896 >> 0x3c)
   t92 = (v4905 >> 0x20)
   t93 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t94 = (v4914 ^ v4892)
   t95 = (v4921 * v4881)
   t96 = (v4877 ^ v4928)
   t97 = (v4941 ^ v4939)
   t98 = (v4945 * v4939)
   t99 = (v4956 >> 0x3c)
  t100 = (v4965 >> 0x20)
  t101 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t102 = (v4981 ^ v4932)
  t103 = (v4974 ^ v4952)
  t104 = (v4990 * v4939)
  t105 = (v4997 ^ v4928)
  t106 = (v5008 ^ v5001)
  t107 = (v5010 | v4983)
  t108 = (v5026 ^ v5024)
  t109 = (v5039 * v5024)
  t110 = (v5050 >> 0x3c)
  t111 = (v5059 >> 0x20)
  t112 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
  t113 = (v5068 ^ v5046)
  t114 = (v5075 * v5024)
  t115 = (v5082 ^ v4928)
  t116 = (v5093 ^ v5086)
  t117 = (v4501 * v4852)
  t118 = (v5130 - v5102)
  t119 = (v5095 | v5017)
  t120 = concat(0x0, ((v5149 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5155)
  t122 = (v5178 ^ v5176)
  t123 = (v5180 * v5176)
  t124 = (v5191 >> 0x3c)
  t125 = (v5200 >> 0x20)
  t126 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
  t127 = (v5209 ^ v5187)
  t128 = (v5216 * v5176)
  t129 = (v5223 ^ v4928)
  t130 = (v5140 + v5102)
  t131 = (v5253 - v5245)
  t132 = (v5263 + v5255)
  t133 = (v5265 * v5163)
  t134 = (v5279 ^ v5277)
  t135 = (v5281 * v5277)
  t136 = (v5292 >> 0x3c)
  t137 = (v5301 >> 0x20)
  t138 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
  t139 = (v5273 + v5245)
  t140 = (v5310 ^ v5288)
  t141 = (v5325 * v5277)
  t142 = (v5338 ^ v5336)
  t143 = (v5340 * v5336)
  t144 = (v5351 >> 0x3c)
  t145 = (v5360 >> 0x20)
  t146 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t147 = (v5369 ^ v5347)
  t148 = (v5376 * v5336)
  t149 = (v5383 ^ v5332)
  t150 = (v5394 ^ v5387)
  t151 = (v5405 ^ v5403)
  t152 = (v5407 * v5403)
  t153 = (v5418 >> 0x3c)
  t154 = (v5427 >> 0x20)
  t155 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t156 = (v5436 ^ v5414)
  t157 = (v5443 * v5403)
  t158 = (v5450 ^ v5332)
  t159 = (v5463 ^ v5461)
  t160 = (v5476 * v5461)
  t161 = (v5487 >> 0x3c)
  t162 = (v5496 >> 0x20)
  t163 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
  t164 = (v5512 ^ v5454)
  t165 = (v5514 | v5396)
  t166 = (v5505 ^ v5483)
  t167 = (v5528 * v5461)
  t168 = (v5535 ^ v5332)
  t169 = (v5546 ^ v5539)
  t170 = (v5566 - v5317)
  t171 = (v5548 | v5521)
  t172 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
  t173 = (v5611 ^ v5609)
  t174 = (v5613 * v5609)
  t175 = (v5624 >> 0x3c)
  t176 = (v5633 >> 0x20)
  t177 = (v5635 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
  t178 = zext<?>(v5649)
  t179 = (v5642 ^ v5620)
  t180 = (v5657 * v5609)
  t181 = (v5664 ^ v5332)
  t182 = (v5668 - v5317)
  t183 = (v5675 - v5589)
  t184 = (v5691 + v5683)
  t185 = (v5703 ^ v5701)
  t186 = (v5705 * v5701)
  t187 = (v5716 >> 0x3c)
  t188 = (v5725 >> 0x20)
  t189 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t190 = (v5743 ^ v5741)
  t191 = (v5745 * v5741)
  t192 = (v5756 >> 0x3c)
  t193 = (v5765 >> 0x20)
  t194 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
  t195 = (v5734 ^ v5712)
  t196 = (v5781 * v5701)
  t197 = (v5774 ^ v5752)
  t198 = (v5792 * v5741)
  t199 = (v5788 ^ v5799)
  t200 = (v5810 ^ v5803)
  t201 = (v5821 ^ v5819)
  t202 = (v5823 * v5819)
  t203 = (v5834 >> 0x3c)
  t204 = (v5843 >> 0x20)
  t205 = (v5845 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
  t206 = (v5852 ^ v5830)
  t207 = (v5859 * v5819)
  t208 = (v5866 ^ v5799)
  t209 = (v5877 ^ v5870)
  t210 = (v5693 * v5650)
  t211 = (v5589 + v5886)
  t212 = (v5901 + v5317)
  t213 = (v5911 - v5903)
  t214 = (v5879 | v5812)
  t215 = concat(extract<63:8>(v5812), ((v5943 == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v5812), (((v5943 == 1) ? 0x1 : 0x0) & 0x1))
  t217 = (v5956 ^ v5954)
  t218 = (v5958 * v5954)
  t219 = (v5969 >> 0x3c)
  t220 = (v5978 >> 0x20)
  t221 = (v5980 >> (zext<64>(extract<7:0>(v5971)) & 0x3f))
  t222 = (v5987 ^ v5965)
  t223 = (v5994 * v5954)
  t224 = (v6001 ^ v5799)
  t225 = concat(0x0, ((v6027 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6032)
  t227 = zext<?>(v6035)
  t228 = (v6043 + v4834)
  t229 = (v4834 ^ v6081)
  t230 = (v6083 * v6081)
  t231 = (v6094 >> 0x3c)
  t232 = (v6103 >> 0x20)
  t233 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
  t234 = (v6112 ^ v6090)
  t235 = (v6119 * v6081)
  t236 = (v6126 ^ v5799)
  t237 = (v6171 + v6130)
  t238 = (v6130 - v5317)
  t239 = (v6187 - v5589)
  t240 = (v6195 - v5886)
  t241 = (v6203 - v5934)
  t242 = (v6219 + v6211)
  t243 = (v5903 + v6157)
  t244 = (v6229 + v5934)
  t245 = (v6245 + v6237)
  t246 = (v6221 * v6036)
  t247 = (v6247 + v6255)
  t248 = (v6273 | v6275)
  t249 = (v6277 | v5650)
  t250 = (v5650 | v6275)
  t251 = (v6298 | v5156)
  t252 = (v6309 * v6300)
  t253 = (v6334 + v6317)
  t254 = (v6336 * v6291)
  t255 = (v6317 - v6344)
  t256 = (v6356 + v6348)
  t257 = (v6348 - v6368)
  t258 = (v6380 + v6372)
  t259 = (v6284 | v6321)
  t260 = -(v6399)
  t261 = (v6401 * v6390)
  t262 = (v6413 - v6409)
  t263 = (v6269 - v6399)
  t264 = (v6427 - v6409)
  t265 = (v6435 - v6423)
  t266 = (v6445 * v6036)
  t267 = (v6179 * v6036)
  t268 = (v6382 * v6036)
  t269 = (v6036 | v6366)
  t270 = (v4943 + v6043)
  t271 = (v6482 * v6390)
  t272 = (v6488 - v6484)
  t273 = (v6490 * v6465)
  t274 = (v6484 + v6474)
  t275 = (v6502 + v6498)
  t276 = (v6465 | v6390)
  t277 = (v6549 - v6551)
  t278 = (v6553 * v6542)
  t279 = (v6561 + v6551)
  t280 = (v6443 + v6399)
  t281 = (v6584 + v6423)
  t282 = (v6453 + v6592)
  t283 = (v6542 * v4648)
  t284 = (v6619 + v6474)
  t285 = (v6644 + v6457)
  t286 = (v6673 + v5227)
  t287 = (v6675 * v5156)
  t288 = (v6701 + v6683)
  t289 = (v6728 * v6300)
  t290 = (v6730 + v6687)
  t291 = (v6734 + v6344)
  t292 = (v6742 + v6368)
  t293 = (v6750 + v6461)
  t294 = (v6766 + v6758)
  t295 = (v6768 + v6259)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<31:0>(v3313)
  t381 = (v3315 & 0x1ffffff)
  t382 = extract<31:0>(v3399)
  t383 = -(v3381)
  t384 = (v3424 + extract<31:0>(v3448))
  t385 = (v3467 & 0x1ffffff)
  t386 = (0x1ffffff & v3467)
  t387 = -(v3480)
  t388 = (extract<31:0>(v3399) + extract<31:0>(v3448))
  t389 = (v3596 & 0x1ffffff)
  t390 = (extract<31:0>(v3619) & extract<31:0>(v3448))
  t391 = (v3621 | extract<31:0>(v3594))
  t392 = extract<31:0>(v3572)
  t393 = (v3708 + v3629)
  t394 = extract<63:56>(v3774)
  t395 = extract<55:48>(v3774)
  t396 = extract<47:40>(v3774)
  t397 = extract<39:32>(v3774)
  t398 = extract<31:24>(v3774)
  t399 = extract<23:16>(v3774)
  t400 = extract<15:8>(v3774)
  t401 = extract<63:56>(v3819)
  t402 = extract<55:48>(v3819)
  t403 = extract<47:40>(v3819)
  t404 = extract<39:32>(v3819)
  t405 = extract<31:24>(v3819)
  t406 = extract<23:16>(v3819)
  t407 = extract<15:8>(v3819)
  t408 = extract<63:56>(v3851)
  t409 = extract<55:48>(v3851)
  t410 = extract<47:40>(v3851)
  t411 = extract<39:32>(v3851)
  t412 = extract<31:24>(v3851)
  t413 = extract<23:16>(v3851)
  t414 = extract<15:8>(v3851)
  t415 = extract<63:56>(v4021)
  t416 = extract<55:48>(v4021)
  t417 = extract<47:40>(v4021)
  t418 = extract<39:32>(v4021)
  t419 = extract<31:24>(v4021)
  t420 = extract<23:16>(v4021)
  t421 = extract<15:8>(v4021)
  t422 = extract<63:56>(v4295)
  t423 = extract<55:48>(v4295)
  t424 = extract<47:40>(v4295)
  t425 = extract<39:32>(v4295)
  t426 = extract<31:24>(v4295)
  t427 = extract<23:16>(v4295)
  t428 = extract<15:8>(v4295)
  t429 = extract<63:56>(v4648)
  t430 = extract<55:48>(v4648)
  t431 = extract<47:40>(v4648)
  t432 = extract<39:32>(v4648)
  t433 = extract<31:24>(v4648)
  t434 = extract<23:16>(v4648)
  t435 = extract<15:8>(v4648)
  t436 = (v4732 - v4739)
  t437 = extract<63:56>(v4821)
  t438 = extract<55:48>(v4821)
  t439 = extract<47:40>(v4821)
  t440 = extract<39:32>(v4821)
  t441 = extract<31:24>(v4821)
  t442 = extract<23:16>(v4821)
  t443 = extract<15:8>(v4821)
  t444 = extract<63:56>(v4382)
  t445 = extract<55:48>(v4382)
  t446 = extract<47:40>(v4382)
  t447 = extract<39:32>(v4382)
  t448 = extract<31:24>(v4382)
  t449 = extract<23:16>(v4382)
  t450 = extract<15:8>(v4382)
  t451 = (extract<31:0>(v4758) & extract<31:0>(v4681))
  t452 = extract<63:56>(v4852)
  t453 = extract<55:48>(v4852)
  t454 = extract<47:40>(v4852)
  t455 = extract<39:32>(v4852)
  t456 = extract<31:24>(v4851)
  t457 = extract<23:16>(v4851)
  t458 = extract<15:8>(v4851)
  t459 = extract<63:56>(v4943)
  t460 = extract<55:48>(v4943)
  t461 = extract<47:40>(v4943)
  t462 = extract<39:32>(v4943)
  t463 = extract<31:24>(v4943)
  t464 = extract<23:16>(v4943)
  t465 = extract<15:8>(v4943)
  t466 = (extract<31:0>(v5153) & 0x1)
  t467 = extract<63:56>(v5156)
  t468 = extract<55:48>(v5156)
  t469 = extract<47:40>(v5156)
  t470 = extract<39:32>(v5156)
  t471 = extract<31:24>(v5155)
  t472 = extract<23:16>(v5155)
  t473 = extract<15:8>(v5155)
  t474 = extract<63:56>(v5227)
  t475 = extract<55:48>(v5227)
  t476 = extract<47:40>(v5227)
  t477 = extract<39:32>(v5227)
  t478 = extract<31:24>(v5227)
  t479 = extract<23:16>(v5227)
  t480 = extract<15:8>(v5227)
  t481 = extract<63:56>(v4819)
  t482 = extract<55:48>(v4819)
  t483 = extract<47:40>(v4819)
  t484 = extract<39:32>(v4819)
  t485 = extract<31:24>(v4819)
  t486 = extract<23:16>(v4819)
  t487 = extract<15:8>(v4819)
  t488 = (extract<31:0>(v5607) & 0x1)
  t489 = (v6005 - v6012)
  t490 = (((v5943 == 1) ? 0x1 : 0x0) & 0x1)
  t491 = zext<?>(v6031)
  t492 = (extract<31:0>(v6029) & v6032)
  t493 = extract<63:56>((v4943 + v6043))
  t494 = extract<55:48>((v4943 + v6043))
  t495 = extract<47:40>((v4943 + v6043))
  t496 = extract<39:32>((v4943 + v6043))
  t497 = extract<31:24>((v4943 + v6043))
  t498 = extract<23:16>((v4943 + v6043))
  t499 = extract<15:8>((v4943 + v6043))
  t500 = extract<63:56>(v6062)
  t501 = extract<55:48>(v6062)
  t502 = extract<47:40>(v6062)
  t503 = extract<39:32>(v6062)
  t504 = extract<31:24>(v6062)
  t505 = extract<23:16>(v6062)
  t506 = extract<15:8>(v6062)
  t507 = extract<63:56>(v6300)
  t508 = extract<55:48>(v6300)
  t509 = extract<47:40>(v6300)
  t510 = extract<39:32>(v6300)
  t511 = extract<31:24>(v6300)
  t512 = extract<23:16>(v6300)
  t513 = extract<15:8>(v6300)
  t514 = extract<63:56>(v6259)
  t515 = extract<55:48>(v6259)
  t516 = extract<47:40>(v6259)
  t517 = extract<39:32>(v6259)
  t518 = extract<31:24>(v6259)
  t519 = extract<23:16>(v6259)
  t520 = extract<15:8>(v6259)
  t521 = extract<63:56>(v6510)
  t522 = extract<55:48>(v6510)
  t523 = extract<47:40>(v6510)
  t524 = extract<39:32>(v6510)
  t525 = extract<31:24>(v6510)
  t526 = extract<23:16>(v6510)
  t527 = extract<15:8>(v6510)
  t528 = extract<63:56>(v6565)
  t529 = extract<55:48>(v6565)
  t530 = extract<47:40>(v6565)
  t531 = extract<39:32>(v6565)
  t532 = extract<31:24>(v6565)
  t533 = extract<23:16>(v6565)
  t534 = extract<15:8>(v6565)
  t535 = extract<63:56>(v6600)
  t536 = extract<55:48>(v6600)
  t537 = extract<47:40>(v6600)
  t538 = extract<39:32>(v6600)
  t539 = extract<31:24>(v6600)
  t540 = extract<23:16>(v6600)
  t541 = extract<15:8>(v6600)
  t542 = extract<63:56>(v6623)
  t543 = extract<55:48>(v6623)
  t544 = extract<47:40>(v6623)
  t545 = extract<39:32>(v6623)
  t546 = extract<31:24>(v6623)
  t547 = extract<23:16>(v6623)
  t548 = extract<15:8>(v6623)
  t549 = extract<63:56>(v6652)
  t550 = extract<55:48>(v6652)
  t551 = extract<47:40>(v6652)
  t552 = extract<39:32>(v6652)
  t553 = extract<31:24>(v6652)
  t554 = extract<23:16>(v6652)
  t555 = extract<15:8>(v6652)
  t556 = extract<63:56>(v6709)
  t557 = extract<55:48>(v6709)
  t558 = extract<47:40>(v6709)
  t559 = extract<39:32>(v6709)
  t560 = extract<31:24>(v6709)
  t561 = extract<23:16>(v6709)
  t562 = extract<15:8>(v6709)
  t563 = (vip_ctx_200 + extract<7:0>(v6842))
  t564 = ((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t565 = (((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t566 = ((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t567 = (((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t568 = ((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t569 = (((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t570 = ((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t571 = (((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t572 = ((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t573 = (((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t574 = ((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t575 = (((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t576 = ((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t577 = (((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t578 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t579 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t580 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t581 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t582 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t583 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t584 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t585 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t586 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t587 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t588 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t589 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t590 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t591 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t592 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t593 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t594 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t595 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t596 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t597 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t598 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t599 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t600 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t601 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t602 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t603 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
  t604 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842)) + extract<7:0>(v6842))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140110a8a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401bfb3b: mov rbp, rsp
    rbp = v2770;

    // 0x1401bfb45: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1401bfb71: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1401bfb93: imul rdi, rsi
    rdi = v2855;

    // 0x1401bfb97: mov r14, rdi
    r14 = v2863;

    // 0x1401bfbad: mov r11, rdi
    r11 = v2886;

    // 0x1401bfbc2: mov r8, rax
    r8 = v2833;

    // 0x1401bfbe4: mov r8, rax
    r8 = v2833;

    // 0x1401bfc0b: add r8, rdi
    r8 = v3021;

    // 0x1401bfc14: imul r8, r11
    r8 = v3045;

    // 0x1401bfc2f: mov rbx, rsi
    rbx = v3085;

    // 0x1401bfc36: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1401bfc72: mov rax, rsi
    rax = v3100;

    // 0x1401bfc7e: mov rdi, rax
    rdi = v3182;

    // 0x1401bfc81: mov rcx, rdx
    rcx = v3183;

    // 0x1401bfc87: mov rdx, r15
    rdx = v2947;

    // 0x1401bfc92: mov rax, rsi
    rax = v3100;

    // 0x1401bfc98: mov r8, rax
    r8 = v3221;

    // 0x1401bfc9b: mov r9, rdx
    r9 = v3222;

    // 0x1401bfca6: mov rax, rsi
    rax = v3234;

    // 0x1401bfcac: add r14, r11
    r14 = v3191;

    // 0x1401bfcb3: add rax, r8
    rax = v3226;

    // 0x1401bfcc2: add rax, rdi
    rax = v3187;

    // 0x1401bfcc8: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1401bfcd0: lea ecx, [rax + rdi]
    rcx = t1;

    // 0x1401bfcd9: mov r11d, ecx
    r11 = t1;

    // 0x1401bfcdc: sub ecx, esi
    rcx = t1;

    // 0x1401bfcde: mov rsi, rdi
    rsi = v3313;

    // 0x1401bfce1: shr rsi, 0x18
    rsi = t2;

    // 0x1401bfce5: mov r8, rax
    r8 = v3297;

    // 0x1401bfcfa: and r11d, ebx
    r11 = t3;

    // 0x1401bfcfd: and ecx, ebx
    rcx = t4;

    // 0x1401bfcff: mov r14, rdi
    r14 = v3313;

    // 0x1401bfd02: shr r14, 0x19
    r14 = t5;

    // 0x1401bfd06: mov rsi, rax
    rsi = v3297;

    // 0x1401bfd13: add esi, r14d
    rsi = t6;

    // 0x1401bfd1c: seta r15b
    r15 = t7;

    // 0x1401bfd2a: add esi, r15d
    rsi = t8;

    // 0x1401bfd2d: mov r10, r12
    r10 = v2673;

    // 0x1401bfd30: mov r12d, esi
    r12 = t8;

    // 0x1401bfd33: and r12d, ebx
    r12 = t9;

    // 0x1401bfd36: sub esi, r8d
    rsi = t8;

    // 0x1401bfd39: sub esi, r9d
    rsi = t8;

    // 0x1401bfd3c: and ebx, esi
    rbx = t10;

    // 0x1401bfd3e: shl rsi, 0x19
    rsi = t11;

    // 0x1401bfd42: or rcx, rsi
    rcx = t12;

    // 0x1401bfd48: mov r11, rax
    r11 = v3297;

    // 0x1401bfd52: mov rdx, rdi
    rdx = v3313;

    // 0x1401bfd55: shr rdi, 0x31
    rdi = t13;

    // 0x1401bfd5f: shr rdx, 0x32
    rdx = t14;

    // 0x1401bfd68: seta sil
    rsi = t15;

    // 0x1401bfd6c: add r14d, r15d
    r14 = t16;

    // 0x1401bfd78: sete al
    rax = t17;

    // 0x1401bfd7b: and eax, r15d
    rax = t18;

    // 0x1401bfd7e: or eax, esi
    rax = t19;

    // 0x1401bfda2: add r11d, edx
    r11 = t20;

    // 0x1401bfda9: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x1401bfdb7: add r11d, eax
    r11 = t21;

    // 0x1401bfdba: sub r11d, ebx
    r11 = t21;

    // 0x1401bfdbd: shl r11, 0x32
    r11 = t22;

    // 0x1401bfdcb: and rdi, rcx
    rdi = t23;

    // 0x1401bfdce: or rdi, r11
    rdi = t24;

    // 0x1401bfde6: sub rax, rdi
    rax = t25;

    // 0x1401bfdf3: add rcx, rax
    rcx = t26;

    // 0x1401bfdff: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3100;

    // 0x1401bfe03: mov rsi, rdx
    rsi = v3840;

    // 0x1401bfe09: mov r14, qword ptr [r10 + 0x100]
    r14 = v2055;

    // 0x1401bfe14: mov r9, r14
    r9 = v3851;

    // 0x1401bfe17: and r9, rax
    r9 = t27;

    // 0x1401bfe1a: shr r14, 0x1f
    r14 = t28;

    // 0x1401bfe1e: and r14, rax
    r14 = t29;

    // 0x1401bfe21: mov r8, rdx
    r8 = v3840;

    // 0x1401bfe24: mov r12, rdx
    r12 = v3840;

    // 0x1401bfe36: mov r15, r9
    r15 = v3866;

    // 0x1401bfe39: mov rdx, r9
    rdx = v3866;

    // 0x1401bfe44: mov rax, rsi
    rax = v3924;

    // 0x1401bfe4f: mov r13, r15
    r13 = v3937;

    // 0x1401bfe56: add r13, rdx
    r13 = v3920;

    // 0x1401bfe59: mov rdi, r13
    rdi = v3950;

    // 0x1401bfe5c: add r13, rax
    r13 = v3930;

    // 0x1401bfe6f: mov rcx, r13
    rcx = v3960;

    // 0x1401bfe72: mov r10, qword ptr [rbp - 0x28]
    r10 = v2947;

    // 0x1401bfe76: lea r9, [r10 + r13]
    r9 = v3986;

    // 0x1401bfe7d: add r13, r13
    r13 = v3990;

    // 0x1401bfe80: mov rbx, r9
    rbx = v3988;

    // 0x1401bfe83: sub r9, r13
    r9 = v3988;

    // 0x1401bfe8a: mov rax, qword ptr [rbp - 8]
    rax = v3819;

    // 0x1401bfe8e: imul rax, qword ptr [rbp - 0x30]
    rax = v4019;

    // 0x1401bfeab: mov r13, r10
    r13 = v3986;

    // 0x1401bfeb2: mov r8, r11
    r8 = v3977;

    // 0x1401bfec1: mov rax, qword ptr [rbp - 0x18]
    rax = v3851;

    // 0x1401bfec5: shr rax, 0x3e
    rax = t30;

    // 0x1401bfecd: mov rcx, rax
    rcx = v4104;

    // 0x1401bff2b: mov rax, qword ptr [rbp - 0x60]
    rax = v3774;

    // 0x1401bff2f: sub r8, rax
    r8 = t31;

    // 0x1401bff36: mov rdx, r8
    rdx = v4295;

    // 0x1401bff39: mov rcx, qword ptr [rbp - 8]
    rcx = v4021;

    // 0x1401bff3d: sub rdx, rcx
    rdx = t32;

    // 0x1401bff40: add rax, rcx
    rax = t33;

    // 0x1401bff43: mov r14, qword ptr [rbp - 0x58]
    r14 = v3476;

    // 0x1401bff47: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x1401bff58: mov r8, rdi
    r8 = v4336;

    // 0x1401bff5b: xor r8, rsi
    r8 = t34;

    // 0x1401bff5e: imul r8, rsi
    r8 = t35;

    // 0x1401bff62: mov rcx, r8
    rcx = v4349;

    // 0x1401bff65: shr rcx, 0x3c
    rcx = t36;

    // 0x1401bff69: mov r9, r8
    r9 = v4349;

    // 0x1401bff6c: shr r9, 0x20
    r9 = t37;

    // 0x1401bff70: shr r9, cl
    r9 = t38;

    // 0x1401bff73: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4318;

    // 0x1401bff78: add rdx, rax
    rdx = t39;

    // 0x1401bff7b: xor r9, r8
    r9 = t40;

    // 0x1401bff7e: imul r9, rsi
    r9 = t41;

    // 0x1401bff8c: mov rsi, rdi
    rsi = v4336;

    // 0x1401bff8f: xor rsi, rax
    rsi = t42;

    // 0x1401bff92: imul rsi, rax
    rsi = t43;

    // 0x1401bff96: mov rcx, rsi
    rcx = v4412;

    // 0x1401bff99: shr rcx, 0x3c
    rcx = t44;

    // 0x1401bff9d: mov r8, rsi
    r8 = v4412;

    // 0x1401bffa0: shr r8, 0x20
    r8 = t45;

    // 0x1401bffa4: shr r8, cl
    r8 = t46;

    // 0x1401bffa7: xor r8, rsi
    r8 = t47;

    // 0x1401bffaa: imul r8, rax
    r8 = t48;

    // 0x1401bffae: xor r9, r8
    r9 = t49;

    // 0x1401bffbb: mov r11, rdi
    r11 = v4336;

    // 0x1401bffbe: xor r11, r10
    r11 = t50;

    // 0x1401bffc1: imul r11, r10
    r11 = t51;

    // 0x1401bffc5: mov rcx, r11
    rcx = v4470;

    // 0x1401bffc8: shr rcx, 0x3c
    rcx = t52;

    // 0x1401bffcc: mov rsi, r11
    rsi = v4470;

    // 0x1401bffcf: shr rsi, 0x20
    rsi = t53;

    // 0x1401bffd3: shr rsi, cl
    rsi = t54;

    // 0x1401bffe0: add rax, r9
    rax = t55;

    // 0x1401bffe3: xor rsi, r11
    rsi = t56;

    // 0x1401bffe6: imul rsi, r10
    rsi = t57;

    // 0x1401bffea: xor rsi, r8
    rsi = t58;

    // 0x1401bfff7: mov r10, rdi
    r10 = v4336;

    // 0x1401bfffa: xor r10, r9
    r10 = t59;

    // 0x1401bfffd: imul r10, r9
    r10 = t60;

    // 0x1401c0001: mov rcx, r10
    rcx = v4538;

    // 0x1401c0004: shr rcx, 0x3c
    rcx = t61;

    // 0x1401c0008: mov r11, r10
    r11 = v4538;

    // 0x1401c000b: shr r11, 0x20
    r11 = t62;

    // 0x1401c000f: shr r11, cl
    r11 = t63;

    // 0x1401c001c: xor rcx, rsi
    rcx = t64;

    // 0x1401c001f: xor r11, r10
    r11 = t65;

    // 0x1401c0022: imul r11, r9
    r11 = t66;

    // 0x1401c0026: xor r11, r8
    r11 = t67;

    // 0x1401c0033: xor rsi, r11
    rsi = t68;

    // 0x1401c0040: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x1401c005f: mov r9, qword ptr [r14 + 0x170]
    r9 = v2049;

    // 0x1401c0066: add r9, r11
    r9 = t69;

    // 0x1401c0072: or rsi, rcx
    rsi = t70;

    // 0x1401c0075: sete bl
    rbx = t71;

    // 0x1401c0082: xor rdi, rsi
    rdi = t72;

    // 0x1401c0085: imul rdi, rsi
    rdi = t73;

    // 0x1401c0089: mov rcx, rdi
    rcx = v4692;

    // 0x1401c008c: shr rcx, 0x3c
    rcx = t74;

    // 0x1401c0090: mov r9, rdi
    r9 = v4692;

    // 0x1401c0093: shr r9, 0x20
    r9 = t75;

    // 0x1401c0097: shr r9, cl
    r9 = t76;

    // 0x1401c009a: xor r9, rdi
    r9 = t77;

    // 0x1401c009d: imul r9, rsi
    r9 = t78;

    // 0x1401c00a1: xor r9, r8
    r9 = t79;

    // 0x1401c00b3: sete sil
    rsi = t80;

    // 0x1401c00b7: mov r15, rsi
    r15 = v4756;

    // 0x1401c00ba: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x1401c00c8: mov r8, rcx
    r8 = v4760;

    // 0x1401c00cb: mov r9, rcx
    r9 = v4760;

    // 0x1401c00ce: xor r8, rsi
    r8 = t81;

    // 0x1401c00d1: imul r8, rsi
    r8 = t82;

    // 0x1401c00d5: mov rcx, r8
    rcx = v4775;

    // 0x1401c00d8: shr rcx, 0x3c
    rcx = t83;

    // 0x1401c00dc: mov rdi, r8
    rdi = v4775;

    // 0x1401c00df: shr rdi, 0x20
    rdi = t84;

    // 0x1401c00e3: shr rdi, cl
    rdi = t85;

    // 0x1401c00e6: mov rcx, r14
    rcx = v4334;

    // 0x1401c00e9: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x1401c00f0: mov r11, qword ptr [r14 + 0x30]
    r11 = v2050;

    // 0x1401c00f4: mov r14, qword ptr [r14 + 0x150]
    r14 = v2403;

    // 0x1401c0102: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x1401c0113: mov r14, qword ptr [rbp - 0x10]
    r14 = v3248;

    // 0x1401c011b: and r15d, ebx
    r15 = t86;

    // 0x1401c0122: xor rdi, r8
    rdi = t87;

    // 0x1401c0125: imul rdi, rsi
    rdi = t88;

    // 0x1401c0133: mov r8, r9
    r8 = v4766;

    // 0x1401c0136: xor r8, rsi
    r8 = t89;

    // 0x1401c0139: imul r8, rsi
    r8 = t90;

    // 0x1401c013d: mov rcx, r8
    rcx = v4892;

    // 0x1401c0140: shr rcx, 0x3c
    rcx = t91;

    // 0x1401c0144: mov rdx, r8
    rdx = v4892;

    // 0x1401c0147: shr rdx, 0x20
    rdx = t92;

    // 0x1401c014b: shr rdx, cl
    rdx = t93;

    // 0x1401c014e: xor rdx, r8
    rdx = t94;

    // 0x1401c0151: imul rdx, rsi
    rdx = t95;

    // 0x1401c0155: xor rdi, rdx
    rdi = t96;

    // 0x1401c0162: mov r8, r9
    r8 = v4766;

    // 0x1401c0165: mov rbx, r9
    rbx = v4766;

    // 0x1401c0168: xor r8, rsi
    r8 = t97;

    // 0x1401c016b: imul r8, rsi
    r8 = t98;

    // 0x1401c016f: mov rcx, r8
    rcx = v4952;

    // 0x1401c0172: shr rcx, 0x3c
    rcx = t99;

    // 0x1401c0176: mov r9, r8
    r9 = v4952;

    // 0x1401c0179: shr r9, 0x20
    r9 = t100;

    // 0x1401c017d: shr r9, cl
    r9 = t101;

    // 0x1401c018a: xor rcx, rdi
    rcx = t102;

    // 0x1401c018d: xor r9, r8
    r9 = t103;

    // 0x1401c0190: imul r9, rsi
    r9 = t104;

    // 0x1401c0194: xor r9, rdx
    r9 = t105;

    // 0x1401c01a1: xor rdi, r9
    rdi = t106;

    // 0x1401c01a4: or rdi, rcx
    rdi = t107;

    // 0x1401c01b1: mov r8, rbx
    r8 = v4943;

    // 0x1401c01b8: xor r8, rsi
    r8 = t108;

    // 0x1401c01bb: imul r8, rsi
    r8 = t109;

    // 0x1401c01bf: mov rcx, r8
    rcx = v5046;

    // 0x1401c01c2: shr rcx, 0x3c
    rcx = t110;

    // 0x1401c01c6: mov r9, r8
    r9 = v5046;

    // 0x1401c01c9: shr r9, 0x20
    r9 = t111;

    // 0x1401c01cd: shr r9, cl
    r9 = t112;

    // 0x1401c01d0: xor r9, r8
    r9 = t113;

    // 0x1401c01d3: imul r9, rsi
    r9 = t114;

    // 0x1401c01d7: xor r9, rdx
    r9 = t115;

    // 0x1401c01e4: xor rcx, r9
    rcx = t116;

    // 0x1401c01e7: imul rax, r15
    rax = t117;

    // 0x1401c01ee: mov r15, r10
    r15 = v4605;

    // 0x1401c01f1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2820;

    // 0x1401c0206: sub rsi, rax
    rsi = t118;

    // 0x1401c0209: imul rsi, r9
    rsi = v5132;

    // 0x1401c020d: or rcx, rdi
    rcx = t119;

    // 0x1401c0215: sete cl
    rcx = t120;

    // 0x1401c0218: and ecx, r8d
    rcx = t121;

    // 0x1401c021b: mov r9, rcx
    r9 = v5156;

    // 0x1401c022c: mov r8, rbx
    r8 = v4943;

    // 0x1401c022f: xor r8, rdi
    r8 = t122;

    // 0x1401c0232: imul r8, rdi
    r8 = t123;

    // 0x1401c0236: mov rcx, r8
    rcx = v5187;

    // 0x1401c0239: shr rcx, 0x3c
    rcx = t124;

    // 0x1401c023d: mov r10, r8
    r10 = v5187;

    // 0x1401c0240: shr r10, 0x20
    r10 = t125;

    // 0x1401c0244: shr r10, cl
    r10 = t126;

    // 0x1401c0247: xor r10, r8
    r10 = t127;

    // 0x1401c024a: imul r10, rdi
    r10 = t128;

    // 0x1401c024e: xor r10, rdx
    r10 = t129;

    // 0x1401c0255: add rsi, rax
    rsi = t130;

    // 0x1401c0258: mov rax, r10
    rax = v5227;

    // 0x1401c025b: sub rax, rsi
    rax = t131;

    // 0x1401c0268: add r14, rax
    r14 = t132;

    // 0x1401c026b: imul r14, r9
    r14 = t133;

    // 0x1401c0279: mov rdi, r11
    rdi = v4819;

    // 0x1401c027c: xor rdi, rdx
    rdi = t134;

    // 0x1401c027f: imul rdi, rdx
    rdi = t135;

    // 0x1401c0283: mov rcx, rdi
    rcx = v5288;

    // 0x1401c0286: shr rcx, 0x3c
    rcx = t136;

    // 0x1401c028a: mov rax, rdi
    rax = v5288;

    // 0x1401c028d: shr rax, 0x20
    rax = t137;

    // 0x1401c0291: shr rax, cl
    rax = t138;

    // 0x1401c0294: add r14, rsi
    r14 = t139;

    // 0x1401c0297: xor rax, rdi
    rax = t140;

    // 0x1401c029a: imul rax, rdx
    rax = t141;

    // 0x1401c02a8: mov rsi, r11
    rsi = v4819;

    // 0x1401c02ab: xor rsi, rdx
    rsi = t142;

    // 0x1401c02ae: imul rsi, rdx
    rsi = t143;

    // 0x1401c02b2: mov rcx, rsi
    rcx = v5347;

    // 0x1401c02b5: shr rcx, 0x3c
    rcx = t144;

    // 0x1401c02b9: mov rdi, rsi
    rdi = v5347;

    // 0x1401c02bc: shr rdi, 0x20
    rdi = t145;

    // 0x1401c02c0: shr rdi, cl
    rdi = t146;

    // 0x1401c02c3: xor rdi, rsi
    rdi = t147;

    // 0x1401c02c6: imul rdi, rdx
    rdi = t148;

    // 0x1401c02ca: xor rdi, rax
    rdi = t149;

    // 0x1401c02d7: xor rdx, rdi
    rdx = t150;

    // 0x1401c02e4: mov r9, r11
    r9 = v4819;

    // 0x1401c02e7: xor r9, rdi
    r9 = t151;

    // 0x1401c02ea: imul r9, rdi
    r9 = t152;

    // 0x1401c02ee: mov rcx, r9
    rcx = v5414;

    // 0x1401c02f1: shr rcx, 0x3c
    rcx = t153;

    // 0x1401c02f5: mov rsi, r9
    rsi = v5414;

    // 0x1401c02f8: shr rsi, 0x20
    rsi = t154;

    // 0x1401c02fc: shr rsi, cl
    rsi = t155;

    // 0x1401c02ff: xor rsi, r9
    rsi = t156;

    // 0x1401c0302: imul rsi, rdi
    rsi = t157;

    // 0x1401c0306: xor rsi, rax
    rsi = t158;

    // 0x1401c0313: mov r9, r11
    r9 = v4819;

    // 0x1401c031a: xor r9, rdi
    r9 = t159;

    // 0x1401c031d: imul r9, rdi
    r9 = t160;

    // 0x1401c0321: mov rcx, r9
    rcx = v5483;

    // 0x1401c0324: shr rcx, 0x3c
    rcx = t161;

    // 0x1401c0328: mov r10, r9
    r10 = v5483;

    // 0x1401c032b: shr r10, 0x20
    r10 = t162;

    // 0x1401c032f: shr r10, cl
    r10 = t163;

    // 0x1401c033c: xor rcx, rsi
    rcx = t164;

    // 0x1401c033f: or rcx, rdx
    rcx = t165;

    // 0x1401c0342: xor r10, r9
    r10 = t166;

    // 0x1401c0345: imul r10, rdi
    r10 = t167;

    // 0x1401c0349: xor r10, rax
    r10 = t168;

    // 0x1401c0356: xor rdx, r10
    rdx = t169;

    // 0x1401c0359: mov r8, qword ptr [rbp - 0x30]
    r8 = v2886;

    // 0x1401c036d: sub r9, r14
    r9 = t170;

    // 0x1401c0377: imul r9, rsi
    r9 = v5568;

    // 0x1401c037e: or rdx, rcx
    rdx = t171;

    // 0x1401c0381: sete r10b
    r10 = t172;

    // 0x1401c038f: mov rsi, r11
    rsi = v4819;

    // 0x1401c0392: xor rsi, rdx
    rsi = t173;

    // 0x1401c0395: imul rsi, rdx
    rsi = t174;

    // 0x1401c0399: mov rcx, rsi
    rcx = v5620;

    // 0x1401c039c: shr rcx, 0x3c
    rcx = t175;

    // 0x1401c03a0: mov rdi, rsi
    rdi = v5620;

    // 0x1401c03a3: shr rdi, 0x20
    rdi = t176;

    // 0x1401c03a7: shr rdi, cl
    rdi = t177;

    // 0x1401c03aa: and r10d, r8d
    r10 = t178;

    // 0x1401c03ad: xor rdi, rsi
    rdi = t179;

    // 0x1401c03b0: imul rdi, rdx
    rdi = t180;

    // 0x1401c03b4: xor rdi, rax
    rdi = t181;

    // 0x1401c03b7: sub rdi, r14
    rdi = t182;

    // 0x1401c03ba: sub rdi, r9
    rdi = t183;

    // 0x1401c03c7: add rbx, rdi
    rbx = t184;

    // 0x1401c03d4: mov rdi, r12
    rdi = v4834;

    // 0x1401c03d7: xor rdi, rax
    rdi = t185;

    // 0x1401c03da: imul rdi, rax
    rdi = t186;

    // 0x1401c03de: mov rcx, rdi
    rcx = v5712;

    // 0x1401c03e1: shr rcx, 0x3c
    rcx = t187;

    // 0x1401c03e5: mov rsi, rdi
    rsi = v5712;

    // 0x1401c03e8: shr rsi, 0x20
    rsi = t188;

    // 0x1401c03ec: shr rsi, cl
    rsi = t189;

    // 0x1401c03f9: mov rdx, r12
    rdx = v4834;

    // 0x1401c03fc: xor rdx, r13
    rdx = t190;

    // 0x1401c03ff: imul rdx, r13
    rdx = t191;

    // 0x1401c0403: mov rcx, rdx
    rcx = v5752;

    // 0x1401c0406: shr rcx, 0x3c
    rcx = t192;

    // 0x1401c040a: mov r8, rdx
    r8 = v5752;

    // 0x1401c040d: shr r8, 0x20
    r8 = t193;

    // 0x1401c0411: shr r8, cl
    r8 = t194;

    // 0x1401c0414: xor rsi, rdi
    rsi = t195;

    // 0x1401c0417: imul rsi, rax
    rsi = t196;

    // 0x1401c041b: xor r8, rdx
    r8 = t197;

    // 0x1401c041e: imul r8, r13
    r8 = t198;

    // 0x1401c0422: xor rsi, r8
    rsi = t199;

    // 0x1401c042f: xor rax, rsi
    rax = t200;

    // 0x1401c043c: mov rsi, r12
    rsi = v4834;

    // 0x1401c043f: xor rsi, rdx
    rsi = t201;

    // 0x1401c0442: imul rsi, rdx
    rsi = t202;

    // 0x1401c0446: mov rcx, rsi
    rcx = v5830;

    // 0x1401c0449: shr rcx, 0x3c
    rcx = t203;

    // 0x1401c044d: mov rdi, rsi
    rdi = v5830;

    // 0x1401c0450: shr rdi, 0x20
    rdi = t204;

    // 0x1401c0454: shr rdi, cl
    rdi = t205;

    // 0x1401c0457: xor rdi, rsi
    rdi = t206;

    // 0x1401c045a: imul rdi, rdx
    rdi = t207;

    // 0x1401c045e: xor rdi, r8
    rdi = t208;

    // 0x1401c046b: xor rcx, rdi
    rcx = t209;

    // 0x1401c046e: imul rbx, r10
    rbx = t210;

    // 0x1401c0472: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3085;

    // 0x1401c047b: lea r13, [r9 + rbx]
    r13 = t211;

    // 0x1401c047f: add r13, r14
    r13 = t212;

    // 0x1401c048c: sub rsi, r13
    rsi = t213;

    // 0x1401c0496: imul rsi, rdx
    rsi = v5913;

    // 0x1401c049a: or rcx, rax
    rcx = t214;

    // 0x1401c049d: sete al
    rax = t215;

    // 0x1401c04a0: and al, dil
    rax = t216;

    // 0x1401c04ad: mov r11, r12
    r11 = v4834;

    // 0x1401c04b0: xor r11, rdx
    r11 = t217;

    // 0x1401c04b3: imul r11, rdx
    r11 = t218;

    // 0x1401c04b7: mov rcx, r11
    rcx = v5965;

    // 0x1401c04ba: shr rcx, 0x3c
    rcx = t219;

    // 0x1401c04be: mov rdi, r11
    rdi = v5965;

    // 0x1401c04c1: shr rdi, 0x20
    rdi = t220;

    // 0x1401c04c5: shr rdi, cl
    rdi = t221;

    // 0x1401c04c8: xor rdi, r11
    rdi = t222;

    // 0x1401c04cb: imul rdi, rdx
    rdi = t223;

    // 0x1401c04cf: xor rdi, r8
    rdi = t224;

    // 0x1401c04e2: sete r11b
    r11 = t225;

    // 0x1401c04e6: movzx eax, al
    rax = t226;

    // 0x1401c04e9: and r11d, eax
    r11 = t227;

    // 0x1401c04ec: mov rax, qword ptr [rbp - 8]
    rax = v4627;

    // 0x1401c04f4: add rax, r12
    rax = t228;

    // 0x1401c0505: xor r12, rdi
    r12 = t229;

    // 0x1401c0508: imul r12, rdi
    r12 = t230;

    // 0x1401c050c: mov rcx, r12
    rcx = v6090;

    // 0x1401c050f: shr rcx, 0x3c
    rcx = t231;

    // 0x1401c0513: mov rax, r12
    rax = v6090;

    // 0x1401c0516: shr rax, 0x20
    rax = t232;

    // 0x1401c051a: shr rax, cl
    rax = t233;

    // 0x1401c051d: xor rax, r12
    rax = t234;

    // 0x1401c0520: imul rax, rdi
    rax = t235;

    // 0x1401c0524: xor rax, r8
    rax = t236;

    // 0x1401c0538: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4806;

    // 0x1401c053c: mov rdi, rcx
    rdi = v6157;

    // 0x1401c054f: add rdx, rax
    rdx = t237;

    // 0x1401c0552: sub rax, r14
    rax = t238;

    // 0x1401c0555: sub rax, r9
    rax = t239;

    // 0x1401c0558: sub rax, rbx
    rax = t240;

    // 0x1401c055b: sub rax, rsi
    rax = t241;

    // 0x1401c0568: add rdi, rax
    rdi = t242;

    // 0x1401c056b: add r13, rcx
    r13 = t243;

    // 0x1401c056e: add r13, rsi
    r13 = t244;

    // 0x1401c057b: add r15, r13
    r15 = t245;

    // 0x1401c057e: imul rdi, r11
    rdi = t246;

    // 0x1401c0582: add r15, rdi
    r15 = t247;

    // 0x1401c0597: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4852;

    // 0x1401c059b: mov rax, qword ptr [rbp - 0x70]
    rax = v5576;

    // 0x1401c059f: or rcx, rax
    rcx = t248;

    // 0x1401c05a2: or rcx, r10
    rcx = t249;

    // 0x1401c05a5: or r10, rax
    r10 = t250;

    // 0x1401c05a8: mov rax, qword ptr [rbp - 0x10]
    rax = v5112;

    // 0x1401c05ac: or rax, qword ptr [rbp - 0x20]
    rax = t251;

    // 0x1401c05c1: imul rdi, rax
    rdi = t252;

    // 0x1401c05c5: mov rbx, rax
    rbx = v6300;

    // 0x1401c05d6: add r9, rdi
    r9 = t253;

    // 0x1401c05d9: imul r9, r10
    r9 = t254;

    // 0x1401c05dd: sub rdi, r9
    rdi = t255;

    // 0x1401c05ea: add rsi, rdi
    rsi = t256;

    // 0x1401c05ed: mov rax, qword ptr [rbp - 0x30]
    rax = v5921;

    // 0x1401c05f1: imul rsi, rax
    rsi = v6358;

    // 0x1401c05f5: sub rdi, rsi
    rdi = t257;

    // 0x1401c0602: add r10, rdi
    r10 = t258;

    // 0x1401c0605: or rcx, rbx
    rcx = t259;

    // 0x1401c0608: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3100;

    // 0x1401c060c: mov r12, qword ptr [rbp - 0x60]
    r12 = v3774;

    // 0x1401c0610: sub rdi, r12
    rdi = t260;

    // 0x1401c0613: imul rdi, rcx
    rdi = t261;

    // 0x1401c0617: mov r14, qword ptr [rbp - 0x40]
    r14 = v4295;

    // 0x1401c061b: sub r14, rdi
    r14 = t262;

    // 0x1401c061e: imul r14, rax
    r14 = v6415;

    // 0x1401c0622: sub r8, r12
    r8 = t263;

    // 0x1401c0625: sub r8, rdi
    r8 = t264;

    // 0x1401c0628: mov rbx, rdi
    rbx = v6409;

    // 0x1401c062b: sub r8, r14
    r8 = t265;

    // 0x1401c062e: imul r8, r11
    r8 = t266;

    // 0x1401c0632: imul rdx, r11
    rdx = t267;

    // 0x1401c0636: imul r10, r11
    r10 = t268;

    // 0x1401c063a: or r11, rax
    r11 = t269;

    // 0x1401c064e: mov rax, qword ptr [rbp - 0x18]
    rax = t270;

    // 0x1401c0652: imul rax, rcx
    rax = t271;

    // 0x1401c0656: mov r13, qword ptr [rbp - 8]
    r13 = v6062;

    // 0x1401c065a: sub r13, rax
    r13 = t272;

    // 0x1401c065d: imul r13, r11
    r13 = t273;

    // 0x1401c0661: add rax, rdi
    rax = t274;

    // 0x1401c0664: add rax, r13
    rax = t275;

    // 0x1401c0667: mov r13, qword ptr [rbp - 0x58]
    r13 = v3476;

    // 0x1401c0673: or r11, rcx
    r11 = t276;

    // 0x1401c0676: mov rax, qword ptr [rbp - 0x78]
    rax = v4819;

    // 0x1401c067a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4821;

    // 0x1401c0681: sub rax, rcx
    rax = t277;

    // 0x1401c0684: imul rax, r11
    rax = t278;

    // 0x1401c0688: add rax, rcx
    rax = t279;

    // 0x1401c068f: add rbx, r12
    rbx = t280;

    // 0x1401c0692: add rbx, r14
    rbx = t281;

    // 0x1401c0695: add r8, rbx
    r8 = t282;

    // 0x1401c069f: imul r11, qword ptr [rbp - 0x98]
    r11 = t283;

    // 0x1401c06a7: add r11, rdi
    r11 = t284;

    // 0x1401c06bf: add rdi, rdx
    rdi = t285;

    // 0x1401c06c9: mov r12, r13
    r12 = v6518;

    // 0x1401c06d6: add rcx, qword ptr [rbp - 0x80]
    rcx = t286;

    // 0x1401c06da: imul rcx, qword ptr [rbp - 0x20]
    rcx = t287;

    // 0x1401c06df: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3728;

    // 0x1401c06e6: mov rax, qword ptr [rbp - 0x28]
    rax = v4806;

    // 0x1401c06fa: add rdx, rcx
    rdx = t288;

    // 0x1401c070e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t289;

    // 0x1401c0713: add rcx, rdi
    rcx = t290;

    // 0x1401c0716: add rcx, r9
    rcx = t291;

    // 0x1401c0719: add rcx, rsi
    rcx = t292;

    // 0x1401c071c: add rcx, r10
    rcx = t293;

    // 0x1401c0729: add rax, rcx
    rax = t294;

    // 0x1401c072c: add rax, r15
    rax = t295;

    // 0x1401c0736: pop rbp
    rbp = v2057;

    // 0x1403dac7f: mov rsp, r12
    rsp = v6671;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6510;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6565;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6600;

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
    rdx = v6623;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dac8f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x14039989a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140110a9b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140110aac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401bfb3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401bfb66: cmp r10, rax
    *(bytes<0>*)<sym> = 0xacdf7709c349ec3c;

    // 0x1401bfb6d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x1401bfba6: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x9cdbb30cba120640;

    // 0x1401bfbb0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2886;

    // 0x1401bfbcf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1401bfbeb: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfc24: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x21;
    *(uint8_t*)0x7fff001fede5 = 0xef;
    *(uint8_t*)0x7fff001fede4 = 0xcb;
    *(uint8_t*)0x7fff001fede3 = 0x5f;
    *(uint8_t*)0x7fff001fede2 = 0xee;
    *(uint8_t*)0x7fff001fede1 = 0x4c;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1401bfc28: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6d9df35499f3715c;

    // 0x1401bfc32: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3085;

    // 0x1401bfc6e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3100;

    // 0x1401bfc8a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2947;

    // 0x1401bfcaf: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3248;

    // 0x1401bfcd0: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t380;

    // 0x1401bfcfa: and r11d, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1401bfcfd: and ecx, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1401bfd13: add esi, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x1401bfd19: cmp r9d, r11d
    *(bytes<0>*)<sym> = t383;

    // 0x1401bfd23: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfd2a: add esi, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x1401bfd33: and r12d, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1401bfd3c: and ebx, esi
    *(bytes<0>*)<sym> = t386;

    // 0x1401bfd65: cmp r13d, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x1401bfd6c: add r14d, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x1401bfd71: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t389;

    // 0x1401bfd7b: and eax, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x1401bfd7e: or eax, esi
    *(bytes<0>*)<sym> = t391;

    // 0x1401bfd82: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfd91: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bfda2: add r11d, edx
    *(bytes<0>*)<sym> = t392;

    // 0x1401bfda5: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3476;

    // 0x1401bfdb0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3728;

    // 0x1401bfdb7: add r11d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x1401bfdd1: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t394;
    *(uint8_t*)0x7fff001fedd6 = t395;
    *(uint8_t*)0x7fff001fedd5 = t396;
    *(uint8_t*)0x7fff001fedd4 = t397;
    *(uint8_t*)0x7fff001fedd3 = t398;
    *(uint8_t*)0x7fff001fedd2 = t399;
    *(uint8_t*)0x7fff001fedd1 = t400;
    *(uint64_t*)0x7fff001fedd0 = v3774;

    // 0x1401bfdf6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t401;
    *(uint8_t*)0x7fff001fee2e = t402;
    *(uint8_t*)0x7fff001fee2d = t403;
    *(uint8_t*)0x7fff001fee2c = t404;
    *(uint8_t*)0x7fff001fee2b = t405;
    *(uint8_t*)0x7fff001fee2a = t406;
    *(uint8_t*)0x7fff001fee29 = t407;
    *(uint64_t*)0x7fff001fee28 = v3819;

    // 0x1401bfe10: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v3851;

    // 0x1401bfe93: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v4021;

    // 0x1401bfea4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4038;

    // 0x1401bfed2: cmp rdx, rdi
    *(bytes<0>*)<sym> = v3920;

    // 0x1401bfee4: cmp r11, rdi
    *(bytes<0>*)<sym> = v3977;

    // 0x1401bff00: cmp rbx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v4056;

    // 0x1401bff17: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401bff24: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4275;

    // 0x1401bff32: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v4295;

    // 0x1401c0047: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x72;
    *(uint8_t*)0x7fff001feda6 = 0xe3;
    *(uint8_t*)0x7fff001feda5 = 0x4d;
    *(uint8_t*)0x7fff001feda4 = 0x53;
    *(uint8_t*)0x7fff001feda3 = 0xa6;
    *(uint8_t*)0x7fff001feda2 = 0xc9;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v4607;

    // 0x1401c005b: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4627;

    // 0x1401c0069: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t429;
    *(uint8_t*)0x7fff001fed9e = t430;
    *(uint8_t*)0x7fff001fed9d = t431;
    *(uint8_t*)0x7fff001fed9c = t432;
    *(uint8_t*)0x7fff001fed9b = t433;
    *(uint8_t*)0x7fff001fed9a = t434;
    *(uint8_t*)0x7fff001fed99 = t435;
    *(uint64_t*)0x7fff001fed98 = v4648;

    // 0x1401c00b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x1401c00ec: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xbc;
    *(uint8_t*)0x7fff001fee0e = 0x6a;
    *(uint8_t*)0x7fff001fee0d = 0xe8;
    *(uint8_t*)0x7fff001fee0c = 0x9a;
    *(uint8_t*)0x7fff001fee0b = 0x1;
    *(uint8_t*)0x7fff001fee0a = 0x8;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4806;

    // 0x1401c00fb: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t437;
    *(uint8_t*)0x7fff001fedae = t438;
    *(uint8_t*)0x7fff001fedad = t439;
    *(uint8_t*)0x7fff001fedac = t440;
    *(uint8_t*)0x7fff001fedab = t441;
    *(uint8_t*)0x7fff001fedaa = t442;
    *(uint8_t*)0x7fff001feda9 = t443;
    *(uint64_t*)0x7fff001feda8 = v4821;

    // 0x1401c0117: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = t444;
    *(uint8_t*)0x7fff001ff00e = t445;
    *(uint8_t*)0x7fff001ff00d = t446;
    *(uint8_t*)0x7fff001ff00c = t447;
    *(uint8_t*)0x7fff001ff00b = t448;
    *(uint8_t*)0x7fff001ff00a = t449;
    *(uint8_t*)0x7fff001ff009 = t450;
    *(uint64_t*)0x7fff001ff008 = v4382;

    // 0x1401c011b: and r15d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x1401c011e: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t452;
    *(uint8_t*)0x7fff001fedce = t453;
    *(uint8_t*)0x7fff001fedcd = t454;
    *(uint8_t*)0x7fff001fedcc = t455;
    *(uint8_t*)0x7fff001fedcb = t456;
    *(uint8_t*)0x7fff001fedca = t457;
    *(uint8_t*)0x7fff001fedc9 = t458;
    *(uint64_t*)0x7fff001fedc8 = v4852;

    // 0x1401c01b4: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v4943;

    // 0x1401c01f8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5112;

    // 0x1401c0218: and ecx, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1401c021e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t467;
    *(uint8_t*)0x7fff001fee16 = t468;
    *(uint8_t*)0x7fff001fee15 = t469;
    *(uint8_t*)0x7fff001fee14 = t470;
    *(uint8_t*)0x7fff001fee13 = t471;
    *(uint8_t*)0x7fff001fee12 = t472;
    *(uint8_t*)0x7fff001fee11 = t473;
    *(uint64_t*)0x7fff001fee10 = v5156;

    // 0x1401c0251: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t474;
    *(uint8_t*)0x7fff001fedb6 = t475;
    *(uint8_t*)0x7fff001fedb5 = t476;
    *(uint8_t*)0x7fff001fedb4 = t477;
    *(uint8_t*)0x7fff001fedb3 = t478;
    *(uint8_t*)0x7fff001fedb2 = t479;
    *(uint8_t*)0x7fff001fedb1 = t480;
    *(uint64_t*)0x7fff001fedb0 = v5227;

    // 0x1401c0316: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t481;
    *(uint8_t*)0x7fff001fedbe = t482;
    *(uint8_t*)0x7fff001fedbd = t483;
    *(uint8_t*)0x7fff001fedbc = t484;
    *(uint8_t*)0x7fff001fedbb = t485;
    *(uint8_t*)0x7fff001fedba = t486;
    *(uint8_t*)0x7fff001fedb9 = t487;
    *(uint64_t*)0x7fff001fedb8 = v4819;

    // 0x1401c0373: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5576;

    // 0x1401c03aa: and r10d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x1401c0492: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5921;

    // 0x1401c04df: cmp rdi, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1401c04e6: movzx eax, al
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1401c04e9: and r11d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1401c04f0: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = t270;

    // 0x1401c04f7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t500;
    *(uint8_t*)0x7fff001fee2e = t501;
    *(uint8_t*)0x7fff001fee2d = t502;
    *(uint8_t*)0x7fff001fee2c = t503;
    *(uint8_t*)0x7fff001fee2b = t504;
    *(uint8_t*)0x7fff001fee2a = t505;
    *(uint8_t*)0x7fff001fee29 = t506;
    *(uint64_t*)0x7fff001fee28 = v6062;

    // 0x1401c0534: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd2;
    *(uint8_t*)0x7fff001fedfe = 0xbb;
    *(uint8_t*)0x7fff001fedfd = 0xf9;
    *(uint8_t*)0x7fff001fedfc = 0x98;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0x44;
    *(uint8_t*)0x7fff001fedf9 = 0x72;
    *(uint64_t*)0x7fff001fedf8 = v6139;

    // 0x1401c05c8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint64_t*)0x7fff001fee20 = v6300;

    // 0x1401c066b: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v6259;

    // 0x1401c066f: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v6510;

    // 0x1401c068b: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v6565;

    // 0x1401c0698: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
    *(uint64_t*)0x7fff001fef30 = v6600;

    // 0x1401c06aa: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v6623;

    // 0x1401c06c2: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v6652;

    // 0x1401c06fd: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v6709;

    // 0x1403dac82: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1403dac87;

    // 0x1403dac8f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1403dac93;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t563;
    *(uint8_t*)0x600000000400 = t563;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t564;
    *(uint8_t*)0x600000000400 = t564;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t565;
    *(uint8_t*)0x600000000400 = t565;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t566;
    *(uint8_t*)0x600000000400 = t566;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t567;
    *(uint8_t*)0x600000000400 = t567;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t568;
    *(uint8_t*)0x600000000400 = t568;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t569;
    *(uint8_t*)0x600000000400 = t569;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t570;
    *(uint8_t*)0x600000000400 = t570;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t571;
    *(uint8_t*)0x600000000400 = t571;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t572;
    *(uint8_t*)0x600000000400 = t572;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t573;
    *(uint8_t*)0x600000000400 = t573;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t574;
    *(uint8_t*)0x600000000400 = t574;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t575;
    *(uint8_t*)0x600000000400 = t575;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t576;
    *(uint8_t*)0x600000000400 = t576;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t577;
    *(uint8_t*)0x600000000400 = t577;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t578;
    *(uint8_t*)0x600000000400 = t578;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t579;
    *(uint8_t*)0x600000000400 = t579;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t580;
    *(uint8_t*)0x600000000400 = t580;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t581;
    *(uint8_t*)0x600000000400 = t581;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t582;
    *(uint8_t*)0x600000000400 = t582;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t583;
    *(uint8_t*)0x600000000400 = t583;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t584;
    *(uint8_t*)0x600000000400 = t584;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t585;
    *(uint8_t*)0x600000000400 = t585;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t586;
    *(uint8_t*)0x600000000400 = t586;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t587;
    *(uint8_t*)0x600000000400 = t587;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t588;
    *(uint8_t*)0x600000000400 = t588;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t589;
    *(uint8_t*)0x600000000400 = t589;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t590;
    *(uint8_t*)0x600000000400 = t590;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t591;
    *(uint8_t*)0x600000000400 = t591;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t592;
    *(uint8_t*)0x600000000400 = t592;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t593;
    *(uint8_t*)0x600000000400 = t593;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t594;
    *(uint8_t*)0x600000000400 = t594;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t595;
    *(uint8_t*)0x600000000400 = t595;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t596;
    *(uint8_t*)0x600000000400 = t596;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t597;
    *(uint8_t*)0x600000000400 = t597;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t598;
    *(uint8_t*)0x600000000400 = t598;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t599;
    *(uint8_t*)0x600000000400 = t599;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t600;
    *(uint8_t*)0x600000000400 = t600;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t601;
    *(uint8_t*)0x600000000400 = t601;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t602;
    *(uint8_t*)0x600000000400 = t602;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t603;
    *(uint8_t*)0x600000000400 = t603;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t604;
    *(uint8_t*)0x600000000400 = t604;
```
