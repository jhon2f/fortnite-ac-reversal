# Devirtualized pseudocode — chain bdll_1803cb800

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb800` |
| seed | `0xa4dd6c552900dfab` |
| insns_emulated | `4000` |
| expected_insns | `848` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1824` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 809 |
| raw mem_writes | 7221 |
| stmts after lifting | 8030 |
| constant-only writes before fold | 7192 |
| constant-only writes after fold  | 7192 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6639 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1826
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v4046 ^ v4044)
    t4 = (v4048 * v4044)
    t5 = (v4059 >> 0x3c)
    t6 = (v4068 >> 0x20)
    t7 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
    t8 = (v4077 ^ v4055)
    t9 = (v4093 ^ v4091)
   t10 = (v4095 * v4091)
   t11 = (v4106 >> 0x3c)
   t12 = (v4115 >> 0x20)
   t13 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t14 = (v4084 * v4044)
   t15 = (v4124 ^ v4102)
   t16 = (v4135 * v4091)
   t17 = (v4131 ^ v4142)
   t18 = (v4155 ^ v4153)
   t19 = (v4157 * v4153)
   t20 = (v4168 >> 0x3c)
   t21 = (v4177 >> 0x20)
   t22 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t23 = (v4193 ^ v4146)
   t24 = (v4186 ^ v4164)
   t25 = (v4202 * v4153)
   t26 = (v4209 ^ v4142)
   t27 = (v4220 ^ v4213)
   t28 = (v4222 | v4195)
   t29 = concat(0x0, ((v4276 == 1) ? 0x1 : 0x0))
   t30 = (v4282 ^ v4280)
   t31 = (v4284 * v4280)
   t32 = (v4295 >> 0x3c)
   t33 = (v4304 >> 0x20)
   t34 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t35 = concat(0x0, (((v4276 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4313 ^ v4291)
   t37 = (v4327 * v4280)
   t38 = (v4334 ^ v4142)
   t39 = concat(0x0, ((v4360 == 1) ? 0x1 : 0x0))
   t40 = (v2995 ^ v4364)
   t41 = (v4366 * v4364)
   t42 = (v4377 >> 0x3c)
   t43 = (v4386 >> 0x20)
   t44 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
   t45 = zext<?>(v4403)
   t46 = zext<?>(v4406)
   t47 = (v4395 ^ v4373)
   t48 = (v4427 * v4364)
   t49 = (v4434 ^ v4142)
   t50 = (v4438 - v4445)
   t51 = (v4461 + v4453)
   t52 = (v4463 * v4414)
   t53 = (v4513 + v4445)
   t54 = (v4681 - v4517)
   t55 = (v4874 - v4517)
   t56 = (v4876 - v4704)
   t57 = (v4892 + v4884)
   t58 = (v4906 ^ v4902)
   t59 = (v4908 * v4902)
   t60 = (v4919 >> 0x3c)
   t61 = (v4928 >> 0x20)
   t62 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
   t63 = (v4946 ^ v4944)
   t64 = (v4948 * v4944)
   t65 = (v4959 >> 0x3c)
   t66 = (v4968 >> 0x20)
   t67 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t68 = (v4937 ^ v4915)
   t69 = (v4984 * v4902)
   t70 = (v4977 ^ v4955)
   t71 = (v4995 * v4944)
   t72 = (v4991 ^ v5002)
   t73 = (v5013 ^ v5006)
   t74 = (v5024 ^ v5022)
   t75 = (v5026 * v5022)
   t76 = (v5037 >> 0x3c)
   t77 = (v5046 >> 0x20)
   t78 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t79 = (v5055 ^ v5033)
   t80 = (v5062 * v5022)
   t81 = (v5069 ^ v5002)
   t82 = (v5080 ^ v5073)
   t83 = (v5091 ^ v5089)
   t84 = (v5093 * v5089)
   t85 = (v5104 >> 0x3c)
   t86 = (v5113 >> 0x20)
   t87 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t88 = (v5082 | v5015)
   t89 = (v5122 ^ v5100)
   t90 = (v5136 * v5089)
   t91 = (v5143 ^ v5002)
   t92 = (v5154 ^ v5147)
   t93 = (v5189 + v4517)
   t94 = (v5199 - v5191)
   t95 = (v5156 | v5129)
   t96 = concat(0x0, ((v5238 == 1) ? 0x1 : 0x0))
   t97 = (v4904 ^ v5244)
   t98 = (v5246 * v5244)
   t99 = (v5257 >> 0x3c)
  t100 = (v5266 >> 0x20)
  t101 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t102 = zext<?>(v5282)
  t103 = (v5275 ^ v5253)
  t104 = (v5290 * v5244)
  t105 = (v5297 ^ v5002)
  t106 = (v5301 - v4517)
  t107 = (v5308 - v4704)
  t108 = (v5324 - v5209)
  t109 = (v5340 + v5332)
  t110 = (v5191 + v2792)
  t111 = (v5350 + v5209)
  t112 = (v5366 + v5358)
  t113 = (v5342 * v5283)
  t114 = (v5368 + v5387)
  t115 = (v5435 | v5460)
  t116 = (v5462 | v5442)
  t117 = (v5414 * v5480)
  t118 = (v5460 | v5433)
  t119 = zext<?>(v5566)
  t120 = zext<?>(v5571)
  t121 = zext<?>(v5581)
  t122 = zext<?>(v5584)
  t123 = zext<?>(v5592)
  t124 = zext<?>(v5601)
  t125 = zext<?>(v5610)
  t126 = zext<?>(v5618)
  t127 = zext<?>(v5627)
  t128 = zext<?>(v5636)
  t129 = zext<?>(v5645)
  t130 = (v5653 >> 0x18)
  t131 = zext<?>(v5662)
  t132 = zext<?>(v5665)
  t133 = (v5675 >> 0x17)
  t134 = zext<?>(v5684)
  t135 = concat(0x0, (((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5717)
  t137 = zext<?>(v5728)
  t138 = zext<?>(v5737)
  t139 = (v5738 << 0x18)
  t140 = (v5646 | v5748)
  t141 = zext<?>(v5762)
  t142 = zext<?>(v5770)
  t143 = (v5778 >> 0x30)
  t144 = (v5564 >> 0x2f)
  t145 = zext<?>(v5794)
  t146 = concat(0x0, (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5836)
  t148 = zext<?>(v5844)
  t149 = concat(0x0, ((v5865 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5869)
  t151 = zext<?>(v5877)
  t152 = zext<?>(v5885)
  t153 = concat(extract<63:16>(v5780), (extract<15:0>(v5780) + zext<?>(v5896)))
  t154 = zext<?>(v5938)
  t155 = (v5755 & v5947)
  t156 = zext<?>(v5956)
  t157 = (v5957 << 0x30)
  t158 = (v5974 + v5965)
  t159 = (v5990 | v5424)
  t160 = (v6010 * v6032)
  t161 = (v6020 - v6034)
  t162 = (v6046 * v5992)
  t163 = (v6054 + v6038)
  t164 = (v6101 * v6097)
  t165 = (v6115 * v6117)
  t166 = (v6149 * v6032)
  t167 = (v6032 | v3805)
  t168 = (v6195 | v6079)
  t169 = (v6202 * v6107)
  t170 = (v6213 * v6099)
  t171 = (v6219 * v6099)
  t172 = (v6232 * v6230)
  t173 = (v6215 + v6209)
  t174 = (v6226 - v6209)
  t175 = (v6234 - v6209)
  t176 = (v6238 + v6266)
  t177 = (v6254 - v6266)
  t178 = (v6246 - v6266)
  t179 = (v6316 | v5187)
  t180 = (v6308 * v6318)
  t181 = (v6325 + v6300)
  t182 = (v6352 * v5480)
  t183 = (v6393 - v6157)
  t184 = (v6409 * v5992)
  t185 = (v6417 + v6401)
  t186 = (v5469 | v3805)
  t187 = (v6715 | v6079)
  t188 = (v6729 * v6722)
  t189 = (v6735 + v6731)
  t190 = (v6893 * v4407)
  t191 = (v6883 - v6901)
  t192 = (v6913 + v6905)
  t193 = (v6905 - v6923)
  t194 = (v6935 + v6927)
  t195 = (v6957 + v6949)
  t196 = (v6949 - v6967)
  t197 = (v6979 + v6971)
  t198 = (v6981 * v6690)
  t199 = (v7001 + v6901)
  t200 = (v7009 + v6923)
  t201 = (v7025 + v6967)
  t202 = (v7033 + v6989)
  t203 = (v7049 + v7041)
  t204 = (v7051 + v5391)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2247)
  t262 = extract<55:48>(v2247)
  t263 = extract<47:40>(v2247)
  t264 = extract<39:32>(v2247)
  t265 = extract<31:24>(v2247)
  t266 = extract<23:16>(v2247)
  t267 = extract<15:8>(v2247)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2805)
  t290 = extract<55:48>(v2805)
  t291 = extract<47:40>(v2805)
  t292 = extract<39:32>(v2805)
  t293 = extract<31:24>(v2805)
  t294 = extract<23:16>(v2805)
  t295 = extract<15:8>(v2805)
  t296 = extract<63:56>(v2818)
  t297 = extract<55:48>(v2818)
  t298 = extract<47:40>(v2818)
  t299 = extract<39:32>(v2818)
  t300 = extract<31:24>(v2818)
  t301 = extract<23:16>(v2818)
  t302 = extract<15:8>(v2818)
  t303 = extract<63:56>(v2912)
  t304 = extract<55:48>(v2912)
  t305 = extract<47:40>(v2912)
  t306 = extract<39:32>(v2912)
  t307 = extract<31:24>(v2912)
  t308 = extract<23:16>(v2912)
  t309 = extract<15:8>(v2912)
  t310 = extract<63:56>(v2969)
  t311 = extract<55:48>(v2969)
  t312 = extract<47:40>(v2969)
  t313 = extract<39:32>(v2969)
  t314 = extract<31:24>(v2969)
  t315 = extract<23:16>(v2969)
  t316 = extract<15:8>(v2969)
  t317 = extract<63:56>(v2982)
  t318 = extract<55:48>(v2982)
  t319 = extract<47:40>(v2982)
  t320 = extract<39:32>(v2982)
  t321 = extract<31:24>(v2982)
  t322 = extract<23:16>(v2982)
  t323 = extract<15:8>(v2982)
  t324 = extract<63:56>(v2997)
  t325 = extract<55:48>(v2997)
  t326 = extract<47:40>(v2997)
  t327 = extract<39:32>(v2997)
  t328 = extract<31:24>(v2997)
  t329 = extract<23:16>(v2997)
  t330 = extract<15:8>(v2997)
  t331 = extract<63:56>(v3010)
  t332 = extract<55:48>(v3010)
  t333 = extract<47:40>(v3010)
  t334 = extract<39:32>(v3010)
  t335 = extract<31:24>(v3010)
  t336 = extract<23:16>(v3010)
  t337 = extract<15:8>(v3010)
  t338 = (v4338 - v4345)
  t339 = (((v4276 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v4402)
  t341 = (extract<31:0>(v4362) & v4403)
  t342 = extract<63:56>(v4407)
  t343 = extract<55:48>(v4407)
  t344 = extract<47:40>(v4407)
  t345 = extract<39:32>(v4407)
  t346 = extract<31:24>(v4406)
  t347 = extract<23:16>(v4406)
  t348 = extract<15:8>(v4406)
  t349 = (extract<31:0>(v5242) & 0x1)
  t350 = extract<63:56>(v5283)
  t351 = extract<55:48>(v5283)
  t352 = extract<47:40>(v5283)
  t353 = extract<39:32>(v5283)
  t354 = extract<31:24>(v5282)
  t355 = extract<23:16>(v5282)
  t356 = extract<15:8>(v5282)
  t357 = extract<63:56>(v5391)
  t358 = extract<55:48>(v5391)
  t359 = extract<47:40>(v5391)
  t360 = extract<39:32>(v5391)
  t361 = extract<31:24>(v5391)
  t362 = extract<23:16>(v5391)
  t363 = extract<15:8>(v5391)
  t364 = extract<63:56>(v5442)
  t365 = extract<55:48>(v5442)
  t366 = extract<47:40>(v5442)
  t367 = extract<39:32>(v5442)
  t368 = extract<63:56>(v5480)
  t369 = extract<55:48>(v5480)
  t370 = extract<47:40>(v5480)
  t371 = extract<39:32>(v5480)
  t372 = extract<31:24>(v5480)
  t373 = extract<23:16>(v5480)
  t374 = extract<15:8>(v5480)
  t375 = extract<63:56>(v5502)
  t376 = extract<55:48>(v5502)
  t377 = extract<47:40>(v5502)
  t378 = extract<39:32>(v5502)
  t379 = extract<31:24>(v5502)
  t380 = extract<23:16>(v5502)
  t381 = extract<15:8>(v5502)
  t382 = extract<63:56>(v5523)
  t383 = extract<55:48>(v5523)
  t384 = extract<47:40>(v5523)
  t385 = extract<39:32>(v5523)
  t386 = extract<31:24>(v5523)
  t387 = extract<23:16>(v5523)
  t388 = extract<15:8>(v5523)
  t389 = extract<63:56>(v5546)
  t390 = extract<55:48>(v5546)
  t391 = extract<47:40>(v5546)
  t392 = extract<39:32>(v5546)
  t393 = extract<31:24>(v5546)
  t394 = extract<23:16>(v5546)
  t395 = extract<15:8>(v5546)
  t396 = extract<31:0>(v5564)
  t397 = (v5566 & 0xffffff)
  t398 = (v5581 & 0x4ff913)
  t399 = (v5584 + v5584)
  t400 = (0x4ff913 + extract<31:0>(v5564))
  t401 = (v5601 & 0xffffff)
  t402 = -(v5592)
  t403 = (v5618 + extract<31:0>(v5564))
  t404 = (v5627 + 0x4ff913)
  t405 = (v5636 & 0xffffff)
  t406 = extract<31:0>(v5655)
  t407 = (v5662 & 0xffffff)
  t408 = (extract<31:0>(v5677) & 0xff8d920a)
  t409 = (v5645 - v5610)
  t410 = (v5610 - v5571)
  t411 = ((extract<31:0>(v5655) + 0xffc6c905) + zext<?>(v5711))
  t412 = (v5717 - v5684)
  t413 = (v5728 - extract<31:0>(v5707))
  t414 = (v5737 & 0xffffff)
  t415 = (v5717 & 0xffffff)
  t416 = (extract<31:0>(v5787) & 0x446b)
  t417 = (v5762 - v5770)
  t418 = (v5684 | extract<31:0>(v5707))
  t419 = -(v5836)
  t420 = (v5844 & 0xffffff)
  t421 = (extract<31:0>(v5867) & extract<31:0>(v5707))
  t422 = (v5869 | extract<31:0>(v5817))
  t423 = (v5877 + v5794)
  t424 = (v5770 - v5665)
  t425 = extract<63:56>(v5904)
  t426 = extract<55:48>(v5904)
  t427 = extract<47:40>(v5904)
  t428 = extract<39:32>(v5904)
  t429 = extract<31:24>(v5904)
  t430 = extract<23:16>(v5904)
  t431 = extract<15:8>(v5904)
  t432 = extract<63:56>(v5917)
  t433 = extract<55:48>(v5917)
  t434 = extract<47:40>(v5917)
  t435 = extract<39:32>(v5917)
  t436 = extract<31:24>(v5917)
  t437 = extract<23:16>(v5917)
  t438 = extract<15:8>(v5917)
  t439 = (extract<31:0>(v5930) - v5885)
  t440 = (v5938 + 0x2235)
  t441 = extract<63:56>(v5992)
  t442 = extract<55:48>(v5992)
  t443 = extract<47:40>(v5992)
  t444 = extract<39:32>(v5992)
  t445 = extract<31:24>(v5992)
  t446 = extract<23:16>(v5992)
  t447 = extract<15:8>(v5992)
  t448 = extract<63:56>(v6058)
  t449 = extract<55:48>(v6058)
  t450 = extract<47:40>(v6058)
  t451 = extract<39:32>(v6058)
  t452 = extract<31:24>(v6058)
  t453 = extract<23:16>(v6058)
  t454 = extract<15:8>(v6058)
  t455 = extract<63:56>(v6329)
  t456 = extract<55:48>(v6329)
  t457 = extract<47:40>(v6329)
  t458 = extract<39:32>(v6329)
  t459 = extract<31:24>(v6329)
  t460 = extract<23:16>(v6329)
  t461 = extract<15:8>(v6329)
  t462 = extract<63:56>(v6364)
  t463 = extract<55:48>(v6364)
  t464 = extract<47:40>(v6364)
  t465 = extract<39:32>(v6364)
  t466 = extract<31:24>(v6364)
  t467 = extract<23:16>(v6364)
  t468 = extract<15:8>(v6364)
  t469 = extract<63:56>(v6421)
  t470 = extract<55:48>(v6421)
  t471 = extract<47:40>(v6421)
  t472 = extract<39:32>(v6421)
  t473 = extract<31:24>(v6421)
  t474 = extract<23:16>(v6421)
  t475 = extract<15:8>(v6421)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181488c94: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806f7936: mov rbp, rsp
    rbp = v2770;

    // 0x1806f7940: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806f794b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806f7954: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806f795d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806f7969: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1806f7971: mov rcx, r12
    rcx = v2673;

    // 0x1806f7974: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1806f799c: mov r11, rsi
    r11 = v2876;

    // 0x1806f79a6: mov r9, r10
    r9 = v2880;

    // 0x1806f79ac: mov rsi, r9
    rsi = v2884;

    // 0x1806f79bf: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x1806f79c7: imul r8, r11
    r8 = v2904;

    // 0x1806f79cb: mov rsi, r11
    rsi = v2878;

    // 0x1806f79dc: mov rdx, qword ptr [rcx + 0x80]
    rdx = v2049;

    // 0x1806f79ea: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x1806f79f8: mov r15, qword ptr [rcx + 0xb8]
    r15 = v2054;

    // 0x1806f79ff: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2058;

    // 0x1806f7a0d: mov rdx, qword ptr [rcx + 0x138]
    rdx = v2053;

    // 0x1806f7a1b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2411;

    // 0x1806f7a70: imul r11, rsi
    r11 = v3092;

    // 0x1806f7a81: setb bl
    rbx = t1;

    // 0x1806f7a98: mov r14, r9
    r14 = v2884;

    // 0x1806f7ab4: imul r13, r8
    r13 = v3155;

    // 0x1806f7ae6: mov r11, rcx
    r11 = v3193;

    // 0x1806f7b04: or r13, r11
    r13 = v3217;

    // 0x1806f7b2d: mov r11, rax
    r11 = v3326;

    // 0x1806f7b3d: add r11, rcx
    r11 = v3344;

    // 0x1806f7b43: mov r13, qword ptr [rbp - 0x18]
    r13 = v2878;

    // 0x1806f7b47: imul r11, r13
    r11 = v3361;

    // 0x1806f7b4e: imul rax, r8
    rax = v3383;

    // 0x1806f7b64: mov rsi, rdx
    rsi = v3412;

    // 0x1806f7b94: imul rdx, rsi
    rdx = v3451;

    // 0x1806f7bcd: or bl, sil
    rbx = t2;

    // 0x1806f7bd3: imul rdx, rcx
    rdx = v3529;

    // 0x1806f7bf8: mov r9, r11
    r9 = v3500;

    // 0x1806f7bfb: xor r9, rdi
    r9 = v3578;

    // 0x1806f7c02: mov rcx, r9
    rcx = v3589;

    // 0x1806f7c09: mov rdx, r9
    rdx = v3589;

    // 0x1806f7c38: mov r9, r11
    r9 = v3500;

    // 0x1806f7c3b: xor r9, rax
    r9 = v3650;

    // 0x1806f7c42: mov rcx, r9
    rcx = v3661;

    // 0x1806f7c49: mov rbx, r9
    rbx = v3661;

    // 0x1806f7c5d: mov r10, r11
    r10 = v3500;

    // 0x1806f7c60: mov r14, r11
    r14 = v3500;

    // 0x1806f7c63: xor r10, rdi
    r10 = v3690;

    // 0x1806f7c6a: mov rcx, r10
    rcx = v3703;

    // 0x1806f7c71: mov r11, r10
    r11 = v3703;

    // 0x1806f7cc6: mov r10, r14
    r10 = v3694;

    // 0x1806f7ccd: xor r10, rdi
    r10 = v3818;

    // 0x1806f7cd4: mov rcx, r10
    rcx = v3840;

    // 0x1806f7cdb: mov r11, r10
    r11 = v3840;

    // 0x1806f7d1b: mov r9, r14
    r9 = v3694;

    // 0x1806f7d1e: xor r9, rdi
    r9 = v3932;

    // 0x1806f7d25: mov rcx, r9
    rcx = v3943;

    // 0x1806f7d2c: mov r10, r9
    r10 = v3943;

    // 0x1806f7d60: mov rsi, rcx
    rsi = v4024;

    // 0x1806f7d71: mov rdx, r15
    rdx = v2995;

    // 0x1806f7d74: xor rdx, r11
    rdx = t3;

    // 0x1806f7d77: imul rdx, r11
    rdx = t4;

    // 0x1806f7d7b: mov rcx, rdx
    rcx = v4055;

    // 0x1806f7d7e: shr rcx, 0x3c
    rcx = t5;

    // 0x1806f7d82: mov r9, rdx
    r9 = v4055;

    // 0x1806f7d85: shr r9, 0x20
    r9 = t6;

    // 0x1806f7d89: shr r9, cl
    r9 = t7;

    // 0x1806f7d8c: xor r9, rdx
    r9 = t8;

    // 0x1806f7d99: mov r10, r15
    r10 = v2995;

    // 0x1806f7d9c: xor r10, rdi
    r10 = t9;

    // 0x1806f7d9f: imul r10, rdi
    r10 = t10;

    // 0x1806f7da3: mov rcx, r10
    rcx = v4102;

    // 0x1806f7da6: shr rcx, 0x3c
    rcx = t11;

    // 0x1806f7daa: mov rdx, r10
    rdx = v4102;

    // 0x1806f7dad: shr rdx, 0x20
    rdx = t12;

    // 0x1806f7db1: shr rdx, cl
    rdx = t13;

    // 0x1806f7db4: imul r9, r11
    r9 = t14;

    // 0x1806f7db8: xor rdx, r10
    rdx = t15;

    // 0x1806f7dbb: imul rdx, rdi
    rdx = t16;

    // 0x1806f7dbf: xor r9, rdx
    r9 = t17;

    // 0x1806f7dcc: mov r10, r15
    r10 = v2995;

    // 0x1806f7dcf: xor r10, rdi
    r10 = t18;

    // 0x1806f7dd2: imul r10, rdi
    r10 = t19;

    // 0x1806f7dd6: mov rcx, r10
    rcx = v4164;

    // 0x1806f7dd9: shr rcx, 0x3c
    rcx = t20;

    // 0x1806f7ddd: mov r11, r10
    r11 = v4164;

    // 0x1806f7de0: shr r11, 0x20
    r11 = t21;

    // 0x1806f7de4: shr r11, cl
    r11 = t22;

    // 0x1806f7df1: xor rcx, r9
    rcx = t23;

    // 0x1806f7df4: xor r11, r10
    r11 = t24;

    // 0x1806f7df7: imul r11, rdi
    r11 = t25;

    // 0x1806f7dfb: xor r11, rdx
    r11 = t26;

    // 0x1806f7e08: xor rdi, r11
    rdi = t27;

    // 0x1806f7e0f: mov r14, r13
    r14 = v3377;

    // 0x1806f7e22: sub r9, rax
    r9 = v4244;

    // 0x1806f7e2c: imul r9, rsi
    r9 = v4246;

    // 0x1806f7e30: or rdi, rcx
    rdi = t28;

    // 0x1806f7e33: sete bl
    rbx = t29;

    // 0x1806f7e40: mov r10, r15
    r10 = v2995;

    // 0x1806f7e43: xor r10, rdi
    r10 = t30;

    // 0x1806f7e46: imul r10, rdi
    r10 = t31;

    // 0x1806f7e4a: mov rcx, r10
    rcx = v4291;

    // 0x1806f7e4d: shr rcx, 0x3c
    rcx = t32;

    // 0x1806f7e51: mov r11, r10
    r11 = v4291;

    // 0x1806f7e54: shr r11, 0x20
    r11 = t33;

    // 0x1806f7e58: shr r11, cl
    r11 = t34;

    // 0x1806f7e5b: and bl, r14b
    rbx = t35;

    // 0x1806f7e5e: xor r11, r10
    r11 = t36;

    // 0x1806f7e61: imul r11, rdi
    r11 = t37;

    // 0x1806f7e65: xor r11, rdx
    r11 = t38;

    // 0x1806f7e77: sete sil
    rsi = t39;

    // 0x1806f7e85: xor r15, rdi
    r15 = t40;

    // 0x1806f7e88: imul r15, rdi
    r15 = t41;

    // 0x1806f7e8c: mov rcx, r15
    rcx = v4373;

    // 0x1806f7e8f: shr rcx, 0x3c
    rcx = t42;

    // 0x1806f7e93: mov r10, r15
    r10 = v4373;

    // 0x1806f7e96: shr r10, 0x20
    r10 = t43;

    // 0x1806f7e9a: shr r10, cl
    r10 = t44;

    // 0x1806f7e9d: movzx ecx, bl
    rcx = t45;

    // 0x1806f7ea0: and esi, ecx
    rsi = t46;

    // 0x1806f7ea2: mov r11, rsi
    r11 = v4407;

    // 0x1806f7ea9: xor r10, r15
    r10 = t47;

    // 0x1806f7eac: imul r10, rdi
    r10 = t48;

    // 0x1806f7eb0: xor r10, rdx
    r10 = t49;

    // 0x1806f7eb3: add r9, rax
    r9 = v4267;

    // 0x1806f7eb6: sub r10, r9
    r10 = t50;

    // 0x1806f7ec3: add rsi, r10
    rsi = t51;

    // 0x1806f7ed0: mov r10, qword ptr [rbp - 0x68]
    r10 = v3023;

    // 0x1806f7ed4: mov rdi, r10
    rdi = v4473;

    // 0x1806f7ed7: xor rdi, rdx
    rdi = v4471;

    // 0x1806f7ede: mov rcx, rdi
    rcx = v4484;

    // 0x1806f7ee5: mov rax, rdi
    rax = v4484;

    // 0x1806f7eef: imul rsi, r11
    rsi = t52;

    // 0x1806f7ef3: add rsi, r9
    rsi = t53;

    // 0x1806f7f07: mov r9, r10
    r9 = v4473;

    // 0x1806f7f0a: mov r11, r10
    r11 = v4473;

    // 0x1806f7f0d: xor r9, rdi
    r9 = v4536;

    // 0x1806f7f14: mov rcx, r9
    rcx = v4549;

    // 0x1806f7f1b: mov rdx, r9
    rdx = v4549;

    // 0x1806f7f39: mov r9, r10
    r9 = v4473;

    // 0x1806f7f3c: xor r9, rdi
    r9 = v4596;

    // 0x1806f7f43: mov rcx, r9
    rcx = v4607;

    // 0x1806f7f4a: mov r10, r9
    r10 = v4607;

    // 0x1806f7f88: sub r10, rsi
    r10 = t54;

    // 0x1806f7f92: imul r10, rdi
    r10 = v4683;

    // 0x1806f7fa9: mov r8, r11
    r8 = v4540;

    // 0x1806f7fac: xor r8, rdi
    r8 = v4724;

    // 0x1806f7fb3: mov rcx, r8
    rcx = v4735;

    // 0x1806f7fba: mov r9, r8
    r9 = v4735;

    // 0x1806f7ff5: mov rdi, r11
    rdi = v4540;

    // 0x1806f7ff8: xor rdi, rdx
    rdi = v4805;

    // 0x1806f7fff: mov rcx, rdi
    rcx = v4816;

    // 0x1806f8006: mov r8, rdi
    r8 = v4816;

    // 0x1806f8021: mov rax, r8
    rax = v4856;

    // 0x1806f8024: sub rax, rsi
    rax = t55;

    // 0x1806f8027: sub rax, r10
    rax = t56;

    // 0x1806f8034: add rdx, rax
    rdx = t57;

    // 0x1806f8041: mov r11, qword ptr [rbp - 8]
    r11 = v2805;

    // 0x1806f8045: mov rbx, r11
    rbx = v4904;

    // 0x1806f8048: xor rbx, r8
    rbx = t58;

    // 0x1806f804b: imul rbx, r8
    rbx = t59;

    // 0x1806f804f: mov rcx, rbx
    rcx = v4915;

    // 0x1806f8052: shr rcx, 0x3c
    rcx = t60;

    // 0x1806f8056: mov r9, rbx
    r9 = v4915;

    // 0x1806f8059: shr r9, 0x20
    r9 = t61;

    // 0x1806f805d: shr r9, cl
    r9 = t62;

    // 0x1806f806a: mov r14, r11
    r14 = v4904;

    // 0x1806f806d: xor r14, rdi
    r14 = t63;

    // 0x1806f8070: imul r14, rdi
    r14 = t64;

    // 0x1806f8074: mov rcx, r14
    rcx = v4955;

    // 0x1806f8077: shr rcx, 0x3c
    rcx = t65;

    // 0x1806f807b: mov rax, r14
    rax = v4955;

    // 0x1806f807e: shr rax, 0x20
    rax = t66;

    // 0x1806f8082: shr rax, cl
    rax = t67;

    // 0x1806f8085: xor r9, rbx
    r9 = t68;

    // 0x1806f8088: imul r9, r8
    r9 = t69;

    // 0x1806f808c: xor rax, r14
    rax = t70;

    // 0x1806f808f: imul rax, rdi
    rax = t71;

    // 0x1806f8093: xor r9, rax
    r9 = t72;

    // 0x1806f80a0: xor r8, r9
    r8 = t73;

    // 0x1806f80ad: mov r9, r11
    r9 = v4904;

    // 0x1806f80b0: xor r9, rdi
    r9 = t74;

    // 0x1806f80b3: imul r9, rdi
    r9 = t75;

    // 0x1806f80b7: mov rcx, r9
    rcx = v5033;

    // 0x1806f80ba: shr rcx, 0x3c
    rcx = t76;

    // 0x1806f80be: mov r14, r9
    r14 = v5033;

    // 0x1806f80c1: shr r14, 0x20
    r14 = t77;

    // 0x1806f80c5: shr r14, cl
    r14 = t78;

    // 0x1806f80c8: xor r14, r9
    r14 = t79;

    // 0x1806f80cb: imul r14, rdi
    r14 = t80;

    // 0x1806f80cf: xor r14, rax
    r14 = t81;

    // 0x1806f80dc: xor rbx, r14
    rbx = t82;

    // 0x1806f80e9: mov r9, r11
    r9 = v4904;

    // 0x1806f80ec: xor r9, rdi
    r9 = t83;

    // 0x1806f80ef: imul r9, rdi
    r9 = t84;

    // 0x1806f80f3: mov rcx, r9
    rcx = v5100;

    // 0x1806f80f6: shr rcx, 0x3c
    rcx = t85;

    // 0x1806f80fa: mov r14, r9
    r14 = v5100;

    // 0x1806f80fd: shr r14, 0x20
    r14 = t86;

    // 0x1806f8101: shr r14, cl
    r14 = t87;

    // 0x1806f8104: or rbx, r8
    rbx = t88;

    // 0x1806f8107: xor r14, r9
    r14 = t89;

    // 0x1806f810a: imul r14, rdi
    r14 = t90;

    // 0x1806f810e: xor r14, rax
    r14 = t91;

    // 0x1806f811b: xor rcx, r14
    rcx = t92;

    // 0x1806f8129: mov r14, qword ptr [rbp - 0x10]
    r14 = v3414;

    // 0x1806f8134: lea r8, [r10 + rdx]
    r8 = v4704;

    // 0x1806f8138: add r8, rsi
    r8 = t93;

    // 0x1806f8145: sub r9, r8
    r9 = t94;

    // 0x1806f8148: imul r9, rdi
    r9 = v5201;

    // 0x1806f814c: mov r12, rdi
    r12 = v5187;

    // 0x1806f8155: or rcx, rbx
    rcx = t95;

    // 0x1806f8158: sete dil
    rdi = t96;

    // 0x1806f815c: mov r15, rdi
    r15 = v5240;

    // 0x1806f8169: xor r11, rdi
    r11 = t97;

    // 0x1806f816c: imul r11, rdi
    r11 = t98;

    // 0x1806f8170: mov rcx, r11
    rcx = v5253;

    // 0x1806f8173: shr rcx, 0x3c
    rcx = t99;

    // 0x1806f8177: mov rbx, r11
    rbx = v5253;

    // 0x1806f817a: shr rbx, 0x20
    rbx = t100;

    // 0x1806f817e: shr rbx, cl
    rbx = t101;

    // 0x1806f8181: and r15d, r14d
    r15 = t102;

    // 0x1806f8184: xor rbx, r11
    rbx = t103;

    // 0x1806f8187: imul rbx, rdi
    rbx = t104;

    // 0x1806f818b: xor rbx, rax
    rbx = t105;

    // 0x1806f818e: sub rbx, rsi
    rbx = t106;

    // 0x1806f8191: sub rbx, r10
    rbx = t107;

    // 0x1806f8194: sub rbx, rdx
    rbx = v5316;

    // 0x1806f8197: sub rbx, r9
    rbx = t108;

    // 0x1806f81a4: add rax, rbx
    rax = t109;

    // 0x1806f81a7: add r8, qword ptr [rbp - 0x98]
    r8 = t110;

    // 0x1806f81ae: add r8, r9
    r8 = t111;

    // 0x1806f81bb: add rcx, r8
    rcx = t112;

    // 0x1806f81c2: imul rax, r15
    rax = t113;

    // 0x1806f81c6: add rcx, rax
    rcx = t114;

    // 0x1806f81cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3051;

    // 0x1806f81d1: mov rax, qword ptr [rbp - 0x40]
    rax = v2818;

    // 0x1806f81d5: sub rax, rdi
    rax = v5412;

    // 0x1806f81d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4691;

    // 0x1806f81dc: or r11, r12
    r11 = v5422;

    // 0x1806f81df: mov r12, r11
    r12 = v5424;

    // 0x1806f81e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4254;

    // 0x1806f81e9: or r13, r15
    r13 = v5283;

    // 0x1806f81f0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4407;

    // 0x1806f81f4: or r12, rdx
    r12 = t115;

    // 0x1806f81f7: or r12, r13
    r12 = t116;

    // 0x1806f81fa: mov rsi, r12
    rsi = v5469;

    // 0x1806f81fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v4024;

    // 0x1806f8201: or rsi, r10
    rsi = v5476;

    // 0x1806f820b: imul rax, rsi
    rax = t117;

    // 0x1806f820f: add rax, rdi
    rax = v5498;

    // 0x1806f8216: mov rax, qword ptr [rbp - 0x38]
    rax = v2912;

    // 0x1806f821a: sub rax, qword ptr [rbp - 0x78]
    rax = v5521;

    // 0x1806f8226: or rdx, rcx
    rdx = t118;

    // 0x1806f8230: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3010;

    // 0x1806f8237: mov r13d, r9d
    r13 = t119;

    // 0x1806f823f: and r13d, edx
    r13 = t120;

    // 0x1806f8247: mov ecx, r9d
    rcx = t121;

    // 0x1806f824a: and ecx, eax
    rcx = t122;

    // 0x1806f824c: add ecx, ecx
    rcx = t123;

    // 0x1806f824e: add eax, r9d
    rax = t124;

    // 0x1806f8251: and eax, edx
    rax = t125;

    // 0x1806f8253: neg ecx
    rcx = t126;

    // 0x1806f8255: add ecx, r9d
    rcx = t127;

    // 0x1806f8258: add ecx, 0x4ff913
    rcx = t128;

    // 0x1806f825e: and ecx, edx
    rcx = t129;

    // 0x1806f8260: mov rsi, r9
    rsi = v5564;

    // 0x1806f8263: shr rsi, 0x18
    rsi = t130;

    // 0x1806f8267: mov r8d, esi
    r8 = t131;

    // 0x1806f826a: and r8d, edx
    r8 = t132;

    // 0x1806f8273: mov rbx, r9
    rbx = v5564;

    // 0x1806f8276: shr rbx, 0x17
    rbx = t133;

    // 0x1806f827a: and ebx, 0xff8d920a
    rbx = t134;

    // 0x1806f8284: seta dil
    rdi = t135;

    // 0x1806f828b: adc esi, 0xffc6c905
    rsi = t136;

    // 0x1806f8291: mov eax, esi
    rax = t136;

    // 0x1806f8293: sub eax, ebx
    rax = t137;

    // 0x1806f8295: sub eax, edi
    rax = t138;

    // 0x1806f8297: mov edx, eax
    rdx = t138;

    // 0x1806f8299: shl rax, 0x18
    rax = t139;

    // 0x1806f829d: or rcx, rax
    rcx = t140;

    // 0x1806f82a0: and edx, r15d
    rdx = t141;

    // 0x1806f82a3: and esi, r15d
    rsi = t142;

    // 0x1806f82a6: mov r13, r9
    r13 = v5564;

    // 0x1806f82a9: shr r13, 0x30
    r13 = t143;

    // 0x1806f82ad: shr r9, 0x2f
    r9 = t144;

    // 0x1806f82b1: and r9d, 0x446b
    r9 = t145;

    // 0x1806f82bc: seta al
    rax = t146;

    // 0x1806f82c9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3550;

    // 0x1806f82d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3620;

    // 0x1806f82db: or ebx, edi
    rbx = t147;

    // 0x1806f82dd: neg ebx
    rbx = t148;

    // 0x1806f82e7: sete dl
    rdx = t149;

    // 0x1806f82ea: and edx, edi
    rdx = t150;

    // 0x1806f82ec: or edx, eax
    rdx = t151;

    // 0x1806f82ee: add edx, r9d
    rdx = t152;

    // 0x1806f82f4: mov r8, qword ptr [rbp - 0x80]
    r8 = v2846;

    // 0x1806f82f8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5391;

    // 0x1806f82ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5502;

    // 0x1806f8307: adc r13w, 0
    r13 = t153;

    // 0x1806f830c: sub r13d, edx
    r13 = t154;

    // 0x1806f8319: and rcx, rax
    rcx = t155;

    // 0x1806f831c: add r13d, 0x2235
    r13 = t156;

    // 0x1806f8323: shl r13, 0x30
    r13 = t157;

    // 0x1806f8327: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3193;

    // 0x1806f832b: sub rcx, rdx
    rcx = v5949;

    // 0x1806f832e: add rcx, r13
    rcx = t158;

    // 0x1806f8331: mov rdi, qword ptr [rbp - 8]
    rdi = v5442;

    // 0x1806f8335: or rdi, r11
    rdi = t159;

    // 0x1806f833c: sub rcx, r10
    rcx = v5982;

    // 0x1806f833f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5523;

    // 0x1806f8343: sub rsi, r10
    rsi = v6018;

    // 0x1806f834a: mov r10, rdx
    r10 = v5972;

    // 0x1806f834d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5546;

    // 0x1806f8354: imul rcx, r14
    rcx = t160;

    // 0x1806f8358: add rax, rcx
    rax = v6034;

    // 0x1806f835b: sub rsi, rcx
    rsi = t161;

    // 0x1806f835e: imul rsi, rdi
    rsi = t162;

    // 0x1806f8362: add rsi, rax
    rsi = t163;

    // 0x1806f8369: mov r11, qword ptr [rbp - 0x28]
    r11 = v4007;

    // 0x1806f8382: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2969;

    // 0x1806f8389: mov rcx, r9
    rcx = v6099;

    // 0x1806f838c: imul rcx, rdx
    rcx = t164;

    // 0x1806f8390: add rcx, qword ptr [rbp - 0x70]
    rcx = v6103;

    // 0x1806f839e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2997;

    // 0x1806f83a5: imul r13, rax
    r13 = t165;

    // 0x1806f83a9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3051;

    // 0x1806f83ad: sub rax, rsi
    rax = v6117;

    // 0x1806f83b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4024;

    // 0x1806f83b4: mov r8, rdi
    r8 = v6133;

    // 0x1806f83bb: sub r13, rsi
    r13 = v6119;

    // 0x1806f83be: sub r13, r8
    r13 = v6141;

    // 0x1806f83c1: imul r13, r14
    r13 = t166;

    // 0x1806f83c5: mov r15, qword ptr [rbp - 0x68]
    r15 = v3023;

    // 0x1806f83db: mov rsi, rbx
    rsi = v6169;

    // 0x1806f83de: sub rsi, r15
    rsi = v6173;

    // 0x1806f83e1: add rsi, r10
    rsi = v6030;

    // 0x1806f83e8: or r14, qword ptr [rbp - 0x88]
    r14 = t167;

    // 0x1806f83ef: or r14, r11
    r14 = t168;

    // 0x1806f83f2: imul r14, rcx
    r14 = t169;

    // 0x1806f8400: imul rcx, r9
    rcx = t170;

    // 0x1806f8407: imul rdx, r9
    rdx = t171;

    // 0x1806f840b: mov r11, r9
    r11 = v6099;

    // 0x1806f8418: imul r9, r11
    r9 = t172;

    // 0x1806f841c: add rcx, r14
    rcx = t173;

    // 0x1806f841f: sub rdx, r14
    rdx = t174;

    // 0x1806f8422: sub r9, r14
    r9 = t175;

    // 0x1806f8425: mov r11, rdx
    r11 = v6246;

    // 0x1806f8428: mov r14, qword ptr [rbp - 0x18]
    r14 = v4691;

    // 0x1806f842c: imul r11, r14
    r11 = v6262;

    // 0x1806f8430: add rcx, r11
    rcx = t176;

    // 0x1806f8433: sub r9, r11
    r9 = t177;

    // 0x1806f8436: sub rdx, r11
    rdx = t178;

    // 0x1806f8439: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4798;

    // 0x1806f8444: add rcx, r9
    rcx = v6270;

    // 0x1806f8447: sub rdx, r9
    rdx = v6286;

    // 0x1806f844a: mov r9, qword ptr [rbp - 0x50]
    r9 = v5283;

    // 0x1806f844e: or r9, qword ptr [rbp - 0x48]
    r9 = t179;

    // 0x1806f8452: imul rdx, r9
    rdx = t180;

    // 0x1806f8456: add rdx, rcx
    rdx = t181;

    // 0x1806f8459: mov r9, qword ptr [rbp - 0x80]
    r9 = v2846;

    // 0x1806f8464: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2982;

    // 0x1806f846b: sub rcx, r10
    rcx = v6350;

    // 0x1806f846e: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t182;

    // 0x1806f8476: add rcx, r10
    rcx = v6360;

    // 0x1806f8480: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3051;

    // 0x1806f8484: add rcx, r8
    rcx = v6137;

    // 0x1806f8487: sub rax, r8
    rax = v6125;

    // 0x1806f848a: add rcx, r13
    rcx = v6157;

    // 0x1806f848d: sub rax, r13
    rax = t183;

    // 0x1806f8490: imul rax, qword ptr [rbp - 8]
    rax = t184;

    // 0x1806f8495: add rax, rcx
    rax = t185;

    // 0x1806f849f: mov r13, r9
    r13 = v6337;

    // 0x1806f84b0: sub rbx, rsi
    rbx = v6169;

    // 0x1806f84b3: mov rdx, rbx
    rdx = v6448;

    // 0x1806f84ba: mov r10, r14
    r10 = v6264;

    // 0x1806f84cb: add rax, rbx
    rax = v6448;

    // 0x1806f84ce: sub rax, rdx
    rax = v6470;

    // 0x1806f84d5: mov r14, r11
    r14 = v6294;

    // 0x1806f84e1: mov r9, rdi
    r9 = v6492;

    // 0x1806f84e4: or r9, r8
    r9 = v6494;

    // 0x1806f84ea: add r9, rdi
    r9 = v6505;

    // 0x1806f84f4: add rdi, r8
    rdi = v6494;

    // 0x1806f8519: add rdi, r11
    rdi = v6579;

    // 0x1806f851c: mov r8, rbx
    r8 = v6448;

    // 0x1806f851f: sub r8, r15
    r8 = v6594;

    // 0x1806f8522: add r8, rdi
    r8 = v6586;

    // 0x1806f8525: sub r8, rdx
    r8 = v6604;

    // 0x1806f8528: sub r8, rax
    r8 = v6612;

    // 0x1806f852b: add rax, rdx
    rax = v6458;

    // 0x1806f852e: add rcx, r15
    rcx = v6161;

    // 0x1806f8531: add rcx, rsi
    rcx = v6191;

    // 0x1806f8534: sub rbx, rax
    rbx = v6448;

    // 0x1806f8537: add rcx, rax
    rcx = v6628;

    // 0x1806f853a: mov r15, qword ptr [rbp - 0x48]
    r15 = v5187;

    // 0x1806f8542: sub rbx, r8
    rbx = v6652;

    // 0x1806f8545: add rcx, r8
    rcx = v6670;

    // 0x1806f8548: mov r11, qword ptr [rbp - 0x50]
    r11 = v5283;

    // 0x1806f8550: add rcx, rbx
    rcx = v6692;

    // 0x1806f855a: or r12, qword ptr [rbp - 0x88]
    r12 = t186;

    // 0x1806f8561: or r12, qword ptr [rbp - 0x28]
    r12 = t187;

    // 0x1806f856f: imul rax, r12
    rax = t188;

    // 0x1806f857d: add rcx, rax
    rcx = t189;

    // 0x1806f8599: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3754;

    // 0x1806f85a3: imul rax, r10
    rax = v6764;

    // 0x1806f85a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4856;

    // 0x1806f85b4: mov rsi, rcx
    rsi = v6786;

    // 0x1806f85df: add rax, rcx
    rax = v6824;

    // 0x1806f85f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4024;

    // 0x1806f8613: add rcx, rdx
    rcx = v6869;

    // 0x1806f8616: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6871;

    // 0x1806f862b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t190;

    // 0x1806f8630: sub rdx, rsi
    rdx = t191;

    // 0x1806f863d: add rdi, rdx
    rdi = t192;

    // 0x1806f8640: imul rdi, r10
    rdi = v6915;

    // 0x1806f8644: sub rdx, rdi
    rdx = t193;

    // 0x1806f8651: add r8, rdx
    r8 = t194;

    // 0x1806f8658: sub rdx, r8
    rdx = v6927;

    // 0x1806f8665: add r9, rdx
    r9 = t195;

    // 0x1806f8668: imul r9, r15
    r9 = v6959;

    // 0x1806f866c: sub rdx, r9
    rdx = t196;

    // 0x1806f8679: add r10, rdx
    r10 = t197;

    // 0x1806f867c: imul r10, r11
    r10 = t198;

    // 0x1806f8680: add rax, qword ptr [rbp - 0x90]
    rax = v2831;

    // 0x1806f868a: add rax, rsi
    rax = t199;

    // 0x1806f868d: add rax, rdi
    rax = t200;

    // 0x1806f8690: add rax, r8
    rax = v7017;

    // 0x1806f8693: add rax, r9
    rax = t201;

    // 0x1806f8696: add rax, r10
    rax = t202;

    // 0x1806f86a3: add rcx, rax
    rcx = t203;

    // 0x1806f86a6: add rcx, qword ptr [rbp - 0x10]
    rcx = t204;

    // 0x1806f86aa: mov r12, r13
    r12 = v6440;

    // 0x1806f86b4: pop rbp
    rbp = v2057;

    // 0x1803b08fe: mov rsp, r12
    rsp = v7067;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5917;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6058;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6329;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6364;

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

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6421;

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
    rax = v6696;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6745;

    // 0x1803b090e: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001feebf = t226;
    *(uint8_t*)0x7fff001feebe = t227;
    *(uint8_t*)0x7fff001feebd = t228;
    *(uint8_t*)0x7fff001feebc = t229;
    *(uint8_t*)0x7fff001feebb = t230;
    *(uint8_t*)0x7fff001feeba = t231;
    *(uint8_t*)0x7fff001feeb9 = t232;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t233;
    *(uint8_t*)0x7fff001feec6 = t234;
    *(uint8_t*)0x7fff001feec5 = t235;
    *(uint8_t*)0x7fff001feec4 = t236;
    *(uint8_t*)0x7fff001feec3 = t237;
    *(uint8_t*)0x7fff001feec2 = t238;
    *(uint8_t*)0x7fff001feec1 = t239;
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
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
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
    *(uint8_t*)0x7fff001feeff = t247;
    *(uint8_t*)0x7fff001feefe = t248;
    *(uint8_t*)0x7fff001feefd = t249;
    *(uint8_t*)0x7fff001feefc = t250;
    *(uint8_t*)0x7fff001feefb = t251;
    *(uint8_t*)0x7fff001feefa = t252;
    *(uint8_t*)0x7fff001feef9 = t253;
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
    *(uint8_t*)0x7fff001fef0f = t254;
    *(uint8_t*)0x7fff001fef0e = t255;
    *(uint8_t*)0x7fff001fef0d = t256;
    *(uint8_t*)0x7fff001fef0c = t257;
    *(uint8_t*)0x7fff001fef0b = t258;
    *(uint8_t*)0x7fff001fef0a = t259;
    *(uint8_t*)0x7fff001fef09 = t260;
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
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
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
    *(uint8_t*)0x7fff001fefbf = t282;
    *(uint8_t*)0x7fff001fefbe = t283;
    *(uint8_t*)0x7fff001fefbd = t284;
    *(uint8_t*)0x7fff001fefbc = t285;
    *(uint8_t*)0x7fff001fefbb = t286;
    *(uint8_t*)0x7fff001fefba = t287;
    *(uint8_t*)0x7fff001fefb9 = t288;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cb817: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181488ca5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181488cb6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806f7935: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806f7944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1806f7950: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t289;
    *(uint8_t*)0x7fff001fee2e = t290;
    *(uint8_t*)0x7fff001fee2d = t291;
    *(uint8_t*)0x7fff001fee2c = t292;
    *(uint8_t*)0x7fff001fee2b = t293;
    *(uint8_t*)0x7fff001fee2a = t294;
    *(uint8_t*)0x7fff001fee29 = t295;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x1806f7959: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t296;
    *(uint8_t*)0x7fff001fedf6 = t297;
    *(uint8_t*)0x7fff001fedf5 = t298;
    *(uint8_t*)0x7fff001fedf4 = t299;
    *(uint8_t*)0x7fff001fedf3 = t300;
    *(uint8_t*)0x7fff001fedf2 = t301;
    *(uint8_t*)0x7fff001fedf1 = t302;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1806f7962: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x1806f7995: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x9464853f171dcfc6;

    // 0x1806f79c3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t303;
    *(uint8_t*)0x7fff001fedfe = t304;
    *(uint8_t*)0x7fff001fedfd = t305;
    *(uint8_t*)0x7fff001fedfc = t306;
    *(uint8_t*)0x7fff001fedfb = t307;
    *(uint8_t*)0x7fff001fedfa = t308;
    *(uint8_t*)0x7fff001fedf9 = t309;
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x1806f79ce: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x1806f79d8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1806f79e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t310;
    *(uint8_t*)0x7fff001fed4e = t311;
    *(uint8_t*)0x7fff001fed4d = t312;
    *(uint8_t*)0x7fff001fed4c = t313;
    *(uint8_t*)0x7fff001fed4b = t314;
    *(uint8_t*)0x7fff001fed4a = t315;
    *(uint8_t*)0x7fff001fed49 = t316;
    *(uint64_t*)0x7fff001fed48 = v2969;

    // 0x1806f79f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t317;
    *(uint8_t*)0x7fff001fed3e = t318;
    *(uint8_t*)0x7fff001fed3d = t319;
    *(uint8_t*)0x7fff001fed3c = t320;
    *(uint8_t*)0x7fff001fed3b = t321;
    *(uint8_t*)0x7fff001fed3a = t322;
    *(uint8_t*)0x7fff001fed39 = t323;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x1806f7a06: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t324;
    *(uint8_t*)0x7fff001fed46 = t325;
    *(uint8_t*)0x7fff001fed45 = t326;
    *(uint8_t*)0x7fff001fed44 = t327;
    *(uint8_t*)0x7fff001fed43 = t328;
    *(uint8_t*)0x7fff001fed42 = t329;
    *(uint8_t*)0x7fff001fed41 = t330;
    *(uint64_t*)0x7fff001fed40 = v2997;

    // 0x1806f7a14: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v3010;

    // 0x1806f7a22: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3023;

    // 0x1806f7a2d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3036;

    // 0x1806f7a42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3051;

    // 0x1806f7a7e: cmp r12, r8
    *(bytes<0>*)<sym> = 0x47c5971dbbc4b419;

    // 0x1806f7a91: cmp r12, r14
    *(bytes<0>*)<sym> = 0x47c5971dbbc4b41a;

    // 0x1806f7ae9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3193;

    // 0x1806f7af6: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806f7b0d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f7b5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x15a100884a8ae12e;

    // 0x1806f7b90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3414;

    // 0x1806f7bda: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v3550;

    // 0x1806f7c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0x54;
    *(uint8_t*)0x7fff001fed6c = 0x58;
    *(uint8_t*)0x7fff001fed6b = 0x30;
    *(uint8_t*)0x7fff001fed6a = 0x65;
    *(uint8_t*)0x7fff001fed69 = 0x5d;
    *(uint64_t*)0x7fff001fed68 = v3620;

    // 0x1806f7c8c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v3754;

    // 0x1806f7cb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3805;

    // 0x1806f7cc9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3694;

    // 0x1806f7d02: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3903;

    // 0x1806f7d4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33bf2094106a0b58;

    // 0x1806f7d52: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4007;

    // 0x1806f7d63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4024;

    // 0x1806f7e28: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4254;

    // 0x1806f7e74: cmp r11, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x1806f7e9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x1806f7ea0: and esi, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1806f7ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t342;
    *(uint8_t*)0x7fff001fedd6 = t343;
    *(uint8_t*)0x7fff001fedd5 = t344;
    *(uint8_t*)0x7fff001fedd4 = t345;
    *(uint8_t*)0x7fff001fedd3 = t346;
    *(uint8_t*)0x7fff001fedd2 = t347;
    *(uint8_t*)0x7fff001fedd1 = t348;
    *(uint64_t*)0x7fff001fedd0 = v4407;

    // 0x1806f7f8e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4691;

    // 0x1806f7fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce739a459eb3b107;

    // 0x1806f801a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x74;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0x49;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0x3a;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v4856;

    // 0x1806f8122: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4798;

    // 0x1806f814f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5187;

    // 0x1806f8181: and r15d, r14d
    *(bytes<0>*)<sym> = t349;

    // 0x1806f81be: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t350;
    *(uint8_t*)0x7fff001fede6 = t351;
    *(uint8_t*)0x7fff001fede5 = t352;
    *(uint8_t*)0x7fff001fede4 = t353;
    *(uint8_t*)0x7fff001fede3 = t354;
    *(uint8_t*)0x7fff001fede2 = t355;
    *(uint8_t*)0x7fff001fede1 = t356;
    *(uint64_t*)0x7fff001fede0 = v5283;

    // 0x1806f81c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v5391;

    // 0x1806f81ec: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t364;
    *(uint8_t*)0x7fff001fee2e = t365;
    *(uint8_t*)0x7fff001fee2d = t366;
    *(uint8_t*)0x7fff001fee2c = t367;
    *(uint8_t*)0x7fff001fee2b = t354;
    *(uint8_t*)0x7fff001fee2a = t355;
    *(uint8_t*)0x7fff001fee29 = t356;
    *(uint64_t*)0x7fff001fee28 = v5442;

    // 0x1806f8204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t368;
    *(uint8_t*)0x7fff001fed86 = t369;
    *(uint8_t*)0x7fff001fed85 = t370;
    *(uint8_t*)0x7fff001fed84 = t371;
    *(uint8_t*)0x7fff001fed83 = t372;
    *(uint8_t*)0x7fff001fed82 = t373;
    *(uint8_t*)0x7fff001fed81 = t374;
    *(uint64_t*)0x7fff001fed80 = v5480;

    // 0x1806f8212: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t375;
    *(uint8_t*)0x7fff001fedf6 = t376;
    *(uint8_t*)0x7fff001fedf5 = t377;
    *(uint8_t*)0x7fff001fedf4 = t378;
    *(uint8_t*)0x7fff001fedf3 = t379;
    *(uint8_t*)0x7fff001fedf2 = t380;
    *(uint8_t*)0x7fff001fedf1 = t381;
    *(uint64_t*)0x7fff001fedf0 = v5502;

    // 0x1806f821e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t382;
    *(uint8_t*)0x7fff001fedfe = t383;
    *(uint8_t*)0x7fff001fedfd = t384;
    *(uint8_t*)0x7fff001fedfc = t385;
    *(uint8_t*)0x7fff001fedfb = t386;
    *(uint8_t*)0x7fff001fedfa = t387;
    *(uint8_t*)0x7fff001fedf9 = t388;
    *(uint64_t*)0x7fff001fedf8 = v5523;

    // 0x1806f8229: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v5546;

    // 0x1806f8237: mov r13d, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x1806f823f: and r13d, edx
    *(bytes<0>*)<sym> = t397;

    // 0x1806f8247: mov ecx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x1806f824a: and ecx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x1806f824c: add ecx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x1806f824e: add eax, r9d
    *(bytes<0>*)<sym> = t400;

    // 0x1806f8251: and eax, edx
    *(bytes<0>*)<sym> = t401;

    // 0x1806f8253: neg ecx
    *(bytes<0>*)<sym> = t402;

    // 0x1806f8255: add ecx, r9d
    *(bytes<0>*)<sym> = t403;

    // 0x1806f8258: add ecx, 0x4ff913
    *(bytes<0>*)<sym> = t404;

    // 0x1806f825e: and ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1806f8267: mov r8d, esi
    *(bytes<0>*)<sym> = t406;

    // 0x1806f826a: and r8d, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1806f827a: and ebx, 0xff8d920a
    *(bytes<0>*)<sym> = t408;

    // 0x1806f8282: cmp ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x1806f8288: cmp eax, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x1806f828b: adc esi, 0xffc6c905
    *(bytes<0>*)<sym> = t411;

    // 0x1806f8293: sub eax, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1806f8295: sub eax, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1806f82a0: and edx, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x1806f82a3: and esi, r15d
    *(bytes<0>*)<sym> = t415;

    // 0x1806f82b1: and r9d, 0x446b
    *(bytes<0>*)<sym> = t416;

    // 0x1806f82ba: cmp edx, esi
    *(bytes<0>*)<sym> = t417;

    // 0x1806f82d7: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x17;
    *(uint8_t*)0x7fff001fed2e = 0xd9;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0x58;
    *(uint8_t*)0x7fff001fed2b = 0x30;
    *(uint8_t*)0x7fff001fed2a = 0x65;
    *(uint8_t*)0x7fff001fed29 = 0x5d;
    *(uint64_t*)0x7fff001fed28 = v5823;

    // 0x1806f82db: or ebx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1806f82dd: neg ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1806f82e1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t420;

    // 0x1806f82ea: and edx, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1806f82ec: or edx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x1806f82ee: add edx, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x1806f82f1: cmp esi, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x1806f82fc: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t425;
    *(uint8_t*)0x7fff001fee46 = t426;
    *(uint8_t*)0x7fff001fee45 = t427;
    *(uint8_t*)0x7fff001fee44 = t428;
    *(uint8_t*)0x7fff001fee43 = t429;
    *(uint8_t*)0x7fff001fee42 = t430;
    *(uint8_t*)0x7fff001fee41 = t431;
    *(uint64_t*)0x7fff001fee40 = v5904;

    // 0x1806f8303: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t432;
    *(uint8_t*)0x7fff001fee7e = t433;
    *(uint8_t*)0x7fff001fee7d = t434;
    *(uint8_t*)0x7fff001fee7c = t435;
    *(uint8_t*)0x7fff001fee7b = t436;
    *(uint8_t*)0x7fff001fee7a = t437;
    *(uint8_t*)0x7fff001fee79 = t438;
    *(uint64_t*)0x7fff001fee78 = v5917;

    // 0x1806f830c: sub r13d, edx
    *(bytes<0>*)<sym> = t439;

    // 0x1806f831c: add r13d, 0x2235
    *(bytes<0>*)<sym> = t440;

    // 0x1806f8338: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t441;
    *(uint8_t*)0x7fff001fee2e = t442;
    *(uint8_t*)0x7fff001fee2d = t443;
    *(uint8_t*)0x7fff001fee2c = t444;
    *(uint8_t*)0x7fff001fee2b = t445;
    *(uint8_t*)0x7fff001fee2a = t446;
    *(uint8_t*)0x7fff001fee29 = t447;
    *(uint64_t*)0x7fff001fee28 = v5992;

    // 0x1806f8365: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t448;
    *(uint8_t*)0x7fff001feebe = t449;
    *(uint8_t*)0x7fff001feebd = t450;
    *(uint8_t*)0x7fff001feebc = t451;
    *(uint8_t*)0x7fff001feebb = t452;
    *(uint8_t*)0x7fff001feeba = t453;
    *(uint8_t*)0x7fff001feeb9 = t454;
    *(uint64_t*)0x7fff001feeb8 = v6058;

    // 0x1806f8374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6079;

    // 0x1806f845d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t455;
    *(uint8_t*)0x7fff001feec6 = t456;
    *(uint8_t*)0x7fff001feec5 = t457;
    *(uint8_t*)0x7fff001feec4 = t458;
    *(uint8_t*)0x7fff001feec3 = t459;
    *(uint8_t*)0x7fff001feec2 = t460;
    *(uint8_t*)0x7fff001feec1 = t461;
    *(uint64_t*)0x7fff001feec0 = v6329;

    // 0x1806f8479: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t462;
    *(uint8_t*)0x7fff001feee6 = t463;
    *(uint8_t*)0x7fff001feee5 = t464;
    *(uint8_t*)0x7fff001feee4 = t465;
    *(uint8_t*)0x7fff001feee3 = t466;
    *(uint8_t*)0x7fff001feee2 = t467;
    *(uint8_t*)0x7fff001feee1 = t468;
    *(uint64_t*)0x7fff001feee0 = v6364;

    // 0x1806f8498: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v6421;

    // 0x1806f84fa: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f8501: cmp rdi, r9
    *(bytes<0>*)<sym> = v6529;

    // 0x1806f8553: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6696;

    // 0x1806f8588: mov qword ptr [r13 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6745;

    // 0x1806f85e2: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0xc7;
    *(uint8_t*)0x7fff001fefd9 = 0x6e;
    *(uint64_t*)0x7fff001fefd8 = v6836;

    // 0x1803b0901: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0906;

    // 0x1803b090e: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1803b0910;

    // 0x1824: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
