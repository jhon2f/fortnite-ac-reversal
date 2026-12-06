# Devirtualized pseudocode — chain driver_1403b6ed9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6ed9` |
| seed | `0x1b0ba1c17d15a6aa` |
| insns_emulated | `3148` |
| expected_insns | `781` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f6482356ee9eba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 755 |
| raw mem_writes | 5552 |
| stmts after lifting | 1781 |
| constant-only writes before fold | 943 |
| constant-only writes after fold  | 943 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 413 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0x3f6482356ee8cb8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f6482356ee9ebc
```

## CSE common sub-expressions

```
    t1 = (v4075 ^ v4071)
    t2 = (v4077 * v4071)
    t3 = (v4088 >> 0x3c)
    t4 = (v4097 >> 0x20)
    t5 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
    t6 = (v4115 ^ v4113)
    t7 = (v4117 * v4113)
    t8 = (v4128 >> 0x3c)
    t9 = (v4137 >> 0x20)
   t10 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t11 = (v4106 ^ v4084)
   t12 = (v4153 * v4071)
   t13 = (v4146 ^ v4124)
   t14 = (v4164 * v4113)
   t15 = (v4160 ^ v4171)
   t16 = (v4182 + v4175)
   t17 = (v4194 ^ v4192)
   t18 = (v4196 * v4192)
   t19 = (v4207 >> 0x3c)
   t20 = (v4216 >> 0x20)
   t21 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t22 = (v4225 ^ v4203)
   t23 = (v4232 * v4192)
   t24 = (v4239 ^ v4171)
   t25 = (v4250 ^ v4243)
   t26 = (v4261 ^ v4259)
   t27 = (v4263 * v4259)
   t28 = (v4274 >> 0x3c)
   t29 = (v4283 >> 0x20)
   t30 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t31 = (v4292 ^ v4270)
   t32 = (v4299 * v4259)
   t33 = (v4306 ^ v4171)
   t34 = (v4317 ^ v4310)
   t35 = (v4319 | v4252)
   t36 = concat(0x0, ((v4338 == 1) ? 0x1 : 0x0))
   t37 = (v4344 ^ v4342)
   t38 = (v4346 * v4342)
   t39 = (v4357 >> 0x3c)
   t40 = (v4366 >> 0x20)
   t41 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t42 = (v4375 ^ v4353)
   t43 = (v4382 * v4342)
   t44 = (v4389 ^ v4171)
   t45 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
   t46 = (v4425 ^ v4421)
   t47 = (v4427 * v4421)
   t48 = (v4438 >> 0x3c)
   t49 = (v4447 >> 0x20)
   t50 = (v4449 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t51 = zext<?>(v4463)
   t52 = (v4456 ^ v4434)
   t53 = (v4482 * v4421)
   t54 = (v4495 ^ v4493)
   t55 = (v4497 * v4493)
   t56 = (v4508 >> 0x3c)
   t57 = (v4517 >> 0x20)
   t58 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t59 = (v4526 ^ v4504)
   t60 = (v4533 * v4493)
   t61 = (v4540 ^ v4489)
   t62 = (v4553 ^ v4551)
   t63 = (v4555 * v4551)
   t64 = (v4566 >> 0x3c)
   t65 = (v4575 >> 0x20)
   t66 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t67 = (v4591 ^ v4544)
   t68 = (v4584 ^ v4562)
   t69 = (v4600 * v4551)
   t70 = (v4607 ^ v4489)
   t71 = (v4618 ^ v4611)
   t72 = (v4184 * v4464)
   t73 = (v4653 - v4627)
   t74 = (v4620 | v4593)
   t75 = concat(extract<63:8>(v4680), ((v4685 == 1) ? 0x1 : 0x0))
   t76 = (v4691 ^ v4689)
   t77 = (v4695 * v4689)
   t78 = (v4706 >> 0x3c)
   t79 = (v4715 >> 0x20)
   t80 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
   t81 = concat(extract<63:8>(v4680), 0x0)
   t82 = (v4724 ^ v4702)
   t83 = (v4738 * v4689)
   t84 = (v4745 ^ v4489)
   t85 = concat(0x0, ((v4771 == 1) ? 0x1 : 0x0))
   t86 = (v4777 ^ v4775)
   t87 = (v4779 * v4775)
   t88 = (v4790 >> 0x3c)
   t89 = (v4799 >> 0x20)
   t90 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t91 = (v4808 ^ v4786)
   t92 = (v4835 * v4775)
   t93 = (v4842 ^ v4489)
   t94 = (v4872 - v4864)
   t95 = (v4882 + v4874)
   t96 = (v4906 ^ v4904)
   t97 = (v4908 * v4904)
   t98 = (v4919 >> 0x3c)
   t99 = (v4928 >> 0x20)
  t100 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
  t101 = (v4946 ^ v4944)
  t102 = (v4948 * v4944)
  t103 = (v4959 >> 0x3c)
  t104 = (v4968 >> 0x20)
  t105 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
  t106 = (v4937 ^ v4915)
  t107 = (v4984 * v4904)
  t108 = (v4977 ^ v4955)
  t109 = (v4995 * v4944)
  t110 = (v4991 ^ v5002)
  t111 = (v5013 ^ v5006)
  t112 = (v5024 ^ v5022)
  t113 = (v5026 * v5022)
  t114 = (v5037 >> 0x3c)
  t115 = (v5046 >> 0x20)
  t116 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
  t117 = (v5055 ^ v5033)
  t118 = (v5062 * v5022)
  t119 = (v5069 ^ v5002)
  t120 = (v5080 ^ v5073)
  t121 = (v5091 ^ v5089)
  t122 = (v5093 * v5089)
  t123 = (v5104 >> 0x3c)
  t124 = (v5113 >> 0x20)
  t125 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
  t126 = (v5082 | v5015)
  t127 = (v5122 ^ v5100)
  t128 = (v5136 * v5089)
  t129 = (v5143 ^ v5002)
  t130 = (v5154 ^ v5147)
  t131 = (v5176 - v4896)
  t132 = (v5156 | v5129)
  t133 = concat(0x0, ((v5215 == 1) ? 0x1 : 0x0))
  t134 = (v5221 ^ v5219)
  t135 = (v5223 * v5219)
  t136 = (v5234 >> 0x3c)
  t137 = (v5243 >> 0x20)
  t138 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
  t139 = (v5252 ^ v5230)
  t140 = (v5294 * v5219)
  t141 = (v5301 ^ v5002)
  t142 = (v5305 - v4896)
  t143 = (v5330 ^ v5328)
  t144 = (v5332 * v5328)
  t145 = (v5343 >> 0x3c)
  t146 = (v5352 >> 0x20)
  t147 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
  t148 = (v5368 + v5320)
  t149 = (v5361 ^ v5339)
  t150 = (v5378 * v5328)
  t151 = (v5391 ^ v5389)
  t152 = (v5393 * v5389)
  t153 = (v5404 >> 0x3c)
  t154 = (v5413 >> 0x20)
  t155 = (v5415 >> (zext<64>(extract<7:0>(v5406)) & 0x3f))
  t156 = (v5422 ^ v5400)
  t157 = (v5429 * v5389)
  t158 = (v5436 ^ v5385)
  t159 = (v5447 ^ v5440)
  t160 = (v5458 ^ v5456)
  t161 = (v5460 * v5456)
  t162 = (v5471 >> 0x3c)
  t163 = (v5480 >> 0x20)
  t164 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t165 = (v5489 ^ v5467)
  t166 = (v5496 * v5456)
  t167 = (v5503 ^ v5385)
  t168 = (v5516 ^ v5514)
  t169 = (v5518 * v5514)
  t170 = (v5529 >> 0x3c)
  t171 = (v5538 >> 0x20)
  t172 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t173 = (v5554 ^ v5507)
  t174 = (v5556 | v5449)
  t175 = (v5547 ^ v5525)
  t176 = (v5570 * v5514)
  t177 = (v5577 ^ v5385)
  t178 = (v5588 ^ v5581)
  t179 = (v5624 - v5616)
  t180 = (v5590 | v5563)
  t181 = concat(0x0, ((v5663 == 1) ? 0x1 : 0x0))
  t182 = (v5687 - v4073)
  t183 = (v5699 ^ v5697)
  t184 = (v5701 * v5697)
  t185 = (v5712 >> 0x3c)
  t186 = (v5721 >> 0x20)
  t187 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
  t188 = (v5753 + v5685)
  t189 = (v5730 ^ v5708)
  t190 = (v5765 * v5697)
  t191 = (v5772 ^ v5385)
  t192 = (v5776 - v4896)
  t193 = (v5815 + v5807)
  t194 = (v5616 + v2792)
  t195 = (v5841 + v5833)
  t196 = (v5863 - v5865)
  t197 = (v5915 * v5867)
  t198 = (v5865 + v5917)
  t199 = -(v5968)
  t200 = (v6016 - v6008)
  t201 = (v6104 * v6106)
  t202 = (v6148 & v6158)
  t203 = (v6137 >> 0x2a)
  t204 = zext<?>(v6192)
  t205 = zext<?>(v6208)
  t206 = zext<?>(v6232)
  t207 = (v6233 << 0x2a)
  t208 = (v6255 - v6248)
  t209 = (v6265 + v6248)
  t210 = (v6300 * v6292)
  t211 = (v6306 - v6302)
  t212 = (v6290 + v6302)
  t213 = (v6292 - v6302)
  t214 = (v6440 + v4846)
  t215 = (v6641 + v5855)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2805)
  t301 = extract<55:48>(v2805)
  t302 = extract<47:40>(v2805)
  t303 = extract<39:32>(v2805)
  t304 = extract<31:24>(v2805)
  t305 = extract<23:16>(v2805)
  t306 = extract<15:8>(v2805)
  t307 = extract<63:56>(v2972)
  t308 = extract<55:48>(v2972)
  t309 = extract<47:40>(v2972)
  t310 = extract<39:32>(v2972)
  t311 = extract<31:24>(v2972)
  t312 = extract<23:16>(v2972)
  t313 = extract<15:8>(v2972)
  t314 = extract<63:56>(v2985)
  t315 = extract<55:48>(v2985)
  t316 = extract<47:40>(v2985)
  t317 = extract<39:32>(v2985)
  t318 = extract<31:24>(v2985)
  t319 = extract<23:16>(v2985)
  t320 = extract<15:8>(v2985)
  t321 = extract<63:56>(v2998)
  t322 = extract<55:48>(v2998)
  t323 = extract<47:40>(v2998)
  t324 = extract<39:32>(v2998)
  t325 = extract<31:24>(v2998)
  t326 = extract<23:16>(v2998)
  t327 = extract<15:8>(v2998)
  t328 = extract<63:56>(v3013)
  t329 = extract<55:48>(v3013)
  t330 = extract<47:40>(v3013)
  t331 = extract<39:32>(v3013)
  t332 = extract<31:24>(v3013)
  t333 = extract<23:16>(v3013)
  t334 = extract<15:8>(v3013)
  t335 = extract<63:56>(v3028)
  t336 = extract<55:48>(v3028)
  t337 = extract<47:40>(v3028)
  t338 = extract<39:32>(v3028)
  t339 = extract<31:24>(v3028)
  t340 = extract<23:16>(v3028)
  t341 = extract<15:8>(v3028)
  t342 = extract<63:56>(v3041)
  t343 = extract<55:48>(v3041)
  t344 = extract<47:40>(v3041)
  t345 = extract<39:32>(v3041)
  t346 = extract<31:24>(v3041)
  t347 = extract<23:16>(v3041)
  t348 = extract<15:8>(v3041)
  t349 = extract<63:56>(v3054)
  t350 = extract<55:48>(v3054)
  t351 = extract<47:40>(v3054)
  t352 = extract<39:32>(v3054)
  t353 = extract<31:24>(v3054)
  t354 = extract<23:16>(v3054)
  t355 = extract<15:8>(v3054)
  t356 = (v4393 - v4400)
  t357 = (extract<31:0>(v4419) & extract<31:0>(v4340))
  t358 = extract<63:56>(v4464)
  t359 = extract<55:48>(v4464)
  t360 = extract<47:40>(v4464)
  t361 = extract<39:32>(v4464)
  t362 = extract<31:24>(v4463)
  t363 = extract<23:16>(v4463)
  t364 = extract<15:8>(v4463)
  t365 = (v4749 - v4756)
  t366 = extract<63:56>(v4846)
  t367 = extract<55:48>(v4846)
  t368 = extract<47:40>(v4846)
  t369 = extract<39:32>(v4846)
  t370 = extract<31:24>(v4846)
  t371 = extract<23:16>(v4846)
  t372 = extract<15:8>(v4846)
  t373 = extract<63:56>(v5897)
  t374 = extract<55:48>(v5897)
  t375 = extract<47:40>(v5897)
  t376 = extract<39:32>(v5897)
  t377 = extract<63:56>(v5855)
  t378 = extract<55:48>(v5855)
  t379 = extract<47:40>(v5855)
  t380 = extract<39:32>(v5855)
  t381 = extract<31:24>(v5855)
  t382 = extract<23:16>(v5855)
  t383 = extract<15:8>(v5855)
  t384 = extract<63:56>(v6052)
  t385 = extract<55:48>(v6052)
  t386 = extract<47:40>(v6052)
  t387 = extract<39:32>(v6052)
  t388 = extract<31:24>(v6052)
  t389 = extract<23:16>(v6052)
  t390 = extract<15:8>(v6052)
  t391 = extract<63:56>(v5757)
  t392 = extract<55:48>(v5757)
  t393 = extract<47:40>(v5757)
  t394 = extract<39:32>(v5757)
  t395 = extract<31:24>(v5757)
  t396 = extract<23:16>(v5757)
  t397 = extract<15:8>(v5757)
  t398 = extract<63:56>(v6116)
  t399 = extract<55:48>(v6116)
  t400 = extract<47:40>(v6116)
  t401 = extract<39:32>(v6116)
  t402 = extract<31:24>(v6116)
  t403 = extract<23:16>(v6116)
  t404 = extract<15:8>(v6116)
  t405 = extract<31:0>(v6176)
  t406 = (extract<31:0>(v6176) + zext<?>(v6202))
  t407 = (v6208 - (v6192 + zext<?>(v6226)))
  t408 = extract<63:56>(v6269)
  t409 = extract<55:48>(v6269)
  t410 = extract<47:40>(v6269)
  t411 = extract<39:32>(v6269)
  t412 = extract<31:24>(v6269)
  t413 = extract<23:16>(v6269)
  t414 = extract<15:8>(v6269)
  t415 = extract<63:56>(v6356)
  t416 = extract<55:48>(v6356)
  t417 = extract<47:40>(v6356)
  t418 = extract<39:32>(v6356)
  t419 = extract<31:24>(v6356)
  t420 = extract<23:16>(v6356)
  t421 = extract<15:8>(v6356)
  t422 = extract<63:56>(v6391)
  t423 = extract<55:48>(v6391)
  t424 = extract<47:40>(v6391)
  t425 = extract<39:32>(v6391)
  t426 = extract<31:24>(v6391)
  t427 = extract<23:16>(v6391)
  t428 = extract<15:8>(v6391)
  t429 = extract<7:0>(v6715)
  t430 = (0x2 * extract<7:0>(v6715))
  t431 = (0x3 * extract<7:0>(v6715))
  t432 = (0x4 * extract<7:0>(v6715))
  t433 = (0x5 * extract<7:0>(v6715))
  t434 = (0x6 * extract<7:0>(v6715))
  t435 = (0x7 * extract<7:0>(v6715))
  t436 = (0x8 * extract<7:0>(v6715))
  t437 = (0x9 * extract<7:0>(v6715))
  t438 = (0xa * extract<7:0>(v6715))
  t439 = (0xb * extract<7:0>(v6715))
  t440 = (0xc * extract<7:0>(v6715))
  t441 = (0xd * extract<7:0>(v6715))
  t442 = (0xe * extract<7:0>(v6715))
  t443 = (0xf * extract<7:0>(v6715))
  t444 = (0x10 * extract<7:0>(v6715))
  t445 = (0x11 * extract<7:0>(v6715))
  t446 = (0x12 * extract<7:0>(v6715))
  t447 = (0x13 * extract<7:0>(v6715))
  t448 = (0x14 * extract<7:0>(v6715))
  t449 = (0x15 * extract<7:0>(v6715))
  t450 = (0x16 * extract<7:0>(v6715))
  t451 = (0x17 * extract<7:0>(v6715))
  t452 = (0x18 * extract<7:0>(v6715))
  t453 = (0x19 * extract<7:0>(v6715))
  t454 = (0x1a * extract<7:0>(v6715))
  t455 = (0x1b * extract<7:0>(v6715))
  t456 = (0x1c * extract<7:0>(v6715))
  t457 = (0x1d * extract<7:0>(v6715))
  t458 = (0x1e * extract<7:0>(v6715))
  t459 = (0x1f * extract<7:0>(v6715))
  t460 = (0x20 * extract<7:0>(v6715))
  t461 = (0x21 * extract<7:0>(v6715))
  t462 = (0x22 * extract<7:0>(v6715))
  t463 = (0x23 * extract<7:0>(v6715))
  t464 = (0x24 * extract<7:0>(v6715))
  t465 = (0x25 * extract<7:0>(v6715))
  t466 = (0x26 * extract<7:0>(v6715))
  t467 = (0x27 * extract<7:0>(v6715))
  t468 = (0x28 * extract<7:0>(v6715))
  t469 = (0x29 * extract<7:0>(v6715))
  t470 = (0x2a * extract<7:0>(v6715))
  t471 = (0x2b * extract<7:0>(v6715))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bda00d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14082bd7b: mov rbp, rsp
    rbp = v2770;

    // 0x14082bd85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14082bd8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14082bd99: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14082bdc4: mov r9, rdx
    r9 = v2851;

    // 0x14082bdc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14082be1f: mov r10, r9
    r10 = v2853;

    // 0x14082be40: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14082be4c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14082be55: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14082be64: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14082be6c: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x14082be78: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14082be80: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x14082be8f: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14082be9e: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14082befe: add rdi, rdx
    rdi = v2955;

    // 0x14082bf22: mov r13, rsi
    r13 = v3166;

    // 0x14082bf39: sub rcx, rdx
    rcx = v3229;

    // 0x14082bf4c: add rdi, rdx
    rdi = v3255;

    // 0x14082bf53: add rdi, rsi
    rdi = v3263;

    // 0x14082bf56: mov rcx, r11
    rcx = v3026;

    // 0x14082bf67: mov rax, rcx
    rax = v3285;

    // 0x14082bf6d: mov rsi, rax
    rsi = v3296;

    // 0x14082bf93: add rax, rsi
    rax = v3301;

    // 0x14082bfc6: mov rcx, rax
    rcx = v3331;

    // 0x14082bfd1: mov r10, rax
    r10 = v3331;

    // 0x14082c008: mov r9, rax
    r9 = v3331;

    // 0x14082c05d: mov r9, rax
    r9 = v3672;

    // 0x14082c060: mov rsi, r11
    rsi = v3026;

    // 0x14082c071: mov rax, rsi
    rax = v3683;

    // 0x14082c077: mov rcx, rax
    rcx = v3694;

    // 0x14082c090: mov rax, r11
    rax = v3026;

    // 0x14082c0ae: mov r10, rax
    r10 = v3754;

    // 0x14082c0b1: add r10, rcx
    r10 = v3699;

    // 0x14082c0c0: lea rax, [r10 + rsi]
    rax = v3785;

    // 0x14082c0c7: add rsi, rsi
    rsi = v3789;

    // 0x14082c0ca: mov rcx, rax
    rcx = v3787;

    // 0x14082c0cd: sub rax, rsi
    rax = v3787;

    // 0x14082c0d3: mov rsi, r10
    rsi = v3769;

    // 0x14082c0dc: mov rdx, r10
    rdx = v3769;

    // 0x14082c0ef: mov r8, r10
    r8 = v3769;

    // 0x14082c11d: mov rdx, r9
    rdx = v3679;

    // 0x14082c12e: mov rax, rsi
    rax = v3970;

    // 0x14082c13f: mov r9, qword ptr [rbp - 0x38]
    r9 = v2818;

    // 0x14082c14d: sub rcx, rax
    rcx = v4014;

    // 0x14082c15d: add rax, rdx
    rax = v3957;

    // 0x14082c165: add rsi, rax
    rsi = v4040;

    // 0x14082c176: mov r11, qword ptr [rbp - 0x68]
    r11 = v2985;

    // 0x14082c17a: mov r10, r11
    r10 = v4073;

    // 0x14082c17d: xor r10, r8
    r10 = t1;

    // 0x14082c180: imul r10, r8
    r10 = t2;

    // 0x14082c184: mov rcx, r10
    rcx = v4084;

    // 0x14082c187: shr rcx, 0x3c
    rcx = t3;

    // 0x14082c18b: mov rdx, r10
    rdx = v4084;

    // 0x14082c18e: shr rdx, 0x20
    rdx = t4;

    // 0x14082c192: shr rdx, cl
    rdx = t5;

    // 0x14082c19f: mov r14, r11
    r14 = v4073;

    // 0x14082c1a2: xor r14, rbx
    r14 = t6;

    // 0x14082c1a5: imul r14, rbx
    r14 = t7;

    // 0x14082c1a9: mov rcx, r14
    rcx = v4124;

    // 0x14082c1ac: shr rcx, 0x3c
    rcx = t8;

    // 0x14082c1b0: mov rax, r14
    rax = v4124;

    // 0x14082c1b3: shr rax, 0x20
    rax = t9;

    // 0x14082c1b7: shr rax, cl
    rax = t10;

    // 0x14082c1ba: xor rdx, r10
    rdx = t11;

    // 0x14082c1bd: imul rdx, r8
    rdx = t12;

    // 0x14082c1c1: xor rax, r14
    rax = t13;

    // 0x14082c1c4: imul rax, rbx
    rax = t14;

    // 0x14082c1c8: xor rdx, rax
    rdx = t15;

    // 0x14082c1d5: add r10, rdx
    r10 = t16;

    // 0x14082c1e2: mov r8, r11
    r8 = v4073;

    // 0x14082c1e5: xor r8, rdx
    r8 = t17;

    // 0x14082c1e8: imul r8, rdx
    r8 = t18;

    // 0x14082c1ec: mov rcx, r8
    rcx = v4203;

    // 0x14082c1ef: shr rcx, 0x3c
    rcx = t19;

    // 0x14082c1f3: mov rbx, r8
    rbx = v4203;

    // 0x14082c1f6: shr rbx, 0x20
    rbx = t20;

    // 0x14082c1fa: shr rbx, cl
    rbx = t21;

    // 0x14082c1fd: xor rbx, r8
    rbx = t22;

    // 0x14082c200: imul rbx, rdx
    rbx = t23;

    // 0x14082c204: xor rbx, rax
    rbx = t24;

    // 0x14082c211: xor rdx, rbx
    rdx = t25;

    // 0x14082c21e: mov rbx, r11
    rbx = v4073;

    // 0x14082c221: xor rbx, r8
    rbx = t26;

    // 0x14082c224: imul rbx, r8
    rbx = t27;

    // 0x14082c228: mov rcx, rbx
    rcx = v4270;

    // 0x14082c22b: shr rcx, 0x3c
    rcx = t28;

    // 0x14082c22f: mov r14, rbx
    r14 = v4270;

    // 0x14082c232: shr r14, 0x20
    r14 = t29;

    // 0x14082c236: shr r14, cl
    r14 = t30;

    // 0x14082c239: xor r14, rbx
    r14 = t31;

    // 0x14082c23c: imul r14, r8
    r14 = t32;

    // 0x14082c240: xor r14, rax
    r14 = t33;

    // 0x14082c24d: xor rcx, r14
    rcx = t34;

    // 0x14082c252: or rcx, rdx
    rcx = t35;

    // 0x14082c255: sete bl
    rbx = t36;

    // 0x14082c262: mov r8, r11
    r8 = v4073;

    // 0x14082c265: xor r8, rdx
    r8 = t37;

    // 0x14082c268: imul r8, rdx
    r8 = t38;

    // 0x14082c26c: mov rcx, r8
    rcx = v4353;

    // 0x14082c26f: shr rcx, 0x3c
    rcx = t39;

    // 0x14082c273: mov r14, r8
    r14 = v4353;

    // 0x14082c276: shr r14, 0x20
    r14 = t40;

    // 0x14082c27a: shr r14, cl
    r14 = t41;

    // 0x14082c27d: xor r14, r8
    r14 = t42;

    // 0x14082c280: imul r14, rdx
    r14 = t43;

    // 0x14082c284: xor r14, rax
    r14 = t44;

    // 0x14082c296: sete cl
    rcx = t45;

    // 0x14082c299: mov rsi, rcx
    rsi = v4417;

    // 0x14082c2a6: mov r13, qword ptr [rbp - 0x48]
    r13 = v3013;

    // 0x14082c2aa: mov r14, r13
    r14 = v4423;

    // 0x14082c2ad: xor r14, r8
    r14 = t46;

    // 0x14082c2b0: imul r14, r8
    r14 = t47;

    // 0x14082c2b4: mov rcx, r14
    rcx = v4434;

    // 0x14082c2b7: shr rcx, 0x3c
    rcx = t48;

    // 0x14082c2bb: mov rax, r14
    rax = v4434;

    // 0x14082c2be: shr rax, 0x20
    rax = t49;

    // 0x14082c2c2: shr rax, cl
    rax = t50;

    // 0x14082c2c5: and esi, ebx
    rsi = t51;

    // 0x14082c2cb: xor rax, r14
    rax = t52;

    // 0x14082c2ce: imul rax, r8
    rax = t53;

    // 0x14082c2dc: mov r14, r13
    r14 = v4423;

    // 0x14082c2df: xor r14, rbx
    r14 = t54;

    // 0x14082c2e2: imul r14, rbx
    r14 = t55;

    // 0x14082c2e6: mov rcx, r14
    rcx = v4504;

    // 0x14082c2e9: shr rcx, 0x3c
    rcx = t56;

    // 0x14082c2ed: mov r8, r14
    r8 = v4504;

    // 0x14082c2f0: shr r8, 0x20
    r8 = t57;

    // 0x14082c2f4: shr r8, cl
    r8 = t58;

    // 0x14082c2f7: xor r8, r14
    r8 = t59;

    // 0x14082c2fa: imul r8, rbx
    r8 = t60;

    // 0x14082c2fe: xor r8, rax
    r8 = t61;

    // 0x14082c30b: mov r14, r13
    r14 = v4423;

    // 0x14082c30e: xor r14, rbx
    r14 = t62;

    // 0x14082c311: imul r14, rbx
    r14 = t63;

    // 0x14082c315: mov rcx, r14
    rcx = v4562;

    // 0x14082c318: shr rcx, 0x3c
    rcx = t64;

    // 0x14082c31c: mov r15, r14
    r15 = v4562;

    // 0x14082c31f: shr r15, 0x20
    r15 = t65;

    // 0x14082c323: shr r15, cl
    r15 = t66;

    // 0x14082c330: xor rcx, r8
    rcx = t67;

    // 0x14082c333: xor r15, r14
    r15 = t68;

    // 0x14082c336: imul r15, rbx
    r15 = t69;

    // 0x14082c33a: xor r15, rax
    r15 = t70;

    // 0x14082c347: xor rbx, r15
    rbx = t71;

    // 0x14082c34a: imul r10, rsi
    r10 = t72;

    // 0x14082c34e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3095;

    // 0x14082c366: sub r8, r10
    r8 = t73;

    // 0x14082c375: or rbx, rcx
    rbx = t74;

    // 0x14082c378: sete bl
    rbx = t75;

    // 0x14082c385: mov r15, r13
    r15 = v4423;

    // 0x14082c388: mov rsi, r13
    rsi = v4423;

    // 0x14082c38b: xor r15, r14
    r15 = t76;

    // 0x14082c38e: imul r15, r14
    r15 = t77;

    // 0x14082c392: mov rcx, r15
    rcx = v4702;

    // 0x14082c395: shr rcx, 0x3c
    rcx = t78;

    // 0x14082c399: mov r13, r15
    r13 = v4702;

    // 0x14082c39c: shr r13, 0x20
    r13 = t79;

    // 0x14082c3a0: shr r13, cl
    r13 = t80;

    // 0x14082c3a3: and bl, dl
    rbx = t81;

    // 0x14082c3a5: xor r13, r15
    r13 = t82;

    // 0x14082c3a8: imul r13, r14
    r13 = t83;

    // 0x14082c3ac: xor r13, rax
    r13 = t84;

    // 0x14082c3be: sete dl
    rdx = t85;

    // 0x14082c3cb: mov r15, rsi
    r15 = v4693;

    // 0x14082c3ce: xor r15, r14
    r15 = t86;

    // 0x14082c3d1: imul r15, r14
    r15 = t87;

    // 0x14082c3d5: mov rcx, r15
    rcx = v4786;

    // 0x14082c3d8: shr rcx, 0x3c
    rcx = t88;

    // 0x14082c3dc: mov rsi, r15
    rsi = v4786;

    // 0x14082c3df: shr rsi, 0x20
    rsi = t89;

    // 0x14082c3e3: shr rsi, cl
    rsi = t90;

    // 0x14082c3ef: xor rsi, r15
    rsi = t91;

    // 0x14082c3f2: imul rsi, r14
    rsi = t92;

    // 0x14082c3f6: xor rsi, rax
    rsi = t93;

    // 0x14082c3fd: add r8, r10
    r8 = v4627;

    // 0x14082c400: mov rax, rsi
    rax = v4846;

    // 0x14082c403: sub rax, r8
    rax = t94;

    // 0x14082c410: add r12, rax
    r12 = t95;

    // 0x14082c417: add r12, r8
    r12 = v4864;

    // 0x14082c424: mov rbx, r11
    rbx = v4073;

    // 0x14082c427: xor rbx, r8
    rbx = t96;

    // 0x14082c42a: imul rbx, r8
    rbx = t97;

    // 0x14082c42e: mov rcx, rbx
    rcx = v4915;

    // 0x14082c431: shr rcx, 0x3c
    rcx = t98;

    // 0x14082c435: mov r10, rbx
    r10 = v4915;

    // 0x14082c438: shr r10, 0x20
    r10 = t99;

    // 0x14082c43c: shr r10, cl
    r10 = t100;

    // 0x14082c449: mov r13, r11
    r13 = v4073;

    // 0x14082c44c: xor r13, r14
    r13 = t101;

    // 0x14082c44f: imul r13, r14
    r13 = t102;

    // 0x14082c453: mov rcx, r13
    rcx = v4955;

    // 0x14082c456: shr rcx, 0x3c
    rcx = t103;

    // 0x14082c45a: mov rax, r13
    rax = v4955;

    // 0x14082c45d: shr rax, 0x20
    rax = t104;

    // 0x14082c461: shr rax, cl
    rax = t105;

    // 0x14082c464: xor r10, rbx
    r10 = t106;

    // 0x14082c467: imul r10, r8
    r10 = t107;

    // 0x14082c46b: xor rax, r13
    rax = t108;

    // 0x14082c46e: imul rax, r14
    rax = t109;

    // 0x14082c472: xor r10, rax
    r10 = t110;

    // 0x14082c47f: xor r8, r10
    r8 = t111;

    // 0x14082c48c: mov rbx, r11
    rbx = v4073;

    // 0x14082c48f: xor rbx, r10
    rbx = t112;

    // 0x14082c492: imul rbx, r10
    rbx = t113;

    // 0x14082c496: mov rcx, rbx
    rcx = v5033;

    // 0x14082c499: shr rcx, 0x3c
    rcx = t114;

    // 0x14082c49d: mov r14, rbx
    r14 = v5033;

    // 0x14082c4a0: shr r14, 0x20
    r14 = t115;

    // 0x14082c4a4: shr r14, cl
    r14 = t116;

    // 0x14082c4a7: xor r14, rbx
    r14 = t117;

    // 0x14082c4aa: imul r14, r10
    r14 = t118;

    // 0x14082c4ae: xor r14, rax
    r14 = t119;

    // 0x14082c4bb: xor rbx, r14
    rbx = t120;

    // 0x14082c4c8: mov r14, r11
    r14 = v4073;

    // 0x14082c4cb: xor r14, r10
    r14 = t121;

    // 0x14082c4ce: imul r14, r10
    r14 = t122;

    // 0x14082c4d2: mov rcx, r14
    rcx = v5100;

    // 0x14082c4d5: shr rcx, 0x3c
    rcx = t123;

    // 0x14082c4d9: mov r13, r14
    r13 = v5100;

    // 0x14082c4dc: shr r13, 0x20
    r13 = t124;

    // 0x14082c4e0: shr r13, cl
    r13 = t125;

    // 0x14082c4e3: or rbx, r8
    rbx = t126;

    // 0x14082c4e6: xor r13, r14
    r13 = t127;

    // 0x14082c4e9: imul r13, r10
    r13 = t128;

    // 0x14082c4ed: xor r13, rax
    r13 = t129;

    // 0x14082c4fa: xor rcx, r13
    rcx = t130;

    // 0x14082c4fd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x14082c507: mov r10, r9
    r10 = v3997;

    // 0x14082c514: sub r14, r12
    r14 = t131;

    // 0x14082c525: or rcx, rbx
    rcx = t132;

    // 0x14082c528: sete dl
    rdx = t133;

    // 0x14082c535: mov r13, r11
    r13 = v4073;

    // 0x14082c538: xor r13, rbx
    r13 = t134;

    // 0x14082c53b: imul r13, rbx
    r13 = t135;

    // 0x14082c53f: mov rcx, r13
    rcx = v5230;

    // 0x14082c542: shr rcx, 0x3c
    rcx = t136;

    // 0x14082c546: mov r8, r13
    r8 = v5230;

    // 0x14082c549: shr r8, 0x20
    r8 = t137;

    // 0x14082c54d: shr r8, cl
    r8 = t138;

    // 0x14082c55a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4052;

    // 0x14082c565: mov rsi, rdx
    rsi = v5274;

    // 0x14082c56c: xor r8, r13
    r8 = t139;

    // 0x14082c56f: imul r8, rbx
    r8 = t140;

    // 0x14082c573: xor r8, rax
    r8 = t141;

    // 0x14082c576: sub r8, r12
    r8 = t142;

    // 0x14082c579: sub r8, r14
    r8 = v5312;

    // 0x14082c586: mov rdi, r11
    rdi = v4073;

    // 0x14082c589: xor rdi, rax
    rdi = t143;

    // 0x14082c58c: imul rdi, rax
    rdi = t144;

    // 0x14082c590: mov rcx, rdi
    rcx = v5339;

    // 0x14082c593: shr rcx, 0x3c
    rcx = t145;

    // 0x14082c597: mov r13, rdi
    r13 = v5339;

    // 0x14082c59a: shr r13, 0x20
    r13 = t146;

    // 0x14082c59e: shr r13, cl
    r13 = t147;

    // 0x14082c5ab: add rbx, r8
    rbx = t148;

    // 0x14082c5ae: xor r13, rdi
    r13 = t149;

    // 0x14082c5b1: imul r13, rax
    r13 = t150;

    // 0x14082c5bf: mov rdi, r11
    rdi = v4073;

    // 0x14082c5c2: xor rdi, rax
    rdi = t151;

    // 0x14082c5c5: imul rdi, rax
    rdi = t152;

    // 0x14082c5c9: mov rcx, rdi
    rcx = v5400;

    // 0x14082c5cc: shr rcx, 0x3c
    rcx = t153;

    // 0x14082c5d0: mov r8, rdi
    r8 = v5400;

    // 0x14082c5d3: shr r8, 0x20
    r8 = t154;

    // 0x14082c5d7: shr r8, cl
    r8 = t155;

    // 0x14082c5da: xor r8, rdi
    r8 = t156;

    // 0x14082c5dd: imul r8, rax
    r8 = t157;

    // 0x14082c5e1: xor r8, r13
    r8 = t158;

    // 0x14082c5ee: xor rdx, r8
    rdx = t159;

    // 0x14082c5fb: mov r9, r11
    r9 = v4073;

    // 0x14082c5fe: xor r9, r8
    r9 = t160;

    // 0x14082c601: imul r9, r8
    r9 = t161;

    // 0x14082c605: mov rcx, r9
    rcx = v5467;

    // 0x14082c608: shr rcx, 0x3c
    rcx = t162;

    // 0x14082c60c: mov rdi, r9
    rdi = v5467;

    // 0x14082c60f: shr rdi, 0x20
    rdi = t163;

    // 0x14082c613: shr rdi, cl
    rdi = t164;

    // 0x14082c616: xor rdi, r9
    rdi = t165;

    // 0x14082c619: imul rdi, r8
    rdi = t166;

    // 0x14082c61d: xor rdi, r13
    rdi = t167;

    // 0x14082c62a: mov rax, r11
    rax = v4073;

    // 0x14082c62d: xor rax, r8
    rax = t168;

    // 0x14082c630: imul rax, r8
    rax = t169;

    // 0x14082c634: mov rcx, rax
    rcx = v5525;

    // 0x14082c637: shr rcx, 0x3c
    rcx = t170;

    // 0x14082c63b: mov r9, rax
    r9 = v5525;

    // 0x14082c63e: shr r9, 0x20
    r9 = t171;

    // 0x14082c642: shr r9, cl
    r9 = t172;

    // 0x14082c64f: xor rcx, rdi
    rcx = t173;

    // 0x14082c652: or rcx, rdx
    rcx = t174;

    // 0x14082c655: xor r9, rax
    r9 = t175;

    // 0x14082c658: imul r9, r8
    r9 = t176;

    // 0x14082c65c: xor r9, r13
    r9 = t177;

    // 0x14082c669: xor rax, r9
    rax = t178;

    // 0x14082c670: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2853;

    // 0x14082c676: mov rdi, r10
    rdi = v5174;

    // 0x14082c680: add r9, r12
    r9 = v4896;

    // 0x14082c68d: sub r8, r9
    r8 = t179;

    // 0x14082c69e: or rax, rcx
    rax = t180;

    // 0x14082c6a1: sete r15b
    r15 = t181;

    // 0x14082c6b1: mov rdi, r11
    rdi = v4073;

    // 0x14082c6b4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2972;

    // 0x14082c6bb: sub r10, r11
    r10 = t182;

    // 0x14082c6c8: mov rdx, rdi
    rdx = v5685;

    // 0x14082c6cb: xor rdx, r11
    rdx = t183;

    // 0x14082c6ce: imul rdx, r11
    rdx = t184;

    // 0x14082c6d2: mov rcx, rdx
    rcx = v5708;

    // 0x14082c6d5: shr rcx, 0x3c
    rcx = t185;

    // 0x14082c6d9: mov rax, rdx
    rax = v5708;

    // 0x14082c6dc: shr rax, 0x20
    rax = t186;

    // 0x14082c6e0: shr rax, cl
    rax = t187;

    // 0x14082c6ea: or rsi, r15
    rsi = v5739;

    // 0x14082c6ed: imul r10, rsi
    r10 = v5689;

    // 0x14082c6f1: add r10, rdi
    r10 = t188;

    // 0x14082c6f4: xor rax, rdx
    rax = t189;

    // 0x14082c6f7: imul rax, r11
    rax = t190;

    // 0x14082c6fb: xor rax, r13
    rax = t191;

    // 0x14082c6fe: sub rax, r12
    rax = t192;

    // 0x14082c701: sub rax, r14
    rax = v5783;

    // 0x14082c704: sub rax, rbx
    rax = v5791;

    // 0x14082c707: sub rax, r8
    rax = v5799;

    // 0x14082c714: add rcx, rax
    rcx = t193;

    // 0x14082c717: add r9, qword ptr [rbp - 0x58]
    r9 = t194;

    // 0x14082c71b: add r9, r8
    r9 = v5825;

    // 0x14082c728: add rbx, r9
    rbx = t195;

    // 0x14082c72f: add rbx, rcx
    rbx = v5843;

    // 0x14082c732: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x14082c739: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3028;

    // 0x14082c740: sub rdi, r9
    rdi = t196;

    // 0x14082c743: mov rax, qword ptr [rbp - 0x28]
    rax = v4663;

    // 0x14082c747: or rax, qword ptr [rbp - 0x20]
    rax = v4817;

    // 0x14082c74f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4464;

    // 0x14082c753: or rcx, rax
    rcx = v5895;

    // 0x14082c75a: mov rax, rcx
    rax = v5897;

    // 0x14082c75d: imul rax, rdi
    rax = t197;

    // 0x14082c761: add r9, rax
    r9 = t198;

    // 0x14082c764: mov r8, qword ptr [rbp - 0x18]
    r8 = v5274;

    // 0x14082c768: or r8, qword ptr [rbp - 0x40]
    r8 = v5186;

    // 0x14082c76c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x14082c779: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3067;

    // 0x14082c780: mov rdx, r13
    rdx = v5957;

    // 0x14082c786: mov rcx, r9
    rcx = v5921;

    // 0x14082c789: mov r9, qword ptr [rbp - 0x88]
    r9 = v3769;

    // 0x14082c790: sub r9, rcx
    r9 = t199;

    // 0x14082c797: sub rdx, rcx
    rdx = t199;

    // 0x14082c79a: add rcx, r9
    rcx = v5968;

    // 0x14082c79d: sub rdx, r9
    rdx = v5984;

    // 0x14082c7a0: add r9, rax
    r9 = v5917;

    // 0x14082c7a3: mov rax, rdi
    rax = v5867;

    // 0x14082c7a6: sub rax, r9
    rax = t200;

    // 0x14082c7a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5634;

    // 0x14082c7b1: add rcx, rdx
    rcx = v5992;

    // 0x14082c7b4: sub rax, rdx
    rax = v6018;

    // 0x14082c7bb: add rax, rcx
    rax = v6032;

    // 0x14082c7be: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x14082c7d0: mov r10, r15
    r10 = v5667;

    // 0x14082c7d3: or r10, rdi
    r10 = v6026;

    // 0x14082c7e0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2998;

    // 0x14082c7e7: imul rax, rcx
    rax = t201;

    // 0x14082c7ef: add rax, rcx
    rax = v6106;

    // 0x14082c7fa: mov rax, r13
    rax = v5957;

    // 0x14082c7fd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3041;

    // 0x14082c804: or rax, rdi
    rax = v6137;

    // 0x14082c807: lea rdx, [rdi + r13]
    rdx = v6137;

    // 0x14082c80b: mov rcx, rdx
    rcx = v6146;

    // 0x14082c81b: mov r9, r13
    r9 = v5957;

    // 0x14082c821: and rcx, rax
    rcx = t202;

    // 0x14082c824: shr rdi, 0x2a
    rdi = t203;

    // 0x14082c82f: or r14d, edi
    r14 = t204;

    // 0x14082c835: adc r13d, edi
    r13 = t205;

    // 0x14082c83e: sbb r13d, r14d
    r13 = t206;

    // 0x14082c841: shl r13, 0x2a
    r13 = t207;

    // 0x14082c845: or r13, rdx
    r13 = v6241;

    // 0x14082c848: mov rax, qword ptr [rbp - 0x48]
    rax = v3013;

    // 0x14082c84c: sub rax, r13
    rax = t208;

    // 0x14082c84f: imul rax, rsi
    rax = v6257;

    // 0x14082c853: add rax, r13
    rax = t209;

    // 0x14082c85e: mov rax, qword ptr [rbp - 0x98]
    rax = v3026;

    // 0x14082c865: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3679;

    // 0x14082c86f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5897;

    // 0x14082c873: imul rdx, rax
    rdx = t210;

    // 0x14082c877: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3970;

    // 0x14082c87b: sub rdi, rdx
    rdi = t211;

    // 0x14082c882: add rcx, rdx
    rcx = t212;

    // 0x14082c885: sub rax, rdx
    rax = t213;

    // 0x14082c888: add rcx, rdi
    rcx = v6320;

    // 0x14082c88b: sub rax, rdi
    rax = v6328;

    // 0x14082c892: add rax, rcx
    rax = v6336;

    // 0x14082c89d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3054;

    // 0x14082c8a4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3080;

    // 0x14082c8ab: sub rax, rcx
    rax = v6375;

    // 0x14082c8ae: imul rax, rsi
    rax = v6379;

    // 0x14082c8b2: add rax, rcx
    rax = v6387;

    // 0x14082c8e9: add rax, qword ptr [rbp - 0x78]
    rax = t214;

    // 0x14082c8f2: mov r8, qword ptr [rbp - 0x60]
    r8 = v2855;

    // 0x14082c8f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x14082c90a: add rcx, rax
    rcx = v6468;

    // 0x14082c91f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5877;

    // 0x14082c946: add rcx, rdi
    rcx = v6517;

    // 0x14082c94e: sub rdi, rcx
    rdi = v6513;

    // 0x14082c95b: add rdx, rdi
    rdx = v6539;

    // 0x14082c963: sub rdi, rdx
    rdi = v6531;

    // 0x14082c970: add rsi, rdi
    rsi = v6561;

    // 0x14082c978: sub rdi, rsi
    rdi = v6553;

    // 0x14082c97b: mov r9, rdi
    r9 = v6575;

    // 0x14082c988: add rdi, r9
    rdi = v6585;

    // 0x14082c98f: add rax, r8
    rax = v6454;

    // 0x14082c992: add rax, rcx
    rax = v6599;

    // 0x14082c995: add rax, rdx
    rax = v6607;

    // 0x14082c998: add rax, rsi
    rax = v6615;

    // 0x14082c99b: add rax, rdi
    rax = v6623;

    // 0x14082c9ab: add rcx, rbx
    rcx = t215;

    // 0x14082c9b5: pop rbp
    rbp = v2057;

    // 0x1403c7603: mov rsp, r12
    rsp = v6060;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6052;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5757;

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
    rsi = v6116;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6269;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6356;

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
    rdx = v6391;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c7613: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x1403b6ef0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bda01e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bda02f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14082bd7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14082bd89: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0xf5;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x34;
    *(uint8_t*)0x7fff001feddb = 0xd2;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0xad;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14082bd92: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t300;
    *(uint8_t*)0x7fff001fed6e = t301;
    *(uint8_t*)0x7fff001fed6d = t302;
    *(uint8_t*)0x7fff001fed6c = t303;
    *(uint8_t*)0x7fff001fed6b = t304;
    *(uint8_t*)0x7fff001fed6a = t305;
    *(uint8_t*)0x7fff001fed69 = t306;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14082bdab: cmp r8, rax
    *(bytes<0>*)<sym> = 0x28dd310719febcdb;

    // 0x14082bdae: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14082bdbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0x28dd310719febcdc;

    // 0x14082bdcf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2855;

    // 0x14082be22: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2853;

    // 0x14082be3d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf003160490ab62a8;

    // 0x14082be45: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t307;
    *(uint8_t*)0x7fff001fed96 = t308;
    *(uint8_t*)0x7fff001fed95 = t309;
    *(uint8_t*)0x7fff001fed94 = t310;
    *(uint8_t*)0x7fff001fed93 = t311;
    *(uint8_t*)0x7fff001fed92 = t312;
    *(uint8_t*)0x7fff001fed91 = t313;
    *(uint64_t*)0x7fff001fed90 = v2972;

    // 0x14082be51: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t314;
    *(uint8_t*)0x7fff001fedce = t315;
    *(uint8_t*)0x7fff001fedcd = t316;
    *(uint8_t*)0x7fff001fedcc = t317;
    *(uint8_t*)0x7fff001fedcb = t318;
    *(uint8_t*)0x7fff001fedca = t319;
    *(uint8_t*)0x7fff001fedc9 = t320;
    *(uint64_t*)0x7fff001fedc8 = v2985;

    // 0x14082be5d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t321;
    *(uint8_t*)0x7fff001fed7e = t322;
    *(uint8_t*)0x7fff001fed7d = t323;
    *(uint8_t*)0x7fff001fed7c = t324;
    *(uint8_t*)0x7fff001fed7b = t325;
    *(uint8_t*)0x7fff001fed7a = t326;
    *(uint8_t*)0x7fff001fed79 = t327;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x14082be74: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v3013;

    // 0x14082be88: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t335;
    *(uint8_t*)0x7fff001fed8e = t336;
    *(uint8_t*)0x7fff001fed8d = t337;
    *(uint8_t*)0x7fff001fed8c = t338;
    *(uint8_t*)0x7fff001fed8b = t339;
    *(uint8_t*)0x7fff001fed8a = t340;
    *(uint8_t*)0x7fff001fed89 = t341;
    *(uint64_t*)0x7fff001fed88 = v3028;

    // 0x14082be97: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t342;
    *(uint8_t*)0x7fff001fed76 = t343;
    *(uint8_t*)0x7fff001fed75 = t344;
    *(uint8_t*)0x7fff001fed74 = t345;
    *(uint8_t*)0x7fff001fed73 = t346;
    *(uint8_t*)0x7fff001fed72 = t347;
    *(uint8_t*)0x7fff001fed71 = t348;
    *(uint64_t*)0x7fff001fed70 = v3041;

    // 0x14082bea6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v3054;

    // 0x14082beb1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3067;

    // 0x14082bebc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3080;

    // 0x14082becc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3095;

    // 0x14082bef3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xc;
    *(uint8_t*)0x7fff001fedfe = 0x3;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0x6a;
    *(uint8_t*)0x7fff001fedf9 = 0x1c;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x14082bef7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8d844155f4225692;

    // 0x14082bf25: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x14082bfe2: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082bfe9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xee8cb8;

    // 0x14082c02d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c038: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x12411ab;

    // 0x14082c089: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x14082c0df: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3769;

    // 0x14082c0ff: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c108: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3857;

    // 0x14082c120: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0xf6;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v3679;

    // 0x14082c12a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x6d;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0x22;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v3970;

    // 0x14082c168: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4052;

    // 0x14082c293: cmp r14, rax
    *(bytes<0>*)<sym> = t356;

    // 0x14082c2c5: and esi, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x14082c2c7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v4464;

    // 0x14082c358: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14082c36d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4663;

    // 0x14082c3bb: cmp r13, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x14082c3eb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4817;

    // 0x14082c3f9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t366;
    *(uint8_t*)0x7fff001fedbe = t367;
    *(uint8_t*)0x7fff001fedbd = t368;
    *(uint8_t*)0x7fff001fedbc = t369;
    *(uint8_t*)0x7fff001fedbb = t370;
    *(uint8_t*)0x7fff001fedba = t371;
    *(uint8_t*)0x7fff001fedb9 = t372;
    *(uint64_t*)0x7fff001fedb8 = v4846;

    // 0x14082c51b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5186;

    // 0x14082c55e: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x3;
    *(uint8_t*)0x7fff001ff00e = 0xf6;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x23;
    *(uint8_t*)0x7fff001ff00b = 0x56;
    *(uint8_t*)0x7fff001ff00a = 0xee;
    *(uint8_t*)0x7fff001ff009 = 0x8c;
    *(uint64_t*)0x7fff001ff008 = v5261;

    // 0x14082c568: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5274;

    // 0x14082c693: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5634;

    // 0x14082c74b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5877;

    // 0x14082c756: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t373;
    *(uint8_t*)0x7fff001fee06 = t374;
    *(uint8_t*)0x7fff001fee05 = t375;
    *(uint8_t*)0x7fff001fee04 = t376;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v5897;

    // 0x14082c7c2: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t377;
    *(uint8_t*)0x7fff001fee46 = t378;
    *(uint8_t*)0x7fff001fee45 = t379;
    *(uint8_t*)0x7fff001fee44 = t380;
    *(uint8_t*)0x7fff001fee43 = t381;
    *(uint8_t*)0x7fff001fee42 = t382;
    *(uint8_t*)0x7fff001fee41 = t383;
    *(uint64_t*)0x7fff001fee40 = v5855;

    // 0x14082c7c6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v6052;

    // 0x14082c7cb: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t391;
    *(uint8_t*)0x7fff001fee76 = t392;
    *(uint8_t*)0x7fff001fee75 = t393;
    *(uint8_t*)0x7fff001fee74 = t394;
    *(uint8_t*)0x7fff001fee73 = t395;
    *(uint8_t*)0x7fff001fee72 = t396;
    *(uint8_t*)0x7fff001fee71 = t397;
    *(uint64_t*)0x7fff001fee70 = v5757;

    // 0x14082c7f2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
    *(uint64_t*)0x7fff001feec8 = v6116;

    // 0x14082c82f: or r14d, edi
    *(bytes<0>*)<sym> = t405;

    // 0x14082c832: cmp rcx, r9
    *(bytes<0>*)<sym> = v6169;

    // 0x14082c835: adc r13d, edi
    *(bytes<0>*)<sym> = t406;

    // 0x14082c83b: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6169;

    // 0x14082c83e: sbb r13d, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x14082c856: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v6269;

    // 0x14082c895: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v6356;

    // 0x14082c8b5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
    *(uint64_t*)0x7fff001fefb0 = v6391;

    // 0x14082c8d7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x29;
    *(uint8_t*)0x7fff001fefdd = 0x83;
    *(uint8_t*)0x7fff001fefdc = 0x44;
    *(uint8_t*)0x7fff001fefdb = 0xea;
    *(uint8_t*)0x7fff001fefda = 0x5d;
    *(uint8_t*)0x7fff001fefd9 = 0x7b;
    *(uint64_t*)0x7fff001fefd8 = v6421;

    // 0x14082c90d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xb6;
    *(uint64_t*)0x7fff001fefe0 = v6476;

    // 0x1403c7606: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1403c760b;

    // 0x1403c7613: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1403c7617;

    // 0x3f6482356ee8cb8: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t429;
    *(uint8_t*)0x3f6482356ee8cb8 = t429;

    // 0x3f6482356ee8cba: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t430;
    *(uint8_t*)0x3f6482356ee8cb8 = t430;

    // 0x3f6482356ee8cbc: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t431;
    *(uint8_t*)0x3f6482356ee8cb8 = t431;

    // 0x3f6482356ee8cbe: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t432;
    *(uint8_t*)0x3f6482356ee8cb8 = t432;

    // 0x3f6482356ee8cc0: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t433;
    *(uint8_t*)0x3f6482356ee8cb8 = t433;

    // 0x3f6482356ee8cc2: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t434;
    *(uint8_t*)0x3f6482356ee8cb8 = t434;

    // 0x3f6482356ee8cc4: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t435;
    *(uint8_t*)0x3f6482356ee8cb8 = t435;

    // 0x3f6482356ee8cc6: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t436;
    *(uint8_t*)0x3f6482356ee8cb8 = t436;

    // 0x3f6482356ee8cc8: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t437;
    *(uint8_t*)0x3f6482356ee8cb8 = t437;

    // 0x3f6482356ee8cca: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t438;
    *(uint8_t*)0x3f6482356ee8cb8 = t438;

    // 0x3f6482356ee8ccc: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t439;
    *(uint8_t*)0x3f6482356ee8cb8 = t439;

    // 0x3f6482356ee8cce: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t440;
    *(uint8_t*)0x3f6482356ee8cb8 = t440;

    // 0x3f6482356ee8cd0: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t441;
    *(uint8_t*)0x3f6482356ee8cb8 = t441;

    // 0x3f6482356ee8cd2: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t442;
    *(uint8_t*)0x3f6482356ee8cb8 = t442;

    // 0x3f6482356ee8cd4: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t443;
    *(uint8_t*)0x3f6482356ee8cb8 = t443;

    // 0x3f6482356ee8cd6: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t444;
    *(uint8_t*)0x3f6482356ee8cb8 = t444;

    // 0x3f6482356ee8cd8: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t445;
    *(uint8_t*)0x3f6482356ee8cb8 = t445;

    // 0x3f6482356ee8cda: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t446;
    *(uint8_t*)0x3f6482356ee8cb8 = t446;

    // 0x3f6482356ee8cdc: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t447;
    *(uint8_t*)0x3f6482356ee8cb8 = t447;

    // 0x3f6482356ee8cde: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t448;
    *(uint8_t*)0x3f6482356ee8cb8 = t448;

    // 0x3f6482356ee8ce0: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t449;
    *(uint8_t*)0x3f6482356ee8cb8 = t449;

    // 0x3f6482356ee8ce2: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t450;
    *(uint8_t*)0x3f6482356ee8cb8 = t450;

    // 0x3f6482356ee8ce4: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t451;
    *(uint8_t*)0x3f6482356ee8cb8 = t451;

    // 0x3f6482356ee8ce6: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t452;
    *(uint8_t*)0x3f6482356ee8cb8 = t452;

    // 0x3f6482356ee8ce8: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t453;
    *(uint8_t*)0x3f6482356ee8cb8 = t453;

    // 0x3f6482356ee8cea: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t454;
    *(uint8_t*)0x3f6482356ee8cb8 = t454;

    // 0x3f6482356ee8cec: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t455;
    *(uint8_t*)0x3f6482356ee8cb8 = t455;

    // 0x3f6482356ee8cee: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t456;
    *(uint8_t*)0x3f6482356ee8cb8 = t456;

    // 0x3f6482356ee8cf0: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t457;
    *(uint8_t*)0x3f6482356ee8cb8 = t457;

    // 0x3f6482356ee8cf2: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t458;
    *(uint8_t*)0x3f6482356ee8cb8 = t458;

    // 0x3f6482356ee8cf4: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t459;
    *(uint8_t*)0x3f6482356ee8cb8 = t459;

    // 0x3f6482356ee8cf6: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t460;
    *(uint8_t*)0x3f6482356ee8cb8 = t460;

    // 0x3f6482356ee8cf8: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t461;
    *(uint8_t*)0x3f6482356ee8cb8 = t461;

    // 0x3f6482356ee8cfa: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t462;
    *(uint8_t*)0x3f6482356ee8cb8 = t462;

    // 0x3f6482356ee8cfc: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t463;
    *(uint8_t*)0x3f6482356ee8cb8 = t463;

    // 0x3f6482356ee8cfe: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t464;
    *(uint8_t*)0x3f6482356ee8cb8 = t464;

    // 0x3f6482356ee8d00: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t465;
    *(uint8_t*)0x3f6482356ee8cb8 = t465;

    // 0x3f6482356ee8d02: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t466;
    *(uint8_t*)0x3f6482356ee8cb8 = t466;

    // 0x3f6482356ee8d04: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t467;
    *(uint8_t*)0x3f6482356ee8cb8 = t467;

    // 0x3f6482356ee8d06: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t468;
    *(uint8_t*)0x3f6482356ee8cb8 = t468;

    // 0x3f6482356ee8d08: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t469;
    *(uint8_t*)0x3f6482356ee8cb8 = t469;

    // 0x3f6482356ee8d0a: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t470;
    *(uint8_t*)0x3f6482356ee8cb8 = t470;

    // 0x3f6482356ee8d0c: add byte ptr [rax], al
    *(uint8_t*)0x3f6482356ee8cb8 = t471;
    *(uint8_t*)0x3f6482356ee8cb8 = t471;
```
