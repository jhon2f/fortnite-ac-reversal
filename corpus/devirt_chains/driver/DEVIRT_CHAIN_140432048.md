# Devirtualized pseudocode — chain driver_140432048

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432048` |
| seed | `0x7e6c20181110e000` |
| insns_emulated | `3463` |
| expected_insns | `845` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2a5fbd4b36ee31b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 829 |
| raw mem_writes | 6231 |
| stmts after lifting | 2096 |
| constant-only writes before fold | 943 |
| constant-only writes after fold  | 943 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 431 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x6510870d6f1ebd3a
   rcx = 0x7ec2ce7a2ffb951
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x2a5fbd4b36ee31b2
```

## CSE common sub-expressions

```
    t1 = (v2994 + v2986)
    t2 = zext<?>(v3148)
    t3 = zext<?>(v3151)
    t4 = (v3122 * v3152)
    t5 = (v3140 + v3170)
    t6 = (v3191 - v3363)
    t7 = (v3363 + v2842)
    t8 = (v3394 + v3367)
    t9 = (v3933 ^ v3929)
   t10 = (v3935 * v3929)
   t11 = (v3946 >> 0x3c)
   t12 = (v3955 >> 0x20)
   t13 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t14 = (v3964 ^ v3942)
   t15 = (v3980 ^ v3978)
   t16 = (v3984 * v3978)
   t17 = (v3995 >> 0x3c)
   t18 = (v4004 >> 0x20)
   t19 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t20 = (v3971 * v3929)
   t21 = (v4013 ^ v3991)
   t22 = (v4024 * v3978)
   t23 = (v4031 ^ v4020)
   t24 = (v4044 ^ v4042)
   t25 = (v4046 * v4042)
   t26 = (v4057 >> 0x3c)
   t27 = (v4066 >> 0x20)
   t28 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t29 = (v4082 ^ v4035)
   t30 = (v4075 ^ v4053)
   t31 = (v4091 * v4042)
   t32 = (v4098 ^ v4020)
   t33 = (v4109 ^ v4102)
   t34 = concat(0x0, (0x1 & v3167))
   t35 = zext<?>(v4138)
   t36 = (v4129 * v4139)
   t37 = (v4111 | v4084)
   t38 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, (((v4161 == 1) ? 0x1 : 0x0) & 0x1))
   t40 = (v4185 ^ v4183)
   t41 = (v4187 * v4183)
   t42 = (v4198 >> 0x3c)
   t43 = (v4207 >> 0x20)
   t44 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t45 = (v4216 ^ v4194)
   t46 = (v4223 * v4183)
   t47 = (v4230 ^ v4020)
   t48 = (v4241 ^ v4234)
   t49 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t50 = (v4272 ^ v4270)
   t51 = (v4274 * v4270)
   t52 = (v4285 >> 0x3c)
   t53 = (v4294 >> 0x20)
   t54 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t55 = zext<?>(v4311)
   t56 = zext<?>(v4314)
   t57 = (v4303 ^ v4281)
   t58 = (v4333 * v4270)
   t59 = (v4340 ^ v4020)
   t60 = (v4366 ^ v4362)
   t61 = (v4368 * v4362)
   t62 = (v4379 >> 0x3c)
   t63 = (v4388 >> 0x20)
   t64 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t65 = (v4406 ^ v4404)
   t66 = (v4408 * v4404)
   t67 = (v4419 >> 0x3c)
   t68 = (v4428 >> 0x20)
   t69 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
   t70 = (v4397 ^ v4375)
   t71 = (v4444 * v4362)
   t72 = (v4437 ^ v4415)
   t73 = (v4455 * v4404)
   t74 = (v4462 ^ v4451)
   t75 = (v4473 ^ v4466)
   t76 = (v4484 ^ v4482)
   t77 = (v4486 * v4482)
   t78 = (v4497 >> 0x3c)
   t79 = (v4506 >> 0x20)
   t80 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t81 = (v4515 ^ v4493)
   t82 = (v4522 * v4482)
   t83 = (v4529 ^ v4451)
   t84 = (v4540 ^ v4533)
   t85 = (v4549 - v3921)
   t86 = (v4551 - v4152)
   t87 = (v4559 + v4567)
   t88 = (v4569 * v4315)
   t89 = (v4152 + v4577)
   t90 = (v4603 + v3921)
   t91 = (v4613 - v4605)
   t92 = (v4542 | v4475)
   t93 = concat(extract<63:8>(v4475), ((v4645 == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v4475), 0x0)
   t95 = (v4658 ^ v4656)
   t96 = (v4660 * v4656)
   t97 = (v4671 >> 0x3c)
   t98 = (v4691 >> 0x20)
   t99 = (v4693 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
  t100 = (v4700 ^ v4667)
  t101 = (v4707 * v4656)
  t102 = (v4714 ^ v4451)
  t103 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
  t104 = (v4364 ^ v4750)
  t105 = (v4752 * v4750)
  t106 = (v4763 >> 0x3c)
  t107 = (v4772 >> 0x20)
  t108 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
  t109 = (v4781 ^ v4759)
  t110 = (v4788 * v4750)
  t111 = (v4795 ^ v4451)
  t112 = (v4817 - v3921)
  t113 = (v4819 - v4152)
  t114 = (v4827 - v4577)
  t115 = (v4851 + v4843)
  t116 = (v4605 + v3199)
  t117 = (v4877 + v4869)
  t118 = zext<?>(v4914)
  t119 = zext<?>(v4917)
  t120 = zext<?>(v4927)
  t121 = zext<?>(v4930)
  t122 = zext<?>(v4938)
  t123 = zext<?>(v4947)
  t124 = zext<?>(v4956)
  t125 = zext<?>(v4964)
  t126 = zext<?>(v4973)
  t127 = zext<?>(v4982)
  t128 = zext<?>(v4991)
  t129 = (v4999 >> 0x16)
  t130 = zext<?>(v5008)
  t131 = zext<?>(v5011)
  t132 = (v5019 >> 0x15)
  t133 = zext<?>(v5028)
  t134 = concat(0x0, (((~(v5045) & ~(v5049)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5061)
  t136 = zext<?>(v5072)
  t137 = zext<?>(v5081)
  t138 = (v5082 << 0x16)
  t139 = (v4992 | v5092)
  t140 = zext<?>(v5106)
  t141 = (v5114 >> 0x2c)
  t142 = (v4912 >> 0x2b)
  t143 = zext<?>(v5130)
  t144 = zext<?>(v5138)
  t145 = zext<?>(v5153)
  t146 = concat(0x0, ((v5159 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5163)
  t148 = concat(0x0, (((~(v5180) & ~(v5184)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5188)
  t150 = zext<?>(v5196)
  t151 = zext<?>(v5212)
  t152 = zext<?>(v5221)
  t153 = zext<?>(v5230)
  t154 = (v5231 << 0x2c)
  t155 = (v5099 & v5246)
  t156 = (v5248 - v5255)
  t157 = (v5257 + v5239)
  t158 = (v5279 * v5277)
  t159 = (v5281 - v5273)
  t160 = (v5285 * v5293)
  t161 = (v5295 + v5273)
  t162 = (v5299 + v5255)
  t163 = -(v5299)
  t164 = (v5311 - v5309)
  t165 = (v5347 * v5384)
  t166 = (v5307 + v5386)
  t167 = (v5368 - v5386)
  t168 = (v5376 - v5386)
  t169 = (v5448 - v5450)
  t170 = concat(0x0, (0xf & v4137))
  t171 = (v5614 | v4156)
  t172 = concat(extract<63:8>(v5616), ((v5621 == 0) ? 0x1 : 0x0))
  t173 = concat(0x0, ((v5621 == 0) ? 0x1 : 0x0))
  t174 = zext<?>(v5637)
  t175 = zext<?>(v5641)
  t176 = zext<?>(v5644)
  t177 = (v5663 * v5652)
  t178 = (v5667 + v5661)
  t179 = (v5683 * v5679)
  t180 = concat(extract<63:8>(v5689), (extract<7:0>(v3151) ^ 0x1))
  t181 = zext<?>(v5699)
  t182 = (v5700 | v5704)
  t183 = (v5722 * v5681)
  t184 = (v5735 * v5729)
  t185 = (v5737 + v5685)
  t186 = (v5681 * v5733)
  t187 = (v5764 * v5729)
  t188 = (v5766 + v5760)
  t189 = zext<?>(v5793)
  t190 = zext<?>(v5801)
  t191 = zext<?>(v5825)
  t192 = (v5858 >> 0x16)
  t193 = zext<?>(v5867)
  t194 = zext<?>(v5870)
  t195 = concat(0x0, (((~(v5887) & ~(v5891)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v5904) & ~(v5908)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v5929)
  t198 = zext<?>(v5940)
  t199 = zext<?>(v5948)
  t200 = zext<?>(v5957)
  t201 = zext<?>(v5966)
  t202 = (v5958 << 0x16)
  t203 = (v6008 >> 0x2c)
  t204 = zext<?>(v6021)
  t205 = concat(0x0, (((~(v6038) & ~(v6042)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6046)
  t207 = concat(0x0, ((v6067 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6071)
  t209 = zext<?>(v6079)
  t210 = concat(0x0, (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6169)
  t212 = zext<?>(v6178)
  t213 = concat(0x0, ((v6199 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6203)
  t215 = zext<?>(v6211)
  t216 = zext<?>(v6219)
  t217 = zext<?>(v6230)
  t218 = zext<?>(v6239)
  t219 = zext<?>(v6248)
  t220 = (v6257 & v6259)
  t221 = (v6249 << 0x2c)
  t222 = (v6261 | v6268)
  t223 = (v5679 * v6275)
  t224 = (v6282 + v6286)
  t225 = (v6286 + v6275)
  t226 = (v6370 & 0xffffffffffffff00)
  t227 = (v6379 | v6372)
  t228 = (v6400 * v6398)
  t229 = (v6381 * v6428)
  t230 = (v6462 * v6368)
  t231 = (v6398 * v6368)
  t232 = (v6472 * v6368)
  t233 = (v6478 * v6368)
  t234 = (v6368 + v6454)
  t235 = (v6464 + v6454)
  t236 = (v6468 + v6454)
  t237 = (v6474 + v6454)
  t238 = (v6480 + v6454)
  t239 = (v6436 + v6526)
  t240 = (v6492 - v6526)
  t241 = (v6500 - v6526)
  t242 = (v6508 - v6526)
  t243 = (v6516 - v6526)
  t244 = (v6538 * v6570)
  t245 = (v6530 + v6572)
  t246 = (v6546 - v6572)
  t247 = (v6554 - v6572)
  t248 = (v6562 - v6572)
  t249 = (v6584 * v6608)
  t250 = (v6576 + v6610)
  t251 = (v6592 - v6610)
  t252 = (v6600 - v6610)
  t253 = (v6685 - v6275)
  t254 = (v6695 + v6275)
  t255 = (v6724 | v5704)
  t256 = (v6731 * v2996)
  t257 = (v6742 - v6738)
  t258 = (v6738 + v2900)
  t259 = (v6766 + v6758)
  t260 = (v6819 * v6720)
  t261 = (v6797 - v6821)
  t262 = (v6825 + v6833)
  t263 = (v6811 - v6821)
  t264 = (v6821 + v6807)
  t265 = (v6835 * v6608)
  t266 = (v6843 - v6859)
  t267 = (v6851 + v6859)
  t268 = (v6879 + v6871)
  t269 = (v6912 + v4799)
  t270 = (v6979 * v6720)
  t271 = (v6969 - v6981)
  t272 = (v6993 * v6985)
  t273 = (v6985 - v6995)
  t274 = (v7009 + v6999)
  t275 = (v7023 + v6977)
  t276 = (v7051 + v6981)
  t277 = (v7059 + v7007)
  t278 = (v7091 + v7083)
  t279 = (v7093 + v4891)
  t280 = (v7263 * v7261)
  t281 = (v7269 >> 0x20)
  t282 = (v7278 >> 0x3c)
  t283 = (v7271 >> (zext<64>(extract<7:0>(v7280)) & 0x3f))
  t284 = (v7287 ^ v7265)
  t285 = (v7294 * v7261)
  t286 = (v7301 ^ v7259)
  t287 = (v7312 * v7305)
  t288 = (v7318 ^ v7259)
  t289 = (v7320 ^ v7314)
  t290 = (v7334 * v7305)
  t291 = (v7340 ^ v7336)
  t292 = (v7349 * v7305)
  t293 = (v7355 - v7351)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2051)
  t330 = extract<55:48>(v2051)
  t331 = extract<47:40>(v2051)
  t332 = extract<39:32>(v2051)
  t333 = extract<31:24>(v2051)
  t334 = extract<23:16>(v2051)
  t335 = extract<15:8>(v2051)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2403)
  t358 = extract<55:48>(v2403)
  t359 = extract<47:40>(v2403)
  t360 = extract<39:32>(v2403)
  t361 = extract<31:24>(v2403)
  t362 = extract<23:16>(v2403)
  t363 = extract<15:8>(v2403)
  t364 = extract<63:56>(v2059)
  t365 = extract<55:48>(v2059)
  t366 = extract<47:40>(v2059)
  t367 = extract<39:32>(v2059)
  t368 = extract<31:24>(v2059)
  t369 = extract<23:16>(v2059)
  t370 = extract<15:8>(v2059)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<63:56>(v2996)
  t379 = extract<55:48>(v2996)
  t380 = extract<47:40>(v2996)
  t381 = extract<39:32>(v2996)
  t382 = extract<31:24>(v2996)
  t383 = extract<23:16>(v2996)
  t384 = extract<15:8>(v2996)
  t385 = extract<31:0>(v2057)
  t386 = (v3148 >> 0x1f)
  t387 = extract<63:56>(v3152)
  t388 = extract<55:48>(v3152)
  t389 = extract<47:40>(v3152)
  t390 = extract<39:32>(v3152)
  t391 = extract<31:24>(v3151)
  t392 = extract<23:16>(v3151)
  t393 = extract<15:8>(v3151)
  t394 = extract<63:56>(v3212)
  t395 = extract<55:48>(v3212)
  t396 = extract<47:40>(v3212)
  t397 = extract<39:32>(v3212)
  t398 = extract<31:24>(v3212)
  t399 = extract<23:16>(v3212)
  t400 = extract<15:8>(v3212)
  t401 = extract<63:56>(v3225)
  t402 = extract<55:48>(v3225)
  t403 = extract<47:40>(v3225)
  t404 = extract<39:32>(v3225)
  t405 = extract<31:24>(v3225)
  t406 = extract<23:16>(v3225)
  t407 = extract<15:8>(v3225)
  t408 = extract<63:56>(v3238)
  t409 = extract<55:48>(v3238)
  t410 = extract<47:40>(v3238)
  t411 = extract<39:32>(v3238)
  t412 = extract<31:24>(v3238)
  t413 = extract<23:16>(v3238)
  t414 = extract<15:8>(v3238)
  t415 = extract<63:56>(v3251)
  t416 = extract<55:48>(v3251)
  t417 = extract<47:40>(v3251)
  t418 = extract<39:32>(v3251)
  t419 = extract<31:24>(v3251)
  t420 = extract<23:16>(v3251)
  t421 = extract<15:8>(v3251)
  t422 = extract<63:56>(v3264)
  t423 = extract<55:48>(v3264)
  t424 = extract<47:40>(v3264)
  t425 = extract<39:32>(v3264)
  t426 = extract<31:24>(v3264)
  t427 = extract<23:16>(v3264)
  t428 = extract<15:8>(v3264)
  t429 = extract<63:56>(v3279)
  t430 = extract<55:48>(v3279)
  t431 = extract<47:40>(v3279)
  t432 = extract<39:32>(v3279)
  t433 = extract<31:24>(v3279)
  t434 = extract<23:16>(v3279)
  t435 = extract<15:8>(v3279)
  t436 = extract<63:56>(v3292)
  t437 = extract<55:48>(v3292)
  t438 = extract<47:40>(v3292)
  t439 = extract<39:32>(v3292)
  t440 = extract<31:24>(v3292)
  t441 = extract<23:16>(v3292)
  t442 = extract<15:8>(v3292)
  t443 = extract<63:56>(v3305)
  t444 = extract<55:48>(v3305)
  t445 = extract<47:40>(v3305)
  t446 = extract<39:32>(v3305)
  t447 = extract<31:24>(v3305)
  t448 = extract<23:16>(v3305)
  t449 = extract<15:8>(v3305)
  t450 = extract<63:56>(v3375)
  t451 = extract<55:48>(v3375)
  t452 = extract<47:40>(v3375)
  t453 = extract<39:32>(v3375)
  t454 = extract<31:24>(v3375)
  t455 = extract<23:16>(v3375)
  t456 = extract<15:8>(v3375)
  t457 = (0x1 & v3167)
  t458 = zext<?>(v4137)
  t459 = extract<63:56>(v4139)
  t460 = extract<55:48>(v4139)
  t461 = extract<47:40>(v4139)
  t462 = extract<39:32>(v4139)
  t463 = extract<31:24>(v4138)
  t464 = extract<23:16>(v4138)
  t465 = extract<15:8>(v4138)
  t466 = extract<63:56>(v4156)
  t467 = extract<55:48>(v4156)
  t468 = extract<47:40>(v4156)
  t469 = extract<39:32>(v4156)
  t470 = extract<31:24>(v4156)
  t471 = extract<23:16>(v4156)
  t472 = extract<15:8>(v4156)
  t473 = extract<63:56>(v4250)
  t474 = extract<55:48>(v4250)
  t475 = extract<47:40>(v4250)
  t476 = extract<39:32>(v4250)
  t477 = extract<31:24>(v4250)
  t478 = extract<23:16>(v4250)
  t479 = extract<15:8>(v4250)
  t480 = (((v4161 == 1) ? 0x1 : 0x0) & 0x1)
  t481 = zext<?>(v4310)
  t482 = (extract<31:0>(v4268) & v4311)
  t483 = extract<63:56>(v4315)
  t484 = extract<55:48>(v4315)
  t485 = extract<47:40>(v4315)
  t486 = extract<39:32>(v4315)
  t487 = extract<31:24>(v4314)
  t488 = extract<23:16>(v4314)
  t489 = extract<15:8>(v4314)
  t490 = extract<63:56>(v4344)
  t491 = extract<55:48>(v4344)
  t492 = extract<47:40>(v4344)
  t493 = extract<39:32>(v4344)
  t494 = extract<31:24>(v4344)
  t495 = extract<23:16>(v4344)
  t496 = extract<15:8>(v4344)
  t497 = (v4718 - v4725)
  t498 = extract<63:56>(v4799)
  t499 = extract<55:48>(v4799)
  t500 = extract<47:40>(v4799)
  t501 = extract<39:32>(v4799)
  t502 = extract<31:24>(v4799)
  t503 = extract<23:16>(v4799)
  t504 = extract<15:8>(v4799)
  t505 = extract<63:56>(v4891)
  t506 = extract<55:48>(v4891)
  t507 = extract<47:40>(v4891)
  t508 = extract<39:32>(v4891)
  t509 = extract<31:24>(v4891)
  t510 = extract<23:16>(v4891)
  t511 = extract<15:8>(v4891)
  t512 = extract<31:0>(v4912)
  t513 = (v4914 & 0x3fffff)
  t514 = (v4927 & 0xa5e52)
  t515 = (v4930 + v4930)
  t516 = (0xa5e52 + extract<31:0>(v4912))
  t517 = (v4947 & 0x3fffff)
  t518 = -(v4938)
  t519 = (v4964 + extract<31:0>(v4912))
  t520 = (v4973 + 0xa5e52)
  t521 = (v4982 & 0x3fffff)
  t522 = extract<31:0>(v5001)
  t523 = (v5008 & 0x3fffff)
  t524 = (extract<31:0>(v5021) & 0x77260)
  t525 = (v4991 - v4956)
  t526 = (v4956 - v4917)
  t527 = ((extract<31:0>(v5001) + 0x3b930) + zext<?>(v5055))
  t528 = (v5061 - v5028)
  t529 = (v5072 - extract<31:0>(v5051))
  t530 = (v5081 & 0x3fffff)
  t531 = (extract<31:0>(v5123) & 0xf92de)
  t532 = (v5061 & 0x3fffff)
  t533 = (v5028 | extract<31:0>(v5051))
  t534 = (extract<31:0>(v5161) & extract<31:0>(v5051))
  t535 = (v5106 - v5138)
  t536 = (extract<31:0>(v5186) | v5163)
  t537 = (v5188 | v5130)
  t538 = (v5138 - v5011)
  t539 = (extract<31:0>(v5116) + zext<?>(v5206))
  t540 = (v5212 - v5196)
  t541 = (v5221 + 0xfc96f)
  t542 = extract<63:56>(v5484)
  t543 = extract<55:48>(v5484)
  t544 = extract<47:40>(v5484)
  t545 = extract<39:32>(v5484)
  t546 = extract<31:24>(v5484)
  t547 = extract<23:16>(v5484)
  t548 = extract<15:8>(v5484)
  t549 = extract<63:56>(v5570)
  t550 = extract<55:48>(v5570)
  t551 = extract<47:40>(v5570)
  t552 = extract<39:32>(v5570)
  t553 = extract<31:24>(v5570)
  t554 = extract<23:16>(v5570)
  t555 = extract<15:8>(v5570)
  t556 = (0xf & v4137)
  t557 = zext<?>(v5636)
  t558 = ((v5621 == 0) ? 0x1 : 0x0)
  t559 = zext<?>(v5640)
  t560 = (v5641 & v5637)
  t561 = (extract<7:0>(v3151) ^ 0x1)
  t562 = zext<?>(v5698)
  t563 = extract<63:56>(v5704)
  t564 = extract<55:48>(v5704)
  t565 = extract<47:40>(v5704)
  t566 = extract<39:32>(v5704)
  t567 = extract<63:56>(v5741)
  t568 = extract<55:48>(v5741)
  t569 = extract<47:40>(v5741)
  t570 = extract<39:32>(v5741)
  t571 = extract<31:24>(v5741)
  t572 = extract<23:16>(v5741)
  t573 = extract<15:8>(v5741)
  t574 = extract<63:56>(v5770)
  t575 = extract<55:48>(v5770)
  t576 = extract<47:40>(v5770)
  t577 = extract<39:32>(v5770)
  t578 = extract<31:24>(v5770)
  t579 = extract<23:16>(v5770)
  t580 = extract<15:8>(v5770)
  t581 = extract<31:0>(v5791)
  t582 = (v5801 & 0x3fffff)
  t583 = extract<31:0>(v5860)
  t584 = -(v5825)
  t585 = (v5867 + extract<31:0>(v5893))
  t586 = (v5929 & 0x3fffff)
  t587 = (v5929 - v5870)
  t588 = (v5948 - extract<31:0>(v5910))
  t589 = (0x3fffff & v5957)
  t590 = extract<63:56>(v5981)
  t591 = extract<55:48>(v5981)
  t592 = extract<47:40>(v5981)
  t593 = extract<39:32>(v5981)
  t594 = extract<31:24>(v5981)
  t595 = extract<23:16>(v5981)
  t596 = extract<15:8>(v5981)
  t597 = extract<31:0>(v6010)
  t598 = -(v5940)
  t599 = (extract<31:0>(v5860) + extract<31:0>(v5893))
  t600 = (v6046 & 0x3fffff)
  t601 = (extract<31:0>(v6069) & extract<31:0>(v5893))
  t602 = (v6071 | extract<31:0>(v6044))
  t603 = (v5966 - v5940)
  t604 = extract<63:56>(v6104)
  t605 = extract<55:48>(v6104)
  t606 = extract<47:40>(v6104)
  t607 = extract<39:32>(v6104)
  t608 = extract<31:24>(v6104)
  t609 = extract<23:16>(v6104)
  t610 = extract<15:8>(v6104)
  t611 = extract<63:56>(v5440)
  t612 = extract<55:48>(v5440)
  t613 = extract<47:40>(v5440)
  t614 = extract<39:32>(v5440)
  t615 = extract<31:24>(v5440)
  t616 = extract<23:16>(v5440)
  t617 = extract<15:8>(v5440)
  t618 = extract<63:56>(v6128)
  t619 = extract<55:48>(v6128)
  t620 = extract<47:40>(v6128)
  t621 = extract<39:32>(v6128)
  t622 = extract<31:24>(v6128)
  t623 = extract<23:16>(v6128)
  t624 = extract<15:8>(v6128)
  t625 = extract<63:56>(v6141)
  t626 = extract<55:48>(v6141)
  t627 = extract<47:40>(v6141)
  t628 = extract<39:32>(v6141)
  t629 = extract<31:24>(v6141)
  t630 = extract<23:16>(v6141)
  t631 = extract<15:8>(v6141)
  t632 = extract<63:56>(v5671)
  t633 = extract<55:48>(v5671)
  t634 = extract<47:40>(v5671)
  t635 = extract<39:32>(v5671)
  t636 = extract<31:24>(v5671)
  t637 = extract<23:16>(v5671)
  t638 = extract<15:8>(v5671)
  t639 = (v5870 + extract<31:0>(v5910))
  t640 = -(v6169)
  t641 = (v6178 & 0x3fffff)
  t642 = (extract<31:0>(v6201) & extract<31:0>(v5910))
  t643 = (v6203 | extract<31:0>(v6154))
  t644 = (v6211 + v6021)
  t645 = (v6230 + v6079)
  t646 = (v6239 - v6219)
  t647 = extract<63:56>(v6332)
  t648 = extract<55:48>(v6332)
  t649 = extract<47:40>(v6332)
  t650 = extract<39:32>(v6332)
  t651 = extract<31:24>(v6332)
  t652 = extract<23:16>(v6332)
  t653 = extract<15:8>(v6332)
  t654 = extract<63:56>(v6664)
  t655 = extract<55:48>(v6664)
  t656 = extract<47:40>(v6664)
  t657 = extract<39:32>(v6664)
  t658 = extract<31:24>(v6664)
  t659 = extract<23:16>(v6664)
  t660 = extract<15:8>(v6664)
  t661 = extract<63:56>(v6699)
  t662 = extract<55:48>(v6699)
  t663 = extract<47:40>(v6699)
  t664 = extract<39:32>(v6699)
  t665 = extract<31:24>(v6699)
  t666 = extract<23:16>(v6699)
  t667 = extract<15:8>(v6699)
  t668 = extract<63:56>(v6776)
  t669 = extract<55:48>(v6776)
  t670 = extract<47:40>(v6776)
  t671 = extract<39:32>(v6776)
  t672 = extract<31:24>(v6776)
  t673 = extract<23:16>(v6776)
  t674 = extract<15:8>(v6776)
  t675 = extract<63:56>(v6893)
  t676 = extract<55:48>(v6893)
  t677 = extract<47:40>(v6893)
  t678 = extract<39:32>(v6893)
  t679 = extract<31:24>(v6893)
  t680 = extract<23:16>(v6893)
  t681 = extract<15:8>(v6893)
  t682 = extract<63:56>(v7155)
  t683 = extract<55:48>(v7155)
  t684 = extract<47:40>(v7155)
  t685 = extract<39:32>(v7155)
  t686 = extract<31:24>(v7155)
  t687 = extract<23:16>(v7155)
  t688 = extract<15:8>(v7155)
  t689 = extract<63:56>(v7187)
  t690 = extract<55:48>(v7187)
  t691 = extract<47:40>(v7187)
  t692 = extract<39:32>(v7187)
  t693 = extract<31:24>(v7187)
  t694 = extract<23:16>(v7187)
  t695 = extract<15:8>(v7187)
  t696 = extract<63:56>(v7185)
  t697 = extract<55:48>(v7185)
  t698 = extract<47:40>(v7185)
  t699 = extract<39:32>(v7185)
  t700 = extract<31:24>(v7185)
  t701 = extract<23:16>(v7185)
  t702 = extract<15:8>(v7185)
  t703 = extract<7:0>(v7351)
  t704 = (0x2 * extract<7:0>(v7351))
  t705 = (0x3 * extract<7:0>(v7351))
  t706 = (0x4 * extract<7:0>(v7351))
  t707 = (0x5 * extract<7:0>(v7351))
  t708 = (0x6 * extract<7:0>(v7351))
  t709 = (0x7 * extract<7:0>(v7351))
  t710 = (0x8 * extract<7:0>(v7351))
  t711 = (0x9 * extract<7:0>(v7351))
  t712 = (0xa * extract<7:0>(v7351))
  t713 = (0xb * extract<7:0>(v7351))
  t714 = (0xc * extract<7:0>(v7351))
  t715 = (0xd * extract<7:0>(v7351))
  t716 = (0xe * extract<7:0>(v7351))
  t717 = (0xf * extract<7:0>(v7351))
  t718 = (0x10 * extract<7:0>(v7351))
  t719 = (0x11 * extract<7:0>(v7351))
  t720 = (0x12 * extract<7:0>(v7351))
  t721 = (0x13 * extract<7:0>(v7351))
  t722 = (0x14 * extract<7:0>(v7351))
  t723 = (0x15 * extract<7:0>(v7351))
  t724 = (0x16 * extract<7:0>(v7351))
  t725 = (0x17 * extract<7:0>(v7351))
  t726 = (0x18 * extract<7:0>(v7351))
  t727 = (0x19 * extract<7:0>(v7351))
  t728 = (0x1a * extract<7:0>(v7351))
  t729 = (0x1b * extract<7:0>(v7351))
  t730 = (0x1c * extract<7:0>(v7351))
  t731 = (0x1d * extract<7:0>(v7351))
  t732 = (0x1e * extract<7:0>(v7351))
  t733 = (0x1f * extract<7:0>(v7351))
  t734 = (0x20 * extract<7:0>(v7351))
  t735 = (0x21 * extract<7:0>(v7351))
  t736 = (0x22 * extract<7:0>(v7351))
  t737 = (0x23 * extract<7:0>(v7351))
  t738 = (0x24 * extract<7:0>(v7351))
  t739 = (0x25 * extract<7:0>(v7351))
  t740 = (0x26 * extract<7:0>(v7351))
  t741 = (0x27 * extract<7:0>(v7351))
  t742 = (0x28 * extract<7:0>(v7351))
  t743 = (0x29 * extract<7:0>(v7351))
  t744 = (0x2a * extract<7:0>(v7351))
  t745 = (0x2b * extract<7:0>(v7351))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140013ac3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141277f7b: mov rbp, rsp
    rbp = v2770;

    // 0x141277f85: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141277f8d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141277f9c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141277fd0: mov rax, rcx
    rax = v2792;

    // 0x141277fd3: mov rbx, rcx
    rbx = v2792;

    // 0x14127800b: mov r11, rsi
    r11 = v2900;

    // 0x141278015: mov rsi, r8
    rsi = v2794;

    // 0x141278062: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14127806a: add r10, rsi
    r10 = t1;

    // 0x141278074: mov r13, rsi
    r13 = v2986;

    // 0x1412780e7: mov r10d, dword ptr [r12 + 0x120]
    r10 = t2;

    // 0x1412780ef: shr r10d, 0x1f
    r10 = t3;

    // 0x1412780f7: imul rbx, r10
    rbx = t4;

    // 0x1412780fb: add rcx, rbx
    rcx = t5;

    // 0x14127810e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141278119: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141278122: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14127812e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141278137: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141278146: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141278155: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14127815d: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x14127816c: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141278178: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141278197: add r13, qword ptr [r8 + r15]
    r13 = v3015;

    // 0x1412781a2: imul rcx, rsi
    rcx = v3174;

    // 0x1412781a6: sub r10, rcx
    r10 = t6;

    // 0x1412781a9: add rcx, r15
    rcx = t7;

    // 0x1412781ba: add rcx, r10
    rcx = t8;

    // 0x1412781bd: mov rbx, rcx
    rbx = v3396;

    // 0x1412781ca: mov rdi, rdx
    rdi = v2807;

    // 0x1412781dd: mov r14, rdi
    r14 = v3408;

    // 0x141278208: mov r15, qword ptr [rbp - 8]
    r15 = v2840;

    // 0x141278210: add rdx, r8
    rdx = v3467;

    // 0x141278224: mov r9, rax
    r9 = v3277;

    // 0x141278227: xor r9, r8
    r9 = v3500;

    // 0x14127822e: mov rcx, r9
    rcx = v3511;

    // 0x141278235: mov rdi, r9
    rdi = v3511;

    // 0x141278249: mov r11, rax
    r11 = v3277;

    // 0x14127824c: xor r11, r10
    r11 = v3540;

    // 0x141278253: mov rcx, r11
    rcx = v3551;

    // 0x14127825a: mov rdx, r11
    rdx = v3551;

    // 0x14127827c: mov r10, rax
    r10 = v3277;

    // 0x14127827f: xor r10, r9
    r10 = v3602;

    // 0x141278286: mov rcx, r10
    rcx = v3613;

    // 0x14127828d: mov r8, r10
    r8 = v3613;

    // 0x1412782ab: mov r10, rax
    r10 = v3277;

    // 0x1412782ae: xor r10, r9
    r10 = v3660;

    // 0x1412782b5: mov rcx, r10
    rcx = v3671;

    // 0x1412782bc: mov r11, r10
    r11 = v3671;

    // 0x14127831e: xor rax, r9
    rax = v3795;

    // 0x141278325: mov rcx, rax
    rcx = v3804;

    // 0x14127832c: mov r10, rax
    r10 = v3804;

    // 0x141278378: sub rax, r8
    rax = v3907;

    // 0x14127837b: imul rax, rcx
    rax = v3909;

    // 0x14127837f: add rax, r8
    rax = v3917;

    // 0x14127838c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3305;

    // 0x141278390: mov r9, rdi
    r9 = v3931;

    // 0x141278393: xor r9, rdx
    r9 = t9;

    // 0x141278396: imul r9, rdx
    r9 = t10;

    // 0x14127839a: mov rcx, r9
    rcx = v3942;

    // 0x14127839d: shr rcx, 0x3c
    rcx = t11;

    // 0x1412783a1: mov r8, r9
    r8 = v3942;

    // 0x1412783a4: shr r8, 0x20
    r8 = t12;

    // 0x1412783a8: shr r8, cl
    r8 = t13;

    // 0x1412783ab: xor r8, r9
    r8 = t14;

    // 0x1412783b8: mov r11, rdi
    r11 = v3931;

    // 0x1412783bb: mov r15, rdi
    r15 = v3931;

    // 0x1412783be: xor r11, r10
    r11 = t15;

    // 0x1412783c1: imul r11, r10
    r11 = t16;

    // 0x1412783c5: mov rcx, r11
    rcx = v3991;

    // 0x1412783c8: shr rcx, 0x3c
    rcx = t17;

    // 0x1412783cc: mov r9, r11
    r9 = v3991;

    // 0x1412783cf: shr r9, 0x20
    r9 = t18;

    // 0x1412783d3: shr r9, cl
    r9 = t19;

    // 0x1412783d6: imul r8, rdx
    r8 = t20;

    // 0x1412783da: xor r9, r11
    r9 = t21;

    // 0x1412783dd: imul r9, r10
    r9 = t22;

    // 0x1412783e1: xor r9, r8
    r9 = t23;

    // 0x1412783ee: mov r10, rdi
    r10 = v3931;

    // 0x1412783f1: xor r10, rdx
    r10 = t24;

    // 0x1412783f4: imul r10, rdx
    r10 = t25;

    // 0x1412783f8: mov rcx, r10
    rcx = v4053;

    // 0x1412783fb: shr rcx, 0x3c
    rcx = t26;

    // 0x1412783ff: mov r11, r10
    r11 = v4053;

    // 0x141278402: shr r11, 0x20
    r11 = t27;

    // 0x141278406: shr r11, cl
    r11 = t28;

    // 0x141278413: xor rcx, r9
    rcx = t29;

    // 0x141278416: xor r11, r10
    r11 = t30;

    // 0x141278419: imul r11, rdx
    r11 = t31;

    // 0x14127841d: xor r11, r8
    r11 = t32;

    // 0x14127842a: xor r9, r11
    r9 = t33;

    // 0x14127842f: and bl, byte ptr [rbp - 0x10]
    rbx = t34;

    // 0x14127843f: movzx edx, bl
    rdx = t35;

    // 0x141278446: imul r14, rdx
    r14 = t36;

    // 0x14127844a: or r9, rcx
    r9 = t37;

    // 0x141278454: sete bl
    rbx = t38;

    // 0x141278457: and bl, sil
    rbx = t39;

    // 0x141278464: mov r9, rdi
    r9 = v3931;

    // 0x141278467: xor r9, rsi
    r9 = t40;

    // 0x14127846a: imul r9, rsi
    r9 = t41;

    // 0x14127846e: mov rcx, r9
    rcx = v4194;

    // 0x141278471: shr rcx, 0x3c
    rcx = t42;

    // 0x141278475: mov r10, r9
    r10 = v4194;

    // 0x141278478: shr r10, 0x20
    r10 = t43;

    // 0x14127847c: shr r10, cl
    r10 = t44;

    // 0x14127847f: xor r10, r9
    r10 = t45;

    // 0x141278482: imul r10, rsi
    r10 = t46;

    // 0x141278486: xor r10, r8
    r10 = t47;

    // 0x141278496: xor rsi, r10
    rsi = t48;

    // 0x1412784a0: sete r13b
    r13 = t49;

    // 0x1412784ae: mov r9, rdi
    r9 = v3931;

    // 0x1412784b1: xor r9, rsi
    r9 = t50;

    // 0x1412784b4: imul r9, rsi
    r9 = t51;

    // 0x1412784b8: mov rcx, r9
    rcx = v4281;

    // 0x1412784bb: shr rcx, 0x3c
    rcx = t52;

    // 0x1412784bf: mov rdi, r9
    rdi = v4281;

    // 0x1412784c2: shr rdi, 0x20
    rdi = t53;

    // 0x1412784c6: shr rdi, cl
    rdi = t54;

    // 0x1412784c9: movzx ecx, bl
    rcx = t55;

    // 0x1412784cc: and r13d, ecx
    r13 = t56;

    // 0x1412784d3: xor rdi, r9
    rdi = t57;

    // 0x1412784d6: imul rdi, rsi
    rdi = t58;

    // 0x1412784da: xor rdi, r8
    rdi = t59;

    // 0x1412784ee: mov rdx, r15
    rdx = v3982;

    // 0x1412784f1: mov r9, r15
    r9 = v3982;

    // 0x1412784f4: xor r9, r8
    r9 = t60;

    // 0x1412784f7: imul r9, r8
    r9 = t61;

    // 0x1412784fb: mov rcx, r9
    rcx = v4375;

    // 0x1412784fe: shr rcx, 0x3c
    rcx = t62;

    // 0x141278502: mov rsi, r9
    rsi = v4375;

    // 0x141278505: shr rsi, 0x20
    rsi = t63;

    // 0x141278509: shr rsi, cl
    rsi = t64;

    // 0x141278516: mov r11, r15
    r11 = v3982;

    // 0x141278519: xor r11, r10
    r11 = t65;

    // 0x14127851c: imul r11, r10
    r11 = t66;

    // 0x141278520: mov rcx, r11
    rcx = v4415;

    // 0x141278523: shr rcx, 0x3c
    rcx = t67;

    // 0x141278527: mov rbx, r11
    rbx = v4415;

    // 0x14127852a: shr rbx, 0x20
    rbx = t68;

    // 0x14127852e: shr rbx, cl
    rbx = t69;

    // 0x141278531: xor rsi, r9
    rsi = t70;

    // 0x141278534: imul rsi, r8
    rsi = t71;

    // 0x141278538: xor rbx, r11
    rbx = t72;

    // 0x14127853b: imul rbx, r10
    rbx = t73;

    // 0x14127853f: xor rbx, rsi
    rbx = t74;

    // 0x14127854c: xor r10, rbx
    r10 = t75;

    // 0x141278559: mov r9, r15
    r9 = v3982;

    // 0x14127855c: xor r9, r8
    r9 = t76;

    // 0x14127855f: imul r9, r8
    r9 = t77;

    // 0x141278563: mov rcx, r9
    rcx = v4493;

    // 0x141278566: shr rcx, 0x3c
    rcx = t78;

    // 0x14127856a: mov r11, r9
    r11 = v4493;

    // 0x14127856d: shr r11, 0x20
    r11 = t79;

    // 0x141278571: shr r11, cl
    r11 = t80;

    // 0x141278574: xor r11, r9
    r11 = t81;

    // 0x141278577: imul r11, r8
    r11 = t82;

    // 0x14127857b: xor r11, rsi
    r11 = t83;

    // 0x141278588: xor rcx, r11
    rcx = t84;

    // 0x14127858b: mov rbx, rdi
    rbx = v4344;

    // 0x14127858e: sub rbx, rax
    rbx = t85;

    // 0x141278591: sub rbx, r14
    rbx = t86;

    // 0x14127859e: add rbx, rdi
    rbx = t87;

    // 0x1412785a1: imul rbx, r13
    rbx = t88;

    // 0x1412785a5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3408;

    // 0x1412785b3: mov r9, qword ptr [rbp - 8]
    r9 = v2840;

    // 0x1412785ba: lea r8, [r14 + rbx]
    r8 = t89;

    // 0x1412785be: add r8, rax
    r8 = t90;

    // 0x1412785cb: sub r15, r8
    r15 = t91;

    // 0x1412785da: or rcx, r10
    rcx = t92;

    // 0x1412785dd: sete r10b
    r10 = t93;

    // 0x1412785e1: and r10b, r9b
    r10 = t94;

    // 0x1412785ee: mov r11, rdx
    r11 = v4364;

    // 0x1412785f1: xor r11, rdi
    r11 = t95;

    // 0x1412785f4: imul r11, rdi
    r11 = t96;

    // 0x1412785f8: mov rcx, r11
    rcx = v4667;

    // 0x1412785fb: shr rcx, 0x3c
    rcx = t97;

    // 0x141278606: mov r12, r11
    r12 = v4667;

    // 0x141278609: shr r12, 0x20
    r12 = t98;

    // 0x14127860d: shr r12, cl
    r12 = t99;

    // 0x141278610: xor r12, r11
    r12 = t100;

    // 0x141278613: imul r12, rdi
    r12 = t101;

    // 0x141278617: xor r12, rsi
    r12 = t102;

    // 0x14127862c: sete dil
    rdi = t103;

    // 0x141278636: mov r12, rdi
    r12 = v4741;

    // 0x141278643: xor rdx, rdi
    rdx = t104;

    // 0x141278646: imul rdx, rdi
    rdx = t105;

    // 0x14127864a: mov rcx, rdx
    rcx = v4759;

    // 0x14127864d: shr rcx, 0x3c
    rcx = t106;

    // 0x141278651: mov r9, rdx
    r9 = v4759;

    // 0x141278654: shr r9, 0x20
    r9 = t107;

    // 0x141278658: shr r9, cl
    r9 = t108;

    // 0x14127865b: xor r9, rdx
    r9 = t109;

    // 0x14127865e: imul r9, rdi
    r9 = t110;

    // 0x141278662: xor r9, rsi
    r9 = t111;

    // 0x14127866c: mov rcx, r9
    rcx = v4799;

    // 0x14127866f: sub rcx, rax
    rcx = t112;

    // 0x141278672: sub rcx, r14
    rcx = t113;

    // 0x141278675: sub rcx, rbx
    rcx = t114;

    // 0x141278678: sub rcx, r15
    rcx = v4835;

    // 0x141278685: add rax, rcx
    rax = t115;

    // 0x141278688: add r8, qword ptr [rbp - 0xa8]
    r8 = t116;

    // 0x14127868f: add r8, r15
    r8 = v4861;

    // 0x14127869c: add rcx, r8
    rcx = t117;

    // 0x1412786a3: add rcx, rax
    rcx = v4879;

    // 0x1412786b0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3251;

    // 0x1412786b7: mov esi, r9d
    rsi = t118;

    // 0x1412786ba: and esi, r10d
    rsi = t119;

    // 0x1412786c3: mov eax, r9d
    rax = t120;

    // 0x1412786c6: and eax, r8d
    rax = t121;

    // 0x1412786c9: add eax, eax
    rax = t122;

    // 0x1412786cb: add r8d, r9d
    r8 = t123;

    // 0x1412786ce: and r8d, r10d
    r8 = t124;

    // 0x1412786d1: neg eax
    rax = t125;

    // 0x1412786d3: add eax, r9d
    rax = t126;

    // 0x1412786d6: add eax, 0xa5e52
    rax = t127;

    // 0x1412786db: and eax, r10d
    rax = t128;

    // 0x1412786de: mov rcx, r9
    rcx = v4912;

    // 0x1412786e1: shr rcx, 0x16
    rcx = t129;

    // 0x1412786e5: mov edx, ecx
    rdx = t130;

    // 0x1412786e7: and edx, r10d
    rdx = t131;

    // 0x1412786ea: mov rdi, r9
    rdi = v4912;

    // 0x1412786ed: shr rdi, 0x15
    rdi = t132;

    // 0x1412786f1: and edi, 0x77260
    rdi = t133;

    // 0x1412786fc: seta bl
    rbx = t134;

    // 0x141278702: adc ecx, 0x3b930
    rcx = t135;

    // 0x141278708: mov esi, ecx
    rsi = t135;

    // 0x14127870a: sub esi, edi
    rsi = t136;

    // 0x14127870c: sub esi, ebx
    rsi = t137;

    // 0x14127870e: mov r8d, esi
    r8 = t137;

    // 0x141278711: shl rsi, 0x16
    rsi = t138;

    // 0x141278715: or rax, rsi
    rax = t139;

    // 0x141278718: and r8d, r10d
    r8 = t140;

    // 0x14127871b: mov rsi, r9
    rsi = v4912;

    // 0x14127871e: shr rsi, 0x2c
    rsi = t141;

    // 0x141278722: shr r9, 0x2b
    r9 = t142;

    // 0x141278726: and r9d, 0xf92de
    r9 = t143;

    // 0x14127872d: and ecx, r10d
    rcx = t144;

    // 0x141278733: or edi, ebx
    rdi = t145;

    // 0x141278735: sete r10b
    r10 = t146;

    // 0x141278739: and r10d, ebx
    r10 = t147;

    // 0x141278741: seta dil
    rdi = t148;

    // 0x141278745: or edi, r10d
    rdi = t149;

    // 0x141278748: or edi, r9d
    rdi = t150;

    // 0x14127874d: adc esi, 0
    rsi = t151;

    // 0x141278750: sub esi, edi
    rsi = t152;

    // 0x141278752: add esi, 0xfc96f
    rsi = t153;

    // 0x141278758: shl rsi, 0x2c
    rsi = t154;

    // 0x141278766: and rax, rcx
    rax = t155;

    // 0x141278769: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3212;

    // 0x14127876d: sub rax, rcx
    rax = t156;

    // 0x141278770: add rax, rsi
    rax = t157;

    // 0x141278773: imul rax, qword ptr [rbp - 0x98]
    rax = v5265;

    // 0x141278785: mov rdx, rcx
    rdx = v5255;

    // 0x141278788: imul rdx, r14
    rdx = t158;

    // 0x14127878c: sub rdx, rax
    rdx = t159;

    // 0x14127878f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4139;

    // 0x141278793: imul rdx, rdi
    rdx = t160;

    // 0x141278797: add rdx, rax
    rdx = t161;

    // 0x14127879a: lea rax, [rdx + rcx]
    rax = t162;

    // 0x14127879e: mov r8, rcx
    r8 = v5255;

    // 0x1412787a1: neg rdx
    rdx = t163;

    // 0x1412787a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3408;

    // 0x1412787ae: mov r15, qword ptr [rbp - 0x90]
    r15 = v3331;

    // 0x1412787b5: mov rsi, r15
    rsi = v5336;

    // 0x1412787bb: mov rcx, rdx
    rcx = v5311;

    // 0x1412787be: sub rdx, r8
    rdx = t164;

    // 0x1412787c8: add rsi, rdx
    rsi = v5349;

    // 0x1412787cb: add r14, rdx
    r14 = v5349;

    // 0x1412787ce: mov r10, qword ptr [rbp - 0x70]
    r10 = v4315;

    // 0x1412787d2: imul rcx, r10
    rcx = t165;

    // 0x1412787d6: add rax, rcx
    rax = t166;

    // 0x1412787d9: sub rsi, rcx
    rsi = t167;

    // 0x1412787dc: sub r14, rcx
    r14 = t168;

    // 0x1412787df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4623;

    // 0x1412787e7: add rax, rsi
    rax = v5390;

    // 0x1412787ea: sub r14, rsi
    r14 = v5406;

    // 0x1412787f1: add r14, rax
    r14 = v5420;

    // 0x1412787f4: mov rax, qword ptr [rbp - 0x50]
    rax = v3292;

    // 0x1412787f8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3225;

    // 0x1412787ff: sub rax, rdx
    rax = t169;

    // 0x141278802: mov rsi, r12
    rsi = v4748;

    // 0x141278805: or rsi, rcx
    rsi = v5414;

    // 0x141278810: add rax, rdx
    rax = v5450;

    // 0x141278820: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3238;

    // 0x141278824: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3318;

    // 0x141278828: sub rcx, rdx
    rcx = v5514;

    // 0x141278835: or r8, r12
    r8 = v5530;

    // 0x141278840: imul rcx, r8
    rcx = v5518;

    // 0x141278844: add rcx, rdx
    rcx = v5566;

    // 0x141278852: and al, dil
    rax = t170;

    // 0x141278855: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4250;

    // 0x14127885c: or rcx, qword ptr [rbp - 0xc0]
    rcx = t171;

    // 0x141278863: setne cl
    rcx = t172;

    // 0x141278866: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3053;

    // 0x14127886c: or dl, cl
    rdx = t173;

    // 0x14127886e: movzx eax, al
    rax = t174;

    // 0x141278871: movzx ecx, dl
    rcx = t175;

    // 0x141278874: and ecx, eax
    rcx = t176;

    // 0x141278876: or ecx, r12d
    rcx = t176;

    // 0x141278883: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x14127888b: imul r13, rcx
    r13 = t177;

    // 0x14127888f: add r13, rax
    r13 = t178;

    // 0x14127889c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3264;

    // 0x1412788a3: mov rax, rdi
    rax = v5681;

    // 0x1412788a6: imul rax, r9
    rax = t179;

    // 0x1412788aa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3152;

    // 0x1412788ae: xor cl, 1
    rcx = t180;

    // 0x1412788b1: movzx ecx, cl
    rcx = t181;

    // 0x1412788b4: mov rdx, rsi
    rdx = v5625;

    // 0x1412788b7: or rdx, r10
    rdx = v5384;

    // 0x1412788be: or rcx, rdx
    rcx = t182;

    // 0x1412788c1: imul rcx, rdi
    rcx = t183;

    // 0x1412788d3: imul rsi, rcx
    rsi = t184;

    // 0x1412788d7: add rsi, rax
    rsi = t185;

    // 0x1412788de: imul rdi, rdx
    rdi = t186;

    // 0x1412788e6: imul rax, rcx
    rax = t187;

    // 0x1412788ea: add rax, rdi
    rax = t188;

    // 0x1412788f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3305;

    // 0x1412788f8: or eax, ecx
    rax = t189;

    // 0x1412788fa: lea esi, [r15 + rcx]
    rsi = t190;

    // 0x1412788fe: mov edx, esi
    rdx = t190;

    // 0x14127890c: and edx, eax
    rdx = t191;

    // 0x141278920: mov rax, rcx
    rax = v5791;

    // 0x141278923: shr rax, 0x16
    rax = t192;

    // 0x141278927: lea edi, [r15 + rax]
    rdi = t193;

    // 0x14127892b: or r15d, eax
    r15 = t194;

    // 0x141278933: seta r8b
    r8 = t195;

    // 0x14127893b: seta bl
    rbx = t196;

    // 0x14127893e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3375;

    // 0x141278942: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3481;

    // 0x141278949: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3736;

    // 0x141278954: add edi, r8d
    rdi = t197;

    // 0x141278957: mov edx, edi
    rdx = t197;

    // 0x141278959: and edx, r12d
    rdx = t198;

    // 0x14127895c: sub edi, r15d
    rdi = t199;

    // 0x14127895f: sub edi, ebx
    rdi = t200;

    // 0x141278961: and r12d, edi
    r12 = t201;

    // 0x141278964: shl rdi, 0x16
    rdi = t202;

    // 0x141278968: or rsi, rdi
    rsi = v5974;

    // 0x14127896f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3331;

    // 0x14127897a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3305;

    // 0x14127897e: shr rdi, 0x2c
    rdi = t203;

    // 0x141278985: mov rsi, rcx
    rsi = v6001;

    // 0x141278988: or r11d, edi
    r11 = t204;

    // 0x141278990: seta cl
    rcx = t205;

    // 0x141278993: add eax, r8d
    rax = t206;

    // 0x14127899e: sete r10b
    r10 = t207;

    // 0x1412789a2: and r10d, r8d
    r10 = t208;

    // 0x1412789a5: or r10d, ecx
    r10 = t209;

    // 0x1412789ad: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x1412789b4: mov rdx, qword ptr [rbp - 8]
    rdx = v4891;

    // 0x1412789bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5484;

    // 0x1412789c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5570;

    // 0x1412789cf: seta al
    rax = t210;

    // 0x1412789d9: mov rdx, rcx
    rdx = v6102;

    // 0x1412789dc: add r15d, ebx
    r15 = t211;

    // 0x1412789df: neg r15d
    r15 = t212;

    // 0x1412789eb: sete cl
    rcx = t213;

    // 0x1412789ee: and ecx, ebx
    rcx = t214;

    // 0x1412789f0: or ecx, eax
    rcx = t215;

    // 0x1412789f2: add ecx, r11d
    rcx = t216;

    // 0x1412789f5: mov rax, rsi
    rax = v6019;

    // 0x1412789f8: add eax, edi
    rax = t217;

    // 0x1412789fa: add eax, r10d
    rax = t218;

    // 0x1412789fd: sub eax, ecx
    rax = t219;

    // 0x1412789ff: mov r12, qword ptr [rbp - 0x38]
    r12 = v5981;

    // 0x141278a0d: and r12, rcx
    r12 = t220;

    // 0x141278a10: shl rax, 0x2c
    rax = t221;

    // 0x141278a14: or r12, rax
    r12 = t222;

    // 0x141278a17: imul r9, r12
    r9 = t223;

    // 0x141278a1b: mov rax, qword ptr [rbp - 0x30]
    rax = v5770;

    // 0x141278a1f: add r9, rax
    r9 = t224;

    // 0x141278a22: add rax, r12
    rax = t225;

    // 0x141278a25: mov r15, qword ptr [rbp - 0x68]
    r15 = v4623;

    // 0x141278a2d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5741;

    // 0x141278a31: add rcx, rax
    rcx = v6310;

    // 0x141278a34: sub r9, rax
    r9 = v6288;

    // 0x141278a3c: add r9, rcx
    r9 = v6312;

    // 0x141278a46: mov rax, qword ptr [rbp - 0x48]
    rax = v3408;

    // 0x141278a4e: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3279;

    // 0x141278a55: mov rcx, rbx
    rcx = v6368;

    // 0x141278a58: and rcx, 0xffffffffffffff00
    rcx = t226;

    // 0x141278a62: or rax, rcx
    rax = t227;

    // 0x141278a80: mov r8, rax
    r8 = v6381;

    // 0x141278a83: imul r8, rdi
    r8 = t228;

    // 0x141278a87: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3865;

    // 0x141278ac4: add r9, r8
    r9 = v6402;

    // 0x141278ac7: imul rax, r11
    rax = t229;

    // 0x141278ad3: add r8, rax
    r8 = v6444;

    // 0x141278ae0: imul rax, rbx
    rax = t230;

    // 0x141278ae4: imul rdi, rbx
    rdi = t231;

    // 0x141278af2: imul r10, rbx
    r10 = t232;

    // 0x141278b00: imul r11, rbx
    r11 = t233;

    // 0x141278b04: add rbx, r8
    rbx = t234;

    // 0x141278b07: add rax, r8
    rax = t235;

    // 0x141278b0a: add rdi, r8
    rdi = t236;

    // 0x141278b0d: add r10, r8
    r10 = t237;

    // 0x141278b10: add r11, r8
    r11 = t238;

    // 0x141278b13: mov r14, qword ptr [rbp - 0x98]
    r14 = v3889;

    // 0x141278b1a: imul rbx, r14
    rbx = v6484;

    // 0x141278b1e: add r9, rbx
    r9 = t239;

    // 0x141278b21: sub rax, rbx
    rax = t240;

    // 0x141278b24: sub rdi, rbx
    rdi = t241;

    // 0x141278b27: sub r10, rbx
    r10 = t242;

    // 0x141278b2a: sub r11, rbx
    r11 = t243;

    // 0x141278b2d: mov r8, qword ptr [rbp - 0x80]
    r8 = v4139;

    // 0x141278b31: imul rax, r8
    rax = t244;

    // 0x141278b35: add r9, rax
    r9 = t245;

    // 0x141278b38: sub rdi, rax
    rdi = t246;

    // 0x141278b3b: sub r10, rax
    r10 = t247;

    // 0x141278b3e: sub r11, rax
    r11 = t248;

    // 0x141278b41: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4315;

    // 0x141278b45: imul rdi, rbx
    rdi = t249;

    // 0x141278b49: add r9, rdi
    r9 = t250;

    // 0x141278b4c: sub r10, rdi
    r10 = t251;

    // 0x141278b4f: sub r11, rdi
    r11 = t252;

    // 0x141278b56: add r9, r10
    r9 = v6614;

    // 0x141278b59: sub r11, r10
    r11 = v6630;

    // 0x141278b5c: mov r13, qword ptr [rbp - 0x78]
    r13 = v4748;

    // 0x141278b64: add r11, r9
    r11 = v6642;

    // 0x141278b67: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x141278b75: mov rax, qword ptr [rbp - 0x18]
    rax = v3305;

    // 0x141278b79: sub rax, r12
    rax = t253;

    // 0x141278b7c: imul rax, qword ptr [rbp - 0x40]
    rax = v6687;

    // 0x141278b81: add rax, r12
    rax = t254;

    // 0x141278b8b: mov r12, rdi
    r12 = v6672;

    // 0x141278b8e: mov r9, r8
    r9 = v6570;

    // 0x141278b91: mov r8, qword ptr [rbp - 0x28]
    r8 = v5589;

    // 0x141278b95: or r8, r9
    r8 = v6720;

    // 0x141278b98: or r8, qword ptr [rbp - 0x60]
    r8 = t255;

    // 0x141278b9c: imul r8, qword ptr [rbp - 0x118]
    r8 = t256;

    // 0x141278ba4: mov rax, qword ptr [rbp - 0x110]
    rax = v3344;

    // 0x141278bab: sub rax, r8
    rax = t257;

    // 0x141278bb3: mov rdi, rax
    rdi = v6752;

    // 0x141278bb6: add r8, qword ptr [rbp - 0x120]
    r8 = t258;

    // 0x141278bc7: add rax, r8
    rax = t259;

    // 0x141278bca: add rax, rdi
    rax = v6768;

    // 0x141278bd5: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4344;

    // 0x141278bdc: sub r11, rsi
    r11 = v6795;

    // 0x141278bdf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3199;

    // 0x141278be6: lea rax, [r8 + rsi]
    rax = v6805;

    // 0x141278bf7: mov rdi, rsi
    rdi = v6811;

    // 0x141278bfa: imul rdi, r9
    rdi = t260;

    // 0x141278bfe: sub r11, rdi
    r11 = t261;

    // 0x141278c0b: add r11, r10
    r11 = t262;

    // 0x141278c0e: sub rsi, rdi
    rsi = t263;

    // 0x141278c11: add rdi, rax
    rdi = t264;

    // 0x141278c14: imul r11, rbx
    r11 = t265;

    // 0x141278c18: sub rsi, r11
    rsi = t266;

    // 0x141278c1b: add rdi, r11
    rdi = t267;

    // 0x141278c28: add rax, rdi
    rax = t268;

    // 0x141278c2f: add rax, rsi
    rax = v6881;

    // 0x141278c44: add rax, qword ptr [rbp - 0xd0]
    rax = t269;

    // 0x141278c5c: add rsi, rax
    rsi = v6924;

    // 0x141278c71: add rax, rdx
    rax = v6955;

    // 0x141278c74: imul rax, r14
    rax = v6957;

    // 0x141278c89: imul rdi, r9
    rdi = t270;

    // 0x141278c8d: sub rdx, rdi
    rdx = t271;

    // 0x141278c90: mov r8, rbx
    r8 = v6608;

    // 0x141278c93: imul r8, rdx
    r8 = t272;

    // 0x141278c97: sub rdx, r8
    rdx = t273;

    // 0x141278c9a: mov r9, r8
    r9 = v6995;

    // 0x141278ca7: add r8, rdx
    r8 = t274;

    // 0x141278cae: sub rdx, r8
    rdx = v6999;

    // 0x141278cb1: add rdx, rsi
    rdx = t275;

    // 0x141278cb8: add rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x141278cc2: add rcx, rdi
    rcx = t276;

    // 0x141278cc5: add rcx, r9
    rcx = t277;

    // 0x141278cc8: add rcx, r8
    rcx = v7067;

    // 0x141278ccb: add rcx, rdx
    rcx = v7075;

    // 0x141278cd8: add rax, rcx
    rax = t278;

    // 0x141278cdb: add rax, qword ptr [rbp - 8]
    rax = t279;

    // 0x141278ce6: pop rbp
    rbp = v2057;

    // 0x14039f5d9: mov rsp, r12
    rsp = v6718;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5440;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6128;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6141;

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
    r9 = v6332;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6664;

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
    rdi = v6699;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6776;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7191;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7135;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7135;

    // 0x1401b0898: imul rdx, rax
    rdx = t280;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7265;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t281;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7265;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t282;

    // 0x1401b08aa: shr rbx, cl
    rbx = t283;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t284;

    // 0x1401b08b0: imul rbx, rax
    rbx = t285;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t286;

    // 0x1401b08c1: imul rax, rbx
    rax = t287;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t288;

    // 0x1401b08d2: xor rcx, rax
    rcx = t289;

    // 0x1401b08df: imul rax, rbx
    rax = t290;

    // 0x1401b08ed: xor r8, rax
    r8 = t291;

    // 0x1401b08fa: imul rax, rbx
    rax = t292;

    // 0x1401b0905: sub r9, rax
    r9 = t293;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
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
    *(uint8_t*)0x7fff001fee77 = t301;
    *(uint8_t*)0x7fff001fee76 = t302;
    *(uint8_t*)0x7fff001fee75 = t303;
    *(uint8_t*)0x7fff001fee74 = t304;
    *(uint8_t*)0x7fff001fee73 = t305;
    *(uint8_t*)0x7fff001fee72 = t306;
    *(uint8_t*)0x7fff001fee71 = t307;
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
    *(uint8_t*)0x7fff001fee97 = t308;
    *(uint8_t*)0x7fff001fee96 = t309;
    *(uint8_t*)0x7fff001fee95 = t310;
    *(uint8_t*)0x7fff001fee94 = t311;
    *(uint8_t*)0x7fff001fee93 = t312;
    *(uint8_t*)0x7fff001fee92 = t313;
    *(uint8_t*)0x7fff001fee91 = t314;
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
    *(uint8_t*)0x7fff001feecf = t315;
    *(uint8_t*)0x7fff001feece = t316;
    *(uint8_t*)0x7fff001feecd = t317;
    *(uint8_t*)0x7fff001feecc = t318;
    *(uint8_t*)0x7fff001feecb = t319;
    *(uint8_t*)0x7fff001feeca = t320;
    *(uint8_t*)0x7fff001feec9 = t321;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t336;
    *(uint8_t*)0x7fff001fef3e = t337;
    *(uint8_t*)0x7fff001fef3d = t338;
    *(uint8_t*)0x7fff001fef3c = t339;
    *(uint8_t*)0x7fff001fef3b = t340;
    *(uint8_t*)0x7fff001fef3a = t341;
    *(uint8_t*)0x7fff001fef39 = t342;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t343;
    *(uint8_t*)0x7fff001fef46 = t344;
    *(uint8_t*)0x7fff001fef45 = t345;
    *(uint8_t*)0x7fff001fef44 = t346;
    *(uint8_t*)0x7fff001fef43 = t347;
    *(uint8_t*)0x7fff001fef42 = t348;
    *(uint8_t*)0x7fff001fef41 = t349;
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
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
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
    *(uint8_t*)0x7fff001fef97 = t357;
    *(uint8_t*)0x7fff001fef96 = t358;
    *(uint8_t*)0x7fff001fef95 = t359;
    *(uint8_t*)0x7fff001fef94 = t360;
    *(uint8_t*)0x7fff001fef93 = t361;
    *(uint8_t*)0x7fff001fef92 = t362;
    *(uint8_t*)0x7fff001fef91 = t363;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t364;
    *(uint8_t*)0x7fff001fef9e = t365;
    *(uint8_t*)0x7fff001fef9d = t366;
    *(uint8_t*)0x7fff001fef9c = t367;
    *(uint8_t*)0x7fff001fef9b = t368;
    *(uint8_t*)0x7fff001fef9a = t369;
    *(uint8_t*)0x7fff001fef99 = t370;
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
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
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

    // 0x14043205f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140013ad4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140013ae5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141277f7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141277f95: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141277fae: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfd1fd8bfecfa6f59;

    // 0x141277fc2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfd1fd8bfecfa6f5a;

    // 0x141277fd6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14127800e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x76;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0xb0;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x33;
    *(uint8_t*)0x7fff001fed12 = 0xce;
    *(uint8_t*)0x7fff001fed11 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v2900;

    // 0x14127806d: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t378;
    *(uint8_t*)0x7fff001fed1e = t379;
    *(uint8_t*)0x7fff001fed1d = t380;
    *(uint8_t*)0x7fff001fed1c = t381;
    *(uint8_t*)0x7fff001fed1b = t382;
    *(uint8_t*)0x7fff001fed1a = t383;
    *(uint8_t*)0x7fff001fed19 = t384;
    *(uint64_t*)0x7fff001fed18 = v2996;

    // 0x141278077: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2840;

    // 0x14127808f: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x1f6cbe9ae60bba57;

    // 0x141278095: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3053;

    // 0x1412780a5: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x1f6cbe9ae60bba58;

    // 0x1412780e7: mov r10d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t385;

    // 0x1412780ef: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t386;

    // 0x1412780f3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v3152;

    // 0x141278112: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x43;
    *(uint8_t*)0x7fff001fed8e = 0xb;
    *(uint8_t*)0x7fff001fed8d = 0xd1;
    *(uint8_t*)0x7fff001fed8c = 0x29;
    *(uint8_t*)0x7fff001fed8b = 0x27;
    *(uint8_t*)0x7fff001fed8a = 0x9;
    *(uint8_t*)0x7fff001fed89 = 0x14;
    *(uint64_t*)0x7fff001fed88 = v3199;

    // 0x14127811e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t394;
    *(uint8_t*)0x7fff001fee16 = t395;
    *(uint8_t*)0x7fff001fee15 = t396;
    *(uint8_t*)0x7fff001fee14 = t397;
    *(uint8_t*)0x7fff001fee13 = t398;
    *(uint8_t*)0x7fff001fee12 = t399;
    *(uint8_t*)0x7fff001fee11 = t400;
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x141278127: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t401;
    *(uint8_t*)0x7fff001fed5e = t402;
    *(uint8_t*)0x7fff001fed5d = t403;
    *(uint8_t*)0x7fff001fed5c = t404;
    *(uint8_t*)0x7fff001fed5b = t405;
    *(uint8_t*)0x7fff001fed5a = t406;
    *(uint8_t*)0x7fff001fed59 = t407;
    *(uint64_t*)0x7fff001fed58 = v3225;

    // 0x141278133: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t408;
    *(uint8_t*)0x7fff001fedde = t409;
    *(uint8_t*)0x7fff001feddd = t410;
    *(uint8_t*)0x7fff001feddc = t411;
    *(uint8_t*)0x7fff001feddb = t412;
    *(uint8_t*)0x7fff001fedda = t413;
    *(uint8_t*)0x7fff001fedd9 = t414;
    *(uint64_t*)0x7fff001fedd8 = v3238;

    // 0x14127813f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t415;
    *(uint8_t*)0x7fff001fed86 = t416;
    *(uint8_t*)0x7fff001fed85 = t417;
    *(uint8_t*)0x7fff001fed84 = t418;
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint64_t*)0x7fff001fed80 = v3251;

    // 0x14127814e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t422;
    *(uint8_t*)0x7fff001fed4e = t423;
    *(uint8_t*)0x7fff001fed4d = t424;
    *(uint8_t*)0x7fff001fed4c = t425;
    *(uint8_t*)0x7fff001fed4b = t426;
    *(uint8_t*)0x7fff001fed4a = t427;
    *(uint8_t*)0x7fff001fed49 = t428;
    *(uint64_t*)0x7fff001fed48 = v3264;

    // 0x141278165: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t429;
    *(uint8_t*)0x7fff001fed2e = t430;
    *(uint8_t*)0x7fff001fed2d = t431;
    *(uint8_t*)0x7fff001fed2c = t432;
    *(uint8_t*)0x7fff001fed2b = t433;
    *(uint8_t*)0x7fff001fed2a = t434;
    *(uint8_t*)0x7fff001fed29 = t435;
    *(uint64_t*)0x7fff001fed28 = v3279;

    // 0x141278174: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v3292;

    // 0x141278180: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t443;
    *(uint8_t*)0x7fff001fee1e = t444;
    *(uint8_t*)0x7fff001fee1d = t445;
    *(uint8_t*)0x7fff001fee1c = t446;
    *(uint8_t*)0x7fff001fee1b = t447;
    *(uint8_t*)0x7fff001fee1a = t448;
    *(uint8_t*)0x7fff001fee19 = t449;
    *(uint64_t*)0x7fff001fee18 = v3305;

    // 0x141278188: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3318;

    // 0x141278190: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3331;

    // 0x14127819b: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3344;

    // 0x1412781ac: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v3375;

    // 0x1412781e0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xc8;
    *(uint8_t*)0x7fff001fedee = 0x9c;
    *(uint8_t*)0x7fff001feded = 0xc;
    *(uint8_t*)0x7fff001fedec = 0x58;
    *(uint8_t*)0x7fff001fedeb = 0x22;
    *(uint8_t*)0x7fff001fedea = 0xad;
    *(uint8_t*)0x7fff001fede9 = 0x82;
    *(uint64_t*)0x7fff001fede8 = v3408;

    // 0x141278213: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x8;
    *(uint64_t*)0x7fff001fed40 = v3481;

    // 0x1412782ee: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3736;

    // 0x1412782f8: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x34;
    *(uint8_t*)0x7fff001fed36 = 0xfd;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0xb3;
    *(uint8_t*)0x7fff001fed32 = 0x5b;
    *(uint8_t*)0x7fff001fed31 = 0x4b;
    *(uint64_t*)0x7fff001fed30 = v3751;

    // 0x14127834a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba4129864b2f5a52;

    // 0x141278357: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3865;

    // 0x141278367: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3889;

    // 0x14127843f: movzx edx, bl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x141278442: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v4139;

    // 0x14127844d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t466;
    *(uint8_t*)0x7fff001fed76 = t467;
    *(uint8_t*)0x7fff001fed75 = t468;
    *(uint8_t*)0x7fff001fed74 = t469;
    *(uint8_t*)0x7fff001fed73 = t470;
    *(uint8_t*)0x7fff001fed72 = t471;
    *(uint8_t*)0x7fff001fed71 = t472;
    *(uint64_t*)0x7fff001fed70 = v4156;

    // 0x141278499: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v4250;

    // 0x1412784c9: movzx ecx, bl
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x1412784cc: and r13d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1412784cf: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t483;
    *(uint8_t*)0x7fff001fedc6 = t484;
    *(uint8_t*)0x7fff001fedc5 = t485;
    *(uint8_t*)0x7fff001fedc4 = t486;
    *(uint8_t*)0x7fff001fedc3 = t487;
    *(uint8_t*)0x7fff001fedc2 = t488;
    *(uint8_t*)0x7fff001fedc1 = t489;
    *(uint64_t*)0x7fff001fedc0 = v4315;

    // 0x1412784dd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t490;
    *(uint8_t*)0x7fff001fed56 = t491;
    *(uint8_t*)0x7fff001fed55 = t492;
    *(uint8_t*)0x7fff001fed54 = t493;
    *(uint8_t*)0x7fff001fed53 = t494;
    *(uint8_t*)0x7fff001fed52 = t495;
    *(uint8_t*)0x7fff001fed51 = t496;
    *(uint64_t*)0x7fff001fed50 = v4344;

    // 0x1412785d2: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4623;

    // 0x1412785ff: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141278624: cmp r12, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x141278665: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t498;
    *(uint8_t*)0x7fff001fed66 = t499;
    *(uint8_t*)0x7fff001fed65 = t500;
    *(uint8_t*)0x7fff001fed64 = t501;
    *(uint8_t*)0x7fff001fed63 = t502;
    *(uint8_t*)0x7fff001fed62 = t503;
    *(uint8_t*)0x7fff001fed61 = t504;
    *(uint64_t*)0x7fff001fed60 = v4799;

    // 0x1412786a6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t505;
    *(uint8_t*)0x7fff001fee2e = t506;
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2c = t508;
    *(uint8_t*)0x7fff001fee2b = t509;
    *(uint8_t*)0x7fff001fee2a = t510;
    *(uint8_t*)0x7fff001fee29 = t511;
    *(uint64_t*)0x7fff001fee28 = v4891;

    // 0x1412786b7: mov esi, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x1412786ba: and esi, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x1412786c3: mov eax, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x1412786c6: and eax, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1412786c9: add eax, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1412786cb: add r8d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x1412786ce: and r8d, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x1412786d1: neg eax
    *(bytes<0>*)<sym> = t518;

    // 0x1412786d3: add eax, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1412786d6: add eax, 0xa5e52
    *(bytes<0>*)<sym> = t520;

    // 0x1412786db: and eax, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1412786e5: mov edx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1412786e7: and edx, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x1412786f1: and edi, 0x77260
    *(bytes<0>*)<sym> = t524;

    // 0x1412786f9: cmp eax, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x1412786ff: cmp r8d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x141278702: adc ecx, 0x3b930
    *(bytes<0>*)<sym> = t527;

    // 0x14127870a: sub esi, edi
    *(bytes<0>*)<sym> = t528;

    // 0x14127870c: sub esi, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x141278718: and r8d, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x141278726: and r9d, 0xf92de
    *(bytes<0>*)<sym> = t531;

    // 0x14127872d: and ecx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x141278733: or edi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x141278739: and r10d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x14127873e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x141278745: or edi, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x141278748: or edi, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x14127874b: cmp ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x14127874d: adc esi, 0
    *(bytes<0>*)<sym> = t539;

    // 0x141278750: sub esi, edi
    *(bytes<0>*)<sym> = t540;

    // 0x141278752: add esi, 0xfc96f
    *(bytes<0>*)<sym> = t541;

    // 0x141278808: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5462;

    // 0x141278813: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v5484;

    // 0x141278838: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5537;

    // 0x14127883c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4748;

    // 0x141278847: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t549;
    *(uint8_t*)0x7fff001fedde = t550;
    *(uint8_t*)0x7fff001feddd = t551;
    *(uint8_t*)0x7fff001feddc = t552;
    *(uint8_t*)0x7fff001feddb = t553;
    *(uint8_t*)0x7fff001fedda = t554;
    *(uint8_t*)0x7fff001fedd9 = t555;
    *(uint64_t*)0x7fff001fedd8 = v5570;

    // 0x14127884e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5589;

    // 0x14127886e: movzx eax, al
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x141278871: movzx ecx, dl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x141278874: and ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1412788b1: movzx ecx, cl
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x1412788ba: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t563;
    *(uint8_t*)0x7fff001fedd6 = t564;
    *(uint8_t*)0x7fff001fedd5 = t565;
    *(uint8_t*)0x7fff001fedd4 = t566;
    *(uint8_t*)0x7fff001fedd3 = t487;
    *(uint8_t*)0x7fff001fedd2 = t488;
    *(uint8_t*)0x7fff001fedd1 = t489;
    *(uint64_t*)0x7fff001fedd0 = v5704;

    // 0x1412788da: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v5741;

    // 0x1412788ed: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t574;
    *(uint8_t*)0x7fff001fee06 = t575;
    *(uint8_t*)0x7fff001fee05 = t576;
    *(uint8_t*)0x7fff001fee04 = t577;
    *(uint8_t*)0x7fff001fee03 = t578;
    *(uint8_t*)0x7fff001fee02 = t579;
    *(uint8_t*)0x7fff001fee01 = t580;
    *(uint64_t*)0x7fff001fee00 = v5770;

    // 0x1412788f8: or eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1412788fa: lea esi, [r15 + rcx]
    *(bytes<0>*)<sym> = t581;

    // 0x14127890c: and edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x141278927: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t583;

    // 0x14127892b: or r15d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x141278931: cmp ebx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x141278939: cmp esi, edx
    *(bytes<0>*)<sym> = t584;

    // 0x141278950: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5914;

    // 0x141278954: add edi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x141278959: and edx, r12d
    *(bytes<0>*)<sym> = t586;

    // 0x14127895c: sub edi, r15d
    *(bytes<0>*)<sym> = t587;

    // 0x14127895f: sub edi, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x141278961: and r12d, edi
    *(bytes<0>*)<sym> = t589;

    // 0x14127896b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v5981;

    // 0x141278988: or r11d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x14127898d: cmp r10d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141278993: add eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x141278999: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t600;

    // 0x1412789a2: and r10d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x1412789a5: or r10d, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x1412789aa: cmp r12d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1412789b8: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v6104;

    // 0x1412789bb: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v5440;

    // 0x1412789c3: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t618;
    *(uint8_t*)0x7fff001fee76 = t619;
    *(uint8_t*)0x7fff001fee75 = t620;
    *(uint8_t*)0x7fff001fee74 = t621;
    *(uint8_t*)0x7fff001fee73 = t622;
    *(uint8_t*)0x7fff001fee72 = t623;
    *(uint8_t*)0x7fff001fee71 = t624;
    *(uint64_t*)0x7fff001fee70 = v6128;

    // 0x1412789cb: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t625;
    *(uint8_t*)0x7fff001fee96 = t626;
    *(uint8_t*)0x7fff001fee95 = t627;
    *(uint8_t*)0x7fff001fee94 = t628;
    *(uint8_t*)0x7fff001fee93 = t629;
    *(uint8_t*)0x7fff001fee92 = t630;
    *(uint8_t*)0x7fff001fee91 = t631;
    *(uint64_t*)0x7fff001fee90 = v6141;

    // 0x1412789d2: mov qword ptr [rcx + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = t632;
    *(uint8_t*)0x7fff001feeee = t633;
    *(uint8_t*)0x7fff001feeed = t634;
    *(uint8_t*)0x7fff001feeec = t635;
    *(uint8_t*)0x7fff001feeeb = t636;
    *(uint8_t*)0x7fff001feeea = t637;
    *(uint8_t*)0x7fff001feee9 = t638;
    *(uint64_t*)0x7fff001feee8 = v5671;

    // 0x1412789dc: add r15d, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x1412789df: neg r15d
    *(bytes<0>*)<sym> = t640;

    // 0x1412789e4: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t641;

    // 0x1412789ee: and ecx, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x1412789f0: or ecx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1412789f2: add ecx, r11d
    *(bytes<0>*)<sym> = t644;

    // 0x1412789f8: add eax, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1412789fa: add eax, r10d
    *(bytes<0>*)<sym> = t645;

    // 0x1412789fd: sub eax, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x141278a3f: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t647;
    *(uint8_t*)0x7fff001fef2e = t648;
    *(uint8_t*)0x7fff001fef2d = t649;
    *(uint8_t*)0x7fff001fef2c = t650;
    *(uint8_t*)0x7fff001fef2b = t651;
    *(uint8_t*)0x7fff001fef2a = t652;
    *(uint8_t*)0x7fff001fef29 = t653;
    *(uint64_t*)0x7fff001fef28 = v6332;

    // 0x141278b6e: mov qword ptr [rdi + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t654;
    *(uint8_t*)0x7fff001fef46 = t655;
    *(uint8_t*)0x7fff001fef45 = t656;
    *(uint8_t*)0x7fff001fef44 = t657;
    *(uint8_t*)0x7fff001fef43 = t658;
    *(uint8_t*)0x7fff001fef42 = t659;
    *(uint8_t*)0x7fff001fef41 = t660;
    *(uint64_t*)0x7fff001fef40 = v6664;

    // 0x141278b84: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t661;
    *(uint8_t*)0x7fff001fef9e = t662;
    *(uint8_t*)0x7fff001fef9d = t663;
    *(uint8_t*)0x7fff001fef9c = t664;
    *(uint8_t*)0x7fff001fef9b = t665;
    *(uint8_t*)0x7fff001fef9a = t666;
    *(uint8_t*)0x7fff001fef99 = t667;
    *(uint64_t*)0x7fff001fef98 = v6699;

    // 0x141278bcd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v6776;

    // 0x141278c32: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v6893;

    // 0x141278c5f: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6936;

    // 0x14039f5dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14039f5e1;

    // 0x14039f5e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14039f5ed;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t682;
    *(uint8_t*)0x7fff001feff6 = t683;
    *(uint8_t*)0x7fff001feff5 = t684;
    *(uint8_t*)0x7fff001feff4 = t685;
    *(uint8_t*)0x7fff001feff3 = t686;
    *(uint8_t*)0x7fff001feff2 = t687;
    *(uint8_t*)0x7fff001feff1 = t688;
    *(uint64_t*)0x7fff001feff0 = v7155;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t689;
    *(uint8_t*)0x7fff001fefee = t690;
    *(uint8_t*)0x7fff001fefed = t691;
    *(uint8_t*)0x7fff001fefec = t692;
    *(uint8_t*)0x7fff001fefeb = t693;
    *(uint8_t*)0x7fff001fefea = t694;
    *(uint8_t*)0x7fff001fefe9 = t695;
    *(uint64_t*)0x7fff001fefe8 = v7187;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v7185;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x2a5fbd4b36ee1df8: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t703;
    *(uint8_t*)0x6510870d6f1ebd3a = t703;

    // 0x2a5fbd4b36ee1dfa: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t704;
    *(uint8_t*)0x6510870d6f1ebd3a = t704;

    // 0x2a5fbd4b36ee1dfc: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t705;
    *(uint8_t*)0x6510870d6f1ebd3a = t705;

    // 0x2a5fbd4b36ee1dfe: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t706;
    *(uint8_t*)0x6510870d6f1ebd3a = t706;

    // 0x2a5fbd4b36ee1e00: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t707;
    *(uint8_t*)0x6510870d6f1ebd3a = t707;

    // 0x2a5fbd4b36ee1e02: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t708;
    *(uint8_t*)0x6510870d6f1ebd3a = t708;

    // 0x2a5fbd4b36ee1e04: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t709;
    *(uint8_t*)0x6510870d6f1ebd3a = t709;

    // 0x2a5fbd4b36ee1e06: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t710;
    *(uint8_t*)0x6510870d6f1ebd3a = t710;

    // 0x2a5fbd4b36ee1e08: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t711;
    *(uint8_t*)0x6510870d6f1ebd3a = t711;

    // 0x2a5fbd4b36ee1e0a: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t712;
    *(uint8_t*)0x6510870d6f1ebd3a = t712;

    // 0x2a5fbd4b36ee1e0c: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t713;
    *(uint8_t*)0x6510870d6f1ebd3a = t713;

    // 0x2a5fbd4b36ee1e0e: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t714;
    *(uint8_t*)0x6510870d6f1ebd3a = t714;

    // 0x2a5fbd4b36ee1e10: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t715;
    *(uint8_t*)0x6510870d6f1ebd3a = t715;

    // 0x2a5fbd4b36ee1e12: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t716;
    *(uint8_t*)0x6510870d6f1ebd3a = t716;

    // 0x2a5fbd4b36ee1e14: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t717;
    *(uint8_t*)0x6510870d6f1ebd3a = t717;

    // 0x2a5fbd4b36ee1e16: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t718;
    *(uint8_t*)0x6510870d6f1ebd3a = t718;

    // 0x2a5fbd4b36ee1e18: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t719;
    *(uint8_t*)0x6510870d6f1ebd3a = t719;

    // 0x2a5fbd4b36ee1e1a: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t720;
    *(uint8_t*)0x6510870d6f1ebd3a = t720;

    // 0x2a5fbd4b36ee1e1c: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t721;
    *(uint8_t*)0x6510870d6f1ebd3a = t721;

    // 0x2a5fbd4b36ee1e1e: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t722;
    *(uint8_t*)0x6510870d6f1ebd3a = t722;

    // 0x2a5fbd4b36ee1e20: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t723;
    *(uint8_t*)0x6510870d6f1ebd3a = t723;

    // 0x2a5fbd4b36ee1e22: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t724;
    *(uint8_t*)0x6510870d6f1ebd3a = t724;

    // 0x2a5fbd4b36ee1e24: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t725;
    *(uint8_t*)0x6510870d6f1ebd3a = t725;

    // 0x2a5fbd4b36ee1e26: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t726;
    *(uint8_t*)0x6510870d6f1ebd3a = t726;

    // 0x2a5fbd4b36ee1e28: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t727;
    *(uint8_t*)0x6510870d6f1ebd3a = t727;

    // 0x2a5fbd4b36ee1e2a: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t728;
    *(uint8_t*)0x6510870d6f1ebd3a = t728;

    // 0x2a5fbd4b36ee1e2c: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t729;
    *(uint8_t*)0x6510870d6f1ebd3a = t729;

    // 0x2a5fbd4b36ee1e2e: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t730;
    *(uint8_t*)0x6510870d6f1ebd3a = t730;

    // 0x2a5fbd4b36ee1e30: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t731;
    *(uint8_t*)0x6510870d6f1ebd3a = t731;

    // 0x2a5fbd4b36ee1e32: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t732;
    *(uint8_t*)0x6510870d6f1ebd3a = t732;

    // 0x2a5fbd4b36ee1e34: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t733;
    *(uint8_t*)0x6510870d6f1ebd3a = t733;

    // 0x2a5fbd4b36ee1e36: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t734;
    *(uint8_t*)0x6510870d6f1ebd3a = t734;

    // 0x2a5fbd4b36ee1e38: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t735;
    *(uint8_t*)0x6510870d6f1ebd3a = t735;

    // 0x2a5fbd4b36ee1e3a: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t736;
    *(uint8_t*)0x6510870d6f1ebd3a = t736;

    // 0x2a5fbd4b36ee1e3c: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t737;
    *(uint8_t*)0x6510870d6f1ebd3a = t737;

    // 0x2a5fbd4b36ee1e3e: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t738;
    *(uint8_t*)0x6510870d6f1ebd3a = t738;

    // 0x2a5fbd4b36ee1e40: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t739;
    *(uint8_t*)0x6510870d6f1ebd3a = t739;

    // 0x2a5fbd4b36ee1e42: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t740;
    *(uint8_t*)0x6510870d6f1ebd3a = t740;

    // 0x2a5fbd4b36ee1e44: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t741;
    *(uint8_t*)0x6510870d6f1ebd3a = t741;

    // 0x2a5fbd4b36ee1e46: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t742;
    *(uint8_t*)0x6510870d6f1ebd3a = t742;

    // 0x2a5fbd4b36ee1e48: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t743;
    *(uint8_t*)0x6510870d6f1ebd3a = t743;

    // 0x2a5fbd4b36ee1e4a: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t744;
    *(uint8_t*)0x6510870d6f1ebd3a = t744;

    // 0x2a5fbd4b36ee1e4c: add byte ptr [rax], al
    *(uint8_t*)0x6510870d6f1ebd3a = t745;
    *(uint8_t*)0x6510870d6f1ebd3a = t745;
```
