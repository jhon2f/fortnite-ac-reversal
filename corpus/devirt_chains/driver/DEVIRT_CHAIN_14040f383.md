# Devirtualized pseudocode — chain driver_14040f383

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f383` |
| seed | `0x9cdcbca29d608888` |
| insns_emulated | `3354` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2c09b4dbdc8395e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 741 |
| raw mem_writes | 6102 |
| stmts after lifting | 1889 |
| constant-only writes before fold | 889 |
| constant-only writes after fold  | 889 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 381 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff330
   rcx = 0x10f52c107929f7e1
   rdx = 0x78835d3bee30eedf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x2c09b4dbdc8395e5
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
  t164 = (v5084 ^ v5062)
  t165 = (v5126 * v5051)
  t166 = (v5133 ^ v4795)
  t167 = (v5137 - v4695)
  t168 = (v5188 ^ v5186)
  t169 = (v5190 * v5186)
  t170 = (v5201 >> 0x3c)
  t171 = (v5210 >> 0x20)
  t172 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
  t173 = (v5226 + v5165)
  t174 = (v5219 ^ v5197)
  t175 = (v5236 * v5186)
  t176 = (v5249 ^ v5247)
  t177 = (v5251 * v5247)
  t178 = (v5262 >> 0x3c)
  t179 = (v5271 >> 0x20)
  t180 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
  t181 = (v5280 ^ v5258)
  t182 = (v5287 * v5247)
  t183 = (v5243 ^ v5294)
  t184 = (v5305 ^ v5298)
  t185 = (v5316 ^ v5314)
  t186 = (v5318 * v5314)
  t187 = (v5329 >> 0x3c)
  t188 = (v5338 >> 0x20)
  t189 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
  t190 = (v5347 ^ v5325)
  t191 = (v5354 * v5314)
  t192 = (v5361 ^ v5294)
  t193 = (v5374 ^ v5372)
  t194 = (v5376 * v5372)
  t195 = (v5387 >> 0x3c)
  t196 = (v5396 >> 0x20)
  t197 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
  t198 = (v5412 ^ v5365)
  t199 = (v5414 | v5307)
  t200 = (v5405 ^ v5383)
  t201 = (v5428 * v5372)
  t202 = (v5435 ^ v5294)
  t203 = (v5446 ^ v5439)
  t204 = (v5489 - v5481)
  t205 = (v5448 | v5421)
  t206 = concat(0x0, ((v5528 == 1) ? 0x1 : 0x0))
  t207 = (v5534 ^ v5532)
  t208 = (v5536 * v5532)
  t209 = (v5547 >> 0x3c)
  t210 = (v5558 >> 0x20)
  t211 = zext<?>(v5567)
  t212 = (v5560 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
  t213 = (v5570 ^ v5543)
  t214 = (v5601 * v5532)
  t215 = (v5608 ^ v5294)
  t216 = (v5612 - v4695)
  t217 = (v5651 + v5643)
  t218 = (v5481 + v4485)
  t219 = (v5677 + v5669)
  t220 = (v5731 * v5738)
  t221 = (v5753 - v5740)
  t222 = (v5738 - v5740)
  t223 = (v5740 + v5719)
  t224 = (v5824 - v5822)
  t225 = (v5826 * v5855)
  t226 = (v5862 + v5822)
  t227 = (v5874 | v4848)
  t228 = concat(extract<63:8>(v5643), 0x1)
  t229 = (v5876 | v4888)
  t230 = concat(extract<63:8>(v5892), ((v5897 == 0) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v5892), (((v5897 == 0) ? 0x1 : 0x0) | 0x1))
  t232 = concat(extract<63:8>(v5892), ((((v5897 == 0) ? 0x1 : 0x0) | 0x1) & 0x9))
  t233 = zext<?>(v5949)
  t234 = (v5963 * v5952)
  t235 = (v5971 + v5961)
  t236 = (v6021 - v6019)
  t237 = (v6012 | v5729)
  t238 = (v6031 * v6023)
  t239 = (v6038 + v6019)
  t240 = (v6061 * v5855)
  t241 = (v6063 + v5719)
  t242 = (v6090 * v5855)
  t243 = (v6121 - v6123)
  t244 = (v6123 + v4485)
  t245 = (v6143 + v6141)
  t246 = (v6192 * v5729)
  t247 = (v6186 - v6200)
  t248 = (v6212 + v6204)
  t249 = (v6236 + v6234)
  t250 = (v6258 + v6250)
  t251 = (v6280 + v6272)
  t252 = (v6294 + v6200)
  t253 = (v6342 + v6334)
  t254 = (v6344 + v5691)
  t255 = zext<?>(v6560)
  t256 = (v6394 * v6569)
  t257 = (v6575 >> 0x20)
  t258 = (v6584 >> 0x3c)
  t259 = (v6577 >> (zext<64>(extract<7:0>(v6586)) & 0x3f))
  t260 = (v6593 ^ v6571)
  t261 = (v6600 * v6569)
  t262 = (v6607 ^ v6558)
  t263 = (v6635 * v6611)
  t264 = (v6641 ^ v6558)
  t265 = (v6643 ^ v6637)
  t266 = (v6665 * v6611)
  t267 = (v6671 ^ v6667)
  t268 = zext<?>(v6680)
  t269 = zext<?>(v6685)
  t270 = (v6567 & v6563)
  t271 = (v6563 >> 0x3a)
  t272 = zext<?>(v6707)
  t273 = zext<?>(v6710)
  t274 = (v6650 >> 0x2)
  t275 = (v6565 * v6611)
  t276 = (v6729 - v6725)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v3127)
  t362 = extract<55:48>(v3127)
  t363 = extract<47:40>(v3127)
  t364 = extract<39:32>(v3127)
  t365 = extract<31:24>(v3127)
  t366 = extract<23:16>(v3127)
  t367 = extract<15:8>(v3127)
  t368 = extract<63:56>(v3148)
  t369 = extract<55:48>(v3148)
  t370 = extract<47:40>(v3148)
  t371 = extract<39:32>(v3148)
  t372 = extract<31:24>(v3148)
  t373 = extract<23:16>(v3148)
  t374 = extract<15:8>(v3148)
  t375 = extract<63:56>(v3167)
  t376 = extract<55:48>(v3167)
  t377 = extract<47:40>(v3167)
  t378 = extract<39:32>(v3167)
  t379 = extract<31:24>(v3167)
  t380 = extract<23:16>(v3167)
  t381 = extract<15:8>(v3167)
  t382 = (extract<31:0>(v3197) & 0xe2a8b0)
  t383 = (v3080 - v3073)
  t384 = (extract<31:0>(v3227) | v3204)
  t385 = (v3073 - v3066)
  t386 = (extract<31:0>(v3188) + zext<?>(v3239))
  t387 = (v3245 - v3229)
  t388 = (v3254 + 0xfff15458)
  t389 = extract<63:56>(v3279)
  t390 = extract<55:48>(v3279)
  t391 = extract<47:40>(v3279)
  t392 = extract<39:32>(v3279)
  t393 = extract<31:24>(v3279)
  t394 = extract<23:16>(v3279)
  t395 = extract<15:8>(v3279)
  t396 = (v4119 - v4126)
  t397 = (extract<31:0>(v4143) & extract<31:0>(v4068))
  t398 = extract<63:56>(v4498)
  t399 = extract<55:48>(v4498)
  t400 = extract<47:40>(v4498)
  t401 = extract<39:32>(v4498)
  t402 = extract<31:24>(v4498)
  t403 = extract<23:16>(v4498)
  t404 = extract<15:8>(v4498)
  t405 = extract<63:56>(v4511)
  t406 = extract<55:48>(v4511)
  t407 = extract<47:40>(v4511)
  t408 = extract<39:32>(v4511)
  t409 = extract<31:24>(v4511)
  t410 = extract<23:16>(v4511)
  t411 = extract<15:8>(v4511)
  t412 = extract<63:56>(v4524)
  t413 = extract<55:48>(v4524)
  t414 = extract<47:40>(v4524)
  t415 = extract<39:32>(v4524)
  t416 = extract<31:24>(v4524)
  t417 = extract<23:16>(v4524)
  t418 = extract<15:8>(v4524)
  t419 = (extract<31:0>(v4565) & 0x1)
  t420 = extract<63:56>(v4608)
  t421 = extract<55:48>(v4608)
  t422 = extract<47:40>(v4608)
  t423 = extract<39:32>(v4608)
  t424 = extract<31:24>(v4607)
  t425 = extract<23:16>(v4607)
  t426 = extract<15:8>(v4607)
  t427 = extract<63:56>(v4637)
  t428 = extract<55:48>(v4637)
  t429 = extract<47:40>(v4637)
  t430 = extract<39:32>(v4637)
  t431 = extract<31:24>(v4637)
  t432 = extract<23:16>(v4637)
  t433 = extract<15:8>(v4637)
  t434 = extract<63:56>(v4848)
  t435 = extract<55:48>(v4848)
  t436 = extract<47:40>(v4848)
  t437 = extract<39:32>(v4848)
  t438 = extract<31:24>(v4848)
  t439 = extract<23:16>(v4848)
  t440 = extract<15:8>(v4848)
  t441 = extract<63:56>(v4888)
  t442 = extract<55:48>(v4888)
  t443 = extract<47:40>(v4888)
  t444 = extract<39:32>(v4888)
  t445 = extract<31:24>(v4888)
  t446 = extract<23:16>(v4888)
  t447 = extract<15:8>(v4888)
  t448 = extract<63:56>(v4968)
  t449 = extract<55:48>(v4968)
  t450 = extract<47:40>(v4968)
  t451 = extract<39:32>(v4968)
  t452 = extract<31:24>(v4968)
  t453 = extract<23:16>(v4968)
  t454 = extract<15:8>(v4968)
  t455 = extract<63:56>(v5095)
  t456 = extract<55:48>(v5095)
  t457 = extract<47:40>(v5095)
  t458 = extract<39:32>(v5095)
  t459 = extract<31:24>(v5095)
  t460 = extract<23:16>(v5095)
  t461 = extract<15:8>(v5095)
  t462 = extract<63:56>(v4695)
  t463 = extract<55:48>(v4695)
  t464 = extract<47:40>(v4695)
  t465 = extract<39:32>(v4695)
  t466 = extract<31:24>(v4695)
  t467 = extract<23:16>(v4695)
  t468 = extract<15:8>(v4695)
  t469 = extract<31:0>(v5549)
  t470 = extract<63:56>(v5691)
  t471 = extract<55:48>(v5691)
  t472 = extract<47:40>(v5691)
  t473 = extract<39:32>(v5691)
  t474 = extract<31:24>(v5691)
  t475 = extract<23:16>(v5691)
  t476 = extract<15:8>(v5691)
  t477 = extract<63:56>(v5814)
  t478 = extract<55:48>(v5814)
  t479 = extract<47:40>(v5814)
  t480 = extract<39:32>(v5814)
  t481 = extract<31:24>(v5814)
  t482 = extract<23:16>(v5814)
  t483 = extract<15:8>(v5814)
  t484 = extract<63:56>(v5866)
  t485 = extract<55:48>(v5866)
  t486 = extract<47:40>(v5866)
  t487 = extract<39:32>(v5866)
  t488 = extract<31:24>(v5866)
  t489 = extract<23:16>(v5866)
  t490 = extract<15:8>(v5866)
  t491 = ((((v5897 == 0) ? 0x1 : 0x0) | 0x1) & 0x9)
  t492 = zext<?>(v5948)
  t493 = extract<63:56>(v5975)
  t494 = extract<55:48>(v5975)
  t495 = extract<47:40>(v5975)
  t496 = extract<39:32>(v5975)
  t497 = extract<31:24>(v5975)
  t498 = extract<23:16>(v5975)
  t499 = extract<15:8>(v5975)
  t500 = extract<63:56>(v6042)
  t501 = extract<55:48>(v6042)
  t502 = extract<47:40>(v6042)
  t503 = extract<39:32>(v6042)
  t504 = extract<31:24>(v6042)
  t505 = extract<23:16>(v6042)
  t506 = extract<15:8>(v6042)
  t507 = extract<63:56>(v6067)
  t508 = extract<55:48>(v6067)
  t509 = extract<47:40>(v6067)
  t510 = extract<39:32>(v6067)
  t511 = extract<31:24>(v6067)
  t512 = extract<23:16>(v6067)
  t513 = extract<15:8>(v6067)
  t514 = extract<63:56>(v6102)
  t515 = extract<55:48>(v6102)
  t516 = extract<47:40>(v6102)
  t517 = extract<39:32>(v6102)
  t518 = extract<31:24>(v6102)
  t519 = extract<23:16>(v6102)
  t520 = extract<15:8>(v6102)
  t521 = extract<63:56>(v6157)
  t522 = extract<55:48>(v6157)
  t523 = extract<47:40>(v6157)
  t524 = extract<39:32>(v6157)
  t525 = extract<31:24>(v6157)
  t526 = extract<23:16>(v6157)
  t527 = extract<15:8>(v6157)
  t528 = extract<63:56>(v6424)
  t529 = extract<55:48>(v6424)
  t530 = extract<47:40>(v6424)
  t531 = extract<39:32>(v6424)
  t532 = extract<31:24>(v6424)
  t533 = extract<23:16>(v6424)
  t534 = extract<15:8>(v6424)
  t535 = extract<63:56>(v6400)
  t536 = extract<55:48>(v6400)
  t537 = extract<47:40>(v6400)
  t538 = extract<39:32>(v6400)
  t539 = extract<31:24>(v6400)
  t540 = extract<23:16>(v6400)
  t541 = extract<15:8>(v6400)
  t542 = extract<63:56>(v6408)
  t543 = extract<55:48>(v6408)
  t544 = extract<47:40>(v6408)
  t545 = extract<39:32>(v6408)
  t546 = extract<31:24>(v6408)
  t547 = extract<23:16>(v6408)
  t548 = extract<15:8>(v6408)
  t549 = extract<63:56>(v6440)
  t550 = extract<55:48>(v6440)
  t551 = extract<47:40>(v6440)
  t552 = extract<39:32>(v6440)
  t553 = extract<31:24>(v6440)
  t554 = extract<23:16>(v6440)
  t555 = extract<15:8>(v6440)
  t556 = extract<63:56>(v6430)
  t557 = extract<55:48>(v6430)
  t558 = extract<47:40>(v6430)
  t559 = extract<39:32>(v6430)
  t560 = extract<31:24>(v6430)
  t561 = extract<23:16>(v6430)
  t562 = extract<15:8>(v6430)
  t563 = extract<63:56>(v6438)
  t564 = extract<55:48>(v6438)
  t565 = extract<47:40>(v6438)
  t566 = extract<39:32>(v6438)
  t567 = extract<31:24>(v6438)
  t568 = extract<23:16>(v6438)
  t569 = extract<15:8>(v6438)
  t570 = extract<31:0>(v6444)
  t571 = (extract<31:0>(v6611) * 0x6efe)
  t572 = (v6680 ^ 0x611e)
  t573 = extract<31:0>(v6650)
  t574 = (v6707 & 0x3)
  t575 = extract<63:56>(v6693)
  t576 = extract<55:48>(v6693)
  t577 = extract<47:40>(v6693)
  t578 = extract<39:32>(v6693)
  t579 = extract<31:24>(v6693)
  t580 = extract<23:16>(v6693)
  t581 = extract<15:8>(v6693)
  t582 = extract<63:56>(v6700)
  t583 = extract<55:48>(v6700)
  t584 = extract<47:40>(v6700)
  t585 = extract<39:32>(v6700)
  t586 = extract<31:24>(v6700)
  t587 = extract<23:16>(v6700)
  t588 = extract<15:8>(v6700)
  t589 = extract<7:0>(v6693)
  t590 = (0x2 * extract<7:0>(v6693))
  t591 = (0x3 * extract<7:0>(v6693))
  t592 = (0x4 * extract<7:0>(v6693))
  t593 = (0x5 * extract<7:0>(v6693))
  t594 = (0x6 * extract<7:0>(v6693))
  t595 = (0x7 * extract<7:0>(v6693))
  t596 = (0x8 * extract<7:0>(v6693))
  t597 = (0x9 * extract<7:0>(v6693))
  t598 = (0xa * extract<7:0>(v6693))
  t599 = (0xb * extract<7:0>(v6693))
  t600 = (0xc * extract<7:0>(v6693))
  t601 = (0xd * extract<7:0>(v6693))
  t602 = (0xe * extract<7:0>(v6693))
  t603 = (0xf * extract<7:0>(v6693))
  t604 = (0x10 * extract<7:0>(v6693))
  t605 = (0x11 * extract<7:0>(v6693))
  t606 = (0x12 * extract<7:0>(v6693))
  t607 = (0x13 * extract<7:0>(v6693))
  t608 = (0x14 * extract<7:0>(v6693))
  t609 = (0x15 * extract<7:0>(v6693))
  t610 = (0x16 * extract<7:0>(v6693))
  t611 = (0x17 * extract<7:0>(v6693))
  t612 = (0x18 * extract<7:0>(v6693))
  t613 = (0x19 * extract<7:0>(v6693))
  t614 = (0x1a * extract<7:0>(v6693))
  t615 = (0x1b * extract<7:0>(v6693))
  t616 = (0x1c * extract<7:0>(v6693))
  t617 = (0x1d * extract<7:0>(v6693))
  t618 = (0x1e * extract<7:0>(v6693))
  t619 = (0x1f * extract<7:0>(v6693))
  t620 = (0x20 * extract<7:0>(v6693))
  t621 = (0x21 * extract<7:0>(v6693))
  t622 = (0x22 * extract<7:0>(v6693))
  t623 = (0x23 * extract<7:0>(v6693))
  t624 = (0x24 * extract<7:0>(v6693))
  t625 = (0x25 * extract<7:0>(v6693))
  t626 = (0x26 * extract<7:0>(v6693))
  t627 = (0x27 * extract<7:0>(v6693))
  t628 = (0x28 * extract<7:0>(v6693))
  t629 = (0x29 * extract<7:0>(v6693))
  t630 = (0x2a * extract<7:0>(v6693))
  t631 = (0x2b * extract<7:0>(v6693))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c7f9c5: mov rax, qword ptr [r12]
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

    // 0x14115503c: add rdi, r9
    rdi = v2949;

    // 0x14115505c: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14115506b: add r10, r9
    r10 = v2998;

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

    // 0x14115517c: add r11, rdx
    r11 = v3349;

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

    // 0x1411552f2: add rbx, r9
    rbx = v3774;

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

    // 0x141155726: xor rbx, rsi
    rbx = t164;

    // 0x141155729: imul rbx, rdx
    rbx = t165;

    // 0x14115572d: xor rbx, rax
    rbx = t166;

    // 0x141155730: sub rbx, r10
    rbx = t167;

    // 0x141155733: mov rdi, r10
    rdi = v4695;

    // 0x14115573a: sub rbx, r13
    rbx = v5144;

    // 0x14115573d: mov rsi, r13
    rsi = v5024;

    // 0x14115574e: mov rdx, r12
    rdx = v2992;

    // 0x141155751: xor rdx, rax
    rdx = t168;

    // 0x141155754: imul rdx, rax
    rdx = t169;

    // 0x141155758: mov rcx, rdx
    rcx = v5197;

    // 0x14115575b: shr rcx, 0x3c
    rcx = t170;

    // 0x14115575f: mov r15, rdx
    r15 = v5197;

    // 0x141155762: shr r15, 0x20
    r15 = t171;

    // 0x141155766: shr r15, cl
    r15 = t172;

    // 0x141155773: add r9, rbx
    r9 = t173;

    // 0x141155776: xor r15, rdx
    r15 = t174;

    // 0x141155779: imul r15, rax
    r15 = t175;

    // 0x141155787: mov rbx, r12
    rbx = v2992;

    // 0x14115578a: xor rbx, rax
    rbx = t176;

    // 0x14115578d: imul rbx, rax
    rbx = t177;

    // 0x141155791: mov rcx, rbx
    rcx = v5258;

    // 0x141155794: shr rcx, 0x3c
    rcx = t178;

    // 0x141155798: mov rdx, rbx
    rdx = v5258;

    // 0x14115579b: shr rdx, 0x20
    rdx = t179;

    // 0x14115579f: shr rdx, cl
    rdx = t180;

    // 0x1411557a2: xor rdx, rbx
    rdx = t181;

    // 0x1411557a5: imul rdx, rax
    rdx = t182;

    // 0x1411557a9: xor r15, rdx
    r15 = t183;

    // 0x1411557b6: xor rax, r15
    rax = t184;

    // 0x1411557c3: mov r13, r12
    r13 = v2992;

    // 0x1411557c6: xor r13, r15
    r13 = t185;

    // 0x1411557c9: imul r13, r15
    r13 = t186;

    // 0x1411557cd: mov rcx, r13
    rcx = v5325;

    // 0x1411557d0: shr rcx, 0x3c
    rcx = t187;

    // 0x1411557d4: mov rbx, r13
    rbx = v5325;

    // 0x1411557d7: shr rbx, 0x20
    rbx = t188;

    // 0x1411557db: shr rbx, cl
    rbx = t189;

    // 0x1411557de: xor rbx, r13
    rbx = t190;

    // 0x1411557e1: imul rbx, r15
    rbx = t191;

    // 0x1411557e5: xor rbx, rdx
    rbx = t192;

    // 0x1411557f2: mov r10, r12
    r10 = v2992;

    // 0x1411557f5: xor r10, r15
    r10 = t193;

    // 0x1411557f8: imul r10, r15
    r10 = t194;

    // 0x1411557fc: mov rcx, r10
    rcx = v5383;

    // 0x1411557ff: shr rcx, 0x3c
    rcx = t195;

    // 0x141155803: mov r13, r10
    r13 = v5383;

    // 0x141155806: shr r13, 0x20
    r13 = t196;

    // 0x14115580a: shr r13, cl
    r13 = t197;

    // 0x141155817: xor rcx, rbx
    rcx = t198;

    // 0x14115581a: or rcx, rax
    rcx = t199;

    // 0x14115581d: xor r13, r10
    r13 = t200;

    // 0x141155820: imul r13, r15
    r13 = t201;

    // 0x141155824: xor r13, rdx
    r13 = t202;

    // 0x141155831: xor r10, r13
    r10 = t203;

    // 0x141155834: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3404;

    // 0x14115584f: add r13, rdi
    r13 = v5152;

    // 0x14115585c: sub rsi, r13
    rsi = t204;

    // 0x14115586e: or r10, rcx
    r10 = t205;

    // 0x141155871: sete r11b
    r11 = t206;

    // 0x14115587f: mov rdi, r12
    rdi = v2992;

    // 0x141155882: xor rdi, r10
    rdi = t207;

    // 0x141155885: imul rdi, r10
    rdi = t208;

    // 0x141155889: mov rax, rdi
    rax = v5543;

    // 0x14115588c: shr rax, 0x3c
    rax = t209;

    // 0x141155890: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x141155894: mov r12, rdi
    r12 = v5543;

    // 0x141155897: shr r12, 0x20
    r12 = t210;

    // 0x14115589b: mov ecx, eax
    rcx = t211;

    // 0x14115589d: shr r12, cl
    r12 = t212;

    // 0x1411558a0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3507;

    // 0x1411558a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3534;

    // 0x1411558ae: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3822;

    // 0x1411558bc: xor r12, rdi
    r12 = t213;

    // 0x1411558bf: imul r12, r10
    r12 = t214;

    // 0x1411558c3: xor r12, rdx
    r12 = t215;

    // 0x1411558c6: sub r12, qword ptr [rbp - 0x30]
    r12 = t216;

    // 0x1411558ca: sub r12, qword ptr [rbp - 0x38]
    r12 = v5619;

    // 0x1411558ce: sub r12, r9
    r12 = v5627;

    // 0x1411558d1: sub r12, rsi
    r12 = v5635;

    // 0x1411558de: add rcx, r12
    rcx = t217;

    // 0x1411558e1: add r13, qword ptr [rbp - 0x20]
    r13 = t218;

    // 0x1411558e5: add r13, rsi
    r13 = v5661;

    // 0x1411558f2: add rax, r13
    rax = t219;

    // 0x1411558f9: add rax, rcx
    rax = v5679;

    // 0x141155904: or rcx, qword ptr [rbp - 0xf8]
    rcx = v2923;

    // 0x14115591c: mov r9, rcx
    r9 = v5710;

    // 0x14115591f: mov r13, qword ptr [rbp - 0x68]
    r13 = v4608;

    // 0x141155923: or r9, r13
    r9 = v5729;

    // 0x141155926: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3127;

    // 0x14115592d: imul r9, rbx
    r9 = t220;

    // 0x141155931: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5108;

    // 0x141155935: or rdi, qword ptr [rbp - 0x18]
    rdi = v5007;

    // 0x141155939: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3148;

    // 0x141155940: sub r10, r9
    r10 = t221;

    // 0x141155947: sub rbx, r9
    rbx = t222;

    // 0x14115594a: sub rbx, r10
    rbx = v5767;

    // 0x14115594d: add r9, rdx
    r9 = t223;

    // 0x141155950: add r9, r10
    r9 = v5783;

    // 0x141155953: mov r10, r11
    r10 = v5594;

    // 0x141155956: mov r15, qword ptr [rbp - 0x40]
    r15 = v5499;

    // 0x14115595a: or r10, r15
    r10 = v5801;

    // 0x141155961: add r9, rbx
    r9 = v5791;

    // 0x141155964: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3279;

    // 0x141155968: mov r8, qword ptr [rbp - 0x70]
    r8 = v4498;

    // 0x14115596c: sub r8, rbx
    r8 = t224;

    // 0x14115596f: or rcx, r15
    rcx = v5801;

    // 0x141155972: or rcx, r11
    rcx = v5594;

    // 0x141155975: or rcx, rdi
    rcx = v5746;

    // 0x141155978: or rcx, r13
    rcx = v5729;

    // 0x14115597b: imul r8, rcx
    r8 = t225;

    // 0x14115597f: add r8, rbx
    r8 = t226;

    // 0x141155982: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4968;

    // 0x141155986: or rbx, qword ptr [rbp - 0x58]
    rbx = t227;

    // 0x14115598a: mov r12b, byte ptr [rbp - 1]
    r12 = t228;

    // 0x141155991: or rbx, qword ptr [rbp - 0x60]
    rbx = t229;

    // 0x1411559a0: setne bl
    rbx = t230;

    // 0x1411559a3: or bl, r12b
    rbx = t231;

    // 0x1411559a6: and bl, sil
    rbx = t232;

    // 0x1411559a9: movzx esi, bl
    rsi = t233;

    // 0x1411559ac: or rsi, r10
    rsi = v5950;

    // 0x1411559af: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3419;

    // 0x1411559b6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3705;

    // 0x1411559c0: imul r9, rsi
    r9 = t234;

    // 0x1411559c4: add r9, r8
    r9 = t235;

    // 0x1411559ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v4420;

    // 0x1411559d5: mov rsi, r8
    rsi = v5994;

    // 0x1411559d8: or rsi, r15
    rsi = v5996;

    // 0x1411559db: or rsi, r11
    rsi = v5998;

    // 0x1411559de: or rsi, rdi
    rsi = v6005;

    // 0x1411559e1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4537;

    // 0x1411559e5: mov r9, qword ptr [rbp - 0x90]
    r9 = v4511;

    // 0x1411559ec: sub r9, rdi
    r9 = t236;

    // 0x1411559ef: or rsi, r13
    rsi = t237;

    // 0x1411559f2: imul rsi, r9
    rsi = t238;

    // 0x1411559f6: add rsi, rdi
    rsi = t239;

    // 0x141155a00: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3167;

    // 0x141155a07: imul rsi, rcx
    rsi = t240;

    // 0x141155a0b: add rsi, rdx
    rsi = t241;

    // 0x141155a15: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4524;

    // 0x141155a1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4552;

    // 0x141155a23: sub rdx, rsi
    rdx = v6086;

    // 0x141155a26: imul rdx, rcx
    rdx = t242;

    // 0x141155a2a: add rdx, rsi
    rdx = v6098;

    // 0x141155a3e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4637;

    // 0x141155a42: sub rcx, rdx
    rcx = t243;

    // 0x141155a45: add rdx, qword ptr [rbp - 0x20]
    rdx = t244;

    // 0x141155a49: mov rsi, rdx
    rsi = v6133;

    // 0x141155a56: add rdx, rsi
    rdx = t245;

    // 0x141155a5d: add rdx, rcx
    rdx = v6145;

    // 0x141155a71: mov rdi, r8
    rdi = v5994;

    // 0x141155a74: imul rcx, r8
    rcx = v6176;

    // 0x141155a82: imul rdi, rdx
    rdi = v6184;

    // 0x141155a93: imul rdx, r13
    rdx = t246;

    // 0x141155a97: sub rdi, rdx
    rdi = t247;

    // 0x141155aa4: add rsi, rdi
    rsi = t248;

    // 0x141155aac: sub rdi, rsi
    rdi = v6204;

    // 0x141155aaf: mov r8, rdi
    r8 = v6226;

    // 0x141155abc: add rdi, r8
    rdi = t249;

    // 0x141155ac4: sub r8, rdi
    r8 = v6234;

    // 0x141155ad1: add r9, r8
    r9 = t250;

    // 0x141155ad8: sub r8, r9
    r8 = v6250;

    // 0x141155ae5: add r10, r8
    r10 = t251;

    // 0x141155af3: add rcx, rdx
    rcx = t252;

    // 0x141155af6: add rcx, rsi
    rcx = v6302;

    // 0x141155af9: add rcx, rdi
    rcx = v6310;

    // 0x141155afc: add rcx, r9
    rcx = v6318;

    // 0x141155aff: add rcx, r10
    rcx = v6326;

    // 0x141155b0c: add rdx, rcx
    rdx = t253;

    // 0x141155b0f: add rdx, rax
    rdx = t254;

    // 0x141155b12: mov r12, r14
    r12 = v5556;

    // 0x141155b1c: pop rbp
    rbp = v2057;

    // 0x140456aff: mov rsp, r12
    rsp = v6360;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5814;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5866;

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
    rax = v5975;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6042;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6067;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6102;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014646b: mov rdi, r8
    rdi = v6394;

    // 0x14014646e: mov ebx, edx
    rbx = t255;

    // 0x140146470: mov rsi, rcx
    rsi = v6388;

    // 0x140146491: imul r8, rdx
    r8 = t256;

    // 0x140146495: mov r14, r8
    r14 = v6571;

    // 0x140146498: shr r14, 0x20
    r14 = t257;

    // 0x14014649c: mov rcx, r8
    rcx = v6571;

    // 0x14014649f: shr rcx, 0x3c
    rcx = t258;

    // 0x1401464a3: shr r14, cl
    r14 = t259;

    // 0x1401464a6: xor r14, r8
    r14 = t260;

    // 0x1401464a9: imul r14, rdx
    r14 = t261;

    // 0x1401464ad: xor r14, rdi
    r14 = t262;

    // 0x1401464c3: imul rdx, r14
    rdx = t263;

    // 0x1401464d1: xor rcx, rdi
    rcx = t264;

    // 0x1401464d4: xor rcx, rdx
    rcx = t265;

    // 0x140146551: imul r8, r14
    r8 = t266;

    // 0x14014655f: xor rdx, r8
    rdx = t267;

    // 0x140146562: imul r9d, r14d, 0x6efe
    r9 = t268;

    // 0x140146569: xor r9d, 0x611e
    r9 = t269;

    // 0x140146570: and rax, rsi
    rax = t270;

    // 0x140146573: shr rsi, 0x3a
    rsi = t271;

    // 0x140146577: mov r8d, ecx
    r8 = t272;

    // 0x14014657a: and r8d, 3
    r8 = t273;

    // 0x14014657e: shr rcx, 2
    rcx = t274;

    // 0x140146582: imul r10, r14
    r10 = t275;

    // 0x14014658d: sub r11, r10
    r11 = t276;

    // 0x14014659a: call r11
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040f39a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c7f9d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c7f9e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c7f9f9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141154f8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141154fe2: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe029c6433f290d17;

    // 0x141154fe5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141154ff6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe029c6433f290d18;

    // 0x14115500a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe96ef5aa014de54;

    // 0x141155021: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe96ef5aa014de53;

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
    *(uint8_t*)0x7fff001fed57 = 0xbd;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0xa4;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint8_t*)0x7fff001fed53 = 0x60;
    *(uint8_t*)0x7fff001fed52 = 0x93;
    *(uint8_t*)0x7fff001fed51 = 0x70;
    *(uint64_t*)0x7fff001fed50 = v3096;

    // 0x1411550cf: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t361;
    *(uint8_t*)0x7fff001fed4e = t362;
    *(uint8_t*)0x7fff001fed4d = t363;
    *(uint8_t*)0x7fff001fed4c = t364;
    *(uint8_t*)0x7fff001fed4b = t365;
    *(uint8_t*)0x7fff001fed4a = t366;
    *(uint8_t*)0x7fff001fed49 = t367;
    *(uint64_t*)0x7fff001fed48 = v3127;

    // 0x1411550e0: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t368;
    *(uint8_t*)0x7fff001fed46 = t369;
    *(uint8_t*)0x7fff001fed45 = t370;
    *(uint8_t*)0x7fff001fed44 = t371;
    *(uint8_t*)0x7fff001fed43 = t372;
    *(uint8_t*)0x7fff001fed42 = t373;
    *(uint8_t*)0x7fff001fed41 = t374;
    *(uint64_t*)0x7fff001fed40 = v3148;

    // 0x1411550ee: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v3167;

    // 0x141155103: and r11d, 0xe2a8b0
    *(bytes<0>*)<sym> = t382;

    // 0x14115510c: cmp rdx, rsi
    *(bytes<0>*)<sym> = t383;

    // 0x141155112: or ebx, r11d
    *(bytes<0>*)<sym> = t384;

    // 0x141155115: cmp rsi, r9
    *(bytes<0>*)<sym> = t385;

    // 0x141155118: adc r10d, 0
    *(bytes<0>*)<sym> = t386;

    // 0x14115511c: sub r10d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x14115511f: add r10d, 0xfff15458
    *(bytes<0>*)<sym> = t388;

    // 0x14115512d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t389;
    *(uint8_t*)0x7fff001fee0e = t390;
    *(uint8_t*)0x7fff001fee0d = t391;
    *(uint8_t*)0x7fff001fee0c = t392;
    *(uint8_t*)0x7fff001fee0b = t393;
    *(uint8_t*)0x7fff001fee0a = t394;
    *(uint8_t*)0x7fff001fee09 = t395;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x14115518b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6b3162f2414ab16e;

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
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0x64;
    *(uint64_t*)0x7fff001fed88 = v3822;

    // 0x1411553f7: cmp r11, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1411553fd: and eax, ebx
    *(bytes<0>*)<sym> = t397;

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
    *(uint8_t*)0x7fff001fedc7 = t398;
    *(uint8_t*)0x7fff001fedc6 = t399;
    *(uint8_t*)0x7fff001fedc5 = t400;
    *(uint8_t*)0x7fff001fedc4 = t401;
    *(uint8_t*)0x7fff001fedc3 = t402;
    *(uint8_t*)0x7fff001fedc2 = t403;
    *(uint8_t*)0x7fff001fedc1 = t404;
    *(uint64_t*)0x7fff001fedc0 = v4498;

    // 0x14115552d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t405;
    *(uint8_t*)0x7fff001feda6 = t406;
    *(uint8_t*)0x7fff001feda5 = t407;
    *(uint8_t*)0x7fff001feda4 = t408;
    *(uint8_t*)0x7fff001feda3 = t409;
    *(uint8_t*)0x7fff001feda2 = t410;
    *(uint8_t*)0x7fff001feda1 = t411;
    *(uint64_t*)0x7fff001feda0 = v4511;

    // 0x14115553b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t412;
    *(uint8_t*)0x7fff001fed96 = t413;
    *(uint8_t*)0x7fff001fed95 = t414;
    *(uint8_t*)0x7fff001fed94 = t415;
    *(uint8_t*)0x7fff001fed93 = t416;
    *(uint8_t*)0x7fff001fed92 = t417;
    *(uint8_t*)0x7fff001fed91 = t418;
    *(uint64_t*)0x7fff001fed90 = v4524;

    // 0x141155549: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x35;
    *(uint8_t*)0x7fff001fedb6 = 0x8f;
    *(uint8_t*)0x7fff001fedb5 = 0x9c;
    *(uint8_t*)0x7fff001fedb4 = 0x59;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x3b;
    *(uint8_t*)0x7fff001fedb1 = 0x6;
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
    *(bytes<0>*)<sym> = t419;

    // 0x14115558c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t420;
    *(uint8_t*)0x7fff001fedce = t421;
    *(uint8_t*)0x7fff001fedcd = t422;
    *(uint8_t*)0x7fff001fedcc = t423;
    *(uint8_t*)0x7fff001fedcb = t424;
    *(uint8_t*)0x7fff001fedca = t425;
    *(uint8_t*)0x7fff001fedc9 = t426;
    *(uint64_t*)0x7fff001fedc8 = v4608;

    // 0x14115559a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t427;
    *(uint8_t*)0x7fff001fedbe = t428;
    *(uint8_t*)0x7fff001fedbd = t429;
    *(uint8_t*)0x7fff001fedbc = t430;
    *(uint8_t*)0x7fff001fedbb = t431;
    *(uint8_t*)0x7fff001fedba = t432;
    *(uint8_t*)0x7fff001fedb9 = t433;
    *(uint64_t*)0x7fff001fedb8 = v4637;

    // 0x14115564e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t434;
    *(uint8_t*)0x7fff001fedde = t435;
    *(uint8_t*)0x7fff001feddd = t436;
    *(uint8_t*)0x7fff001feddc = t437;
    *(uint8_t*)0x7fff001feddb = t438;
    *(uint8_t*)0x7fff001fedda = t439;
    *(uint8_t*)0x7fff001fedd9 = t440;
    *(uint64_t*)0x7fff001fedd8 = v4848;

    // 0x14115566c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t441;
    *(uint8_t*)0x7fff001fedd6 = t442;
    *(uint8_t*)0x7fff001fedd5 = t443;
    *(uint8_t*)0x7fff001fedd4 = t444;
    *(uint8_t*)0x7fff001fedd3 = t445;
    *(uint8_t*)0x7fff001fedd2 = t446;
    *(uint8_t*)0x7fff001fedd1 = t447;
    *(uint64_t*)0x7fff001fedd0 = v4888;

    // 0x1411556af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t452;
    *(uint8_t*)0x7fff001fede2 = t453;
    *(uint8_t*)0x7fff001fede1 = t454;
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
    *(uint8_t*)0x7fff001ff27f = t455;
    *(uint8_t*)0x7fff001ff27e = t456;
    *(uint8_t*)0x7fff001ff27d = t457;
    *(uint8_t*)0x7fff001ff27c = t458;
    *(uint8_t*)0x7fff001ff27b = t459;
    *(uint8_t*)0x7fff001ff27a = t460;
    *(uint8_t*)0x7fff001ff279 = t461;
    *(uint64_t*)0x7fff001ff278 = v5095;

    // 0x141155722: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x141155736: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t462;
    *(uint8_t*)0x7fff001fee06 = t463;
    *(uint8_t*)0x7fff001fee05 = t464;
    *(uint8_t*)0x7fff001fee04 = t465;
    *(uint8_t*)0x7fff001fee03 = t466;
    *(uint8_t*)0x7fff001fee02 = t467;
    *(uint8_t*)0x7fff001fee01 = t468;
    *(uint64_t*)0x7fff001fee00 = v4695;

    // 0x141155740: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5024;

    // 0x141155863: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5499;

    // 0x14115589b: mov ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1411558b5: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x64;
    *(uint64_t*)0x7fff001ff008 = v5581;

    // 0x141155995: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v5691;

    // 0x141155998: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v5814;

    // 0x14115599c: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v5866;

    // 0x1411559a9: movzx esi, bl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1411559c7: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v5975;

    // 0x1411559f9: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t500;
    *(uint8_t*)0x7fff001fef46 = t501;
    *(uint8_t*)0x7fff001fef45 = t502;
    *(uint8_t*)0x7fff001fef44 = t503;
    *(uint8_t*)0x7fff001fef43 = t504;
    *(uint8_t*)0x7fff001fef42 = t505;
    *(uint8_t*)0x7fff001fef41 = t506;
    *(uint64_t*)0x7fff001fef40 = v6042;

    // 0x141155a0e: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t507;
    *(uint8_t*)0x7fff001fef96 = t508;
    *(uint8_t*)0x7fff001fef95 = t509;
    *(uint8_t*)0x7fff001fef94 = t510;
    *(uint8_t*)0x7fff001fef93 = t511;
    *(uint8_t*)0x7fff001fef92 = t512;
    *(uint8_t*)0x7fff001fef91 = t513;
    *(uint64_t*)0x7fff001fef90 = v6067;

    // 0x141155a2d: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v6102;

    // 0x141155a60: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t521;
    *(uint8_t*)0x7fff001fefde = t522;
    *(uint8_t*)0x7fff001fefdd = t523;
    *(uint8_t*)0x7fff001fefdc = t524;
    *(uint8_t*)0x7fff001fefdb = t525;
    *(uint8_t*)0x7fff001fefda = t526;
    *(uint8_t*)0x7fff001fefd9 = t527;
    *(uint64_t*)0x7fff001fefd8 = v6157;

    // 0x140456b02: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140456b07;

    // 0x140456b0f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140456b13;

    // 0x14014645d: push r15
    *(uint8_t*)0x7fff001feff7 = t528;
    *(uint8_t*)0x7fff001feff6 = t529;
    *(uint8_t*)0x7fff001feff5 = t530;
    *(uint8_t*)0x7fff001feff4 = t531;
    *(uint8_t*)0x7fff001feff3 = t532;
    *(uint8_t*)0x7fff001feff2 = t533;
    *(uint8_t*)0x7fff001feff1 = t534;
    *(uint64_t*)0x7fff001feff0 = v6424;

    // 0x14014645f: push r14
    *(uint8_t*)0x7fff001fefef = t535;
    *(uint8_t*)0x7fff001fefee = t536;
    *(uint8_t*)0x7fff001fefed = t537;
    *(uint8_t*)0x7fff001fefec = t538;
    *(uint8_t*)0x7fff001fefeb = t539;
    *(uint8_t*)0x7fff001fefea = t540;
    *(uint8_t*)0x7fff001fefe9 = t541;
    *(uint64_t*)0x7fff001fefe8 = v6400;

    // 0x140146461: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6398;

    // 0x140146463: push rsi
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v6408;

    // 0x140146464: push rdi
    *(uint8_t*)0x7fff001fefd7 = t549;
    *(uint8_t*)0x7fff001fefd6 = t550;
    *(uint8_t*)0x7fff001fefd5 = t551;
    *(uint8_t*)0x7fff001fefd4 = t552;
    *(uint8_t*)0x7fff001fefd3 = t553;
    *(uint8_t*)0x7fff001fefd2 = t554;
    *(uint8_t*)0x7fff001fefd1 = t555;
    *(uint64_t*)0x7fff001fefd0 = v6440;

    // 0x140146465: push rbp
    *(uint8_t*)0x7fff001fefcf = t556;
    *(uint8_t*)0x7fff001fefce = t557;
    *(uint8_t*)0x7fff001fefcd = t558;
    *(uint8_t*)0x7fff001fefcc = t559;
    *(uint8_t*)0x7fff001fefcb = t560;
    *(uint8_t*)0x7fff001fefca = t561;
    *(uint8_t*)0x7fff001fefc9 = t562;
    *(uint64_t*)0x7fff001fefc8 = v6430;

    // 0x140146466: push rbx
    *(uint8_t*)0x7fff001fefc7 = t563;
    *(uint8_t*)0x7fff001fefc6 = t564;
    *(uint8_t*)0x7fff001fefc5 = t565;
    *(uint8_t*)0x7fff001fefc4 = t566;
    *(uint8_t*)0x7fff001fefc3 = t567;
    *(uint8_t*)0x7fff001fefc2 = t568;
    *(uint8_t*)0x7fff001fefc1 = t569;
    *(uint64_t*)0x7fff001fefc0 = v6438;

    // 0x14014646e: mov ebx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1401464b2: mov word ptr [rsi], cx
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint16_t*)0x7fff001ff330 = 0x0;

    // 0x1401464b5: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint16_t*)0x7fff001ff36e = 0x0;

    // 0x1401464d7: test ebx, ebx
    *(bytes<0>*)<sym> = v6560;

    // 0x140146562: imul r9d, r14d, 0x6efe
    *(bytes<0>*)<sym> = t571;

    // 0x140146569: xor r9d, 0x611e
    *(bytes<0>*)<sym> = t572;

    // 0x140146577: mov r8d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14014657a: and r8d, 3
    *(bytes<0>*)<sym> = t574;

    // 0x140146590: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t575;
    *(uint8_t*)0x7fff001fefbe = t576;
    *(uint8_t*)0x7fff001fefbd = t577;
    *(uint8_t*)0x7fff001fefbc = t578;
    *(uint8_t*)0x7fff001fefbb = t579;
    *(uint8_t*)0x7fff001fefba = t580;
    *(uint8_t*)0x7fff001fefb9 = t581;
    *(uint64_t*)0x7fff001fefb8 = v6693;

    // 0x140146595: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v6700;

    // 0x14014659a: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x65;
    *(uint64_t*)0x7fff001fef88 = 0x14014659d;

    // 0x2c09b4dbdc838235: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t589;
    *(uint8_t*)0x7fff001ff330 = t589;

    // 0x2c09b4dbdc838237: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t590;
    *(uint8_t*)0x7fff001ff330 = t590;

    // 0x2c09b4dbdc838239: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t591;
    *(uint8_t*)0x7fff001ff330 = t591;

    // 0x2c09b4dbdc83823b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t592;
    *(uint8_t*)0x7fff001ff330 = t592;

    // 0x2c09b4dbdc83823d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t593;
    *(uint8_t*)0x7fff001ff330 = t593;

    // 0x2c09b4dbdc83823f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t594;
    *(uint8_t*)0x7fff001ff330 = t594;

    // 0x2c09b4dbdc838241: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t595;
    *(uint8_t*)0x7fff001ff330 = t595;

    // 0x2c09b4dbdc838243: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t596;
    *(uint8_t*)0x7fff001ff330 = t596;

    // 0x2c09b4dbdc838245: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t597;
    *(uint8_t*)0x7fff001ff330 = t597;

    // 0x2c09b4dbdc838247: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t598;
    *(uint8_t*)0x7fff001ff330 = t598;

    // 0x2c09b4dbdc838249: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t599;
    *(uint8_t*)0x7fff001ff330 = t599;

    // 0x2c09b4dbdc83824b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t600;
    *(uint8_t*)0x7fff001ff330 = t600;

    // 0x2c09b4dbdc83824d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t601;
    *(uint8_t*)0x7fff001ff330 = t601;

    // 0x2c09b4dbdc83824f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t602;
    *(uint8_t*)0x7fff001ff330 = t602;

    // 0x2c09b4dbdc838251: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t603;
    *(uint8_t*)0x7fff001ff330 = t603;

    // 0x2c09b4dbdc838253: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t604;
    *(uint8_t*)0x7fff001ff330 = t604;

    // 0x2c09b4dbdc838255: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t605;
    *(uint8_t*)0x7fff001ff330 = t605;

    // 0x2c09b4dbdc838257: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t606;
    *(uint8_t*)0x7fff001ff330 = t606;

    // 0x2c09b4dbdc838259: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t607;
    *(uint8_t*)0x7fff001ff330 = t607;

    // 0x2c09b4dbdc83825b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t608;
    *(uint8_t*)0x7fff001ff330 = t608;

    // 0x2c09b4dbdc83825d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t609;
    *(uint8_t*)0x7fff001ff330 = t609;

    // 0x2c09b4dbdc83825f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t610;
    *(uint8_t*)0x7fff001ff330 = t610;

    // 0x2c09b4dbdc838261: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t611;
    *(uint8_t*)0x7fff001ff330 = t611;

    // 0x2c09b4dbdc838263: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t612;
    *(uint8_t*)0x7fff001ff330 = t612;

    // 0x2c09b4dbdc838265: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t613;
    *(uint8_t*)0x7fff001ff330 = t613;

    // 0x2c09b4dbdc838267: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t614;
    *(uint8_t*)0x7fff001ff330 = t614;

    // 0x2c09b4dbdc838269: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t615;
    *(uint8_t*)0x7fff001ff330 = t615;

    // 0x2c09b4dbdc83826b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t616;
    *(uint8_t*)0x7fff001ff330 = t616;

    // 0x2c09b4dbdc83826d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t617;
    *(uint8_t*)0x7fff001ff330 = t617;

    // 0x2c09b4dbdc83826f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t618;
    *(uint8_t*)0x7fff001ff330 = t618;

    // 0x2c09b4dbdc838271: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t619;
    *(uint8_t*)0x7fff001ff330 = t619;

    // 0x2c09b4dbdc838273: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t620;
    *(uint8_t*)0x7fff001ff330 = t620;

    // 0x2c09b4dbdc838275: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t621;
    *(uint8_t*)0x7fff001ff330 = t621;

    // 0x2c09b4dbdc838277: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t622;
    *(uint8_t*)0x7fff001ff330 = t622;

    // 0x2c09b4dbdc838279: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t623;
    *(uint8_t*)0x7fff001ff330 = t623;

    // 0x2c09b4dbdc83827b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t624;
    *(uint8_t*)0x7fff001ff330 = t624;

    // 0x2c09b4dbdc83827d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t625;
    *(uint8_t*)0x7fff001ff330 = t625;

    // 0x2c09b4dbdc83827f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t626;
    *(uint8_t*)0x7fff001ff330 = t626;

    // 0x2c09b4dbdc838281: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t627;
    *(uint8_t*)0x7fff001ff330 = t627;

    // 0x2c09b4dbdc838283: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t628;
    *(uint8_t*)0x7fff001ff330 = t628;

    // 0x2c09b4dbdc838285: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t629;
    *(uint8_t*)0x7fff001ff330 = t629;

    // 0x2c09b4dbdc838287: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t630;
    *(uint8_t*)0x7fff001ff330 = t630;

    // 0x2c09b4dbdc838289: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff330 = t631;
    *(uint8_t*)0x7fff001ff330 = t631;
```
