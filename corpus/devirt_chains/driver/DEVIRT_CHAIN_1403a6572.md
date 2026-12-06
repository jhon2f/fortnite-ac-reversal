# Devirtualized pseudocode — chain driver_1403a6572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6572` |
| seed | `0x5078939d5c7fec` |
| insns_emulated | `2909` |
| expected_insns | `801` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xffc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 760 |
| raw mem_writes | 5202 |
| stmts after lifting | 1954 |
| constant-only writes before fold | 837 |
| constant-only writes after fold  | 837 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 336 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.06 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff05c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xffe
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = zext<?>(v3001)
    t3 = zext<?>(v3010)
    t4 = zext<?>(v3019)
    t5 = zext<?>(v3029)
    t6 = (v3039 ^ v3037)
    t7 = (v3041 * v3037)
    t8 = (v3052 >> 0x3c)
    t9 = (v3061 >> 0x20)
   t10 = (v3063 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
   t11 = concat(extract<63:8>(v3077), (extract<7:0>(v3029) & extract<7:0>(v3019)))
   t12 = concat(extract<63:8>(v3077), ((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)))
   t13 = (v3070 ^ v3048)
   t14 = (v3093 * v3037)
   t15 = (v3106 ^ v3104)
   t16 = (v3108 * v3104)
   t17 = (v3119 >> 0x3c)
   t18 = (v3128 >> 0x20)
   t19 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t20 = (v3137 ^ v3115)
   t21 = (v3144 * v3104)
   t22 = (v3151 ^ v3100)
   t23 = (v3164 ^ v3162)
   t24 = (v3166 * v3162)
   t25 = (v3177 >> 0x3c)
   t26 = (v3186 >> 0x20)
   t27 = (v3188 >> (zext<64>(extract<7:0>(v3179)) & 0x3f))
   t28 = (v3202 ^ v3155)
   t29 = (v3195 ^ v3173)
   t30 = (v3211 * v3162)
   t31 = (v3218 ^ v3100)
   t32 = (v2845 ^ v3229)
   t33 = (v3231 * v3229)
   t34 = (v3242 >> 0x3c)
   t35 = (v3251 >> 0x20)
   t36 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t37 = (v3267 ^ v3222)
   t38 = (v3269 | v3204)
   t39 = (v3260 ^ v3238)
   t40 = (v3283 * v3229)
   t41 = concat(extract<63:8>(v3077), (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1))
   t42 = (v3290 ^ v3100)
   t43 = (v3327 ^ v3320)
   t44 = (v3329 | v3276)
   t45 = concat(extract<63:8>(v3173), ((v3341 == 0) ? 0x1 : 0x0))
   t46 = (v3347 ^ v3345)
   t47 = (v3349 * v3345)
   t48 = (v3360 >> 0x3c)
   t49 = (v3369 >> 0x20)
   t50 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t51 = (v3378 ^ v3356)
   t52 = (v3385 * v3345)
   t53 = (v3400 ^ v3398)
   t54 = (v3402 * v3398)
   t55 = (v3413 >> 0x3c)
   t56 = (v3422 >> 0x20)
   t57 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t58 = (v3431 ^ v3409)
   t59 = (v3438 * v3398)
   t60 = (v3445 ^ v3396)
   t61 = (v3458 ^ v3449)
   t62 = (v3469 ^ v3467)
   t63 = (v3471 * v3467)
   t64 = (v3482 >> 0x3c)
   t65 = (v3491 >> 0x20)
   t66 = (v3493 >> (zext<64>(extract<7:0>(v3484)) & 0x3f))
   t67 = (v3500 ^ v3478)
   t68 = (v3507 * v3467)
   t69 = (v3514 ^ v3456)
   t70 = (v3536 ^ v3518)
   t71 = concat(extract<63:8>(v3173), (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1)))
   t72 = concat(extract<63:8>(v3030), (extract<7:0>(v3029) & (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1))))
   t73 = concat(extract<63:8>(v3030), ((extract<7:0>(v3029) & (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1))) ^ (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1))))
   t74 = (v3538 | v3460)
   t75 = concat(0x0, ((v3578 == 1) ? 0x1 : 0x0))
   t76 = (v3584 ^ v3582)
   t77 = (v3586 * v3582)
   t78 = (v3597 >> 0x3c)
   t79 = (v3606 >> 0x20)
   t80 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t81 = (v3615 ^ v3593)
   t82 = (v3622 * v3582)
   t83 = (v3629 ^ v3456)
   t84 = concat(0x0, ((v3648 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3654)
   t86 = (v3696 ^ v3694)
   t87 = (v3698 * v3694)
   t88 = (v3709 >> 0x3c)
   t89 = (v3718 >> 0x20)
   t90 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
   t91 = (v3736 ^ v3734)
   t92 = (v3738 * v3734)
   t93 = (v3749 >> 0x3c)
   t94 = (v3758 >> 0x20)
   t95 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t96 = (v3727 ^ v3705)
   t97 = (v3774 * v3694)
   t98 = (v3767 ^ v3745)
   t99 = (v3785 * v3734)
  t100 = (v3781 ^ v3792)
  t101 = (v3803 ^ v3796)
  t102 = (v3814 ^ v3812)
  t103 = (v3816 * v3812)
  t104 = (v3827 >> 0x3c)
  t105 = (v3836 >> 0x20)
  t106 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
  t107 = (v3845 ^ v3823)
  t108 = (v3852 * v3812)
  t109 = (v3859 ^ v3792)
  t110 = (v3883 ^ v3863)
  t111 = (v3885 | v3805)
  t112 = concat(extract<63:8>(v3745), ((v3948 == 1) ? 0x1 : 0x0))
  t113 = (v3954 ^ v3952)
  t114 = (v3956 * v3952)
  t115 = (v3967 >> 0x3c)
  t116 = (v3976 >> 0x20)
  t117 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
  t118 = concat(extract<63:8>(v3745), (((v3948 == 1) ? 0x1 : 0x0) & 0x1))
  t119 = (v3985 ^ v3963)
  t120 = (v3999 * v3952)
  t121 = (v4006 ^ v3870)
  t122 = concat(0x0, ((v4025 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v4032)
  t124 = zext<?>(v4035)
  t125 = (v4049 ^ v4045)
  t126 = (v4051 * v4045)
  t127 = (v4062 >> 0x3c)
  t128 = (v4071 >> 0x20)
  t129 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
  t130 = (v4080 ^ v4058)
  t131 = (v4096 ^ v4094)
  t132 = (v4098 * v4094)
  t133 = (v4109 >> 0x3c)
  t134 = (v4118 >> 0x20)
  t135 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
  t136 = (v4087 * v4045)
  t137 = (v4127 ^ v4105)
  t138 = (v4138 * v4094)
  t139 = (v4134 ^ v4145)
  t140 = (v4158 ^ v4156)
  t141 = (v4171 * v4156)
  t142 = (v4182 >> 0x3c)
  t143 = (v4191 >> 0x20)
  t144 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
  t145 = (v4207 ^ v4149)
  t146 = (v4200 ^ v4178)
  t147 = (v4216 * v4156)
  t148 = (v4223 ^ v4145)
  t149 = (v4245 ^ v4227)
  t150 = (v4247 | v4209)
  t151 = concat(extract<63:8>(v4265), ((v4270 == 1) ? 0x1 : 0x0))
  t152 = (v4047 ^ v4274)
  t153 = (v4276 * v4274)
  t154 = (v4287 >> 0x3c)
  t155 = (v4296 >> 0x20)
  t156 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
  t157 = (v4305 ^ v4283)
  t158 = (v4312 * v4274)
  t159 = concat(extract<63:8>(v4265), (((v4270 == 1) ? 0x1 : 0x0) & 0x1))
  t160 = (v4319 ^ v4145)
  t161 = concat(0x0, ((v4345 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v4352)
  t163 = zext<?>(v4355)
  t164 = (v4374 | v3894)
  t165 = (v4420 | v4376)
  t166 = (v4434 | v4043)
  t167 = (v4436 | v4427)
  t168 = zext<?>(v4464)
  t169 = concat(extract<63:8>(v4467), (v4463 ^ 0x1))
  t170 = zext<?>(v4477)
  t171 = (v4456 | v4478)
  t172 = (v4498 * v4491)
  t173 = (v4504 + v4500)
  t174 = (v4516 * v4491)
  t175 = (v4522 + v4518)
  t176 = (v4532 * v4491)
  t177 = (v4538 + v4534)
  t178 = (v4514 * v2054)
  t179 = (v4524 * v2058)
  t180 = (v4540 * v2403)
  t181 = (v4595 * v4597)
  t182 = (v4599 + v2390)
  t183 = (v4959 * v4961)
  t184 = (v4980 * v4465)
  t185 = (v5002 * v4465)
  t186 = (v5019 * v4996)
  t187 = (v5031 ^ v5027)
  t188 = (v5033 * v5027)
  t189 = (v5044 >> 0x3c)
  t190 = (v5053 >> 0x20)
  t191 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
  t192 = (v4988 * v5025)
  t193 = (v5062 ^ v5040)
  t194 = (v5084 * v5027)
  t195 = (v5091 ^ v3456)
  t196 = (v5104 ^ v5102)
  t197 = (v5106 * v5102)
  t198 = (v5117 >> 0x3c)
  t199 = (v5126 >> 0x20)
  t200 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
  t201 = (v5135 ^ v5113)
  t202 = (v5142 * v5102)
  t203 = (v5149 ^ v3792)
  t204 = (v5160 + v5095)
  t205 = (v5162 + v4998)
  t206 = (v5170 * v3655)
  t207 = (v4998 - v5178)
  t208 = (v5190 + v5182)
  t209 = (v5204 - v5200)
  t210 = (v5214 + v5206)
  t211 = (v5182 + v5153)
  t212 = (v5228 - v5200)
  t213 = (v5246 + v5238)
  t214 = (v5248 * v4443)
  t215 = (v5206 - v5260)
  t216 = (v5272 ^ v5270)
  t217 = (v5274 * v5270)
  t218 = (v5285 >> 0x3c)
  t219 = (v5294 >> 0x20)
  t220 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
  t221 = (v5310 + v5262)
  t222 = (v5303 ^ v5281)
  t223 = (v5320 * v5270)
  t224 = (v5327 ^ v4145)
  t225 = (v5182 + v5331)
  t226 = (v5349 - v5200)
  t227 = (v5365 - v5256)
  t228 = (v5373 - v5381)
  t229 = (v5393 + v5385)
  t230 = (v5403 + v4622)
  t231 = (v5405 + v5178)
  t232 = (v5413 + v5200)
  t233 = (v5421 + v5260)
  t234 = (v5429 + v5381)
  t235 = (v5445 + v5437)
  t236 = (v5395 * v5455)
  t237 = (v5447 + v5457)
  t238 = (v5495 - v5497)
  t239 = (v5499 * v5516)
  t240 = (v5523 + v5497)
  t241 = (v5568 - v5561)
  t242 = (v5578 + v5570)
  t243 = (v5580 * v5516)
  t244 = (v5590 + v5598)
  t245 = (v5668 & 0xffffffffffffff00)
  t246 = (v5677 | v5670)
  t247 = (v5666 - v5679)
  t248 = (v5686 * v5516)
  t249 = (v5694 + v5679)
  t250 = (v5877 * v5870)
  t251 = (v5852 - v5879)
  t252 = (v5844 - v5879)
  t253 = (v5860 + v5879)
  t254 = (v5891 - v5907)
  t255 = (v5899 + v5907)
  t256 = (v5911 * v4356)
  t257 = (v5919 + v5927)
  t258 = (v5965 * v5967)
  t259 = (v5975 | v5973)
  t260 = (v5977 * v5967)
  t261 = (v5990 * v5988)
  t262 = (v5992 + v5969)
  t263 = (v5984 * v5963)
  t264 = (v6008 * v5967)
  t265 = (v5967 * v5988)
  t266 = (v6010 + v6004)
  t267 = (v6014 + v6004)
  t268 = (v6034 + v5095)
  t269 = (v6036 + v5021)
  t270 = (v6044 * v5737)
  t271 = (v5021 - v6052)
  t272 = (v6064 + v6056)
  t273 = (v6078 - v4622)
  t274 = (v6080 - v6074)
  t275 = (v6096 + v6088)
  t276 = (v6056 + v5153)
  t277 = (v6106 - v6074)
  t278 = (v6138 + v6130)
  t279 = (v6148 + v6150)
  t280 = (v6152 * v5973)
  t281 = (v6150 - v6160)
  t282 = (v6178 + v6170)
  t283 = (v6140 * v6203)
  t284 = (v6228 + v6209)
  t285 = (v6230 * v6203)
  t286 = (v6203 | v4407)
  t287 = (v6249 * v6242)
  t288 = (v6261 + v6257)
  t289 = (v6269 - v6257)
  t290 = (v6285 * v4356)
  t291 = (v6293 + v6277)
  t292 = (v6318 * v6320)
  t293 = (v6326 * v6322)
  t294 = (v6332 - v6320)
  t295 = (v6322 * v6342)
  t296 = (v6344 + v6320)
  t297 = (v6320 - v6356)
  t298 = (v6389 + v6334)
  t299 = (v6385 + v6334)
  t300 = (v6328 - v6407)
  t301 = (v6419 - v6407)
  t302 = (v6348 + v6407)
  t303 = (v5870 * v6411)
  t304 = (v6421 - v6437)
  t305 = (v6411 - v6437)
  t306 = (v6429 + v6437)
  t307 = (v6449 - v6467)
  t308 = (v6457 + v6467)
  t309 = (v6471 * v6487)
  t310 = (v6479 + v6489)
  t311 = (v6516 + v6514)
  t312 = (v6518 + v6052)
  t313 = (v6526 + v6074)
  t314 = (v6542 - v6205)
  t315 = (v6550 + v6205)
  t316 = (v6576 + v6574)
  t317 = (v6558 * v6487)
  t318 = (v6578 + v6586)
  t319 = (v6609 + v5331)
  t320 = (v6611 * v6487)
  t321 = (v6621 + v6629)
  t322 = (v6652 - v6238)
  t323 = (v6662 + v6654)
  t324 = (v6654 - v6672)
  t325 = (v6676 + v6684)
  t326 = (v6686 * v6487)
  t327 = (v6160 + v4603)
  t328 = (v6706 + v6238)
  t329 = (v6714 + v6672)
  t330 = (v6722 + v6694)
  t331 = (v6738 + v6730)
  t332 = (v6740 + v5461)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<31:0>(v2057)
  t418 = (0x74b04d4d - v2844)
  t419 = (v3001 + 0xbfd71f2b)
  t420 = (v3010 >> 0x1f)
  t421 = (v2844 >> 0x1f)
  t422 = extract<63:56>(v3456)
  t423 = extract<55:48>(v3456)
  t424 = extract<47:40>(v3456)
  t425 = extract<39:32>(v3456)
  t426 = extract<31:24>(v3456)
  t427 = extract<23:16>(v3456)
  t428 = extract<15:8>(v3456)
  t429 = (v3633 - v3640)
  t430 = (extract<31:0>(v3652) & extract<31:0>(v3580))
  t431 = extract<63:56>(v3655)
  t432 = extract<55:48>(v3655)
  t433 = extract<47:40>(v3655)
  t434 = extract<39:32>(v3655)
  t435 = extract<31:24>(v3654)
  t436 = extract<23:16>(v3654)
  t437 = extract<15:8>(v3654)
  t438 = extract<63:56>(v3792)
  t439 = extract<55:48>(v3792)
  t440 = extract<47:40>(v3792)
  t441 = extract<39:32>(v3792)
  t442 = extract<31:24>(v3792)
  t443 = extract<23:16>(v3792)
  t444 = extract<15:8>(v3792)
  t445 = (v4010 - v4017)
  t446 = (((v3948 == 1) ? 0x1 : 0x0) & 0x1)
  t447 = zext<?>(v4031)
  t448 = (extract<31:0>(v4029) & v4032)
  t449 = extract<63:56>(v4047)
  t450 = extract<55:48>(v4047)
  t451 = extract<47:40>(v4047)
  t452 = extract<39:32>(v4047)
  t453 = extract<31:24>(v4047)
  t454 = extract<23:16>(v4047)
  t455 = extract<15:8>(v4047)
  t456 = extract<63:56>(v4145)
  t457 = extract<55:48>(v4145)
  t458 = extract<47:40>(v4145)
  t459 = extract<39:32>(v4145)
  t460 = extract<31:24>(v4145)
  t461 = extract<23:16>(v4145)
  t462 = extract<15:8>(v4145)
  t463 = (v4330 - v4337)
  t464 = (((v4270 == 1) ? 0x1 : 0x0) & 0x1)
  t465 = zext<?>(v4351)
  t466 = (extract<31:0>(v4349) & v4352)
  t467 = extract<63:56>(v4356)
  t468 = extract<55:48>(v4356)
  t469 = extract<47:40>(v4356)
  t470 = extract<39:32>(v4356)
  t471 = extract<31:24>(v4355)
  t472 = extract<23:16>(v4355)
  t473 = extract<15:8>(v4355)
  t474 = extract<63:56>(v4376)
  t475 = extract<55:48>(v4376)
  t476 = extract<47:40>(v4376)
  t477 = extract<39:32>(v4376)
  t478 = extract<31:24>(v4376)
  t479 = extract<23:16>(v4376)
  t480 = extract<15:8>(v4376)
  t481 = extract<63:56>(v4043)
  t482 = extract<55:48>(v4043)
  t483 = extract<47:40>(v4043)
  t484 = extract<39:32>(v4043)
  t485 = extract<31:24>(v4035)
  t486 = extract<23:16>(v4035)
  t487 = extract<15:8>(v4035)
  t488 = ((extract<7:0>(v3029) & (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1))) ^ (((v3341 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3029) & extract<7:0>(v3019)) ^ extract<7:0>(v3019)) ^ 0x1)))
  t489 = zext<?>(v4463)
  t490 = (v4463 ^ 0x1)
  t491 = zext<?>(v4476)
  t492 = extract<63:56>(v4478)
  t493 = extract<55:48>(v4478)
  t494 = extract<47:40>(v4478)
  t495 = extract<39:32>(v4478)
  t496 = extract<31:24>(v4477)
  t497 = extract<23:16>(v4477)
  t498 = extract<15:8>(v4477)
  t499 = extract<63:56>(v4550)
  t500 = extract<55:48>(v4550)
  t501 = extract<47:40>(v4550)
  t502 = extract<39:32>(v4550)
  t503 = extract<31:24>(v4550)
  t504 = extract<23:16>(v4550)
  t505 = extract<15:8>(v4550)
  t506 = extract<63:56>(v4565)
  t507 = extract<55:48>(v4565)
  t508 = extract<47:40>(v4565)
  t509 = extract<39:32>(v4565)
  t510 = extract<31:24>(v4565)
  t511 = extract<23:16>(v4565)
  t512 = extract<15:8>(v4565)
  t513 = extract<63:56>(v4580)
  t514 = extract<55:48>(v4580)
  t515 = extract<47:40>(v4580)
  t516 = extract<39:32>(v4580)
  t517 = extract<31:24>(v4580)
  t518 = extract<23:16>(v4580)
  t519 = extract<15:8>(v4580)
  t520 = extract<63:56>(v4603)
  t521 = extract<55:48>(v4603)
  t522 = extract<47:40>(v4603)
  t523 = extract<39:32>(v4603)
  t524 = extract<31:24>(v4603)
  t525 = extract<23:16>(v4603)
  t526 = extract<15:8>(v4603)
  t527 = extract<63:56>(v4635)
  t528 = extract<55:48>(v4635)
  t529 = extract<47:40>(v4635)
  t530 = extract<39:32>(v4635)
  t531 = extract<31:24>(v4635)
  t532 = extract<23:16>(v4635)
  t533 = extract<15:8>(v4635)
  t534 = extract<63:56>(v4648)
  t535 = extract<55:48>(v4648)
  t536 = extract<47:40>(v4648)
  t537 = extract<39:32>(v4648)
  t538 = extract<31:24>(v4648)
  t539 = extract<23:16>(v4648)
  t540 = extract<15:8>(v4648)
  t541 = extract<63:56>(v4661)
  t542 = extract<55:48>(v4661)
  t543 = extract<47:40>(v4661)
  t544 = extract<39:32>(v4661)
  t545 = extract<31:24>(v4661)
  t546 = extract<23:16>(v4661)
  t547 = extract<15:8>(v4661)
  t548 = extract<63:56>(v4687)
  t549 = extract<55:48>(v4687)
  t550 = extract<47:40>(v4687)
  t551 = extract<39:32>(v4687)
  t552 = extract<31:24>(v4687)
  t553 = extract<23:16>(v4687)
  t554 = extract<15:8>(v4687)
  t555 = extract<63:56>(v4700)
  t556 = extract<55:48>(v4700)
  t557 = extract<47:40>(v4700)
  t558 = extract<39:32>(v4700)
  t559 = extract<31:24>(v4700)
  t560 = extract<23:16>(v4700)
  t561 = extract<15:8>(v4700)
  t562 = extract<63:56>(v4739)
  t563 = extract<55:48>(v4739)
  t564 = extract<47:40>(v4739)
  t565 = extract<39:32>(v4739)
  t566 = extract<31:24>(v4739)
  t567 = extract<23:16>(v4739)
  t568 = extract<15:8>(v4739)
  t569 = extract<63:56>(v4963)
  t570 = extract<55:48>(v4963)
  t571 = extract<47:40>(v4963)
  t572 = extract<39:32>(v4963)
  t573 = extract<31:24>(v4963)
  t574 = extract<23:16>(v4963)
  t575 = extract<15:8>(v4963)
  t576 = extract<63:56>(v5004)
  t577 = extract<55:48>(v5004)
  t578 = extract<47:40>(v5004)
  t579 = extract<39:32>(v5004)
  t580 = extract<31:24>(v5004)
  t581 = extract<23:16>(v5004)
  t582 = extract<15:8>(v5004)
  t583 = extract<63:56>(v5069)
  t584 = extract<55:48>(v5069)
  t585 = extract<47:40>(v5069)
  t586 = extract<39:32>(v5069)
  t587 = extract<31:24>(v5069)
  t588 = extract<23:16>(v5069)
  t589 = extract<15:8>(v5069)
  t590 = extract<63:56>(v5331)
  t591 = extract<55:48>(v5331)
  t592 = extract<47:40>(v5331)
  t593 = extract<39:32>(v5331)
  t594 = extract<31:24>(v5331)
  t595 = extract<23:16>(v5331)
  t596 = extract<15:8>(v5331)
  t597 = extract<63:56>(v5461)
  t598 = extract<55:48>(v5461)
  t599 = extract<47:40>(v5461)
  t600 = extract<39:32>(v5461)
  t601 = extract<31:24>(v5461)
  t602 = extract<23:16>(v5461)
  t603 = extract<15:8>(v5461)
  t604 = extract<63:56>(v5469)
  t605 = extract<55:48>(v5469)
  t606 = extract<47:40>(v5469)
  t607 = extract<39:32>(v5469)
  t608 = extract<31:24>(v5469)
  t609 = extract<23:16>(v5469)
  t610 = extract<15:8>(v5469)
  t611 = extract<63:56>(v5527)
  t612 = extract<55:48>(v5527)
  t613 = extract<47:40>(v5527)
  t614 = extract<39:32>(v5527)
  t615 = extract<31:24>(v5527)
  t616 = extract<23:16>(v5527)
  t617 = extract<15:8>(v5527)
  t618 = extract<63:56>(v5602)
  t619 = extract<55:48>(v5602)
  t620 = extract<47:40>(v5602)
  t621 = extract<39:32>(v5602)
  t622 = extract<31:24>(v5602)
  t623 = extract<23:16>(v5602)
  t624 = extract<15:8>(v5602)
  t625 = extract<63:56>(v5621)
  t626 = extract<55:48>(v5621)
  t627 = extract<47:40>(v5621)
  t628 = extract<39:32>(v5621)
  t629 = extract<31:24>(v5621)
  t630 = extract<23:16>(v5621)
  t631 = extract<15:8>(v5621)
  t632 = extract<63:56>(v5634)
  t633 = extract<55:48>(v5634)
  t634 = extract<47:40>(v5634)
  t635 = extract<39:32>(v5634)
  t636 = extract<31:24>(v5634)
  t637 = extract<23:16>(v5634)
  t638 = extract<15:8>(v5634)
  t639 = extract<63:56>(v5698)
  t640 = extract<55:48>(v5698)
  t641 = extract<47:40>(v5698)
  t642 = extract<39:32>(v5698)
  t643 = extract<31:24>(v5698)
  t644 = extract<23:16>(v5698)
  t645 = extract<15:8>(v5698)
  t646 = extract<63:56>(v5931)
  t647 = extract<55:48>(v5931)
  t648 = extract<47:40>(v5931)
  t649 = extract<39:32>(v5931)
  t650 = extract<31:24>(v5931)
  t651 = extract<23:16>(v5931)
  t652 = extract<15:8>(v5931)
  t653 = extract<63:56>(v5950)
  t654 = extract<55:48>(v5950)
  t655 = extract<47:40>(v5950)
  t656 = extract<39:32>(v5950)
  t657 = extract<31:24>(v5950)
  t658 = extract<23:16>(v5950)
  t659 = extract<15:8>(v5950)
  t660 = extract<63:56>(v6209)
  t661 = extract<55:48>(v6209)
  t662 = extract<47:40>(v6209)
  t663 = extract<39:32>(v6209)
  t664 = extract<31:24>(v6209)
  t665 = extract<23:16>(v6209)
  t666 = extract<15:8>(v6209)
  t667 = extract<63:56>(v6297)
  t668 = extract<55:48>(v6297)
  t669 = extract<47:40>(v6297)
  t670 = extract<39:32>(v6297)
  t671 = extract<31:24>(v6297)
  t672 = extract<23:16>(v6297)
  t673 = extract<15:8>(v6297)
  t674 = extract<63:56>(v6493)
  t675 = extract<55:48>(v6493)
  t676 = extract<47:40>(v6493)
  t677 = extract<39:32>(v6493)
  t678 = extract<31:24>(v6493)
  t679 = extract<23:16>(v6493)
  t680 = extract<15:8>(v6493)
  t681 = extract<63:56>(v6590)
  t682 = extract<55:48>(v6590)
  t683 = extract<47:40>(v6590)
  t684 = extract<39:32>(v6590)
  t685 = extract<31:24>(v6590)
  t686 = extract<23:16>(v6590)
  t687 = extract<15:8>(v6590)
  t688 = extract<63:56>(v6633)
  t689 = extract<55:48>(v6633)
  t690 = extract<47:40>(v6633)
  t691 = extract<39:32>(v6633)
  t692 = extract<31:24>(v6633)
  t693 = extract<23:16>(v6633)
  t694 = extract<15:8>(v6633)
  t695 = extract<7:0>(v6814)
  t696 = (0x2 * extract<7:0>(v6814))
  t697 = (0x3 * extract<7:0>(v6814))
  t698 = (0x4 * extract<7:0>(v6814))
  t699 = (0x5 * extract<7:0>(v6814))
  t700 = (0x6 * extract<7:0>(v6814))
  t701 = (0x7 * extract<7:0>(v6814))
  t702 = (0x8 * extract<7:0>(v6814))
  t703 = (0x9 * extract<7:0>(v6814))
  t704 = (0xa * extract<7:0>(v6814))
  t705 = (0xb * extract<7:0>(v6814))
  t706 = (0xc * extract<7:0>(v6814))
  t707 = (0xd * extract<7:0>(v6814))
  t708 = (0xe * extract<7:0>(v6814))
  t709 = (0xf * extract<7:0>(v6814))
  t710 = (0x10 * extract<7:0>(v6814))
  t711 = (0x11 * extract<7:0>(v6814))
  t712 = (0x12 * extract<7:0>(v6814))
  t713 = (0x13 * extract<7:0>(v6814))
  t714 = (0x14 * extract<7:0>(v6814))
  t715 = (0x15 * extract<7:0>(v6814))
  t716 = (0x16 * extract<7:0>(v6814))
  t717 = (0x17 * extract<7:0>(v6814))
  t718 = (0x18 * extract<7:0>(v6814))
  t719 = (0x19 * extract<7:0>(v6814))
  t720 = (0x1a * extract<7:0>(v6814))
  t721 = (0x1b * extract<7:0>(v6814))
  t722 = (0x1c * extract<7:0>(v6814))
  t723 = (0x1d * extract<7:0>(v6814))
  t724 = (0x1e * extract<7:0>(v6814))
  t725 = (0x1f * extract<7:0>(v6814))
  t726 = (0x20 * extract<7:0>(v6814))
  t727 = (0x21 * extract<7:0>(v6814))
  t728 = (0x22 * extract<7:0>(v6814))
  t729 = (0x23 * extract<7:0>(v6814))
  t730 = (0x24 * extract<7:0>(v6814))
  t731 = (0x25 * extract<7:0>(v6814))
  t732 = (0x26 * extract<7:0>(v6814))
  t733 = (0x27 * extract<7:0>(v6814))
  t734 = (0x28 * extract<7:0>(v6814))
  t735 = (0x29 * extract<7:0>(v6814))
  t736 = (0x2a * extract<7:0>(v6814))
  t737 = (0x2b * extract<7:0>(v6814))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422e1e97: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14296fa0a: mov rbp, rsp
    rbp = v2809;

    // 0x14296fa18: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14296fa20: mov edi, dword ptr [r12 + 0x120]
    rdi = t1;

    // 0x14296fa28: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x14296fa91: mov r12, rax
    r12 = v2943;

    // 0x14296fab8: sub ebx, edi
    rbx = t2;

    // 0x14296faba: add ebx, 0xbfd71f2b
    rbx = t3;

    // 0x14296fac0: shr ebx, 0x1f
    rbx = t4;

    // 0x14296fac3: mov r13d, edi
    r13 = t1;

    // 0x14296fac6: shr r13d, 0x1f
    r13 = t5;

    // 0x14296fad4: mov r10, rdi
    r10 = v2845;

    // 0x14296fad7: xor r10, r9
    r10 = t6;

    // 0x14296fada: imul r10, r9
    r10 = t7;

    // 0x14296fade: mov rcx, r10
    rcx = v3048;

    // 0x14296fae1: shr rcx, 0x3c
    rcx = t8;

    // 0x14296fae5: mov r8, r10
    r8 = v3048;

    // 0x14296fae8: shr r8, 0x20
    r8 = t9;

    // 0x14296faec: shr r8, cl
    r8 = t10;

    // 0x14296faef: mov esi, r13d
    rsi = t5;

    // 0x14296faf2: and sil, bl
    rsi = t11;

    // 0x14296faf5: xor sil, bl
    rsi = t12;

    // 0x14296faf8: xor r8, r10
    r8 = t13;

    // 0x14296fafb: imul r8, r9
    r8 = t14;

    // 0x14296fb09: mov r11, rdi
    r11 = v2845;

    // 0x14296fb0c: xor r11, r9
    r11 = t15;

    // 0x14296fb0f: imul r11, r9
    r11 = t16;

    // 0x14296fb13: mov rcx, r11
    rcx = v3115;

    // 0x14296fb16: shr rcx, 0x3c
    rcx = t17;

    // 0x14296fb1a: mov r10, r11
    r10 = v3115;

    // 0x14296fb1d: shr r10, 0x20
    r10 = t18;

    // 0x14296fb21: shr r10, cl
    r10 = t19;

    // 0x14296fb24: xor r10, r11
    r10 = t20;

    // 0x14296fb27: imul r10, r9
    r10 = t21;

    // 0x14296fb2b: xor r10, r8
    r10 = t22;

    // 0x14296fb38: mov rbx, rdi
    rbx = v2845;

    // 0x14296fb3b: xor rbx, r11
    rbx = t23;

    // 0x14296fb3e: imul rbx, r11
    rbx = t24;

    // 0x14296fb42: mov rcx, rbx
    rcx = v3173;

    // 0x14296fb45: shr rcx, 0x3c
    rcx = t25;

    // 0x14296fb49: mov r9, rbx
    r9 = v3173;

    // 0x14296fb4c: shr r9, 0x20
    r9 = t26;

    // 0x14296fb50: shr r9, cl
    r9 = t27;

    // 0x14296fb5d: xor r14, r10
    r14 = t28;

    // 0x14296fb60: xor r9, rbx
    r9 = t29;

    // 0x14296fb63: imul r9, r11
    r9 = t30;

    // 0x14296fb67: xor r9, r8
    r9 = t31;

    // 0x14296fb74: xor rdi, r10
    rdi = t32;

    // 0x14296fb77: imul rdi, r10
    rdi = t33;

    // 0x14296fb7b: mov rcx, rdi
    rcx = v3238;

    // 0x14296fb7e: shr rcx, 0x3c
    rcx = t34;

    // 0x14296fb82: mov r11, rdi
    r11 = v3238;

    // 0x14296fb85: shr r11, 0x20
    r11 = t35;

    // 0x14296fb89: shr r11, cl
    r11 = t36;

    // 0x14296fb96: xor rcx, r9
    rcx = t37;

    // 0x14296fb99: or rcx, r14
    rcx = t38;

    // 0x14296fb9c: xor r11, rdi
    r11 = t39;

    // 0x14296fb9f: imul r11, r10
    r11 = t40;

    // 0x14296fba3: mov rax, qword ptr [rbp - 0x10]
    rax = v2673;

    // 0x14296fba7: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x14296fbae: imul r12, r15
    r12 = v2951;

    // 0x14296fbb6: xor sil, 1
    rsi = t41;

    // 0x14296fbba: xor r11, r8
    r11 = t42;

    // 0x14296fbc7: xor rdi, r11
    rdi = t43;

    // 0x14296fbca: or rdi, rcx
    rdi = t44;

    // 0x14296fbcd: setne bl
    rbx = t45;

    // 0x14296fbda: mov r8, rdx
    r8 = v3296;

    // 0x14296fbdd: xor r8, rdi
    r8 = t46;

    // 0x14296fbe0: imul r8, rdi
    r8 = t47;

    // 0x14296fbe4: mov rcx, r8
    rcx = v3356;

    // 0x14296fbe7: shr rcx, 0x3c
    rcx = t48;

    // 0x14296fbeb: mov r9, r8
    r9 = v3356;

    // 0x14296fbee: shr r9, 0x20
    r9 = t49;

    // 0x14296fbf2: shr r9, cl
    r9 = t50;

    // 0x14296fbf5: xor r9, r8
    r9 = t51;

    // 0x14296fbf8: imul r9, rdi
    r9 = t52;

    // 0x14296fbfc: mov r10, r9
    r10 = v3392;

    // 0x14296fc09: mov r8, rdx
    r8 = v3296;

    // 0x14296fc0c: xor r8, rdi
    r8 = t53;

    // 0x14296fc0f: imul r8, rdi
    r8 = t54;

    // 0x14296fc13: mov rcx, r8
    rcx = v3409;

    // 0x14296fc16: shr rcx, 0x3c
    rcx = t55;

    // 0x14296fc1a: mov r9, r8
    r9 = v3409;

    // 0x14296fc1d: shr r9, 0x20
    r9 = t56;

    // 0x14296fc21: shr r9, cl
    r9 = t57;

    // 0x14296fc24: xor r9, r8
    r9 = t58;

    // 0x14296fc27: imul r9, rdi
    r9 = t59;

    // 0x14296fc2b: xor r9, r10
    r9 = t60;

    // 0x14296fc2e: mov r11, r10
    r11 = v3396;

    // 0x14296fc3b: xor rdi, r9
    rdi = t61;

    // 0x14296fc48: mov r9, rdx
    r9 = v3296;

    // 0x14296fc4b: xor r9, r8
    r9 = t62;

    // 0x14296fc4e: imul r9, r8
    r9 = t63;

    // 0x14296fc52: mov rcx, r9
    rcx = v3478;

    // 0x14296fc55: shr rcx, 0x3c
    rcx = t64;

    // 0x14296fc59: mov r10, r9
    r10 = v3478;

    // 0x14296fc5c: shr r10, 0x20
    r10 = t65;

    // 0x14296fc60: shr r10, cl
    r10 = t66;

    // 0x14296fc63: xor r10, r9
    r10 = t67;

    // 0x14296fc66: imul r10, r8
    r10 = t68;

    // 0x14296fc6a: xor r10, r11
    r10 = t69;

    // 0x14296fc7b: xor rcx, r10
    rcx = t70;

    // 0x14296fc7e: and bl, sil
    rbx = t71;

    // 0x14296fc81: and r13b, bl
    r13 = t72;

    // 0x14296fc84: xor r13b, bl
    r13 = t73;

    // 0x14296fc89: or rcx, rdi
    rcx = t74;

    // 0x14296fc8c: sete sil
    rsi = t75;

    // 0x14296fc9a: mov r8, rdx
    r8 = v3296;

    // 0x14296fc9d: xor r8, rdi
    r8 = t76;

    // 0x14296fca0: imul r8, rdi
    r8 = t77;

    // 0x14296fca4: mov rcx, r8
    rcx = v3593;

    // 0x14296fca7: shr rcx, 0x3c
    rcx = t78;

    // 0x14296fcab: mov r9, r8
    r9 = v3593;

    // 0x14296fcae: shr r9, 0x20
    r9 = t79;

    // 0x14296fcb2: shr r9, cl
    r9 = t80;

    // 0x14296fcb5: xor r9, r8
    r9 = t81;

    // 0x14296fcb8: imul r9, rdi
    r9 = t82;

    // 0x14296fcbc: xor r9, r11
    r9 = t83;

    // 0x14296fcd1: sete al
    rax = t84;

    // 0x14296fcd4: and eax, esi
    rax = t85;

    // 0x14296fce6: mov r15, qword ptr [rbp - 0x80]
    r15 = v2847;

    // 0x14296fcfb: mov r9, rdx
    r9 = v3296;

    // 0x14296fcfe: xor r9, r8
    r9 = t86;

    // 0x14296fd01: imul r9, r8
    r9 = t87;

    // 0x14296fd05: mov rcx, r9
    rcx = v3705;

    // 0x14296fd08: shr rcx, 0x3c
    rcx = t88;

    // 0x14296fd0c: mov rsi, r9
    rsi = v3705;

    // 0x14296fd0f: shr rsi, 0x20
    rsi = t89;

    // 0x14296fd13: shr rsi, cl
    rsi = t90;

    // 0x14296fd20: mov rbx, rdx
    rbx = v3296;

    // 0x14296fd23: xor rbx, r10
    rbx = t91;

    // 0x14296fd26: imul rbx, r10
    rbx = t92;

    // 0x14296fd2a: mov rcx, rbx
    rcx = v3745;

    // 0x14296fd2d: shr rcx, 0x3c
    rcx = t93;

    // 0x14296fd31: mov r11, rbx
    r11 = v3745;

    // 0x14296fd34: shr r11, 0x20
    r11 = t94;

    // 0x14296fd38: shr r11, cl
    r11 = t95;

    // 0x14296fd3b: xor rsi, r9
    rsi = t96;

    // 0x14296fd3e: imul rsi, r8
    rsi = t97;

    // 0x14296fd42: xor r11, rbx
    r11 = t98;

    // 0x14296fd45: imul r11, r10
    r11 = t99;

    // 0x14296fd49: xor rsi, r11
    rsi = t100;

    // 0x14296fd56: xor r8, rsi
    r8 = t101;

    // 0x14296fd63: mov r9, rdx
    r9 = v3296;

    // 0x14296fd66: xor r9, rsi
    r9 = t102;

    // 0x14296fd69: imul r9, rsi
    r9 = t103;

    // 0x14296fd6d: mov rcx, r9
    rcx = v3823;

    // 0x14296fd70: shr rcx, 0x3c
    rcx = t104;

    // 0x14296fd74: mov r10, r9
    r10 = v3823;

    // 0x14296fd77: shr r10, 0x20
    r10 = t105;

    // 0x14296fd7b: shr r10, cl
    r10 = t106;

    // 0x14296fd7e: xor r10, r9
    r10 = t107;

    // 0x14296fd81: imul r10, rsi
    r10 = t108;

    // 0x14296fd85: xor r10, r11
    r10 = t109;

    // 0x14296fd88: mov r14, r11
    r14 = v3792;

    // 0x14296fd99: xor rcx, r10
    rcx = t110;

    // 0x14296fda6: mov rax, qword ptr [rbp - 0x10]
    rax = v2673;

    // 0x14296fdbd: or rcx, r8
    rcx = t111;

    // 0x14296fdc0: sete bl
    rbx = t112;

    // 0x14296fdcd: mov r9, rdx
    r9 = v3296;

    // 0x14296fdd0: xor r9, r8
    r9 = t113;

    // 0x14296fdd3: imul r9, r8
    r9 = t114;

    // 0x14296fdd7: mov rcx, r9
    rcx = v3963;

    // 0x14296fdda: shr rcx, 0x3c
    rcx = t115;

    // 0x14296fdde: mov r10, r9
    r10 = v3963;

    // 0x14296fde1: shr r10, 0x20
    r10 = t116;

    // 0x14296fde5: shr r10, cl
    r10 = t117;

    // 0x14296fde8: and bl, dil
    rbx = t118;

    // 0x14296fdeb: xor r10, r9
    r10 = t119;

    // 0x14296fdee: imul r10, r8
    r10 = t120;

    // 0x14296fdf2: xor r10, r14
    r10 = t121;

    // 0x14296fe07: sete dil
    rdi = t122;

    // 0x14296fe0b: movzx ecx, bl
    rcx = t123;

    // 0x14296fe0e: and edi, ecx
    rdi = t124;

    // 0x14296fe10: mov r14, rdi
    r14 = v4036;

    // 0x14296fe1d: mov rsi, rdx
    rsi = v3296;

    // 0x14296fe20: mov r9, rdx
    r9 = v3296;

    // 0x14296fe23: xor r9, r8
    r9 = t125;

    // 0x14296fe26: imul r9, r8
    r9 = t126;

    // 0x14296fe2a: mov rcx, r9
    rcx = v4058;

    // 0x14296fe2d: shr rcx, 0x3c
    rcx = t127;

    // 0x14296fe31: mov rdi, r9
    rdi = v4058;

    // 0x14296fe34: shr rdi, 0x20
    rdi = t128;

    // 0x14296fe38: shr rdi, cl
    rdi = t129;

    // 0x14296fe3b: xor rdi, r9
    rdi = t130;

    // 0x14296fe48: mov r10, rdx
    r10 = v3296;

    // 0x14296fe4b: xor r10, r9
    r10 = t131;

    // 0x14296fe4e: imul r10, r9
    r10 = t132;

    // 0x14296fe52: mov rcx, r10
    rcx = v4105;

    // 0x14296fe55: shr rcx, 0x3c
    rcx = t133;

    // 0x14296fe59: mov rdx, r10
    rdx = v4105;

    // 0x14296fe5c: shr rdx, 0x20
    rdx = t134;

    // 0x14296fe60: shr rdx, cl
    rdx = t135;

    // 0x14296fe63: imul rdi, r8
    rdi = t136;

    // 0x14296fe67: xor rdx, r10
    rdx = t137;

    // 0x14296fe6a: imul rdx, r9
    rdx = t138;

    // 0x14296fe6e: xor rdi, rdx
    rdi = t139;

    // 0x14296fe7b: mov r9, rsi
    r9 = v4047;

    // 0x14296fe85: xor r9, r8
    r9 = t140;

    // 0x14296fe88: imul r9, r8
    r9 = t141;

    // 0x14296fe8c: mov rcx, r9
    rcx = v4178;

    // 0x14296fe8f: shr rcx, 0x3c
    rcx = t142;

    // 0x14296fe93: mov r10, r9
    r10 = v4178;

    // 0x14296fe96: shr r10, 0x20
    r10 = t143;

    // 0x14296fe9a: shr r10, cl
    r10 = t144;

    // 0x14296fea7: xor rcx, rdi
    rcx = t145;

    // 0x14296feaa: xor r10, r9
    r10 = t146;

    // 0x14296fead: imul r10, r8
    r10 = t147;

    // 0x14296feb1: xor r10, rdx
    r10 = t148;

    // 0x14296fec5: xor rdi, r10
    rdi = t149;

    // 0x14296fec8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2880;

    // 0x14296fed2: or rdi, rcx
    rdi = t150;

    // 0x14296fed5: sete dil
    rdi = t151;

    // 0x14296fee3: xor rsi, r8
    rsi = t152;

    // 0x14296fee6: imul rsi, r8
    rsi = t153;

    // 0x14296feea: mov rcx, rsi
    rcx = v4283;

    // 0x14296feed: shr rcx, 0x3c
    rcx = t154;

    // 0x14296fef1: mov r10, rsi
    r10 = v4283;

    // 0x14296fef4: shr r10, 0x20
    r10 = t155;

    // 0x14296fef8: shr r10, cl
    r10 = t156;

    // 0x14296fefb: xor r10, rsi
    r10 = t157;

    // 0x14296fefe: imul r10, r8
    r10 = t158;

    // 0x14296ff02: and dil, r9b
    rdi = t159;

    // 0x14296ff05: xor r10, rdx
    r10 = t160;

    // 0x14296ff1b: sete r8b
    r8 = t161;

    // 0x14296ff1f: movzx ecx, dil
    rcx = t162;

    // 0x14296ff23: and r8d, ecx
    r8 = t163;

    // 0x14296ff2a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3655;

    // 0x14296ff2e: or rdi, r12
    rdi = t164;

    // 0x14296ff47: or rcx, rax
    rcx = v4407;

    // 0x14296ff4a: or rcx, rdi
    rcx = t165;

    // 0x14296ff4d: mov rsi, r8
    rsi = v4356;

    // 0x14296ff50: or rsi, r14
    rsi = t166;

    // 0x14296ff53: mov r10, r14
    r10 = v4043;

    // 0x14296ff5a: or rsi, rcx
    rsi = t167;

    // 0x14296ff5d: movzx r14d, r13b
    r14 = t168;

    // 0x14296ff61: mov eax, r14d
    rax = t168;

    // 0x14296ff64: xor al, 1
    rax = t169;

    // 0x14296ff66: movzx eax, al
    rax = t170;

    // 0x14296ff70: or rsi, rax
    rsi = t171;

    // 0x14296ff7d: imul rax, rsi
    rax = t172;

    // 0x14296ff8b: add rcx, rax
    rcx = t173;

    // 0x14296ff8e: mov rdx, rcx
    rdx = v4506;

    // 0x14296ff9b: imul rax, rsi
    rax = t174;

    // 0x14296ffa9: add rdi, rax
    rdi = t175;

    // 0x14296ffb6: imul rax, rsi
    rax = t176;

    // 0x14296ffc4: add rcx, rax
    rcx = t177;

    // 0x14296ffc7: mov r13, qword ptr [rbp - 0x10]
    r13 = v2673;

    // 0x14296ffcb: imul rdx, qword ptr [r13 + 0x50]
    rdx = t178;

    // 0x14296ffd7: imul rdi, qword ptr [r13 + 0x88]
    rdi = t179;

    // 0x14296ffe6: imul rcx, qword ptr [r13 + 0x150]
    rcx = t180;

    // 0x14296fff5: mov rax, r14
    rax = v4465;

    // 0x142970002: imul rax, r12
    rax = t181;

    // 0x142970006: add rax, qword ptr [r13 + 0xc0]
    rax = t182;

    // 0x142970014: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x14297001c: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x142970027: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x142970032: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x142970040: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x14297004e: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x14297005c: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x14297006a: mov rax, qword ptr [r13 + 0x198]
    rax = v2729;

    // 0x142970078: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x142970086: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x142970094: mov rax, qword ptr [rbp - 0x90]
    rax = v2973;

    // 0x1429700a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3298;

    // 0x1429700b7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2914;

    // 0x1429700e5: imul rcx, r9
    rcx = v4790;

    // 0x14297010a: imul rcx, r9
    rcx = v4851;

    // 0x142970152: imul rcx, r9
    rcx = v4903;

    // 0x142970156: imul rsi, r9
    rsi = v4930;

    // 0x142970162: mov rcx, r14
    rcx = v4465;

    // 0x14297016f: imul rcx, rsi
    rcx = t183;

    // 0x142970182: mov rax, r14
    rax = v4465;

    // 0x142970185: imul r12, r14
    r12 = t184;

    // 0x142970193: imul rcx, r14
    rcx = t185;

    // 0x1429701a5: imul r14, rax
    r14 = t186;

    // 0x1429701a9: mov rdi, rax
    rdi = v4996;

    // 0x1429701b6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4047;

    // 0x1429701bd: mov rdx, r11
    rdx = v5029;

    // 0x1429701c0: xor rdx, rax
    rdx = t187;

    // 0x1429701c3: imul rdx, rax
    rdx = t188;

    // 0x1429701c7: mov rcx, rdx
    rcx = v5040;

    // 0x1429701ca: shr rcx, 0x3c
    rcx = t189;

    // 0x1429701ce: mov r13, rdx
    r13 = v5040;

    // 0x1429701d1: shr r13, 0x20
    r13 = t190;

    // 0x1429701d5: shr r13, cl
    r13 = t191;

    // 0x1429701d8: imul rsi, rdi
    rsi = t192;

    // 0x1429701e0: xor r13, rdx
    r13 = t193;

    // 0x1429701e3: imul r13, rax
    r13 = t194;

    // 0x1429701e7: xor r13, qword ptr [rbp - 0x58]
    r13 = t195;

    // 0x1429701f5: mov rdx, r11
    rdx = v5029;

    // 0x1429701f8: xor rdx, rax
    rdx = t196;

    // 0x1429701fb: imul rdx, rax
    rdx = t197;

    // 0x1429701ff: mov rcx, rdx
    rcx = v5113;

    // 0x142970202: shr rcx, 0x3c
    rcx = t198;

    // 0x142970206: mov rbx, rdx
    rbx = v5113;

    // 0x142970209: shr rbx, 0x20
    rbx = t199;

    // 0x14297020d: shr rbx, cl
    rbx = t200;

    // 0x142970210: xor rbx, rdx
    rbx = t201;

    // 0x142970213: imul rbx, rax
    rbx = t202;

    // 0x142970217: xor rbx, qword ptr [rbp - 0x50]
    rbx = t203;

    // 0x142970225: add r8, r13
    r8 = t204;

    // 0x142970228: add r8, r12
    r8 = t205;

    // 0x14297022b: imul r8, qword ptr [rbp - 0x28]
    r8 = t206;

    // 0x142970230: sub r12, r8
    r12 = t207;

    // 0x14297023d: add rdi, r12
    rdi = t208;

    // 0x142970240: imul rdi, qword ptr [rbp - 0x60]
    rdi = v5192;

    // 0x142970245: mov rsi, r12
    rsi = v5182;

    // 0x142970248: sub rsi, rdi
    rsi = t209;

    // 0x142970255: add r9, rsi
    r9 = t210;

    // 0x14297025d: lea rcx, [r12 + rbx]
    rcx = t211;

    // 0x142970261: sub rcx, rdi
    rcx = t212;

    // 0x142970264: sub rcx, r9
    rcx = v5230;

    // 0x142970271: add rdx, rcx
    rdx = t213;

    // 0x142970274: imul rdx, r10
    rdx = t214;

    // 0x142970278: lea r10, [r9 + rdx]
    r10 = v5256;

    // 0x14297027c: sub rsi, r10
    rsi = t215;

    // 0x142970289: mov rax, r11
    rax = v5029;

    // 0x14297028c: xor rax, r15
    rax = t216;

    // 0x14297028f: imul rax, r15
    rax = t217;

    // 0x142970293: mov rcx, rax
    rcx = v5281;

    // 0x142970296: shr rcx, 0x3c
    rcx = t218;

    // 0x14297029a: mov r11, rax
    r11 = v5281;

    // 0x14297029d: shr r11, 0x20
    r11 = t219;

    // 0x1429702a1: shr r11, cl
    r11 = t220;

    // 0x1429702ae: add rcx, rsi
    rcx = t221;

    // 0x1429702b1: xor r11, rax
    r11 = t222;

    // 0x1429702b4: imul r11, r15
    r11 = t223;

    // 0x1429702b8: xor r11, qword ptr [rbp - 0xd8]
    r11 = t224;

    // 0x1429702c3: add r12, r11
    r12 = t225;

    // 0x1429702c6: sub r12, rdi
    r12 = t226;

    // 0x1429702c9: sub r12, r9
    r12 = v5357;

    // 0x1429702cc: sub r12, rdx
    r12 = t227;

    // 0x1429702cf: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5312;

    // 0x1429702d4: sub r12, rcx
    r12 = t228;

    // 0x1429702e1: add rax, r12
    rax = t229;

    // 0x1429702e4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4963;

    // 0x1429702e8: add rsi, qword ptr [rbp - 0x68]
    rsi = t230;

    // 0x1429702ec: add rsi, r8
    rsi = t231;

    // 0x1429702ef: add rsi, rdi
    rsi = t232;

    // 0x1429702f2: add rsi, r10
    rsi = t233;

    // 0x1429702f5: add rsi, rcx
    rsi = t234;

    // 0x142970302: add rdx, rsi
    rdx = t235;

    // 0x142970305: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4356;

    // 0x142970309: imul rax, rcx
    rax = t236;

    // 0x14297030d: add rdx, rax
    rdx = t237;

    // 0x142970310: mov r8, rdx
    r8 = v5461;

    // 0x142970317: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2847;

    // 0x142970322: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4635;

    // 0x142970329: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4687;

    // 0x142970330: sub rdx, rsi
    rdx = t238;

    // 0x142970339: or rax, rcx
    rax = v5455;

    // 0x14297033c: imul rdx, rax
    rdx = t239;

    // 0x142970340: add rdx, rsi
    rdx = t240;

    // 0x142970343: mov r15, qword ptr [rbp - 0x10]
    r15 = v2673;

    // 0x14297035b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4648;

    // 0x142970362: sub rsi, rcx
    rsi = t241;

    // 0x14297036f: add rdx, rsi
    rdx = t242;

    // 0x14297037f: imul rdx, rax
    rdx = t243;

    // 0x142970383: add rsi, rdx
    rsi = t244;

    // 0x14297038a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4550;

    // 0x142970395: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4565;

    // 0x1429703a3: mov rcx, rdi
    rcx = v5482;

    // 0x1429703ac: mov rdx, rcx
    rdx = v5656;

    // 0x1429703af: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4661;

    // 0x1429703b6: mov rcx, rsi
    rcx = v5666;

    // 0x1429703b9: and rcx, 0xffffffffffffff00
    rcx = t245;

    // 0x1429703c3: or rdx, rcx
    rdx = t246;

    // 0x1429703c6: sub rsi, rdx
    rsi = t247;

    // 0x1429703c9: imul rsi, rax
    rsi = t248;

    // 0x1429703cd: add rsi, rdx
    rsi = t249;

    // 0x1429703d7: mov r10, qword ptr [rbp - 0x70]
    r10 = v3916;

    // 0x1429703e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3655;

    // 0x1429703e7: mov rax, r9
    rax = v5737;

    // 0x1429703ea: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4674;

    // 0x142970411: mov rsi, rcx
    rsi = v5749;

    // 0x142970414: sub rsi, rdi
    rsi = v5759;

    // 0x142970417: mov r8, qword ptr [rbp - 0x90]
    r8 = v2973;

    // 0x14297041e: sub r8, rdi
    r8 = v5769;

    // 0x142970421: add rax, rdi
    rax = v5741;

    // 0x142970424: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4713;

    // 0x142970432: add rdi, r11
    rdi = v5787;

    // 0x14297043c: add rsi, rdx
    rsi = v5816;

    // 0x14297043f: mov rdi, r8
    rdi = v5771;

    // 0x142970442: add rdi, rcx
    rdi = v5828;

    // 0x142970445: mov r8, qword ptr [rbp - 0x60]
    r8 = v3894;

    // 0x142970449: imul rsi, r8
    rsi = v5820;

    // 0x142970453: add rax, rsi
    rax = v5840;

    // 0x142970456: mov r12, qword ptr [rbp - 0x78]
    r12 = v4043;

    // 0x14297045a: or r12, qword ptr [rbp - 0x18]
    r12 = v5868;

    // 0x14297045e: mov rdx, rcx
    rdx = v5844;

    // 0x142970461: imul rdx, r12
    rdx = t250;

    // 0x142970465: sub rdi, rdx
    rdi = t251;

    // 0x142970468: sub rcx, rdx
    rcx = t252;

    // 0x14297046b: add rax, rdx
    rax = t253;

    // 0x14297046e: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5883;

    // 0x142970473: sub rcx, rdi
    rcx = t254;

    // 0x142970476: add rax, rdi
    rax = t255;

    // 0x142970479: imul rcx, qword ptr [rbp - 0x38]
    rcx = t256;

    // 0x14297047e: add rax, rcx
    rax = t257;

    // 0x142970488: mov rax, qword ptr [rbp - 0xe0]
    rax = v4580;

    // 0x1429704a4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4047;

    // 0x1429704ab: imul rcx, rsi
    rcx = t258;

    // 0x1429704af: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4376;

    // 0x1429704b6: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4478;

    // 0x1429704bd: or r11, rdx
    r11 = t259;

    // 0x1429704c0: imul r11, rsi
    r11 = t260;

    // 0x1429704ce: mov rdi, r11
    rdi = v5984;

    // 0x1429704d1: imul rdi, r10
    rdi = t261;

    // 0x1429704d5: add rdi, rcx
    rdi = t262;

    // 0x1429704d8: imul r11, rax
    r11 = t263;

    // 0x1429704e6: imul rax, rsi
    rax = t264;

    // 0x1429704ea: imul rsi, r10
    rsi = t265;

    // 0x1429704ee: add rax, r11
    rax = t266;

    // 0x1429704f1: add rsi, r11
    rsi = t267;

    // 0x1429704fe: add r10, r13
    r10 = t268;

    // 0x142970501: add r10, r14
    r10 = t269;

    // 0x142970504: imul r10, r9
    r10 = t270;

    // 0x142970508: sub r14, r10
    r14 = t271;

    // 0x142970515: add r11, r14
    r11 = t272;

    // 0x142970518: imul r11, r8
    r11 = v6066;

    // 0x14297051c: mov rcx, r14
    rcx = v6056;

    // 0x14297051f: sub rcx, qword ptr [rbp - 0x68]
    rcx = t273;

    // 0x142970523: sub rcx, r11
    rcx = t274;

    // 0x142970530: add r15, rcx
    r15 = t275;

    // 0x142970533: add r14, rbx
    r14 = t276;

    // 0x142970536: mov rbx, r15
    rbx = v6098;

    // 0x142970539: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4394;

    // 0x142970541: sub r14, r11
    r14 = t277;

    // 0x142970544: sub r14, rbx
    r14 = v6122;

    // 0x142970551: add r13, r14
    r13 = t278;

    // 0x14297055e: mov r9, qword ptr [rbp - 0x20]
    r9 = v5069;

    // 0x142970562: add r8, r9
    r8 = t279;

    // 0x142970565: imul r8, rdx
    r8 = t280;

    // 0x142970569: mov rdx, rax
    rdx = v6018;

    // 0x142970570: sub r9, r8
    r9 = t281;

    // 0x14297057d: add r14, r9
    r14 = t282;

    // 0x142970588: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4043;

    // 0x14297058c: imul r13, rcx
    r13 = t283;

    // 0x142970590: sub r9, r14
    r9 = v6170;

    // 0x1429705a1: add r14, r9
    r14 = t284;

    // 0x1429705a4: imul r14, rcx
    r14 = t285;

    // 0x1429705a8: or rcx, qword ptr [rbp - 0x30]
    rcx = t286;

    // 0x1429705ac: sub rsi, rdx
    rsi = v6026;

    // 0x1429705af: imul rsi, rcx
    rsi = t287;

    // 0x1429705b3: add rdi, rdx
    rdi = v5996;

    // 0x1429705b6: sub rax, rdx
    rax = v6018;

    // 0x1429705b9: add rdi, rsi
    rdi = t288;

    // 0x1429705bc: sub rax, rsi
    rax = t289;

    // 0x1429705bf: imul rax, qword ptr [rbp - 0x38]
    rax = t290;

    // 0x1429705c4: add rax, rdi
    rax = t291;

    // 0x1429705c7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1429705d2: mov rax, qword ptr [rbp - 0x28]
    rax = v3655;

    // 0x1429705d6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4700;

    // 0x1429705dd: imul rax, rdx
    rax = t292;

    // 0x1429705eb: imul rcx, rax
    rcx = t293;

    // 0x1429705ef: mov rsi, rcx
    rsi = v6328;

    // 0x1429705f2: sub rsi, rdx
    rsi = t294;

    // 0x1429705ff: imul rax, rdi
    rax = t295;

    // 0x142970603: add rax, rdx
    rax = t296;

    // 0x142970606: mov r9, qword ptr [rbp - 0x100]
    r9 = v4726;

    // 0x14297060d: sub rdx, r9
    rdx = t297;

    // 0x142970615: add rdx, r9
    rdx = v6356;

    // 0x14297061f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4739;

    // 0x142970626: add rdx, rsi
    rdx = t298;

    // 0x142970629: add rdi, rsi
    rdi = t299;

    // 0x14297062c: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6399;

    // 0x142970631: sub rcx, rdi
    rcx = t300;

    // 0x142970634: mov rsi, rdx
    rsi = v6391;

    // 0x142970637: sub rsi, rdi
    rsi = t301;

    // 0x14297063a: add rax, rdi
    rax = t302;

    // 0x14297063d: imul r12, rcx
    r12 = t303;

    // 0x142970641: sub rsi, r12
    rsi = t304;

    // 0x142970644: sub rcx, r12
    rcx = t305;

    // 0x142970647: add rax, r12
    rax = t306;

    // 0x14297064a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4407;

    // 0x14297064e: imul rsi, rdx
    rsi = v6441;

    // 0x142970652: sub rcx, rsi
    rcx = t307;

    // 0x142970655: add rax, rsi
    rax = t308;

    // 0x142970658: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4356;

    // 0x14297065c: imul rcx, rdi
    rcx = t309;

    // 0x142970660: add rax, rcx
    rax = t310;

    // 0x142970663: mov r12, qword ptr [rbp - 0x10]
    r12 = v2673;

    // 0x14297066f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4622;

    // 0x142970673: mov rax, qword ptr [rbp - 0x40]
    rax = v5004;

    // 0x142970677: add rax, rsi
    rax = t311;

    // 0x14297067a: add rax, r10
    rax = t312;

    // 0x14297067d: add rax, r11
    rax = t313;

    // 0x142970680: sub r15, rbx
    r15 = v6098;

    // 0x142970683: add rax, rbx
    rax = v6534;

    // 0x142970686: sub r15, r13
    r15 = t314;

    // 0x142970689: add rax, r13
    rax = t315;

    // 0x14297068c: mov rcx, rax
    rcx = v6566;

    // 0x142970699: add rax, rcx
    rax = t316;

    // 0x14297069c: imul r15, rdi
    r15 = t317;

    // 0x1429706a0: add rax, r15
    rax = t318;

    // 0x1429706b5: add rax, qword ptr [rbp - 0x50]
    rax = t319;

    // 0x1429706c6: imul rax, rdi
    rax = t320;

    // 0x1429706ca: add rcx, rax
    rcx = t321;

    // 0x1429706d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6209;

    // 0x1429706d9: sub rcx, r14
    rcx = t322;

    // 0x1429706e6: add rax, rcx
    rax = t323;

    // 0x1429706e9: imul rax, rdx
    rax = v6664;

    // 0x1429706ed: sub rcx, rax
    rcx = t324;

    // 0x1429706fa: add rcx, rdx
    rcx = t325;

    // 0x1429706fd: imul rcx, rdi
    rcx = t326;

    // 0x142970701: add r8, qword ptr [rbp - 0x110]
    r8 = t327;

    // 0x142970708: add r8, qword ptr [rbp - 0x18]
    r8 = v6698;

    // 0x14297070c: add r8, r14
    r8 = t328;

    // 0x14297070f: add r8, rax
    r8 = t329;

    // 0x142970712: add r8, rcx
    r8 = t330;

    // 0x14297071f: add rax, r8
    rax = t331;

    // 0x142970722: add rax, qword ptr [rbp - 0x58]
    rax = t332;

    // 0x14297072d: pop rbp
    rbp = v2057;

    // 0x1403d2c3c: mov rsp, r12
    rsp = v6501;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5527;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5602;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5621;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5634;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5698;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5931;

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
    rbx = v5950;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6297;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6493;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d2c4c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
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
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x1403a6589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422e1ea8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422e1eb6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1422e1ec8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1422e1eda: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x34;
    *(uint8_t*)0x7fff001fefee = 0x1f;
    *(uint8_t*)0x7fff001fefed = 0xb4;
    *(uint8_t*)0x7fff001fefec = 0xa4;
    *(uint8_t*)0x7fff001fefeb = 0x14;
    *(uint8_t*)0x7fff001fefea = 0x2;
    *(uint8_t*)0x7fff001fefe9 = 0x72;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1422e1eef: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xd2;
    *(uint8_t*)0x7fff001feff6 = 0x85;
    *(uint8_t*)0x7fff001feff5 = 0xff;
    *(uint8_t*)0x7fff001feff4 = 0xd;
    *(uint8_t*)0x7fff001feff3 = 0x11;
    *(uint8_t*)0x7fff001feff2 = 0xc5;
    *(uint8_t*)0x7fff001feff1 = 0x13;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14296fa09: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14296fa14: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x14296fa20: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t417;

    // 0x14296fa3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x172386e6d7cef70b;

    // 0x14296fa3d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14296fa4e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x172386e6d7cef70c;

    // 0x14296fa55: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2880;

    // 0x14296fa7d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x14296fa9e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xd2;
    *(uint8_t*)0x7fff001fedb6 = 0x85;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xd;
    *(uint8_t*)0x7fff001fedb3 = 0x11;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0x13;
    *(uint64_t*)0x7fff001fedb0 = v2847;

    // 0x14296faa8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2973;

    // 0x14296fab8: sub ebx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x14296faba: add ebx, 0xbfd71f2b
    *(bytes<0>*)<sym> = t419;

    // 0x14296fac0: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t420;

    // 0x14296fac6: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t421;

    // 0x14296fbb2: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3298;

    // 0x14296fc6d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v3456;

    // 0x14296fcc9: cmp r9, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x14296fcd4: and eax, esi
    *(bytes<0>*)<sym> = t430;

    // 0x14296fcd6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v3655;

    // 0x14296fcea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ae4fc3801322102;

    // 0x14296fd8b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t438;
    *(uint8_t*)0x7fff001fede6 = t439;
    *(uint8_t*)0x7fff001fede5 = t440;
    *(uint8_t*)0x7fff001fede4 = t441;
    *(uint8_t*)0x7fff001fede3 = t442;
    *(uint8_t*)0x7fff001fede2 = t443;
    *(uint8_t*)0x7fff001fede1 = t444;
    *(uint64_t*)0x7fff001fede0 = v3792;

    // 0x14296fda2: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3894;

    // 0x14296fdb3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3916;

    // 0x14296fdff: cmp r10, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x14296fe0b: movzx ecx, bl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x14296fe0e: and edi, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x14296fe7e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t449;
    *(uint8_t*)0x7fff001fedae = t450;
    *(uint8_t*)0x7fff001fedad = t451;
    *(uint8_t*)0x7fff001fedac = t452;
    *(uint8_t*)0x7fff001fedab = t453;
    *(uint8_t*)0x7fff001fedaa = t454;
    *(uint8_t*)0x7fff001feda9 = t455;
    *(uint64_t*)0x7fff001feda8 = v4047;

    // 0x14296feb4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v4145;

    // 0x14296ff12: cmp r10, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x14296ff1f: movzx ecx, dil
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x14296ff23: and r8d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x14296ff26: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t467;
    *(uint8_t*)0x7fff001fedfe = t468;
    *(uint8_t*)0x7fff001fedfd = t469;
    *(uint8_t*)0x7fff001fedfc = t470;
    *(uint8_t*)0x7fff001fedfb = t471;
    *(uint8_t*)0x7fff001fedfa = t472;
    *(uint8_t*)0x7fff001fedf9 = t473;
    *(uint64_t*)0x7fff001fedf8 = v4356;

    // 0x14296ff31: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t474;
    *(uint8_t*)0x7fff001fed46 = t475;
    *(uint8_t*)0x7fff001fed45 = t476;
    *(uint8_t*)0x7fff001fed44 = t477;
    *(uint8_t*)0x7fff001fed43 = t478;
    *(uint8_t*)0x7fff001fed42 = t479;
    *(uint8_t*)0x7fff001fed41 = t480;
    *(uint64_t*)0x7fff001fed40 = v4376;

    // 0x14296ff3c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4394;

    // 0x14296ff43: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4407;

    // 0x14296ff56: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t481;
    *(uint8_t*)0x7fff001fedbe = t482;
    *(uint8_t*)0x7fff001fedbd = t483;
    *(uint8_t*)0x7fff001fedbc = t484;
    *(uint8_t*)0x7fff001fedbb = t485;
    *(uint8_t*)0x7fff001fedba = t486;
    *(uint8_t*)0x7fff001fedb9 = t487;
    *(uint64_t*)0x7fff001fedb8 = v4043;

    // 0x14296ff5d: movzx r14d, r13b
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x14296ff66: movzx eax, al
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x14296ff69: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v4478;

    // 0x14296ffd0: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t499;
    *(uint8_t*)0x7fff001fed66 = t500;
    *(uint8_t*)0x7fff001fed65 = t501;
    *(uint8_t*)0x7fff001fed64 = t502;
    *(uint8_t*)0x7fff001fed63 = t503;
    *(uint8_t*)0x7fff001fed62 = t504;
    *(uint8_t*)0x7fff001fed61 = t505;
    *(uint64_t*)0x7fff001fed60 = v4550;

    // 0x14296ffdf: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t506;
    *(uint8_t*)0x7fff001fed6e = t507;
    *(uint8_t*)0x7fff001fed6d = t508;
    *(uint8_t*)0x7fff001fed6c = t509;
    *(uint8_t*)0x7fff001fed6b = t510;
    *(uint8_t*)0x7fff001fed6a = t511;
    *(uint8_t*)0x7fff001fed69 = t512;
    *(uint64_t*)0x7fff001fed68 = v4565;

    // 0x14296ffee: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t513;
    *(uint8_t*)0x7fff001fed56 = t514;
    *(uint8_t*)0x7fff001fed55 = t515;
    *(uint8_t*)0x7fff001fed54 = t516;
    *(uint8_t*)0x7fff001fed53 = t517;
    *(uint8_t*)0x7fff001fed52 = t518;
    *(uint8_t*)0x7fff001fed51 = t519;
    *(uint64_t*)0x7fff001fed50 = v4580;

    // 0x14297000d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t520;
    *(uint8_t*)0x7fff001fed26 = t521;
    *(uint8_t*)0x7fff001fed25 = t522;
    *(uint8_t*)0x7fff001fed24 = t523;
    *(uint8_t*)0x7fff001fed23 = t524;
    *(uint8_t*)0x7fff001fed22 = t525;
    *(uint8_t*)0x7fff001fed21 = t526;
    *(uint64_t*)0x7fff001fed20 = v4603;

    // 0x142970018: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xbc;
    *(uint8_t*)0x7fff001fedce = 0xc9;
    *(uint8_t*)0x7fff001fedcd = 0xc0;
    *(uint8_t*)0x7fff001fedcc = 0x4b;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0x4;
    *(uint8_t*)0x7fff001fedc9 = 0xa3;
    *(uint64_t*)0x7fff001fedc8 = v4622;

    // 0x142970020: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t527;
    *(uint8_t*)0x7fff001fed96 = t528;
    *(uint8_t*)0x7fff001fed95 = t529;
    *(uint8_t*)0x7fff001fed94 = t530;
    *(uint8_t*)0x7fff001fed93 = t531;
    *(uint8_t*)0x7fff001fed92 = t532;
    *(uint8_t*)0x7fff001fed91 = t533;
    *(uint64_t*)0x7fff001fed90 = v4635;

    // 0x14297002b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t534;
    *(uint8_t*)0x7fff001fed8e = t535;
    *(uint8_t*)0x7fff001fed8d = t536;
    *(uint8_t*)0x7fff001fed8c = t537;
    *(uint8_t*)0x7fff001fed8b = t538;
    *(uint8_t*)0x7fff001fed8a = t539;
    *(uint8_t*)0x7fff001fed89 = t540;
    *(uint64_t*)0x7fff001fed88 = v4648;

    // 0x142970039: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t541;
    *(uint8_t*)0x7fff001fed86 = t542;
    *(uint8_t*)0x7fff001fed85 = t543;
    *(uint8_t*)0x7fff001fed84 = t544;
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint64_t*)0x7fff001fed80 = v4661;

    // 0x142970047: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4674;

    // 0x142970055: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t548;
    *(uint8_t*)0x7fff001fed9e = t549;
    *(uint8_t*)0x7fff001fed9d = t550;
    *(uint8_t*)0x7fff001fed9c = t551;
    *(uint8_t*)0x7fff001fed9b = t552;
    *(uint8_t*)0x7fff001fed9a = t553;
    *(uint8_t*)0x7fff001fed99 = t554;
    *(uint64_t*)0x7fff001fed98 = v4687;

    // 0x142970063: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t555;
    *(uint8_t*)0x7fff001fed3e = t556;
    *(uint8_t*)0x7fff001fed3d = t557;
    *(uint8_t*)0x7fff001fed3c = t558;
    *(uint8_t*)0x7fff001fed3b = t559;
    *(uint8_t*)0x7fff001fed3a = t560;
    *(uint8_t*)0x7fff001fed39 = t561;
    *(uint64_t*)0x7fff001fed38 = v4700;

    // 0x142970071: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x93;
    *(uint8_t*)0x7fff001fed76 = 0xcb;
    *(uint8_t*)0x7fff001fed75 = 0x79;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0x49;
    *(uint8_t*)0x7fff001fed72 = 0x31;
    *(uint8_t*)0x7fff001fed71 = 0x7e;
    *(uint64_t*)0x7fff001fed70 = v4713;

    // 0x14297007f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf0;
    *(uint8_t*)0x7fff001fed36 = 0x41;
    *(uint8_t*)0x7fff001fed35 = 0x15;
    *(uint8_t*)0x7fff001fed34 = 0x9d;
    *(uint8_t*)0x7fff001fed33 = 0x2f;
    *(uint8_t*)0x7fff001fed32 = 0x61;
    *(uint8_t*)0x7fff001fed31 = 0x7e;
    *(uint64_t*)0x7fff001fed30 = v4726;

    // 0x14297008d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t562;
    *(uint8_t*)0x7fff001fed2e = t563;
    *(uint8_t*)0x7fff001fed2d = t564;
    *(uint8_t*)0x7fff001fed2c = t565;
    *(uint8_t*)0x7fff001fed2b = t566;
    *(uint8_t*)0x7fff001fed2a = t567;
    *(uint8_t*)0x7fff001fed29 = t568;
    *(uint64_t*)0x7fff001fed28 = v4739;

    // 0x1429700a6: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v4752;

    // 0x1429700e9: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4809;

    // 0x142970115: mov byte ptr [rcx + rdx], al
    *(uint8_t*)0x7fff001ff020 = 0x0;

    // 0x14297015e: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4946;

    // 0x142970173: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t569;
    *(uint8_t*)0x7fff001fedee = t570;
    *(uint8_t*)0x7fff001feded = t571;
    *(uint8_t*)0x7fff001fedec = t572;
    *(uint8_t*)0x7fff001fedeb = t573;
    *(uint8_t*)0x7fff001fedea = t574;
    *(uint8_t*)0x7fff001fede9 = t575;
    *(uint64_t*)0x7fff001fede8 = v4963;

    // 0x142970197: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v5004;

    // 0x1429701dc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t583;
    *(uint8_t*)0x7fff001fee16 = t584;
    *(uint8_t*)0x7fff001fee15 = t585;
    *(uint8_t*)0x7fff001fee14 = t586;
    *(uint8_t*)0x7fff001fee13 = t587;
    *(uint8_t*)0x7fff001fee12 = t588;
    *(uint8_t*)0x7fff001fee11 = t589;
    *(uint64_t*)0x7fff001fee10 = v5069;

    // 0x1429702bf: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t594;
    *(uint8_t*)0x7fff001fede2 = t595;
    *(uint8_t*)0x7fff001fede1 = t596;
    *(uint64_t*)0x7fff001fede0 = v5331;

    // 0x142970313: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v5461;

    // 0x142970347: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v5469;

    // 0x14297034a: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v5527;

    // 0x142970386: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t618;
    *(uint8_t*)0x7fff001fee76 = t619;
    *(uint8_t*)0x7fff001fee75 = t620;
    *(uint8_t*)0x7fff001fee74 = t621;
    *(uint8_t*)0x7fff001fee73 = t622;
    *(uint8_t*)0x7fff001fee72 = t623;
    *(uint8_t*)0x7fff001fee71 = t624;
    *(uint64_t*)0x7fff001fee70 = v5602;

    // 0x142970391: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t625;
    *(uint8_t*)0x7fff001fee96 = t626;
    *(uint8_t*)0x7fff001fee95 = t627;
    *(uint8_t*)0x7fff001fee94 = t628;
    *(uint8_t*)0x7fff001fee93 = t629;
    *(uint8_t*)0x7fff001fee92 = t630;
    *(uint8_t*)0x7fff001fee91 = t631;
    *(uint64_t*)0x7fff001fee90 = v5621;

    // 0x14297039c: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v5634;

    // 0x1429703d0: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v5698;

    // 0x1429703df: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5719;

    // 0x142970481: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t646;
    *(uint8_t*)0x7fff001fef36 = t647;
    *(uint8_t*)0x7fff001fef35 = t648;
    *(uint8_t*)0x7fff001fef34 = t649;
    *(uint8_t*)0x7fff001fef33 = t650;
    *(uint8_t*)0x7fff001fef32 = t651;
    *(uint8_t*)0x7fff001fef31 = t652;
    *(uint64_t*)0x7fff001fef30 = v5931;

    // 0x14297048f: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t653;
    *(uint8_t*)0x7fff001fef96 = t654;
    *(uint8_t*)0x7fff001fef95 = t655;
    *(uint8_t*)0x7fff001fef94 = t656;
    *(uint8_t*)0x7fff001fef93 = t657;
    *(uint8_t*)0x7fff001fef92 = t658;
    *(uint8_t*)0x7fff001fef91 = t659;
    *(uint64_t*)0x7fff001fef90 = v5950;

    // 0x142970584: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6188;

    // 0x142970593: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t660;
    *(uint8_t*)0x7fff001fee16 = t661;
    *(uint8_t*)0x7fff001fee15 = t662;
    *(uint8_t*)0x7fff001fee14 = t663;
    *(uint8_t*)0x7fff001fee13 = t664;
    *(uint8_t*)0x7fff001fee12 = t665;
    *(uint8_t*)0x7fff001fee11 = t666;
    *(uint64_t*)0x7fff001fee10 = v6209;

    // 0x1429705cb: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t667;
    *(uint8_t*)0x7fff001fef9e = t668;
    *(uint8_t*)0x7fff001fef9d = t669;
    *(uint8_t*)0x7fff001fef9c = t670;
    *(uint8_t*)0x7fff001fef9b = t671;
    *(uint8_t*)0x7fff001fef9a = t672;
    *(uint8_t*)0x7fff001fef99 = t673;
    *(uint64_t*)0x7fff001fef98 = v6297;

    // 0x142970667: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t674;
    *(uint8_t*)0x7fff001fefb6 = t675;
    *(uint8_t*)0x7fff001fefb5 = t676;
    *(uint8_t*)0x7fff001fefb4 = t677;
    *(uint8_t*)0x7fff001fefb3 = t678;
    *(uint8_t*)0x7fff001fefb2 = t679;
    *(uint8_t*)0x7fff001fefb1 = t680;
    *(uint64_t*)0x7fff001fefb0 = v6493;

    // 0x1429706a3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v6590;

    // 0x1429706cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t688;
    *(uint8_t*)0x7fff001fefe6 = t689;
    *(uint8_t*)0x7fff001fefe5 = t690;
    *(uint8_t*)0x7fff001fefe4 = t691;
    *(uint8_t*)0x7fff001fefe3 = t692;
    *(uint8_t*)0x7fff001fefe2 = t693;
    *(uint8_t*)0x7fff001fefe1 = t694;
    *(uint64_t*)0x7fff001fefe0 = v6633;

    // 0x1403d2c3f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2c44;

    // 0x1403d2c4c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2c50;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t695;
    *(uint8_t*)0x7fff001ff05c = t695;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t696;
    *(uint8_t*)0x7fff001ff05c = t696;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t697;
    *(uint8_t*)0x7fff001ff05c = t697;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t698;
    *(uint8_t*)0x7fff001ff05c = t698;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t699;
    *(uint8_t*)0x7fff001ff05c = t699;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t700;
    *(uint8_t*)0x7fff001ff05c = t700;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t701;
    *(uint8_t*)0x7fff001ff05c = t701;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t702;
    *(uint8_t*)0x7fff001ff05c = t702;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t703;
    *(uint8_t*)0x7fff001ff05c = t703;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t704;
    *(uint8_t*)0x7fff001ff05c = t704;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t705;
    *(uint8_t*)0x7fff001ff05c = t705;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t706;
    *(uint8_t*)0x7fff001ff05c = t706;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t707;
    *(uint8_t*)0x7fff001ff05c = t707;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t708;
    *(uint8_t*)0x7fff001ff05c = t708;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t709;
    *(uint8_t*)0x7fff001ff05c = t709;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t710;
    *(uint8_t*)0x7fff001ff05c = t710;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t711;
    *(uint8_t*)0x7fff001ff05c = t711;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t712;
    *(uint8_t*)0x7fff001ff05c = t712;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t713;
    *(uint8_t*)0x7fff001ff05c = t713;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t714;
    *(uint8_t*)0x7fff001ff05c = t714;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t715;
    *(uint8_t*)0x7fff001ff05c = t715;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t716;
    *(uint8_t*)0x7fff001ff05c = t716;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t717;
    *(uint8_t*)0x7fff001ff05c = t717;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t718;
    *(uint8_t*)0x7fff001ff05c = t718;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t719;
    *(uint8_t*)0x7fff001ff05c = t719;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t720;
    *(uint8_t*)0x7fff001ff05c = t720;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t721;
    *(uint8_t*)0x7fff001ff05c = t721;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t722;
    *(uint8_t*)0x7fff001ff05c = t722;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t723;
    *(uint8_t*)0x7fff001ff05c = t723;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t724;
    *(uint8_t*)0x7fff001ff05c = t724;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t725;
    *(uint8_t*)0x7fff001ff05c = t725;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t726;
    *(uint8_t*)0x7fff001ff05c = t726;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t727;
    *(uint8_t*)0x7fff001ff05c = t727;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t728;
    *(uint8_t*)0x7fff001ff05c = t728;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t729;
    *(uint8_t*)0x7fff001ff05c = t729;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t730;
    *(uint8_t*)0x7fff001ff05c = t730;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t731;
    *(uint8_t*)0x7fff001ff05c = t731;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t732;
    *(uint8_t*)0x7fff001ff05c = t732;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t733;
    *(uint8_t*)0x7fff001ff05c = t733;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t734;
    *(uint8_t*)0x7fff001ff05c = t734;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t735;
    *(uint8_t*)0x7fff001ff05c = t735;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t736;
    *(uint8_t*)0x7fff001ff05c = t736;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff05c = t737;
    *(uint8_t*)0x7fff001ff05c = t737;
```
