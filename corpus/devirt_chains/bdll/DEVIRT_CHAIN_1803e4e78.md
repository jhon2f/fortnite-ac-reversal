# Devirtualized pseudocode — chain bdll_1803e4e78

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4e78` |
| seed | `0x3707cc05821aa1f2` |
| insns_emulated | `3504` |
| expected_insns | `779` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae556ee0cdb8f4b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 811 |
| raw mem_writes | 6238 |
| stmts after lifting | 1937 |
| constant-only writes before fold | 883 |
| constant-only writes after fold  | 883 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 409 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xae556ee0cdb7aff
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x7559b9d45b7bdad
   rsp = 0x7fff001fef68
   rip = 0xae556ee0cdb8f4d
```

## CSE common sub-expressions

```
    t1 = (v2922 & v2920)
    t2 = (v2924 * 0x2)
    t3 = (v2920 + v2807)
    t4 = (v2966 - v2964)
    t5 = (v2986 & v2984)
    t6 = (v2974 & v2984)
    t7 = (v2976 & v2984)
    t8 = (v3024 >> 0x23)
    t9 = (v3033 >> 0x22)
   t10 = zext<?>(v3042)
   t11 = concat(0x0, (((~(v3059) & ~(v3063)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3067)
   t13 = zext<?>(v3083)
   t14 = zext<?>(v3092)
   t15 = zext<?>(v3103)
   t16 = (v3104 << 0x23)
   t17 = (v3123 ^ v3121)
   t18 = (v3127 * v3121)
   t19 = (v3138 >> 0x3c)
   t20 = (v3147 >> 0x20)
   t21 = (v3149 >> (zext<64>(extract<7:0>(v3140)) & 0x3f))
   t22 = (v3119 | v3002)
   t23 = (v3156 ^ v3134)
   t24 = (v3181 * v3121)
   t25 = (v3194 ^ v3192)
   t26 = (v3196 * v3192)
   t27 = (v3207 >> 0x3c)
   t28 = (v3216 >> 0x20)
   t29 = (v3218 >> (zext<64>(extract<7:0>(v3209)) & 0x3f))
   t30 = (v3225 ^ v3203)
   t31 = (v3232 * v3192)
   t32 = (v3239 ^ v3188)
   t33 = (v3250 ^ v3243)
   t34 = (v3261 ^ v3259)
   t35 = (v3265 * v3259)
   t36 = (v3276 >> 0x3c)
   t37 = (v3285 >> 0x20)
   t38 = (v3287 >> (zext<64>(extract<7:0>(v3278)) & 0x3f))
   t39 = (v3294 ^ v3272)
   t40 = (v3301 * v3259)
   t41 = (v3308 ^ v3188)
   t42 = (v3319 ^ v3312)
   t43 = (v3321 | v3252)
   t44 = concat(0x0, ((v3340 == 1) ? 0x1 : 0x0))
   t45 = (v3346 ^ v3344)
   t46 = (v3359 * v3344)
   t47 = (v3370 >> 0x3c)
   t48 = (v3379 >> 0x20)
   t49 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t50 = (v3388 ^ v3366)
   t51 = (v3395 * v3344)
   t52 = (v3402 ^ v3188)
   t53 = concat(0x0, ((v3421 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3427)
   t55 = (v3439 ^ v3437)
   t56 = (v3441 * v3437)
   t57 = (v3452 >> 0x3c)
   t58 = (v3461 >> 0x20)
   t59 = (v3463 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t60 = (v3470 ^ v3448)
   t61 = (v3477 * v3437)
   t62 = (v3484 ^ v3188)
   t63 = (v3506 * v3435)
   t64 = (v3519 + v2234)
   t65 = (v3542 + v3488)
   t66 = (v3544 * v3435)
   t67 = (v3788 - v3552)
   t68 = concat(extract<63:8>(v2247), 0x0)
   t69 = (v3974 - v3981)
   t70 = (v3997 + v3989)
   t71 = (v4048 ^ v4046)
   t72 = (v4050 * v4046)
   t73 = (v4061 >> 0x3c)
   t74 = (v4070 >> 0x20)
   t75 = (v4072 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t76 = (v4079 ^ v4057)
   t77 = (v4094 * v4046)
   t78 = (v4107 ^ v4105)
   t79 = (v4109 * v4105)
   t80 = (v4120 >> 0x3c)
   t81 = (v4129 >> 0x20)
   t82 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t83 = (v4138 ^ v4116)
   t84 = (v4145 * v4105)
   t85 = (v4101 ^ v4152)
   t86 = (v4163 ^ v4156)
   t87 = (v4174 ^ v4172)
   t88 = (v4176 * v4172)
   t89 = (v4187 >> 0x3c)
   t90 = (v4196 >> 0x20)
   t91 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t92 = (v4205 ^ v4183)
   t93 = (v4212 * v4172)
   t94 = (v4219 ^ v4152)
   t95 = (v4232 ^ v4230)
   t96 = (v4234 * v4230)
   t97 = (v4245 >> 0x3c)
   t98 = (v4254 >> 0x20)
   t99 = (v4256 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
  t100 = (v4270 ^ v4223)
  t101 = (v4272 | v4165)
  t102 = (v4263 ^ v4241)
  t103 = (v4286 * v4230)
  t104 = (v4293 ^ v4152)
  t105 = (v4304 ^ v4297)
  t106 = (v4333 - v4086)
  t107 = (v4306 | v4279)
  t108 = concat(0x0, ((v4372 == 1) ? 0x1 : 0x0))
  t109 = (v4378 ^ v4376)
  t110 = (v4380 * v4376)
  t111 = (v4391 >> 0x3c)
  t112 = (v4400 >> 0x20)
  t113 = (v4402 >> (zext<64>(extract<7:0>(v4393)) & 0x3f))
  t114 = (v4409 ^ v4387)
  t115 = (v4434 * v4376)
  t116 = (v4441 ^ v4152)
  t117 = (v4445 - v4086)
  t118 = (v4470 ^ v4468)
  t119 = (v4472 * v4468)
  t120 = (v4483 >> 0x3c)
  t121 = (v4492 >> 0x20)
  t122 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t123 = (v4508 + v4460)
  t124 = (v4501 ^ v4479)
  t125 = (v4518 * v4468)
  t126 = (v4531 ^ v4529)
  t127 = (v4533 * v4529)
  t128 = (v4544 >> 0x3c)
  t129 = (v4553 >> 0x20)
  t130 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
  t131 = (v4562 ^ v4540)
  t132 = (v4569 * v4529)
  t133 = (v4576 ^ v4525)
  t134 = (v4587 ^ v4580)
  t135 = (v4598 ^ v4596)
  t136 = (v4600 * v4596)
  t137 = (v4611 >> 0x3c)
  t138 = (v4620 >> 0x20)
  t139 = (v4622 >> (zext<64>(extract<7:0>(v4613)) & 0x3f))
  t140 = (v4629 ^ v4607)
  t141 = (v4636 * v4596)
  t142 = (v4643 ^ v4525)
  t143 = (v4656 ^ v4654)
  t144 = (v4658 * v4654)
  t145 = (v4669 >> 0x3c)
  t146 = (v4678 >> 0x20)
  t147 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
  t148 = (v4694 ^ v4647)
  t149 = (v4696 | v4589)
  t150 = (v4687 ^ v4665)
  t151 = (v4710 * v4654)
  t152 = (v4717 ^ v4525)
  t153 = (v4728 ^ v4721)
  t154 = (v4762 - v4754)
  t155 = (v4730 | v4703)
  t156 = concat(0x0, ((v4794 == 1) ? 0x1 : 0x0))
  t157 = (v4822 ^ v4820)
  t158 = (v4824 * v4820)
  t159 = (v4835 >> 0x3c)
  t160 = (v4844 >> 0x20)
  t161 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
  t162 = (v4853 ^ v4831)
  t163 = (v4860 * v4820)
  t164 = (v4867 ^ v4525)
  t165 = (v4871 - v4086)
  t166 = (v4910 + v4902)
  t167 = (v4754 + v4922)
  t168 = (v4951 + v4943)
  t169 = zext<?>(v4986)
  t170 = zext<?>(v4989)
  t171 = zext<?>(v5006)
  t172 = zext<?>(v5011)
  t173 = zext<?>(v5016)
  t174 = zext<?>(v5024)
  t175 = zext<?>(v5033)
  t176 = zext<?>(v5036)
  t177 = zext<?>(v5045)
  t178 = (v5053 >> 0x17)
  t179 = (v5062 >> 0x16)
  t180 = zext<?>(v5071)
  t181 = concat(0x0, ((v5088 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v5212)
  t184 = zext<?>(v5223)
  t185 = zext<?>(v5230)
  t186 = zext<?>(v5238)
  t187 = zext<?>(v5247)
  t188 = zext<?>(v5256)
  t189 = (v5248 << 0x17)
  t190 = (v5046 | v5264)
  t191 = (v5278 >> 0x2e)
  t192 = (v5287 >> 0x2d)
  t193 = zext<?>(v5296)
  t194 = concat(0x0, ((v5316 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v5320)
  t196 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v5345)
  t198 = zext<?>(v5360)
  t199 = concat(0x0, ((v5367 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v5371)
  t201 = concat(0x0, (((~(v5388) & ~(v5392)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v5396)
  t203 = zext<?>(v5404)
  t204 = zext<?>(v5412)
  t205 = zext<?>(v5421)
  t206 = (v5430 & v5271)
  t207 = zext<?>(v5439)
  t208 = (v5440 << 0x2e)
  t209 = (v5432 | v5448)
  t210 = (v5542 - v5455)
  t211 = (v5544 * v5535)
  t212 = (v5552 + v5455)
  t213 = (v5126 - v5586)
  t214 = (v5594 + v5602)
  t215 = concat(extract<63:8>(v5257), 0x1)
  t216 = concat(extract<63:8>(v5257), 0x39)
  t217 = (v5654 >> 0x1a)
  t218 = (v5656 - v5586)
  t219 = (v5667 - v5663)
  t220 = (v5675 + v5602)
  t221 = (v5604 - v5663)
  t222 = (v5663 + v5693)
  t223 = (v5760 & v4984)
  t224 = (v5762 * 0x2)
  t225 = (v5773 + v4984)
  t226 = (v5775 - v5771)
  t227 = (v5128 - v5793)
  t228 = (v5812 * v5795)
  t229 = (v5793 + v5814)
  t230 = (v5828 & v5826)
  t231 = (v5783 & v5826)
  t232 = (v5844 >> 0x26)
  t233 = (v4984 >> 0x25)
  t234 = zext<?>(v5860)
  t235 = zext<?>(v5876)
  t236 = (v5785 & v5826)
  t237 = zext<?>(v5900)
  t238 = zext<?>(v5909)
  t239 = (v5910 << 0x26)
  t240 = (v5885 - v5818)
  t241 = (v5925 + v5918)
  t242 = (v5795 - v5947)
  t243 = (v5971 - v5818)
  t244 = (v6089 - v5455)
  t245 = (v5805 * v6091)
  t246 = (v5455 + v6099)
  t247 = (v6081 & v6111)
  t248 = (v6111 - v6103)
  t249 = (v6091 - v6132)
  t250 = (v6113 - v6103)
  t251 = (v6249 - v6247)
  t252 = (v5693 - v6247)
  t253 = (v6293 * v3435)
  t254 = (v6299 + v6295)
  t255 = (v6321 + v6313)
  t256 = (v6343 + v6351)
  t257 = concat(extract<63:8>(v6387), 0x1)
  t258 = concat(extract<63:8>(v6387), 0x39)
  t259 = (v6489 * v5535)
  t260 = (v6503 + v6497)
  t261 = (v6532 + v3488)
  t262 = (v6567 + v6559)
  t263 = (v6581 + v6351)
  t264 = (v6641 + v6633)
  t265 = (v6643 + v4965)
  t266 = (v6885 * v6883)
  t267 = (v6891 >> 0x20)
  t268 = (v6900 >> 0x3c)
  t269 = (v6893 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
  t270 = (v6909 ^ v6887)
  t271 = (v6920 * v6883)
  t272 = (v6929 ^ v6867)
  t273 = (v6927 * v6933)
  t274 = (v6918 ^ v6867)
  t275 = (v6963 ^ v6959)
  t276 = (v6916 * v6933)
  t277 = (v6875 ^ v6867)
  t278 = (v6981 ^ v6977)
  t279 = (v6873 * v6933)
  t280 = (v6995 ^ v6871)
  t281 = (v6881 * v6933)
  t282 = -(v7006)
  t283 = (v7022 * v6933)
  t284 = -(v7024)
  t285 = (v7040 * v6933)
  t286 = -(v7042)
  t287 = (v6879 * v6933)
  t288 = -(v7058)
  t289 = (v6877 * v6933)
  t290 = (v7078 - v7074)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2247)
  t348 = extract<55:48>(v2247)
  t349 = extract<47:40>(v2247)
  t350 = extract<39:32>(v2247)
  t351 = extract<31:24>(v2247)
  t352 = extract<23:16>(v2247)
  t353 = extract<15:8>(v2247)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = (extract<31:0>(v3035) & 0xc6735b6)
  t376 = (v3002 - v2995)
  t377 = (extract<31:0>(v3065) | v3042)
  t378 = (v2995 - v2988)
  t379 = (extract<31:0>(v3026) + zext<?>(v3077))
  t380 = (v3083 - v3067)
  t381 = (v3092 + 0x6339adb)
  t382 = extract<63:56>(v3163)
  t383 = extract<55:48>(v3163)
  t384 = extract<47:40>(v3163)
  t385 = extract<39:32>(v3163)
  t386 = extract<31:24>(v3163)
  t387 = extract<23:16>(v3163)
  t388 = extract<15:8>(v3163)
  t389 = extract<63:56>(v3263)
  t390 = extract<55:48>(v3263)
  t391 = extract<47:40>(v3263)
  t392 = extract<39:32>(v3263)
  t393 = extract<31:24>(v3263)
  t394 = extract<23:16>(v3263)
  t395 = extract<15:8>(v3263)
  t396 = (v3406 - v3413)
  t397 = (extract<31:0>(v3425) & extract<31:0>(v3342))
  t398 = extract<63:56>(v3488)
  t399 = extract<55:48>(v3488)
  t400 = extract<47:40>(v3488)
  t401 = extract<39:32>(v3488)
  t402 = extract<31:24>(v3488)
  t403 = extract<23:16>(v3488)
  t404 = extract<15:8>(v3488)
  t405 = extract<63:56>(v3435)
  t406 = extract<55:48>(v3435)
  t407 = extract<47:40>(v3435)
  t408 = extract<39:32>(v3435)
  t409 = extract<31:24>(v3427)
  t410 = extract<23:16>(v3427)
  t411 = extract<15:8>(v3427)
  t412 = extract<63:56>(v3523)
  t413 = extract<55:48>(v3523)
  t414 = extract<47:40>(v3523)
  t415 = extract<39:32>(v3523)
  t416 = extract<31:24>(v3523)
  t417 = extract<23:16>(v3523)
  t418 = extract<15:8>(v3523)
  t419 = extract<63:56>(v4965)
  t420 = extract<55:48>(v4965)
  t421 = extract<47:40>(v4965)
  t422 = extract<39:32>(v4965)
  t423 = extract<31:24>(v4965)
  t424 = extract<23:16>(v4965)
  t425 = extract<15:8>(v4965)
  t426 = extract<31:0>(v4984)
  t427 = (v4986 & 0x32f3e7)
  t428 = extract<31:0>((v4990 * 0x2))
  t429 = extract<31:0>((v2807 + v5009))
  t430 = (v5011 & 0x7fffff)
  t431 = -(v5006)
  t432 = extract<31:0>((v2807 + v5025))
  t433 = (v5033 + 0x72f3e7)
  t434 = (v5036 & 0x7fffff)
  t435 = (extract<31:0>(v5064) & 0x16d8bf)
  t436 = (v5016 - 0x72f3e7)
  t437 = (v5045 - v5016)
  t438 = extract<63:56>(v5130)
  t439 = extract<55:48>(v5130)
  t440 = extract<47:40>(v5130)
  t441 = extract<39:32>(v5130)
  t442 = extract<31:24>(v5130)
  t443 = extract<23:16>(v5130)
  t444 = extract<15:8>(v5130)
  t445 = extract<63:56>(v5143)
  t446 = extract<55:48>(v5143)
  t447 = extract<47:40>(v5143)
  t448 = extract<39:32>(v5143)
  t449 = extract<31:24>(v5143)
  t450 = extract<23:16>(v5143)
  t451 = extract<15:8>(v5143)
  t452 = extract<63:56>(v5156)
  t453 = extract<55:48>(v5156)
  t454 = extract<47:40>(v5156)
  t455 = extract<39:32>(v5156)
  t456 = extract<31:24>(v5156)
  t457 = extract<23:16>(v5156)
  t458 = extract<15:8>(v5156)
  t459 = extract<63:56>(v5169)
  t460 = extract<55:48>(v5169)
  t461 = extract<47:40>(v5169)
  t462 = extract<39:32>(v5169)
  t463 = extract<31:24>(v5169)
  t464 = extract<23:16>(v5169)
  t465 = extract<15:8>(v5169)
  t466 = extract<63:56>(v5199)
  t467 = extract<55:48>(v5199)
  t468 = extract<47:40>(v5199)
  t469 = extract<39:32>(v5199)
  t470 = extract<31:24>(v5199)
  t471 = extract<23:16>(v5199)
  t472 = extract<15:8>(v5199)
  t473 = (extract<31:0>(v5055) + extract<31:0>(v5094))
  t474 = extract<31:0>((v5213 + v5221))
  t475 = (v5223 & 0x7fffff)
  t476 = (v5223 - v5071)
  t477 = (v5238 - extract<31:0>(v5111))
  t478 = (0x7fffff & v5247)
  t479 = (extract<31:0>(v5289) & 0x1caa6)
  t480 = (v5212 & 0x7fffff)
  t481 = (extract<31:0>(v5318) & extract<31:0>(v5094))
  t482 = (v5230 - 0xb6c5f)
  t483 = (extract<31:0>(v5343) | v5320)
  t484 = (v5071 + extract<31:0>(v5111))
  t485 = (extract<31:0>(v5369) & extract<31:0>(v5111))
  t486 = (v5256 - v5230)
  t487 = (extract<31:0>(v5394) | v5371)
  t488 = (v5396 | v5296)
  t489 = (v5345 + extract<31:0>(v5280))
  t490 = (v5412 - v5404)
  t491 = (v5421 + 0xe553)
  t492 = extract<63:56>(v5482)
  t493 = extract<55:48>(v5482)
  t494 = extract<47:40>(v5482)
  t495 = extract<39:32>(v5482)
  t496 = extract<31:24>(v5482)
  t497 = extract<23:16>(v5482)
  t498 = extract<15:8>(v5482)
  t499 = extract<63:56>(v5556)
  t500 = extract<55:48>(v5556)
  t501 = extract<47:40>(v5556)
  t502 = extract<39:32>(v5556)
  t503 = extract<31:24>(v5556)
  t504 = extract<23:16>(v5556)
  t505 = extract<15:8>(v5556)
  t506 = extract<63:56>(v5741)
  t507 = extract<55:48>(v5741)
  t508 = extract<47:40>(v5741)
  t509 = extract<39:32>(v5741)
  t510 = extract<31:24>(v5741)
  t511 = extract<23:16>(v5741)
  t512 = extract<15:8>(v5741)
  t513 = (extract<31:0>(v5853) & 0x164e483)
  t514 = (v5837 - v5830)
  t515 = (extract<31:0>(v5846) + zext<?>(v5870))
  t516 = (v5837 - v5885)
  t517 = (v5876 - (v5860 + zext<?>(v5894)))
  t518 = (v5900 + 0xb27241)
  t519 = extract<63:56>(v6049)
  t520 = extract<55:48>(v6049)
  t521 = extract<47:40>(v6049)
  t522 = extract<39:32>(v6049)
  t523 = extract<31:24>(v6049)
  t524 = extract<23:16>(v6049)
  t525 = extract<15:8>(v6049)
  t526 = extract<63:56>(v6226)
  t527 = extract<55:48>(v6226)
  t528 = extract<47:40>(v6226)
  t529 = extract<39:32>(v6226)
  t530 = extract<31:24>(v6226)
  t531 = extract<23:16>(v6226)
  t532 = extract<15:8>(v6226)
  t533 = extract<63:56>(v6387)
  t534 = extract<55:48>(v6387)
  t535 = extract<47:40>(v6387)
  t536 = extract<39:32>(v6387)
  t537 = extract<31:24>(v6387)
  t538 = extract<23:16>(v6387)
  t539 = extract<15:8>(v6387)
  t540 = extract<63:56>(v6449)
  t541 = extract<55:48>(v6449)
  t542 = extract<47:40>(v6449)
  t543 = extract<39:32>(v6449)
  t544 = extract<31:24>(v6449)
  t545 = extract<23:16>(v6449)
  t546 = extract<15:8>(v6449)
  t547 = extract<63:56>(v6511)
  t548 = extract<55:48>(v6511)
  t549 = extract<47:40>(v6511)
  t550 = extract<39:32>(v6511)
  t551 = extract<31:24>(v6511)
  t552 = extract<23:16>(v6511)
  t553 = extract<15:8>(v6511)
  t554 = extract<63:56>(v6540)
  t555 = extract<55:48>(v6540)
  t556 = extract<47:40>(v6540)
  t557 = extract<39:32>(v6540)
  t558 = extract<31:24>(v6540)
  t559 = extract<23:16>(v6540)
  t560 = extract<15:8>(v6540)
  t561 = extract<63:56>(v6707)
  t562 = extract<55:48>(v6707)
  t563 = extract<47:40>(v6707)
  t564 = extract<39:32>(v6707)
  t565 = extract<31:24>(v6707)
  t566 = extract<23:16>(v6707)
  t567 = extract<15:8>(v6707)
  t568 = extract<63:56>(v6711)
  t569 = extract<55:48>(v6711)
  t570 = extract<47:40>(v6711)
  t571 = extract<39:32>(v6711)
  t572 = extract<31:24>(v6711)
  t573 = extract<23:16>(v6711)
  t574 = extract<15:8>(v6711)
  t575 = extract<63:56>(v6731)
  t576 = extract<55:48>(v6731)
  t577 = extract<47:40>(v6731)
  t578 = extract<39:32>(v6731)
  t579 = extract<31:24>(v6731)
  t580 = extract<23:16>(v6731)
  t581 = extract<15:8>(v6731)
  t582 = extract<63:56>(v6727)
  t583 = extract<55:48>(v6727)
  t584 = extract<47:40>(v6727)
  t585 = extract<39:32>(v6727)
  t586 = extract<31:24>(v6727)
  t587 = extract<23:16>(v6727)
  t588 = extract<15:8>(v6727)
  t589 = extract<63:56>(v6685)
  t590 = extract<55:48>(v6685)
  t591 = extract<47:40>(v6685)
  t592 = extract<39:32>(v6685)
  t593 = extract<31:24>(v6685)
  t594 = extract<23:16>(v6685)
  t595 = extract<15:8>(v6685)
  t596 = extract<63:56>(v6741)
  t597 = extract<55:48>(v6741)
  t598 = extract<47:40>(v6741)
  t599 = extract<39:32>(v6741)
  t600 = extract<31:24>(v6741)
  t601 = extract<23:16>(v6741)
  t602 = extract<15:8>(v6741)
  t603 = extract<63:56>(v6719)
  t604 = extract<55:48>(v6719)
  t605 = extract<47:40>(v6719)
  t606 = extract<39:32>(v6719)
  t607 = extract<31:24>(v6719)
  t608 = extract<23:16>(v6719)
  t609 = extract<15:8>(v6719)
  t610 = extract<63:56>(v6869)
  t611 = extract<55:48>(v6869)
  t612 = extract<47:40>(v6869)
  t613 = extract<39:32>(v6869)
  t614 = extract<31:24>(v6869)
  t615 = extract<23:16>(v6869)
  t616 = extract<15:8>(v6869)
  t617 = extract<7:0>(v7080)
  t618 = (0x2 * extract<7:0>(v7080))
  t619 = (0x3 * extract<7:0>(v7080))
  t620 = (0x4 * extract<7:0>(v7080))
  t621 = (0x5 * extract<7:0>(v7080))
  t622 = (0x6 * extract<7:0>(v7080))
  t623 = (0x7 * extract<7:0>(v7080))
  t624 = (0x8 * extract<7:0>(v7080))
  t625 = (0x9 * extract<7:0>(v7080))
  t626 = (0xa * extract<7:0>(v7080))
  t627 = (0xb * extract<7:0>(v7080))
  t628 = (0xc * extract<7:0>(v7080))
  t629 = (0xd * extract<7:0>(v7080))
  t630 = (0xe * extract<7:0>(v7080))
  t631 = (0xf * extract<7:0>(v7080))
  t632 = (0x10 * extract<7:0>(v7080))
  t633 = (0x11 * extract<7:0>(v7080))
  t634 = (0x12 * extract<7:0>(v7080))
  t635 = (0x13 * extract<7:0>(v7080))
  t636 = (0x14 * extract<7:0>(v7080))
  t637 = (0x15 * extract<7:0>(v7080))
  t638 = (0x16 * extract<7:0>(v7080))
  t639 = (0x17 * extract<7:0>(v7080))
  t640 = (0x18 * extract<7:0>(v7080))
  t641 = (0x19 * extract<7:0>(v7080))
  t642 = (0x1a * extract<7:0>(v7080))
  t643 = (0x1b * extract<7:0>(v7080))
  t644 = (0x1c * extract<7:0>(v7080))
  t645 = (0x1d * extract<7:0>(v7080))
  t646 = (0x1e * extract<7:0>(v7080))
  t647 = (0x1f * extract<7:0>(v7080))
  t648 = (0x20 * extract<7:0>(v7080))
  t649 = (0x21 * extract<7:0>(v7080))
  t650 = (0x22 * extract<7:0>(v7080))
  t651 = (0x23 * extract<7:0>(v7080))
  t652 = (0x24 * extract<7:0>(v7080))
  t653 = (0x25 * extract<7:0>(v7080))
  t654 = (0x26 * extract<7:0>(v7080))
  t655 = (0x27 * extract<7:0>(v7080))
  t656 = (0x28 * extract<7:0>(v7080))
  t657 = (0x29 * extract<7:0>(v7080))
  t658 = (0x2a * extract<7:0>(v7080))
  t659 = (0x2b * extract<7:0>(v7080))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801784b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cce914: mov rbp, rsp
    rbp = v2783;

    // 0x180cce91e: mov rax, r12
    rax = v2673;

    // 0x180cce921: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x180cce926: mov r10, rax
    r10 = v2805;

    // 0x180cce929: mov r14, qword ptr [rax + 0x1a0]
    r14 = v2744;

    // 0x180cce953: mov r8, rcx
    r8 = v2844;

    // 0x180cce95a: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x180cce98f: mov rdi, rax
    rdi = v2901;

    // 0x180cce9a1: mov rcx, r12
    rcx = v2807;

    // 0x180cce9a4: and rcx, rdx
    rcx = t1;

    // 0x180cce9ba: lea rcx, [rsi + rcx*2]
    rcx = t2;

    // 0x180cce9be: add rdx, r12
    rdx = t3;

    // 0x180cce9c1: mov rax, rdx
    rax = v2966;

    // 0x180cce9c4: sub rdx, rcx
    rdx = t4;

    // 0x180cce9d1: mov rsi, r12
    rsi = v2807;

    // 0x180cce9d4: and rsi, rcx
    rsi = t5;

    // 0x180cce9d7: and rax, rcx
    rax = t6;

    // 0x180cce9da: and rdx, rcx
    rdx = t7;

    // 0x180cce9e8: mov r8, r12
    r8 = v2807;

    // 0x180cce9eb: shr r8, 0x23
    r8 = t8;

    // 0x180cce9ef: mov rcx, r12
    rcx = v2807;

    // 0x180cce9f2: shr rcx, 0x22
    rcx = t9;

    // 0x180cce9f6: and ecx, 0xc6735b6
    rcx = t10;

    // 0x180ccea01: seta dil
    rdi = t11;

    // 0x180ccea05: or edi, ecx
    rdi = t12;

    // 0x180ccea0a: adc r8d, 0
    r8 = t13;

    // 0x180ccea0e: sub r8d, edi
    r8 = t14;

    // 0x180ccea11: mov rax, qword ptr [r10 + 0xb8]
    rax = v2054;

    // 0x180ccea18: add r8d, 0x6339adb
    r8 = t15;

    // 0x180ccea1f: shl r8, 0x23
    r8 = t16;

    // 0x180ccea23: mov r9, r8
    r9 = v3112;

    // 0x180ccea30: mov rdi, rax
    rdi = v3101;

    // 0x180ccea33: mov r8, rax
    r8 = v3101;

    // 0x180ccea36: xor rdi, rsi
    rdi = t17;

    // 0x180ccea39: imul rdi, rsi
    rdi = t18;

    // 0x180ccea3d: mov rcx, rdi
    rcx = v3134;

    // 0x180ccea40: shr rcx, 0x3c
    rcx = t19;

    // 0x180ccea44: mov rax, rdi
    rax = v3134;

    // 0x180ccea47: shr rax, 0x20
    rax = t20;

    // 0x180ccea4b: shr rax, cl
    rax = t21;

    // 0x180ccea4e: or r9, rdx
    r9 = t22;

    // 0x180ccea55: xor rax, rdi
    rax = t23;

    // 0x180ccea58: imul rax, rsi
    rax = t24;

    // 0x180ccea66: mov rsi, r8
    rsi = v3125;

    // 0x180ccea69: xor rsi, rdx
    rsi = t25;

    // 0x180ccea6c: imul rsi, rdx
    rsi = t26;

    // 0x180ccea70: mov rcx, rsi
    rcx = v3203;

    // 0x180ccea73: shr rcx, 0x3c
    rcx = t27;

    // 0x180ccea77: mov rdi, rsi
    rdi = v3203;

    // 0x180ccea7a: shr rdi, 0x20
    rdi = t28;

    // 0x180ccea7e: shr rdi, cl
    rdi = t29;

    // 0x180ccea81: xor rdi, rsi
    rdi = t30;

    // 0x180ccea84: imul rdi, rdx
    rdi = t31;

    // 0x180ccea88: xor rdi, rax
    rdi = t32;

    // 0x180ccea95: xor rsi, rdi
    rsi = t33;

    // 0x180cceaa2: mov rdi, r8
    rdi = v3125;

    // 0x180cceaa5: mov r9, r8
    r9 = v3125;

    // 0x180cceaa8: xor rdi, rdx
    rdi = t34;

    // 0x180cceaab: imul rdi, rdx
    rdi = t35;

    // 0x180cceaaf: mov rcx, rdi
    rcx = v3272;

    // 0x180cceab2: shr rcx, 0x3c
    rcx = t36;

    // 0x180cceab6: mov r8, rdi
    r8 = v3272;

    // 0x180cceab9: shr r8, 0x20
    r8 = t37;

    // 0x180cceabd: shr r8, cl
    r8 = t38;

    // 0x180cceac0: xor r8, rdi
    r8 = t39;

    // 0x180cceac3: imul r8, rdx
    r8 = t40;

    // 0x180cceac7: xor r8, rax
    r8 = t41;

    // 0x180ccead4: xor rcx, r8
    rcx = t42;

    // 0x180ccead9: or rcx, rsi
    rcx = t43;

    // 0x180cceadc: sete dl
    rdx = t44;

    // 0x180cceae9: mov rdi, r9
    rdi = v3263;

    // 0x180cceaf0: xor rdi, rsi
    rdi = t45;

    // 0x180cceaf3: imul rdi, rsi
    rdi = t46;

    // 0x180cceaf7: mov rcx, rdi
    rcx = v3366;

    // 0x180cceafa: shr rcx, 0x3c
    rcx = t47;

    // 0x180cceafe: mov r8, rdi
    r8 = v3366;

    // 0x180cceb01: shr r8, 0x20
    r8 = t48;

    // 0x180cceb05: shr r8, cl
    r8 = t49;

    // 0x180cceb08: xor r8, rdi
    r8 = t50;

    // 0x180cceb0b: imul r8, rsi
    r8 = t51;

    // 0x180cceb0f: xor r8, rax
    r8 = t52;

    // 0x180cceb24: sete cl
    rcx = t53;

    // 0x180cceb27: and ecx, edx
    rcx = t54;

    // 0x180cceb29: mov r8, rcx
    r8 = v3428;

    // 0x180cceb36: mov rsi, r9
    rsi = v3263;

    // 0x180cceb39: xor rsi, rdx
    rsi = t55;

    // 0x180cceb3c: imul rsi, rdx
    rsi = t56;

    // 0x180cceb40: mov rcx, rsi
    rcx = v3448;

    // 0x180cceb43: shr rcx, 0x3c
    rcx = t57;

    // 0x180cceb47: mov rdi, rsi
    rdi = v3448;

    // 0x180cceb4a: shr rdi, 0x20
    rdi = t58;

    // 0x180cceb4e: shr rdi, cl
    rdi = t59;

    // 0x180cceb51: xor rdi, rsi
    rdi = t60;

    // 0x180cceb54: imul rdi, rdx
    rdi = t61;

    // 0x180cceb58: xor rdi, rax
    rdi = t62;

    // 0x180cceb70: imul rax, r8
    rax = t63;

    // 0x180cceb74: add rax, qword ptr [r10 + 0x50]
    rax = t64;

    // 0x180cceb89: add rax, rdi
    rax = t65;

    // 0x180cceb8c: imul rax, r8
    rax = t66;

    // 0x180cceba2: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2411;

    // 0x180cceba9: mov r15, r10
    r15 = v2809;

    // 0x180ccebb6: mov r8, rcx
    r8 = v3575;

    // 0x180ccebb9: mov r10, rcx
    r10 = v3575;

    // 0x180ccebbc: xor r8, rdi
    r8 = v3579;

    // 0x180ccebc3: mov rcx, r8
    rcx = v3592;

    // 0x180ccebca: mov rsi, r8
    rsi = v3592;

    // 0x180ccebe5: mov r9, r10
    r9 = v3583;

    // 0x180ccebe8: xor r9, r8
    r9 = v3632;

    // 0x180ccebef: mov rcx, r9
    rcx = v3643;

    // 0x180ccebf6: mov rdi, r9
    rdi = v3643;

    // 0x180ccebfd: shr rdi, cl
    rdi = v3658;

    // 0x180ccec21: mov r9, r10
    r9 = v3583;

    // 0x180ccec24: mov r13, r10
    r13 = v3583;

    // 0x180ccec27: xor r9, rsi
    r9 = v3699;

    // 0x180ccec2e: mov rcx, r9
    rcx = v3712;

    // 0x180ccec35: mov r10, r9
    r10 = v3712;

    // 0x180ccec6d: sub rsi, rax
    rsi = t67;

    // 0x180ccec77: sete bl
    rbx = t68;

    // 0x180ccec84: mov r9, r13
    r9 = v3703;

    // 0x180ccec8e: xor r9, r8
    r9 = v3811;

    // 0x180ccec95: mov rcx, r9
    rcx = v3833;

    // 0x180ccec9c: mov r10, r9
    r10 = v3833;

    // 0x180cceca3: shr r10, cl
    r10 = v3848;

    // 0x180cceccf: mov r10, r8
    r10 = v3903;

    // 0x180ccece0: mov r8, r13
    r8 = v3703;

    // 0x180ccece3: xor r8, rdx
    r8 = v3923;

    // 0x180ccecea: mov rcx, r8
    rcx = v3934;

    // 0x180ccecf1: mov r9, r8
    r9 = v3934;

    // 0x180cced05: add rsi, rax
    rsi = v3552;

    // 0x180cced08: sub r9, rsi
    r9 = t69;

    // 0x180cced15: add rax, r9
    rax = t70;

    // 0x180cced3d: mov r13, r14
    r13 = v2811;

    // 0x180cced4e: mov r8, r12
    r8 = v2807;

    // 0x180cced51: xor r8, rdx
    r8 = t71;

    // 0x180cced54: imul r8, rdx
    r8 = t72;

    // 0x180cced58: mov rcx, r8
    rcx = v4057;

    // 0x180cced5b: shr rcx, 0x3c
    rcx = t73;

    // 0x180cced5f: mov rdi, r8
    rdi = v4057;

    // 0x180cced62: shr rdi, 0x20
    rdi = t74;

    // 0x180cced66: shr rdi, cl
    rdi = t75;

    // 0x180cced69: add rax, rsi
    rax = v3981;

    // 0x180cced6c: xor rdi, r8
    rdi = t76;

    // 0x180cced6f: imul rdi, rdx
    rdi = t77;

    // 0x180cced7d: mov r8, r12
    r8 = v2807;

    // 0x180cced80: xor r8, rdx
    r8 = t78;

    // 0x180cced83: imul r8, rdx
    r8 = t79;

    // 0x180cced87: mov rcx, r8
    rcx = v4116;

    // 0x180cced8a: shr rcx, 0x3c
    rcx = t80;

    // 0x180cced8e: mov rsi, r8
    rsi = v4116;

    // 0x180cced91: shr rsi, 0x20
    rsi = t81;

    // 0x180cced95: shr rsi, cl
    rsi = t82;

    // 0x180cced98: xor rsi, r8
    rsi = t83;

    // 0x180cced9b: imul rsi, rdx
    rsi = t84;

    // 0x180cced9f: xor rdi, rsi
    rdi = t85;

    // 0x180ccedac: xor rdx, rdi
    rdx = t86;

    // 0x180ccedb9: mov r9, r12
    r9 = v2807;

    // 0x180ccedbc: xor r9, r8
    r9 = t87;

    // 0x180ccedbf: imul r9, r8
    r9 = t88;

    // 0x180ccedc3: mov rcx, r9
    rcx = v4183;

    // 0x180ccedc6: shr rcx, 0x3c
    rcx = t89;

    // 0x180ccedca: mov rdi, r9
    rdi = v4183;

    // 0x180ccedcd: shr rdi, 0x20
    rdi = t90;

    // 0x180ccedd1: shr rdi, cl
    rdi = t91;

    // 0x180ccedd4: xor rdi, r9
    rdi = t92;

    // 0x180ccedd7: imul rdi, r8
    rdi = t93;

    // 0x180cceddb: xor rdi, rsi
    rdi = t94;

    // 0x180ccede8: mov r9, r12
    r9 = v2807;

    // 0x180ccedeb: xor r9, r8
    r9 = t95;

    // 0x180ccedee: imul r9, r8
    r9 = t96;

    // 0x180ccedf2: mov rcx, r9
    rcx = v4241;

    // 0x180ccedf5: shr rcx, 0x3c
    rcx = t97;

    // 0x180ccedf9: mov r10, r9
    r10 = v4241;

    // 0x180ccedfc: shr r10, 0x20
    r10 = t98;

    // 0x180ccee00: shr r10, cl
    r10 = t99;

    // 0x180ccee0d: xor rcx, rdi
    rcx = t100;

    // 0x180ccee10: or rcx, rdx
    rcx = t101;

    // 0x180ccee13: xor r10, r9
    r10 = t102;

    // 0x180ccee16: imul r10, r8
    r10 = t103;

    // 0x180ccee1a: xor r10, rsi
    r10 = t104;

    // 0x180ccee27: xor rdi, r10
    rdi = t105;

    // 0x180ccee3e: sub rdx, rax
    rdx = t106;

    // 0x180ccee4f: or rdi, rcx
    rdi = t107;

    // 0x180ccee52: sete bl
    rbx = t108;

    // 0x180ccee5f: mov r9, r12
    r9 = v2807;

    // 0x180ccee62: xor r9, rdi
    r9 = t109;

    // 0x180ccee65: imul r9, rdi
    r9 = t110;

    // 0x180ccee69: mov rcx, r9
    rcx = v4387;

    // 0x180ccee6c: shr rcx, 0x3c
    rcx = t111;

    // 0x180ccee70: mov r8, r9
    r8 = v4387;

    // 0x180ccee73: shr r8, 0x20
    r8 = t112;

    // 0x180ccee77: shr r8, cl
    r8 = t113;

    // 0x180ccee81: xor r8, r9
    r8 = t114;

    // 0x180ccee84: imul r8, rdi
    r8 = t115;

    // 0x180ccee88: xor r8, rsi
    r8 = t116;

    // 0x180ccee8b: sub r8, rax
    r8 = t117;

    // 0x180ccee8e: sub r8, rdx
    r8 = v4452;

    // 0x180ccee9b: mov r10, r12
    r10 = v2807;

    // 0x180ccee9e: xor r10, r9
    r10 = t118;

    // 0x180cceea1: imul r10, r9
    r10 = t119;

    // 0x180cceea5: mov rcx, r10
    rcx = v4479;

    // 0x180cceea8: shr rcx, 0x3c
    rcx = t120;

    // 0x180cceeac: mov rdi, r10
    rdi = v4479;

    // 0x180cceeaf: shr rdi, 0x20
    rdi = t121;

    // 0x180cceeb3: shr rdi, cl
    rdi = t122;

    // 0x180cceec0: add rsi, r8
    rsi = t123;

    // 0x180cceec3: xor rdi, r10
    rdi = t124;

    // 0x180cceec6: imul rdi, r9
    rdi = t125;

    // 0x180cceed4: mov r9, r12
    r9 = v2807;

    // 0x180cceed7: xor r9, r8
    r9 = t126;

    // 0x180cceeda: imul r9, r8
    r9 = t127;

    // 0x180cceede: mov rcx, r9
    rcx = v4540;

    // 0x180cceee1: shr rcx, 0x3c
    rcx = t128;

    // 0x180cceee5: mov r10, r9
    r10 = v4540;

    // 0x180cceee8: shr r10, 0x20
    r10 = t129;

    // 0x180cceeec: shr r10, cl
    r10 = t130;

    // 0x180cceeef: xor r10, r9
    r10 = t131;

    // 0x180cceef2: imul r10, r8
    r10 = t132;

    // 0x180cceef6: xor r10, rdi
    r10 = t133;

    // 0x180ccef03: xor r8, r10
    r8 = t134;

    // 0x180ccef10: mov rbx, r12
    rbx = v2807;

    // 0x180ccef13: xor rbx, r10
    rbx = t135;

    // 0x180ccef16: imul rbx, r10
    rbx = t136;

    // 0x180ccef1a: mov rcx, rbx
    rcx = v4607;

    // 0x180ccef1d: shr rcx, 0x3c
    rcx = t137;

    // 0x180ccef21: mov r9, rbx
    r9 = v4607;

    // 0x180ccef24: shr r9, 0x20
    r9 = t138;

    // 0x180ccef28: shr r9, cl
    r9 = t139;

    // 0x180ccef2b: xor r9, rbx
    r9 = t140;

    // 0x180ccef2e: imul r9, r10
    r9 = t141;

    // 0x180ccef32: xor r9, rdi
    r9 = t142;

    // 0x180ccef3f: mov rbx, r12
    rbx = v2807;

    // 0x180ccef42: xor rbx, r10
    rbx = t143;

    // 0x180ccef45: imul rbx, r10
    rbx = t144;

    // 0x180ccef49: mov rcx, rbx
    rcx = v4665;

    // 0x180ccef4c: shr rcx, 0x3c
    rcx = t145;

    // 0x180ccef50: mov r14, rbx
    r14 = v4665;

    // 0x180ccef53: shr r14, 0x20
    r14 = t146;

    // 0x180ccef57: shr r14, cl
    r14 = t147;

    // 0x180ccef64: xor rcx, r9
    rcx = t148;

    // 0x180ccef67: or rcx, r8
    rcx = t149;

    // 0x180ccef6a: xor r14, rbx
    r14 = t150;

    // 0x180ccef6d: imul r14, r10
    r14 = t151;

    // 0x180ccef71: xor r14, rdi
    r14 = t152;

    // 0x180ccef7e: xor r10, r14
    r10 = t153;

    // 0x180ccef85: mov r14, qword ptr [rbp - 0x10]
    r14 = v2844;

    // 0x180ccef93: add r8, rax
    r8 = v4086;

    // 0x180ccefa0: sub r9, r8
    r9 = t154;

    // 0x180ccefaf: or r10, rcx
    r10 = t155;

    // 0x180ccefb7: sete cl
    rcx = t156;

    // 0x180ccefbd: mov r11, rcx
    r11 = v4800;

    // 0x180ccefce: mov rbx, r12
    rbx = v2807;

    // 0x180ccefd1: xor rbx, r10
    rbx = t157;

    // 0x180ccefd4: imul rbx, r10
    rbx = t158;

    // 0x180ccefd8: mov rcx, rbx
    rcx = v4831;

    // 0x180ccefdb: shr rcx, 0x3c
    rcx = t159;

    // 0x180ccefdf: mov r14, rbx
    r14 = v4831;

    // 0x180ccefe2: shr r14, 0x20
    r14 = t160;

    // 0x180ccefe6: shr r14, cl
    r14 = t161;

    // 0x180ccefe9: xor r14, rbx
    r14 = t162;

    // 0x180ccefec: imul r14, r10
    r14 = t163;

    // 0x180cceff0: xor r14, rdi
    r14 = t164;

    // 0x180cceff3: sub r14, rax
    r14 = t165;

    // 0x180cceff6: sub r14, rdx
    r14 = v4878;

    // 0x180cceff9: sub r14, rsi
    r14 = v4886;

    // 0x180cceffc: sub r14, r9
    r14 = v4894;

    // 0x180ccf009: add rax, r14
    rax = t166;

    // 0x180ccf00c: mov r10, r15
    r10 = v3577;

    // 0x180ccf00f: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x180ccf019: add r8, rcx
    r8 = t167;

    // 0x180ccf01c: add r8, r9
    r8 = v4935;

    // 0x180ccf029: add rcx, r8
    rcx = t168;

    // 0x180ccf030: add rcx, rax
    rcx = v4953;

    // 0x180ccf037: mov r15, r12
    r15 = v2807;

    // 0x180ccf03a: mov eax, r15d
    rax = t169;

    // 0x180ccf03d: and eax, 0x32f3e7
    rax = t170;

    // 0x180ccf042: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2931;

    // 0x180ccf049: lea eax, [rcx + rax*2]
    rax = t171;

    // 0x180ccf051: lea ebx, [r12 + rcx]
    rbx = t172;

    // 0x180ccf05a: and ebx, edi
    rbx = t173;

    // 0x180ccf05c: neg eax
    rax = t174;

    // 0x180ccf05e: lea edx, [r12 + rax]
    rdx = t175;

    // 0x180ccf062: add edx, 0x72f3e7
    rdx = t176;

    // 0x180ccf068: and edx, edi
    rdx = t177;

    // 0x180ccf06a: mov r9, r12
    r9 = v2807;

    // 0x180ccf06d: shr r9, 0x17
    r9 = t178;

    // 0x180ccf071: mov r13, r12
    r13 = v2807;

    // 0x180ccf074: shr r13, 0x16
    r13 = t179;

    // 0x180ccf078: and r13d, 0x16d8bf
    r13 = t180;

    // 0x180ccf083: setb sil
    rsi = t181;

    // 0x180ccf08b: seta cl
    rcx = t182;

    // 0x180ccf08e: mov rax, r10
    rax = v4920;

    // 0x180ccf095: mov r8, qword ptr [r10 + 0x38]
    r8 = v2050;

    // 0x180ccf099: mov r12, qword ptr [r10 + 0x78]
    r12 = v2048;

    // 0x180ccf09d: mov r10, qword ptr [r10 + 0x80]
    r10 = v2049;

    // 0x180ccf0a8: mov r10, qword ptr [rax + 0xa0]
    r10 = v2055;

    // 0x180ccf0b3: mov rbx, qword ptr [rax + 0xc8]
    rbx = v2051;

    // 0x180ccf0c1: mov r10, qword ptr [rax + 0xf0]
    r10 = v2247;

    // 0x180ccf0cc: mov rbx, qword ptr [rax + 0x198]
    rbx = v2729;

    // 0x180ccf0e1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3009;

    // 0x180ccf0e8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3163;

    // 0x180ccf0f0: add r9d, esi
    r9 = t183;

    // 0x180ccf0f8: lea ebx, [r9 + rax]
    rbx = t184;

    // 0x180ccf102: mov r11d, ebx
    r11 = t184;

    // 0x180ccf105: and r11d, edi
    r11 = t185;

    // 0x180ccf108: sub ebx, r13d
    rbx = t186;

    // 0x180ccf10b: sub ebx, ecx
    rbx = t187;

    // 0x180ccf10d: and edi, ebx
    rdi = t188;

    // 0x180ccf10f: shl rbx, 0x17
    rbx = t189;

    // 0x180ccf113: or rdx, rbx
    rdx = t190;

    // 0x180ccf116: mov rbx, r15
    rbx = v4984;

    // 0x180ccf119: shr rbx, 0x2e
    rbx = t191;

    // 0x180ccf11d: mov r14, r15
    r14 = v4984;

    // 0x180ccf120: shr r14, 0x2d
    r14 = t192;

    // 0x180ccf124: and r14d, 0x1caa6
    r14 = t193;

    // 0x180ccf134: sete al
    rax = t194;

    // 0x180ccf137: and eax, esi
    rax = t195;

    // 0x180ccf13f: setb r9b
    r9 = t196;

    // 0x180ccf143: or r9d, eax
    r9 = t197;

    // 0x180ccf148: add r13d, ecx
    r13 = t198;

    // 0x180ccf14b: sete al
    rax = t199;

    // 0x180ccf14e: and eax, ecx
    rax = t200;

    // 0x180ccf155: seta cl
    rcx = t201;

    // 0x180ccf158: or ecx, eax
    rcx = t202;

    // 0x180ccf15a: or ecx, r14d
    rcx = t203;

    // 0x180ccf15d: add r9d, ebx
    r9 = t204;

    // 0x180ccf160: sub r9d, ecx
    r9 = t205;

    // 0x180ccf16d: and rbx, rdx
    rbx = t206;

    // 0x180ccf170: add r9d, 0xe553
    r9 = t207;

    // 0x180ccf177: shl r9, 0x2e
    r9 = t208;

    // 0x180ccf17b: or rbx, r9
    rbx = t209;

    // 0x180ccf17e: mov rax, qword ptr [rbp - 0x18]
    rax = v3903;

    // 0x180ccf182: or rax, qword ptr [rbp - 0xa0]
    rax = v3770;

    // 0x180ccf18d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4965;

    // 0x180ccf191: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4920;

    // 0x180ccf198: mov r13, qword ptr [rbp - 0x40]
    r13 = v4772;

    // 0x180ccf19c: mov r11, r13
    r11 = v5497;

    // 0x180ccf19f: or r11, qword ptr [rbp - 0x58]
    r11 = v4343;

    // 0x180ccf1a3: mov r14, qword ptr [rbp - 0x60]
    r14 = v3435;

    // 0x180ccf1a7: or r11, r14
    r11 = v5508;

    // 0x180ccf1aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4416;

    // 0x180ccf1ae: or r11, rcx
    r11 = v5510;

    // 0x180ccf1b1: or r11, rax
    r11 = v5519;

    // 0x180ccf1b4: mov r9, qword ptr [rbp - 0x38]
    r9 = v4800;

    // 0x180ccf1b8: or r11, r9
    r11 = v5526;

    // 0x180ccf1bb: mov rax, r15
    rax = v4984;

    // 0x180ccf1be: sub rax, rbx
    rax = t210;

    // 0x180ccf1c1: imul rax, r11
    rax = t211;

    // 0x180ccf1c5: add rax, rbx
    rax = t212;

    // 0x180ccf1d6: mov rax, qword ptr [rbp - 0x20]
    rax = v2811;

    // 0x180ccf1e4: sub r8, rsi
    r8 = t213;

    // 0x180ccf1f1: add r8, r10
    r8 = t214;

    // 0x180ccf1f4: mov dil, byte ptr [rbp - 1]
    rdi = t215;

    // 0x180ccf1f8: or dil, byte ptr [rbp - 0x28]
    rdi = t216;

    // 0x180ccf203: or rdi, rcx
    rdi = v5623;

    // 0x180ccf20e: mov rax, qword ptr [rbp - 0x68]
    rax = v3263;

    // 0x180ccf212: shr rax, cl
    rax = t217;

    // 0x180ccf215: imul rdi, r8
    rdi = v5604;

    // 0x180ccf219: sub rax, rsi
    rax = t218;

    // 0x180ccf21c: sub rax, rdi
    rax = t219;

    // 0x180ccf21f: add rax, r10
    rax = t220;

    // 0x180ccf233: sub r8, rdi
    r8 = t221;

    // 0x180ccf236: sub r8, rax
    r8 = v5705;

    // 0x180ccf239: add rdi, rcx
    rdi = t222;

    // 0x180ccf23c: add rdi, rax
    rdi = v5721;

    // 0x180ccf243: add rdi, r8
    rdi = v5729;

    // 0x180ccf254: and rax, r15
    rax = t223;

    // 0x180ccf257: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2946;

    // 0x180ccf25e: lea rdx, [rdx + rax*2]
    rdx = t224;

    // 0x180ccf26c: add rax, r15
    rax = t225;

    // 0x180ccf26f: mov rdi, rax
    rdi = v5775;

    // 0x180ccf272: sub rax, rdx
    rax = t226;

    // 0x180ccf275: mov r10, qword ptr [rbp - 0x70]
    r10 = v5169;

    // 0x180ccf279: sub r12, r10
    r12 = t227;

    // 0x180ccf27c: mov r13, qword ptr [rbp - 0x18]
    r13 = v5464;

    // 0x180ccf280: or r13, r14
    r13 = v5508;

    // 0x180ccf283: mov rsi, r13
    rsi = v5805;

    // 0x180ccf286: imul rsi, r12
    rsi = t228;

    // 0x180ccf28a: add r10, rsi
    r10 = t229;

    // 0x180ccf297: mov r8, r15
    r8 = v4984;

    // 0x180ccf29a: and r8, rdx
    r8 = t230;

    // 0x180ccf29d: and rdi, rdx
    rdi = t231;

    // 0x180ccf2a0: mov r9, r15
    r9 = v4984;

    // 0x180ccf2a3: shr r9, 0x26
    r9 = t232;

    // 0x180ccf2a7: shr r15, 0x25
    r15 = t233;

    // 0x180ccf2ab: and r15d, 0x164e483
    r15 = t234;

    // 0x180ccf2b5: adc r9d, 0
    r9 = t235;

    // 0x180ccf2b9: and rax, rdx
    rax = t236;

    // 0x180ccf2bf: sbb r9d, r15d
    r9 = t237;

    // 0x180ccf2c2: add r9d, 0xb27241
    r9 = t238;

    // 0x180ccf2c9: shl r9, 0x26
    r9 = t239;

    // 0x180ccf2cd: sub rax, r10
    rax = t240;

    // 0x180ccf2d0: add rax, r9
    rax = t241;

    // 0x180ccf2d3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4343;

    // 0x180ccf2db: add rsi, rax
    rsi = v5814;

    // 0x180ccf2de: sub r12, rsi
    r12 = t242;

    // 0x180ccf2e1: mov rdx, r12
    rdx = v5955;

    // 0x180ccf2e4: mov r14, qword ptr [rbp - 0x48]
    r14 = v4416;

    // 0x180ccf2ec: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5143;

    // 0x180ccf2f0: sub rsi, r10
    rsi = t243;

    // 0x180ccf2f3: sub rsi, rdx
    rsi = v5973;

    // 0x180ccf2f6: sub rsi, rax
    rsi = v5981;

    // 0x180ccf2f9: add rax, r10
    rax = v5818;

    // 0x180ccf2fc: sub r12, rdx
    r12 = v5955;

    // 0x180ccf2ff: add rax, rdx
    rax = v5997;

    // 0x180ccf302: mov r8, qword ptr [rbp - 0x40]
    r8 = v4772;

    // 0x180ccf30a: sub r12, rsi
    r12 = v6005;

    // 0x180ccf30d: add rax, rsi
    rax = v6013;

    // 0x180ccf310: mov r9, qword ptr [rbp - 0x38]
    r9 = v4800;

    // 0x180ccf318: add rax, r12
    rax = v6035;

    // 0x180ccf31b: mov r10, qword ptr [rbp - 0x30]
    r10 = v4920;

    // 0x180ccf33e: mov r15, qword ptr [rbp - 0x78]
    r15 = v5130;

    // 0x180ccf342: sub r15, rbx
    r15 = t244;

    // 0x180ccf345: imul r13, r15
    r13 = t245;

    // 0x180ccf349: add rbx, r13
    rbx = t246;

    // 0x180ccf34c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3263;

    // 0x180ccf350: and rax, rdx
    rax = t247;

    // 0x180ccf353: sub rdx, rbx
    rdx = t248;

    // 0x180ccf35a: add r13, rdx
    r13 = v6099;

    // 0x180ccf35d: sub r15, r13
    r15 = t249;

    // 0x180ccf360: sub rax, rbx
    rax = t250;

    // 0x180ccf363: lea rsi, [rbx + rdx]
    rsi = v6103;

    // 0x180ccf367: sub rax, rdx
    rax = v6148;

    // 0x180ccf36a: mov rdx, r15
    rdx = v6140;

    // 0x180ccf371: mov r13, r14
    r13 = v5965;

    // 0x180ccf374: add rsi, rdx
    rsi = v6156;

    // 0x180ccf377: sub rax, rdx
    rax = v6158;

    // 0x180ccf37a: sub r15, rdx
    r15 = v6140;

    // 0x180ccf381: mov rbx, r8
    rbx = v6021;

    // 0x180ccf384: add rsi, rax
    rsi = v6174;

    // 0x180ccf387: sub r15, rax
    r15 = v6190;

    // 0x180ccf38e: mov r14, r9
    r14 = v6043;

    // 0x180ccf391: add r15, rsi
    r15 = v6204;

    // 0x180ccf39b: mov r15, r10
    r15 = v6057;

    // 0x180ccf39e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5143;

    // 0x180ccf3a2: mov rax, qword ptr [rbp - 0x88]
    rax = v5182;

    // 0x180ccf3a9: sub rax, r10
    rax = t251;

    // 0x180ccf3ac: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5464;

    // 0x180ccf3b4: sub rcx, r10
    rcx = t252;

    // 0x180ccf3b7: sub rcx, rax
    rcx = v6265;

    // 0x180ccf3be: add rcx, rax
    rcx = v6261;

    // 0x180ccf3cb: imul rdx, qword ptr [rbp - 0x60]
    rdx = t253;

    // 0x180ccf3da: add rax, rdx
    rax = t254;

    // 0x180ccf3e1: sub rdx, rax
    rdx = v6295;

    // 0x180ccf3ee: add rsi, rdx
    rsi = t255;

    // 0x180ccf3f5: add r10, rcx
    r10 = v6247;

    // 0x180ccf3f8: sub rdx, rsi
    rdx = v6313;

    // 0x180ccf405: lea rdi, [rdx + r8]
    rdi = t256;

    // 0x180ccf409: mov r9, r13
    r9 = v6172;

    // 0x180ccf410: or r9, rbx
    r9 = v6202;

    // 0x180ccf413: or r9, r14
    r9 = v6224;

    // 0x180ccf41d: add rcx, r10
    rcx = v6335;

    // 0x180ccf420: mov r12, r15
    r12 = v6245;

    // 0x180ccf42a: mov cl, byte ptr [rbp - 2]
    rcx = t257;

    // 0x180ccf42d: or cl, byte ptr [rbp - 0x28]
    rcx = t258;

    // 0x180ccf430: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3703;

    // 0x180ccf437: mov r10, qword ptr [rbp - 0x90]
    r10 = v5156;

    // 0x180ccf43e: sub r10, r9
    r10 = v6419;

    // 0x180ccf447: or rcx, r14
    rcx = v6431;

    // 0x180ccf44a: imul rcx, r10
    rcx = v6421;

    // 0x180ccf44e: add rcx, r9
    rcx = v6445;

    // 0x180ccf469: mov r10, r9
    r10 = v6477;

    // 0x180ccf479: imul r9, r11
    r9 = t259;

    // 0x180ccf48a: add r10, r9
    r10 = t260;

    // 0x180ccf4a5: add rcx, qword ptr [rbp - 0xc8]
    rcx = t261;

    // 0x180ccf4b3: sub rdx, rdi
    rdx = v6343;

    // 0x180ccf4c0: add rcx, rdx
    rcx = t262;

    // 0x180ccf4c7: sub rdx, rcx
    rdx = v6559;

    // 0x180ccf4ca: add rdx, r8
    rdx = t263;

    // 0x180ccf4d1: add rax, qword ptr [rbp - 0xd0]
    rax = v3523;

    // 0x180ccf4d8: add rax, rsi
    rax = v6601;

    // 0x180ccf4db: add rax, rdi
    rax = v6609;

    // 0x180ccf4de: add rax, rcx
    rax = v6617;

    // 0x180ccf4e1: add rax, rdx
    rax = v6625;

    // 0x180ccf4ee: add rcx, rax
    rcx = t264;

    // 0x180ccf4f1: add rcx, qword ptr [rbp - 0x10]
    rcx = t265;

    // 0x180ccf4fc: pop rbp
    rbp = v2057;

    // 0x1803c7991: mov rsp, r12
    rsp = v6395;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5556;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5741;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6049;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6226;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6387;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6449;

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
    rax = v6511;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v6701;

    // 0x180185c2c: mov r8, rcx
    r8 = v6699;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v6867;

    // 0x180185c78: imul rax, rdx
    rax = t266;

    // 0x180185c7c: mov rbp, rax
    rbp = v6887;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t267;

    // 0x180185c83: mov rcx, rax
    rcx = v6887;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t268;

    // 0x180185c8a: shr rbp, cl
    rbp = t269;

    // 0x180185ca1: xor rbp, rax
    rbp = t270;

    // 0x180185cae: imul rbp, rdx
    rbp = t271;

    // 0x180185cb2: xor rbp, r15
    rbp = t272;

    // 0x180185e2a: imul rax, rbp
    rax = t273;

    // 0x180185e2e: xor r14, r15
    r14 = t274;

    // 0x180185e31: xor r14, rax
    r14 = t275;

    // 0x180185e34: imul rsi, rbp
    rsi = t276;

    // 0x180185e38: xor rbx, r15
    rbx = t277;

    // 0x180185e3b: xor rbx, rsi
    rbx = t278;

    // 0x180185e3e: imul rdi, rbp
    rdi = t279;

    // 0x180185e42: xor rdi, r10
    rdi = t280;

    // 0x180185e45: imul r12, rbp
    r12 = t281;

    // 0x180185e50: neg r12
    r12 = t282;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t283;

    // 0x180185e6c: neg rax
    rax = t284;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t285;

    // 0x180185e88: neg rax
    rax = t286;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t287;

    // 0x180185e9a: neg r13
    r13 = t288;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t289;

    // 0x180185eac: sub rax, r9
    rax = t290;

    // 0x180185eaf: mov r8, r14
    r8 = v6970;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee7f = t298;
    *(uint8_t*)0x7fff001fee7e = t299;
    *(uint8_t*)0x7fff001fee7d = t300;
    *(uint8_t*)0x7fff001fee7c = t301;
    *(uint8_t*)0x7fff001fee7b = t302;
    *(uint8_t*)0x7fff001fee7a = t303;
    *(uint8_t*)0x7fff001fee79 = t304;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001feebf = t312;
    *(uint8_t*)0x7fff001feebe = t313;
    *(uint8_t*)0x7fff001feebd = t314;
    *(uint8_t*)0x7fff001feebc = t315;
    *(uint8_t*)0x7fff001feebb = t316;
    *(uint8_t*)0x7fff001feeba = t317;
    *(uint8_t*)0x7fff001feeb9 = t318;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t319;
    *(uint8_t*)0x7fff001feec6 = t320;
    *(uint8_t*)0x7fff001feec5 = t321;
    *(uint8_t*)0x7fff001feec4 = t322;
    *(uint8_t*)0x7fff001feec3 = t323;
    *(uint8_t*)0x7fff001feec2 = t324;
    *(uint8_t*)0x7fff001feec1 = t325;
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
    *(uint8_t*)0x7fff001feee7 = t326;
    *(uint8_t*)0x7fff001feee6 = t327;
    *(uint8_t*)0x7fff001feee5 = t328;
    *(uint8_t*)0x7fff001feee4 = t329;
    *(uint8_t*)0x7fff001feee3 = t330;
    *(uint8_t*)0x7fff001feee2 = t331;
    *(uint8_t*)0x7fff001feee1 = t332;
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
    *(uint8_t*)0x7fff001feeff = t333;
    *(uint8_t*)0x7fff001feefe = t334;
    *(uint8_t*)0x7fff001feefd = t335;
    *(uint8_t*)0x7fff001feefc = t336;
    *(uint8_t*)0x7fff001feefb = t337;
    *(uint8_t*)0x7fff001feefa = t338;
    *(uint8_t*)0x7fff001feef9 = t339;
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
    *(uint8_t*)0x7fff001fef0f = t340;
    *(uint8_t*)0x7fff001fef0e = t341;
    *(uint8_t*)0x7fff001fef0d = t342;
    *(uint8_t*)0x7fff001fef0c = t343;
    *(uint8_t*)0x7fff001fef0b = t344;
    *(uint8_t*)0x7fff001fef0a = t345;
    *(uint8_t*)0x7fff001fef09 = t346;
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
    *(uint8_t*)0x7fff001fef37 = t347;
    *(uint8_t*)0x7fff001fef36 = t348;
    *(uint8_t*)0x7fff001fef35 = t349;
    *(uint8_t*)0x7fff001fef34 = t350;
    *(uint8_t*)0x7fff001fef33 = t351;
    *(uint8_t*)0x7fff001fef32 = t352;
    *(uint8_t*)0x7fff001fef31 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t361;
    *(uint8_t*)0x7fff001fef7e = t362;
    *(uint8_t*)0x7fff001fef7d = t363;
    *(uint8_t*)0x7fff001fef7c = t364;
    *(uint8_t*)0x7fff001fef7b = t365;
    *(uint8_t*)0x7fff001fef7a = t366;
    *(uint8_t*)0x7fff001fef79 = t367;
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
    *(uint8_t*)0x7fff001fefbf = t368;
    *(uint8_t*)0x7fff001fefbe = t369;
    *(uint8_t*)0x7fff001fefbd = t370;
    *(uint8_t*)0x7fff001fefbc = t371;
    *(uint8_t*)0x7fff001fefbb = t372;
    *(uint8_t*)0x7fff001fefba = t373;
    *(uint8_t*)0x7fff001fefb9 = t374;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e4e8f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801784c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801784d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801784e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180cce913: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cce93a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e667f3c9e83ec2f;

    // 0x180cce93d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180cce94d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e667f3c9e83ec30;

    // 0x180cce956: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x180cce961: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2859;

    // 0x180cce9aa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2931;

    // 0x180cce9b3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2946;

    // 0x180cce9e1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3009;

    // 0x180cce9f6: and ecx, 0xc6735b6
    *(bytes<0>*)<sym> = t375;

    // 0x180cce9fe: cmp rdx, rax
    *(bytes<0>*)<sym> = t376;

    // 0x180ccea05: or edi, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x180ccea07: cmp rax, rsi
    *(bytes<0>*)<sym> = t378;

    // 0x180ccea0a: adc r8d, 0
    *(bytes<0>*)<sym> = t379;

    // 0x180ccea0e: sub r8d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x180ccea18: add r8d, 0x6339adb
    *(bytes<0>*)<sym> = t381;

    // 0x180ccea51: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t382;
    *(uint8_t*)0x7fff001fedb6 = t383;
    *(uint8_t*)0x7fff001fedb5 = t384;
    *(uint8_t*)0x7fff001fedb4 = t385;
    *(uint8_t*)0x7fff001fedb3 = t386;
    *(uint8_t*)0x7fff001fedb2 = t387;
    *(uint8_t*)0x7fff001fedb1 = t388;
    *(uint64_t*)0x7fff001fedb0 = v3163;

    // 0x180cceaec: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t389;
    *(uint8_t*)0x7fff001fedce = t390;
    *(uint8_t*)0x7fff001fedcd = t391;
    *(uint8_t*)0x7fff001fedcc = t392;
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint64_t*)0x7fff001fedc8 = v3263;

    // 0x180cceb1c: cmp r8, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x180cceb27: and ecx, edx
    *(bytes<0>*)<sym> = t397;

    // 0x180cceb5b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t398;
    *(uint8_t*)0x7fff001fed6e = t399;
    *(uint8_t*)0x7fff001fed6d = t400;
    *(uint8_t*)0x7fff001fed6c = t401;
    *(uint8_t*)0x7fff001fed6b = t402;
    *(uint8_t*)0x7fff001fed6a = t403;
    *(uint8_t*)0x7fff001fed69 = t404;
    *(uint64_t*)0x7fff001fed68 = v3488;

    // 0x180cceb6c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t405;
    *(uint8_t*)0x7fff001fedd6 = t406;
    *(uint8_t*)0x7fff001fedd5 = t407;
    *(uint8_t*)0x7fff001fedd4 = t408;
    *(uint8_t*)0x7fff001fedd3 = t409;
    *(uint8_t*)0x7fff001fedd2 = t410;
    *(uint8_t*)0x7fff001fedd1 = t411;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x180cceb78: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t412;
    *(uint8_t*)0x7fff001fed66 = t413;
    *(uint8_t*)0x7fff001fed65 = t414;
    *(uint8_t*)0x7fff001fed64 = t415;
    *(uint8_t*)0x7fff001fed63 = t416;
    *(uint8_t*)0x7fff001fed62 = t417;
    *(uint8_t*)0x7fff001fed61 = t418;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x180cceb9c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf263bda0e2abf0b0;

    // 0x180ccec5c: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3770;

    // 0x180ccec87: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3703;

    // 0x180ccecbc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c9b1c7dae0129f7;

    // 0x180ccecd2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3903;

    // 0x180cced26: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb5947d155ff0ee35;

    // 0x180cced29: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180cced3a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb5947d155ff0ee36;

    // 0x180ccee2d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x64;
    *(uint8_t*)0x7fff001fee16 = 0x51;
    *(uint8_t*)0x7fff001fee15 = 0x48;
    *(uint8_t*)0x7fff001fee14 = 0x4b;
    *(uint8_t*)0x7fff001fee13 = 0x3f;
    *(uint8_t*)0x7fff001fee12 = 0x7d;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v2811;

    // 0x180ccee45: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4343;

    // 0x180ccee7d: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4416;

    // 0x180ccefa7: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4772;

    // 0x180ccefc0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4800;

    // 0x180ccf012: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x91;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0x31;
    *(uint8_t*)0x7fff001fed9c = 0x22;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0x95;
    *(uint8_t*)0x7fff001fed99 = 0xe7;
    *(uint64_t*)0x7fff001fed98 = v4922;

    // 0x180ccf033: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint64_t*)0x7fff001fee20 = v4965;

    // 0x180ccf03a: mov eax, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x180ccf03d: and eax, 0x32f3e7
    *(bytes<0>*)<sym> = t427;

    // 0x180ccf049: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t428;

    // 0x180ccf051: lea ebx, [r12 + rcx]
    *(bytes<0>*)<sym> = t429;

    // 0x180ccf05a: and ebx, edi
    *(bytes<0>*)<sym> = t430;

    // 0x180ccf05c: neg eax
    *(bytes<0>*)<sym> = t431;

    // 0x180ccf05e: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t432;

    // 0x180ccf062: add edx, 0x72f3e7
    *(bytes<0>*)<sym> = t433;

    // 0x180ccf068: and edx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x180ccf078: and r13d, 0x16d8bf
    *(bytes<0>*)<sym> = t435;

    // 0x180ccf081: cmp ebx, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x180ccf089: cmp edx, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x180ccf091: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v4920;

    // 0x180ccf0a4: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v5130;

    // 0x180ccf0af: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t445;
    *(uint8_t*)0x7fff001fede6 = t446;
    *(uint8_t*)0x7fff001fede5 = t447;
    *(uint8_t*)0x7fff001fede4 = t448;
    *(uint8_t*)0x7fff001fede3 = t449;
    *(uint8_t*)0x7fff001fede2 = t450;
    *(uint8_t*)0x7fff001fede1 = t451;
    *(uint64_t*)0x7fff001fede0 = v5143;

    // 0x180ccf0ba: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t452;
    *(uint8_t*)0x7fff001feda6 = t453;
    *(uint8_t*)0x7fff001feda5 = t454;
    *(uint8_t*)0x7fff001feda4 = t455;
    *(uint8_t*)0x7fff001feda3 = t456;
    *(uint8_t*)0x7fff001feda2 = t457;
    *(uint8_t*)0x7fff001feda1 = t458;
    *(uint64_t*)0x7fff001feda0 = v5156;

    // 0x180ccf0c8: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v5169;

    // 0x180ccf0d3: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x27;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0xa5;
    *(uint8_t*)0x7fff001fedac = 0x58;
    *(uint8_t*)0x7fff001fedab = 0xe1;
    *(uint8_t*)0x7fff001fedaa = 0x1b;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v5182;

    // 0x180ccf0ec: mov qword ptr [rbx + rax], r11
    *(uint8_t*)0x7fff001fed5f = t466;
    *(uint8_t*)0x7fff001fed5e = t467;
    *(uint8_t*)0x7fff001fed5d = t468;
    *(uint8_t*)0x7fff001fed5c = t469;
    *(uint8_t*)0x7fff001fed5b = t470;
    *(uint8_t*)0x7fff001fed5a = t471;
    *(uint8_t*)0x7fff001fed59 = t472;
    *(uint64_t*)0x7fff001fed58 = v5199;

    // 0x180ccf0f0: add r9d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x180ccf0f8: lea ebx, [r9 + rax]
    *(bytes<0>*)<sym> = t474;

    // 0x180ccf105: and r11d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x180ccf108: sub ebx, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x180ccf10b: sub ebx, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x180ccf10d: and edi, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x180ccf124: and r14d, 0x1caa6
    *(bytes<0>*)<sym> = t479;

    // 0x180ccf12d: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t480;

    // 0x180ccf137: and eax, esi
    *(bytes<0>*)<sym> = t481;

    // 0x180ccf13c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x180ccf143: or r9d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x180ccf148: add r13d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x180ccf14e: and eax, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x180ccf152: cmp edi, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x180ccf158: or ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x180ccf15a: or ecx, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x180ccf15d: add r9d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x180ccf160: sub r9d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x180ccf170: add r9d, 0xe553
    *(bytes<0>*)<sym> = t491;

    // 0x180ccf189: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5464;

    // 0x180ccf195: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v5482;

    // 0x180ccf1c8: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v5556;

    // 0x180ccf246: mov qword ptr [rdx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t506;
    *(uint8_t*)0x7fff001fee7e = t507;
    *(uint8_t*)0x7fff001fee7d = t508;
    *(uint8_t*)0x7fff001fee7c = t509;
    *(uint8_t*)0x7fff001fee7b = t510;
    *(uint8_t*)0x7fff001fee7a = t511;
    *(uint8_t*)0x7fff001fee79 = t512;
    *(uint64_t*)0x7fff001fee78 = v5741;

    // 0x180ccf2ab: and r15d, 0x164e483
    *(bytes<0>*)<sym> = t513;

    // 0x180ccf2b2: cmp rdi, r8
    *(bytes<0>*)<sym> = t514;

    // 0x180ccf2b5: adc r9d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x180ccf2bc: cmp rdi, rax
    *(bytes<0>*)<sym> = t516;

    // 0x180ccf2bf: sbb r9d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x180ccf2c2: add r9d, 0xb27241
    *(bytes<0>*)<sym> = t518;

    // 0x180ccf31f: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t519;
    *(uint8_t*)0x7fff001feebe = t520;
    *(uint8_t*)0x7fff001feebd = t521;
    *(uint8_t*)0x7fff001feebc = t522;
    *(uint8_t*)0x7fff001feebb = t523;
    *(uint8_t*)0x7fff001feeba = t524;
    *(uint8_t*)0x7fff001feeb9 = t525;
    *(uint64_t*)0x7fff001feeb8 = v6049;

    // 0x180ccf394: mov qword ptr [r10 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t526;
    *(uint8_t*)0x7fff001feec6 = t527;
    *(uint8_t*)0x7fff001feec5 = t528;
    *(uint8_t*)0x7fff001feec4 = t529;
    *(uint8_t*)0x7fff001feec3 = t530;
    *(uint8_t*)0x7fff001feec2 = t531;
    *(uint8_t*)0x7fff001feec1 = t532;
    *(uint64_t*)0x7fff001feec0 = v6226;

    // 0x180ccf423: mov qword ptr [r15 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t533;
    *(uint8_t*)0x7fff001feee6 = t534;
    *(uint8_t*)0x7fff001feee5 = t535;
    *(uint8_t*)0x7fff001feee4 = t536;
    *(uint8_t*)0x7fff001feee3 = t537;
    *(uint8_t*)0x7fff001feee2 = t538;
    *(uint8_t*)0x7fff001feee1 = t539;
    *(uint64_t*)0x7fff001feee0 = v6387;

    // 0x180ccf451: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t540;
    *(uint8_t*)0x7fff001fef0e = t541;
    *(uint8_t*)0x7fff001fef0d = t542;
    *(uint8_t*)0x7fff001fef0c = t543;
    *(uint8_t*)0x7fff001fef0b = t544;
    *(uint8_t*)0x7fff001fef0a = t545;
    *(uint8_t*)0x7fff001fef09 = t546;
    *(uint64_t*)0x7fff001fef08 = v6449;

    // 0x180ccf48d: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v6511;

    // 0x180ccf4ac: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v6540;

    // 0x1803c7994: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7999;

    // 0x1803c79a1: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1803c79a6;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t561;
    *(uint8_t*)0x7fff001feff6 = t562;
    *(uint8_t*)0x7fff001feff5 = t563;
    *(uint8_t*)0x7fff001feff4 = t564;
    *(uint8_t*)0x7fff001feff3 = t565;
    *(uint8_t*)0x7fff001feff2 = t566;
    *(uint8_t*)0x7fff001feff1 = t567;
    *(uint64_t*)0x7fff001feff0 = v6707;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t568;
    *(uint8_t*)0x7fff001fefee = t569;
    *(uint8_t*)0x7fff001fefed = t570;
    *(uint8_t*)0x7fff001fefec = t571;
    *(uint8_t*)0x7fff001fefeb = t572;
    *(uint8_t*)0x7fff001fefea = t573;
    *(uint8_t*)0x7fff001fefe9 = t574;
    *(uint64_t*)0x7fff001fefe8 = v6711;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t575;
    *(uint8_t*)0x7fff001fefe6 = t576;
    *(uint8_t*)0x7fff001fefe5 = t577;
    *(uint8_t*)0x7fff001fefe4 = t578;
    *(uint8_t*)0x7fff001fefe3 = t579;
    *(uint8_t*)0x7fff001fefe2 = t580;
    *(uint8_t*)0x7fff001fefe1 = t581;
    *(uint64_t*)0x7fff001fefe0 = v6731;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6721;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t582;
    *(uint8_t*)0x7fff001fefd6 = t583;
    *(uint8_t*)0x7fff001fefd5 = t584;
    *(uint8_t*)0x7fff001fefd4 = t585;
    *(uint8_t*)0x7fff001fefd3 = t586;
    *(uint8_t*)0x7fff001fefd2 = t587;
    *(uint8_t*)0x7fff001fefd1 = t588;
    *(uint64_t*)0x7fff001fefd0 = v6727;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t589;
    *(uint8_t*)0x7fff001fefce = t590;
    *(uint8_t*)0x7fff001fefcd = t591;
    *(uint8_t*)0x7fff001fefcc = t592;
    *(uint8_t*)0x7fff001fefcb = t593;
    *(uint8_t*)0x7fff001fefca = t594;
    *(uint8_t*)0x7fff001fefc9 = t595;
    *(uint64_t*)0x7fff001fefc8 = v6685;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t596;
    *(uint8_t*)0x7fff001fefc6 = t597;
    *(uint8_t*)0x7fff001fefc5 = t598;
    *(uint8_t*)0x7fff001fefc4 = t599;
    *(uint8_t*)0x7fff001fefc3 = t600;
    *(uint8_t*)0x7fff001fefc2 = t601;
    *(uint8_t*)0x7fff001fefc1 = t602;
    *(uint64_t*)0x7fff001fefc0 = v6741;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t603;
    *(uint8_t*)0x7fff001fefbe = t604;
    *(uint8_t*)0x7fff001fefbd = t605;
    *(uint8_t*)0x7fff001fefbc = t606;
    *(uint8_t*)0x7fff001fefbb = t607;
    *(uint8_t*)0x7fff001fefba = t608;
    *(uint8_t*)0x7fff001fefb9 = t609;
    *(uint64_t*)0x7fff001fefb8 = v6719;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v6869;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t610;
    *(uint8_t*)0x7fff001fef9e = t611;
    *(uint8_t*)0x7fff001fef9d = t612;
    *(uint8_t*)0x7fff001fef9c = t613;
    *(uint8_t*)0x7fff001fef9b = t614;
    *(uint8_t*)0x7fff001fef9a = t615;
    *(uint8_t*)0x7fff001fef99 = t616;
    *(uint64_t*)0x7fff001fef98 = v6869;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xae556ee0cdb7aff: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t617;
    *(uint8_t*)0xae556ee0cdb7aff = t617;

    // 0xae556ee0cdb7b01: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t618;
    *(uint8_t*)0xae556ee0cdb7aff = t618;

    // 0xae556ee0cdb7b03: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t619;
    *(uint8_t*)0xae556ee0cdb7aff = t619;

    // 0xae556ee0cdb7b05: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t620;
    *(uint8_t*)0xae556ee0cdb7aff = t620;

    // 0xae556ee0cdb7b07: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t621;
    *(uint8_t*)0xae556ee0cdb7aff = t621;

    // 0xae556ee0cdb7b09: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t622;
    *(uint8_t*)0xae556ee0cdb7aff = t622;

    // 0xae556ee0cdb7b0b: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t623;
    *(uint8_t*)0xae556ee0cdb7aff = t623;

    // 0xae556ee0cdb7b0d: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t624;
    *(uint8_t*)0xae556ee0cdb7aff = t624;

    // 0xae556ee0cdb7b0f: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t625;
    *(uint8_t*)0xae556ee0cdb7aff = t625;

    // 0xae556ee0cdb7b11: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t626;
    *(uint8_t*)0xae556ee0cdb7aff = t626;

    // 0xae556ee0cdb7b13: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t627;
    *(uint8_t*)0xae556ee0cdb7aff = t627;

    // 0xae556ee0cdb7b15: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t628;
    *(uint8_t*)0xae556ee0cdb7aff = t628;

    // 0xae556ee0cdb7b17: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t629;
    *(uint8_t*)0xae556ee0cdb7aff = t629;

    // 0xae556ee0cdb7b19: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t630;
    *(uint8_t*)0xae556ee0cdb7aff = t630;

    // 0xae556ee0cdb7b1b: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t631;
    *(uint8_t*)0xae556ee0cdb7aff = t631;

    // 0xae556ee0cdb7b1d: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t632;
    *(uint8_t*)0xae556ee0cdb7aff = t632;

    // 0xae556ee0cdb7b1f: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t633;
    *(uint8_t*)0xae556ee0cdb7aff = t633;

    // 0xae556ee0cdb7b21: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t634;
    *(uint8_t*)0xae556ee0cdb7aff = t634;

    // 0xae556ee0cdb7b23: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t635;
    *(uint8_t*)0xae556ee0cdb7aff = t635;

    // 0xae556ee0cdb7b25: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t636;
    *(uint8_t*)0xae556ee0cdb7aff = t636;

    // 0xae556ee0cdb7b27: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t637;
    *(uint8_t*)0xae556ee0cdb7aff = t637;

    // 0xae556ee0cdb7b29: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t638;
    *(uint8_t*)0xae556ee0cdb7aff = t638;

    // 0xae556ee0cdb7b2b: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t639;
    *(uint8_t*)0xae556ee0cdb7aff = t639;

    // 0xae556ee0cdb7b2d: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t640;
    *(uint8_t*)0xae556ee0cdb7aff = t640;

    // 0xae556ee0cdb7b2f: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t641;
    *(uint8_t*)0xae556ee0cdb7aff = t641;

    // 0xae556ee0cdb7b31: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t642;
    *(uint8_t*)0xae556ee0cdb7aff = t642;

    // 0xae556ee0cdb7b33: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t643;
    *(uint8_t*)0xae556ee0cdb7aff = t643;

    // 0xae556ee0cdb7b35: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t644;
    *(uint8_t*)0xae556ee0cdb7aff = t644;

    // 0xae556ee0cdb7b37: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t645;
    *(uint8_t*)0xae556ee0cdb7aff = t645;

    // 0xae556ee0cdb7b39: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t646;
    *(uint8_t*)0xae556ee0cdb7aff = t646;

    // 0xae556ee0cdb7b3b: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t647;
    *(uint8_t*)0xae556ee0cdb7aff = t647;

    // 0xae556ee0cdb7b3d: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t648;
    *(uint8_t*)0xae556ee0cdb7aff = t648;

    // 0xae556ee0cdb7b3f: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t649;
    *(uint8_t*)0xae556ee0cdb7aff = t649;

    // 0xae556ee0cdb7b41: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t650;
    *(uint8_t*)0xae556ee0cdb7aff = t650;

    // 0xae556ee0cdb7b43: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t651;
    *(uint8_t*)0xae556ee0cdb7aff = t651;

    // 0xae556ee0cdb7b45: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t652;
    *(uint8_t*)0xae556ee0cdb7aff = t652;

    // 0xae556ee0cdb7b47: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t653;
    *(uint8_t*)0xae556ee0cdb7aff = t653;

    // 0xae556ee0cdb7b49: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t654;
    *(uint8_t*)0xae556ee0cdb7aff = t654;

    // 0xae556ee0cdb7b4b: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t655;
    *(uint8_t*)0xae556ee0cdb7aff = t655;

    // 0xae556ee0cdb7b4d: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t656;
    *(uint8_t*)0xae556ee0cdb7aff = t656;

    // 0xae556ee0cdb7b4f: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t657;
    *(uint8_t*)0xae556ee0cdb7aff = t657;

    // 0xae556ee0cdb7b51: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t658;
    *(uint8_t*)0xae556ee0cdb7aff = t658;

    // 0xae556ee0cdb7b53: add byte ptr [rax], al
    *(uint8_t*)0xae556ee0cdb7aff = t659;
    *(uint8_t*)0xae556ee0cdb7aff = t659;
```
