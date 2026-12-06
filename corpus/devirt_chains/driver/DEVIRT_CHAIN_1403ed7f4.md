# Devirtualized pseudocode — chain driver_1403ed7f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ed7f4` |
| seed | `0x9a3658c719a71cac` |
| insns_emulated | `3288` |
| expected_insns | `740` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfd5f3eb66a15c16a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 733 |
| raw mem_writes | 5968 |
| stmts after lifting | 1867 |
| constant-only writes before fold | 997 |
| constant-only writes after fold  | 997 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 453 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0xc4dba0a7df61c7ac
   rcx = 0xbc6fa453bff203fc
   rdx = 0xfd5f3eb66a15ae34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xfd5f3eb66a15c16c
```

## CSE common sub-expressions

```
    t1 = (v4392 ^ v4388)
    t2 = (v4394 * v4388)
    t3 = (v4405 >> 0x3c)
    t4 = (v4414 >> 0x20)
    t5 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
    t6 = (v4423 ^ v4401)
    t7 = (v4439 ^ v4437)
    t8 = (v4441 * v4437)
    t9 = (v4452 >> 0x3c)
   t10 = (v4461 >> 0x20)
   t11 = (v4463 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
   t12 = (v4430 * v4388)
   t13 = (v4470 ^ v4448)
   t14 = (v4481 * v4437)
   t15 = (v4488 ^ v4477)
   t16 = (v4501 ^ v4499)
   t17 = (v4503 * v4499)
   t18 = (v4514 >> 0x3c)
   t19 = (v4523 >> 0x20)
   t20 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
   t21 = (v4539 ^ v4492)
   t22 = (v4532 ^ v4510)
   t23 = (v4548 * v4499)
   t24 = (v4555 ^ v4477)
   t25 = (v4566 ^ v4559)
   t26 = (v4568 | v4541)
   t27 = (v4584 ^ v4582)
   t28 = (v4586 * v4582)
   t29 = (v4597 >> 0x3c)
   t30 = (v4606 >> 0x20)
   t31 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
   t32 = (v4615 ^ v4593)
   t33 = (v4622 * v4582)
   t34 = (v4629 ^ v4477)
   t35 = (v4640 ^ v4633)
   t36 = (v4642 | v4575)
   t37 = concat(0x0, ((v4716 == 1) ? 0x1 : 0x0))
   t38 = (v4390 ^ v4724)
   t39 = (v4726 * v4724)
   t40 = (v4737 >> 0x3c)
   t41 = (v4746 >> 0x20)
   t42 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t43 = zext<?>(v4762)
   t44 = (v4755 ^ v4733)
   t45 = (v4781 * v4724)
   t46 = (v4788 ^ v4477)
   t47 = (v4792 - v4669)
   t48 = (v4799 - v4700)
   t49 = (v4817 ^ v4815)
   t50 = (v4819 * v4815)
   t51 = (v4830 >> 0x3c)
   t52 = (v4839 >> 0x20)
   t53 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
   t54 = (v4855 + v4807)
   t55 = (v4857 * v4763)
   t56 = (v4700 + v4865)
   t57 = (v4869 + v4669)
   t58 = (v4890 - v4882)
   t59 = (v4848 ^ v4826)
   t60 = (v4900 * v4815)
   t61 = (v4913 ^ v4911)
   t62 = (v4915 * v4911)
   t63 = (v4926 >> 0x3c)
   t64 = (v4935 >> 0x20)
   t65 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
   t66 = (v4944 ^ v4922)
   t67 = (v4951 * v4911)
   t68 = (v4958 ^ v4907)
   t69 = (v4971 ^ v4969)
   t70 = (v4973 * v4969)
   t71 = (v4984 >> 0x3c)
   t72 = (v4993 >> 0x20)
   t73 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t74 = (v5009 ^ v4962)
   t75 = (v5002 ^ v4980)
   t76 = (v5018 * v4969)
   t77 = (v5025 ^ v4907)
   t78 = (v5036 ^ v5029)
   t79 = (v5038 | v5011)
   t80 = (v5054 ^ v5052)
   t81 = (v5056 * v5052)
   t82 = (v5067 >> 0x3c)
   t83 = (v5076 >> 0x20)
   t84 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t85 = (v5085 ^ v5063)
   t86 = (v5092 * v5052)
   t87 = (v5099 ^ v4907)
   t88 = (v5110 ^ v5103)
   t89 = (v5112 | v5045)
   t90 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5152)
   t92 = (v5162 ^ v5160)
   t93 = (v5164 * v5160)
   t94 = (v5175 >> 0x3c)
   t95 = (v5184 >> 0x20)
   t96 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t97 = (v5193 ^ v5171)
   t98 = (v5200 * v5160)
   t99 = (v5207 ^ v4907)
  t100 = (v5211 - v4669)
  t101 = (v5218 - v4700)
  t102 = (v5226 - v4865)
  t103 = (v5234 - v5132)
  t104 = (v5250 + v5242)
  t105 = (v5270 + v4869)
  t106 = (v5278 + v5132)
  t107 = (v5252 * v5153)
  t108 = (v5286 + v5298)
  t109 = (v5300 + v5294)
  t110 = (v5153 | v5130)
  t111 = zext<?>(v5338)
  t112 = zext<?>(v5341)
  t113 = zext<?>(v5349)
  t114 = zext<?>(v5352)
  t115 = zext<?>(v5360)
  t116 = zext<?>(v5369)
  t117 = zext<?>(v5372)
  t118 = zext<?>(v5380)
  t119 = zext<?>(v5389)
  t120 = zext<?>(v5392)
  t121 = zext<?>(v5401)
  t122 = (v5409 >> 0x1b)
  t123 = zext<?>(v5418)
  t124 = zext<?>(v5421)
  t125 = (v5429 >> 0x1a)
  t126 = zext<?>(v5438)
  t127 = concat(0x0, (((~(v5455) & ~(v5459)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5471)
  t129 = zext<?>(v5482)
  t130 = zext<?>(v5491)
  t131 = (v5492 << 0x1b)
  t132 = (v5502 | v5402)
  t133 = zext<?>(v5516)
  t134 = zext<?>(v5524)
  t135 = (v5532 >> 0x36)
  t136 = (v5541 >> 0x35)
  t137 = zext<?>(v5550)
  t138 = concat(0x0, (((~(v5567) & ~(v5571)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5575)
  t140 = zext<?>(v5584)
  t141 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5609)
  t143 = zext<?>(v5617)
  t144 = zext<?>(v5625)
  t145 = concat(extract<63:16>(v5534), (extract<15:0>(v5534) + zext<?>(v5635)))
  t146 = zext<?>(v5666)
  t147 = (v5675 & v5509)
  t148 = zext<?>(v5684)
  t149 = (v5685 << 0x36)
  t150 = (v5677 - v5700)
  t151 = (v5702 + v5693)
  t152 = (v5710 * v5329)
  t153 = (v5718 + v5700)
  t154 = (v5832 * v5834)
  t155 = (v5846 * v5842)
  t156 = (v5848 + v5836)
  t157 = (v5860 | v4763)
  t158 = (v5880 * v5834)
  t159 = (v5886 * v5842)
  t160 = (v5888 + v5882)
  t161 = (v5900 | v5862)
  t162 = (v5892 * v5902)
  t163 = (v5909 + v5852)
  t164 = concat(extract<63:8>(v5862), 0x0)
  t165 = concat(0xcef1fd5ee8b40a, ((v4716 == 0) ? 0x1 : 0x0))
  t166 = concat(0xcef1fd5ee8b40a, (((v4716 == 0) ? 0x1 : 0x0) & 0x6))
  t167 = (v5963 - v5965)
  t168 = zext<?>(v5976)
  t169 = (v5977 | v5329)
  t170 = (v5979 * v5967)
  t171 = (v5986 + v5965)
  t172 = (v6023 * v5902)
  t173 = (v5902 | v5825)
  t174 = (v6033 * v6045)
  t175 = (v6041 + v6081)
  t176 = zext<?>(v6110)
  t177 = -(v6111)
  t178 = (v6115 * v6045)
  t179 = (v6123 + v6111)
  t180 = (v6150 * v6045)
  t181 = (v6183 * v6045)
  t182 = (v6214 - v6216)
  t183 = (v6218 * v5329)
  t184 = (v6226 + v6216)
  t185 = (v6374 * v5862)
  t186 = (v6368 - v6382)
  t187 = (v6394 + v6386)
  t188 = (v6396 * v5329)
  t189 = (v6408 + v6382)
  t190 = (v6416 + v6404)
  t191 = (v6432 + v6424)
  t192 = (v6434 + v5308)
  t193 = (v6592 * v6590)
  t194 = (v6598 >> 0x20)
  t195 = (v6607 >> 0x3c)
  t196 = (v6600 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t197 = (v6616 ^ v6594)
  t198 = (v6623 * v6590)
  t199 = (v6630 ^ v6588)
  t200 = concat(extract<63:8>(v6528), 0x0)
  t201 = (v6645 * v6634)
  t202 = (v6651 ^ v6588)
  t203 = (v6653 ^ v6647)
  t204 = (v6667 * v6634)
  t205 = (v6673 - v6669)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v3117)
  t291 = extract<55:48>(v3117)
  t292 = extract<47:40>(v3117)
  t293 = extract<39:32>(v3117)
  t294 = extract<31:24>(v3117)
  t295 = extract<23:16>(v3117)
  t296 = extract<15:8>(v3117)
  t297 = extract<63:56>(v3130)
  t298 = extract<55:48>(v3130)
  t299 = extract<47:40>(v3130)
  t300 = extract<39:32>(v3130)
  t301 = extract<31:24>(v3130)
  t302 = extract<23:16>(v3130)
  t303 = extract<15:8>(v3130)
  t304 = extract<63:56>(v3143)
  t305 = extract<55:48>(v3143)
  t306 = extract<47:40>(v3143)
  t307 = extract<39:32>(v3143)
  t308 = extract<31:24>(v3143)
  t309 = extract<23:16>(v3143)
  t310 = extract<15:8>(v3143)
  t311 = extract<63:56>(v3160)
  t312 = extract<55:48>(v3160)
  t313 = extract<47:40>(v3160)
  t314 = extract<39:32>(v3160)
  t315 = extract<31:24>(v3160)
  t316 = extract<23:16>(v3160)
  t317 = extract<15:8>(v3160)
  t318 = extract<63:56>(v3173)
  t319 = extract<55:48>(v3173)
  t320 = extract<47:40>(v3173)
  t321 = extract<39:32>(v3173)
  t322 = extract<31:24>(v3173)
  t323 = extract<23:16>(v3173)
  t324 = extract<15:8>(v3173)
  t325 = extract<63:56>(v3186)
  t326 = extract<55:48>(v3186)
  t327 = extract<47:40>(v3186)
  t328 = extract<39:32>(v3186)
  t329 = extract<31:24>(v3186)
  t330 = extract<23:16>(v3186)
  t331 = extract<15:8>(v3186)
  t332 = ((v4716 == 0) ? 0x1 : 0x0)
  t333 = (0x1 & extract<31:0>(v4718))
  t334 = extract<63:56>(v4763)
  t335 = extract<55:48>(v4763)
  t336 = extract<47:40>(v4763)
  t337 = extract<39:32>(v4763)
  t338 = extract<31:24>(v4762)
  t339 = extract<23:16>(v4762)
  t340 = extract<15:8>(v4762)
  t341 = extract<63:56>(v4869)
  t342 = extract<55:48>(v4869)
  t343 = extract<47:40>(v4869)
  t344 = extract<39:32>(v4869)
  t345 = extract<31:24>(v4869)
  t346 = extract<23:16>(v4869)
  t347 = extract<15:8>(v4869)
  t348 = (extract<31:0>(v5150) & 0x1)
  t349 = extract<63:56>(v5308)
  t350 = extract<55:48>(v5308)
  t351 = extract<47:40>(v5308)
  t352 = extract<39:32>(v5308)
  t353 = extract<31:24>(v5308)
  t354 = extract<23:16>(v5308)
  t355 = extract<15:8>(v5308)
  t356 = extract<31:0>(v3156)
  t357 = (v5338 & 0x7ffffff)
  t358 = (v5349 & 0x1415e8f)
  t359 = (v5352 + v5352)
  t360 = extract<31:0>((0x5415e8f + v3156))
  t361 = (v5369 & 0x7ffffff)
  t362 = -(v5360)
  t363 = extract<31:0>((v5381 + v3156))
  t364 = (v5389 + 0x5415e8f)
  t365 = (v5392 & 0x7ffffff)
  t366 = extract<31:0>(v5411)
  t367 = (v5418 & 0x7ffffff)
  t368 = (extract<31:0>(v5431) & 0x5ab3a99)
  t369 = (v5401 - v5372)
  t370 = (v5372 - v5341)
  t371 = ((extract<31:0>(v5411) + 0x2d59d4c) + zext<?>(v5465))
  t372 = (v5471 - v5438)
  t373 = (v5482 - extract<31:0>(v5461))
  t374 = (v5491 & 0x7ffffff)
  t375 = (v5471 & 0x7ffffff)
  t376 = (extract<31:0>(v5543) & 0x366)
  t377 = (v5516 - v5524)
  t378 = (v5438 + extract<31:0>(v5461))
  t379 = -(v5575)
  t380 = (v5584 & 0x7ffffff)
  t381 = (extract<31:0>(v5607) & extract<31:0>(v5461))
  t382 = (v5609 | extract<31:0>(v5573))
  t383 = (v5617 | v5550)
  t384 = (v5524 - v5421)
  t385 = (extract<31:0>(v5658) - v5625)
  t386 = (v5666 + 0x3b3)
  t387 = extract<63:56>(v5316)
  t388 = extract<55:48>(v5316)
  t389 = extract<47:40>(v5316)
  t390 = extract<39:32>(v5316)
  t391 = extract<31:24>(v5316)
  t392 = extract<23:16>(v5316)
  t393 = extract<15:8>(v5316)
  t394 = extract<63:56>(v5722)
  t395 = extract<55:48>(v5722)
  t396 = extract<47:40>(v5722)
  t397 = extract<39:32>(v5722)
  t398 = extract<31:24>(v5722)
  t399 = extract<23:16>(v5722)
  t400 = extract<15:8>(v5722)
  t401 = extract<63:56>(v5862)
  t402 = extract<55:48>(v5862)
  t403 = extract<47:40>(v5862)
  t404 = extract<39:32>(v5862)
  t405 = extract<31:24>(v5862)
  t406 = extract<23:16>(v5862)
  t407 = extract<15:8>(v5862)
  t408 = extract<63:56>(v5913)
  t409 = extract<55:48>(v5913)
  t410 = extract<47:40>(v5913)
  t411 = extract<39:32>(v5913)
  t412 = extract<31:24>(v5913)
  t413 = extract<23:16>(v5913)
  t414 = extract<15:8>(v5913)
  t415 = (((v4716 == 0) ? 0x1 : 0x0) & 0x6)
  t416 = zext<?>(v5975)
  t417 = extract<63:56>(v5990)
  t418 = extract<55:48>(v5990)
  t419 = extract<47:40>(v5990)
  t420 = extract<39:32>(v5990)
  t421 = extract<31:24>(v5990)
  t422 = extract<23:16>(v5990)
  t423 = extract<15:8>(v5990)
  t424 = extract<63:56>(v6056)
  t425 = extract<55:48>(v6056)
  t426 = extract<47:40>(v6056)
  t427 = extract<39:32>(v6056)
  t428 = extract<31:24>(v6056)
  t429 = extract<23:16>(v6056)
  t430 = extract<15:8>(v6056)
  t431 = extract<63:56>(v6089)
  t432 = extract<55:48>(v6089)
  t433 = extract<47:40>(v6089)
  t434 = extract<39:32>(v6089)
  t435 = extract<31:24>(v6089)
  t436 = extract<23:16>(v6089)
  t437 = extract<15:8>(v6089)
  t438 = extract<31:0>(v6108)
  t439 = extract<63:56>(v6127)
  t440 = extract<55:48>(v6127)
  t441 = extract<47:40>(v6127)
  t442 = extract<39:32>(v6127)
  t443 = extract<31:24>(v6127)
  t444 = extract<23:16>(v6127)
  t445 = extract<15:8>(v6127)
  t446 = extract<63:56>(v6162)
  t447 = extract<55:48>(v6162)
  t448 = extract<47:40>(v6162)
  t449 = extract<39:32>(v6162)
  t450 = extract<31:24>(v6162)
  t451 = extract<23:16>(v6162)
  t452 = extract<15:8>(v6162)
  t453 = extract<63:56>(v6195)
  t454 = extract<55:48>(v6195)
  t455 = extract<47:40>(v6195)
  t456 = extract<39:32>(v6195)
  t457 = extract<31:24>(v6195)
  t458 = extract<23:16>(v6195)
  t459 = extract<15:8>(v6195)
  t460 = extract<63:56>(v6230)
  t461 = extract<55:48>(v6230)
  t462 = extract<47:40>(v6230)
  t463 = extract<39:32>(v6230)
  t464 = extract<31:24>(v6230)
  t465 = extract<23:16>(v6230)
  t466 = extract<15:8>(v6230)
  t467 = extract<63:56>(v6498)
  t468 = extract<55:48>(v6498)
  t469 = extract<47:40>(v6498)
  t470 = extract<39:32>(v6498)
  t471 = extract<31:24>(v6498)
  t472 = extract<23:16>(v6498)
  t473 = extract<15:8>(v6498)
  t474 = extract<63:56>(v6528)
  t475 = extract<55:48>(v6528)
  t476 = extract<47:40>(v6528)
  t477 = extract<39:32>(v6528)
  t478 = extract<31:24>(v6528)
  t479 = extract<23:16>(v6528)
  t480 = extract<15:8>(v6528)
  t481 = extract<7:0>(v6669)
  t482 = (0x2 * extract<7:0>(v6669))
  t483 = (0x3 * extract<7:0>(v6669))
  t484 = (0x4 * extract<7:0>(v6669))
  t485 = (0x5 * extract<7:0>(v6669))
  t486 = (0x6 * extract<7:0>(v6669))
  t487 = (0x7 * extract<7:0>(v6669))
  t488 = (0x8 * extract<7:0>(v6669))
  t489 = (0x9 * extract<7:0>(v6669))
  t490 = (0xa * extract<7:0>(v6669))
  t491 = (0xb * extract<7:0>(v6669))
  t492 = (0xc * extract<7:0>(v6669))
  t493 = (0xd * extract<7:0>(v6669))
  t494 = (0xe * extract<7:0>(v6669))
  t495 = (0xf * extract<7:0>(v6669))
  t496 = (0x10 * extract<7:0>(v6669))
  t497 = (0x11 * extract<7:0>(v6669))
  t498 = (0x12 * extract<7:0>(v6669))
  t499 = (0x13 * extract<7:0>(v6669))
  t500 = (0x14 * extract<7:0>(v6669))
  t501 = (0x15 * extract<7:0>(v6669))
  t502 = (0x16 * extract<7:0>(v6669))
  t503 = (0x17 * extract<7:0>(v6669))
  t504 = (0x18 * extract<7:0>(v6669))
  t505 = (0x19 * extract<7:0>(v6669))
  t506 = (0x1a * extract<7:0>(v6669))
  t507 = (0x1b * extract<7:0>(v6669))
  t508 = (0x1c * extract<7:0>(v6669))
  t509 = (0x1d * extract<7:0>(v6669))
  t510 = (0x1e * extract<7:0>(v6669))
  t511 = (0x1f * extract<7:0>(v6669))
  t512 = (0x20 * extract<7:0>(v6669))
  t513 = (0x21 * extract<7:0>(v6669))
  t514 = (0x22 * extract<7:0>(v6669))
  t515 = (0x23 * extract<7:0>(v6669))
  t516 = (0x24 * extract<7:0>(v6669))
  t517 = (0x25 * extract<7:0>(v6669))
  t518 = (0x26 * extract<7:0>(v6669))
  t519 = (0x27 * extract<7:0>(v6669))
  t520 = (0x28 * extract<7:0>(v6669))
  t521 = (0x29 * extract<7:0>(v6669))
  t522 = (0x2a * extract<7:0>(v6669))
  t523 = (0x2b * extract<7:0>(v6669))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141798c43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fdd6df: mov rbp, rsp
    rbp = v2783;

    // 0x140fdd6e9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140fdd6f1: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x140fdd707: mov r10, rax
    r10 = v2811;

    // 0x140fdd733: mov rcx, rsi
    rcx = v2805;

    // 0x140fdd736: mov rbx, rsi
    rbx = v2805;

    // 0x140fdd74e: mov rdi, rcx
    rdi = v2868;

    // 0x140fdd761: imul rsi, rax
    rsi = v2888;

    // 0x140fdd779: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fdd7b9: imul r8, r13
    r8 = v2989;

    // 0x140fdd7e4: mov rbx, r11
    rbx = v2807;

    // 0x140fdd807: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x140fdd80f: imul r8, r13
    r8 = v3074;

    // 0x140fdd816: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140fdd81f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140fdd82b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140fdd837: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140fdd83f: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140fdd847: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140fdd856: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140fdd865: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140fdd874: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x140fdd89e: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd8b1: imul rdi, rax
    rdi = v3246;

    // 0x140fdd8dd: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd8f0: imul rdi, rax
    rdi = v3310;

    // 0x140fdd91c: mov rsi, rcx
    rsi = v2868;

    // 0x140fdd92f: imul rdi, rax
    rdi = v3374;

    // 0x140fdd96b: imul rdx, rax
    rdx = v3436;

    // 0x140fdd983: mov r10, rdi
    r10 = v3415;

    // 0x140fdd986: xor rdi, rsi
    rdi = v3475;

    // 0x140fdd98d: mov rcx, rdi
    rcx = v3486;

    // 0x140fdd994: mov rdx, rdi
    rdx = v3486;

    // 0x140fdd9ab: mov r9, r10
    r9 = v3477;

    // 0x140fdd9ae: xor r9, r8
    r9 = v3522;

    // 0x140fdd9b5: mov rcx, r9
    rcx = v3533;

    // 0x140fdd9bc: mov rdi, r9
    rdi = v3533;

    // 0x140fdd9de: mov r9, r10
    r9 = v3477;

    // 0x140fdd9e1: mov r15, r10
    r15 = v3477;

    // 0x140fdd9e4: xor r9, r8
    r9 = v3584;

    // 0x140fdd9eb: mov rcx, r9
    rcx = v3597;

    // 0x140fdd9f2: mov r10, r9
    r10 = v3597;

    // 0x140fdda2a: mov r9, r15
    r9 = v3588;

    // 0x140fdda34: xor r9, rdi
    r9 = v3663;

    // 0x140fdda3b: mov rcx, r9
    rcx = v3685;

    // 0x140fdda42: mov r10, r9
    r10 = v3685;

    // 0x140fdda76: mov r9, r15
    r9 = v3588;

    // 0x140fdda79: xor r9, r8
    r9 = v3757;

    // 0x140fdda80: mov rcx, r9
    rcx = v3768;

    // 0x140fdda87: mov r10, r9
    r10 = v3768;

    // 0x140fddac0: mov r8, r11
    r8 = v3158;

    // 0x140fddac3: xor r8, rsi
    r8 = v3845;

    // 0x140fddaca: mov rcx, r8
    rcx = v3856;

    // 0x140fddad1: mov rdi, r8
    rdi = v3856;

    // 0x140fddae5: mov r15, r11
    r15 = v3158;

    // 0x140fddae8: xor r11, r10
    r11 = v3885;

    // 0x140fddaef: mov rcx, r11
    rcx = v3896;

    // 0x140fddaf6: mov rdx, r11
    rdx = v3896;

    // 0x140fddb28: mov r8, r15
    r8 = v3887;

    // 0x140fddb2b: xor r8, rdi
    r8 = v3963;

    // 0x140fddb32: mov rcx, r8
    rcx = v3974;

    // 0x140fddb39: mov r10, r8
    r10 = v3974;

    // 0x140fddb6d: sub r10, r9
    r10 = v4039;

    // 0x140fddb81: imul r10, rdi
    r10 = v4062;

    // 0x140fddb85: mov r11, r10
    r11 = v4083;

    // 0x140fddba7: mov rdi, r15
    rdi = v3887;

    // 0x140fddbaa: xor rdi, rax
    rdi = v4116;

    // 0x140fddbb1: mov rcx, rdi
    rcx = v4138;

    // 0x140fddbb8: mov r8, rdi
    r8 = v4138;

    // 0x140fddbde: mov r8, rcx
    r8 = v4202;

    // 0x140fddbeb: mov rdi, r15
    rdi = v3887;

    // 0x140fddbee: xor rdi, rax
    rdi = v4206;

    // 0x140fddbf5: mov rcx, rdi
    rcx = v4217;

    // 0x140fddbfc: mov r10, rdi
    r10 = v4217;

    // 0x140fddc1f: lea rax, [r9 + r14]
    rax = v3092;

    // 0x140fddc27: add r9, r11
    r9 = v4087;

    // 0x140fddc2a: mov rax, r10
    rax = v4277;

    // 0x140fddc41: mov r14, rcx
    r14 = v4336;

    // 0x140fddc6b: mov r11, rcx
    r11 = v4384;

    // 0x140fddc78: mov r10, qword ptr [rbp - 0x28]
    r10 = v3117;

    // 0x140fddc7c: mov rsi, r10
    rsi = v4390;

    // 0x140fddc7f: xor rsi, rdx
    rsi = t1;

    // 0x140fddc82: imul rsi, rdx
    rsi = t2;

    // 0x140fddc86: mov rcx, rsi
    rcx = v4401;

    // 0x140fddc89: shr rcx, 0x3c
    rcx = t3;

    // 0x140fddc8d: mov rax, rsi
    rax = v4401;

    // 0x140fddc90: shr rax, 0x20
    rax = t4;

    // 0x140fddc94: shr rax, cl
    rax = t5;

    // 0x140fddc97: xor rax, rsi
    rax = t6;

    // 0x140fddca4: mov r8, r10
    r8 = v4390;

    // 0x140fddca7: xor r8, rdi
    r8 = t7;

    // 0x140fddcaa: imul r8, rdi
    r8 = t8;

    // 0x140fddcae: mov rcx, r8
    rcx = v4448;

    // 0x140fddcb1: shr rcx, 0x3c
    rcx = t9;

    // 0x140fddcb5: mov rsi, r8
    rsi = v4448;

    // 0x140fddcb8: shr rsi, 0x20
    rsi = t10;

    // 0x140fddcbc: shr rsi, cl
    rsi = t11;

    // 0x140fddcbf: imul rax, rdx
    rax = t12;

    // 0x140fddcc3: xor rsi, r8
    rsi = t13;

    // 0x140fddcc6: imul rsi, rdi
    rsi = t14;

    // 0x140fddcca: xor rsi, rax
    rsi = t15;

    // 0x140fddcd7: mov rdi, r10
    rdi = v4390;

    // 0x140fddcda: xor rdi, rdx
    rdi = t16;

    // 0x140fddcdd: imul rdi, rdx
    rdi = t17;

    // 0x140fddce1: mov rcx, rdi
    rcx = v4510;

    // 0x140fddce4: shr rcx, 0x3c
    rcx = t18;

    // 0x140fddce8: mov r8, rdi
    r8 = v4510;

    // 0x140fddceb: shr r8, 0x20
    r8 = t19;

    // 0x140fddcef: shr r8, cl
    r8 = t20;

    // 0x140fddcfc: xor rcx, rsi
    rcx = t21;

    // 0x140fddcff: xor r8, rdi
    r8 = t22;

    // 0x140fddd02: imul r8, rdx
    r8 = t23;

    // 0x140fddd06: xor r8, rax
    r8 = t24;

    // 0x140fddd13: xor rdx, r8
    rdx = t25;

    // 0x140fddd16: or rdx, rcx
    rdx = t26;

    // 0x140fddd23: mov rdi, r10
    rdi = v4390;

    // 0x140fddd26: xor rdi, rsi
    rdi = t27;

    // 0x140fddd29: imul rdi, rsi
    rdi = t28;

    // 0x140fddd2d: mov rcx, rdi
    rcx = v4593;

    // 0x140fddd30: shr rcx, 0x3c
    rcx = t29;

    // 0x140fddd34: mov r8, rdi
    r8 = v4593;

    // 0x140fddd37: shr r8, 0x20
    r8 = t30;

    // 0x140fddd3b: shr r8, cl
    r8 = t31;

    // 0x140fddd3e: xor r8, rdi
    r8 = t32;

    // 0x140fddd41: imul r8, rsi
    r8 = t33;

    // 0x140fddd45: xor r8, rax
    r8 = t34;

    // 0x140fddd52: xor rcx, r8
    rcx = t35;

    // 0x140fddd5e: add r9, r14
    r9 = v4308;

    // 0x140fddd76: imul r8, rsi
    r8 = v4679;

    // 0x140fddd7c: or rcx, rdx
    rcx = t36;

    // 0x140fddd7f: sete dil
    rdi = t37;

    // 0x140fddd91: xor r10, rdx
    r10 = t38;

    // 0x140fddd94: imul r10, rdx
    r10 = t39;

    // 0x140fddd98: mov rcx, r10
    rcx = v4733;

    // 0x140fddd9b: shr rcx, 0x3c
    rcx = t40;

    // 0x140fddd9f: mov rsi, r10
    rsi = v4733;

    // 0x140fddda2: shr rsi, 0x20
    rsi = t41;

    // 0x140fddda6: shr rsi, cl
    rsi = t42;

    // 0x140fddda9: and r11d, edi
    r11 = t43;

    // 0x140fdddb0: xor rsi, r10
    rsi = t44;

    // 0x140fdddb3: imul rsi, rdx
    rsi = t45;

    // 0x140fdddb7: xor rsi, rax
    rsi = t46;

    // 0x140fdddba: sub rsi, r9
    rsi = t47;

    // 0x140fdddbd: sub rsi, r8
    rsi = t48;

    // 0x140fdddca: mov r10, r13
    r10 = v3156;

    // 0x140fdddcd: xor r10, rax
    r10 = t49;

    // 0x140fdddd0: imul r10, rax
    r10 = t50;

    // 0x140fdddd4: mov rcx, r10
    rcx = v4826;

    // 0x140fdddd7: shr rcx, 0x3c
    rcx = t51;

    // 0x140fddddb: mov rdx, r10
    rdx = v4826;

    // 0x140fdddde: shr rdx, 0x20
    rdx = t52;

    // 0x140fddde2: shr rdx, cl
    rdx = t53;

    // 0x140fdddef: add rdi, rsi
    rdi = t54;

    // 0x140fdddf2: imul rdi, r11
    rdi = t55;

    // 0x140fdddf6: lea rcx, [r8 + rdi]
    rcx = t56;

    // 0x140fdddfe: add rcx, r9
    rcx = t57;

    // 0x140fdde0b: sub rsi, rcx
    rsi = t58;

    // 0x140fdde0e: xor rdx, r10
    rdx = t59;

    // 0x140fdde11: imul rdx, rax
    rdx = t60;

    // 0x140fdde1f: mov r10, r13
    r10 = v3156;

    // 0x140fdde22: xor r10, rax
    r10 = t61;

    // 0x140fdde25: imul r10, rax
    r10 = t62;

    // 0x140fdde29: mov rcx, r10
    rcx = v4922;

    // 0x140fdde2c: shr rcx, 0x3c
    rcx = t63;

    // 0x140fdde30: mov r11, r10
    r11 = v4922;

    // 0x140fdde33: shr r11, 0x20
    r11 = t64;

    // 0x140fdde37: shr r11, cl
    r11 = t65;

    // 0x140fdde3a: xor r11, r10
    r11 = t66;

    // 0x140fdde3d: imul r11, rax
    r11 = t67;

    // 0x140fdde41: xor r11, rdx
    r11 = t68;

    // 0x140fdde4e: mov r15, r13
    r15 = v3156;

    // 0x140fdde51: xor r15, rax
    r15 = t69;

    // 0x140fdde54: imul r15, rax
    r15 = t70;

    // 0x140fdde58: mov rcx, r15
    rcx = v4980;

    // 0x140fdde5b: shr rcx, 0x3c
    rcx = t71;

    // 0x140fdde5f: mov r10, r15
    r10 = v4980;

    // 0x140fdde62: shr r10, 0x20
    r10 = t72;

    // 0x140fdde66: shr r10, cl
    r10 = t73;

    // 0x140fdde73: xor rcx, r11
    rcx = t74;

    // 0x140fdde76: xor r10, r15
    r10 = t75;

    // 0x140fdde79: imul r10, rax
    r10 = t76;

    // 0x140fdde7d: xor r10, rdx
    r10 = t77;

    // 0x140fdde8a: xor rax, r10
    rax = t78;

    // 0x140fdde8d: or rax, rcx
    rax = t79;

    // 0x140fdde9a: mov r11, r13
    r11 = v3156;

    // 0x140fdde9d: xor r11, r10
    r11 = t80;

    // 0x140fddea0: imul r11, r10
    r11 = t81;

    // 0x140fddea4: mov rcx, r11
    rcx = v5063;

    // 0x140fddea7: shr rcx, 0x3c
    rcx = t82;

    // 0x140fddeab: mov r15, r11
    r15 = v5063;

    // 0x140fddeae: shr r15, 0x20
    r15 = t83;

    // 0x140fddeb2: shr r15, cl
    r15 = t84;

    // 0x140fddeb5: xor r15, r11
    r15 = t85;

    // 0x140fddeb8: imul r15, r10
    r15 = t86;

    // 0x140fddebc: xor r15, rdx
    r15 = t87;

    // 0x140fddec9: xor rcx, r15
    rcx = t88;

    // 0x140fddecc: mov r11, qword ptr [rbp - 0x78]
    r11 = v2917;

    // 0x140fddeda: imul rsi, r10
    rsi = v4892;

    // 0x140fddee1: or rcx, rax
    rcx = t89;

    // 0x140fddee4: sete r12b
    r12 = t90;

    // 0x140fddee8: and r12d, r11d
    r12 = t91;

    // 0x140fddef5: mov r14, r13
    r14 = v3156;

    // 0x140fddef8: xor r14, rax
    r14 = t92;

    // 0x140fddefb: imul r14, rax
    r14 = t93;

    // 0x140fddeff: mov rcx, r14
    rcx = v5171;

    // 0x140fddf02: shr rcx, 0x3c
    rcx = t94;

    // 0x140fddf06: mov r15, r14
    r15 = v5171;

    // 0x140fddf09: shr r15, 0x20
    r15 = t95;

    // 0x140fddf0d: shr r15, cl
    r15 = t96;

    // 0x140fddf10: xor r15, r14
    r15 = t97;

    // 0x140fddf13: imul r15, rax
    r15 = t98;

    // 0x140fddf17: xor r15, rdx
    r15 = t99;

    // 0x140fddf1a: sub r15, r9
    r15 = t100;

    // 0x140fddf1d: sub r15, r8
    r15 = t101;

    // 0x140fddf20: sub r15, rdi
    r15 = t102;

    // 0x140fddf23: sub r15, rsi
    r15 = t103;

    // 0x140fddf30: add rcx, r15
    rcx = t104;

    // 0x140fddf33: mov rax, qword ptr [rbp - 0x18]
    rax = v4083;

    // 0x140fddf3b: add rax, qword ptr [rbp - 0x40]
    rax = v5262;

    // 0x140fddf3f: add rax, qword ptr [rbp - 0x38]
    rax = t105;

    // 0x140fddf43: add rax, rsi
    rax = t106;

    // 0x140fddf46: imul rcx, r12
    rcx = t107;

    // 0x140fddf54: add rax, r11
    rax = t108;

    // 0x140fddf57: add rax, rcx
    rax = t109;

    // 0x140fddf5a: mov rbx, rax
    rbx = v5308;

    // 0x140fddf61: or r12, r10
    r12 = t110;

    // 0x140fddf69: mov esi, r13d
    rsi = t111;

    // 0x140fddf6c: and esi, edi
    rsi = t112;

    // 0x140fddf6e: mov ecx, r13d
    rcx = t113;

    // 0x140fddf71: and ecx, 0x1415e8f
    rcx = t114;

    // 0x140fddf77: add ecx, ecx
    rcx = t115;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    r14 = t116;

    // 0x140fddf80: and r14d, edi
    r14 = t117;

    // 0x140fddf83: neg ecx
    rcx = t118;

    // 0x140fddf85: lea r10d, [rcx + r13]
    r10 = t119;

    // 0x140fddf89: add r10d, 0x5415e8f
    r10 = t120;

    // 0x140fddf90: and r10d, edi
    r10 = t121;

    // 0x140fddf93: mov rcx, r13
    rcx = v3156;

    // 0x140fddf96: shr rcx, 0x1b
    rcx = t122;

    // 0x140fddf9a: mov edx, ecx
    rdx = t123;

    // 0x140fddf9c: and edx, edi
    rdx = t124;

    // 0x140fddf9e: mov r8, r13
    r8 = v3156;

    // 0x140fddfa1: shr r8, 0x1a
    r8 = t125;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    r8 = t126;

    // 0x140fddfb2: seta r9b
    r9 = t127;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    rcx = t128;

    // 0x140fddfbf: mov esi, ecx
    rsi = t128;

    // 0x140fddfc1: sub esi, r8d
    rsi = t129;

    // 0x140fddfc4: sub esi, r9d
    rsi = t130;

    // 0x140fddfc7: mov r14d, esi
    r14 = t130;

    // 0x140fddfca: shl rsi, 0x1b
    rsi = t131;

    // 0x140fddfce: or rsi, r10
    rsi = t132;

    // 0x140fddfd1: and r14d, edi
    r14 = t133;

    // 0x140fddfd4: and ecx, edi
    rcx = t134;

    // 0x140fddfd6: mov rdi, r13
    rdi = v3156;

    // 0x140fddfd9: shr rdi, 0x36
    rdi = t135;

    // 0x140fddfdd: mov r10, r13
    r10 = v3156;

    // 0x140fddfe0: shr r10, 0x35
    r10 = t136;

    // 0x140fddfe4: and r10d, 0x366
    r10 = t137;

    // 0x140fddff1: seta r15b
    r15 = t138;

    // 0x140fddff5: add r8d, r9d
    r8 = t139;

    // 0x140fddff8: neg r8d
    r8 = t140;

    // 0x140fde005: sete r14b
    r14 = t141;

    // 0x140fde009: and r14d, r9d
    r14 = t142;

    // 0x140fde00c: or r14d, r15d
    r14 = t143;

    // 0x140fde00f: or r14d, r10d
    r14 = t144;

    // 0x140fde01e: mov rax, qword ptr [rbp - 0x10]
    rax = v3456;

    // 0x140fde02a: adc di, 0
    rdi = t145;

    // 0x140fde02e: sub edi, r14d
    rdi = t146;

    // 0x140fde03b: and rdx, rsi
    rdx = t147;

    // 0x140fde03e: add edi, 0x3b3
    rdi = t148;

    // 0x140fde044: shl rdi, 0x36
    rdi = t149;

    // 0x140fde048: mov rax, qword ptr [rbp - 0x28]
    rax = v3117;

    // 0x140fde04c: sub rdx, rax
    rdx = t150;

    // 0x140fde04f: add rdx, rdi
    rdx = t151;

    // 0x140fde052: imul rdx, r12
    rdx = t152;

    // 0x140fde056: add rdx, rax
    rdx = t153;

    // 0x140fde059: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x140fde064: mov rbx, rcx
    rbx = v5730;

    // 0x140fde071: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3054;

    // 0x140fde078: mov rax, qword ptr [rbp - 0x60]
    rax = v3092;

    // 0x140fde090: mov r9, qword ptr [rbp - 0x80]
    r9 = v4070;

    // 0x140fde094: imul rdi, r9
    rdi = v5779;

    // 0x140fde0a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4248;

    // 0x140fde0b0: or rdx, r9
    rdx = v5795;

    // 0x140fde0bd: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3130;

    // 0x140fde0c4: imul r9, r15
    r9 = t154;

    // 0x140fde0c8: mov r10, rdx
    r10 = v5825;

    // 0x140fde0cb: imul r10, r15
    r10 = v5834;

    // 0x140fde0d9: imul r14, r10
    r14 = t155;

    // 0x140fde0dd: add r14, r9
    r14 = t156;

    // 0x140fde0e0: mov rax, qword ptr [rbp - 0x20]
    rax = v4687;

    // 0x140fde0e4: or rax, qword ptr [rbp - 0x50]
    rax = t157;

    // 0x140fde0f6: imul r9, r15
    r9 = t158;

    // 0x140fde104: imul r15, r10
    r15 = t159;

    // 0x140fde108: add r15, r9
    r15 = t160;

    // 0x140fde10b: mov r9, r12
    r9 = v5329;

    // 0x140fde10e: or r9, rax
    r9 = t161;

    // 0x140fde111: imul r15, r9
    r15 = t162;

    // 0x140fde115: add r15, r14
    r15 = t163;

    // 0x140fde122: mov al, byte ptr [rbp - 2]
    rax = t164;

    // 0x140fde128: mov cl, byte ptr [rbp - 1]
    rcx = t165;

    // 0x140fde12b: or cl, al
    rcx = t165;

    // 0x140fde12d: and cl, r10b
    rcx = t166;

    // 0x140fde130: mov rax, qword ptr [rbp - 0xb8]
    rax = v3143;

    // 0x140fde137: mov r10, rax
    r10 = v5961;

    // 0x140fde13a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3199;

    // 0x140fde141: sub r10, r15
    r10 = t167;

    // 0x140fde144: movzx r14d, cl
    r14 = t168;

    // 0x140fde148: or r14, r12
    r14 = t169;

    // 0x140fde14b: imul r14, r10
    r14 = t170;

    // 0x140fde14f: add r14, r15
    r14 = t171;

    // 0x140fde156: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2805;

    // 0x140fde15d: imul r14, rdx
    r14 = v6009;

    // 0x140fde16f: mov r15, r14
    r15 = v6011;

    // 0x140fde179: mov r14, qword ptr [rbp - 0x90]
    r14 = v3588;

    // 0x140fde180: sub r13, r14
    r13 = v3156;

    // 0x140fde183: imul r10, r9
    r10 = t172;

    // 0x140fde187: or r9, rdx
    r9 = t173;

    // 0x140fde18a: imul r13, r9
    r13 = t174;

    // 0x140fde18e: add r13, r14
    r13 = v6052;

    // 0x140fde1ad: add r10, r14
    r10 = t175;

    // 0x140fde1b7: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3173;

    // 0x140fde1be: mov r10d, r14d
    r10 = t176;

    // 0x140fde1c1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3887;

    // 0x140fde1c8: sub r15, r10
    r15 = t177;

    // 0x140fde1cb: imul r15, r9
    r15 = t178;

    // 0x140fde1cf: add r15, r10
    r15 = t179;

    // 0x140fde1d9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3160;

    // 0x140fde1e0: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3276;

    // 0x140fde1e7: sub r10, r15
    r10 = v6146;

    // 0x140fde1ea: imul r10, r9
    r10 = t180;

    // 0x140fde1ee: add r10, r15
    r10 = v6158;

    // 0x140fde1f8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3340;

    // 0x140fde1ff: sub r14, r10
    r14 = v6108;

    // 0x140fde202: imul r14, r9
    r14 = t181;

    // 0x140fde206: add r14, r10
    r14 = v6191;

    // 0x140fde210: mov r9, rax
    r9 = v5961;

    // 0x140fde213: mov rax, qword ptr [rbp - 0xd8]
    rax = v3186;

    // 0x140fde21a: sub r9, rax
    r9 = t182;

    // 0x140fde21d: imul r9, r12
    r9 = t183;

    // 0x140fde221: add r9, rax
    r9 = t184;

    // 0x140fde235: mov rax, qword ptr [rbp - 0x10]
    rax = v5645;

    // 0x140fde239: sub r9, rax
    r9 = v6249;

    // 0x140fde23c: imul r9, rdx
    r9 = v6253;

    // 0x140fde240: add r9, rax
    r9 = v6261;

    // 0x140fde25a: add rcx, r8
    rcx = v6294;

    // 0x140fde26e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2919;

    // 0x140fde28b: imul r11, rdx
    r11 = v6354;

    // 0x140fde299: imul rdx, rcx
    rdx = v6366;

    // 0x140fde2aa: imul rcx, qword ptr [rbp - 0x20]
    rcx = t185;

    // 0x140fde2af: sub rdx, rcx
    rdx = t186;

    // 0x140fde2bc: add rsi, rdx
    rsi = t187;

    // 0x140fde2bf: imul rsi, r12
    rsi = t188;

    // 0x140fde2c6: add r11, rcx
    r11 = t189;

    // 0x140fde2c9: add r11, rsi
    r11 = t190;

    // 0x140fde2d6: add rcx, r11
    rcx = t191;

    // 0x140fde2d9: add rcx, qword ptr [rbp - 0x18]
    rcx = t192;

    // 0x140fde2dd: mov r12, rbx
    r12 = v5754;

    // 0x140fde2e7: pop rbp
    rbp = v2057;

    // 0x14040f11e: mov rsp, r12
    rsp = v6450;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5722;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5913;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5990;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6056;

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
    rax = v6127;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6162;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6195;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6230;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6478;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6478;

    // 0x140016112: imul r9, r8
    r9 = t193;

    // 0x140016116: mov r10, r9
    r10 = v6594;

    // 0x140016119: shr r10, 0x20
    r10 = t194;

    // 0x14001611d: mov rcx, r9
    rcx = v6594;

    // 0x140016120: shr rcx, 0x3c
    rcx = t195;

    // 0x140016124: shr r10, cl
    r10 = t196;

    // 0x140016127: xor r10, r9
    r10 = t197;

    // 0x14001612a: imul r10, r8
    r10 = t198;

    // 0x14001612e: xor r10, rax
    r10 = t199;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t200;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t201;

    // 0x140016155: xor rcx, rax
    rcx = t202;

    // 0x140016158: xor rcx, rdx
    rcx = t203;

    // 0x140016165: imul rax, r10
    rax = t204;

    // 0x140016170: sub rdx, rax
    rdx = t205;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x1403ed80b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141798c54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141798c62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141798c77: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fdd6de: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fdd723: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8ea7746022529624;

    // 0x140fdd739: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140fdd772: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x39b52de22449d68c;

    // 0x140fdd781: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2919;

    // 0x140fdd79c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x8c;
    *(uint8_t*)0x7fff001fed4e = 0x8d;
    *(uint8_t*)0x7fff001fed4d = 0xcb;
    *(uint8_t*)0x7fff001fed4c = 0x5a;
    *(uint8_t*)0x7fff001fed4b = 0xb3;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x140fdd7bd: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2917;

    // 0x140fdd80b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xee;
    *(uint8_t*)0x7fff001fedd6 = 0x8e;
    *(uint8_t*)0x7fff001fedd5 = 0x77;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0x28;
    *(uint8_t*)0x7fff001fedd1 = 0xa8;
    *(uint64_t*)0x7fff001fedd0 = v3092;

    // 0x140fdd81b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t290;
    *(uint8_t*)0x7fff001fee0e = t291;
    *(uint8_t*)0x7fff001fee0d = t292;
    *(uint8_t*)0x7fff001fee0c = t293;
    *(uint8_t*)0x7fff001fee0b = t294;
    *(uint8_t*)0x7fff001fee0a = t295;
    *(uint8_t*)0x7fff001fee09 = t296;
    *(uint64_t*)0x7fff001fee08 = v3117;

    // 0x140fdd824: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x140fdd830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t304;
    *(uint8_t*)0x7fff001fed7e = t305;
    *(uint8_t*)0x7fff001fed7d = t306;
    *(uint8_t*)0x7fff001fed7c = t307;
    *(uint8_t*)0x7fff001fed7b = t308;
    *(uint8_t*)0x7fff001fed7a = t309;
    *(uint8_t*)0x7fff001fed79 = t310;
    *(uint64_t*)0x7fff001fed78 = v3143;

    // 0x140fdd84f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
    *(uint64_t*)0x7fff001fed60 = v3160;

    // 0x140fdd85e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v3173;

    // 0x140fdd86d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v3186;

    // 0x140fdd87c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7f;
    *(uint8_t*)0x7fff001fed86 = 0x26;
    *(uint8_t*)0x7fff001fed85 = 0x44;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x2d;
    *(uint8_t*)0x7fff001fed82 = 0x9f;
    *(uint8_t*)0x7fff001fed81 = 0x83;
    *(uint64_t*)0x7fff001fed80 = v3199;

    // 0x140fdd88d: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3109;

    // 0x140fdd8c9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3276;

    // 0x140fdd908: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3340;

    // 0x140fdd936: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x73;
    *(uint8_t*)0x7fff001fed9e = 0x72;
    *(uint8_t*)0x7fff001fed9d = 0xb4;
    *(uint8_t*)0x7fff001fed9c = 0xa4;
    *(uint8_t*)0x7fff001fed9b = 0x4d;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0x70;
    *(uint64_t*)0x7fff001fed98 = v2815;

    // 0x140fdd975: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3456;

    // 0x140fdda2d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x140fddaa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa17cfc299f04333c;

    // 0x140fddb69: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140fddb7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4070;

    // 0x140fddb88: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4083;

    // 0x140fddba0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3887;

    // 0x140fddbd8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x10869e6578ea7cbe;

    // 0x140fddc0d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4248;

    // 0x140fddc1b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x9e;
    *(uint8_t*)0x7fff001fedce = 0x37;
    *(uint8_t*)0x7fff001fedcd = 0x9f;
    *(uint8_t*)0x7fff001fedcc = 0xb6;
    *(uint8_t*)0x7fff001fedcb = 0x9;
    *(uint8_t*)0x7fff001fedca = 0xd7;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4277;

    // 0x140fddc23: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xee;
    *(uint8_t*)0x7fff001fee06 = 0x8e;
    *(uint8_t*)0x7fff001fee05 = 0x77;
    *(uint8_t*)0x7fff001fee04 = 0x3c;
    *(uint8_t*)0x7fff001fee03 = 0x60;
    *(uint8_t*)0x7fff001fee02 = 0x28;
    *(uint8_t*)0x7fff001fee01 = 0xa8;
    *(uint64_t*)0x7fff001fee00 = v4295;

    // 0x140fddc44: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4336;

    // 0x140fddc52: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4965bd950b0d3691;

    // 0x140fddc55: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fddc65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4965bd950b0d3692;

    // 0x140fddd57: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xce;
    *(uint8_t*)0x7fff001fedee = 0xf1;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0x5e;
    *(uint8_t*)0x7fff001fedeb = 0xe8;
    *(uint8_t*)0x7fff001fedea = 0xb4;
    *(uint8_t*)0x7fff001fede9 = 0xa;
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x140fddd72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4687;

    // 0x140fddd83: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t332;
    *(uint8_t*)0x7fff001fee2f = t332;

    // 0x140fddda9: and r11d, edi
    *(bytes<0>*)<sym> = t333;

    // 0x140fdddac: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v4763;

    // 0x140fdddfa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t341;
    *(uint8_t*)0x7fff001fedfe = t342;
    *(uint8_t*)0x7fff001fedfd = t343;
    *(uint8_t*)0x7fff001fedfc = t344;
    *(uint8_t*)0x7fff001fedfb = t345;
    *(uint8_t*)0x7fff001fedfa = t346;
    *(uint8_t*)0x7fff001fedf9 = t347;
    *(uint64_t*)0x7fff001fedf8 = v4869;

    // 0x140fddee8: and r12d, r11d
    *(bytes<0>*)<sym> = t348;

    // 0x140fddf5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v5308;

    // 0x140fddf69: mov esi, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x140fddf6c: and esi, edi
    *(bytes<0>*)<sym> = t357;

    // 0x140fddf6e: mov ecx, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x140fddf71: and ecx, 0x1415e8f
    *(bytes<0>*)<sym> = t358;

    // 0x140fddf77: add ecx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x140fddf79: lea r14d, [r13 + 0x5415e8f]
    *(bytes<0>*)<sym> = t360;

    // 0x140fddf80: and r14d, edi
    *(bytes<0>*)<sym> = t361;

    // 0x140fddf83: neg ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140fddf85: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t363;

    // 0x140fddf89: add r10d, 0x5415e8f
    *(bytes<0>*)<sym> = t364;

    // 0x140fddf90: and r10d, edi
    *(bytes<0>*)<sym> = t365;

    // 0x140fddf9a: mov edx, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x140fddf9c: and edx, edi
    *(bytes<0>*)<sym> = t367;

    // 0x140fddfa5: and r8d, 0x5ab3a99
    *(bytes<0>*)<sym> = t368;

    // 0x140fddfaf: cmp r10d, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x140fddfb6: cmp r14d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x140fddfb9: adc ecx, 0x2d59d4c
    *(bytes<0>*)<sym> = t371;

    // 0x140fddfc1: sub esi, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x140fddfc4: sub esi, r9d
    *(bytes<0>*)<sym> = t373;

    // 0x140fddfd1: and r14d, edi
    *(bytes<0>*)<sym> = t374;

    // 0x140fddfd4: and ecx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x140fddfe4: and r10d, 0x366
    *(bytes<0>*)<sym> = t376;

    // 0x140fddfee: cmp r14d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x140fddff5: add r8d, r9d
    *(bytes<0>*)<sym> = t378;

    // 0x140fddff8: neg r8d
    *(bytes<0>*)<sym> = t379;

    // 0x140fddffe: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t380;

    // 0x140fde009: and r14d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x140fde00c: or r14d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x140fde00f: or r14d, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x140fde012: cmp ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x140fde026: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5645;

    // 0x140fde02e: sub edi, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x140fde03e: add edi, 0x3b3
    *(bytes<0>*)<sym> = t386;

    // 0x140fde05d: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v5316;

    // 0x140fde060: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v5722;

    // 0x140fde0e8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v5862;

    // 0x140fde118: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v5913;

    // 0x140fde144: movzx r14d, cl
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x140fde152: mov qword ptr [rbx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v5990;

    // 0x140fde191: mov qword ptr [rbx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
    *(uint64_t*)0x7fff001feec8 = v6056;

    // 0x140fde1b0: mov qword ptr [rbx + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t431;
    *(uint8_t*)0x7fff001feeee = t432;
    *(uint8_t*)0x7fff001feeed = t433;
    *(uint8_t*)0x7fff001feeec = t434;
    *(uint8_t*)0x7fff001feeeb = t435;
    *(uint8_t*)0x7fff001feeea = t436;
    *(uint8_t*)0x7fff001feee9 = t437;
    *(uint64_t*)0x7fff001feee8 = v6089;

    // 0x140fde1be: mov r10d, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x140fde1d2: mov qword ptr [rbx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
    *(uint64_t*)0x7fff001fef30 = v6127;

    // 0x140fde1f1: mov qword ptr [rbx + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v6162;

    // 0x140fde209: mov qword ptr [rbx + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v6195;

    // 0x140fde224: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v6230;

    // 0x140fde243: mov qword ptr [rbx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0xf9;
    *(uint8_t*)0x7fff001fefdc = 0xe;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0x9f;
    *(uint64_t*)0x7fff001fefd8 = v6265;

    // 0x140fde25d: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2b;
    *(uint8_t*)0x7fff001fefe6 = 0x16;
    *(uint8_t*)0x7fff001fefe5 = 0xae;
    *(uint8_t*)0x7fff001fefe4 = 0xce;
    *(uint8_t*)0x7fff001fefe3 = 0xa0;
    *(uint8_t*)0x7fff001fefe2 = 0x83;
    *(uint8_t*)0x7fff001fefe1 = 0x4f;
    *(uint64_t*)0x7fff001fefe0 = v6302;

    // 0x140fde27c: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6333;

    // 0x14040f121: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14040f126;

    // 0x14040f12e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x14040f132;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t467;
    *(uint8_t*)0x7fff001feff6 = t468;
    *(uint8_t*)0x7fff001feff5 = t469;
    *(uint8_t*)0x7fff001feff4 = t470;
    *(uint8_t*)0x7fff001feff3 = t471;
    *(uint8_t*)0x7fff001feff2 = t472;
    *(uint8_t*)0x7fff001feff1 = t473;
    *(uint64_t*)0x7fff001feff0 = v6498;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v6528;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xfd5f3eb66a15ae34: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t481;
    *(uint8_t*)0xc4dba0a7df61c7ac = t481;

    // 0xfd5f3eb66a15ae36: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t482;
    *(uint8_t*)0xc4dba0a7df61c7ac = t482;

    // 0xfd5f3eb66a15ae38: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t483;
    *(uint8_t*)0xc4dba0a7df61c7ac = t483;

    // 0xfd5f3eb66a15ae3a: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t484;
    *(uint8_t*)0xc4dba0a7df61c7ac = t484;

    // 0xfd5f3eb66a15ae3c: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t485;
    *(uint8_t*)0xc4dba0a7df61c7ac = t485;

    // 0xfd5f3eb66a15ae3e: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t486;
    *(uint8_t*)0xc4dba0a7df61c7ac = t486;

    // 0xfd5f3eb66a15ae40: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t487;
    *(uint8_t*)0xc4dba0a7df61c7ac = t487;

    // 0xfd5f3eb66a15ae42: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t488;
    *(uint8_t*)0xc4dba0a7df61c7ac = t488;

    // 0xfd5f3eb66a15ae44: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t489;
    *(uint8_t*)0xc4dba0a7df61c7ac = t489;

    // 0xfd5f3eb66a15ae46: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t490;
    *(uint8_t*)0xc4dba0a7df61c7ac = t490;

    // 0xfd5f3eb66a15ae48: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t491;
    *(uint8_t*)0xc4dba0a7df61c7ac = t491;

    // 0xfd5f3eb66a15ae4a: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t492;
    *(uint8_t*)0xc4dba0a7df61c7ac = t492;

    // 0xfd5f3eb66a15ae4c: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t493;
    *(uint8_t*)0xc4dba0a7df61c7ac = t493;

    // 0xfd5f3eb66a15ae4e: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t494;
    *(uint8_t*)0xc4dba0a7df61c7ac = t494;

    // 0xfd5f3eb66a15ae50: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t495;
    *(uint8_t*)0xc4dba0a7df61c7ac = t495;

    // 0xfd5f3eb66a15ae52: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t496;
    *(uint8_t*)0xc4dba0a7df61c7ac = t496;

    // 0xfd5f3eb66a15ae54: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t497;
    *(uint8_t*)0xc4dba0a7df61c7ac = t497;

    // 0xfd5f3eb66a15ae56: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t498;
    *(uint8_t*)0xc4dba0a7df61c7ac = t498;

    // 0xfd5f3eb66a15ae58: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t499;
    *(uint8_t*)0xc4dba0a7df61c7ac = t499;

    // 0xfd5f3eb66a15ae5a: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t500;
    *(uint8_t*)0xc4dba0a7df61c7ac = t500;

    // 0xfd5f3eb66a15ae5c: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t501;
    *(uint8_t*)0xc4dba0a7df61c7ac = t501;

    // 0xfd5f3eb66a15ae5e: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t502;
    *(uint8_t*)0xc4dba0a7df61c7ac = t502;

    // 0xfd5f3eb66a15ae60: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t503;
    *(uint8_t*)0xc4dba0a7df61c7ac = t503;

    // 0xfd5f3eb66a15ae62: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t504;
    *(uint8_t*)0xc4dba0a7df61c7ac = t504;

    // 0xfd5f3eb66a15ae64: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t505;
    *(uint8_t*)0xc4dba0a7df61c7ac = t505;

    // 0xfd5f3eb66a15ae66: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t506;
    *(uint8_t*)0xc4dba0a7df61c7ac = t506;

    // 0xfd5f3eb66a15ae68: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t507;
    *(uint8_t*)0xc4dba0a7df61c7ac = t507;

    // 0xfd5f3eb66a15ae6a: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t508;
    *(uint8_t*)0xc4dba0a7df61c7ac = t508;

    // 0xfd5f3eb66a15ae6c: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t509;
    *(uint8_t*)0xc4dba0a7df61c7ac = t509;

    // 0xfd5f3eb66a15ae6e: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t510;
    *(uint8_t*)0xc4dba0a7df61c7ac = t510;

    // 0xfd5f3eb66a15ae70: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t511;
    *(uint8_t*)0xc4dba0a7df61c7ac = t511;

    // 0xfd5f3eb66a15ae72: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t512;
    *(uint8_t*)0xc4dba0a7df61c7ac = t512;

    // 0xfd5f3eb66a15ae74: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t513;
    *(uint8_t*)0xc4dba0a7df61c7ac = t513;

    // 0xfd5f3eb66a15ae76: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t514;
    *(uint8_t*)0xc4dba0a7df61c7ac = t514;

    // 0xfd5f3eb66a15ae78: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t515;
    *(uint8_t*)0xc4dba0a7df61c7ac = t515;

    // 0xfd5f3eb66a15ae7a: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t516;
    *(uint8_t*)0xc4dba0a7df61c7ac = t516;

    // 0xfd5f3eb66a15ae7c: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t517;
    *(uint8_t*)0xc4dba0a7df61c7ac = t517;

    // 0xfd5f3eb66a15ae7e: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t518;
    *(uint8_t*)0xc4dba0a7df61c7ac = t518;

    // 0xfd5f3eb66a15ae80: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t519;
    *(uint8_t*)0xc4dba0a7df61c7ac = t519;

    // 0xfd5f3eb66a15ae82: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t520;
    *(uint8_t*)0xc4dba0a7df61c7ac = t520;

    // 0xfd5f3eb66a15ae84: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t521;
    *(uint8_t*)0xc4dba0a7df61c7ac = t521;

    // 0xfd5f3eb66a15ae86: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t522;
    *(uint8_t*)0xc4dba0a7df61c7ac = t522;

    // 0xfd5f3eb66a15ae88: add byte ptr [rax], al
    *(uint8_t*)0xc4dba0a7df61c7ac = t523;
    *(uint8_t*)0xc4dba0a7df61c7ac = t523;
```
