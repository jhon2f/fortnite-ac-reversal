# Devirtualized pseudocode — chain driver_1404706b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404706b6` |
| seed | `0x5971bd276b2a95e4` |
| insns_emulated | `3394` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4955482b2c1d95e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 697 |
| raw mem_writes | 6181 |
| stmts after lifting | 1744 |
| constant-only writes before fold | 825 |
| constant-only writes after fold  | 825 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 305 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x4955482b2c1d8184
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4955482b2c1d95e8
```

## CSE common sub-expressions

```
    t1 = (v3027 & v3025)
    t2 = (v3029 + v3029)
    t3 = (v3025 + v2992)
    t4 = (v3044 - v3036)
    t5 = (v3064 & v3062)
    t6 = (v3052 & v3062)
    t7 = (v3054 & v3062)
    t8 = (v3125 + v3117)
    t9 = (v3146 + v3117)
   t10 = (v3117 + v2403)
   t11 = (v3186 >> 0x28)
   t12 = (v3195 >> 0x27)
   t13 = zext<?>(v3204)
   t14 = concat(0x0, (((~(v3221) & ~(v3225)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3229)
   t16 = zext<?>(v3245)
   t17 = zext<?>(v3254)
   t18 = zext<?>(v3263)
   t19 = (v3264 << 0x28)
   t20 = (v3272 | v3080)
   t21 = (v3784 ^ v3782)
   t22 = (v3786 * v3782)
   t23 = (v3797 >> 0x3c)
   t24 = (v3806 >> 0x20)
   t25 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t26 = (v3815 ^ v3793)
   t27 = (v3841 * v3782)
   t28 = (v3854 ^ v3852)
   t29 = (v3856 * v3852)
   t30 = (v3867 >> 0x3c)
   t31 = (v3876 >> 0x20)
   t32 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t33 = (v3885 ^ v3863)
   t34 = (v3892 * v3852)
   t35 = (v3899 ^ v3848)
   t36 = (v3910 + v3903)
   t37 = (v3922 ^ v3920)
   t38 = (v3924 * v3920)
   t39 = (v3935 >> 0x3c)
   t40 = (v3944 >> 0x20)
   t41 = (v3946 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
   t42 = (v3953 ^ v3931)
   t43 = (v3960 * v3920)
   t44 = (v3967 ^ v3848)
   t45 = (v3980 ^ v3978)
   t46 = (v3982 * v3978)
   t47 = (v3993 >> 0x3c)
   t48 = (v4002 >> 0x20)
   t49 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
   t50 = (v4018 ^ v3971)
   t51 = (v4011 ^ v3989)
   t52 = (v4027 * v3978)
   t53 = (v4034 ^ v3848)
   t54 = (v4045 ^ v4038)
   t55 = (v4047 | v4020)
   t56 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t57 = (v3780 ^ v4070)
   t58 = (v4072 * v4070)
   t59 = (v4083 >> 0x3c)
   t60 = (v4092 >> 0x20)
   t61 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t62 = (v4101 ^ v4079)
   t63 = (v4108 * v4070)
   t64 = (v4115 ^ v3848)
   t65 = concat(0x0, ((v4141 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4145)
   t67 = (v4155 ^ v4153)
   t68 = (v4157 * v4153)
   t69 = (v4168 >> 0x3c)
   t70 = (v4177 >> 0x20)
   t71 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t72 = (v4146 * v3912)
   t73 = (v4186 ^ v4164)
   t74 = (v4197 * v4153)
   t75 = (v4210 ^ v4208)
   t76 = (v4212 * v4208)
   t77 = (v4223 >> 0x3c)
   t78 = (v4232 >> 0x20)
   t79 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t80 = (v4241 ^ v4219)
   t81 = (v4248 * v4208)
   t82 = (v4255 ^ v4204)
   t83 = (v4266 ^ v4259)
   t84 = (v4277 ^ v4275)
   t85 = (v4279 * v4275)
   t86 = (v4290 >> 0x3c)
   t87 = (v4299 >> 0x20)
   t88 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t89 = (v4308 ^ v4286)
   t90 = (v4315 * v4275)
   t91 = (v4322 ^ v4204)
   t92 = (v4335 ^ v4333)
   t93 = (v4337 * v4333)
   t94 = (v4348 >> 0x3c)
   t95 = (v4357 >> 0x20)
   t96 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t97 = (v4373 ^ v4326)
   t98 = (v4375 | v4268)
   t99 = (v4366 ^ v4344)
  t100 = (v4389 * v4333)
  t101 = (v4396 ^ v4204)
  t102 = (v4407 ^ v4400)
  t103 = (v4438 - v4193)
  t104 = (v4440 + 0x5f5e4)
  t105 = (v4409 | v4382)
  t106 = concat(0x0, ((v4472 == 1) ? 0x1 : 0x0))
  t107 = (v4569 ^ v4567)
  t108 = (v4571 * v4567)
  t109 = (v4582 >> 0x3c)
  t110 = (v4591 >> 0x20)
  t111 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
  t112 = zext<?>(v4607)
  t113 = (v4600 ^ v4578)
  t114 = (v4626 * v4567)
  t115 = (v4633 ^ v4204)
  t116 = (v4456 + v4193)
  t117 = (v4663 - v4655)
  t118 = (v4673 + v4665)
  t119 = (v4675 * v4608)
  t120 = (v4683 + v4655)
  t121 = (v4699 ^ v4697)
  t122 = (v4701 * v4697)
  t123 = (v4712 >> 0x3c)
  t124 = (v4721 >> 0x20)
  t125 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t126 = (v4730 ^ v4708)
  t127 = (v4746 ^ v4744)
  t128 = (v4748 * v4744)
  t129 = (v4759 >> 0x3c)
  t130 = (v4768 >> 0x20)
  t131 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
  t132 = (v4737 * v4697)
  t133 = (v4777 ^ v4755)
  t134 = (v4788 * v4744)
  t135 = (v4784 ^ v4795)
  t136 = (v4808 ^ v4806)
  t137 = (v4810 * v4806)
  t138 = (v4821 >> 0x3c)
  t139 = (v4830 >> 0x20)
  t140 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
  t141 = (v4846 ^ v4799)
  t142 = (v4839 ^ v4817)
  t143 = (v4868 * v4806)
  t144 = (v4875 ^ v4795)
  t145 = (v4886 ^ v4879)
  t146 = (v4910 ^ v4908)
  t147 = (v4912 * v4908)
  t148 = (v4923 >> 0x3c)
  t149 = (v4932 >> 0x20)
  t150 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
  t151 = (v4941 ^ v4919)
  t152 = (v4948 * v4908)
  t153 = (v4955 ^ v4795)
  t154 = (v4966 ^ v4959)
  t155 = (v4997 - v4695)
  t156 = (v5026 | v4855)
  t157 = (v5028 | v4975)
  t158 = concat(0x0, ((v5047 == 1) ? 0x1 : 0x0))
  t159 = (v5053 ^ v5051)
  t160 = (v5055 * v5051)
  t161 = (v5066 >> 0x3c)
  t162 = (v5075 >> 0x20)
  t163 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
  t164 = zext<?>(v5108)
  t165 = (v5084 ^ v5062)
  t166 = (v5127 * v5051)
  t167 = (v5134 ^ v4795)
  t168 = (v5138 - v4695)
  t169 = (v5145 - v5024)
  t170 = (v5189 ^ v5187)
  t171 = (v5191 * v5187)
  t172 = (v5202 >> 0x3c)
  t173 = (v5211 >> 0x20)
  t174 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
  t175 = (v5227 + v5166)
  t176 = (v5220 ^ v5198)
  t177 = (v5237 * v5187)
  t178 = (v5250 ^ v5248)
  t179 = (v5252 * v5248)
  t180 = (v5263 >> 0x3c)
  t181 = (v5272 >> 0x20)
  t182 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
  t183 = (v5281 ^ v5259)
  t184 = (v5288 * v5248)
  t185 = (v5244 ^ v5295)
  t186 = (v5306 ^ v5299)
  t187 = (v5317 ^ v5315)
  t188 = (v5319 * v5315)
  t189 = (v5330 >> 0x3c)
  t190 = (v5339 >> 0x20)
  t191 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
  t192 = (v5348 ^ v5326)
  t193 = (v5355 * v5315)
  t194 = (v5362 ^ v5295)
  t195 = (v5375 ^ v5373)
  t196 = (v5377 * v5373)
  t197 = (v5388 >> 0x3c)
  t198 = (v5397 >> 0x20)
  t199 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t200 = (v5413 ^ v5366)
  t201 = (v5415 | v5308)
  t202 = (v5406 ^ v5384)
  t203 = (v5429 * v5373)
  t204 = (v5436 ^ v5295)
  t205 = (v5447 ^ v5440)
  t206 = (v5229 * v5109)
  t207 = (v5174 + v5469)
  t208 = (v5480 + v5153)
  t209 = (v5490 - v5482)
  t210 = (v5449 | v5422)
  t211 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t212 = (v5535 ^ v5533)
  t213 = (v5537 * v5533)
  t214 = (v5548 >> 0x3c)
  t215 = (v5559 >> 0x20)
  t216 = zext<?>(v5568)
  t217 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t218 = (v5571 ^ v5544)
  t219 = (v5602 * v5533)
  t220 = (v5609 ^ v5295)
  t221 = (v5613 - v4695)
  t222 = (v5620 - v5024)
  t223 = (v5628 - v5469)
  t224 = (v5652 + v5644)
  t225 = (v5482 + v4485)
  t226 = (v5678 + v5670)
  t227 = (v5732 * v5739)
  t228 = (v5745 | v5007)
  t229 = (v5754 - v5741)
  t230 = (v5756 * v5747)
  t231 = (v5739 - v5741)
  t232 = (v5768 - v5764)
  t233 = (v5741 + v5720)
  t234 = (v5784 + v5764)
  t235 = (v5825 - v5823)
  t236 = (v5849 | v5730)
  t237 = (v5827 * v5856)
  t238 = (v5863 + v5823)
  t239 = (v5875 | v4848)
  t240 = concat(extract<63:8>(v5644), 0x0)
  t241 = (v5877 | v4888)
  t242 = concat(extract<63:8>(v5893), ((v5898 == 0) ? 0x1 : 0x0))
  t243 = concat(extract<63:8>(v5893), (((v5898 == 0) ? 0x1 : 0x0) & 0xfc))
  t244 = zext<?>(v5950)
  t245 = (v5964 * v5953)
  t246 = (v5972 + v5962)
  t247 = (v6006 | v5747)
  t248 = (v6022 - v6020)
  t249 = (v6013 | v5730)
  t250 = (v6032 * v6024)
  t251 = (v6039 + v6020)
  t252 = (v6062 * v5856)
  t253 = (v6064 + v5720)
  t254 = (v6091 * v5856)
  t255 = (v6122 - v6124)
  t256 = (v6124 + v4485)
  t257 = (v6144 + v6142)
  t258 = (v6193 * v5730)
  t259 = (v6187 - v6201)
  t260 = (v6213 + v6205)
  t261 = (v6205 - v6223)
  t262 = (v6237 + v6235)
  t263 = (v6239 * v5109)
  t264 = (v6235 - v6247)
  t265 = (v6259 + v6251)
  t266 = (v6281 + v6273)
  t267 = (v6295 + v6201)
  t268 = (v6303 + v6223)
  t269 = (v6311 + v6247)
  t270 = (v6343 + v6335)
  t271 = (v6345 + v5692)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v3127)
  t357 = extract<55:48>(v3127)
  t358 = extract<47:40>(v3127)
  t359 = extract<39:32>(v3127)
  t360 = extract<31:24>(v3127)
  t361 = extract<23:16>(v3127)
  t362 = extract<15:8>(v3127)
  t363 = extract<63:56>(v3148)
  t364 = extract<55:48>(v3148)
  t365 = extract<47:40>(v3148)
  t366 = extract<39:32>(v3148)
  t367 = extract<31:24>(v3148)
  t368 = extract<23:16>(v3148)
  t369 = extract<15:8>(v3148)
  t370 = extract<63:56>(v3167)
  t371 = extract<55:48>(v3167)
  t372 = extract<47:40>(v3167)
  t373 = extract<39:32>(v3167)
  t374 = extract<31:24>(v3167)
  t375 = extract<23:16>(v3167)
  t376 = extract<15:8>(v3167)
  t377 = (extract<31:0>(v3197) & 0xe2a8b0)
  t378 = (v3080 - v3073)
  t379 = (extract<31:0>(v3227) | v3204)
  t380 = (v3073 - v3066)
  t381 = (extract<31:0>(v3188) + zext<?>(v3239))
  t382 = (v3245 - v3229)
  t383 = (v3254 + 0xfff15458)
  t384 = extract<63:56>(v3279)
  t385 = extract<55:48>(v3279)
  t386 = extract<47:40>(v3279)
  t387 = extract<39:32>(v3279)
  t388 = extract<31:24>(v3279)
  t389 = extract<23:16>(v3279)
  t390 = extract<15:8>(v3279)
  t391 = (v4119 - v4126)
  t392 = (extract<31:0>(v4143) & extract<31:0>(v4068))
  t393 = extract<63:56>(v4498)
  t394 = extract<55:48>(v4498)
  t395 = extract<47:40>(v4498)
  t396 = extract<39:32>(v4498)
  t397 = extract<31:24>(v4498)
  t398 = extract<23:16>(v4498)
  t399 = extract<15:8>(v4498)
  t400 = extract<63:56>(v4511)
  t401 = extract<55:48>(v4511)
  t402 = extract<47:40>(v4511)
  t403 = extract<39:32>(v4511)
  t404 = extract<31:24>(v4511)
  t405 = extract<23:16>(v4511)
  t406 = extract<15:8>(v4511)
  t407 = extract<63:56>(v4524)
  t408 = extract<55:48>(v4524)
  t409 = extract<47:40>(v4524)
  t410 = extract<39:32>(v4524)
  t411 = extract<31:24>(v4524)
  t412 = extract<23:16>(v4524)
  t413 = extract<15:8>(v4524)
  t414 = (extract<31:0>(v4565) & 0x1)
  t415 = extract<63:56>(v4608)
  t416 = extract<55:48>(v4608)
  t417 = extract<47:40>(v4608)
  t418 = extract<39:32>(v4608)
  t419 = extract<31:24>(v4607)
  t420 = extract<23:16>(v4607)
  t421 = extract<15:8>(v4607)
  t422 = extract<63:56>(v4637)
  t423 = extract<55:48>(v4637)
  t424 = extract<47:40>(v4637)
  t425 = extract<39:32>(v4637)
  t426 = extract<31:24>(v4637)
  t427 = extract<23:16>(v4637)
  t428 = extract<15:8>(v4637)
  t429 = extract<63:56>(v4848)
  t430 = extract<55:48>(v4848)
  t431 = extract<47:40>(v4848)
  t432 = extract<39:32>(v4848)
  t433 = extract<31:24>(v4848)
  t434 = extract<23:16>(v4848)
  t435 = extract<15:8>(v4848)
  t436 = extract<63:56>(v4888)
  t437 = extract<55:48>(v4888)
  t438 = extract<47:40>(v4888)
  t439 = extract<39:32>(v4888)
  t440 = extract<31:24>(v4888)
  t441 = extract<23:16>(v4888)
  t442 = extract<15:8>(v4888)
  t443 = extract<63:56>(v4968)
  t444 = extract<55:48>(v4968)
  t445 = extract<47:40>(v4968)
  t446 = extract<39:32>(v4968)
  t447 = extract<31:24>(v4968)
  t448 = extract<23:16>(v4968)
  t449 = extract<15:8>(v4968)
  t450 = extract<63:56>(v5095)
  t451 = extract<55:48>(v5095)
  t452 = extract<47:40>(v5095)
  t453 = extract<39:32>(v5095)
  t454 = extract<31:24>(v5095)
  t455 = extract<23:16>(v5095)
  t456 = extract<15:8>(v5095)
  t457 = (extract<31:0>(v5049) & 0x1)
  t458 = extract<63:56>(v5109)
  t459 = extract<55:48>(v5109)
  t460 = extract<47:40>(v5109)
  t461 = extract<39:32>(v5109)
  t462 = extract<31:24>(v5108)
  t463 = extract<23:16>(v5108)
  t464 = extract<15:8>(v5108)
  t465 = extract<63:56>(v4695)
  t466 = extract<55:48>(v4695)
  t467 = extract<47:40>(v4695)
  t468 = extract<39:32>(v4695)
  t469 = extract<31:24>(v4695)
  t470 = extract<23:16>(v4695)
  t471 = extract<15:8>(v4695)
  t472 = extract<63:56>(v5024)
  t473 = extract<55:48>(v5024)
  t474 = extract<47:40>(v5024)
  t475 = extract<39:32>(v5024)
  t476 = extract<31:24>(v5024)
  t477 = extract<23:16>(v5024)
  t478 = extract<15:8>(v5024)
  t479 = extract<31:0>(v5550)
  t480 = extract<63:56>(v5692)
  t481 = extract<55:48>(v5692)
  t482 = extract<47:40>(v5692)
  t483 = extract<39:32>(v5692)
  t484 = extract<31:24>(v5692)
  t485 = extract<23:16>(v5692)
  t486 = extract<15:8>(v5692)
  t487 = extract<63:56>(v5815)
  t488 = extract<55:48>(v5815)
  t489 = extract<47:40>(v5815)
  t490 = extract<39:32>(v5815)
  t491 = extract<31:24>(v5815)
  t492 = extract<23:16>(v5815)
  t493 = extract<15:8>(v5815)
  t494 = extract<63:56>(v5867)
  t495 = extract<55:48>(v5867)
  t496 = extract<47:40>(v5867)
  t497 = extract<39:32>(v5867)
  t498 = extract<31:24>(v5867)
  t499 = extract<23:16>(v5867)
  t500 = extract<15:8>(v5867)
  t501 = (((v5898 == 0) ? 0x1 : 0x0) & 0xfc)
  t502 = zext<?>(v5949)
  t503 = extract<63:56>(v5976)
  t504 = extract<55:48>(v5976)
  t505 = extract<47:40>(v5976)
  t506 = extract<39:32>(v5976)
  t507 = extract<31:24>(v5976)
  t508 = extract<23:16>(v5976)
  t509 = extract<15:8>(v5976)
  t510 = extract<63:56>(v6043)
  t511 = extract<55:48>(v6043)
  t512 = extract<47:40>(v6043)
  t513 = extract<39:32>(v6043)
  t514 = extract<31:24>(v6043)
  t515 = extract<23:16>(v6043)
  t516 = extract<15:8>(v6043)
  t517 = extract<63:56>(v6068)
  t518 = extract<55:48>(v6068)
  t519 = extract<47:40>(v6068)
  t520 = extract<39:32>(v6068)
  t521 = extract<31:24>(v6068)
  t522 = extract<23:16>(v6068)
  t523 = extract<15:8>(v6068)
  t524 = extract<63:56>(v6103)
  t525 = extract<55:48>(v6103)
  t526 = extract<47:40>(v6103)
  t527 = extract<39:32>(v6103)
  t528 = extract<31:24>(v6103)
  t529 = extract<23:16>(v6103)
  t530 = extract<15:8>(v6103)
  t531 = extract<63:56>(v6158)
  t532 = extract<55:48>(v6158)
  t533 = extract<47:40>(v6158)
  t534 = extract<39:32>(v6158)
  t535 = extract<31:24>(v6158)
  t536 = extract<23:16>(v6158)
  t537 = extract<15:8>(v6158)
  t538 = extract<7:0>(v6421)
  t539 = (0x2 * extract<7:0>(v6421))
  t540 = (0x3 * extract<7:0>(v6421))
  t541 = (0x4 * extract<7:0>(v6421))
  t542 = (0x5 * extract<7:0>(v6421))
  t543 = (0x6 * extract<7:0>(v6421))
  t544 = (0x7 * extract<7:0>(v6421))
  t545 = (0x8 * extract<7:0>(v6421))
  t546 = (0x9 * extract<7:0>(v6421))
  t547 = (0xa * extract<7:0>(v6421))
  t548 = (0xb * extract<7:0>(v6421))
  t549 = (0xc * extract<7:0>(v6421))
  t550 = (0xd * extract<7:0>(v6421))
  t551 = (0xe * extract<7:0>(v6421))
  t552 = (0xf * extract<7:0>(v6421))
  t553 = (0x10 * extract<7:0>(v6421))
  t554 = (0x11 * extract<7:0>(v6421))
  t555 = (0x12 * extract<7:0>(v6421))
  t556 = (0x13 * extract<7:0>(v6421))
  t557 = (0x14 * extract<7:0>(v6421))
  t558 = (0x15 * extract<7:0>(v6421))
  t559 = (0x16 * extract<7:0>(v6421))
  t560 = (0x17 * extract<7:0>(v6421))
  t561 = (0x18 * extract<7:0>(v6421))
  t562 = (0x19 * extract<7:0>(v6421))
  t563 = (0x1a * extract<7:0>(v6421))
  t564 = (0x1b * extract<7:0>(v6421))
  t565 = (0x1c * extract<7:0>(v6421))
  t566 = (0x1d * extract<7:0>(v6421))
  t567 = (0x1e * extract<7:0>(v6421))
  t568 = (0x1f * extract<7:0>(v6421))
  t569 = (0x20 * extract<7:0>(v6421))
  t570 = (0x21 * extract<7:0>(v6421))
  t571 = (0x22 * extract<7:0>(v6421))
  t572 = (0x23 * extract<7:0>(v6421))
  t573 = (0x24 * extract<7:0>(v6421))
  t574 = (0x25 * extract<7:0>(v6421))
  t575 = (0x26 * extract<7:0>(v6421))
  t576 = (0x27 * extract<7:0>(v6421))
  t577 = (0x28 * extract<7:0>(v6421))
  t578 = (0x29 * extract<7:0>(v6421))
  t579 = (0x2a * extract<7:0>(v6421))
  t580 = (0x2b * extract<7:0>(v6421))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402266a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141154f8e: mov rbp, rsp
    rbp = v2783;

    // 0x141154f98: mov r8, r12
    r8 = v2673;

    // 0x141154f9b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141154fa3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141154fbf: mov rdx, rcx
    rdx = v2820;

    // 0x141154fc5: mov rsi, rdx
    rsi = v2824;

    // 0x141155011: mov r13, r10
    r13 = v2902;

    // 0x14115502f: mov rsi, r10
    rsi = v2923;

    // 0x141155032: or rsi, r15
    rsi = v2883;

    // 0x141155035: imul r9, rsi
    r9 = v2844;

    // 0x14115505c: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x141155064: imul r9, rsi
    r9 = v2984;

    // 0x14115507c: mov r9, r12
    r9 = v2992;

    // 0x14115507f: and r9, rdx
    r9 = t1;

    // 0x141155082: add r9, r9
    r9 = t2;

    // 0x141155085: add rdx, r12
    rdx = t3;

    // 0x141155088: mov rsi, rdx
    rsi = v3044;

    // 0x14115508b: sub rdx, r9
    rdx = t4;

    // 0x141155098: mov r9, r12
    r9 = v2992;

    // 0x14115509b: and r9, r11
    r9 = t5;

    // 0x14115509e: and rsi, r11
    rsi = t6;

    // 0x1411550a1: and rdx, r11
    rdx = t7;

    // 0x1411550c8: mov r11, qword ptr [r8 + 8]
    r11 = v2048;

    // 0x1411550cc: add r11, r10
    r11 = t8;

    // 0x1411550d6: mov r11, qword ptr [r8 + 0x158]
    r11 = v2059;

    // 0x1411550dd: add r11, r10
    r11 = t9;

    // 0x1411550e7: add r10, qword ptr [r8 + 0x150]
    r10 = t10;

    // 0x1411550f5: mov r10, r12
    r10 = v2992;

    // 0x1411550f8: shr r10, 0x28
    r10 = t11;

    // 0x1411550fc: mov r11, r12
    r11 = v2992;

    // 0x1411550ff: shr r11, 0x27
    r11 = t12;

    // 0x141155103: and r11d, 0xe2a8b0
    r11 = t13;

    // 0x14115510f: seta bl
    rbx = t14;

    // 0x141155112: or ebx, r11d
    rbx = t15;

    // 0x141155118: adc r10d, 0
    r10 = t16;

    // 0x14115511c: sub r10d, ebx
    r10 = t17;

    // 0x14115511f: add r10d, 0xfff15458
    r10 = t18;

    // 0x141155126: shl r10, 0x28
    r10 = t19;

    // 0x14115512a: or r10, rdx
    r10 = t20;

    // 0x141155161: imul rdx, r13
    rdx = v3324;

    // 0x141155165: mov r10, r13
    r10 = v2904;

    // 0x141155178: imul r11, r15
    r11 = v3365;

    // 0x14115518e: mov r13, r14
    r13 = v2809;

    // 0x141155194: mov r14, rcx
    r14 = v3404;

    // 0x14115519e: mov r9, qword ptr [r8 + 0xf0]
    r9 = v2406;

    // 0x1411551a5: mov rsi, r9
    rsi = v3419;

    // 0x1411551b6: mov rax, rsi
    rax = v3423;

    // 0x1411551bc: mov rcx, rax
    rcx = v3434;

    // 0x141155220: add rax, rcx
    rax = v3439;

    // 0x141155232: add r9, r9
    r9 = v3576;

    // 0x14115523f: lea rcx, [rax + r11]
    rcx = v3591;

    // 0x141155243: mov rbx, rcx
    rbx = v3593;

    // 0x141155246: sub rcx, r9
    rcx = v3593;

    // 0x14115524c: mov r9, rax
    r9 = v3558;

    // 0x141155291: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x1411552a2: mov rax, r9
    rax = v3705;

    // 0x1411552c2: mov rbx, rax
    rbx = v3766;

    // 0x1411552c5: imul r9, r15
    r9 = v3756;

    // 0x1411552c9: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x1411552d7: mov r11, rax
    r11 = v3780;

    // 0x1411552da: xor r11, rsi
    r11 = t21;

    // 0x1411552dd: imul r11, rsi
    r11 = t22;

    // 0x1411552e1: mov rcx, r11
    rcx = v3793;

    // 0x1411552e4: shr rcx, 0x3c
    rcx = t23;

    // 0x1411552e8: mov rdx, r11
    rdx = v3793;

    // 0x1411552eb: shr rdx, 0x20
    rdx = t24;

    // 0x1411552ef: shr rdx, cl
    rdx = t25;

    // 0x1411552fc: xor rdx, r11
    rdx = t26;

    // 0x1411552ff: imul rdx, rsi
    rdx = t27;

    // 0x14115530d: mov r9, rax
    r9 = v3780;

    // 0x141155310: xor r9, rsi
    r9 = t28;

    // 0x141155313: imul r9, rsi
    r9 = t29;

    // 0x141155317: mov rcx, r9
    rcx = v3863;

    // 0x14115531a: shr rcx, 0x3c
    rcx = t30;

    // 0x14115531e: mov r11, r9
    r11 = v3863;

    // 0x141155321: shr r11, 0x20
    r11 = t31;

    // 0x141155325: shr r11, cl
    r11 = t32;

    // 0x141155328: xor r11, r9
    r11 = t33;

    // 0x14115532b: imul r11, rsi
    r11 = t34;

    // 0x14115532f: xor r11, rdx
    r11 = t35;

    // 0x14115533c: add rsi, r11
    rsi = t36;

    // 0x141155349: mov rbx, rax
    rbx = v3780;

    // 0x14115534c: xor rbx, r11
    rbx = t37;

    // 0x14115534f: imul rbx, r11
    rbx = t38;

    // 0x141155353: mov rcx, rbx
    rcx = v3931;

    // 0x141155356: shr rcx, 0x3c
    rcx = t39;

    // 0x14115535a: mov r9, rbx
    r9 = v3931;

    // 0x14115535d: shr r9, 0x20
    r9 = t40;

    // 0x141155361: shr r9, cl
    r9 = t41;

    // 0x141155364: xor r9, rbx
    r9 = t42;

    // 0x141155367: imul r9, r11
    r9 = t43;

    // 0x14115536b: xor r9, rdx
    r9 = t44;

    // 0x141155378: mov rbx, rax
    rbx = v3780;

    // 0x14115537b: xor rbx, r11
    rbx = t45;

    // 0x14115537e: imul rbx, r11
    rbx = t46;

    // 0x141155382: mov rcx, rbx
    rcx = v3989;

    // 0x141155385: shr rcx, 0x3c
    rcx = t47;

    // 0x141155389: mov r14, rbx
    r14 = v3989;

    // 0x14115538c: shr r14, 0x20
    r14 = t48;

    // 0x141155390: shr r14, cl
    r14 = t49;

    // 0x14115539d: xor rcx, r9
    rcx = t50;

    // 0x1411553a0: xor r14, rbx
    r14 = t51;

    // 0x1411553a3: imul r14, r11
    r14 = t52;

    // 0x1411553a7: xor r14, rdx
    r14 = t53;

    // 0x1411553b4: xor r9, r14
    r9 = t54;

    // 0x1411553b9: or r9, rcx
    r9 = t55;

    // 0x1411553bc: sete bl
    rbx = t56;

    // 0x1411553c9: xor rax, r9
    rax = t57;

    // 0x1411553cc: imul rax, r9
    rax = t58;

    // 0x1411553d0: mov rcx, rax
    rcx = v4079;

    // 0x1411553d3: shr rcx, 0x3c
    rcx = t59;

    // 0x1411553d7: mov r11, rax
    r11 = v4079;

    // 0x1411553da: shr r11, 0x20
    r11 = t60;

    // 0x1411553de: shr r11, cl
    r11 = t61;

    // 0x1411553e1: xor r11, rax
    r11 = t62;

    // 0x1411553e4: imul r11, r9
    r11 = t63;

    // 0x1411553e8: xor r11, rdx
    r11 = t64;

    // 0x1411553fa: sete al
    rax = t65;

    // 0x1411553fd: and eax, ebx
    rax = t66;

    // 0x141155409: mov r11, r12
    r11 = v2992;

    // 0x14115540c: xor r11, r9
    r11 = t67;

    // 0x14115540f: imul r11, r9
    r11 = t68;

    // 0x141155413: mov rcx, r11
    rcx = v4164;

    // 0x141155416: shr rcx, 0x3c
    rcx = t69;

    // 0x14115541a: mov rdx, r11
    rdx = v4164;

    // 0x14115541d: shr rdx, 0x20
    rdx = t70;

    // 0x141155421: shr rdx, cl
    rdx = t71;

    // 0x141155424: imul rax, rsi
    rax = t72;

    // 0x141155428: xor rdx, r11
    rdx = t73;

    // 0x14115542b: imul rdx, r9
    rdx = t74;

    // 0x141155439: mov r9, r12
    r9 = v2992;

    // 0x14115543c: xor r9, rsi
    r9 = t75;

    // 0x14115543f: imul r9, rsi
    r9 = t76;

    // 0x141155443: mov rcx, r9
    rcx = v4219;

    // 0x141155446: shr rcx, 0x3c
    rcx = t77;

    // 0x14115544a: mov r11, r9
    r11 = v4219;

    // 0x14115544d: shr r11, 0x20
    r11 = t78;

    // 0x141155451: shr r11, cl
    r11 = t79;

    // 0x141155454: xor r11, r9
    r11 = t80;

    // 0x141155457: imul r11, rsi
    r11 = t81;

    // 0x14115545b: xor r11, rdx
    r11 = t82;

    // 0x141155468: xor rsi, r11
    rsi = t83;

    // 0x141155475: mov rbx, r12
    rbx = v2992;

    // 0x141155478: xor rbx, r11
    rbx = t84;

    // 0x14115547b: imul rbx, r11
    rbx = t85;

    // 0x14115547f: mov rcx, rbx
    rcx = v4286;

    // 0x141155482: shr rcx, 0x3c
    rcx = t86;

    // 0x141155486: mov r9, rbx
    r9 = v4286;

    // 0x141155489: shr r9, 0x20
    r9 = t87;

    // 0x14115548d: shr r9, cl
    r9 = t88;

    // 0x141155490: xor r9, rbx
    r9 = t89;

    // 0x141155493: imul r9, r11
    r9 = t90;

    // 0x141155497: xor r9, rdx
    r9 = t91;

    // 0x1411554a4: mov rbx, r12
    rbx = v2992;

    // 0x1411554a7: xor rbx, r11
    rbx = t92;

    // 0x1411554aa: imul rbx, r11
    rbx = t93;

    // 0x1411554ae: mov rcx, rbx
    rcx = v4344;

    // 0x1411554b1: shr rcx, 0x3c
    rcx = t94;

    // 0x1411554b5: mov r14, rbx
    r14 = v4344;

    // 0x1411554b8: shr r14, 0x20
    r14 = t95;

    // 0x1411554bc: shr r14, cl
    r14 = t96;

    // 0x1411554c9: xor rcx, r9
    rcx = t97;

    // 0x1411554cc: or rcx, rsi
    rcx = t98;

    // 0x1411554cf: xor r14, rbx
    r14 = t99;

    // 0x1411554d2: imul r14, r11
    r14 = t100;

    // 0x1411554d6: xor r14, rdx
    r14 = t101;

    // 0x1411554e3: xor r9, r14
    r9 = t102;

    // 0x1411554e6: mov r14, r13
    r14 = v3402;

    // 0x141155500: sub rsi, rax
    rsi = t103;

    // 0x141155503: add rsi, 0x5f5e4
    rsi = t104;

    // 0x14115550a: imul rsi, rbx
    rsi = v4448;

    // 0x141155510: or r9, rcx
    r9 = t105;

    // 0x141155517: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x14115551e: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141155526: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x141155534: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x141155542: mov rcx, qword ptr [r8 + 0x198]
    rcx = v2729;

    // 0x141155561: sete bl
    rbx = t106;

    // 0x14115556e: mov r9, r12
    r9 = v2992;

    // 0x141155571: xor r9, rdi
    r9 = t107;

    // 0x141155574: imul r9, rdi
    r9 = t108;

    // 0x141155578: mov rcx, r9
    rcx = v4578;

    // 0x14115557b: shr rcx, 0x3c
    rcx = t109;

    // 0x14115557f: mov r8, r9
    r8 = v4578;

    // 0x141155582: shr r8, 0x20
    r8 = t110;

    // 0x141155586: shr r8, cl
    r8 = t111;

    // 0x141155589: and ebx, r10d
    rbx = t112;

    // 0x141155590: xor r8, r9
    r8 = t113;

    // 0x141155593: imul r8, rdi
    r8 = t114;

    // 0x141155597: xor r8, rdx
    r8 = t115;

    // 0x14115559e: add rsi, rax
    rsi = t116;

    // 0x1411555a1: mov rax, r8
    rax = v4637;

    // 0x1411555a4: sub rax, rsi
    rax = t117;

    // 0x1411555b1: add rcx, rax
    rcx = t118;

    // 0x1411555b4: imul rcx, rbx
    rcx = t119;

    // 0x1411555b8: add rcx, rsi
    rcx = t120;

    // 0x1411555bb: mov r10, rcx
    r10 = v4687;

    // 0x1411555c8: mov rax, r12
    rax = v2992;

    // 0x1411555cb: xor rax, rsi
    rax = t121;

    // 0x1411555ce: imul rax, rsi
    rax = t122;

    // 0x1411555d2: mov rcx, rax
    rcx = v4708;

    // 0x1411555d5: shr rcx, 0x3c
    rcx = t123;

    // 0x1411555d9: mov rdx, rax
    rdx = v4708;

    // 0x1411555dc: shr rdx, 0x20
    rdx = t124;

    // 0x1411555e0: shr rdx, cl
    rdx = t125;

    // 0x1411555e3: xor rdx, rax
    rdx = t126;

    // 0x1411555f0: mov rbx, r12
    rbx = v2992;

    // 0x1411555f3: xor rbx, rdi
    rbx = t127;

    // 0x1411555f6: imul rbx, rdi
    rbx = t128;

    // 0x1411555fa: mov rcx, rbx
    rcx = v4755;

    // 0x1411555fd: shr rcx, 0x3c
    rcx = t129;

    // 0x141155601: mov rax, rbx
    rax = v4755;

    // 0x141155604: shr rax, 0x20
    rax = t130;

    // 0x141155608: shr rax, cl
    rax = t131;

    // 0x14115560b: imul rdx, rsi
    rdx = t132;

    // 0x14115560f: xor rax, rbx
    rax = t133;

    // 0x141155612: imul rax, rdi
    rax = t134;

    // 0x141155616: xor rdx, rax
    rdx = t135;

    // 0x141155623: mov rdi, r12
    rdi = v2992;

    // 0x141155626: xor rdi, rsi
    rdi = t136;

    // 0x141155629: imul rdi, rsi
    rdi = t137;

    // 0x14115562d: mov rcx, rdi
    rcx = v4817;

    // 0x141155630: shr rcx, 0x3c
    rcx = t138;

    // 0x141155634: mov rbx, rdi
    rbx = v4817;

    // 0x141155637: shr rbx, 0x20
    rbx = t139;

    // 0x14115563b: shr rbx, cl
    rbx = t140;

    // 0x141155648: xor rcx, rdx
    rcx = t141;

    // 0x14115564b: mov r8, rcx
    r8 = v4848;

    // 0x141155652: xor rbx, rdi
    rbx = t142;

    // 0x141155655: imul rbx, rsi
    rbx = t143;

    // 0x141155659: xor rbx, rax
    rbx = t144;

    // 0x141155666: xor rcx, rbx
    rcx = t145;

    // 0x141155669: mov r9, rcx
    r9 = v4888;

    // 0x14115567a: mov rsi, r12
    rsi = v2992;

    // 0x14115567d: xor rsi, rdx
    rsi = t146;

    // 0x141155680: imul rsi, rdx
    rsi = t147;

    // 0x141155684: mov rcx, rsi
    rcx = v4919;

    // 0x141155687: shr rcx, 0x3c
    rcx = t148;

    // 0x14115568b: mov rdi, rsi
    rdi = v4919;

    // 0x14115568e: shr rdi, 0x20
    rdi = t149;

    // 0x141155692: shr rdi, cl
    rdi = t150;

    // 0x141155695: xor rdi, rsi
    rdi = t151;

    // 0x141155698: imul rdi, rdx
    rdi = t152;

    // 0x14115569c: xor rdi, rax
    rdi = t153;

    // 0x1411556a9: xor rcx, rdi
    rcx = t154;

    // 0x1411556ac: mov rsi, rcx
    rsi = v4968;

    // 0x1411556c3: sub rdx, r10
    rdx = t155;

    // 0x1411556cd: imul rdx, rcx
    rdx = v4999;

    // 0x1411556d1: mov r13, rdx
    r13 = v5020;

    // 0x1411556d4: mov rcx, r9
    rcx = v4895;

    // 0x1411556d7: or rcx, r8
    rcx = t156;

    // 0x1411556dd: or rcx, rsi
    rcx = t157;

    // 0x1411556e0: sete r11b
    r11 = t158;

    // 0x1411556ee: mov rsi, r12
    rsi = v2992;

    // 0x1411556f1: xor rsi, rdx
    rsi = t159;

    // 0x1411556f4: imul rsi, rdx
    rsi = t160;

    // 0x1411556f8: mov rcx, rsi
    rcx = v5062;

    // 0x1411556fb: shr rcx, 0x3c
    rcx = t161;

    // 0x1411556ff: mov rbx, rsi
    rbx = v5062;

    // 0x141155702: shr rbx, 0x20
    rbx = t162;

    // 0x141155706: shr rbx, cl
    rbx = t163;

    // 0x141155713: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3006;

    // 0x141155717: mov r8, qword ptr [rbp - 0x28]
    r8 = v3279;

    // 0x14115571f: and r11d, r15d
    r11 = t164;

    // 0x141155726: xor rbx, rsi
    rbx = t165;

    // 0x141155729: imul rbx, rdx
    rbx = t166;

    // 0x14115572d: xor rbx, rax
    rbx = t167;

    // 0x141155730: sub rbx, r10
    rbx = t168;

    // 0x141155733: mov rdi, r10
    rdi = v4695;

    // 0x14115573a: sub rbx, r13
    rbx = t169;

    // 0x14115573d: mov rsi, r13
    rsi = v5024;

    // 0x14115574e: mov rdx, r12
    rdx = v2992;

    // 0x141155751: xor rdx, rax
    rdx = t170;

    // 0x141155754: imul rdx, rax
    rdx = t171;

    // 0x141155758: mov rcx, rdx
    rcx = v5198;

    // 0x14115575b: shr rcx, 0x3c
    rcx = t172;

    // 0x14115575f: mov r15, rdx
    r15 = v5198;

    // 0x141155762: shr r15, 0x20
    r15 = t173;

    // 0x141155766: shr r15, cl
    r15 = t174;

    // 0x141155773: add r9, rbx
    r9 = t175;

    // 0x141155776: xor r15, rdx
    r15 = t176;

    // 0x141155779: imul r15, rax
    r15 = t177;

    // 0x141155787: mov rbx, r12
    rbx = v2992;

    // 0x14115578a: xor rbx, rax
    rbx = t178;

    // 0x14115578d: imul rbx, rax
    rbx = t179;

    // 0x141155791: mov rcx, rbx
    rcx = v5259;

    // 0x141155794: shr rcx, 0x3c
    rcx = t180;

    // 0x141155798: mov rdx, rbx
    rdx = v5259;

    // 0x14115579b: shr rdx, 0x20
    rdx = t181;

    // 0x14115579f: shr rdx, cl
    rdx = t182;

    // 0x1411557a2: xor rdx, rbx
    rdx = t183;

    // 0x1411557a5: imul rdx, rax
    rdx = t184;

    // 0x1411557a9: xor r15, rdx
    r15 = t185;

    // 0x1411557b6: xor rax, r15
    rax = t186;

    // 0x1411557c3: mov r13, r12
    r13 = v2992;

    // 0x1411557c6: xor r13, r15
    r13 = t187;

    // 0x1411557c9: imul r13, r15
    r13 = t188;

    // 0x1411557cd: mov rcx, r13
    rcx = v5326;

    // 0x1411557d0: shr rcx, 0x3c
    rcx = t189;

    // 0x1411557d4: mov rbx, r13
    rbx = v5326;

    // 0x1411557d7: shr rbx, 0x20
    rbx = t190;

    // 0x1411557db: shr rbx, cl
    rbx = t191;

    // 0x1411557de: xor rbx, r13
    rbx = t192;

    // 0x1411557e1: imul rbx, r15
    rbx = t193;

    // 0x1411557e5: xor rbx, rdx
    rbx = t194;

    // 0x1411557f2: mov r10, r12
    r10 = v2992;

    // 0x1411557f5: xor r10, r15
    r10 = t195;

    // 0x1411557f8: imul r10, r15
    r10 = t196;

    // 0x1411557fc: mov rcx, r10
    rcx = v5384;

    // 0x1411557ff: shr rcx, 0x3c
    rcx = t197;

    // 0x141155803: mov r13, r10
    r13 = v5384;

    // 0x141155806: shr r13, 0x20
    r13 = t198;

    // 0x14115580a: shr r13, cl
    r13 = t199;

    // 0x141155817: xor rcx, rbx
    rcx = t200;

    // 0x14115581a: or rcx, rax
    rcx = t201;

    // 0x14115581d: xor r13, r10
    r13 = t202;

    // 0x141155820: imul r13, r15
    r13 = t203;

    // 0x141155824: xor r13, rdx
    r13 = t204;

    // 0x141155831: xor r10, r13
    r10 = t205;

    // 0x141155834: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3404;

    // 0x141155844: imul r9, r11
    r9 = t206;

    // 0x14115584b: lea r13, [rsi + r9]
    r13 = t207;

    // 0x14115584f: add r13, rdi
    r13 = t208;

    // 0x14115585c: sub rsi, r13
    rsi = t209;

    // 0x14115586e: or r10, rcx
    r10 = t210;

    // 0x141155871: sete r11b
    r11 = t211;

    // 0x14115587f: mov rdi, r12
    rdi = v2992;

    // 0x141155882: xor rdi, r10
    rdi = t212;

    // 0x141155885: imul rdi, r10
    rdi = t213;

    // 0x141155889: mov rax, rdi
    rax = v5544;

    // 0x14115588c: shr rax, 0x3c
    rax = t214;

    // 0x141155890: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x141155894: mov r12, rdi
    r12 = v5544;

    // 0x141155897: shr r12, 0x20
    r12 = t215;

    // 0x14115589b: mov ecx, eax
    rcx = t216;

    // 0x14115589d: shr r12, cl
    r12 = t217;

    // 0x1411558a0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3507;

    // 0x1411558a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3534;

    // 0x1411558ae: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3822;

    // 0x1411558bc: xor r12, rdi
    r12 = t218;

    // 0x1411558bf: imul r12, r10
    r12 = t219;

    // 0x1411558c3: xor r12, rdx
    r12 = t220;

    // 0x1411558c6: sub r12, qword ptr [rbp - 0x30]
    r12 = t221;

    // 0x1411558ca: sub r12, qword ptr [rbp - 0x38]
    r12 = t222;

    // 0x1411558ce: sub r12, r9
    r12 = t223;

    // 0x1411558d1: sub r12, rsi
    r12 = v5636;

    // 0x1411558de: add rcx, r12
    rcx = t224;

    // 0x1411558e1: add r13, qword ptr [rbp - 0x20]
    r13 = t225;

    // 0x1411558e5: add r13, rsi
    r13 = v5662;

    // 0x1411558f2: add rax, r13
    rax = t226;

    // 0x1411558f9: add rax, rcx
    rax = v5680;

    // 0x141155904: or rcx, qword ptr [rbp - 0xf8]
    rcx = v2923;

    // 0x14115591c: mov r9, rcx
    r9 = v5711;

    // 0x14115591f: mov r13, qword ptr [rbp - 0x68]
    r13 = v4608;

    // 0x141155923: or r9, r13
    r9 = v5730;

    // 0x141155926: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3127;

    // 0x14115592d: imul r9, rbx
    r9 = t227;

    // 0x141155931: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5109;

    // 0x141155935: or rdi, qword ptr [rbp - 0x18]
    rdi = t228;

    // 0x141155939: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3148;

    // 0x141155940: sub r10, r9
    r10 = t229;

    // 0x141155943: imul r10, rdi
    r10 = t230;

    // 0x141155947: sub rbx, r9
    rbx = t231;

    // 0x14115594a: sub rbx, r10
    rbx = t232;

    // 0x14115594d: add r9, rdx
    r9 = t233;

    // 0x141155950: add r9, r10
    r9 = t234;

    // 0x141155953: mov r10, r11
    r10 = v5595;

    // 0x141155956: mov r15, qword ptr [rbp - 0x40]
    r15 = v5500;

    // 0x14115595a: or r10, r15
    r10 = v5802;

    // 0x141155961: add r9, rbx
    r9 = v5792;

    // 0x141155964: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3279;

    // 0x141155968: mov r8, qword ptr [rbp - 0x70]
    r8 = v4498;

    // 0x14115596c: sub r8, rbx
    r8 = t235;

    // 0x14115596f: or rcx, r15
    rcx = v5802;

    // 0x141155972: or rcx, r11
    rcx = v5595;

    // 0x141155975: or rcx, rdi
    rcx = v5747;

    // 0x141155978: or rcx, r13
    rcx = t236;

    // 0x14115597b: imul r8, rcx
    r8 = t237;

    // 0x14115597f: add r8, rbx
    r8 = t238;

    // 0x141155982: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4968;

    // 0x141155986: or rbx, qword ptr [rbp - 0x58]
    rbx = t239;

    // 0x14115598a: mov r12b, byte ptr [rbp - 1]
    r12 = t240;

    // 0x141155991: or rbx, qword ptr [rbp - 0x60]
    rbx = t241;

    // 0x1411559a0: setne bl
    rbx = t242;

    // 0x1411559a3: or bl, r12b
    rbx = t242;

    // 0x1411559a6: and bl, sil
    rbx = t243;

    // 0x1411559a9: movzx esi, bl
    rsi = t244;

    // 0x1411559ac: or rsi, r10
    rsi = v5951;

    // 0x1411559af: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3419;

    // 0x1411559b6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3705;

    // 0x1411559c0: imul r9, rsi
    r9 = t245;

    // 0x1411559c4: add r9, r8
    r9 = t246;

    // 0x1411559ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v4420;

    // 0x1411559d5: mov rsi, r8
    rsi = v5995;

    // 0x1411559d8: or rsi, r15
    rsi = v5997;

    // 0x1411559db: or rsi, r11
    rsi = v5999;

    // 0x1411559de: or rsi, rdi
    rsi = t247;

    // 0x1411559e1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4537;

    // 0x1411559e5: mov r9, qword ptr [rbp - 0x90]
    r9 = v4511;

    // 0x1411559ec: sub r9, rdi
    r9 = t248;

    // 0x1411559ef: or rsi, r13
    rsi = t249;

    // 0x1411559f2: imul rsi, r9
    rsi = t250;

    // 0x1411559f6: add rsi, rdi
    rsi = t251;

    // 0x141155a00: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3167;

    // 0x141155a07: imul rsi, rcx
    rsi = t252;

    // 0x141155a0b: add rsi, rdx
    rsi = t253;

    // 0x141155a15: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4524;

    // 0x141155a1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4552;

    // 0x141155a23: sub rdx, rsi
    rdx = v6087;

    // 0x141155a26: imul rdx, rcx
    rdx = t254;

    // 0x141155a2a: add rdx, rsi
    rdx = v6099;

    // 0x141155a3e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4637;

    // 0x141155a42: sub rcx, rdx
    rcx = t255;

    // 0x141155a45: add rdx, qword ptr [rbp - 0x20]
    rdx = t256;

    // 0x141155a49: mov rsi, rdx
    rsi = v6134;

    // 0x141155a56: add rdx, rsi
    rdx = t257;

    // 0x141155a5d: add rdx, rcx
    rdx = v6146;

    // 0x141155a71: mov rdi, r8
    rdi = v5995;

    // 0x141155a74: imul rcx, r8
    rcx = v6177;

    // 0x141155a82: imul rdi, rdx
    rdi = v6185;

    // 0x141155a93: imul rdx, r13
    rdx = t258;

    // 0x141155a97: sub rdi, rdx
    rdi = t259;

    // 0x141155aa4: add rsi, rdi
    rsi = t260;

    // 0x141155aa7: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6215;

    // 0x141155aac: sub rdi, rsi
    rdi = t261;

    // 0x141155aaf: mov r8, rdi
    r8 = v6227;

    // 0x141155abc: add rdi, r8
    rdi = t262;

    // 0x141155abf: imul rdi, qword ptr [rbp - 0x10]
    rdi = t263;

    // 0x141155ac4: sub r8, rdi
    r8 = t264;

    // 0x141155ad1: add r9, r8
    r9 = t265;

    // 0x141155ad8: sub r8, r9
    r8 = v6251;

    // 0x141155ae5: add r10, r8
    r10 = t266;

    // 0x141155af3: add rcx, rdx
    rcx = t267;

    // 0x141155af6: add rcx, rsi
    rcx = t268;

    // 0x141155af9: add rcx, rdi
    rcx = t269;

    // 0x141155afc: add rcx, r9
    rcx = v6319;

    // 0x141155aff: add rcx, r10
    rcx = v6327;

    // 0x141155b0c: add rdx, rcx
    rdx = t270;

    // 0x141155b0f: add rdx, rax
    rdx = t271;

    // 0x141155b12: mov r12, r14
    r12 = v5557;

    // 0x141155b1c: pop rbp
    rbp = v2057;

    // 0x1403af652: mov rsp, r12
    rsp = v6361;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5815;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5867;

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
    rax = v5976;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6043;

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
    rbx = v6068;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6103;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403af662: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x1404706cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402266ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402266c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1402266dd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xba;
    *(uint8_t*)0x7fff001fefe6 = 0x95;
    *(uint8_t*)0x7fff001fefe5 = 0x59;
    *(uint8_t*)0x7fff001fefe4 = 0x6;
    *(uint8_t*)0x7fff001fefe3 = 0xd0;
    *(uint8_t*)0x7fff001fefe2 = 0x7a;
    *(uint8_t*)0x7fff001fefe1 = 0xeb;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141154f8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141154fe2: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x59054200fc03790b;

    // 0x141154fe5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141154ff6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x59054200fc03790c;

    // 0x14115500a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x87726b185cef4a48;

    // 0x141155021: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x87726b185cef4a47;

    // 0x141155028: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2923;

    // 0x14115506e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x1411550b4: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x46;
    *(uint8_t*)0x7fff001fed56 = 0x22;
    *(uint8_t*)0x7fff001fed55 = 0x20;
    *(uint8_t*)0x7fff001fed54 = 0xab;
    *(uint8_t*)0x7fff001fed53 = 0xa3;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0xdb;
    *(uint64_t*)0x7fff001fed50 = v3096;

    // 0x1411550cf: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v3127;

    // 0x1411550e0: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t363;
    *(uint8_t*)0x7fff001fed46 = t364;
    *(uint8_t*)0x7fff001fed45 = t365;
    *(uint8_t*)0x7fff001fed44 = t366;
    *(uint8_t*)0x7fff001fed43 = t367;
    *(uint8_t*)0x7fff001fed42 = t368;
    *(uint8_t*)0x7fff001fed41 = t369;
    *(uint64_t*)0x7fff001fed40 = v3148;

    // 0x1411550ee: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t370;
    *(uint8_t*)0x7fff001fed36 = t371;
    *(uint8_t*)0x7fff001fed35 = t372;
    *(uint8_t*)0x7fff001fed34 = t373;
    *(uint8_t*)0x7fff001fed33 = t374;
    *(uint8_t*)0x7fff001fed32 = t375;
    *(uint8_t*)0x7fff001fed31 = t376;
    *(uint64_t*)0x7fff001fed30 = v3167;

    // 0x141155103: and r11d, 0xe2a8b0
    *(bytes<0>*)<sym> = t377;

    // 0x14115510c: cmp rdx, rsi
    *(bytes<0>*)<sym> = t378;

    // 0x141155112: or ebx, r11d
    *(bytes<0>*)<sym> = t379;

    // 0x141155115: cmp rsi, r9
    *(bytes<0>*)<sym> = t380;

    // 0x141155118: adc r10d, 0
    *(bytes<0>*)<sym> = t381;

    // 0x14115511c: sub r10d, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x14115511f: add r10d, 0xfff15458
    *(bytes<0>*)<sym> = t383;

    // 0x14115512d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x14115518b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe40cdeaffe251d62;

    // 0x141155197: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3404;

    // 0x1411551d7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3419;

    // 0x1411551fe: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3507;

    // 0x14115520c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3534;

    // 0x14115526c: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141155276: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115528a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x49;
    *(uint8_t*)0x7fff001fed6e = 0x55;
    *(uint8_t*)0x7fff001fed6d = 0x48;
    *(uint8_t*)0x7fff001fed6c = 0x2b;
    *(uint8_t*)0x7fff001fed6b = 0x2c;
    *(uint8_t*)0x7fff001fed6a = 0x1d;
    *(uint8_t*)0x7fff001fed69 = 0x81;
    *(uint64_t*)0x7fff001fed68 = v3705;

    // 0x141155298: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3723;

    // 0x1411552f5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x49;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0x48;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0x2c;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x81;
    *(uint64_t*)0x7fff001fed88 = v3822;

    // 0x1411553f7: cmp r11, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x1411553fd: and eax, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x1411554ef: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4420;

    // 0x141155513: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14115551a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x90;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0x75;
    *(uint8_t*)0x7fff001fee14 = 0x68;
    *(uint8_t*)0x7fff001fee13 = 0x59;
    *(uint8_t*)0x7fff001fee12 = 0x53;
    *(uint8_t*)0x7fff001fee11 = 0x16;
    *(uint64_t*)0x7fff001fee10 = v4485;

    // 0x141155522: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v4498;

    // 0x14115552d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t400;
    *(uint8_t*)0x7fff001feda6 = t401;
    *(uint8_t*)0x7fff001feda5 = t402;
    *(uint8_t*)0x7fff001feda4 = t403;
    *(uint8_t*)0x7fff001feda3 = t404;
    *(uint8_t*)0x7fff001feda2 = t405;
    *(uint8_t*)0x7fff001feda1 = t406;
    *(uint64_t*)0x7fff001feda0 = v4511;

    // 0x14115553b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v4524;

    // 0x141155549: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x28;
    *(uint8_t*)0x7fff001fedb6 = 0xed;
    *(uint8_t*)0x7fff001fedb5 = 0xe9;
    *(uint8_t*)0x7fff001fedb4 = 0x2e;
    *(uint8_t*)0x7fff001fedb3 = 0xdf;
    *(uint8_t*)0x7fff001fedb2 = 0xbb;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v4537;

    // 0x14115555a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4552;

    // 0x141155589: and ebx, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x14115558c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t415;
    *(uint8_t*)0x7fff001fedce = t416;
    *(uint8_t*)0x7fff001fedcd = t417;
    *(uint8_t*)0x7fff001fedcc = t418;
    *(uint8_t*)0x7fff001fedcb = t419;
    *(uint8_t*)0x7fff001fedca = t420;
    *(uint8_t*)0x7fff001fedc9 = t421;
    *(uint64_t*)0x7fff001fedc8 = v4608;

    // 0x14115559a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
    *(uint64_t*)0x7fff001fedb8 = v4637;

    // 0x14115564e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v4848;

    // 0x14115566c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v4888;

    // 0x1411556af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v4968;

    // 0x1411556c9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5007;

    // 0x14115571b: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fed2f = t450;
    *(uint8_t*)0x7fff001fed2e = t451;
    *(uint8_t*)0x7fff001fed2d = t452;
    *(uint8_t*)0x7fff001fed2c = t453;
    *(uint8_t*)0x7fff001fed2b = t454;
    *(uint8_t*)0x7fff001fed2a = t455;
    *(uint8_t*)0x7fff001fed29 = t456;
    *(uint64_t*)0x7fff001fed28 = v5095;

    // 0x14115571f: and r11d, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x141155722: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x141155736: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t465;
    *(uint8_t*)0x7fff001fee06 = t466;
    *(uint8_t*)0x7fff001fee05 = t467;
    *(uint8_t*)0x7fff001fee04 = t468;
    *(uint8_t*)0x7fff001fee03 = t469;
    *(uint8_t*)0x7fff001fee02 = t470;
    *(uint8_t*)0x7fff001fee01 = t471;
    *(uint64_t*)0x7fff001fee00 = v4695;

    // 0x141155740: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t472;
    *(uint8_t*)0x7fff001fedfe = t473;
    *(uint8_t*)0x7fff001fedfd = t474;
    *(uint8_t*)0x7fff001fedfc = t475;
    *(uint8_t*)0x7fff001fedfb = t476;
    *(uint8_t*)0x7fff001fedfa = t477;
    *(uint8_t*)0x7fff001fedf9 = t478;
    *(uint64_t*)0x7fff001fedf8 = v5024;

    // 0x141155863: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5500;

    // 0x14115589b: mov ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x1411558b5: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x49;
    *(uint8_t*)0x7fff001ff00e = 0x55;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x2b;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0x81;
    *(uint64_t*)0x7fff001ff008 = v5582;

    // 0x141155995: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v5692;

    // 0x141155998: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v5815;

    // 0x14115599c: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v5867;

    // 0x1411559a9: movzx esi, bl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x1411559c7: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v5976;

    // 0x1411559f9: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
    *(uint64_t*)0x7fff001fef40 = v6043;

    // 0x141155a0e: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t517;
    *(uint8_t*)0x7fff001fef96 = t518;
    *(uint8_t*)0x7fff001fef95 = t519;
    *(uint8_t*)0x7fff001fef94 = t520;
    *(uint8_t*)0x7fff001fef93 = t521;
    *(uint8_t*)0x7fff001fef92 = t522;
    *(uint8_t*)0x7fff001fef91 = t523;
    *(uint64_t*)0x7fff001fef90 = v6068;

    // 0x141155a2d: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v6103;

    // 0x141155a60: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v6158;

    // 0x1403af655: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x1403af65a;

    // 0x1403af662: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x1403af666;

    // 0x4955482b2c1d8184: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t538;
    *(uint8_t*)0x4955482b2c1d8184 = t538;

    // 0x4955482b2c1d8186: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t539;
    *(uint8_t*)0x4955482b2c1d8184 = t539;

    // 0x4955482b2c1d8188: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t540;
    *(uint8_t*)0x4955482b2c1d8184 = t540;

    // 0x4955482b2c1d818a: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t541;
    *(uint8_t*)0x4955482b2c1d8184 = t541;

    // 0x4955482b2c1d818c: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t542;
    *(uint8_t*)0x4955482b2c1d8184 = t542;

    // 0x4955482b2c1d818e: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t543;
    *(uint8_t*)0x4955482b2c1d8184 = t543;

    // 0x4955482b2c1d8190: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t544;
    *(uint8_t*)0x4955482b2c1d8184 = t544;

    // 0x4955482b2c1d8192: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t545;
    *(uint8_t*)0x4955482b2c1d8184 = t545;

    // 0x4955482b2c1d8194: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t546;
    *(uint8_t*)0x4955482b2c1d8184 = t546;

    // 0x4955482b2c1d8196: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t547;
    *(uint8_t*)0x4955482b2c1d8184 = t547;

    // 0x4955482b2c1d8198: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t548;
    *(uint8_t*)0x4955482b2c1d8184 = t548;

    // 0x4955482b2c1d819a: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t549;
    *(uint8_t*)0x4955482b2c1d8184 = t549;

    // 0x4955482b2c1d819c: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t550;
    *(uint8_t*)0x4955482b2c1d8184 = t550;

    // 0x4955482b2c1d819e: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t551;
    *(uint8_t*)0x4955482b2c1d8184 = t551;

    // 0x4955482b2c1d81a0: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t552;
    *(uint8_t*)0x4955482b2c1d8184 = t552;

    // 0x4955482b2c1d81a2: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t553;
    *(uint8_t*)0x4955482b2c1d8184 = t553;

    // 0x4955482b2c1d81a4: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t554;
    *(uint8_t*)0x4955482b2c1d8184 = t554;

    // 0x4955482b2c1d81a6: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t555;
    *(uint8_t*)0x4955482b2c1d8184 = t555;

    // 0x4955482b2c1d81a8: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t556;
    *(uint8_t*)0x4955482b2c1d8184 = t556;

    // 0x4955482b2c1d81aa: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t557;
    *(uint8_t*)0x4955482b2c1d8184 = t557;

    // 0x4955482b2c1d81ac: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t558;
    *(uint8_t*)0x4955482b2c1d8184 = t558;

    // 0x4955482b2c1d81ae: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t559;
    *(uint8_t*)0x4955482b2c1d8184 = t559;

    // 0x4955482b2c1d81b0: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t560;
    *(uint8_t*)0x4955482b2c1d8184 = t560;

    // 0x4955482b2c1d81b2: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t561;
    *(uint8_t*)0x4955482b2c1d8184 = t561;

    // 0x4955482b2c1d81b4: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t562;
    *(uint8_t*)0x4955482b2c1d8184 = t562;

    // 0x4955482b2c1d81b6: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t563;
    *(uint8_t*)0x4955482b2c1d8184 = t563;

    // 0x4955482b2c1d81b8: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t564;
    *(uint8_t*)0x4955482b2c1d8184 = t564;

    // 0x4955482b2c1d81ba: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t565;
    *(uint8_t*)0x4955482b2c1d8184 = t565;

    // 0x4955482b2c1d81bc: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t566;
    *(uint8_t*)0x4955482b2c1d8184 = t566;

    // 0x4955482b2c1d81be: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t567;
    *(uint8_t*)0x4955482b2c1d8184 = t567;

    // 0x4955482b2c1d81c0: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t568;
    *(uint8_t*)0x4955482b2c1d8184 = t568;

    // 0x4955482b2c1d81c2: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t569;
    *(uint8_t*)0x4955482b2c1d8184 = t569;

    // 0x4955482b2c1d81c4: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t570;
    *(uint8_t*)0x4955482b2c1d8184 = t570;

    // 0x4955482b2c1d81c6: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t571;
    *(uint8_t*)0x4955482b2c1d8184 = t571;

    // 0x4955482b2c1d81c8: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t572;
    *(uint8_t*)0x4955482b2c1d8184 = t572;

    // 0x4955482b2c1d81ca: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t573;
    *(uint8_t*)0x4955482b2c1d8184 = t573;

    // 0x4955482b2c1d81cc: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t574;
    *(uint8_t*)0x4955482b2c1d8184 = t574;

    // 0x4955482b2c1d81ce: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t575;
    *(uint8_t*)0x4955482b2c1d8184 = t575;

    // 0x4955482b2c1d81d0: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t576;
    *(uint8_t*)0x4955482b2c1d8184 = t576;

    // 0x4955482b2c1d81d2: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t577;
    *(uint8_t*)0x4955482b2c1d8184 = t577;

    // 0x4955482b2c1d81d4: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t578;
    *(uint8_t*)0x4955482b2c1d8184 = t578;

    // 0x4955482b2c1d81d6: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t579;
    *(uint8_t*)0x4955482b2c1d8184 = t579;

    // 0x4955482b2c1d81d8: add byte ptr [rax], al
    *(uint8_t*)0x4955482b2c1d8184 = t580;
    *(uint8_t*)0x4955482b2c1d8184 = t580;
```
