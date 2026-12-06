# Devirtualized pseudocode — chain driver_1404812f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404812f7` |
| seed | `0x1a121be2610cea34` |
| insns_emulated | `4000` |
| expected_insns | `737` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1902` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 713 |
| raw mem_writes | 7304 |
| stmts after lifting | 8017 |
| constant-only writes before fold | 7242 |
| constant-only writes after fold  | 7242 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 6772 |
| CSE duplicate RHS avoided | 7 |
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
   rip = 0x1904
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2863)
    t2 = (v2930 - v2892)
    t3 = (v2892 + v2863)
    t4 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t5 = (v3251 - v3243)
    t6 = (v3261 + v3253)
    t7 = (v3273 + v3281)
    t8 = (v3295 ^ v3293)
    t9 = (v3297 * v3293)
   t10 = (v3308 >> 0x3c)
   t11 = (v3317 >> 0x20)
   t12 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
   t13 = (v3326 ^ v3304)
   t14 = (v3342 ^ v3340)
   t15 = (v3344 * v3340)
   t16 = (v3355 >> 0x3c)
   t17 = (v3364 >> 0x20)
   t18 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t19 = (v3333 * v3293)
   t20 = (v3373 ^ v3351)
   t21 = (v3384 * v3340)
   t22 = (v3397 ^ v3395)
   t23 = (v3399 * v3395)
   t24 = (v3410 >> 0x3c)
   t25 = (v3419 >> 0x20)
   t26 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t27 = (v3428 ^ v3406)
   t28 = (v3435 * v3395)
   t29 = (v3442 ^ v3391)
   t30 = (v3453 ^ v3446)
   t31 = (v3464 ^ v3462)
   t32 = (v3466 * v3462)
   t33 = (v3477 >> 0x3c)
   t34 = (v3486 >> 0x20)
   t35 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t36 = (v3495 ^ v3473)
   t37 = (v3502 * v3462)
   t38 = (v3509 ^ v3391)
   t39 = (v3520 ^ v3513)
   t40 = (v3380 ^ v3391)
   t41 = (v3551 + v3533)
   t42 = (v3522 | v3455)
   t43 = concat(0x0, ((v3573 == 1) ? 0x1 : 0x0))
   t44 = (v3579 ^ v3577)
   t45 = (v3581 * v3577)
   t46 = (v3592 >> 0x3c)
   t47 = (v3612 >> 0x20)
   t48 = (v3614 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t49 = (v3621 ^ v3588)
   t50 = (v3628 * v3577)
   t51 = (v3635 ^ v3391)
   t52 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3720)
   t54 = (v3553 * v3721)
   t55 = (v3912 - v3886)
   t56 = (v3914 + 0xd087d)
   t57 = (v3930 + v3886)
   t58 = (v4128 - v4120)
   t59 = (v4138 + v4130)
   t60 = (v4162 ^ v4160)
   t61 = (v4164 * v4160)
   t62 = (v4175 >> 0x3c)
   t63 = (v4184 >> 0x20)
   t64 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
   t65 = (v4202 ^ v4200)
   t66 = (v4204 * v4200)
   t67 = (v4215 >> 0x3c)
   t68 = (v4224 >> 0x20)
   t69 = (v4226 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t70 = (v4193 ^ v4171)
   t71 = (v4240 * v4160)
   t72 = (v4233 ^ v4211)
   t73 = (v4251 * v4200)
   t74 = (v4258 ^ v4247)
   t75 = (v4269 ^ v4262)
   t76 = (v4280 ^ v4278)
   t77 = (v4282 * v4278)
   t78 = (v4293 >> 0x3c)
   t79 = (v4302 >> 0x20)
   t80 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t81 = (v4311 ^ v4289)
   t82 = (v4318 * v4278)
   t83 = (v4325 ^ v4247)
   t84 = (v4336 ^ v4329)
   t85 = (v4356 - v4152)
   t86 = (v4338 | v4271)
   t87 = concat(extract<63:8>(v4271), ((v4388 == 1) ? 0x1 : 0x0))
   t88 = (v4394 ^ v4392)
   t89 = (v4396 * v4392)
   t90 = (v4407 >> 0x3c)
   t91 = (v4416 >> 0x20)
   t92 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t93 = concat(extract<63:8>(v4271), (((v4388 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v4425 ^ v4403)
   t95 = (v4439 * v4392)
   t96 = (v4446 ^ v4247)
   t97 = concat(0x0, ((v4472 == 1) ? 0x1 : 0x0))
   t98 = (v3036 ^ v4476)
   t99 = (v4478 * v4476)
  t100 = (v4489 >> 0x3c)
  t101 = (v4498 >> 0x20)
  t102 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
  t103 = zext<?>(v4515)
  t104 = zext<?>(v4518)
  t105 = (v4507 ^ v4485)
  t106 = (v4539 * v4476)
  t107 = (v4546 ^ v4247)
  t108 = (v4568 - v4152)
  t109 = (v4570 - v4379)
  t110 = (v4590 ^ v4586)
  t111 = (v4592 * v4586)
  t112 = (v4603 >> 0x3c)
  t113 = (v4612 >> 0x20)
  t114 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
  t115 = (v4628 + v4578)
  t116 = (v4621 ^ v4599)
  t117 = (v4638 * v4586)
  t118 = (v4651 ^ v4649)
  t119 = (v4653 * v4649)
  t120 = (v4664 >> 0x3c)
  t121 = (v4673 >> 0x20)
  t122 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
  t123 = (v4682 ^ v4660)
  t124 = (v4689 * v4649)
  t125 = (v4645 ^ v4696)
  t126 = (v4707 ^ v4700)
  t127 = (v4718 ^ v4716)
  t128 = (v4720 * v4716)
  t129 = (v4731 >> 0x3c)
  t130 = (v4740 >> 0x20)
  t131 = (v4742 >> (zext<64>(extract<7:0>(v4733)) & 0x3f))
  t132 = (v4749 ^ v4727)
  t133 = (v4756 * v4716)
  t134 = (v4763 ^ v4696)
  t135 = (v4776 ^ v4774)
  t136 = (v4778 * v4774)
  t137 = (v4789 >> 0x3c)
  t138 = (v4798 >> 0x20)
  t139 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
  t140 = (v4814 ^ v4767)
  t141 = (v4816 | v4709)
  t142 = (v4807 ^ v4785)
  t143 = (v4830 * v4774)
  t144 = (v4837 ^ v4696)
  t145 = (v4848 ^ v4841)
  t146 = (v4630 * v4526)
  t147 = (v4379 + v4857)
  t148 = (v4872 + v4152)
  t149 = (v4882 - v4874)
  t150 = (v4850 | v4823)
  t151 = concat(0x0, ((v4914 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v4920)
  t153 = (v4930 ^ v4928)
  t154 = (v4932 * v4928)
  t155 = (v4943 >> 0x3c)
  t156 = (v4952 >> 0x20)
  t157 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
  t158 = (v4961 ^ v4939)
  t159 = (v4968 * v4928)
  t160 = (v4975 ^ v4696)
  t161 = (v4979 - v4152)
  t162 = (v4986 - v4379)
  t163 = (v4994 - v4857)
  t164 = (v5002 - v4905)
  t165 = (v5018 + v5010)
  t166 = (v4874 + v2792)
  t167 = (v5028 + v4905)
  t168 = (v5020 * v4921)
  t169 = (v5036 + v5059)
  t170 = (v5061 + v5055)
  t171 = (v5090 & v5088)
  t172 = (v5092 + v5092)
  t173 = (v5088 + v2857)
  t174 = (v5107 - v5099)
  t175 = (v5109 & v5119)
  t176 = (v5128 >> 0x28)
  t177 = (v2857 >> 0x27)
  t178 = zext<?>(v5144)
  t179 = (v5111 & v5119)
  t180 = concat(0x0, (((~(v5168) & ~(v5172)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5176)
  t182 = zext<?>(v5192)
  t183 = zext<?>(v5201)
  t184 = zext<?>(v5210)
  t185 = (v5211 << 0x28)
  t186 = (v5219 | v5152)
  t187 = (v5262 - v5226)
  t188 = (v5276 - v5226)
  t189 = (v5286 + v5312)
  t190 = (v5302 - v5312)
  t191 = (v5294 - v5312)
  t192 = (v5324 * v5340)
  t193 = (v5316 + v5342)
  t194 = (v5332 - v5342)
  t195 = (v4921 | v4892)
  t196 = (v5354 * v5362)
  t197 = (v5369 + v5346)
  t198 = (v5362 | v4366)
  t199 = (v5782 | v5784)
  t200 = (v5795 | v5775)
  t201 = (v5811 | v5340)
  t202 = (v5832 - v5768)
  t203 = (v5834 * v5825)
  t204 = (v5842 + v5768)
  t205 = (v5894 * v5825)
  t206 = (v5902 + v5908)
  t207 = (v5802 | v5340)
  t208 = (v5942 * v5935)
  t209 = (v5948 + v5944)
  t210 = (v5973 * v5935)
  t211 = (v5979 + v5975)
  t212 = (v5981 * v3010)
  t213 = (v6004 + v3533)
  t214 = (v6016 * v6018)
  t215 = (v6006 * v5784)
  t216 = (v5784 * v6018)
  t217 = (v6034 * v6032)
  t218 = (v6036 + v6020)
  t219 = (v6028 * v6014)
  t220 = (v6052 * v6018)
  t221 = (v6054 + v5908)
  t222 = (v6018 * v6032)
  t223 = (v6058 + v6048)
  t224 = (v6066 + v6048)
  t225 = (v6040 + v6088)
  t226 = (v6078 - v6088)
  t227 = (v6100 * v5818)
  t228 = (v6108 + v6092)
  t229 = (v6131 - v6024)
  t230 = (v6141 + v6133)
  t231 = (v6155 - v6024)
  t232 = (v6175 + v6173)
  t233 = (v6024 + v2792)
  t234 = (v6201 + v6193)
  t235 = (v6177 * v5340)
  t236 = (v6203 + v6211)
  t237 = (v6300 * v5340)
  t238 = (v6290 - v6308)
  t239 = (v6320 + v6312)
  t240 = (v6312 - v6330)
  t241 = (v6344 + v6342)
  t242 = (v6346 * v4921)
  t243 = (v6374 + v6308)
  t244 = (v6382 + v6330)
  t245 = (v6390 + v6354)
  t246 = (v6406 + v6398)
  t247 = (v6408 + v5069)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2805)
  t333 = extract<55:48>(v2805)
  t334 = extract<47:40>(v2805)
  t335 = extract<39:32>(v2805)
  t336 = extract<31:24>(v2805)
  t337 = extract<23:16>(v2805)
  t338 = extract<15:8>(v2805)
  t339 = extract<63:56>(v2818)
  t340 = extract<55:48>(v2818)
  t341 = extract<47:40>(v2818)
  t342 = extract<39:32>(v2818)
  t343 = extract<31:24>(v2818)
  t344 = extract<23:16>(v2818)
  t345 = extract<15:8>(v2818)
  t346 = extract<63:56>(v2844)
  t347 = extract<55:48>(v2844)
  t348 = extract<47:40>(v2844)
  t349 = extract<39:32>(v2844)
  t350 = extract<31:24>(v2844)
  t351 = extract<23:16>(v2844)
  t352 = extract<15:8>(v2844)
  t353 = extract<63:56>(v2997)
  t354 = extract<55:48>(v2997)
  t355 = extract<47:40>(v2997)
  t356 = extract<39:32>(v2997)
  t357 = extract<31:24>(v2997)
  t358 = extract<23:16>(v2997)
  t359 = extract<15:8>(v2997)
  t360 = extract<63:56>(v3010)
  t361 = extract<55:48>(v3010)
  t362 = extract<47:40>(v3010)
  t363 = extract<39:32>(v3010)
  t364 = extract<31:24>(v3010)
  t365 = extract<23:16>(v3010)
  t366 = extract<15:8>(v3010)
  t367 = extract<63:56>(v3023)
  t368 = extract<55:48>(v3023)
  t369 = extract<47:40>(v3023)
  t370 = extract<39:32>(v3023)
  t371 = extract<31:24>(v3023)
  t372 = extract<23:16>(v3023)
  t373 = extract<15:8>(v3023)
  t374 = extract<63:56>(v3533)
  t375 = extract<55:48>(v3533)
  t376 = extract<47:40>(v3533)
  t377 = extract<39:32>(v3533)
  t378 = extract<31:24>(v3533)
  t379 = extract<23:16>(v3533)
  t380 = extract<15:8>(v3533)
  t381 = (v3639 - v3646)
  t382 = extract<63:56>(v3285)
  t383 = extract<55:48>(v3285)
  t384 = extract<47:40>(v3285)
  t385 = extract<39:32>(v3285)
  t386 = extract<31:24>(v3285)
  t387 = extract<23:16>(v3285)
  t388 = extract<15:8>(v3285)
  t389 = (extract<31:0>(v3718) & extract<31:0>(v3575))
  t390 = extract<63:56>(v3721)
  t391 = extract<55:48>(v3721)
  t392 = extract<47:40>(v3721)
  t393 = extract<39:32>(v3721)
  t394 = extract<31:24>(v3720)
  t395 = extract<23:16>(v3720)
  t396 = extract<15:8>(v3720)
  t397 = (v4450 - v4457)
  t398 = (((v4388 == 1) ? 0x1 : 0x0) & 0x1)
  t399 = zext<?>(v4514)
  t400 = (extract<31:0>(v4474) & v4515)
  t401 = extract<63:56>(v4519)
  t402 = extract<55:48>(v4519)
  t403 = extract<47:40>(v4519)
  t404 = extract<39:32>(v4519)
  t405 = extract<31:24>(v4518)
  t406 = extract<23:16>(v4518)
  t407 = extract<15:8>(v4518)
  t408 = extract<63:56>(v4550)
  t409 = extract<55:48>(v4550)
  t410 = extract<47:40>(v4550)
  t411 = extract<39:32>(v4550)
  t412 = extract<31:24>(v4550)
  t413 = extract<23:16>(v4550)
  t414 = extract<15:8>(v4550)
  t415 = (extract<31:0>(v4918) & 0x1)
  t416 = extract<63:56>(v4921)
  t417 = extract<55:48>(v4921)
  t418 = extract<47:40>(v4921)
  t419 = extract<39:32>(v4921)
  t420 = extract<31:24>(v4920)
  t421 = extract<23:16>(v4920)
  t422 = extract<15:8>(v4920)
  t423 = extract<63:56>(v5069)
  t424 = extract<55:48>(v5069)
  t425 = extract<47:40>(v5069)
  t426 = extract<39:32>(v5069)
  t427 = extract<31:24>(v5069)
  t428 = extract<23:16>(v5069)
  t429 = extract<15:8>(v5069)
  t430 = (extract<31:0>(v5137) & 0x1758ee)
  t431 = (v5152 - v5121)
  t432 = (extract<31:0>(v5174) | v5144)
  t433 = (v5121 - v5088)
  t434 = (extract<31:0>(v5130) + zext<?>(v5186))
  t435 = (v5192 - v5176)
  t436 = (v5201 + 0xbac77)
  t437 = extract<63:56>(v5373)
  t438 = extract<55:48>(v5373)
  t439 = extract<47:40>(v5373)
  t440 = extract<39:32>(v5373)
  t441 = extract<31:24>(v5373)
  t442 = extract<23:16>(v5373)
  t443 = extract<15:8>(v5373)
  t444 = extract<63:56>(v5727)
  t445 = extract<55:48>(v5727)
  t446 = extract<47:40>(v5727)
  t447 = extract<39:32>(v5727)
  t448 = extract<31:24>(v5727)
  t449 = extract<23:16>(v5727)
  t450 = extract<15:8>(v5727)
  t451 = extract<63:56>(v5740)
  t452 = extract<55:48>(v5740)
  t453 = extract<47:40>(v5740)
  t454 = extract<39:32>(v5740)
  t455 = extract<31:24>(v5740)
  t456 = extract<23:16>(v5740)
  t457 = extract<15:8>(v5740)
  t458 = extract<63:56>(v5846)
  t459 = extract<55:48>(v5846)
  t460 = extract<47:40>(v5846)
  t461 = extract<39:32>(v5846)
  t462 = extract<31:24>(v5846)
  t463 = extract<23:16>(v5846)
  t464 = extract<15:8>(v5846)
  t465 = extract<63:56>(v5916)
  t466 = extract<55:48>(v5916)
  t467 = extract<47:40>(v5916)
  t468 = extract<39:32>(v5916)
  t469 = extract<31:24>(v5916)
  t470 = extract<23:16>(v5916)
  t471 = extract<15:8>(v5916)
  t472 = extract<63:56>(v5989)
  t473 = extract<55:48>(v5989)
  t474 = extract<47:40>(v5989)
  t475 = extract<39:32>(v5989)
  t476 = extract<31:24>(v5989)
  t477 = extract<23:16>(v5989)
  t478 = extract<15:8>(v5989)
  t479 = extract<63:56>(v6112)
  t480 = extract<55:48>(v6112)
  t481 = extract<47:40>(v6112)
  t482 = extract<39:32>(v6112)
  t483 = extract<31:24>(v6112)
  t484 = extract<23:16>(v6112)
  t485 = extract<15:8>(v6112)
  t486 = extract<63:56>(v6215)
  t487 = extract<55:48>(v6215)
  t488 = extract<47:40>(v6215)
  t489 = extract<39:32>(v6215)
  t490 = extract<31:24>(v6215)
  t491 = extract<23:16>(v6215)
  t492 = extract<15:8>(v6215)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412bfb2d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141635208: mov rbp, rsp
    rbp = v2770;

    // 0x141635212: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14163521a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141635226: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14163523e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141635247: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14163524f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141635257: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141635266: sub rcx, r8
    rcx = t1;

    // 0x14163527b: imul rcx, rax
    rcx = v2865;

    // 0x14163527f: mov r14, rax
    r14 = v2890;

    // 0x141635298: mov rdx, rsi
    rdx = v2831;

    // 0x14163529e: sub rdx, rcx
    rdx = t2;

    // 0x1416352a1: add rcx, r8
    rcx = t3;

    // 0x1416352a4: imul rdx, rax
    rdx = v2938;

    // 0x1416352a8: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1416352b7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1416352c6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416352d2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416352de: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1416352ed: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1416352fc: mov r11, qword ptr [rdx + rcx]
    r11 = t4;

    // 0x141635325: mov rcx, rbx
    rcx = v2958;

    // 0x141635348: imul rsi, r10
    rsi = v3100;

    // 0x141635359: mov rax, rdi
    rax = v2861;

    // 0x14163538d: imul rdi, r14
    rdi = v3141;

    // 0x1416353b4: mov rdx, r11
    rdx = v3036;

    // 0x1416353b7: sub rdx, rcx
    rdx = t5;

    // 0x1416353c4: add rsi, rdx
    rsi = t6;

    // 0x1416353d4: imul rsi, r14
    rsi = v3263;

    // 0x1416353d8: add r9, rsi
    r9 = t7;

    // 0x1416353e5: mov rsi, r13
    rsi = v2857;

    // 0x1416353e8: xor rsi, rdx
    rsi = t8;

    // 0x1416353eb: imul rsi, rdx
    rsi = t9;

    // 0x1416353ef: mov rcx, rsi
    rcx = v3304;

    // 0x1416353f2: shr rcx, 0x3c
    rcx = t10;

    // 0x1416353f6: mov rax, rsi
    rax = v3304;

    // 0x1416353f9: shr rax, 0x20
    rax = t11;

    // 0x1416353fd: shr rax, cl
    rax = t12;

    // 0x141635400: xor rax, rsi
    rax = t13;

    // 0x14163540d: mov r14, r13
    r14 = v2857;

    // 0x141635410: xor r14, rbx
    r14 = t14;

    // 0x141635413: imul r14, rbx
    r14 = t15;

    // 0x141635417: mov rcx, r14
    rcx = v3351;

    // 0x14163541a: shr rcx, 0x3c
    rcx = t16;

    // 0x14163541e: mov rsi, r14
    rsi = v3351;

    // 0x141635421: shr rsi, 0x20
    rsi = t17;

    // 0x141635425: shr rsi, cl
    rsi = t18;

    // 0x141635428: imul rax, rdx
    rax = t19;

    // 0x14163542c: xor rsi, r14
    rsi = t20;

    // 0x14163542f: imul rsi, rbx
    rsi = t21;

    // 0x14163543d: mov rbx, r13
    rbx = v2857;

    // 0x141635440: xor rbx, rdx
    rbx = t22;

    // 0x141635443: imul rbx, rdx
    rbx = t23;

    // 0x141635447: mov rcx, rbx
    rcx = v3406;

    // 0x14163544a: shr rcx, 0x3c
    rcx = t24;

    // 0x14163544e: mov r15, rbx
    r15 = v3406;

    // 0x141635451: shr r15, 0x20
    r15 = t25;

    // 0x141635455: shr r15, cl
    r15 = t26;

    // 0x141635458: xor r15, rbx
    r15 = t27;

    // 0x14163545b: imul r15, rdx
    r15 = t28;

    // 0x14163545f: xor r15, rsi
    r15 = t29;

    // 0x14163546c: xor r14, r15
    r14 = t30;

    // 0x141635479: mov rbx, r13
    rbx = v2857;

    // 0x14163547c: xor rbx, rdx
    rbx = t31;

    // 0x14163547f: imul rbx, rdx
    rbx = t32;

    // 0x141635483: mov rcx, rbx
    rcx = v3473;

    // 0x141635486: shr rcx, 0x3c
    rcx = t33;

    // 0x14163548a: mov r15, rbx
    r15 = v3473;

    // 0x14163548d: shr r15, 0x20
    r15 = t34;

    // 0x141635491: shr r15, cl
    r15 = t35;

    // 0x141635494: xor r15, rbx
    r15 = t36;

    // 0x141635497: imul r15, rdx
    r15 = t37;

    // 0x14163549b: xor r15, rsi
    r15 = t38;

    // 0x1416354a8: xor rcx, r15
    rcx = t39;

    // 0x1416354ab: imul rdi, qword ptr [rbp - 0x10]
    rdi = v3226;

    // 0x1416354b0: xor rax, rsi
    rax = t40;

    // 0x1416354c4: add rdx, rax
    rdx = t41;

    // 0x1416354c9: or rcx, r14
    rcx = t42;

    // 0x1416354cc: sete bl
    rbx = t43;

    // 0x1416354d9: mov r15, r13
    r15 = v2857;

    // 0x1416354dc: xor r15, r14
    r15 = t44;

    // 0x1416354df: imul r15, r14
    r15 = t45;

    // 0x1416354e3: mov rcx, r15
    rcx = v3588;

    // 0x1416354e6: shr rcx, 0x3c
    rcx = t46;

    // 0x1416354f1: mov r12, r15
    r12 = v3588;

    // 0x1416354f4: shr r12, 0x20
    r12 = t47;

    // 0x1416354f8: shr r12, cl
    r12 = t48;

    // 0x1416354fb: xor r12, r15
    r12 = t49;

    // 0x1416354fe: imul r12, r14
    r12 = t50;

    // 0x141635502: xor r12, rsi
    r12 = t51;

    // 0x141635514: sete al
    rax = t52;

    // 0x141635521: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635525: mov r15, r12
    r15 = v3667;

    // 0x141635528: xor r15, r14
    r15 = v3665;

    // 0x14163552f: mov rcx, r15
    rcx = v3678;

    // 0x141635536: mov rsi, r15
    rsi = v3678;

    // 0x141635544: mov r8, rax
    r8 = v3663;

    // 0x141635547: and r8d, ebx
    r8 = t53;

    // 0x14163555f: mov r9, r12
    r9 = v3667;

    // 0x141635562: mov r14, r12
    r14 = v3667;

    // 0x141635565: xor r9, rdi
    r9 = v3750;

    // 0x14163556c: mov rcx, r9
    rcx = v3763;

    // 0x141635573: mov rax, r9
    rax = v3763;

    // 0x141635591: mov r9, r12
    r9 = v3667;

    // 0x141635594: xor r9, rdi
    r9 = v3810;

    // 0x14163559b: mov rcx, r9
    rcx = v3821;

    // 0x1416355a2: mov rbx, r9
    rbx = v3821;

    // 0x1416355d0: imul rdx, r8
    rdx = t54;

    // 0x1416355d4: mov r12, qword ptr [rbp - 0x30]
    r12 = v3121;

    // 0x1416355ec: sub rdi, rdx
    rdi = t55;

    // 0x1416355ef: add rdi, 0xd087d
    rdi = t56;

    // 0x1416355f6: imul rdi, r8
    rdi = v3922;

    // 0x14163560a: mov r8, r14
    r8 = v3754;

    // 0x14163560d: mov r9, r14
    r9 = v3754;

    // 0x141635610: xor r9, rsi
    r9 = v3943;

    // 0x141635617: mov rcx, r9
    rcx = v3956;

    // 0x14163561e: mov r14, r9
    r14 = v3956;

    // 0x141635648: mov rbx, rsi
    rbx = v4027;

    // 0x141635655: mov r9, r8
    r9 = v3945;

    // 0x141635658: xor r9, rsi
    r9 = v4031;

    // 0x14163565f: mov rcx, r9
    rcx = v4042;

    // 0x141635666: mov r8, r9
    r8 = v4042;

    // 0x141635688: add rdi, rdx
    rdi = t57;

    // 0x14163568b: mov rax, r8
    rax = v4102;

    // 0x14163568e: sub rax, rdi
    rax = t58;

    // 0x14163569b: add r15, rax
    r15 = t59;

    // 0x1416356a2: add r15, rdi
    r15 = v4120;

    // 0x1416356af: mov rdi, r11
    rdi = v3036;

    // 0x1416356b2: xor rdi, rdx
    rdi = t60;

    // 0x1416356b5: imul rdi, rdx
    rdi = t61;

    // 0x1416356b9: mov rcx, rdi
    rcx = v4171;

    // 0x1416356bc: shr rcx, 0x3c
    rcx = t62;

    // 0x1416356c0: mov rax, rdi
    rax = v4171;

    // 0x1416356c3: shr rax, 0x20
    rax = t63;

    // 0x1416356c7: shr rax, cl
    rax = t64;

    // 0x1416356d4: mov r10, r11
    r10 = v3036;

    // 0x1416356d7: xor r10, r9
    r10 = t65;

    // 0x1416356da: imul r10, r9
    r10 = t66;

    // 0x1416356de: mov rcx, r10
    rcx = v4211;

    // 0x1416356e1: shr rcx, 0x3c
    rcx = t67;

    // 0x1416356e5: mov rbx, r10
    rbx = v4211;

    // 0x1416356e8: shr rbx, 0x20
    rbx = t68;

    // 0x1416356ec: shr rbx, cl
    rbx = t69;

    // 0x1416356ef: xor rax, rdi
    rax = t70;

    // 0x1416356f2: imul rax, rdx
    rax = t71;

    // 0x1416356f6: xor rbx, r10
    rbx = t72;

    // 0x1416356f9: imul rbx, r9
    rbx = t73;

    // 0x1416356fd: xor rbx, rax
    rbx = t74;

    // 0x14163570a: xor rdx, rbx
    rdx = t75;

    // 0x141635717: mov r9, r11
    r9 = v3036;

    // 0x14163571a: xor r9, rdi
    r9 = t76;

    // 0x14163571d: imul r9, rdi
    r9 = t77;

    // 0x141635721: mov rcx, r9
    rcx = v4289;

    // 0x141635724: shr rcx, 0x3c
    rcx = t78;

    // 0x141635728: mov r10, r9
    r10 = v4289;

    // 0x14163572b: shr r10, 0x20
    r10 = t79;

    // 0x14163572f: shr r10, cl
    r10 = t80;

    // 0x141635732: xor r10, r9
    r10 = t81;

    // 0x141635735: imul r10, rdi
    r10 = t82;

    // 0x141635739: xor r10, rax
    r10 = t83;

    // 0x141635746: xor rcx, r10
    rcx = t84;

    // 0x14163574c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2896;

    // 0x14163575d: sub rdi, r15
    rdi = t85;

    // 0x141635768: imul rdi, r8
    rdi = v4358;

    // 0x14163576c: or rcx, rdx
    rcx = t86;

    // 0x14163576f: sete dl
    rdx = t87;

    // 0x14163577c: mov r10, r11
    r10 = v3036;

    // 0x14163577f: xor r10, r9
    r10 = t88;

    // 0x141635782: imul r10, r9
    r10 = t89;

    // 0x141635786: mov rcx, r10
    rcx = v4403;

    // 0x141635789: shr rcx, 0x3c
    rcx = t90;

    // 0x14163578d: mov rbx, r10
    rbx = v4403;

    // 0x141635790: shr rbx, 0x20
    rbx = t91;

    // 0x141635794: shr rbx, cl
    rbx = t92;

    // 0x141635797: and dl, sil
    rdx = t93;

    // 0x14163579a: xor rbx, r10
    rbx = t94;

    // 0x14163579d: imul rbx, r9
    rbx = t95;

    // 0x1416357a1: xor rbx, rax
    rbx = t96;

    // 0x1416357b4: sete r8b
    r8 = t97;

    // 0x1416357c2: xor r11, r9
    r11 = t98;

    // 0x1416357c5: imul r11, r9
    r11 = t99;

    // 0x1416357c9: mov rcx, r11
    rcx = v4485;

    // 0x1416357cc: shr rcx, 0x3c
    rcx = t100;

    // 0x1416357d0: mov rsi, r11
    rsi = v4485;

    // 0x1416357d3: shr rsi, 0x20
    rsi = t101;

    // 0x1416357d7: shr rsi, cl
    rsi = t102;

    // 0x1416357da: movzx ecx, dl
    rcx = t103;

    // 0x1416357dd: and r8d, ecx
    r8 = t104;

    // 0x1416357e0: mov rdx, r8
    rdx = v4519;

    // 0x1416357e7: xor rsi, r11
    rsi = t105;

    // 0x1416357ea: imul rsi, r9
    rsi = t106;

    // 0x1416357ee: xor rsi, rax
    rsi = t107;

    // 0x1416357f5: mov rax, rsi
    rax = v4550;

    // 0x1416357f8: sub rax, r15
    rax = t108;

    // 0x1416357fb: sub rax, rdi
    rax = t109;

    // 0x141635808: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14163580c: mov r10, r14
    r10 = v4588;

    // 0x14163580f: xor r10, r8
    r10 = t110;

    // 0x141635812: imul r10, r8
    r10 = t111;

    // 0x141635816: mov rcx, r10
    rcx = v4599;

    // 0x141635819: shr rcx, 0x3c
    rcx = t112;

    // 0x14163581d: mov r9, r10
    r9 = v4599;

    // 0x141635820: shr r9, 0x20
    r9 = t113;

    // 0x141635824: shr r9, cl
    r9 = t114;

    // 0x141635831: add rsi, rax
    rsi = t115;

    // 0x141635834: xor r9, r10
    r9 = t116;

    // 0x141635837: imul r9, r8
    r9 = t117;

    // 0x141635845: mov r10, r14
    r10 = v4588;

    // 0x141635848: xor r10, r8
    r10 = t118;

    // 0x14163584b: imul r10, r8
    r10 = t119;

    // 0x14163584f: mov rcx, r10
    rcx = v4660;

    // 0x141635852: shr rcx, 0x3c
    rcx = t120;

    // 0x141635856: mov rax, r10
    rax = v4660;

    // 0x141635859: shr rax, 0x20
    rax = t121;

    // 0x14163585d: shr rax, cl
    rax = t122;

    // 0x141635860: xor rax, r10
    rax = t123;

    // 0x141635863: imul rax, r8
    rax = t124;

    // 0x141635867: xor r9, rax
    r9 = t125;

    // 0x141635874: xor r8, r9
    r8 = t126;

    // 0x141635881: mov r11, r14
    r11 = v4588;

    // 0x141635884: xor r11, r10
    r11 = t127;

    // 0x141635887: imul r11, r10
    r11 = t128;

    // 0x14163588b: mov rcx, r11
    rcx = v4727;

    // 0x14163588e: shr rcx, 0x3c
    rcx = t129;

    // 0x141635892: mov r9, r11
    r9 = v4727;

    // 0x141635895: shr r9, 0x20
    r9 = t130;

    // 0x141635899: shr r9, cl
    r9 = t131;

    // 0x14163589c: xor r9, r11
    r9 = t132;

    // 0x14163589f: imul r9, r10
    r9 = t133;

    // 0x1416358a3: xor r9, rax
    r9 = t134;

    // 0x1416358b0: mov r11, r14
    r11 = v4588;

    // 0x1416358b3: xor r11, r10
    r11 = t135;

    // 0x1416358b6: imul r11, r10
    r11 = t136;

    // 0x1416358ba: mov rcx, r11
    rcx = v4785;

    // 0x1416358bd: shr rcx, 0x3c
    rcx = t137;

    // 0x1416358c1: mov rbx, r11
    rbx = v4785;

    // 0x1416358c4: shr rbx, 0x20
    rbx = t138;

    // 0x1416358c8: shr rbx, cl
    rbx = t139;

    // 0x1416358d5: xor rcx, r9
    rcx = t140;

    // 0x1416358d8: or rcx, r8
    rcx = t141;

    // 0x1416358db: xor rbx, r11
    rbx = t142;

    // 0x1416358de: imul rbx, r10
    rbx = t143;

    // 0x1416358e2: xor rbx, rax
    rbx = t144;

    // 0x1416358ef: xor r9, rbx
    r9 = t145;

    // 0x1416358f2: imul rsi, rdx
    rsi = t146;

    // 0x1416358f6: mov r10, qword ptr [rbp - 0x10]
    r10 = v2915;

    // 0x141635900: lea rdx, [rdi + rsi]
    rdx = t147;

    // 0x141635904: add rdx, r15
    rdx = t148;

    // 0x141635911: sub r8, rdx
    r8 = t149;

    // 0x14163591b: imul r8, rbx
    r8 = v4884;

    // 0x14163591f: or r9, rcx
    r9 = t150;

    // 0x141635928: sete r11b
    r11 = t151;

    // 0x14163592c: and r11d, r10d
    r11 = t152;

    // 0x141635939: mov rbx, r14
    rbx = v4588;

    // 0x14163593c: xor rbx, r9
    rbx = t153;

    // 0x14163593f: imul rbx, r9
    rbx = t154;

    // 0x141635943: mov rcx, rbx
    rcx = v4939;

    // 0x141635946: shr rcx, 0x3c
    rcx = t155;

    // 0x14163594a: mov r10, rbx
    r10 = v4939;

    // 0x14163594d: shr r10, 0x20
    r10 = t156;

    // 0x141635951: shr r10, cl
    r10 = t157;

    // 0x141635954: xor r10, rbx
    r10 = t158;

    // 0x141635957: imul r10, r9
    r10 = t159;

    // 0x14163595b: xor r10, rax
    r10 = t160;

    // 0x14163595e: sub r10, r15
    r10 = t161;

    // 0x141635961: sub r10, rdi
    r10 = t162;

    // 0x141635964: sub r10, rsi
    r10 = t163;

    // 0x141635967: sub r10, r8
    r10 = t164;

    // 0x141635974: add rax, r10
    rax = t165;

    // 0x141635977: add rdx, qword ptr [rbp - 0x50]
    rdx = t166;

    // 0x14163597b: add rdx, r8
    rdx = t167;

    // 0x141635982: imul rax, r11
    rax = t168;

    // 0x141635990: add rdx, rcx
    rdx = t169;

    // 0x141635993: add rdx, rax
    rdx = t170;

    // 0x1416359a4: mov rax, r13
    rax = v2857;

    // 0x1416359a7: and rax, rdx
    rax = t171;

    // 0x1416359aa: add rax, rax
    rax = t172;

    // 0x1416359ad: lea rcx, [rdx + r13]
    rcx = t173;

    // 0x1416359b1: mov rsi, rcx
    rsi = v5107;

    // 0x1416359b4: sub rcx, rax
    rcx = t174;

    // 0x1416359c1: and rsi, rdi
    rsi = t175;

    // 0x1416359c4: mov rax, r13
    rax = v2857;

    // 0x1416359c7: shr rax, 0x28
    rax = t176;

    // 0x1416359cb: shr r13, 0x27
    r13 = t177;

    // 0x1416359cf: and r13d, 0x1758ee
    r13 = t178;

    // 0x1416359d6: and rcx, rdi
    rcx = t179;

    // 0x1416359de: seta dil
    rdi = t180;

    // 0x1416359e2: or edi, r13d
    rdi = t181;

    // 0x1416359e8: adc eax, 0
    rax = t182;

    // 0x1416359eb: sub eax, edi
    rax = t183;

    // 0x1416359ed: add eax, 0xbac77
    rax = t184;

    // 0x1416359f2: shl rax, 0x28
    rax = t185;

    // 0x1416359f6: or rax, rcx
    rax = t186;

    // 0x141635a09: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4073;

    // 0x141635a0d: or rcx, r14
    rcx = v5246;

    // 0x141635a10: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x141635a17: sub rsi, rax
    rsi = t187;

    // 0x141635a1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2997;

    // 0x141635a22: sub rdx, rax
    rdx = t188;

    // 0x141635a25: add rax, rcx
    rax = v5226;

    // 0x141635a28: sub rdx, rcx
    rdx = v5278;

    // 0x141635a2b: sub rsi, rcx
    rsi = v5264;

    // 0x141635a2e: mov rcx, rdx
    rcx = v5294;

    // 0x141635a31: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5310;

    // 0x141635a36: add rax, rcx
    rax = t189;

    // 0x141635a39: sub rsi, rcx
    rsi = t190;

    // 0x141635a3c: sub rdx, rcx
    rdx = t191;

    // 0x141635a3f: mov r15, qword ptr [rbp - 0x58]
    r15 = v4519;

    // 0x141635a43: imul rsi, r15
    rsi = t192;

    // 0x141635a47: add rax, rsi
    rax = t193;

    // 0x141635a4a: sub rdx, rsi
    rdx = t194;

    // 0x141635a4d: or r11, qword ptr [rbp - 0x18]
    r11 = t195;

    // 0x141635a51: imul rdx, r11
    rdx = t196;

    // 0x141635a55: add rdx, rax
    rdx = t197;

    // 0x141635a61: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635a65: mov r8, r12
    r8 = v5394;

    // 0x141635a6b: mov rcx, r12
    rcx = v5394;

    // 0x141635a7c: mov rdi, r13
    rdi = v5421;

    // 0x141635a8a: mov rsi, rdx
    rsi = v5434;

    // 0x141635a98: add rsi, rbx
    rsi = v5447;

    // 0x141635a9b: mov r9, rsi
    r9 = v5451;

    // 0x141635a9e: add rsi, rdi
    rsi = v5427;

    // 0x141635aae: add rax, rax
    rax = v5471;

    // 0x141635abb: add rdi, rsi
    rdi = v5486;

    // 0x141635abe: mov r10, rdi
    r10 = v5488;

    // 0x141635ac1: sub rdi, rax
    rdi = v5488;

    // 0x141635acb: mov r8, r12
    r8 = v5394;

    // 0x141635b03: mov rcx, rsi
    rcx = v5461;

    // 0x141635b16: mov rsi, rax
    rsi = v5582;

    // 0x141635b4b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x141635b52: mov rax, qword ptr [rbp - 0x10]
    rax = v5069;

    // 0x141635b59: mov rax, qword ptr [rbp - 0x28]
    rax = v5373;

    // 0x141635b6e: or r11, qword ptr [rbp - 0x20]
    r11 = t198;

    // 0x141635b72: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3894;

    // 0x141635b76: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3721;

    // 0x141635b7a: or rcx, rdi
    rcx = t199;

    // 0x141635b7d: mov r13, qword ptr [rbp - 0x40]
    r13 = v4073;

    // 0x141635b81: or rcx, r13
    rcx = v5786;

    // 0x141635b84: or rcx, r11
    rcx = t200;

    // 0x141635b87: mov r10, r11
    r10 = v5775;

    // 0x141635b8a: or r10, r13
    r10 = v5809;

    // 0x141635b8d: or r10, r15
    r10 = t201;

    // 0x141635b90: or r14, r10
    r14 = v5818;

    // 0x141635b93: mov rax, qword ptr [rbp - 0xb8]
    rax = v2818;

    // 0x141635b9a: sub rax, rsi
    rax = t202;

    // 0x141635b9d: imul rax, r14
    rax = t203;

    // 0x141635ba1: add rax, rsi
    rax = t204;

    // 0x141635bbd: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x141635bd4: imul rsi, r14
    rsi = t205;

    // 0x141635be5: add rsi, rax
    rsi = t206;

    // 0x141635bec: or rcx, r15
    rcx = t207;

    // 0x141635bf9: imul rdx, rcx
    rdx = t208;

    // 0x141635c07: add rsi, rdx
    rsi = t209;

    // 0x141635c1f: imul rdx, rcx
    rdx = t210;

    // 0x141635c2d: add rcx, rdx
    rcx = t211;

    // 0x141635c30: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t212;

    // 0x141635c49: add rcx, qword ptr [rbp - 0x98]
    rcx = t213;

    // 0x141635c5e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3023;

    // 0x141635c65: imul rsi, r11
    rsi = t214;

    // 0x141635c69: imul rcx, rdi
    rcx = t215;

    // 0x141635c6d: imul rdi, r11
    rdi = t216;

    // 0x141635c7b: mov r9, rdi
    r9 = v6028;

    // 0x141635c7e: imul r9, r8
    r9 = t217;

    // 0x141635c82: add r9, rsi
    r9 = t218;

    // 0x141635c85: imul rdi, rdx
    rdi = t219;

    // 0x141635c8d: imul rdx, r11
    rdx = t220;

    // 0x141635c91: add rdx, rax
    rdx = t221;

    // 0x141635c94: imul r11, r8
    r11 = t222;

    // 0x141635c98: add rdx, rdi
    rdx = t223;

    // 0x141635c9b: add r11, rdi
    r11 = t224;

    // 0x141635c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3894;

    // 0x141635ca2: imul rdx, r8
    rdx = v6070;

    // 0x141635ca6: add r9, rdx
    r9 = t225;

    // 0x141635ca9: sub r11, rdx
    r11 = t226;

    // 0x141635cac: imul r11, r10
    r11 = t227;

    // 0x141635cb0: add r11, r9
    r11 = t228;

    // 0x141635cba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4102;

    // 0x141635cbe: sub rdx, rcx
    rdx = t229;

    // 0x141635ccb: add rax, rdx
    rax = t230;

    // 0x141635cd2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4550;

    // 0x141635cd6: sub rdx, rcx
    rdx = t231;

    // 0x141635cd9: sub rdx, rax
    rdx = v6157;

    // 0x141635cdc: mov rsi, rdx
    rsi = v6165;

    // 0x141635ce9: add rdx, rsi
    rdx = t232;

    // 0x141635cec: add rcx, qword ptr [rbp - 0x50]
    rcx = t233;

    // 0x141635cf0: add rcx, rax
    rcx = v6185;

    // 0x141635cfd: add rax, rcx
    rax = t234;

    // 0x141635d00: imul rdx, r15
    rdx = t235;

    // 0x141635d04: add rax, rdx
    rax = t236;

    // 0x141635d18: imul rax, r8
    rax = v6234;

    // 0x141635d26: imul r8, rcx
    r8 = v6240;

    // 0x141635d42: sub r8, rcx
    r8 = v6242;

    // 0x141635d52: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6278;

    // 0x141635d67: imul rsi, r15
    rsi = t237;

    // 0x141635d6b: sub r8, rsi
    r8 = t238;

    // 0x141635d78: add rdi, r8
    rdi = t239;

    // 0x141635d7b: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6322;

    // 0x141635d80: sub r8, rdi
    r8 = t240;

    // 0x141635d83: mov r9, r8
    r9 = v6334;

    // 0x141635d90: add r8, r9
    r8 = t241;

    // 0x141635d93: imul r8, qword ptr [rbp - 0x60]
    r8 = t242;

    // 0x141635d9f: add rax, rcx
    rax = v6358;

    // 0x141635da5: add rax, rsi
    rax = t243;

    // 0x141635da8: add rax, rdi
    rax = t244;

    // 0x141635dab: add rax, r8
    rax = t245;

    // 0x141635db8: add rcx, rax
    rcx = t246;

    // 0x141635dbb: add rcx, qword ptr [rbp - 0x10]
    rcx = t247;

    // 0x141635dbf: mov r12, rbx
    r12 = v5725;

    // 0x141635dc9: pop rbp
    rbp = v2057;

    // 0x140405411: mov rsp, r12
    rsp = v6424;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5740;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5846;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5916;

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
    rax = v5958;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5989;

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
    rdx = v6112;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140405421: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x14048130e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412bfb3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412bfb4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141635207: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141635216: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xcb;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x48;
    *(uint8_t*)0x7fff001fede3 = 0x1d;
    *(uint8_t*)0x7fff001fede2 = 0x95;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14163521f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t332;
    *(uint8_t*)0x7fff001feda6 = t333;
    *(uint8_t*)0x7fff001feda5 = t334;
    *(uint8_t*)0x7fff001feda4 = t335;
    *(uint8_t*)0x7fff001feda3 = t336;
    *(uint8_t*)0x7fff001feda2 = t337;
    *(uint8_t*)0x7fff001feda1 = t338;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14163522b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141635237: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x141635243: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t346;
    *(uint8_t*)0x7fff001fedc6 = t347;
    *(uint8_t*)0x7fff001fedc5 = t348;
    *(uint8_t*)0x7fff001fedc4 = t349;
    *(uint8_t*)0x7fff001fedc3 = t350;
    *(uint8_t*)0x7fff001fedc2 = t351;
    *(uint8_t*)0x7fff001fedc1 = t352;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x141635275: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x6e117f1d507dbce4;

    // 0x14163528e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x29c7b12822e6dd02;

    // 0x141635294: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2915;

    // 0x1416352b0: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1416352bf: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2971;

    // 0x1416352ce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1416352da: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x1416352e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t360;
    *(uint8_t*)0x7fff001fed86 = t361;
    *(uint8_t*)0x7fff001fed85 = t362;
    *(uint8_t*)0x7fff001fed84 = t363;
    *(uint8_t*)0x7fff001fed83 = t364;
    *(uint8_t*)0x7fff001fed82 = t365;
    *(uint8_t*)0x7fff001fed81 = t366;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1416352f5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t367;
    *(uint8_t*)0x7fff001fed76 = t368;
    *(uint8_t*)0x7fff001fed75 = t369;
    *(uint8_t*)0x7fff001fed74 = t370;
    *(uint8_t*)0x7fff001fed73 = t371;
    *(uint8_t*)0x7fff001fed72 = t372;
    *(uint8_t*)0x7fff001fed71 = t373;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x14163530a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb771769dbba4ef45;

    // 0x14163530d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14163531e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb771769dbba4ef46;

    // 0x14163537c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe5;
    *(uint8_t*)0x7fff001fee06 = 0x34;
    *(uint8_t*)0x7fff001fee05 = 0xc8;
    *(uint8_t*)0x7fff001fee04 = 0x99;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0x35;
    *(uint8_t*)0x7fff001fee01 = 0xaa;
    *(uint64_t*)0x7fff001fee00 = v3121;

    // 0x141635389: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2896;

    // 0x1416354b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t374;
    *(uint8_t*)0x7fff001fed9e = t375;
    *(uint8_t*)0x7fff001fed9d = t376;
    *(uint8_t*)0x7fff001fed9c = t377;
    *(uint8_t*)0x7fff001fed9b = t378;
    *(uint8_t*)0x7fff001fed9a = t379;
    *(uint8_t*)0x7fff001fed99 = t380;
    *(uint64_t*)0x7fff001fed98 = v3533;

    // 0x1416354ea: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141635511: cmp r12, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x141635540: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = t382;
    *(uint8_t*)0x7fff001ff00e = t383;
    *(uint8_t*)0x7fff001ff00d = t384;
    *(uint8_t*)0x7fff001ff00c = t385;
    *(uint8_t*)0x7fff001ff00b = t386;
    *(uint8_t*)0x7fff001ff00a = t387;
    *(uint8_t*)0x7fff001ff009 = t388;
    *(uint64_t*)0x7fff001ff008 = v3285;

    // 0x141635547: and r8d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x14163554a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v3721;

    // 0x1416355de: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3894;

    // 0x141635641: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ba4b874ee950341;

    // 0x141635676: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4073;

    // 0x141635684: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x4;
    *(uint8_t*)0x7fff001fedb6 = 0x14;
    *(uint8_t*)0x7fff001fedb5 = 0x75;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0x72;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v4102;

    // 0x141635764: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4366;

    // 0x1416357b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x1416357da: movzx ecx, dl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x1416357dd: and r8d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x1416357e3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t401;
    *(uint8_t*)0x7fff001fedde = t402;
    *(uint8_t*)0x7fff001feddd = t403;
    *(uint8_t*)0x7fff001feddc = t404;
    *(uint8_t*)0x7fff001feddb = t405;
    *(uint8_t*)0x7fff001fedda = t406;
    *(uint8_t*)0x7fff001fedd9 = t407;
    *(uint64_t*)0x7fff001fedd8 = v4519;

    // 0x1416357f1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t408;
    *(uint8_t*)0x7fff001fedce = t409;
    *(uint8_t*)0x7fff001fedcd = t410;
    *(uint8_t*)0x7fff001fedcc = t411;
    *(uint8_t*)0x7fff001fedcb = t412;
    *(uint8_t*)0x7fff001fedca = t413;
    *(uint8_t*)0x7fff001fedc9 = t414;
    *(uint64_t*)0x7fff001fedc8 = v4550;

    // 0x141635917: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4892;

    // 0x14163592c: and r11d, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x14163597e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v4921;

    // 0x141635996: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v5069;

    // 0x1416359cf: and r13d, 0x1758ee
    *(bytes<0>*)<sym> = t430;

    // 0x1416359db: cmp rcx, rsi
    *(bytes<0>*)<sym> = t431;

    // 0x1416359e2: or edi, r13d
    *(bytes<0>*)<sym> = t432;

    // 0x1416359e5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t433;

    // 0x1416359e8: adc eax, 0
    *(bytes<0>*)<sym> = t434;

    // 0x1416359eb: sub eax, edi
    *(bytes<0>*)<sym> = t435;

    // 0x1416359ed: add eax, 0xbac77
    *(bytes<0>*)<sym> = t436;

    // 0x141635a58: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v5373;

    // 0x141635b1f: cmp rbx, r9
    *(bytes<0>*)<sym> = v5447;

    // 0x141635b25: cmp rax, r9
    *(bytes<0>*)<sym> = v5582;

    // 0x141635b3e: cmp r10, rcx
    *(bytes<0>*)<sym> = v5600;

    // 0x141635b46: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141635b56: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v5727;

    // 0x141635b5d: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v5740;

    // 0x141635ba4: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v5846;

    // 0x141635be8: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t465;
    *(uint8_t*)0x7fff001fee8e = t466;
    *(uint8_t*)0x7fff001fee8d = t467;
    *(uint8_t*)0x7fff001fee8c = t468;
    *(uint8_t*)0x7fff001fee8b = t469;
    *(uint8_t*)0x7fff001fee8a = t470;
    *(uint8_t*)0x7fff001fee89 = t471;
    *(uint64_t*)0x7fff001fee88 = v5916;

    // 0x141635c0e: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5958;

    // 0x141635c38: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
    *(uint64_t*)0x7fff001fef60 = v5989;

    // 0x141635cb3: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t479;
    *(uint8_t*)0x7fff001fefb6 = t480;
    *(uint8_t*)0x7fff001fefb5 = t481;
    *(uint8_t*)0x7fff001fefb4 = t482;
    *(uint8_t*)0x7fff001fefb3 = t483;
    *(uint8_t*)0x7fff001fefb2 = t484;
    *(uint8_t*)0x7fff001fefb1 = t485;
    *(uint64_t*)0x7fff001fefb0 = v6112;

    // 0x141635d07: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v6215;

    // 0x140405414: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x140405419;

    // 0x140405421: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x140405425;

    // 0x1902: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
