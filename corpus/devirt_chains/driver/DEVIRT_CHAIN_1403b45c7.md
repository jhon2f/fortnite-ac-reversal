# Devirtualized pseudocode — chain driver_1403b45c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b45c7` |
| seed | `0xa77f7d35f6d33b42` |
| insns_emulated | `3650` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa1e0b37f7ecf1284` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 7103 |
| stmts after lifting | 3471 |
| constant-only writes before fold | 1813 |
| constant-only writes after fold  | 1813 |
| byte-stores coalesced | 253 |
| stmts killed by DCE | 1280 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xcb96aa7e29d74bdc
   rcx = 0x10
   rdx = 0x7fff001fef40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0xa1e0b37f7ecf1286
```

## CSE common sub-expressions

```
    t1 = (v2928 * v2049)
    t2 = concat(0x0, 0x0, 0x0, 0x0, v3140, v3141, v3142, v3143)
    t3 = (v3297 ^ v3295)
    t4 = (v3299 * v3295)
    t5 = (v3310 >> 0x3c)
    t6 = (v3319 >> 0x20)
    t7 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
    t8 = (v3328 ^ v3306)
    t9 = (v3335 * v3295)
   t10 = (v3348 ^ v3346)
   t11 = (v3350 * v3346)
   t12 = (v3361 >> 0x3c)
   t13 = (v3370 >> 0x20)
   t14 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t15 = (v3379 ^ v3357)
   t16 = (v3386 * v3346)
   t17 = (v3393 ^ v3342)
   t18 = (v3404 ^ v3397)
   t19 = (v3415 ^ v3413)
   t20 = (v3417 * v3413)
   t21 = (v3428 >> 0x3c)
   t22 = (v3437 >> 0x20)
   t23 = (v3439 >> (zext<64>(extract<7:0>(v3430)) & 0x3f))
   t24 = (v3446 ^ v3424)
   t25 = (v3453 * v3413)
   t26 = (v3460 ^ v3342)
   t27 = (v3471 ^ v3464)
   t28 = (v3473 | v3406)
   t29 = concat(0x0, ((v3529 == 1) ? 0x1 : 0x0))
   t30 = (v3535 ^ v3533)
   t31 = (v3548 * v3533)
   t32 = (v3559 >> 0x3c)
   t33 = (v3579 >> 0x20)
   t34 = (v3581 >> (zext<64>(extract<7:0>(v3561)) & 0x3f))
   t35 = (v3588 ^ v3555)
   t36 = (v3595 * v3533)
   t37 = (v3602 ^ v3342)
   t38 = concat(0x0, ((v3621 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3627)
   t40 = (v3509 * v3628)
   t41 = (v3661 - v3635)
   t42 = (v3677 + v3669)
   t43 = (v3687 - v3705)
   t44 = (v3709 - v3635)
   t45 = (v3695 + v3635)
   t46 = (v3725 + v3705)
   t47 = (v3293 ^ v3843)
   t48 = (v3845 * v3843)
   t49 = (v3856 >> 0x3c)
   t50 = (v3865 >> 0x20)
   t51 = (v3867 >> (zext<64>(extract<7:0>(v3858)) & 0x3f))
   t52 = (v3874 ^ v3852)
   t53 = (v3892 ^ v3888)
   t54 = (v3894 * v3888)
   t55 = (v3905 >> 0x3c)
   t56 = (v3914 >> 0x20)
   t57 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t58 = (v3881 * v3843)
   t59 = (v3930 ^ v3342)
   t60 = (v3923 ^ v3901)
   t61 = (v3952 * v3888)
   t62 = (v3965 ^ v3963)
   t63 = (v3967 * v3963)
   t64 = (v3978 >> 0x3c)
   t65 = (v3987 >> 0x20)
   t66 = (v3989 >> (zext<64>(extract<7:0>(v3980)) & 0x3f))
   t67 = (v3996 ^ v3974)
   t68 = (v4003 * v3963)
   t69 = (v3959 ^ v4010)
   t70 = (v4023 ^ v4021)
   t71 = (v4025 * v4021)
   t72 = (v4036 >> 0x3c)
   t73 = (v4045 >> 0x20)
   t74 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
   t75 = (v4061 ^ v4014)
   t76 = (v4054 ^ v4032)
   t77 = (v4070 * v4021)
   t78 = (v4077 ^ v4010)
   t79 = (v4088 ^ v4081)
   t80 = (v4097 + v3934)
   t81 = (v4099 * v3639)
   t82 = (v4090 | v4063)
   t83 = concat(0x0, ((v4123 == 1) ? 0x1 : 0x0))
   t84 = (v4129 ^ v4127)
   t85 = (v4133 * v4127)
   t86 = (v4144 >> 0x3c)
   t87 = (v4153 >> 0x20)
   t88 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t89 = (v4162 ^ v4140)
   t90 = (v4169 * v4127)
   t91 = (v4176 ^ v4010)
   t92 = concat(0x0, ((v4202 == 1) ? 0x1 : 0x0))
   t93 = (v4210 ^ v4208)
   t94 = (v4212 * v4208)
   t95 = (v4223 >> 0x3c)
   t96 = (v4232 >> 0x20)
   t97 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t98 = zext<?>(v4248)
   t99 = (v4241 ^ v4219)
  t100 = (v4267 * v4208)
  t101 = (v4274 ^ v4010)
  t102 = (v4296 - v4107)
  t103 = (v4306 + v4298)
  t104 = (v4320 ^ v4316)
  t105 = (v4322 * v4316)
  t106 = (v4333 >> 0x3c)
  t107 = (v4342 >> 0x20)
  t108 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
  t109 = (v4308 * v4249)
  t110 = (v4358 + v4107)
  t111 = (v4351 ^ v4329)
  t112 = (v4370 * v4316)
  t113 = (v4383 ^ v4381)
  t114 = (v4385 * v4381)
  t115 = (v4396 >> 0x3c)
  t116 = (v4405 >> 0x20)
  t117 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
  t118 = (v4414 ^ v4392)
  t119 = (v4421 * v4381)
  t120 = (v4428 ^ v4377)
  t121 = (v4441 ^ v4439)
  t122 = (v4443 * v4439)
  t123 = (v4454 >> 0x3c)
  t124 = (v4463 >> 0x20)
  t125 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
  t126 = (v4479 ^ v4432)
  t127 = (v4472 ^ v4450)
  t128 = (v4488 * v4439)
  t129 = (v4495 ^ v4377)
  t130 = (v4506 ^ v4499)
  t131 = (v4508 | v4481)
  t132 = (v4524 ^ v4522)
  t133 = (v4526 * v4522)
  t134 = (v4537 >> 0x3c)
  t135 = (v4546 >> 0x20)
  t136 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
  t137 = (v4555 ^ v4533)
  t138 = (v4562 * v4522)
  t139 = (v4569 ^ v4377)
  t140 = (v4580 ^ v4573)
  t141 = (v4609 - v4362)
  t142 = (v4582 | v4515)
  t143 = concat(0x0, ((v4635 == 1) ? 0x1 : 0x0))
  t144 = (v4641 ^ v4639)
  t145 = (v4643 * v4639)
  t146 = (v4654 >> 0x3c)
  t147 = (v4663 >> 0x20)
  t148 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
  t149 = zext<?>(v4679)
  t150 = (v4672 ^ v4650)
  t151 = (v4700 * v4639)
  t152 = (v4707 ^ v4377)
  t153 = (v4729 - v4362)
  t154 = (v4731 - v4619)
  t155 = (v4800 + v4739)
  t156 = (v4802 * v4687)
  t157 = (v4619 + v4810)
  t158 = (v4816 - v4814)
  t159 = (v4818 - v4362)
  t160 = (v5179 - v4362)
  t161 = (v5181 - v4619)
  t162 = (v5189 - v4810)
  t163 = (v5213 + v5205)
  t164 = (v4362 + v2792)
  t165 = (v5223 + v4814)
  t166 = (v5247 + v5239)
  t167 = zext<?>(v5284)
  t168 = zext<?>(v5287)
  t169 = zext<?>(v5297)
  t170 = zext<?>(v5300)
  t171 = zext<?>(v5308)
  t172 = zext<?>(v5317)
  t173 = zext<?>(v5326)
  t174 = zext<?>(v5334)
  t175 = zext<?>(v5343)
  t176 = zext<?>(v5352)
  t177 = zext<?>(v5361)
  t178 = (v5369 >> 0x18)
  t179 = zext<?>(v5378)
  t180 = zext<?>(v5381)
  t181 = (v5389 >> 0x17)
  t182 = zext<?>(v5400)
  t183 = concat(0x0, (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5450)
  t185 = zext<?>(v5461)
  t186 = zext<?>(v5470)
  t187 = (v5471 << 0x18)
  t188 = (v5362 | v5481)
  t189 = zext<?>(v5504)
  t190 = zext<?>(v5512)
  t191 = zext<?>(v5521)
  t192 = zext<?>(v5529)
  t193 = zext<?>(v5537)
  t194 = zext<?>(v5546)
  t195 = (v5556 >> 0x30)
  t196 = (v5554 >> 0x2f)
  t197 = zext<?>(v5572)
  t198 = concat(0x0, ((v5593 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v5597)
  t200 = concat(0x0, (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v5622)
  t202 = zext<?>(v5630)
  t203 = concat(extract<63:16>(v5558), (extract<15:0>(v5558) + zext<?>(v5640)))
  t204 = zext<?>(v5654)
  t205 = (v5663 & v5488)
  t206 = zext<?>(v5672)
  t207 = (v5673 << 0x30)
  t208 = (v5665 | v5681)
  t209 = (v5706 * v5708)
  t210 = (v5710 - v5688)
  t211 = (v5722 * v5724)
  t212 = (v5688 + v5726)
  t213 = (v5708 - v5730)
  t214 = (v5746 * v4249)
  t215 = (v5754 - v5730)
  t216 = (v5756 - v5750)
  t217 = (v5750 + v5774)
  t218 = (v5730 + v5778)
  t219 = (v5748 - v5778)
  t220 = (v5788 * v5802)
  t221 = (v5750 + v5726)
  t222 = (v5714 - v5813)
  t223 = (v5821 - v5774)
  t224 = (v5780 + v5809)
  t225 = (v5829 - v5809)
  t226 = (v5918 & v5910)
  t227 = (v5920 - v5927)
  t228 = (v5943 * v5927)
  t229 = (v5945 - v5937)
  t230 = (v5949 * v5796)
  t231 = (v5957 + v5937)
  t232 = (v5969 * v5927)
  t233 = (v5975 * v5927)
  t234 = (v5927 + v5961)
  t235 = (v5971 - v5961)
  t236 = (v5977 - v5961)
  t237 = (v6086 * v5724)
  t238 = (v6100 - v6116)
  t239 = (v6108 - v6116)
  t240 = (v6116 + v6050)
  t241 = -(v6168)
  t242 = (v6182 * v5724)
  t243 = (v6188 + v6184)
  t244 = (v6190 * v6198)
  t245 = (v6184 - v6200)
  t246 = (v6223 + v6215)
  t247 = (v5941 | v6198)
  t248 = (v6120 * v6248)
  t249 = (v6128 - v6255)
  t250 = (v6160 + v6255)
  t251 = (v6259 * v5796)
  t252 = (v6267 + v6277)
  t253 = (v6289 - v6281)
  t254 = (v6313 - v6311)
  t255 = (v6323 + v6315)
  t256 = (v6325 * v6198)
  t257 = (v6311 + v6333)
  t258 = (v6350 - v6348)
  t259 = (v6360 + v6352)
  t260 = (v6248 | v6275)
  t261 = (v6178 + v6168)
  t262 = (v6396 - v6377)
  t263 = (v6398 * v6275)
  t264 = (v6362 * v6275)
  t265 = (v6215 - v6233)
  t266 = (v6433 + v6425)
  t267 = (v6435 * v6275)
  t268 = (v6509 + v6348)
  t269 = (v6511 + v6421)
  t270 = (v6538 - v6530)
  t271 = (v6548 - v6348)
  t272 = (v6550 - v6421)
  t273 = (v6589 + v6581)
  t274 = (v6370 | v3628)
  t275 = (v6668 - v6670)
  t276 = (v6661 * v6672)
  t277 = (v6684 - v6670)
  t278 = (v6686 - v6680)
  t279 = (v6672 - v6680)
  t280 = (v6730 - v6303)
  t281 = (v6425 - v6443)
  t282 = (v6801 + v6793)
  t283 = (v6815 + v6823)
  t284 = (v6680 + v6877)
  t285 = (v6914 + v6303)
  t286 = (v6943 * v6945)
  t287 = (v6974 - v6976)
  t288 = (v6986 + v6978)
  t289 = (v6998 + v7006)
  t290 = (v7060 * v7062)
  t291 = (v7134 - v7136)
  t292 = (v7146 + v7138)
  t293 = (v7162 + v7156)
  t294 = (v6643 - v7189)
  t295 = (v7189 + v7199)
  t296 = (v7191 - v7199)
  t297 = (v7219 + v7211)
  t298 = (v7254 + v7252)
  t299 = (v7256 + v6333)
  t300 = (v7264 + v6421)
  t301 = (v7290 + v7288)
  t302 = (v7340 * v7342)
  t303 = (v7344 + v2984)
  t304 = (v7348 + v6200)
  t305 = (v7356 + v6233)
  t306 = (v7364 + v6443)
  t307 = (v7396 + v7388)
  t308 = (v7398 + v5261)
  t309 = zext<?>(v8222)
  t310 = zext<?>(v8299)
  t311 = zext<?>(v8376)
  t312 = zext<?>(v8529)
  t313 = zext<?>(v8758)
  t314 = zext<?>(v8797)
  t315 = zext<?>(v8874)
  t316 = zext<?>(v8989)
  t317 = zext<?>(v9028)
  t318 = zext<?>(v9067)
  t319 = (v9213 << 0x23)
  t320 = (v9215 | v7448)
  t321 = (v9353 ^ v9201)
  t322 = (v9574 * v9572)
  t323 = (v9580 >> 0x20)
  t324 = (v9589 >> 0x3c)
  t325 = (v9582 >> (zext<64>(extract<7:0>(v9591)) & 0x3f))
  t326 = (v9598 ^ v9576)
  t327 = (v9605 * v9572)
  t328 = (v9612 ^ v9448)
  t329 = (v9668 * v9616)
  t330 = (v9674 ^ v9564)
  t331 = (v9676 ^ v9670)
  t332 = (v9710 * v9616)
  t333 = (v9716 - v9712)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2805)
  t419 = extract<55:48>(v2805)
  t420 = extract<47:40>(v2805)
  t421 = extract<39:32>(v2805)
  t422 = extract<31:24>(v2805)
  t423 = extract<23:16>(v2805)
  t424 = extract<15:8>(v2805)
  t425 = extract<63:56>(v2818)
  t426 = extract<55:48>(v2818)
  t427 = extract<47:40>(v2818)
  t428 = extract<39:32>(v2818)
  t429 = extract<31:24>(v2818)
  t430 = extract<23:16>(v2818)
  t431 = extract<15:8>(v2818)
  t432 = extract<63:56>(v2930)
  t433 = extract<55:48>(v2930)
  t434 = extract<47:40>(v2930)
  t435 = extract<39:32>(v2930)
  t436 = extract<31:24>(v2930)
  t437 = extract<23:16>(v2930)
  t438 = extract<15:8>(v2930)
  t439 = extract<63:56>(v2958)
  t440 = extract<55:48>(v2958)
  t441 = extract<47:40>(v2958)
  t442 = extract<39:32>(v2958)
  t443 = extract<31:24>(v2958)
  t444 = extract<23:16>(v2958)
  t445 = extract<15:8>(v2958)
  t446 = extract<63:56>(v2971)
  t447 = extract<55:48>(v2971)
  t448 = extract<47:40>(v2971)
  t449 = extract<39:32>(v2971)
  t450 = extract<31:24>(v2971)
  t451 = extract<23:16>(v2971)
  t452 = extract<15:8>(v2971)
  t453 = extract<63:56>(v3010)
  t454 = extract<55:48>(v3010)
  t455 = extract<47:40>(v3010)
  t456 = extract<39:32>(v3010)
  t457 = extract<31:24>(v3010)
  t458 = extract<23:16>(v3010)
  t459 = extract<15:8>(v3010)
  t460 = extract<63:56>(v3023)
  t461 = extract<55:48>(v3023)
  t462 = extract<47:40>(v3023)
  t463 = extract<39:32>(v3023)
  t464 = extract<31:24>(v3023)
  t465 = extract<23:16>(v3023)
  t466 = extract<15:8>(v3023)
  t467 = extract<63:56>(v3049)
  t468 = extract<55:48>(v3049)
  t469 = extract<47:40>(v3049)
  t470 = extract<39:32>(v3049)
  t471 = extract<31:24>(v3049)
  t472 = extract<23:16>(v3049)
  t473 = extract<15:8>(v3049)
  t474 = extract<63:56>(v3075)
  t475 = extract<55:48>(v3075)
  t476 = extract<47:40>(v3075)
  t477 = extract<39:32>(v3075)
  t478 = extract<31:24>(v3075)
  t479 = extract<23:16>(v3075)
  t480 = extract<15:8>(v3075)
  t481 = extract<63:56>(v3088)
  t482 = extract<55:48>(v3088)
  t483 = extract<47:40>(v3088)
  t484 = extract<39:32>(v3088)
  t485 = extract<31:24>(v3088)
  t486 = extract<23:16>(v3088)
  t487 = extract<15:8>(v3088)
  t488 = extract<7:0>(v2958)
  t489 = extract<31:0>(v2958)
  t490 = (v3606 - v3613)
  t491 = (extract<31:0>(v3625) & extract<31:0>(v3531))
  t492 = extract<63:56>(v3628)
  t493 = extract<55:48>(v3628)
  t494 = extract<47:40>(v3628)
  t495 = extract<39:32>(v3628)
  t496 = extract<31:24>(v3627)
  t497 = extract<23:16>(v3627)
  t498 = extract<15:8>(v3627)
  t499 = extract<63:56>(v3745)
  t500 = extract<55:48>(v3745)
  t501 = extract<47:40>(v3745)
  t502 = extract<39:32>(v3745)
  t503 = extract<31:24>(v3745)
  t504 = extract<23:16>(v3745)
  t505 = extract<15:8>(v3745)
  t506 = extract<63:56>(v3934)
  t507 = extract<55:48>(v3934)
  t508 = extract<47:40>(v3934)
  t509 = extract<39:32>(v3934)
  t510 = extract<31:24>(v3934)
  t511 = extract<23:16>(v3934)
  t512 = extract<15:8>(v3934)
  t513 = (v4180 - v4187)
  t514 = (extract<31:0>(v4206) & extract<31:0>(v4125))
  t515 = extract<63:56>(v4249)
  t516 = extract<55:48>(v4249)
  t517 = extract<47:40>(v4249)
  t518 = extract<39:32>(v4249)
  t519 = extract<31:24>(v4248)
  t520 = extract<23:16>(v4248)
  t521 = extract<15:8>(v4248)
  t522 = extract<63:56>(v4278)
  t523 = extract<55:48>(v4278)
  t524 = extract<47:40>(v4278)
  t525 = extract<39:32>(v4278)
  t526 = extract<31:24>(v4278)
  t527 = extract<23:16>(v4278)
  t528 = extract<15:8>(v4278)
  t529 = (extract<31:0>(v4637) & 0x1)
  t530 = extract<63:56>(v4680)
  t531 = extract<55:48>(v4680)
  t532 = extract<47:40>(v4680)
  t533 = extract<39:32>(v4680)
  t534 = extract<31:24>(v4679)
  t535 = extract<23:16>(v4679)
  t536 = extract<15:8>(v4679)
  t537 = extract<63:56>(v4711)
  t538 = extract<55:48>(v4711)
  t539 = extract<47:40>(v4711)
  t540 = extract<39:32>(v4711)
  t541 = extract<31:24>(v4711)
  t542 = extract<23:16>(v4711)
  t543 = extract<15:8>(v4711)
  t544 = extract<63:56>(v5261)
  t545 = extract<55:48>(v5261)
  t546 = extract<47:40>(v5261)
  t547 = extract<39:32>(v5261)
  t548 = extract<31:24>(v5261)
  t549 = extract<23:16>(v5261)
  t550 = extract<15:8>(v5261)
  t551 = extract<31:0>(v5282)
  t552 = (v5284 & 0xffffff)
  t553 = (v5297 & 0x4abc1a)
  t554 = (v5300 + v5300)
  t555 = (0x4abc1a + extract<31:0>(v5282))
  t556 = (v5317 & 0xffffff)
  t557 = -(v5308)
  t558 = (v5334 + extract<31:0>(v4318))
  t559 = (v5343 + 0x4abc1a)
  t560 = (v5352 & 0xffffff)
  t561 = extract<31:0>(v5371)
  t562 = (v5378 & 0xffffff)
  t563 = (extract<31:0>(v5393) & 0x6a45ba)
  t564 = (v5361 - v5326)
  t565 = (v5326 - v5287)
  t566 = ((extract<31:0>(v5371) + 0x3522dd) + zext<?>(v5444))
  t567 = (v5450 - v5400)
  t568 = (v5461 - extract<31:0>(v5423))
  t569 = (v5400 | extract<31:0>(v5423))
  t570 = (v5504 + 0xb59619a8)
  t571 = (v5470 & 0xffffff)
  t572 = (v5450 & 0xffffff)
  t573 = -(v5512)
  t574 = (v5537 & 0xffffff)
  t575 = (extract<31:0>(v5565) & 0x1bdc6)
  t576 = (v5546 - 0x5a2968)
  t577 = (extract<31:0>(v5595) & extract<31:0>(v5423))
  t578 = (v5521 - v5529)
  t579 = (extract<31:0>(v5620) | v5597)
  t580 = (v5622 | v5572)
  t581 = (v5529 - v5381)
  t582 = (extract<31:0>(v5646) - v5630)
  t583 = (v5654 + 0x5ee3)
  t584 = extract<63:56>(v5688)
  t585 = extract<55:48>(v5688)
  t586 = extract<47:40>(v5688)
  t587 = extract<39:32>(v5688)
  t588 = extract<31:24>(v5688)
  t589 = extract<23:16>(v5688)
  t590 = extract<15:8>(v5688)
  t591 = extract<63:56>(v5859)
  t592 = extract<55:48>(v5859)
  t593 = extract<47:40>(v5859)
  t594 = extract<39:32>(v5859)
  t595 = extract<31:24>(v5859)
  t596 = extract<23:16>(v5859)
  t597 = extract<15:8>(v5859)
  t598 = extract<63:56>(v6029)
  t599 = extract<55:48>(v6029)
  t600 = extract<47:40>(v6029)
  t601 = extract<39:32>(v6029)
  t602 = extract<31:24>(v6029)
  t603 = extract<23:16>(v6029)
  t604 = extract<15:8>(v6029)
  t605 = extract<63:56>(v6200)
  t606 = extract<55:48>(v6200)
  t607 = extract<47:40>(v6200)
  t608 = extract<39:32>(v6200)
  t609 = extract<31:24>(v6200)
  t610 = extract<23:16>(v6200)
  t611 = extract<15:8>(v6200)
  t612 = extract<63:56>(v6233)
  t613 = extract<55:48>(v6233)
  t614 = extract<47:40>(v6233)
  t615 = extract<39:32>(v6233)
  t616 = extract<31:24>(v6233)
  t617 = extract<23:16>(v6233)
  t618 = extract<15:8>(v6233)
  t619 = extract<63:56>(v6333)
  t620 = extract<55:48>(v6333)
  t621 = extract<47:40>(v6333)
  t622 = extract<39:32>(v6333)
  t623 = extract<31:24>(v6333)
  t624 = extract<23:16>(v6333)
  t625 = extract<15:8>(v6333)
  t626 = extract<63:56>(v6377)
  t627 = extract<55:48>(v6377)
  t628 = extract<47:40>(v6377)
  t629 = extract<39:32>(v6377)
  t630 = extract<31:24>(v6377)
  t631 = extract<23:16>(v6377)
  t632 = extract<15:8>(v6377)
  t633 = extract<63:56>(v6406)
  t634 = extract<55:48>(v6406)
  t635 = extract<47:40>(v6406)
  t636 = extract<39:32>(v6406)
  t637 = extract<31:24>(v6406)
  t638 = extract<23:16>(v6406)
  t639 = extract<15:8>(v6406)
  t640 = extract<63:56>(v6443)
  t641 = extract<55:48>(v6443)
  t642 = extract<47:40>(v6443)
  t643 = extract<39:32>(v6443)
  t644 = extract<31:24>(v6443)
  t645 = extract<23:16>(v6443)
  t646 = extract<15:8>(v6443)
  t647 = extract<63:56>(v6421)
  t648 = extract<55:48>(v6421)
  t649 = extract<47:40>(v6421)
  t650 = extract<39:32>(v6421)
  t651 = extract<31:24>(v6421)
  t652 = extract<23:16>(v6421)
  t653 = extract<15:8>(v6421)
  t654 = extract<63:56>(v6895)
  t655 = extract<55:48>(v6895)
  t656 = extract<47:40>(v6895)
  t657 = extract<39:32>(v6895)
  t658 = extract<31:24>(v6895)
  t659 = extract<23:16>(v6895)
  t660 = extract<15:8>(v6895)
  t661 = extract<63:56>(v6924)
  t662 = extract<55:48>(v6924)
  t663 = extract<47:40>(v6924)
  t664 = extract<39:32>(v6924)
  t665 = extract<31:24>(v6924)
  t666 = extract<23:16>(v6924)
  t667 = extract<15:8>(v6924)
  t668 = extract<63:56>(v6955)
  t669 = extract<55:48>(v6955)
  t670 = extract<47:40>(v6955)
  t671 = extract<39:32>(v6955)
  t672 = extract<31:24>(v6955)
  t673 = extract<23:16>(v6955)
  t674 = extract<15:8>(v6955)
  t675 = extract<63:56>(v7010)
  t676 = extract<55:48>(v7010)
  t677 = extract<47:40>(v7010)
  t678 = extract<39:32>(v7010)
  t679 = extract<31:24>(v7010)
  t680 = extract<23:16>(v7010)
  t681 = extract<15:8>(v7010)
  t682 = extract<63:56>(v7072)
  t683 = extract<55:48>(v7072)
  t684 = extract<47:40>(v7072)
  t685 = extract<39:32>(v7072)
  t686 = extract<31:24>(v7072)
  t687 = extract<23:16>(v7072)
  t688 = extract<15:8>(v7072)
  t689 = extract<63:56>(v7170)
  t690 = extract<55:48>(v7170)
  t691 = extract<47:40>(v7170)
  t692 = extract<39:32>(v7170)
  t693 = extract<31:24>(v7170)
  t694 = extract<23:16>(v7170)
  t695 = extract<15:8>(v7170)
  t696 = extract<63:56>(v7233)
  t697 = extract<55:48>(v7233)
  t698 = extract<47:40>(v7233)
  t699 = extract<39:32>(v7233)
  t700 = extract<31:24>(v7233)
  t701 = extract<23:16>(v7233)
  t702 = extract<15:8>(v7233)
  t703 = extract<63:56>(v7300)
  t704 = extract<55:48>(v7300)
  t705 = extract<47:40>(v7300)
  t706 = extract<39:32>(v7300)
  t707 = extract<31:24>(v7300)
  t708 = extract<23:16>(v7300)
  t709 = extract<15:8>(v7300)
  t710 = extract<63:56>(v7442)
  t711 = extract<55:48>(v7442)
  t712 = extract<47:40>(v7442)
  t713 = extract<39:32>(v7442)
  t714 = extract<31:24>(v7442)
  t715 = extract<23:16>(v7442)
  t716 = extract<15:8>(v7442)
  t717 = extract<63:56>(v7448)
  t718 = extract<55:48>(v7448)
  t719 = extract<47:40>(v7448)
  t720 = extract<39:32>(v7448)
  t721 = extract<31:24>(v7448)
  t722 = extract<23:16>(v7448)
  t723 = extract<15:8>(v7448)
  t724 = extract<63:56>(v7454)
  t725 = extract<55:48>(v7454)
  t726 = extract<47:40>(v7454)
  t727 = extract<39:32>(v7454)
  t728 = extract<31:24>(v7454)
  t729 = extract<23:16>(v7454)
  t730 = extract<15:8>(v7454)
  t731 = extract<63:56>(v7462)
  t732 = extract<55:48>(v7462)
  t733 = extract<47:40>(v7462)
  t734 = extract<39:32>(v7462)
  t735 = extract<31:24>(v7462)
  t736 = extract<23:16>(v7462)
  t737 = extract<15:8>(v7462)
  t738 = extract<63:56>(v7474)
  t739 = extract<55:48>(v7474)
  t740 = extract<47:40>(v7474)
  t741 = extract<39:32>(v7474)
  t742 = extract<31:24>(v7474)
  t743 = extract<23:16>(v7474)
  t744 = extract<15:8>(v7474)
  t745 = extract<63:56>(v7742)
  t746 = extract<55:48>(v7742)
  t747 = extract<47:40>(v7742)
  t748 = extract<39:32>(v7742)
  t749 = extract<31:24>(v7742)
  t750 = extract<23:16>(v7742)
  t751 = extract<15:8>(v7742)
  t752 = extract<63:56>(v7789)
  t753 = extract<55:48>(v7789)
  t754 = extract<47:40>(v7789)
  t755 = extract<39:32>(v7789)
  t756 = extract<31:24>(v7789)
  t757 = extract<23:16>(v7789)
  t758 = extract<15:8>(v7789)
  t759 = extract<63:56>(v7492)
  t760 = extract<55:48>(v7492)
  t761 = extract<47:40>(v7492)
  t762 = extract<39:32>(v7492)
  t763 = extract<31:24>(v7492)
  t764 = extract<23:16>(v7492)
  t765 = extract<15:8>(v7492)
  t766 = extract<63:56>(v7472)
  t767 = extract<55:48>(v7472)
  t768 = extract<47:40>(v7472)
  t769 = extract<39:32>(v7472)
  t770 = extract<31:24>(v7472)
  t771 = extract<23:16>(v7472)
  t772 = extract<15:8>(v7472)
  t773 = extract<63:56>(v7867)
  t774 = extract<55:48>(v7867)
  t775 = extract<47:40>(v7867)
  t776 = extract<39:32>(v7867)
  t777 = extract<31:24>(v7867)
  t778 = extract<23:16>(v7867)
  t779 = extract<15:8>(v7867)
  t780 = extract<63:56>(v7476)
  t781 = extract<55:48>(v7476)
  t782 = extract<47:40>(v7476)
  t783 = extract<39:32>(v7476)
  t784 = extract<31:24>(v7476)
  t785 = extract<23:16>(v7476)
  t786 = extract<15:8>(v7476)
  t787 = extract<63:56>(v7478)
  t788 = extract<55:48>(v7478)
  t789 = extract<47:40>(v7478)
  t790 = extract<39:32>(v7478)
  t791 = extract<31:24>(v7478)
  t792 = extract<23:16>(v7478)
  t793 = extract<15:8>(v7478)
  t794 = extract<63:56>(v7484)
  t795 = extract<55:48>(v7484)
  t796 = extract<47:40>(v7484)
  t797 = extract<39:32>(v7484)
  t798 = extract<31:24>(v7484)
  t799 = extract<23:16>(v7484)
  t800 = extract<15:8>(v7484)
  t801 = extract<63:56>(v7864)
  t802 = extract<55:48>(v7864)
  t803 = extract<47:40>(v7864)
  t804 = extract<39:32>(v7864)
  t805 = extract<31:24>(v7864)
  t806 = extract<23:16>(v7864)
  t807 = extract<15:8>(v7864)
  t808 = extract<63:56>(v7494)
  t809 = extract<55:48>(v7494)
  t810 = extract<47:40>(v7494)
  t811 = extract<39:32>(v7494)
  t812 = extract<31:24>(v7494)
  t813 = extract<23:16>(v7494)
  t814 = extract<15:8>(v7494)
  t815 = extract<63:56>(v7498)
  t816 = extract<55:48>(v7498)
  t817 = extract<47:40>(v7498)
  t818 = extract<39:32>(v7498)
  t819 = extract<31:24>(v7498)
  t820 = extract<23:16>(v7498)
  t821 = extract<15:8>(v7498)
  t822 = concat(v7555, v7556, v7557, v7558, v7559, v7560, v7561, v7562, v7536, v7537, v7538, v7539, v7540, v7541, v7542, v7543)
  t823 = concat(v7585, v7586, v7587, v7588, v7589, v7590, v7591, v7592, v7566, v7567, v7568, v7569, v7570, v7571, v7572, v7573)
  t824 = concat(v7626, v7627, v7628, v7629, v7630, v7631, v7632, v7633, v7615, v7616, v7617, v7618, v7619, v7620, v7621, v7622)
  t825 = concat(v7732, v7733, v7734, v7735, v7736, v7737, v7738, v7739, v7694, v7695, v7696, v7697, v7698, v7699, v7700, v7701)
  t826 = concat(v7922, v7923, v7924, v7925, v7926, v7927, v7928, v7929, v7911, v7912, v7913, v7914, v7915, v7916, v7917, v7918)
  t827 = concat(v7944, v7945, v7946, v7947, v7948, v7949, v7950, v7951, v7933, v7934, v7935, v7936, v7937, v7938, v7939, v7940)
  t828 = concat(v7985, v7986, v7987, v7988, v7989, v7990, v7991, v7992, v7966, v7967, v7968, v7969, v7970, v7971, v7972, v7973)
  t829 = concat(v8045, v8046, v8047, v8048, v8049, v8050, v8051, v8052, v8026, v8027, v8028, v8029, v8030, v8031, v8032, v8033)
  t830 = concat(v8075, v8076, v8077, v8078, v8079, v8080, v8081, v8082, v8056, v8057, v8058, v8059, v8060, v8061, v8062, v8063)
  t831 = concat(v8086, v8087, v8088, v8089, v8090, v8091, v8092, v8093, v8067, v8068, v8069, v8070, v8071, v8072, v8073, v8074)
  t832 = extract<63:56>(v9203)
  t833 = extract<55:48>(v9203)
  t834 = extract<47:40>(v9203)
  t835 = extract<39:32>(v9203)
  t836 = extract<31:24>(v9203)
  t837 = extract<23:16>(v9203)
  t838 = extract<15:8>(v9203)
  t839 = extract<63:56>(v9211)
  t840 = extract<55:48>(v9211)
  t841 = extract<47:40>(v9211)
  t842 = extract<39:32>(v9211)
  t843 = extract<31:24>(v9211)
  t844 = extract<23:16>(v9211)
  t845 = extract<15:8>(v9211)
  t846 = extract<63:56>(v9209)
  t847 = extract<55:48>(v9209)
  t848 = extract<47:40>(v9209)
  t849 = extract<39:32>(v9209)
  t850 = extract<31:24>(v9209)
  t851 = extract<23:16>(v9209)
  t852 = extract<15:8>(v9209)
  t853 = extract<63:56>(v9222)
  t854 = extract<55:48>(v9222)
  t855 = extract<47:40>(v9222)
  t856 = extract<39:32>(v9222)
  t857 = extract<31:24>(v9222)
  t858 = extract<23:16>(v9222)
  t859 = extract<15:8>(v9222)
  t860 = extract<63:56>(v9201)
  t861 = extract<55:48>(v9201)
  t862 = extract<47:40>(v9201)
  t863 = extract<39:32>(v9201)
  t864 = extract<31:24>(v9201)
  t865 = extract<23:16>(v9201)
  t866 = extract<15:8>(v9201)
  t867 = extract<63:56>(v9355)
  t868 = extract<55:48>(v9355)
  t869 = extract<47:40>(v9355)
  t870 = extract<39:32>(v9355)
  t871 = extract<31:24>(v9355)
  t872 = extract<23:16>(v9355)
  t873 = extract<15:8>(v9355)
  t874 = extract<63:56>(v9454)
  t875 = extract<55:48>(v9454)
  t876 = extract<47:40>(v9454)
  t877 = extract<39:32>(v9454)
  t878 = extract<31:24>(v9454)
  t879 = extract<23:16>(v9454)
  t880 = extract<15:8>(v9454)
  t881 = extract<63:56>(v9430)
  t882 = extract<55:48>(v9430)
  t883 = extract<47:40>(v9430)
  t884 = extract<39:32>(v9430)
  t885 = extract<31:24>(v9430)
  t886 = extract<23:16>(v9430)
  t887 = extract<15:8>(v9430)
  t888 = extract<63:56>(v9438)
  t889 = extract<55:48>(v9438)
  t890 = extract<47:40>(v9438)
  t891 = extract<39:32>(v9438)
  t892 = extract<31:24>(v9438)
  t893 = extract<23:16>(v9438)
  t894 = extract<15:8>(v9438)
  t895 = extract<63:56>(v9470)
  t896 = extract<55:48>(v9470)
  t897 = extract<47:40>(v9470)
  t898 = extract<39:32>(v9470)
  t899 = extract<31:24>(v9470)
  t900 = extract<23:16>(v9470)
  t901 = extract<15:8>(v9470)
  t902 = extract<63:56>(v9468)
  t903 = extract<55:48>(v9468)
  t904 = extract<47:40>(v9468)
  t905 = extract<39:32>(v9468)
  t906 = extract<31:24>(v9468)
  t907 = extract<23:16>(v9468)
  t908 = extract<15:8>(v9468)
  t909 = extract<63:56>(v9570)
  t910 = extract<55:48>(v9570)
  t911 = extract<47:40>(v9570)
  t912 = extract<39:32>(v9570)
  t913 = extract<31:24>(v9570)
  t914 = extract<23:16>(v9570)
  t915 = extract<15:8>(v9570)
  t916 = extract<7:0>(v9712)
  t917 = (0x2 * extract<7:0>(v9712))
  t918 = (0x3 * extract<7:0>(v9712))
  t919 = (0x4 * extract<7:0>(v9712))
  t920 = (0x5 * extract<7:0>(v9712))
  t921 = (0x6 * extract<7:0>(v9712))
  t922 = (0x7 * extract<7:0>(v9712))
  t923 = (0x8 * extract<7:0>(v9712))
  t924 = (0x9 * extract<7:0>(v9712))
  t925 = (0xa * extract<7:0>(v9712))
  t926 = (0xb * extract<7:0>(v9712))
  t927 = (0xc * extract<7:0>(v9712))
  t928 = (0xd * extract<7:0>(v9712))
  t929 = (0xe * extract<7:0>(v9712))
  t930 = (0xf * extract<7:0>(v9712))
  t931 = (0x10 * extract<7:0>(v9712))
  t932 = (0x11 * extract<7:0>(v9712))
  t933 = (0x12 * extract<7:0>(v9712))
  t934 = (0x13 * extract<7:0>(v9712))
  t935 = (0x14 * extract<7:0>(v9712))
  t936 = (0x15 * extract<7:0>(v9712))
  t937 = (0x16 * extract<7:0>(v9712))
  t938 = (0x17 * extract<7:0>(v9712))
  t939 = (0x18 * extract<7:0>(v9712))
  t940 = (0x19 * extract<7:0>(v9712))
  t941 = (0x1a * extract<7:0>(v9712))
  t942 = (0x1b * extract<7:0>(v9712))
  t943 = (0x1c * extract<7:0>(v9712))
  t944 = (0x1d * extract<7:0>(v9712))
  t945 = (0x1e * extract<7:0>(v9712))
  t946 = (0x1f * extract<7:0>(v9712))
  t947 = (0x20 * extract<7:0>(v9712))
  t948 = (0x21 * extract<7:0>(v9712))
  t949 = (0x22 * extract<7:0>(v9712))
  t950 = (0x23 * extract<7:0>(v9712))
  t951 = (0x24 * extract<7:0>(v9712))
  t952 = (0x25 * extract<7:0>(v9712))
  t953 = (0x26 * extract<7:0>(v9712))
  t954 = (0x27 * extract<7:0>(v9712))
  t955 = (0x28 * extract<7:0>(v9712))
  t956 = (0x29 * extract<7:0>(v9712))
  t957 = (0x2a * extract<7:0>(v9712))
  t958 = (0x2b * extract<7:0>(v9712))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429aed55: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409d99e1: mov rbp, rsp
    rbp = v2770;

    // 0x1409d99eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409d99f3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409d99fc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409d9a05: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1409d9a0d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1409d9a4e: mov rax, rbx
    rax = v2831;

    // 0x1409d9a80: imul r8, qword ptr [r12 + 0x170]
    r8 = t1;

    // 0x1409d9a9c: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1409d9aa5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1409d9ab1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1409d9ac0: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1409d9acc: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1409d9adb: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1409d9af9: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1409d9b17: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1409d9b23: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1409d9b80: mov rdx, rdi
    rdx = v3185;

    // 0x1409d9b93: imul r8, rax
    r8 = v3205;

    // 0x1409d9bc5: add rcx, r9
    rcx = v3260;

    // 0x1409d9bd2: mov rax, qword ptr [rdx + rcx]
    rax = t2;

    // 0x1409d9be0: mov r9, rax
    r9 = v3293;

    // 0x1409d9be3: xor r9, rdx
    r9 = t3;

    // 0x1409d9be6: imul r9, rdx
    r9 = t4;

    // 0x1409d9bea: mov rcx, r9
    rcx = v3306;

    // 0x1409d9bed: shr rcx, 0x3c
    rcx = t5;

    // 0x1409d9bf1: mov r8, r9
    r8 = v3306;

    // 0x1409d9bf4: shr r8, 0x20
    r8 = t6;

    // 0x1409d9bf8: shr r8, cl
    r8 = t7;

    // 0x1409d9bfb: xor r8, r9
    r8 = t8;

    // 0x1409d9bfe: imul r8, rdx
    r8 = t9;

    // 0x1409d9c0c: mov r9, rax
    r9 = v3293;

    // 0x1409d9c0f: xor r9, rdx
    r9 = t10;

    // 0x1409d9c12: imul r9, rdx
    r9 = t11;

    // 0x1409d9c16: mov rcx, r9
    rcx = v3357;

    // 0x1409d9c19: shr rcx, 0x3c
    rcx = t12;

    // 0x1409d9c1d: mov r10, r9
    r10 = v3357;

    // 0x1409d9c20: shr r10, 0x20
    r10 = t13;

    // 0x1409d9c24: shr r10, cl
    r10 = t14;

    // 0x1409d9c27: xor r10, r9
    r10 = t15;

    // 0x1409d9c2a: imul r10, rdx
    r10 = t16;

    // 0x1409d9c2e: xor r10, r8
    r10 = t17;

    // 0x1409d9c3b: xor r11, r10
    r11 = t18;

    // 0x1409d9c48: mov r9, rax
    r9 = v3293;

    // 0x1409d9c4b: xor r9, rdx
    r9 = t19;

    // 0x1409d9c4e: imul r9, rdx
    r9 = t20;

    // 0x1409d9c52: mov rcx, r9
    rcx = v3424;

    // 0x1409d9c55: shr rcx, 0x3c
    rcx = t21;

    // 0x1409d9c59: mov r10, r9
    r10 = v3424;

    // 0x1409d9c5c: shr r10, 0x20
    r10 = t22;

    // 0x1409d9c60: shr r10, cl
    r10 = t23;

    // 0x1409d9c63: xor r10, r9
    r10 = t24;

    // 0x1409d9c66: imul r10, rdx
    r10 = t25;

    // 0x1409d9c6a: xor r10, r8
    r10 = t26;

    // 0x1409d9c77: xor rcx, r10
    rcx = t27;

    // 0x1409d9ca4: or rcx, r11
    rcx = t28;

    // 0x1409d9ca7: sete r14b
    r14 = t29;

    // 0x1409d9cb5: mov r15, rax
    r15 = v3293;

    // 0x1409d9cbf: xor r15, r11
    r15 = t30;

    // 0x1409d9cc2: imul r15, r11
    r15 = t31;

    // 0x1409d9cc6: mov rcx, r15
    rcx = v3555;

    // 0x1409d9cc9: shr rcx, 0x3c
    rcx = t32;

    // 0x1409d9cd4: mov r12, r15
    r12 = v3555;

    // 0x1409d9cd7: shr r12, 0x20
    r12 = t33;

    // 0x1409d9cdb: shr r12, cl
    r12 = t34;

    // 0x1409d9cde: xor r12, r15
    r12 = t35;

    // 0x1409d9ce1: imul r12, r11
    r12 = t36;

    // 0x1409d9ce5: xor r12, r8
    r12 = t37;

    // 0x1409d9cfa: sete cl
    rcx = t38;

    // 0x1409d9cfd: and ecx, r14d
    rcx = t39;

    // 0x1409d9d00: imul r10, rcx
    r10 = t40;

    // 0x1409d9d04: mov r14, rcx
    r14 = v3628;

    // 0x1409d9d1b: sub rcx, r10
    rcx = t41;

    // 0x1409d9d28: add r11, rcx
    r11 = t42;

    // 0x1409d9d31: mov r12, qword ptr [rbp - 0x10]
    r12 = v3172;

    // 0x1409d9d35: imul r11, r12
    r11 = v3679;

    // 0x1409d9d39: sub r9, r11
    r9 = t43;

    // 0x1409d9d3c: sub r9, r10
    r9 = t44;

    // 0x1409d9d3f: add rdx, r10
    rdx = t45;

    // 0x1409d9d42: add rdx, r11
    rdx = t46;

    // 0x1409d9d49: add rdx, r9
    rdx = v3733;

    // 0x1409d9d5a: mov r15, rsi
    r15 = v2833;

    // 0x1409d9d91: imul rdi, r12
    rdi = v3794;

    // 0x1409d9da6: xor rax, rsi
    rax = t47;

    // 0x1409d9da9: imul rax, rsi
    rax = t48;

    // 0x1409d9dad: mov rcx, rax
    rcx = v3852;

    // 0x1409d9db0: shr rcx, 0x3c
    rcx = t49;

    // 0x1409d9db4: mov rdx, rax
    rdx = v3852;

    // 0x1409d9db7: shr rdx, 0x20
    rdx = t50;

    // 0x1409d9dbb: shr rdx, cl
    rdx = t51;

    // 0x1409d9dbe: xor rdx, rax
    rdx = t52;

    // 0x1409d9dcb: mov rax, qword ptr [rbp - 0x38]
    rax = v2958;

    // 0x1409d9dcf: mov r10, rax
    r10 = v3890;

    // 0x1409d9dd2: xor r10, r9
    r10 = t53;

    // 0x1409d9dd5: imul r10, r9
    r10 = t54;

    // 0x1409d9dd9: mov rcx, r10
    rcx = v3901;

    // 0x1409d9ddc: shr rcx, 0x3c
    rcx = t55;

    // 0x1409d9de0: mov rdi, r10
    rdi = v3901;

    // 0x1409d9de3: shr rdi, 0x20
    rdi = t56;

    // 0x1409d9de7: shr rdi, cl
    rdi = t57;

    // 0x1409d9dea: imul rdx, rsi
    rdx = t58;

    // 0x1409d9dee: xor rdx, r8
    rdx = t59;

    // 0x1409d9df8: xor rdi, r10
    rdi = t60;

    // 0x1409d9dfb: imul rdi, r9
    rdi = t61;

    // 0x1409d9e09: mov r9, rax
    r9 = v3890;

    // 0x1409d9e0c: xor r9, r8
    r9 = t62;

    // 0x1409d9e0f: imul r9, r8
    r9 = t63;

    // 0x1409d9e13: mov rcx, r9
    rcx = v3974;

    // 0x1409d9e16: shr rcx, 0x3c
    rcx = t64;

    // 0x1409d9e1a: mov rsi, r9
    rsi = v3974;

    // 0x1409d9e1d: shr rsi, 0x20
    rsi = t65;

    // 0x1409d9e21: shr rsi, cl
    rsi = t66;

    // 0x1409d9e24: xor rsi, r9
    rsi = t67;

    // 0x1409d9e27: imul rsi, r8
    rsi = t68;

    // 0x1409d9e2b: xor rdi, rsi
    rdi = t69;

    // 0x1409d9e38: mov r9, rax
    r9 = v3890;

    // 0x1409d9e3b: xor r9, r8
    r9 = t70;

    // 0x1409d9e3e: imul r9, r8
    r9 = t71;

    // 0x1409d9e42: mov rcx, r9
    rcx = v4032;

    // 0x1409d9e45: shr rcx, 0x3c
    rcx = t72;

    // 0x1409d9e49: mov r10, r9
    r10 = v4032;

    // 0x1409d9e4c: shr r10, 0x20
    r10 = t73;

    // 0x1409d9e50: shr r10, cl
    r10 = t74;

    // 0x1409d9e5d: xor rcx, rdi
    rcx = t75;

    // 0x1409d9e60: xor r10, r9
    r10 = t76;

    // 0x1409d9e63: imul r10, r8
    r10 = t77;

    // 0x1409d9e67: xor r10, rsi
    r10 = t78;

    // 0x1409d9e74: xor r8, r10
    r8 = t79;

    // 0x1409d9e81: add r9, rdx
    r9 = t80;

    // 0x1409d9e84: imul r9, r14
    r9 = t81;

    // 0x1409d9e8a: or r8, rcx
    r8 = t82;

    // 0x1409d9e8d: sete dil
    rdi = t83;

    // 0x1409d9e9b: mov r10, rax
    r10 = v3890;

    // 0x1409d9e9e: mov rbx, rax
    rbx = v3890;

    // 0x1409d9ea1: xor r10, r8
    r10 = t84;

    // 0x1409d9ea4: imul r10, r8
    r10 = t85;

    // 0x1409d9ea8: mov rcx, r10
    rcx = v4140;

    // 0x1409d9eab: shr rcx, 0x3c
    rcx = t86;

    // 0x1409d9eaf: mov r11, r10
    r11 = v4140;

    // 0x1409d9eb2: shr r11, 0x20
    r11 = t87;

    // 0x1409d9eb6: shr r11, cl
    r11 = t88;

    // 0x1409d9eb9: xor r11, r10
    r11 = t89;

    // 0x1409d9ebc: imul r11, r8
    r11 = t90;

    // 0x1409d9ec0: xor r11, rsi
    r11 = t91;

    // 0x1409d9ed2: sete al
    rax = t92;

    // 0x1409d9ed5: mov rdx, rax
    rdx = v4204;

    // 0x1409d9ee2: mov r10, rbx
    r10 = v4131;

    // 0x1409d9ee5: xor r10, r8
    r10 = t93;

    // 0x1409d9ee8: imul r10, r8
    r10 = t94;

    // 0x1409d9eec: mov rcx, r10
    rcx = v4219;

    // 0x1409d9eef: shr rcx, 0x3c
    rcx = t95;

    // 0x1409d9ef3: mov rax, r10
    rax = v4219;

    // 0x1409d9ef6: shr rax, 0x20
    rax = t96;

    // 0x1409d9efa: shr rax, cl
    rax = t97;

    // 0x1409d9efd: and edx, edi
    rdx = t98;

    // 0x1409d9f03: xor rax, r10
    rax = t99;

    // 0x1409d9f06: imul rax, r8
    rax = t100;

    // 0x1409d9f0a: xor rax, rsi
    rax = t101;

    // 0x1409d9f11: mov rcx, rax
    rcx = v4278;

    // 0x1409d9f14: sub rcx, r9
    rcx = t102;

    // 0x1409d9f21: add r8, rcx
    r8 = t103;

    // 0x1409d9f2e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2971;

    // 0x1409d9f32: mov r10, rbx
    r10 = v4318;

    // 0x1409d9f35: xor r10, rsi
    r10 = t104;

    // 0x1409d9f38: imul r10, rsi
    r10 = t105;

    // 0x1409d9f3c: mov rcx, r10
    rcx = v4329;

    // 0x1409d9f3f: shr rcx, 0x3c
    rcx = t106;

    // 0x1409d9f43: mov rdi, r10
    rdi = v4329;

    // 0x1409d9f46: shr rdi, 0x20
    rdi = t107;

    // 0x1409d9f4a: shr rdi, cl
    rdi = t108;

    // 0x1409d9f4d: imul r8, rdx
    r8 = t109;

    // 0x1409d9f51: add r8, r9
    r8 = t110;

    // 0x1409d9f54: xor rdi, r10
    rdi = t111;

    // 0x1409d9f57: imul rdi, rsi
    rdi = t112;

    // 0x1409d9f65: mov r10, rbx
    r10 = v4318;

    // 0x1409d9f68: xor r10, r9
    r10 = t113;

    // 0x1409d9f6b: imul r10, r9
    r10 = t114;

    // 0x1409d9f6f: mov rcx, r10
    rcx = v4392;

    // 0x1409d9f72: shr rcx, 0x3c
    rcx = t115;

    // 0x1409d9f76: mov rsi, r10
    rsi = v4392;

    // 0x1409d9f79: shr rsi, 0x20
    rsi = t116;

    // 0x1409d9f7d: shr rsi, cl
    rsi = t117;

    // 0x1409d9f80: xor rsi, r10
    rsi = t118;

    // 0x1409d9f83: imul rsi, r9
    rsi = t119;

    // 0x1409d9f87: xor rsi, rdi
    rsi = t120;

    // 0x1409d9f94: mov r10, rbx
    r10 = v4318;

    // 0x1409d9f97: xor r10, r9
    r10 = t121;

    // 0x1409d9f9a: imul r10, r9
    r10 = t122;

    // 0x1409d9f9e: mov rcx, r10
    rcx = v4450;

    // 0x1409d9fa1: shr rcx, 0x3c
    rcx = t123;

    // 0x1409d9fa5: mov r11, r10
    r11 = v4450;

    // 0x1409d9fa8: shr r11, 0x20
    r11 = t124;

    // 0x1409d9fac: shr r11, cl
    r11 = t125;

    // 0x1409d9fb9: xor rcx, rsi
    rcx = t126;

    // 0x1409d9fbc: xor r11, r10
    r11 = t127;

    // 0x1409d9fbf: imul r11, r9
    r11 = t128;

    // 0x1409d9fc3: xor r11, rdi
    r11 = t129;

    // 0x1409d9fd0: xor r9, r11
    r9 = t130;

    // 0x1409d9fd3: or r9, rcx
    r9 = t131;

    // 0x1409d9fe0: mov r10, rbx
    r10 = v4318;

    // 0x1409d9fe3: xor r10, rsi
    r10 = t132;

    // 0x1409d9fe6: imul r10, rsi
    r10 = t133;

    // 0x1409d9fea: mov rcx, r10
    rcx = v4533;

    // 0x1409d9fed: shr rcx, 0x3c
    rcx = t134;

    // 0x1409d9ff1: mov r11, r10
    r11 = v4533;

    // 0x1409d9ff4: shr r11, 0x20
    r11 = t135;

    // 0x1409d9ff8: shr r11, cl
    r11 = t136;

    // 0x1409d9ffb: xor r11, r10
    r11 = t137;

    // 0x1409d9ffe: imul r11, rsi
    r11 = t138;

    // 0x1409da002: xor r11, rdi
    r11 = t139;

    // 0x1409da00f: xor rcx, r11
    rcx = t140;

    // 0x1409da026: sub rsi, r8
    rsi = t141;

    // 0x1409da029: imul rsi, rax
    rsi = v4611;

    // 0x1409da02f: or rcx, r9
    rcx = t142;

    // 0x1409da032: sete al
    rax = t143;

    // 0x1409da03f: mov r10, rbx
    r10 = v4318;

    // 0x1409da042: xor r10, r9
    r10 = t144;

    // 0x1409da045: imul r10, r9
    r10 = t145;

    // 0x1409da049: mov rcx, r10
    rcx = v4650;

    // 0x1409da04c: shr rcx, 0x3c
    rcx = t146;

    // 0x1409da050: mov rdx, r10
    rdx = v4650;

    // 0x1409da053: shr rdx, 0x20
    rdx = t147;

    // 0x1409da057: shr rdx, cl
    rdx = t148;

    // 0x1409da05a: and eax, r12d
    rax = t149;

    // 0x1409da05d: mov r11, rax
    r11 = v4680;

    // 0x1409da067: xor rdx, r10
    rdx = t150;

    // 0x1409da06a: imul rdx, r9
    rdx = t151;

    // 0x1409da06e: xor rdx, rdi
    rdx = t152;

    // 0x1409da078: mov rdi, rdx
    rdi = v4711;

    // 0x1409da07b: sub rdi, r8
    rdi = t153;

    // 0x1409da07e: sub rdi, rsi
    rdi = t154;

    // 0x1409da0a0: mov r10, rax
    r10 = v4756;

    // 0x1409da0aa: mov rcx, r10
    rcx = v4771;

    // 0x1409da0b1: mov r14, r10
    r14 = v4771;

    // 0x1409da0c5: add rdx, rdi
    rdx = t155;

    // 0x1409da0c8: imul rdx, r11
    rdx = t156;

    // 0x1409da0cc: lea r11, [rsi + rdx]
    r11 = t157;

    // 0x1409da0da: sub rdi, r11
    rdi = t158;

    // 0x1409da0dd: sub rdi, r8
    rdi = t159;

    // 0x1409da0f1: mov r12, rax
    r12 = v4756;

    // 0x1409da0fb: mov rcx, r12
    rcx = v4856;

    // 0x1409da102: mov r9, r12
    r9 = v4856;

    // 0x1409da120: mov r13, rax
    r13 = v4756;

    // 0x1409da12a: mov rcx, r13
    rcx = v4914;

    // 0x1409da131: mov r12, r13
    r12 = v4914;

    // 0x1409da16c: mov r12, rax
    r12 = v4756;

    // 0x1409da176: mov rcx, r12
    rcx = v4997;

    // 0x1409da17d: mov r13, r12
    r13 = v4997;

    // 0x1409da19e: mov r12, qword ptr [rbp - 0x20]
    r12 = v2866;

    // 0x1409da1c5: mov r12, rcx
    r12 = v5092;

    // 0x1409da1dd: mov rcx, rax
    rcx = v5121;

    // 0x1409da1e4: mov r14, rax
    r14 = v5121;

    // 0x1409da1fc: mov rax, r14
    rax = v5161;

    // 0x1409da1ff: sub rax, r8
    rax = t160;

    // 0x1409da202: sub rax, rsi
    rax = t161;

    // 0x1409da205: sub rax, rdx
    rax = t162;

    // 0x1409da208: sub rax, rdi
    rax = v5197;

    // 0x1409da215: add rcx, rax
    rcx = t163;

    // 0x1409da218: add r8, qword ptr [rbp - 0x80]
    r8 = t164;

    // 0x1409da21c: add r8, r11
    r8 = t165;

    // 0x1409da21f: add r8, rdi
    r8 = v5231;

    // 0x1409da22c: add r13, r8
    r13 = t166;

    // 0x1409da233: add r13, rcx
    r13 = v5249;

    // 0x1409da242: mov r12, rbx
    r12 = v4318;

    // 0x1409da245: mov r9d, r12d
    r9 = t167;

    // 0x1409da248: and r9d, esi
    r9 = t168;

    // 0x1409da251: mov eax, r12d
    rax = t169;

    // 0x1409da254: and eax, r10d
    rax = t170;

    // 0x1409da257: add eax, eax
    rax = t171;

    // 0x1409da259: add r10d, r12d
    r10 = t172;

    // 0x1409da25c: and r10d, esi
    r10 = t173;

    // 0x1409da25f: neg eax
    rax = t174;

    // 0x1409da261: add eax, ebx
    rax = t175;

    // 0x1409da263: add eax, 0x4abc1a
    rax = t176;

    // 0x1409da268: and eax, esi
    rax = t177;

    // 0x1409da26a: mov rcx, rbx
    rcx = v4318;

    // 0x1409da26d: shr rcx, 0x18
    rcx = t178;

    // 0x1409da271: mov edi, ecx
    rdi = t179;

    // 0x1409da273: and edi, esi
    rdi = t180;

    // 0x1409da275: mov r8, rbx
    r8 = v4318;

    // 0x1409da278: mov r11, rbx
    r11 = v4318;

    // 0x1409da27b: shr r8, 0x17
    r8 = t181;

    // 0x1409da27f: and r8d, 0x6a45ba
    r8 = t182;

    // 0x1409da28b: seta bl
    rbx = t183;

    // 0x1409da298: mov r14, qword ptr [rbp - 0x28]
    r14 = v3745;

    // 0x1409da29c: mov r12, qword ptr [rbp - 0x48]
    r12 = v3824;

    // 0x1409da2a7: adc ecx, 0x3522dd
    rcx = t184;

    // 0x1409da2ad: mov r9d, ecx
    r9 = t184;

    // 0x1409da2b0: sub r9d, r8d
    r9 = t185;

    // 0x1409da2b3: sub r9d, ebx
    r9 = t186;

    // 0x1409da2b6: mov edx, r9d
    rdx = t186;

    // 0x1409da2b9: shl r9, 0x18
    r9 = t187;

    // 0x1409da2bd: or rax, r9
    rax = t188;

    // 0x1409da2ca: or r8d, ebx
    r8 = t189;

    // 0x1409da2cd: add r8d, r9d
    r8 = t190;

    // 0x1409da2d0: and edx, esi
    rdx = t191;

    // 0x1409da2d2: and ecx, esi
    rcx = t192;

    // 0x1409da2d4: neg r8d
    r8 = t193;

    // 0x1409da2d7: and r8d, esi
    r8 = t194;

    // 0x1409da2da: mov r9, r11
    r9 = v5391;

    // 0x1409da2dd: mov rsi, r11
    rsi = v5391;

    // 0x1409da2e0: shr rsi, 0x30
    rsi = t195;

    // 0x1409da2e4: shr r9, 0x2f
    r9 = t196;

    // 0x1409da2e8: and r9d, 0x1bdc6
    r9 = t197;

    // 0x1409da2f9: sete r10b
    r10 = t198;

    // 0x1409da2fd: and r10d, ebx
    r10 = t199;

    // 0x1409da304: seta bl
    rbx = t200;

    // 0x1409da307: or ebx, r10d
    rbx = t201;

    // 0x1409da30a: or ebx, r9d
    rbx = t202;

    // 0x1409da30f: adc si, 0
    rsi = t203;

    // 0x1409da313: sub esi, ebx
    rsi = t204;

    // 0x1409da31f: and rcx, rax
    rcx = t205;

    // 0x1409da322: add esi, 0x5ee3
    rsi = t206;

    // 0x1409da328: shl rsi, 0x30
    rsi = t207;

    // 0x1409da32c: or rcx, rsi
    rcx = t208;

    // 0x1409da33d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x1409da341: imul rax, rdi
    rax = t209;

    // 0x1409da345: sub rax, rcx
    rax = t210;

    // 0x1409da348: mov rdx, rax
    rdx = v5714;

    // 0x1409da34b: mov r9, qword ptr [rbp - 0x78]
    r9 = v3628;

    // 0x1409da34f: imul rdx, r9
    rdx = t211;

    // 0x1409da353: add rcx, rdx
    rcx = t212;

    // 0x1409da356: sub rdi, rcx
    rdi = t213;

    // 0x1409da359: mov rsi, rdi
    rsi = v5738;

    // 0x1409da35c: mov r8, rdi
    r8 = v5738;

    // 0x1409da35f: imul rsi, qword ptr [rbp - 0x18]
    rsi = t214;

    // 0x1409da364: mov r10, qword ptr [rbp - 0x50]
    r10 = v3075;

    // 0x1409da368: sub r10, rcx
    r10 = t215;

    // 0x1409da36b: sub r10, rsi
    r10 = t216;

    // 0x1409da36e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4591;

    // 0x1409da372: imul r10, rbx
    r10 = v5764;

    // 0x1409da376: lea rdi, [rsi + r10]
    rdi = t217;

    // 0x1409da37a: add rcx, rdi
    rcx = t218;

    // 0x1409da37d: sub r8, rdi
    r8 = t219;

    // 0x1409da380: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4680;

    // 0x1409da387: mov rdi, r14
    rdi = v5796;

    // 0x1409da38a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5064;

    // 0x1409da391: or rdi, r11
    rdi = v5798;

    // 0x1409da394: imul r8, rdi
    r8 = t220;

    // 0x1409da398: add rsi, rdx
    rsi = t221;

    // 0x1409da39b: sub rax, rsi
    rax = t222;

    // 0x1409da39e: sub rax, r10
    rax = t223;

    // 0x1409da3a1: add rcx, r8
    rcx = t224;

    // 0x1409da3a4: sub rax, r8
    rax = t225;

    // 0x1409da3a7: mov r8, qword ptr [rbp - 0x20]
    r8 = v5092;

    // 0x1409da3af: add rax, rcx
    rax = v5837;

    // 0x1409da3b2: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x1409da3e1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2958;

    // 0x1409da3e5: and rdx, r12
    rdx = t226;

    // 0x1409da3e8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x1409da3ec: sub rdx, rsi
    rdx = t227;

    // 0x1409da3ef: imul rdx, rbx
    rdx = v5929;

    // 0x1409da3f3: mov rdi, rbx
    rdi = v5772;

    // 0x1409da400: imul rax, rsi
    rax = t228;

    // 0x1409da404: sub rax, rdx
    rax = t229;

    // 0x1409da407: imul rax, r14
    rax = t230;

    // 0x1409da40b: add rax, rdx
    rax = t231;

    // 0x1409da418: imul rcx, rsi
    rcx = t232;

    // 0x1409da426: imul rdx, rsi
    rdx = t233;

    // 0x1409da42a: add rsi, rax
    rsi = t234;

    // 0x1409da42d: sub rcx, rax
    rcx = t235;

    // 0x1409da430: sub rdx, rax
    rdx = t236;

    // 0x1409da437: add rsi, rcx
    rsi = v5981;

    // 0x1409da43a: sub rdx, rcx
    rdx = v5997;

    // 0x1409da441: add rdx, rsi
    rdx = v6009;

    // 0x1409da466: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2997;

    // 0x1409da47b: add r8, rcx
    r8 = v6078;

    // 0x1409da48c: add rsi, rcx
    rsi = v6078;

    // 0x1409da48f: add rax, rcx
    rax = v6078;

    // 0x1409da492: imul r8, r9
    r8 = t237;

    // 0x1409da496: sub rsi, r8
    rsi = t238;

    // 0x1409da499: sub rax, r8
    rax = t239;

    // 0x1409da4a8: add r8, rdx
    r8 = t240;

    // 0x1409da4ab: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3293;

    // 0x1409da4b2: sub r12, r13
    r12 = t241;

    // 0x1409da4b5: imul r12, rbx
    r12 = v6170;

    // 0x1409da4c3: imul r10, r9
    r10 = t242;

    // 0x1409da4d1: add r9, r10
    r9 = t243;

    // 0x1409da4d4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4249;

    // 0x1409da4d8: imul r9, rbx
    r9 = t244;

    // 0x1409da4e0: sub r10, r9
    r10 = t245;

    // 0x1409da4ed: add rdx, r10
    rdx = t246;

    // 0x1409da4f0: imul rdx, rdi
    rdx = v6225;

    // 0x1409da4f8: or rdi, rbx
    rdi = t247;

    // 0x1409da4fb: imul rsi, rdi
    rsi = t248;

    // 0x1409da4ff: sub rax, rsi
    rax = t249;

    // 0x1409da502: add r8, rsi
    r8 = t250;

    // 0x1409da505: mov r9, r14
    r9 = v5796;

    // 0x1409da508: imul rax, r14
    rax = t251;

    // 0x1409da50c: add r8, rax
    r8 = t252;

    // 0x1409da519: sub r14, r8
    r14 = t253;

    // 0x1409da520: add r14, r8
    r14 = v6281;

    // 0x1409da523: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3934;

    // 0x1409da52a: mov rax, qword ptr [rbp - 0x58]
    rax = v4278;

    // 0x1409da52e: sub rax, rcx
    rax = t254;

    // 0x1409da53b: add rsi, rax
    rsi = t255;

    // 0x1409da53e: imul rsi, rbx
    rsi = t256;

    // 0x1409da546: lea rax, [rcx + rsi]
    rax = t257;

    // 0x1409da54a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4711;

    // 0x1409da551: sub rcx, rax
    rcx = t258;

    // 0x1409da55e: add r8, rcx
    r8 = t259;

    // 0x1409da561: or rdi, r9
    rdi = t260;

    // 0x1409da564: add r12, r13
    r12 = t261;

    // 0x1409da56b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2930;

    // 0x1409da572: sub rcx, r12
    rcx = t262;

    // 0x1409da575: imul rcx, r9
    rcx = t263;

    // 0x1409da580: imul r8, r9
    r8 = t264;

    // 0x1409da584: sub r10, rdx
    r10 = t265;

    // 0x1409da591: add rcx, r10
    rcx = t266;

    // 0x1409da594: imul rcx, r9
    rcx = t267;

    // 0x1409da59c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3062;

    // 0x1409da5c7: add r15, rcx
    r15 = v6483;

    // 0x1409da5d8: add r9, rcx
    r9 = v6483;

    // 0x1409da5db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x1409da5df: add rcx, rax
    rcx = t268;

    // 0x1409da5e6: add rcx, r8
    rcx = t269;

    // 0x1409da5f3: sub rsi, rcx
    rsi = t270;

    // 0x1409da5f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5161;

    // 0x1409da5fa: sub rcx, rax
    rcx = t271;

    // 0x1409da605: sub rcx, r8
    rcx = t272;

    // 0x1409da608: sub rcx, rsi
    rcx = v6573;

    // 0x1409da615: add rsi, rcx
    rsi = t273;

    // 0x1409da622: mov rax, qword ptr [rbp - 0xb8]
    rax = v3766;

    // 0x1409da655: or rdi, qword ptr [rbp - 0x78]
    rdi = t274;

    // 0x1409da659: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2971;

    // 0x1409da65d: mov rax, qword ptr [rbp - 0x28]
    rax = v5688;

    // 0x1409da661: sub rbx, rax
    rbx = t275;

    // 0x1409da664: imul rdi, rbx
    rdi = t276;

    // 0x1409da668: mov rdx, r13
    rdx = v6168;

    // 0x1409da66b: sub rdx, rax
    rdx = t277;

    // 0x1409da66e: sub rdx, rdi
    rdx = t278;

    // 0x1409da675: mov rax, r11
    rax = v5800;

    // 0x1409da678: sub rbx, rdi
    rbx = t279;

    // 0x1409da67b: sub rbx, rdx
    rbx = v6708;

    // 0x1409da67e: mov r13, qword ptr [rbp - 0x20]
    r13 = v5092;

    // 0x1409da690: sub r8, r14
    r8 = t280;

    // 0x1409da69f: or r11, r13
    r11 = v6746;

    // 0x1409da6a6: sub r9, r15
    r9 = v6501;

    // 0x1409da6b5: mov rsi, r13
    rsi = v6724;

    // 0x1409da6b8: sub r10, qword ptr [rbp - 0x18]
    r10 = t281;

    // 0x1409da6c6: add r13, r10
    r13 = t282;

    // 0x1409da6cd: sub r10, r13
    r10 = v6793;

    // 0x1409da6da: add r10, rcx
    r10 = t283;

    // 0x1409da6e1: or rsi, rax
    rsi = v6706;

    // 0x1409da6e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2945;

    // 0x1409da6fd: add rax, rcx
    rax = v6844;

    // 0x1409da700: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x1409da70b: mov rax, qword ptr [rbp - 0x28]
    rax = v5688;

    // 0x1409da70f: add rdi, rax
    rdi = t284;

    // 0x1409da712: add rdi, rdx
    rdi = v6879;

    // 0x1409da715: add rbx, rdi
    rbx = v6887;

    // 0x1409da729: add rax, r14
    rax = t285;

    // 0x1409da72c: add rax, r8
    rax = v6916;

    // 0x1409da740: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3010;

    // 0x1409da747: imul rax, rdx
    rax = t286;

    // 0x1409da74f: add rax, rdx
    rax = v6945;

    // 0x1409da759: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3023;

    // 0x1409da760: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6603;

    // 0x1409da764: sub rdx, rdi
    rdx = t287;

    // 0x1409da771: add rax, rdx
    rax = t288;

    // 0x1409da781: imul rax, r11
    rax = v6988;

    // 0x1409da785: add rdx, rax
    rdx = t289;

    // 0x1409da799: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3036;

    // 0x1409da7a8: add rax, rdx
    rax = v7031;

    // 0x1409da7bc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3049;

    // 0x1409da7c3: imul rax, rdx
    rax = t290;

    // 0x1409da7cb: add rax, rdx
    rax = v7062;

    // 0x1409da7e4: add rax, qword ptr [rbp - 0xa8]
    rax = v3062;

    // 0x1409da7eb: add rax, r15
    rax = v6760;

    // 0x1409da7ee: add r9, rax
    r9 = v7105;

    // 0x1409da7f8: mov rdi, rcx
    rdi = v6864;

    // 0x1409da7fb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3088;

    // 0x1409da802: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6623;

    // 0x1409da806: sub rdx, rcx
    rdx = t291;

    // 0x1409da813: add rax, rdx
    rax = t292;

    // 0x1409da816: imul rax, r11
    rax = v7148;

    // 0x1409da827: add rdx, rax
    rdx = t293;

    // 0x1409da831: mov rax, qword ptr [rbp - 0x60]
    rax = v6377;

    // 0x1409da835: sub r12, rax
    r12 = t294;

    // 0x1409da838: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6406;

    // 0x1409da83f: add rax, rdx
    rax = t295;

    // 0x1409da842: mov rcx, rax
    rcx = v7201;

    // 0x1409da845: sub r12, rdx
    r12 = t296;

    // 0x1409da852: add rax, r12
    rax = t297;

    // 0x1409da859: add rax, rcx
    rax = v7209;

    // 0x1409da863: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x1409da867: mov rax, qword ptr [rbp - 0xa0]
    rax = v3934;

    // 0x1409da86e: add rax, rcx
    rax = t298;

    // 0x1409da871: add rax, qword ptr [rbp - 0x68]
    rax = t299;

    // 0x1409da875: add rax, qword ptr [rbp - 0x50]
    rax = t300;

    // 0x1409da879: add rax, qword ptr [rbp - 0x58]
    rax = v7272;

    // 0x1409da87d: mov rdx, rax
    rdx = v7280;

    // 0x1409da88a: add rax, rdx
    rax = t301;

    // 0x1409da88d: add rax, qword ptr [rbp - 0x30]
    rax = v7292;

    // 0x1409da8ac: mov rax, qword ptr [rbp - 0x78]
    rax = v3628;

    // 0x1409da8ba: imul rax, rcx
    rax = t302;

    // 0x1409da8be: add rax, qword ptr [rbp - 0x88]
    rax = t303;

    // 0x1409da8c5: add rax, qword ptr [rbp - 0x38]
    rax = t304;

    // 0x1409da8c9: add rax, qword ptr [rbp - 0x70]
    rax = t305;

    // 0x1409da8cd: add rax, qword ptr [rbp - 0x18]
    rax = t306;

    // 0x1409da8d1: add rax, r13
    rax = v7372;

    // 0x1409da8d4: add rax, r10
    rax = v7380;

    // 0x1409da8e1: add rcx, rax
    rcx = t307;

    // 0x1409da8e4: add rcx, qword ptr [rbp - 0xd8]
    rcx = t308;

    // 0x1409da8eb: mov r12, rdi
    r12 = v7132;

    // 0x1409da8f5: pop rbp
    rbp = v2057;

    // 0x14038e20c: mov rsp, r12
    rsp = v7414;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5859;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6029;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6856;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6895;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6924;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6955;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7010;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7041;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7072;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7113;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7170;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7233;

    // 0x14038d2f8: pop rax
    rax = v7474;

    // 0x14038d313: pop rax
    rax = v7742;

    // 0x14038d3d5: pop rbx
    rbx = v7492;

    // 0x14038d3d6: pop rax
    rax = v7789;

    // 0x1423533a1: mov rax, qword ptr [r12 + 0xb8]
    rax = v7851;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8167;

    // 0x14038efcd: mov rsp, r12
    rsp = v8134;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;
    zmm0 = t316;
    zmm0 = t317;
    zmm0 = t318;

    // 0x14038f004: mov r12, rsp
    r12 = v8207;

    // 0x141a4cf98: mov rcx, qword ptr [r12]
    rcx = v7442;

    // 0x141a4cf9c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7462;

    // 0x141a4cfb4: mov rdi, qword ptr [r12 + 0x148]
    rdi = v7864;

    // 0x141a4cfbc: mov r8, qword ptr [r12 + 0x150]
    r8 = v7494;

    // 0x141a4cfc4: mov r9, qword ptr [r12 + 0x168]
    r9 = v7498;

    // 0x141a4cfcc: shl r9, 0x23
    r9 = t319;

    // 0x141a4cfd0: or r9, qword ptr [r12 + 0x28]
    r9 = t320;

    // 0x141a4d02a: xor rsi, rcx
    rsi = t321;

    // 0x1403d51f1: mov rsp, r12
    rsp = v9182;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9222;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v9323;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v7454;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9201;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9355;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9222;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7476;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7478;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7484;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7864;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7494;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9286;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x140024392: mov rsi, r9
    rsi = v9448;

    // 0x140024395: mov rdi, r8
    rdi = v9424;

    // 0x140024398: mov rbx, rdx
    rbx = v9474;

    // 0x14002439b: mov rax, rcx
    rax = v9418;

    // 0x1400243a8: mov r8, r9
    r8 = v9448;

    // 0x1400243ab: imul r8, rdx
    r8 = t322;

    // 0x1400243af: mov r14, r8
    r14 = v9576;

    // 0x1400243b2: shr r14, 0x20
    r14 = t323;

    // 0x1400243b6: mov rcx, r8
    rcx = v9576;

    // 0x1400243b9: shr rcx, 0x3c
    rcx = t324;

    // 0x1400243bd: shr r14, cl
    r14 = t325;

    // 0x1400243c0: xor r14, r8
    r14 = t326;

    // 0x1400243c3: imul r14, rdx
    r14 = t327;

    // 0x1400243c7: xor r14, r9
    r14 = t328;

    // 0x1400243f8: lea rdx, [rsp + 0x40]
    rdx = 0x7fff001fef40;

    // 0x14002440e: imul rax, r14
    rax = t329;

    // 0x14002441c: xor r8, rsi
    r8 = t330;

    // 0x14002441f: xor r8, rax
    r8 = t331;

    // 0x140024422: lea r15, [rsp + 0x30]
    r15 = 0x7fff001fef30;

    // 0x140024427: mov r9, r15
    r9 = v9690;

    // 0x14002442d: and ecx, 0x1f
    rcx = 0x10;

    // 0x140024430: shr r9, 5
    r9 = 0x3fff800ff79;

    // 0x14002443e: imul rax, r14
    rax = t332;

    // 0x140024449: sub r10, rax
    r10 = t333;

    // 0x14002444c: call r10
    rsp = 0x7fff001feef8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b45de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429aed66: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429aed77: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409d99e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409d99ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0x5b;
    *(uint8_t*)0x7fff001fedb5 = 0x16;
    *(uint8_t*)0x7fff001fedb4 = 0x5f;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x97;
    *(uint8_t*)0x7fff001fedb1 = 0xdf;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1409d99f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1409d9a01: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t425;
    *(uint8_t*)0x7fff001fedce = t426;
    *(uint8_t*)0x7fff001fedcd = t427;
    *(uint8_t*)0x7fff001fedcc = t428;
    *(uint8_t*)0x7fff001fedcb = t429;
    *(uint8_t*)0x7fff001fedca = t430;
    *(uint8_t*)0x7fff001fedc9 = t431;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1409d9a1f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfe08feea86d5c70b;

    // 0x1409d9a33: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfe08feea86d5c70c;

    // 0x1409d9a89: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t432;
    *(uint8_t*)0x7fff001feda6 = t433;
    *(uint8_t*)0x7fff001feda5 = t434;
    *(uint8_t*)0x7fff001feda4 = t435;
    *(uint8_t*)0x7fff001feda3 = t436;
    *(uint8_t*)0x7fff001feda2 = t437;
    *(uint8_t*)0x7fff001feda1 = t438;
    *(uint64_t*)0x7fff001feda0 = v2930;

    // 0x1409d9a95: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v2945;

    // 0x1409d9aa1: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v2958;

    // 0x1409d9aad: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t446;
    *(uint8_t*)0x7fff001fee06 = t447;
    *(uint8_t*)0x7fff001fee05 = t448;
    *(uint8_t*)0x7fff001fee04 = t449;
    *(uint8_t*)0x7fff001fee03 = t450;
    *(uint8_t*)0x7fff001fee02 = t451;
    *(uint8_t*)0x7fff001fee01 = t452;
    *(uint64_t*)0x7fff001fee00 = v2971;

    // 0x1409d9ab9: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x1409d9ac8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2997;

    // 0x1409d9ad4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v3010;

    // 0x1409d9ae3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v3023;

    // 0x1409d9af2: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3036;

    // 0x1409d9b01: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t467;
    *(uint8_t*)0x7fff001fed36 = t468;
    *(uint8_t*)0x7fff001fed35 = t469;
    *(uint8_t*)0x7fff001fed34 = t470;
    *(uint8_t*)0x7fff001fed33 = t471;
    *(uint8_t*)0x7fff001fed32 = t472;
    *(uint8_t*)0x7fff001fed31 = t473;
    *(uint64_t*)0x7fff001fed30 = v3049;

    // 0x1409d9b10: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x1409d9b1f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t474;
    *(uint8_t*)0x7fff001fede6 = t475;
    *(uint8_t*)0x7fff001fede5 = t476;
    *(uint8_t*)0x7fff001fede4 = t477;
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint64_t*)0x7fff001fede0 = v3075;

    // 0x1409d9b2b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t481;
    *(uint8_t*)0x7fff001fed2e = t482;
    *(uint8_t*)0x7fff001fed2d = t483;
    *(uint8_t*)0x7fff001fed2c = t484;
    *(uint8_t*)0x7fff001fed2b = t485;
    *(uint8_t*)0x7fff001fed2a = t486;
    *(uint8_t*)0x7fff001fed29 = t487;
    *(uint64_t*)0x7fff001fed28 = v3088;

    // 0x1409d9b56: mov dword ptr [rax + rdi], r11d
    *(uint8_t*)0x7fff001fed1b = t443;
    *(uint8_t*)0x7fff001fed1a = t444;
    *(uint8_t*)0x7fff001fed19 = t445;
    *(uint8_t*)0x7fff001fed18 = t488;
    *(uint32_t*)0x7fff001fed18 = t489;

    // 0x1409d9b73: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x2a6ab7647a89ed20;

    // 0x1409d9b79: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3172;

    // 0x1409d9bc1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x1409d9cb8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = v3140;
    *(uint8_t*)0x7fff001fed52 = v3141;
    *(uint8_t*)0x7fff001fed51 = v3142;
    *(uint64_t*)0x7fff001fed50 = v3293;

    // 0x1409d9ccd: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1409d9cf2: cmp r12, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1409d9cfd: and ecx, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1409d9d07: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v3628;

    // 0x1409d9d4c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t499;
    *(uint8_t*)0x7fff001fee0e = t500;
    *(uint8_t*)0x7fff001fee0d = t501;
    *(uint8_t*)0x7fff001fee0c = t502;
    *(uint8_t*)0x7fff001fee0b = t503;
    *(uint8_t*)0x7fff001fee0a = t504;
    *(uint8_t*)0x7fff001fee09 = t505;
    *(uint64_t*)0x7fff001fee08 = v3745;

    // 0x1409d9d98: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3824;

    // 0x1409d9df1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t506;
    *(uint8_t*)0x7fff001fed96 = t507;
    *(uint8_t*)0x7fff001fed95 = t508;
    *(uint8_t*)0x7fff001fed94 = t509;
    *(uint8_t*)0x7fff001fed93 = t510;
    *(uint8_t*)0x7fff001fed92 = t511;
    *(uint8_t*)0x7fff001fed91 = t512;
    *(uint64_t*)0x7fff001fed90 = v3934;

    // 0x1409d9ecf: cmp r11, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1409d9efd: and edx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1409d9eff: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t515;
    *(uint8_t*)0x7fff001fee1e = t516;
    *(uint8_t*)0x7fff001fee1d = t517;
    *(uint8_t*)0x7fff001fee1c = t518;
    *(uint8_t*)0x7fff001fee1b = t519;
    *(uint8_t*)0x7fff001fee1a = t520;
    *(uint8_t*)0x7fff001fee19 = t521;
    *(uint64_t*)0x7fff001fee18 = v4249;

    // 0x1409d9f0d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t522;
    *(uint8_t*)0x7fff001fedde = t523;
    *(uint8_t*)0x7fff001feddd = t524;
    *(uint8_t*)0x7fff001feddc = t525;
    *(uint8_t*)0x7fff001feddb = t526;
    *(uint8_t*)0x7fff001fedda = t527;
    *(uint8_t*)0x7fff001fedd9 = t528;
    *(uint64_t*)0x7fff001fedd8 = v4278;

    // 0x1409da018: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4591;

    // 0x1409da05a: and eax, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x1409da060: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t530;
    *(uint8_t*)0x7fff001fed66 = t531;
    *(uint8_t*)0x7fff001fed65 = t532;
    *(uint8_t*)0x7fff001fed64 = t533;
    *(uint8_t*)0x7fff001fed63 = t534;
    *(uint8_t*)0x7fff001fed62 = t535;
    *(uint8_t*)0x7fff001fed61 = t536;
    *(uint64_t*)0x7fff001fed60 = v4680;

    // 0x1409da071: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t537;
    *(uint8_t*)0x7fff001fed6e = t538;
    *(uint8_t*)0x7fff001fed6d = t539;
    *(uint8_t*)0x7fff001fed6c = t540;
    *(uint8_t*)0x7fff001fed6b = t541;
    *(uint8_t*)0x7fff001fed6a = t542;
    *(uint8_t*)0x7fff001fed69 = t543;
    *(uint64_t*)0x7fff001fed68 = v4711;

    // 0x1409da1ac: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5064;

    // 0x1409da1c8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5092;

    // 0x1409da1f8: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5161;

    // 0x1409da236: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t544;
    *(uint8_t*)0x7fff001fed5e = t545;
    *(uint8_t*)0x7fff001fed5d = t546;
    *(uint8_t*)0x7fff001fed5c = t547;
    *(uint8_t*)0x7fff001fed5b = t548;
    *(uint8_t*)0x7fff001fed5a = t549;
    *(uint8_t*)0x7fff001fed59 = t550;
    *(uint64_t*)0x7fff001fed58 = v5261;

    // 0x1409da245: mov r9d, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1409da248: and r9d, esi
    *(bytes<0>*)<sym> = t552;

    // 0x1409da251: mov eax, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1409da254: and eax, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1409da257: add eax, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1409da259: add r10d, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x1409da25c: and r10d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x1409da25f: neg eax
    *(bytes<0>*)<sym> = t557;

    // 0x1409da261: add eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1409da263: add eax, 0x4abc1a
    *(bytes<0>*)<sym> = t559;

    // 0x1409da268: and eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1409da271: mov edi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1409da273: and edi, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1409da27f: and r8d, 0x6a45ba
    *(bytes<0>*)<sym> = t563;

    // 0x1409da288: cmp eax, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x1409da2a0: mov qword ptr [rdx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0x79;
    *(uint64_t*)0x7fff001ff008 = v5429;

    // 0x1409da2a4: cmp r10d, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x1409da2a7: adc ecx, 0x3522dd
    *(bytes<0>*)<sym> = t566;

    // 0x1409da2b0: sub r9d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x1409da2b3: sub r9d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1409da2ca: or r8d, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x1409da2cd: add r8d, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x1409da2d0: and edx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1409da2d2: and ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1409da2d4: neg r8d
    *(bytes<0>*)<sym> = t573;

    // 0x1409da2d7: and r8d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x1409da2e8: and r9d, 0x1bdc6
    *(bytes<0>*)<sym> = t575;

    // 0x1409da2f2: cmp r8d, 0x5a2968
    *(bytes<0>*)<sym> = t576;

    // 0x1409da2fd: and r10d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1409da302: cmp edx, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x1409da307: or ebx, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1409da30a: or ebx, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x1409da30d: cmp ecx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1409da313: sub esi, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x1409da322: add esi, 0x5ee3
    *(bytes<0>*)<sym> = t583;

    // 0x1409da32f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v5688;

    // 0x1409da3b9: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v5261;

    // 0x1409da3bc: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v5859;

    // 0x1409da444: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6029;

    // 0x1409da455: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x88;
    *(uint8_t*)0x7fff001fed7e = 0x90;
    *(uint8_t*)0x7fff001fed7d = 0x2a;
    *(uint8_t*)0x7fff001fed7c = 0xa1;
    *(uint8_t*)0x7fff001fed7b = 0xb5;
    *(uint8_t*)0x7fff001fed7a = 0xee;
    *(uint8_t*)0x7fff001fed79 = 0xdb;
    *(uint64_t*)0x7fff001fed78 = v3766;

    // 0x1409da4dc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t605;
    *(uint8_t*)0x7fff001fedfe = t606;
    *(uint8_t*)0x7fff001fedfd = t607;
    *(uint8_t*)0x7fff001fedfc = t608;
    *(uint8_t*)0x7fff001fedfb = t609;
    *(uint8_t*)0x7fff001fedfa = t610;
    *(uint8_t*)0x7fff001fedf9 = t611;
    *(uint64_t*)0x7fff001fedf8 = v6200;

    // 0x1409da4f4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t612;
    *(uint8_t*)0x7fff001fedc6 = t613;
    *(uint8_t*)0x7fff001fedc5 = t614;
    *(uint8_t*)0x7fff001fedc4 = t615;
    *(uint8_t*)0x7fff001fedc3 = t616;
    *(uint8_t*)0x7fff001fedc2 = t617;
    *(uint8_t*)0x7fff001fedc1 = t618;
    *(uint64_t*)0x7fff001fedc0 = v6233;

    // 0x1409da542: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t619;
    *(uint8_t*)0x7fff001fedce = t620;
    *(uint8_t*)0x7fff001fedcd = t621;
    *(uint8_t*)0x7fff001fedcc = t622;
    *(uint8_t*)0x7fff001fedcb = t623;
    *(uint8_t*)0x7fff001fedca = t624;
    *(uint8_t*)0x7fff001fedc9 = t625;
    *(uint64_t*)0x7fff001fedc8 = v6333;

    // 0x1409da567: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t626;
    *(uint8_t*)0x7fff001fedd6 = t627;
    *(uint8_t*)0x7fff001fedd5 = t628;
    *(uint8_t*)0x7fff001fedd4 = t629;
    *(uint8_t*)0x7fff001fedd3 = t630;
    *(uint8_t*)0x7fff001fedd2 = t631;
    *(uint8_t*)0x7fff001fedd1 = t632;
    *(uint64_t*)0x7fff001fedd0 = v6377;

    // 0x1409da579: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint8_t*)0x7fff001feda3 = t637;
    *(uint8_t*)0x7fff001feda2 = t638;
    *(uint8_t*)0x7fff001feda1 = t639;
    *(uint64_t*)0x7fff001feda0 = v6406;

    // 0x1409da598: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t640;
    *(uint8_t*)0x7fff001fee1e = t641;
    *(uint8_t*)0x7fff001fee1d = t642;
    *(uint8_t*)0x7fff001fee1c = t643;
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint64_t*)0x7fff001fee18 = v6443;

    // 0x1409da5a7: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6460;

    // 0x1409da5e2: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t647;
    *(uint8_t*)0x7fff001fede6 = t648;
    *(uint8_t*)0x7fff001fede5 = t649;
    *(uint8_t*)0x7fff001fede4 = t650;
    *(uint8_t*)0x7fff001fede3 = t651;
    *(uint8_t*)0x7fff001fede2 = t652;
    *(uint8_t*)0x7fff001fede1 = t653;
    *(uint64_t*)0x7fff001fede0 = v6421;

    // 0x1409da601: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6558;

    // 0x1409da62c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6603;

    // 0x1409da63d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6623;

    // 0x1409da6b1: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6776;

    // 0x1409da707: mov qword ptr [rcx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v6856;

    // 0x1409da718: mov qword ptr [rcx + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t654;
    *(uint8_t*)0x7fff001feece = t655;
    *(uint8_t*)0x7fff001feecd = t656;
    *(uint8_t*)0x7fff001feecc = t657;
    *(uint8_t*)0x7fff001feecb = t658;
    *(uint8_t*)0x7fff001feeca = t659;
    *(uint8_t*)0x7fff001feec9 = t660;
    *(uint64_t*)0x7fff001feec8 = v6895;

    // 0x1409da72f: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t661;
    *(uint8_t*)0x7fff001fef36 = t662;
    *(uint8_t*)0x7fff001fef35 = t663;
    *(uint8_t*)0x7fff001fef34 = t664;
    *(uint8_t*)0x7fff001fef33 = t665;
    *(uint8_t*)0x7fff001fef32 = t666;
    *(uint8_t*)0x7fff001fef31 = t667;
    *(uint64_t*)0x7fff001fef30 = v6924;

    // 0x1409da752: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t668;
    *(uint8_t*)0x7fff001fef3e = t669;
    *(uint8_t*)0x7fff001fef3d = t670;
    *(uint8_t*)0x7fff001fef3c = t671;
    *(uint8_t*)0x7fff001fef3b = t672;
    *(uint8_t*)0x7fff001fef3a = t673;
    *(uint8_t*)0x7fff001fef39 = t674;
    *(uint64_t*)0x7fff001fef38 = v6955;

    // 0x1409da788: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t675;
    *(uint8_t*)0x7fff001fef46 = t676;
    *(uint8_t*)0x7fff001fef45 = t677;
    *(uint8_t*)0x7fff001fef44 = t678;
    *(uint8_t*)0x7fff001fef43 = t679;
    *(uint8_t*)0x7fff001fef42 = t680;
    *(uint8_t*)0x7fff001fef41 = t681;
    *(uint64_t*)0x7fff001fef40 = v7010;

    // 0x1409da7ab: mov qword ptr [rcx + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v7041;

    // 0x1409da7ce: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t682;
    *(uint8_t*)0x7fff001fef66 = t683;
    *(uint8_t*)0x7fff001fef65 = t684;
    *(uint8_t*)0x7fff001fef64 = t685;
    *(uint8_t*)0x7fff001fef63 = t686;
    *(uint8_t*)0x7fff001fef62 = t687;
    *(uint8_t*)0x7fff001fef61 = t688;
    *(uint64_t*)0x7fff001fef60 = v7072;

    // 0x1409da7f1: mov qword ptr [rcx + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v7113;

    // 0x1409da82a: mov qword ptr [rdi + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t689;
    *(uint8_t*)0x7fff001fef9e = t690;
    *(uint8_t*)0x7fff001fef9d = t691;
    *(uint8_t*)0x7fff001fef9c = t692;
    *(uint8_t*)0x7fff001fef9b = t693;
    *(uint8_t*)0x7fff001fef9a = t694;
    *(uint8_t*)0x7fff001fef99 = t695;
    *(uint64_t*)0x7fff001fef98 = v7170;

    // 0x1409da85c: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t696;
    *(uint8_t*)0x7fff001fefb6 = t697;
    *(uint8_t*)0x7fff001fefb5 = t698;
    *(uint8_t*)0x7fff001fefb4 = t699;
    *(uint8_t*)0x7fff001fefb3 = t700;
    *(uint8_t*)0x7fff001fefb2 = t701;
    *(uint8_t*)0x7fff001fefb1 = t702;
    *(uint64_t*)0x7fff001fefb0 = v7233;

    // 0x1409da891: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v7300;

    // 0x1409da8a5: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7321;

    // 0x14038e21c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14038e220;

    // 0x1404634ec: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1404634f1;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t710;
    *(uint8_t*)0x7fff001fee3e = t711;
    *(uint8_t*)0x7fff001fee3d = t712;
    *(uint8_t*)0x7fff001fee3c = t713;
    *(uint8_t*)0x7fff001fee3b = t714;
    *(uint8_t*)0x7fff001fee3a = t715;
    *(uint8_t*)0x7fff001fee39 = t716;
    *(uint64_t*)0x7fff001fee38 = v7442;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t717;
    *(uint8_t*)0x7fff001fee66 = t718;
    *(uint8_t*)0x7fff001fee65 = t719;
    *(uint8_t*)0x7fff001fee64 = t720;
    *(uint8_t*)0x7fff001fee63 = t721;
    *(uint8_t*)0x7fff001fee62 = t722;
    *(uint8_t*)0x7fff001fee61 = t723;
    *(uint64_t*)0x7fff001fee60 = v7448;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7452;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t724;
    *(uint8_t*)0x7fff001fee86 = t725;
    *(uint8_t*)0x7fff001fee85 = t726;
    *(uint8_t*)0x7fff001fee84 = t727;
    *(uint8_t*)0x7fff001fee83 = t728;
    *(uint8_t*)0x7fff001fee82 = t729;
    *(uint8_t*)0x7fff001fee81 = t730;
    *(uint64_t*)0x7fff001fee80 = v7454;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t731;
    *(uint8_t*)0x7fff001feebe = t732;
    *(uint8_t*)0x7fff001feebd = t733;
    *(uint8_t*)0x7fff001feebc = t734;
    *(uint8_t*)0x7fff001feebb = t735;
    *(uint8_t*)0x7fff001feeba = t736;
    *(uint8_t*)0x7fff001feeb9 = t737;
    *(uint64_t*)0x7fff001feeb8 = v7462;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t738;
    *(uint8_t*)0x7fff001fee2e = t739;
    *(uint8_t*)0x7fff001fee2d = t740;
    *(uint8_t*)0x7fff001fee2c = t741;
    *(uint8_t*)0x7fff001fee2b = t742;
    *(uint8_t*)0x7fff001fee2a = t743;
    *(uint8_t*)0x7fff001fee29 = t744;
    *(uint64_t*)0x7fff001fee28 = v7474;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7728;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t745;
    *(uint8_t*)0x7fff001fee2e = t746;
    *(uint8_t*)0x7fff001fee2d = t747;
    *(uint8_t*)0x7fff001fee2c = t748;
    *(uint8_t*)0x7fff001fee2b = t749;
    *(uint8_t*)0x7fff001fee2a = t750;
    *(uint8_t*)0x7fff001fee29 = t751;
    *(uint64_t*)0x7fff001fee28 = v7742;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7776;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t752;
    *(uint8_t*)0x7fff001fee26 = t753;
    *(uint8_t*)0x7fff001fee25 = t754;
    *(uint8_t*)0x7fff001fee24 = t755;
    *(uint8_t*)0x7fff001fee23 = t756;
    *(uint8_t*)0x7fff001fee22 = t757;
    *(uint8_t*)0x7fff001fee21 = t758;
    *(uint64_t*)0x7fff001fee20 = v7789;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t759;
    *(uint8_t*)0x7fff001fee1e = t760;
    *(uint8_t*)0x7fff001fee1d = t761;
    *(uint8_t*)0x7fff001fee1c = t762;
    *(uint8_t*)0x7fff001fee1b = t763;
    *(uint8_t*)0x7fff001fee1a = t764;
    *(uint8_t*)0x7fff001fee19 = t765;
    *(uint64_t*)0x7fff001fee18 = v7492;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7851;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t766;
    *(uint8_t*)0x7fff001fef1e = t767;
    *(uint8_t*)0x7fff001fef1d = t768;
    *(uint8_t*)0x7fff001fef1c = t769;
    *(uint8_t*)0x7fff001fef1b = t770;
    *(uint8_t*)0x7fff001fef1a = t771;
    *(uint8_t*)0x7fff001fef19 = t772;
    *(uint64_t*)0x7fff001fef18 = v7472;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t773;
    *(uint8_t*)0x7fff001fef26 = t774;
    *(uint8_t*)0x7fff001fef25 = t775;
    *(uint8_t*)0x7fff001fef24 = t776;
    *(uint8_t*)0x7fff001fef23 = t777;
    *(uint8_t*)0x7fff001fef22 = t778;
    *(uint8_t*)0x7fff001fef21 = t779;
    *(uint64_t*)0x7fff001fef20 = v7867;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t780;
    *(uint8_t*)0x7fff001fef2e = t781;
    *(uint8_t*)0x7fff001fef2d = t782;
    *(uint8_t*)0x7fff001fef2c = t783;
    *(uint8_t*)0x7fff001fef2b = t784;
    *(uint8_t*)0x7fff001fef2a = t785;
    *(uint8_t*)0x7fff001fef29 = t786;
    *(uint64_t*)0x7fff001fef28 = v7476;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t787;
    *(uint8_t*)0x7fff001fef36 = t788;
    *(uint8_t*)0x7fff001fef35 = t789;
    *(uint8_t*)0x7fff001fef34 = t790;
    *(uint8_t*)0x7fff001fef33 = t791;
    *(uint8_t*)0x7fff001fef32 = t792;
    *(uint8_t*)0x7fff001fef31 = t793;
    *(uint64_t*)0x7fff001fef30 = v7478;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7480;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t794;
    *(uint8_t*)0x7fff001fef56 = t795;
    *(uint8_t*)0x7fff001fef55 = t796;
    *(uint8_t*)0x7fff001fef54 = t797;
    *(uint8_t*)0x7fff001fef53 = t798;
    *(uint8_t*)0x7fff001fef52 = t799;
    *(uint8_t*)0x7fff001fef51 = t800;
    *(uint64_t*)0x7fff001fef50 = v7484;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7486;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t801;
    *(uint8_t*)0x7fff001fef86 = t802;
    *(uint8_t*)0x7fff001fef85 = t803;
    *(uint8_t*)0x7fff001fef84 = t804;
    *(uint8_t*)0x7fff001fef83 = t805;
    *(uint8_t*)0x7fff001fef82 = t806;
    *(uint8_t*)0x7fff001fef81 = t807;
    *(uint64_t*)0x7fff001fef80 = v7864;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t808;
    *(uint8_t*)0x7fff001fef8e = t809;
    *(uint8_t*)0x7fff001fef8d = t810;
    *(uint8_t*)0x7fff001fef8c = t811;
    *(uint8_t*)0x7fff001fef8b = t812;
    *(uint8_t*)0x7fff001fef8a = t813;
    *(uint8_t*)0x7fff001fef89 = t814;
    *(uint64_t*)0x7fff001fef88 = v7494;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t815;
    *(uint8_t*)0x7fff001fefa6 = t816;
    *(uint8_t*)0x7fff001fefa5 = t817;
    *(uint8_t*)0x7fff001fefa4 = t818;
    *(uint8_t*)0x7fff001fefa3 = t819;
    *(uint8_t*)0x7fff001fefa2 = t820;
    *(uint8_t*)0x7fff001fefa1 = t821;
    *(uint64_t*)0x7fff001fefa0 = v7498;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1423533a9: mov qword ptr [r12 + 0x190], 0xffffffffffffff88
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff88;

    // 0x1423533bc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x42;
    *(uint8_t*)0x7fff001fefd1 = 0xbb;
    *(uint64_t*)0x7fff001fefd0 = v8167;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8189;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t822;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v7555;
    *(uint8_t*)0x7fff001fedce = v7556;
    *(uint8_t*)0x7fff001fedcd = v7557;
    *(uint8_t*)0x7fff001fedcc = v7558;
    *(uint8_t*)0x7fff001fedcb = v7559;
    *(uint8_t*)0x7fff001fedca = v7560;
    *(uint8_t*)0x7fff001fedc9 = v7561;
    *(uint8_t*)0x7fff001fedc7 = v7536;
    *(uint8_t*)0x7fff001fedc6 = v7537;
    *(uint8_t*)0x7fff001fedc5 = v7538;
    *(uint8_t*)0x7fff001fedc4 = v7539;
    *(uint8_t*)0x7fff001fedc3 = v7540;
    *(uint8_t*)0x7fff001fedc2 = v7541;
    *(uint8_t*)0x7fff001fedc1 = v7542;
    *(uint128_t*)0x7fff001fedc0 = v8222;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t823;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v7585;
    *(uint8_t*)0x7fff001fedee = v7586;
    *(uint8_t*)0x7fff001feded = v7587;
    *(uint8_t*)0x7fff001fedec = v7588;
    *(uint8_t*)0x7fff001fedeb = v7589;
    *(uint8_t*)0x7fff001fedea = v7590;
    *(uint8_t*)0x7fff001fede9 = v7591;
    *(uint8_t*)0x7fff001fede7 = v7566;
    *(uint8_t*)0x7fff001fede6 = v7567;
    *(uint8_t*)0x7fff001fede5 = v7568;
    *(uint8_t*)0x7fff001fede4 = v7569;
    *(uint8_t*)0x7fff001fede3 = v7570;
    *(uint8_t*)0x7fff001fede2 = v7571;
    *(uint8_t*)0x7fff001fede1 = v7572;
    *(uint128_t*)0x7fff001fede0 = v8299;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t824;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v7626;
    *(uint8_t*)0x7fff001fee0e = v7627;
    *(uint8_t*)0x7fff001fee0d = v7628;
    *(uint8_t*)0x7fff001fee0c = v7629;
    *(uint8_t*)0x7fff001fee0b = v7630;
    *(uint8_t*)0x7fff001fee0a = v7631;
    *(uint8_t*)0x7fff001fee09 = v7632;
    *(uint8_t*)0x7fff001fee07 = v7615;
    *(uint8_t*)0x7fff001fee06 = v7616;
    *(uint8_t*)0x7fff001fee05 = v7617;
    *(uint8_t*)0x7fff001fee04 = v7618;
    *(uint8_t*)0x7fff001fee03 = v7619;
    *(uint8_t*)0x7fff001fee02 = v7620;
    *(uint8_t*)0x7fff001fee01 = v7621;
    *(uint128_t*)0x7fff001fee00 = v8376;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t825;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v7732;
    *(uint8_t*)0x7fff001fee4e = v7733;
    *(uint8_t*)0x7fff001fee4d = v7734;
    *(uint8_t*)0x7fff001fee4c = v7735;
    *(uint8_t*)0x7fff001fee4b = v7736;
    *(uint8_t*)0x7fff001fee4a = v7737;
    *(uint8_t*)0x7fff001fee49 = v7738;
    *(uint8_t*)0x7fff001fee47 = v7694;
    *(uint8_t*)0x7fff001fee46 = v7695;
    *(uint8_t*)0x7fff001fee45 = v7696;
    *(uint8_t*)0x7fff001fee44 = v7697;
    *(uint8_t*)0x7fff001fee43 = v7698;
    *(uint8_t*)0x7fff001fee42 = v7699;
    *(uint8_t*)0x7fff001fee41 = v7700;
    *(uint128_t*)0x7fff001fee40 = v8529;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint128_t*)0x7fff001fee60 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x3d;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t826;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v7922;
    *(uint8_t*)0x7fff001feeae = v7923;
    *(uint8_t*)0x7fff001feead = v7924;
    *(uint8_t*)0x7fff001feeac = v7925;
    *(uint8_t*)0x7fff001feeab = v7926;
    *(uint8_t*)0x7fff001feeaa = v7927;
    *(uint8_t*)0x7fff001feea9 = v7928;
    *(uint8_t*)0x7fff001feea7 = v7911;
    *(uint8_t*)0x7fff001feea6 = v7912;
    *(uint8_t*)0x7fff001feea5 = v7913;
    *(uint8_t*)0x7fff001feea4 = v7914;
    *(uint8_t*)0x7fff001feea3 = v7915;
    *(uint8_t*)0x7fff001feea2 = v7916;
    *(uint8_t*)0x7fff001feea1 = v7917;
    *(uint128_t*)0x7fff001feea0 = v8758;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t827;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7944;
    *(uint8_t*)0x7fff001feebe = v7945;
    *(uint8_t*)0x7fff001feebd = v7946;
    *(uint8_t*)0x7fff001feebc = v7947;
    *(uint8_t*)0x7fff001feebb = v7948;
    *(uint8_t*)0x7fff001feeba = v7949;
    *(uint8_t*)0x7fff001feeb9 = v7950;
    *(uint8_t*)0x7fff001feeb7 = v7933;
    *(uint8_t*)0x7fff001feeb6 = v7934;
    *(uint8_t*)0x7fff001feeb5 = v7935;
    *(uint8_t*)0x7fff001feeb4 = v7936;
    *(uint8_t*)0x7fff001feeb3 = v7937;
    *(uint8_t*)0x7fff001feeb2 = v7938;
    *(uint8_t*)0x7fff001feeb1 = v7939;
    *(uint128_t*)0x7fff001feeb0 = v8797;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t828;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v7985;
    *(uint8_t*)0x7fff001feede = v7986;
    *(uint8_t*)0x7fff001feedd = v7987;
    *(uint8_t*)0x7fff001feedc = v7988;
    *(uint8_t*)0x7fff001feedb = v7989;
    *(uint8_t*)0x7fff001feeda = v7990;
    *(uint8_t*)0x7fff001feed9 = v7991;
    *(uint8_t*)0x7fff001feed7 = v7966;
    *(uint8_t*)0x7fff001feed6 = v7967;
    *(uint8_t*)0x7fff001feed5 = v7968;
    *(uint8_t*)0x7fff001feed4 = v7969;
    *(uint8_t*)0x7fff001feed3 = v7970;
    *(uint8_t*)0x7fff001feed2 = v7971;
    *(uint8_t*)0x7fff001feed1 = v7972;
    *(uint128_t*)0x7fff001feed0 = v8874;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t829;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v8045;
    *(uint8_t*)0x7fff001fef0e = v8046;
    *(uint8_t*)0x7fff001fef0d = v8047;
    *(uint8_t*)0x7fff001fef0c = v8048;
    *(uint8_t*)0x7fff001fef0b = v8049;
    *(uint8_t*)0x7fff001fef0a = v8050;
    *(uint8_t*)0x7fff001fef09 = v8051;
    *(uint8_t*)0x7fff001fef07 = v8026;
    *(uint8_t*)0x7fff001fef06 = v8027;
    *(uint8_t*)0x7fff001fef05 = v8028;
    *(uint8_t*)0x7fff001fef04 = v8029;
    *(uint8_t*)0x7fff001fef03 = v8030;
    *(uint8_t*)0x7fff001fef02 = v8031;
    *(uint8_t*)0x7fff001fef01 = v8032;
    *(uint128_t*)0x7fff001fef00 = v8989;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t830;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v8075;
    *(uint8_t*)0x7fff001fef1e = v8076;
    *(uint8_t*)0x7fff001fef1d = v8077;
    *(uint8_t*)0x7fff001fef1c = v8078;
    *(uint8_t*)0x7fff001fef1b = v8079;
    *(uint8_t*)0x7fff001fef1a = v8080;
    *(uint8_t*)0x7fff001fef19 = v8081;
    *(uint8_t*)0x7fff001fef17 = v8056;
    *(uint8_t*)0x7fff001fef16 = v8057;
    *(uint8_t*)0x7fff001fef15 = v8058;
    *(uint8_t*)0x7fff001fef14 = v8059;
    *(uint8_t*)0x7fff001fef13 = v8060;
    *(uint8_t*)0x7fff001fef12 = v8061;
    *(uint8_t*)0x7fff001fef11 = v8062;
    *(uint128_t*)0x7fff001fef10 = v9028;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t831;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v8086;
    *(uint8_t*)0x7fff001fef2e = v8087;
    *(uint8_t*)0x7fff001fef2d = v8088;
    *(uint8_t*)0x7fff001fef2c = v8089;
    *(uint8_t*)0x7fff001fef2b = v8090;
    *(uint8_t*)0x7fff001fef2a = v8091;
    *(uint8_t*)0x7fff001fef29 = v8092;
    *(uint8_t*)0x7fff001fef27 = v8067;
    *(uint8_t*)0x7fff001fef26 = v8068;
    *(uint8_t*)0x7fff001fef25 = v8069;
    *(uint8_t*)0x7fff001fef24 = v8070;
    *(uint8_t*)0x7fff001fef23 = v8071;
    *(uint8_t*)0x7fff001fef22 = v8072;
    *(uint8_t*)0x7fff001fef21 = v8073;
    *(uint128_t*)0x7fff001fef20 = v9067;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a4cfd5: mov qword ptr [rsi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t832;
    *(uint8_t*)0x7fff001feff6 = t833;
    *(uint8_t*)0x7fff001feff5 = t834;
    *(uint8_t*)0x7fff001feff4 = t835;
    *(uint8_t*)0x7fff001feff3 = t836;
    *(uint8_t*)0x7fff001feff2 = t837;
    *(uint8_t*)0x7fff001feff1 = t838;
    *(uint64_t*)0x7fff001feff0 = v9203;

    // 0x141a4cfd9: mov qword ptr [rsi - 0x10], r8
    *(uint8_t*)0x7fff001fefef = t839;
    *(uint8_t*)0x7fff001fefee = t840;
    *(uint8_t*)0x7fff001fefed = t841;
    *(uint8_t*)0x7fff001fefec = t842;
    *(uint8_t*)0x7fff001fefeb = t843;
    *(uint8_t*)0x7fff001fefea = t844;
    *(uint8_t*)0x7fff001fefe9 = t845;
    *(uint64_t*)0x7fff001fefe8 = v9211;

    // 0x141a4cfdd: mov qword ptr [rsi - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t846;
    *(uint8_t*)0x7fff001fefe6 = t847;
    *(uint8_t*)0x7fff001fefe5 = t848;
    *(uint8_t*)0x7fff001fefe4 = t849;
    *(uint8_t*)0x7fff001fefe3 = t850;
    *(uint8_t*)0x7fff001fefe2 = t851;
    *(uint8_t*)0x7fff001fefe1 = t852;
    *(uint64_t*)0x7fff001fefe0 = v9209;

    // 0x141a4cfe5: mov qword ptr [rsi - 0x20], 0xeac40ce
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xe;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0x40;
    *(uint64_t*)0x7fff001fefd8 = 0xeac40ce;

    // 0x141a4cfed: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9262;

    // 0x141a4cff8: mov qword ptr [rsi - 0x50], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x141a4d007: mov qword ptr [rsi - 0x70], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x2;
    *(uint8_t*)0x7fff001fef89 = 0x43;
    *(uint64_t*)0x7fff001fef88 = v9299;

    // 0x141a4d00b: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fedc7 = t853;
    *(uint8_t*)0x7fff001fedc6 = t854;
    *(uint8_t*)0x7fff001fedc5 = t855;
    *(uint8_t*)0x7fff001fedc4 = t856;
    *(uint8_t*)0x7fff001fedc3 = t857;
    *(uint8_t*)0x7fff001fedc2 = t858;
    *(uint8_t*)0x7fff001fedc1 = t859;
    *(uint64_t*)0x7fff001fedc0 = v9222;

    // 0x141a4d013: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xef;
    *(uint64_t*)0x7fff001fede8 = v9323;

    // 0x141a4d018: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001fee47 = t860;
    *(uint8_t*)0x7fff001fee46 = t861;
    *(uint8_t*)0x7fff001fee45 = t862;
    *(uint8_t*)0x7fff001fee44 = t863;
    *(uint8_t*)0x7fff001fee43 = t864;
    *(uint8_t*)0x7fff001fee42 = t865;
    *(uint8_t*)0x7fff001fee41 = t866;
    *(uint64_t*)0x7fff001fee40 = v9201;

    // 0x141a4d02d: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001feea7 = t867;
    *(uint8_t*)0x7fff001feea6 = t868;
    *(uint8_t*)0x7fff001feea5 = t869;
    *(uint8_t*)0x7fff001feea4 = t870;
    *(uint8_t*)0x7fff001feea3 = t871;
    *(uint8_t*)0x7fff001feea2 = t872;
    *(uint8_t*)0x7fff001feea1 = t873;
    *(uint64_t*)0x7fff001feea0 = v9355;

    // 0x141a4d035: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001feeaf = t853;
    *(uint8_t*)0x7fff001feeae = t854;
    *(uint8_t*)0x7fff001feead = t855;
    *(uint8_t*)0x7fff001feeac = t856;
    *(uint8_t*)0x7fff001feeab = t857;
    *(uint8_t*)0x7fff001feeaa = t858;
    *(uint8_t*)0x7fff001feea9 = t859;
    *(uint64_t*)0x7fff001feea8 = v9222;

    // 0x141a4d03d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xef;
    *(uint64_t*)0x7fff001fef28 = v9286;

    // 0x1403d51f4: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x51;
    *(uint64_t*)0x7fff001fedb8 = 0x1403d51f9;

    // 0x1403d5201: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x3d;
    *(uint8_t*)0x7fff001fef79 = 0x52;
    *(uint64_t*)0x7fff001fef78 = 0x1403d5205;

    // 0x140024387: push r15
    *(uint8_t*)0x7fff001fef77 = t874;
    *(uint8_t*)0x7fff001fef76 = t875;
    *(uint8_t*)0x7fff001fef75 = t876;
    *(uint8_t*)0x7fff001fef74 = t877;
    *(uint8_t*)0x7fff001fef73 = t878;
    *(uint8_t*)0x7fff001fef72 = t879;
    *(uint8_t*)0x7fff001fef71 = t880;
    *(uint64_t*)0x7fff001fef70 = v9454;

    // 0x140024389: push r14
    *(uint8_t*)0x7fff001fef6f = t881;
    *(uint8_t*)0x7fff001fef6e = t882;
    *(uint8_t*)0x7fff001fef6d = t883;
    *(uint8_t*)0x7fff001fef6c = t884;
    *(uint8_t*)0x7fff001fef6b = t885;
    *(uint8_t*)0x7fff001fef6a = t886;
    *(uint8_t*)0x7fff001fef69 = t887;
    *(uint64_t*)0x7fff001fef68 = v9430;

    // 0x14002438b: push rsi
    *(uint8_t*)0x7fff001fef67 = t888;
    *(uint8_t*)0x7fff001fef66 = t889;
    *(uint8_t*)0x7fff001fef65 = t890;
    *(uint8_t*)0x7fff001fef64 = t891;
    *(uint8_t*)0x7fff001fef63 = t892;
    *(uint8_t*)0x7fff001fef62 = t893;
    *(uint8_t*)0x7fff001fef61 = t894;
    *(uint64_t*)0x7fff001fef60 = v9438;

    // 0x14002438c: push rdi
    *(uint8_t*)0x7fff001fef5f = t895;
    *(uint8_t*)0x7fff001fef5e = t896;
    *(uint8_t*)0x7fff001fef5d = t897;
    *(uint8_t*)0x7fff001fef5c = t898;
    *(uint8_t*)0x7fff001fef5b = t899;
    *(uint8_t*)0x7fff001fef5a = t900;
    *(uint8_t*)0x7fff001fef59 = t901;
    *(uint64_t*)0x7fff001fef58 = v9470;

    // 0x14002438d: push rbx
    *(uint8_t*)0x7fff001fef57 = t902;
    *(uint8_t*)0x7fff001fef56 = t903;
    *(uint8_t*)0x7fff001fef55 = t904;
    *(uint8_t*)0x7fff001fef54 = t905;
    *(uint8_t*)0x7fff001fef53 = t906;
    *(uint8_t*)0x7fff001fef52 = t907;
    *(uint8_t*)0x7fff001fef51 = t908;
    *(uint64_t*)0x7fff001fef50 = v9468;

    // 0x1400243ca: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fef4f = t909;
    *(uint8_t*)0x7fff001fef4e = t910;
    *(uint8_t*)0x7fff001fef4d = t911;
    *(uint8_t*)0x7fff001fef4c = t912;
    *(uint8_t*)0x7fff001fef4b = t913;
    *(uint8_t*)0x7fff001fef4a = t914;
    *(uint8_t*)0x7fff001fef49 = t915;
    *(uint64_t*)0x7fff001fef48 = v9570;

    // 0x1400243cf: test rax, rax
    *(bytes<0>*)<sym> = v9570;

    // 0x1400243fd: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint16_t*)0x7fff001fef40 = 0x0;

    // 0x140024400: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint16_t*)0x7fff001fef42 = 0x0;

    // 0x14002444c: call r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x2;
    *(uint8_t*)0x7fff001feef9 = 0x44;
    *(uint64_t*)0x7fff001feef8 = 0x14002444f;

    // 0xa1e0b37f7ecefff8: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t916;
    *(uint8_t*)0xcb96aa7e29d74bdc = t916;

    // 0xa1e0b37f7ecefffa: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t917;
    *(uint8_t*)0xcb96aa7e29d74bdc = t917;

    // 0xa1e0b37f7ecefffc: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t918;
    *(uint8_t*)0xcb96aa7e29d74bdc = t918;

    // 0xa1e0b37f7ecefffe: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t919;
    *(uint8_t*)0xcb96aa7e29d74bdc = t919;

    // 0xa1e0b37f7ecf0000: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t920;
    *(uint8_t*)0xcb96aa7e29d74bdc = t920;

    // 0xa1e0b37f7ecf0002: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t921;
    *(uint8_t*)0xcb96aa7e29d74bdc = t921;

    // 0xa1e0b37f7ecf0004: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t922;
    *(uint8_t*)0xcb96aa7e29d74bdc = t922;

    // 0xa1e0b37f7ecf0006: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t923;
    *(uint8_t*)0xcb96aa7e29d74bdc = t923;

    // 0xa1e0b37f7ecf0008: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t924;
    *(uint8_t*)0xcb96aa7e29d74bdc = t924;

    // 0xa1e0b37f7ecf000a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t925;
    *(uint8_t*)0xcb96aa7e29d74bdc = t925;

    // 0xa1e0b37f7ecf000c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t926;
    *(uint8_t*)0xcb96aa7e29d74bdc = t926;

    // 0xa1e0b37f7ecf000e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t927;
    *(uint8_t*)0xcb96aa7e29d74bdc = t927;

    // 0xa1e0b37f7ecf0010: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t928;
    *(uint8_t*)0xcb96aa7e29d74bdc = t928;

    // 0xa1e0b37f7ecf0012: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t929;
    *(uint8_t*)0xcb96aa7e29d74bdc = t929;

    // 0xa1e0b37f7ecf0014: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t930;
    *(uint8_t*)0xcb96aa7e29d74bdc = t930;

    // 0xa1e0b37f7ecf0016: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t931;
    *(uint8_t*)0xcb96aa7e29d74bdc = t931;

    // 0xa1e0b37f7ecf0018: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t932;
    *(uint8_t*)0xcb96aa7e29d74bdc = t932;

    // 0xa1e0b37f7ecf001a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t933;
    *(uint8_t*)0xcb96aa7e29d74bdc = t933;

    // 0xa1e0b37f7ecf001c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t934;
    *(uint8_t*)0xcb96aa7e29d74bdc = t934;

    // 0xa1e0b37f7ecf001e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t935;
    *(uint8_t*)0xcb96aa7e29d74bdc = t935;

    // 0xa1e0b37f7ecf0020: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t936;
    *(uint8_t*)0xcb96aa7e29d74bdc = t936;

    // 0xa1e0b37f7ecf0022: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t937;
    *(uint8_t*)0xcb96aa7e29d74bdc = t937;

    // 0xa1e0b37f7ecf0024: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t938;
    *(uint8_t*)0xcb96aa7e29d74bdc = t938;

    // 0xa1e0b37f7ecf0026: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t939;
    *(uint8_t*)0xcb96aa7e29d74bdc = t939;

    // 0xa1e0b37f7ecf0028: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t940;
    *(uint8_t*)0xcb96aa7e29d74bdc = t940;

    // 0xa1e0b37f7ecf002a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t941;
    *(uint8_t*)0xcb96aa7e29d74bdc = t941;

    // 0xa1e0b37f7ecf002c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t942;
    *(uint8_t*)0xcb96aa7e29d74bdc = t942;

    // 0xa1e0b37f7ecf002e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t943;
    *(uint8_t*)0xcb96aa7e29d74bdc = t943;

    // 0xa1e0b37f7ecf0030: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t944;
    *(uint8_t*)0xcb96aa7e29d74bdc = t944;

    // 0xa1e0b37f7ecf0032: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t945;
    *(uint8_t*)0xcb96aa7e29d74bdc = t945;

    // 0xa1e0b37f7ecf0034: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t946;
    *(uint8_t*)0xcb96aa7e29d74bdc = t946;

    // 0xa1e0b37f7ecf0036: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t947;
    *(uint8_t*)0xcb96aa7e29d74bdc = t947;

    // 0xa1e0b37f7ecf0038: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t948;
    *(uint8_t*)0xcb96aa7e29d74bdc = t948;

    // 0xa1e0b37f7ecf003a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t949;
    *(uint8_t*)0xcb96aa7e29d74bdc = t949;

    // 0xa1e0b37f7ecf003c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t950;
    *(uint8_t*)0xcb96aa7e29d74bdc = t950;

    // 0xa1e0b37f7ecf003e: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t951;
    *(uint8_t*)0xcb96aa7e29d74bdc = t951;

    // 0xa1e0b37f7ecf0040: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t952;
    *(uint8_t*)0xcb96aa7e29d74bdc = t952;

    // 0xa1e0b37f7ecf0042: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t953;
    *(uint8_t*)0xcb96aa7e29d74bdc = t953;

    // 0xa1e0b37f7ecf0044: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t954;
    *(uint8_t*)0xcb96aa7e29d74bdc = t954;

    // 0xa1e0b37f7ecf0046: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t955;
    *(uint8_t*)0xcb96aa7e29d74bdc = t955;

    // 0xa1e0b37f7ecf0048: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t956;
    *(uint8_t*)0xcb96aa7e29d74bdc = t956;

    // 0xa1e0b37f7ecf004a: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t957;
    *(uint8_t*)0xcb96aa7e29d74bdc = t957;

    // 0xa1e0b37f7ecf004c: add byte ptr [rax], al
    *(uint8_t*)0xcb96aa7e29d74bdc = t958;
    *(uint8_t*)0xcb96aa7e29d74bdc = t958;
```
