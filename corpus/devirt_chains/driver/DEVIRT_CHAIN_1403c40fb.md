# Devirtualized pseudocode — chain driver_1403c40fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c40fb` |
| seed | `0x2960d8f3227112e6` |
| insns_emulated | `869` |
| expected_insns | `773` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400f8723` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 772 |
| raw mem_writes | 1026 |
| stmts after lifting | 1798 |
| constant-only writes before fold | 877 |
| constant-only writes after fold  | 877 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 361 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb7ee5fdb
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x1400f8723
```

## CSE common sub-expressions

```
    t1 = (v3205 ^ v3203)
    t2 = (v3207 * v3203)
    t3 = (v3218 >> 0x3c)
    t4 = (v3227 >> 0x20)
    t5 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
    t6 = (v3245 ^ v3243)
    t7 = (v3247 * v3243)
    t8 = (v3258 >> 0x3c)
    t9 = (v3267 >> 0x20)
   t10 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t11 = (v3236 ^ v3214)
   t12 = (v3283 * v3203)
   t13 = (v3276 ^ v3254)
   t14 = (v3294 * v3243)
   t15 = (v3290 ^ v3301)
   t16 = (v3312 + v3305)
   t17 = (v3324 ^ v3322)
   t18 = (v3326 * v3322)
   t19 = (v3337 >> 0x3c)
   t20 = (v3346 >> 0x20)
   t21 = (v3348 >> (zext<64>(extract<7:0>(v3339)) & 0x3f))
   t22 = (v3355 ^ v3333)
   t23 = (v3362 * v3322)
   t24 = (v3369 ^ v3301)
   t25 = (v3380 ^ v3373)
   t26 = (v3391 ^ v3389)
   t27 = (v3393 * v3389)
   t28 = (v3404 >> 0x3c)
   t29 = (v3413 >> 0x20)
   t30 = (v3415 >> (zext<64>(extract<7:0>(v3406)) & 0x3f))
   t31 = (v3422 ^ v3400)
   t32 = (v3429 * v3389)
   t33 = (v3436 ^ v3301)
   t34 = (v3447 ^ v3440)
   t35 = (v3449 | v3382)
   t36 = concat(0x0, ((v3483 == 1) ? 0x1 : 0x0))
   t37 = (v3165 ^ v3487)
   t38 = (v3489 * v3487)
   t39 = (v3500 >> 0x3c)
   t40 = (v3509 >> 0x20)
   t41 = (v3511 >> (zext<64>(extract<7:0>(v3502)) & 0x3f))
   t42 = (v3518 ^ v3496)
   t43 = (v3525 * v3487)
   t44 = (v3532 ^ v3301)
   t45 = concat(0x0, ((v3558 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3562)
   t47 = (v3563 * v3314)
   t48 = (v3578 ^ v3576)
   t49 = (v3580 * v3576)
   t50 = (v3591 >> 0x3c)
   t51 = (v3600 >> 0x20)
   t52 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
   t53 = (v3618 ^ v3616)
   t54 = (v3620 * v3616)
   t55 = (v3631 >> 0x3c)
   t56 = (v3640 >> 0x20)
   t57 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t58 = (v3609 ^ v3587)
   t59 = (v3656 * v3576)
   t60 = (v3649 ^ v3627)
   t61 = (v3667 * v3616)
   t62 = (v3674 ^ v3663)
   t63 = (v3685 ^ v3678)
   t64 = (v3696 ^ v3694)
   t65 = (v3698 * v3694)
   t66 = (v3709 >> 0x3c)
   t67 = (v3718 >> 0x20)
   t68 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
   t69 = (v3727 ^ v3705)
   t70 = (v3734 * v3694)
   t71 = (v3741 ^ v3663)
   t72 = (v3752 ^ v3745)
   t73 = (v3763 ^ v3761)
   t74 = (v3765 * v3761)
   t75 = (v3776 >> 0x3c)
   t76 = (v3785 >> 0x20)
   t77 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t78 = (v3754 | v3687)
   t79 = (v3794 ^ v3772)
   t80 = (v3808 * v3761)
   t81 = (v3815 ^ v3663)
   t82 = (v3826 ^ v3819)
   t83 = (v3844 - v3570)
   t84 = (v3846 + 0x96a66)
   t85 = (v3828 | v3801)
   t86 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3894)
   t88 = (v3917 ^ v3915)
   t89 = (v3919 * v3915)
   t90 = (v3930 >> 0x3c)
   t91 = (v3939 >> 0x20)
   t92 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
   t93 = (v3948 ^ v3926)
   t94 = (v3955 * v3915)
   t95 = (v3962 ^ v3663)
   t96 = (v3875 + v3570)
   t97 = (v3992 - v3984)
   t98 = (v4002 + v3994)
   t99 = (v4004 * v3902)
  t100 = (v4067 + v3984)
  t101 = (v4257 - v4071)
  t102 = (v4473 - v4071)
  t103 = (v4475 - v4280)
  t104 = (v4495 ^ v4493)
  t105 = (v4497 * v4493)
  t106 = (v4508 >> 0x3c)
  t107 = (v4517 >> 0x20)
  t108 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
  t109 = (v4533 + v4483)
  t110 = (v4526 ^ v4504)
  t111 = (v4543 * v4493)
  t112 = (v4556 ^ v4554)
  t113 = (v4558 * v4554)
  t114 = (v4569 >> 0x3c)
  t115 = (v4578 >> 0x20)
  t116 = (v4580 >> (zext<64>(extract<7:0>(v4571)) & 0x3f))
  t117 = (v4587 ^ v4565)
  t118 = (v4594 * v4554)
  t119 = (v4601 ^ v4550)
  t120 = (v4612 ^ v4605)
  t121 = (v4623 ^ v4621)
  t122 = (v4625 * v4621)
  t123 = (v4636 >> 0x3c)
  t124 = (v4645 >> 0x20)
  t125 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
  t126 = (v4654 ^ v4632)
  t127 = (v4661 * v4621)
  t128 = (v4668 ^ v4550)
  t129 = (v4681 ^ v4679)
  t130 = (v4683 * v4679)
  t131 = (v4694 >> 0x3c)
  t132 = (v4703 >> 0x20)
  t133 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
  t134 = (v4719 ^ v4672)
  t135 = (v4721 | v4614)
  t136 = (v4712 ^ v4690)
  t137 = (v4735 * v4679)
  t138 = (v4742 ^ v4550)
  t139 = (v4753 ^ v4746)
  t140 = (v4797 + v4071)
  t141 = (v4807 - v4799)
  t142 = (v4755 | v4728)
  t143 = concat(0x0, ((v4846 == 1) ? 0x1 : 0x0))
  t144 = (v4491 ^ v4852)
  t145 = (v4854 * v4852)
  t146 = (v4865 >> 0x3c)
  t147 = (v4874 >> 0x20)
  t148 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t149 = zext<?>(v4890)
  t150 = (v4883 ^ v4861)
  t151 = (v4909 * v4852)
  t152 = (v4916 ^ v4550)
  t153 = (v4938 - v4071)
  t154 = (v4940 - v4280)
  t155 = (v4956 - v4830)
  t156 = (v4972 + v4964)
  t157 = (v4799 + v4984)
  t158 = (v4997 + v4830)
  t159 = (v5013 + v5005)
  t160 = (v4974 * v4891)
  t161 = (v5015 + v5023)
  t162 = zext<?>(v5048)
  t163 = zext<?>(v5051)
  t164 = zext<?>(v5059)
  t165 = zext<?>(v5062)
  t166 = zext<?>(v5070)
  t167 = zext<?>(v5079)
  t168 = zext<?>(v5082)
  t169 = zext<?>(v5090)
  t170 = zext<?>(v5099)
  t171 = zext<?>(v5102)
  t172 = zext<?>(v5111)
  t173 = (v5119 >> 0x16)
  t174 = zext<?>(v5128)
  t175 = zext<?>(v5131)
  t176 = (v5139 >> 0x15)
  t177 = zext<?>(v5150)
  t178 = concat(0x0, (((~(v5167) & ~(v5171)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5280)
  t180 = zext<?>(v5291)
  t181 = zext<?>(v5300)
  t182 = (v5301 << 0x16)
  t183 = (v5311 | v5112)
  t184 = zext<?>(v5325)
  t185 = zext<?>(v5333)
  t186 = (v5354 >> 0x2c)
  t187 = (v5341 >> 0x2b)
  t188 = zext<?>(v5370)
  t189 = zext<?>(v5378)
  t190 = zext<?>(v5387)
  t191 = concat(0x0, ((v5408 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v5412)
  t193 = concat(0x0, (((~(v5429) & ~(v5433)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5437)
  t195 = zext<?>(v5445)
  t196 = zext<?>(v5462)
  t197 = zext<?>(v5471)
  t198 = (v5480 & v5318)
  t199 = zext<?>(v5489)
  t200 = (v5490 << 0x2c)
  t201 = (v5482 | v5498)
  t202 = concat(extract<63:8>(v5334), 0x0)
  t203 = concat(extract<63:8>(v5334), 0xc6)
  t204 = (v5175 - v5505)
  t205 = (v5558 * v5532)
  t206 = (v5609 - v5505)
  t207 = (v5611 - v5560)
  t208 = (v5560 + v5505)
  t209 = (v5633 - v5631)
  t210 = (v5631 + v5627)
  t211 = (v5635 - v5627)
  t212 = (v5627 + v5560)
  t213 = (v5550 - v5659)
  t214 = (v5643 + v5677)
  t215 = (v5667 - v5677)
  t216 = (v5689 * v5697)
  t217 = (v5699 + v5681)
  t218 = (v5711 - v5592)
  t219 = (v5721 + v5713)
  t220 = (v5697 | v5675)
  t221 = concat(extract<63:8>(v5713), 0x0)
  t222 = (v5723 * v5781)
  t223 = (v5788 + v5601)
  t224 = concat(0x551edb04104f12, ((v3884 == 0) ? 0x1 : 0x0))
  t225 = concat(0x0, (0xc6 & ((v3884 == 0) ? 0x1 : 0x0)))
  t226 = zext<?>(v5834)
  t227 = (v5837 | v5568)
  t228 = (v5846 | v5839)
  t229 = (v5860 - v5862)
  t230 = (v5864 * v5781)
  t231 = (v5872 + v5862)
  t232 = (v5853 * v5905)
  t233 = (v5911 | v3862)
  t234 = (v5505 - v5242)
  t235 = (v5920 * v5913)
  t236 = (v5936 & v5932)
  t237 = (v5938 + v5938)
  t238 = (v5932 + v5934)
  t239 = (v5953 - v5945)
  t240 = (v5961 & v5971)
  t241 = (v5963 & v5971)
  t242 = (v5907 + v5989)
  t243 = (v6005 >> 0x2a)
  t244 = (v5934 >> 0x29)
  t245 = zext<?>(v6021)
  t246 = concat(0x0, (((~(v6040) & ~(v6044)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v6048)
  t248 = zext<?>(v6129)
  t249 = zext<?>(v6138)
  t250 = zext<?>(v6147)
  t251 = (v6148 << 0x2a)
  t252 = (v6156 | v5980)
  t253 = (v5928 + v5242)
  t254 = (v6178 - v6170)
  t255 = (v6194 - v6170)
  t256 = (v6196 - v6190)
  t257 = (v6204 * v5740)
  t258 = (v6190 + v6170)
  t259 = (v6216 + v6212)
  t260 = (v6243 - v5809)
  t261 = (v6245 + v5903)
  t262 = (v6253 * v5532)
  t263 = (v6163 - v5809)
  t264 = (v5903 - v6255)
  t265 = (v6259 + v6267)
  t266 = (v5895 + v6267)
  t267 = (v6267 + v6245)
  t268 = (v6255 + v5989)
  t269 = (v6287 - v6283)
  t270 = (v6295 - v6283)
  t271 = (v6303 + v6283)
  t272 = (v6319 - v6337)
  t273 = (v6327 + v6337)
  t274 = (v6341 * v6357)
  t275 = (v6349 + v6359)
  t276 = (v6384 - v6382)
  t277 = (v6394 + v6386)
  t278 = (v6410 - v6382)
  t279 = (v6430 + v6428)
  t280 = (v6382 + v4984)
  t281 = (v6456 + v6448)
  t282 = (v6432 * v6357)
  t283 = (v6458 + v6466)
  t284 = (v6505 * v3895)
  t285 = (v6499 - v6513)
  t286 = (v6525 + v6517)
  t287 = (v6517 - v6535)
  t288 = (v6547 + v6539)
  t289 = (v6569 + v6561)
  t290 = (v6561 - v6579)
  t291 = (v6593 + v6591)
  t292 = (v6595 * v6357)
  t293 = (v6607 + v6513)
  t294 = (v6615 + v6535)
  t295 = (v6631 + v6579)
  t296 = (v6639 + v6603)
  t297 = (v6655 + v6647)
  t298 = (v6657 + v5027)
  t299 = (v6839 * v6837)
  t300 = (v6845 >> 0x20)
  t301 = (v6854 >> 0x3c)
  t302 = (v6847 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
  t303 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t304 = (v6870 + 0x8)
  t305 = (v6841 ^ v6863)
  t306 = (v6891 * v6837)
  t307 = (v6898 ^ v6835)
  t308 = (v6909 * v6902)
  t309 = (v6915 ^ v6835)
  t310 = (v6917 ^ v6911)
  t311 = (v6931 * v6902)
  t312 = (v6937 - v6933)
  t313 = zext<?>(v6956)
  t314 = zext<?>(v6961)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = (v3536 - v3543)
  t400 = (extract<31:0>(v3560) & extract<31:0>(v3485))
  t401 = ((v3884 == 0) ? 0x1 : 0x0)
  t402 = (extract<31:0>(v3888) & 0x1)
  t403 = extract<63:56>(v3895)
  t404 = extract<55:48>(v3895)
  t405 = extract<47:40>(v3895)
  t406 = extract<39:32>(v3895)
  t407 = extract<31:24>(v3894)
  t408 = extract<23:16>(v3894)
  t409 = extract<15:8>(v3894)
  t410 = extract<63:56>(v3966)
  t411 = extract<55:48>(v3966)
  t412 = extract<47:40>(v3966)
  t413 = extract<39:32>(v3966)
  t414 = extract<31:24>(v3966)
  t415 = extract<23:16>(v3966)
  t416 = extract<15:8>(v3966)
  t417 = (extract<31:0>(v4850) & 0x1)
  t418 = extract<63:56>(v4891)
  t419 = extract<55:48>(v4891)
  t420 = extract<47:40>(v4891)
  t421 = extract<39:32>(v4891)
  t422 = extract<31:24>(v4890)
  t423 = extract<23:16>(v4890)
  t424 = extract<15:8>(v4890)
  t425 = extract<63:56>(v4920)
  t426 = extract<55:48>(v4920)
  t427 = extract<47:40>(v4920)
  t428 = extract<39:32>(v4920)
  t429 = extract<31:24>(v4920)
  t430 = extract<23:16>(v4920)
  t431 = extract<15:8>(v4920)
  t432 = extract<63:56>(v5027)
  t433 = extract<55:48>(v5027)
  t434 = extract<47:40>(v5027)
  t435 = extract<39:32>(v5027)
  t436 = extract<31:24>(v5027)
  t437 = extract<23:16>(v5027)
  t438 = extract<15:8>(v5027)
  t439 = extract<31:0>(v3574)
  t440 = (v5048 & 0x3fffff)
  t441 = (v5059 & 0x144918)
  t442 = (v5062 + v5062)
  t443 = extract<31:0>((0x344918 + v3574))
  t444 = (v5079 & 0x3fffff)
  t445 = -(v5070)
  t446 = extract<31:0>((v5091 + v3574))
  t447 = (v5099 + 0x344918)
  t448 = (v5102 & 0x3fffff)
  t449 = extract<31:0>(v5121)
  t450 = (v5128 & 0x3fffff)
  t451 = (extract<31:0>(v5143) & 0x33575f)
  t452 = (v5111 - v5082)
  t453 = extract<63:56>(v5177)
  t454 = extract<55:48>(v5177)
  t455 = extract<47:40>(v5177)
  t456 = extract<39:32>(v5177)
  t457 = extract<31:24>(v5177)
  t458 = extract<23:16>(v5177)
  t459 = extract<15:8>(v5177)
  t460 = extract<63:56>(v5203)
  t461 = extract<55:48>(v5203)
  t462 = extract<47:40>(v5203)
  t463 = extract<39:32>(v5203)
  t464 = extract<31:24>(v5203)
  t465 = extract<23:16>(v5203)
  t466 = extract<15:8>(v5203)
  t467 = extract<63:56>(v5216)
  t468 = extract<55:48>(v5216)
  t469 = extract<47:40>(v5216)
  t470 = extract<39:32>(v5216)
  t471 = extract<31:24>(v5216)
  t472 = extract<23:16>(v5216)
  t473 = extract<15:8>(v5216)
  t474 = extract<63:56>(v5229)
  t475 = extract<55:48>(v5229)
  t476 = extract<47:40>(v5229)
  t477 = extract<39:32>(v5229)
  t478 = extract<31:24>(v5229)
  t479 = extract<23:16>(v5229)
  t480 = extract<15:8>(v5229)
  t481 = (v5082 - v5051)
  t482 = ((extract<31:0>(v5121) + 0x39abaf) + zext<?>(v5274))
  t483 = (v5280 - v5150)
  t484 = (v5291 - extract<31:0>(v5173))
  t485 = (v5300 & 0x3fffff)
  t486 = (v5280 & 0x3fffff)
  t487 = extract<63:56>(v5141)
  t488 = extract<55:48>(v5141)
  t489 = extract<47:40>(v5141)
  t490 = extract<39:32>(v5141)
  t491 = extract<31:24>(v5141)
  t492 = extract<23:16>(v5141)
  t493 = extract<15:8>(v5141)
  t494 = (extract<31:0>(v5363) & 0x449c3)
  t495 = (v5150 + extract<31:0>(v5173))
  t496 = -(v5378)
  t497 = (v5387 & 0x3fffff)
  t498 = (extract<31:0>(v5410) & extract<31:0>(v5173))
  t499 = (v5325 - v5333)
  t500 = (extract<31:0>(v5435) | v5412)
  t501 = (v5437 + v5370)
  t502 = (v5333 - v5131)
  t503 = (extract<31:0>(v5356) + zext<?>(v5456))
  t504 = (v5462 - v5445)
  t505 = (v5471 + 0x224e1)
  t506 = extract<63:56>(v5532)
  t507 = extract<55:48>(v5532)
  t508 = extract<47:40>(v5532)
  t509 = extract<39:32>(v5532)
  t510 = (0xc6 & ((v3884 == 0) ? 0x1 : 0x0))
  t511 = zext<?>(v5833)
  t512 = extract<63:56>(v5876)
  t513 = extract<55:48>(v5876)
  t514 = extract<47:40>(v5876)
  t515 = extract<39:32>(v5876)
  t516 = extract<31:24>(v5876)
  t517 = extract<23:16>(v5876)
  t518 = extract<15:8>(v5876)
  t519 = (extract<31:0>(v6014) & 0x2a2d9a)
  t520 = (v5980 - v5973)
  t521 = (extract<31:0>(v6046) | v6021)
  t522 = (v5973 - v6056)
  t523 = extract<63:56>(v6068)
  t524 = extract<55:48>(v6068)
  t525 = extract<47:40>(v6068)
  t526 = extract<39:32>(v6068)
  t527 = extract<31:24>(v6068)
  t528 = extract<23:16>(v6068)
  t529 = extract<15:8>(v6068)
  t530 = extract<63:56>(v5703)
  t531 = extract<55:48>(v5703)
  t532 = extract<47:40>(v5703)
  t533 = extract<39:32>(v5703)
  t534 = extract<31:24>(v5703)
  t535 = extract<23:16>(v5703)
  t536 = extract<15:8>(v5703)
  t537 = extract<63:56>(v5792)
  t538 = extract<55:48>(v5792)
  t539 = extract<47:40>(v5792)
  t540 = extract<39:32>(v5792)
  t541 = extract<31:24>(v5792)
  t542 = extract<23:16>(v5792)
  t543 = extract<15:8>(v5792)
  t544 = extract<63:56>(v5997)
  t545 = extract<55:48>(v5997)
  t546 = extract<47:40>(v5997)
  t547 = extract<39:32>(v5997)
  t548 = extract<31:24>(v5997)
  t549 = extract<23:16>(v5997)
  t550 = extract<15:8>(v5997)
  t551 = extract<63:56>(v6114)
  t552 = extract<55:48>(v6114)
  t553 = extract<47:40>(v6114)
  t554 = extract<39:32>(v6114)
  t555 = extract<31:24>(v6114)
  t556 = extract<23:16>(v6114)
  t557 = extract<15:8>(v6114)
  t558 = (extract<31:0>(v6007) + zext<?>(v6060))
  t559 = (v6129 - v6048)
  t560 = (v6138 + 0x1516cd)
  t561 = extract<63:56>(v6224)
  t562 = extract<55:48>(v6224)
  t563 = extract<47:40>(v6224)
  t564 = extract<39:32>(v6224)
  t565 = extract<31:24>(v6224)
  t566 = extract<23:16>(v6224)
  t567 = extract<15:8>(v6224)
  t568 = extract<63:56>(v6363)
  t569 = extract<55:48>(v6363)
  t570 = extract<47:40>(v6363)
  t571 = extract<39:32>(v6363)
  t572 = extract<31:24>(v6363)
  t573 = extract<23:16>(v6363)
  t574 = extract<15:8>(v6363)
  t575 = extract<63:56>(v6470)
  t576 = extract<55:48>(v6470)
  t577 = extract<47:40>(v6470)
  t578 = extract<39:32>(v6470)
  t579 = extract<31:24>(v6470)
  t580 = extract<23:16>(v6470)
  t581 = extract<15:8>(v6470)
  t582 = extract<63:56>(v6713)
  t583 = extract<55:48>(v6713)
  t584 = extract<47:40>(v6713)
  t585 = extract<39:32>(v6713)
  t586 = extract<31:24>(v6713)
  t587 = extract<23:16>(v6713)
  t588 = extract<15:8>(v6713)
  t589 = extract<63:56>(v6721)
  t590 = extract<55:48>(v6721)
  t591 = extract<47:40>(v6721)
  t592 = extract<39:32>(v6721)
  t593 = extract<31:24>(v6721)
  t594 = extract<23:16>(v6721)
  t595 = extract<15:8>(v6721)
  t596 = extract<63:56>(v6753)
  t597 = extract<55:48>(v6753)
  t598 = extract<47:40>(v6753)
  t599 = extract<39:32>(v6753)
  t600 = extract<31:24>(v6753)
  t601 = extract<23:16>(v6753)
  t602 = extract<15:8>(v6753)
  t603 = extract<63:56>(v6751)
  t604 = extract<55:48>(v6751)
  t605 = extract<47:40>(v6751)
  t606 = extract<39:32>(v6751)
  t607 = extract<31:24>(v6751)
  t608 = extract<23:16>(v6751)
  t609 = extract<15:8>(v6751)
  t610 = (v6872 - v6874)
  t611 = -(v6874)
  t612 = (extract<31:0>(v6902) * 0xe31258cb)
  t613 = (v6956 ^ 0xb7ee5fdb)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400666b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142219893: mov rbp, rsp
    rbp = v2783;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1422198c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422198fe: imul rsi, rdx
    rsi = v2882;

    // 0x142219905: mov r9, rdi
    r9 = v2894;

    // 0x14221994b: imul rsi, rax
    rsi = v2964;

    // 0x14221998a: mov r14, rcx
    r14 = v3041;

    // 0x1422199b7: imul rdi, rax
    rdi = v3079;

    // 0x1422199db: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1422199fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142219a05: imul r8, r9
    r8 = v3118;

    // 0x142219a09: mov r13, r9
    r13 = v3012;

    // 0x142219a21: mov r10, rsi
    r10 = v3165;

    // 0x142219a24: xor r10, r8
    r10 = t1;

    // 0x142219a27: imul r10, r8
    r10 = t2;

    // 0x142219a2b: mov rcx, r10
    rcx = v3214;

    // 0x142219a2e: shr rcx, 0x3c
    rcx = t3;

    // 0x142219a32: mov r9, r10
    r9 = v3214;

    // 0x142219a35: shr r9, 0x20
    r9 = t4;

    // 0x142219a39: shr r9, cl
    r9 = t5;

    // 0x142219a46: mov rbx, rsi
    rbx = v3165;

    // 0x142219a49: xor rbx, r11
    rbx = t6;

    // 0x142219a4c: imul rbx, r11
    rbx = t7;

    // 0x142219a50: mov rcx, rbx
    rcx = v3254;

    // 0x142219a53: shr rcx, 0x3c
    rcx = t8;

    // 0x142219a57: mov rdi, rbx
    rdi = v3254;

    // 0x142219a5a: shr rdi, 0x20
    rdi = t9;

    // 0x142219a5e: shr rdi, cl
    rdi = t10;

    // 0x142219a61: xor r9, r10
    r9 = t11;

    // 0x142219a64: imul r9, r8
    r9 = t12;

    // 0x142219a68: xor rdi, rbx
    rdi = t13;

    // 0x142219a6b: imul rdi, r11
    rdi = t14;

    // 0x142219a6f: xor r9, rdi
    r9 = t15;

    // 0x142219a7c: add r8, r9
    r8 = t16;

    // 0x142219a89: mov r10, rsi
    r10 = v3165;

    // 0x142219a8c: xor r10, r9
    r10 = t17;

    // 0x142219a8f: imul r10, r9
    r10 = t18;

    // 0x142219a93: mov rcx, r10
    rcx = v3333;

    // 0x142219a96: shr rcx, 0x3c
    rcx = t19;

    // 0x142219a9a: mov r11, r10
    r11 = v3333;

    // 0x142219a9d: shr r11, 0x20
    r11 = t20;

    // 0x142219aa1: shr r11, cl
    r11 = t21;

    // 0x142219aa4: xor r11, r10
    r11 = t22;

    // 0x142219aa7: imul r11, r9
    r11 = t23;

    // 0x142219aab: xor r11, rdi
    r11 = t24;

    // 0x142219ab8: xor r9, r11
    r9 = t25;

    // 0x142219ac5: mov r11, rsi
    r11 = v3165;

    // 0x142219ac8: xor r11, r10
    r11 = t26;

    // 0x142219acb: imul r11, r10
    r11 = t27;

    // 0x142219acf: mov rcx, r11
    rcx = v3400;

    // 0x142219ad2: shr rcx, 0x3c
    rcx = t28;

    // 0x142219ad6: mov rbx, r11
    rbx = v3400;

    // 0x142219ad9: shr rbx, 0x20
    rbx = t29;

    // 0x142219add: shr rbx, cl
    rbx = t30;

    // 0x142219ae0: xor rbx, r11
    rbx = t31;

    // 0x142219ae3: imul rbx, r10
    rbx = t32;

    // 0x142219ae7: xor rbx, rdi
    rbx = t33;

    // 0x142219af4: xor rcx, rbx
    rcx = t34;

    // 0x142219af7: imul r14, r13
    r14 = v3049;

    // 0x142219b04: or rcx, r9
    rcx = t35;

    // 0x142219b07: sete bl
    rbx = t36;

    // 0x142219b14: xor rsi, r9
    rsi = t37;

    // 0x142219b17: imul rsi, r9
    rsi = t38;

    // 0x142219b1b: mov rcx, rsi
    rcx = v3496;

    // 0x142219b1e: shr rcx, 0x3c
    rcx = t39;

    // 0x142219b22: mov r10, rsi
    r10 = v3496;

    // 0x142219b25: shr r10, 0x20
    r10 = t40;

    // 0x142219b29: shr r10, cl
    r10 = t41;

    // 0x142219b2c: xor r10, rsi
    r10 = t42;

    // 0x142219b2f: imul r10, r9
    r10 = t43;

    // 0x142219b33: xor r10, rdi
    r10 = t44;

    // 0x142219b45: sete sil
    rsi = t45;

    // 0x142219b49: and esi, ebx
    rsi = t46;

    // 0x142219b4b: imul rsi, r8
    rsi = t47;

    // 0x142219b4f: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142219b61: mov r9, r13
    r9 = v3574;

    // 0x142219b64: xor r9, r8
    r9 = t48;

    // 0x142219b67: imul r9, r8
    r9 = t49;

    // 0x142219b6b: mov rcx, r9
    rcx = v3587;

    // 0x142219b6e: shr rcx, 0x3c
    rcx = t50;

    // 0x142219b72: mov rdi, r9
    rdi = v3587;

    // 0x142219b75: shr rdi, 0x20
    rdi = t51;

    // 0x142219b79: shr rdi, cl
    rdi = t52;

    // 0x142219b86: mov r11, r13
    r11 = v3574;

    // 0x142219b89: xor r11, r10
    r11 = t53;

    // 0x142219b8c: imul r11, r10
    r11 = t54;

    // 0x142219b90: mov rcx, r11
    rcx = v3627;

    // 0x142219b93: shr rcx, 0x3c
    rcx = t55;

    // 0x142219b97: mov rbx, r11
    rbx = v3627;

    // 0x142219b9a: shr rbx, 0x20
    rbx = t56;

    // 0x142219b9e: shr rbx, cl
    rbx = t57;

    // 0x142219ba1: xor rdi, r9
    rdi = t58;

    // 0x142219ba4: imul rdi, r8
    rdi = t59;

    // 0x142219ba8: xor rbx, r11
    rbx = t60;

    // 0x142219bab: imul rbx, r10
    rbx = t61;

    // 0x142219baf: xor rbx, rdi
    rbx = t62;

    // 0x142219bbc: xor r8, rbx
    r8 = t63;

    // 0x142219bc9: mov r10, r13
    r10 = v3574;

    // 0x142219bcc: xor r10, r9
    r10 = t64;

    // 0x142219bcf: imul r10, r9
    r10 = t65;

    // 0x142219bd3: mov rcx, r10
    rcx = v3705;

    // 0x142219bd6: shr rcx, 0x3c
    rcx = t66;

    // 0x142219bda: mov r11, r10
    r11 = v3705;

    // 0x142219bdd: shr r11, 0x20
    r11 = t67;

    // 0x142219be1: shr r11, cl
    r11 = t68;

    // 0x142219be4: xor r11, r10
    r11 = t69;

    // 0x142219be7: imul r11, r9
    r11 = t70;

    // 0x142219beb: xor r11, rdi
    r11 = t71;

    // 0x142219bf8: xor r9, r11
    r9 = t72;

    // 0x142219c05: mov r11, r13
    r11 = v3574;

    // 0x142219c08: xor r11, r10
    r11 = t73;

    // 0x142219c0b: imul r11, r10
    r11 = t74;

    // 0x142219c0f: mov rcx, r11
    rcx = v3772;

    // 0x142219c12: shr rcx, 0x3c
    rcx = t75;

    // 0x142219c16: mov rbx, r11
    rbx = v3772;

    // 0x142219c19: shr rbx, 0x20
    rbx = t76;

    // 0x142219c1d: shr rbx, cl
    rbx = t77;

    // 0x142219c20: or r9, r8
    r9 = t78;

    // 0x142219c23: xor rbx, r11
    rbx = t79;

    // 0x142219c26: imul rbx, r10
    rbx = t80;

    // 0x142219c2a: xor rbx, rdi
    rbx = t81;

    // 0x142219c37: xor rcx, rbx
    rcx = t82;

    // 0x142219c49: sub r8, rsi
    r8 = t83;

    // 0x142219c4c: add r8, 0x96a66
    r8 = t84;

    // 0x142219c5b: imul r8, r10
    r8 = v3854;

    // 0x142219c5f: or rcx, r9
    rcx = t85;

    // 0x142219c67: sete cl
    rcx = t86;

    // 0x142219c6e: and ecx, edx
    rcx = t87;

    // 0x142219c70: mov r10, rcx
    r10 = v3895;

    // 0x142219c81: mov r9, r13
    r9 = v3574;

    // 0x142219c84: xor r9, rdx
    r9 = t88;

    // 0x142219c87: imul r9, rdx
    r9 = t89;

    // 0x142219c8b: mov rcx, r9
    rcx = v3926;

    // 0x142219c8e: shr rcx, 0x3c
    rcx = t90;

    // 0x142219c92: mov r11, r9
    r11 = v3926;

    // 0x142219c95: shr r11, 0x20
    r11 = t91;

    // 0x142219c99: shr r11, cl
    r11 = t92;

    // 0x142219c9c: xor r11, r9
    r11 = t93;

    // 0x142219c9f: imul r11, rdx
    r11 = t94;

    // 0x142219ca3: xor r11, rdi
    r11 = t95;

    // 0x142219cad: add r8, rsi
    r8 = t96;

    // 0x142219cb0: mov rcx, r11
    rcx = v3966;

    // 0x142219cb3: sub rcx, r8
    rcx = t97;

    // 0x142219cc0: add r14, rcx
    r14 = t98;

    // 0x142219cc3: mov r11, r12
    r11 = v2673;

    // 0x142219cca: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142219cdc: mov r9, rdx
    r9 = v4025;

    // 0x142219cdf: xor r9, rsi
    r9 = v4027;

    // 0x142219ce6: mov rcx, r9
    rcx = v4038;

    // 0x142219ced: mov rdi, r9
    rdi = v4038;

    // 0x142219cf7: imul r14, r10
    r14 = t99;

    // 0x142219cfb: add r14, r8
    r14 = t100;

    // 0x142219d0f: mov r9, rdx
    r9 = v4025;

    // 0x142219d12: xor r9, r8
    r9 = v4090;

    // 0x142219d19: mov rcx, r9
    rcx = v4101;

    // 0x142219d20: mov rsi, r9
    rsi = v4101;

    // 0x142219d3e: mov r9, rdx
    r9 = v4025;

    // 0x142219d41: xor r9, r8
    r9 = v4148;

    // 0x142219d48: mov rcx, r9
    rcx = v4159;

    // 0x142219d4f: mov r10, r9
    r10 = v4159;

    // 0x142219d66: mov rdi, rcx
    rdi = v4190;

    // 0x142219d9d: sub r12, r14
    r12 = t101;

    // 0x142219da7: imul r12, rcx
    r12 = v4259;

    // 0x142219dab: mov rcx, rdi
    rcx = v4197;

    // 0x142219dc0: mov rdi, rdx
    rdi = v4025;

    // 0x142219dc3: xor rdi, rax
    rdi = v4302;

    // 0x142219dca: mov rcx, rdi
    rcx = v4313;

    // 0x142219dd1: mov r8, rdi
    r8 = v4313;

    // 0x142219e06: mov rdi, rcx
    rdi = v4386;

    // 0x142219e17: xor rdx, rax
    rdx = v4406;

    // 0x142219e1e: mov rcx, rdx
    rcx = v4415;

    // 0x142219e25: mov r8, rdx
    r8 = v4415;

    // 0x142219e40: mov rdx, r8
    rdx = v4455;

    // 0x142219e43: sub rdx, r14
    rdx = t102;

    // 0x142219e46: sub rdx, r12
    rdx = t103;

    // 0x142219e49: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x142219e57: mov r10, rax
    r10 = v4491;

    // 0x142219e5a: xor r10, rsi
    r10 = t104;

    // 0x142219e5d: imul r10, rsi
    r10 = t105;

    // 0x142219e61: mov rcx, r10
    rcx = v4504;

    // 0x142219e64: shr rcx, 0x3c
    rcx = t106;

    // 0x142219e68: mov r8, r10
    r8 = v4504;

    // 0x142219e6b: shr r8, 0x20
    r8 = t107;

    // 0x142219e6f: shr r8, cl
    r8 = t108;

    // 0x142219e7c: add r9, rdx
    r9 = t109;

    // 0x142219e7f: xor r8, r10
    r8 = t110;

    // 0x142219e82: imul r8, rsi
    r8 = t111;

    // 0x142219e90: mov rsi, rax
    rsi = v4491;

    // 0x142219e93: xor rsi, rdx
    rsi = t112;

    // 0x142219e96: imul rsi, rdx
    rsi = t113;

    // 0x142219e9a: mov rcx, rsi
    rcx = v4565;

    // 0x142219e9d: shr rcx, 0x3c
    rcx = t114;

    // 0x142219ea1: mov r10, rsi
    r10 = v4565;

    // 0x142219ea4: shr r10, 0x20
    r10 = t115;

    // 0x142219ea8: shr r10, cl
    r10 = t116;

    // 0x142219eab: xor r10, rsi
    r10 = t117;

    // 0x142219eae: imul r10, rdx
    r10 = t118;

    // 0x142219eb2: xor r10, r8
    r10 = t119;

    // 0x142219ebf: xor rdx, r10
    rdx = t120;

    // 0x142219ecc: mov r11, rax
    r11 = v4491;

    // 0x142219ecf: xor r11, r10
    r11 = t121;

    // 0x142219ed2: imul r11, r10
    r11 = t122;

    // 0x142219ed6: mov rcx, r11
    rcx = v4632;

    // 0x142219ed9: shr rcx, 0x3c
    rcx = t123;

    // 0x142219edd: mov rsi, r11
    rsi = v4632;

    // 0x142219ee0: shr rsi, 0x20
    rsi = t124;

    // 0x142219ee4: shr rsi, cl
    rsi = t125;

    // 0x142219ee7: xor rsi, r11
    rsi = t126;

    // 0x142219eea: imul rsi, r10
    rsi = t127;

    // 0x142219eee: xor rsi, r8
    rsi = t128;

    // 0x142219efb: mov r11, rax
    r11 = v4491;

    // 0x142219efe: xor r11, r10
    r11 = t129;

    // 0x142219f01: imul r11, r10
    r11 = t130;

    // 0x142219f05: mov rcx, r11
    rcx = v4690;

    // 0x142219f08: shr rcx, 0x3c
    rcx = t131;

    // 0x142219f0c: mov rbx, r11
    rbx = v4690;

    // 0x142219f0f: shr rbx, 0x20
    rbx = t132;

    // 0x142219f13: shr rbx, cl
    rbx = t133;

    // 0x142219f20: xor rcx, rsi
    rcx = t134;

    // 0x142219f23: or rcx, rdx
    rcx = t135;

    // 0x142219f26: xor rbx, r11
    rbx = t136;

    // 0x142219f29: imul rbx, r10
    rbx = t137;

    // 0x142219f2d: xor rbx, r8
    rbx = t138;

    // 0x142219f3a: xor r10, rbx
    r10 = t139;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3012;

    // 0x142219f58: lea rdx, [r12 + r9]
    rdx = v4280;

    // 0x142219f5c: add rdx, r14
    rdx = t140;

    // 0x142219f69: sub rsi, rdx
    rsi = t141;

    // 0x142219f74: imul rsi, r11
    rsi = v4809;

    // 0x142219f7b: or r10, rcx
    r10 = t142;

    // 0x142219f7e: sete r11b
    r11 = t143;

    // 0x142219f82: mov r15, r11
    r15 = v4848;

    // 0x142219f8f: xor rax, r10
    rax = t144;

    // 0x142219f92: imul rax, r10
    rax = t145;

    // 0x142219f96: mov rcx, rax
    rcx = v4861;

    // 0x142219f99: shr rcx, 0x3c
    rcx = t146;

    // 0x142219f9d: mov r11, rax
    r11 = v4861;

    // 0x142219fa0: shr r11, 0x20
    r11 = t147;

    // 0x142219fa4: shr r11, cl
    r11 = t148;

    // 0x142219fa7: and r15d, edi
    r15 = t149;

    // 0x142219fae: xor r11, rax
    r11 = t150;

    // 0x142219fb1: imul r11, r10
    r11 = t151;

    // 0x142219fb5: xor r11, r8
    r11 = t152;

    // 0x142219fbf: mov rax, r11
    rax = v4920;

    // 0x142219fc2: sub rax, r14
    rax = t153;

    // 0x142219fc5: sub rax, r12
    rax = t154;

    // 0x142219fc8: sub rax, r9
    rax = v4948;

    // 0x142219fcb: sub rax, rsi
    rax = t155;

    // 0x142219fd8: add rcx, rax
    rcx = t156;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x142219fe9: add rdx, rax
    rdx = t157;

    // 0x142219fec: add rdx, rsi
    rdx = t158;

    // 0x142219ff9: add rax, rdx
    rax = t159;

    // 0x142219ffc: imul rcx, r15
    rcx = t160;

    // 0x14221a000: add rax, rcx
    rax = t161;

    // 0x14221a00c: mov esi, r13d
    rsi = t162;

    // 0x14221a00f: and esi, edx
    rsi = t163;

    // 0x14221a011: mov eax, r13d
    rax = t164;

    // 0x14221a014: and eax, 0x144918
    rax = t165;

    // 0x14221a019: add eax, eax
    rax = t166;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    r12 = t167;

    // 0x14221a022: and r12d, edx
    r12 = t168;

    // 0x14221a025: neg eax
    rax = t169;

    // 0x14221a027: lea r15d, [rax + r13]
    r15 = t170;

    // 0x14221a02b: add r15d, 0x344918
    r15 = t171;

    // 0x14221a032: and r15d, edx
    r15 = t172;

    // 0x14221a035: mov rax, r13
    rax = v3574;

    // 0x14221a038: shr rax, 0x16
    rax = t173;

    // 0x14221a03c: mov ecx, eax
    rcx = t174;

    // 0x14221a03e: and ecx, edx
    rcx = t175;

    // 0x14221a040: mov rdi, r13
    rdi = v3574;

    // 0x14221a043: mov r14, r13
    r14 = v3574;

    // 0x14221a046: shr rdi, 0x15
    rdi = t176;

    // 0x14221a04a: and edi, 0x33575f
    rdi = t177;

    // 0x14221a056: seta r11b
    r11 = t178;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v2048;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v2050;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v2051;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v2049;

    // 0x14221a095: mov r9, qword ptr [r8 + 0x198]
    r9 = v2729;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v2976;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v3184;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3456;

    // 0x14221a0b6: adc eax, 0x39abaf
    rax = t179;

    // 0x14221a0bb: mov esi, eax
    rsi = t179;

    // 0x14221a0bd: sub esi, edi
    rsi = t180;

    // 0x14221a0bf: sub esi, r11d
    rsi = t181;

    // 0x14221a0c2: mov r12d, esi
    r12 = t181;

    // 0x14221a0c5: shl rsi, 0x16
    rsi = t182;

    // 0x14221a0c9: or rsi, r15
    rsi = t183;

    // 0x14221a0cc: and r12d, edx
    r12 = t184;

    // 0x14221a0cf: and eax, edx
    rax = t185;

    // 0x14221a0d1: mov r8, r14
    r8 = v5141;

    // 0x14221a0d8: mov rdx, r14
    rdx = v5141;

    // 0x14221a0db: shr rdx, 0x2c
    rdx = t186;

    // 0x14221a0df: shr r8, 0x2b
    r8 = t187;

    // 0x14221a0e3: and r8d, 0x449c3
    r8 = t188;

    // 0x14221a0ea: add edi, r11d
    rdi = t189;

    // 0x14221a0ed: neg edi
    rdi = t190;

    // 0x14221a0f8: sete r9b
    r9 = t191;

    // 0x14221a0fc: and r9d, r11d
    r9 = t192;

    // 0x14221a104: seta dil
    rdi = t193;

    // 0x14221a108: or edi, r9d
    rdi = t194;

    // 0x14221a10b: add edi, r8d
    rdi = t195;

    // 0x14221a110: adc edx, 0
    rdx = t196;

    // 0x14221a113: sub edx, edi
    rdx = t197;

    // 0x14221a11f: and r10, rsi
    r10 = t198;

    // 0x14221a122: add edx, 0x224e1
    rdx = t199;

    // 0x14221a128: shl rdx, 0x2c
    rdx = t200;

    // 0x14221a12c: or r10, rdx
    r10 = t201;

    // 0x14221a12f: mov al, byte ptr [rbp - 1]
    rax = t202;

    // 0x14221a132: or al, bl
    rax = t203;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v3895;

    // 0x14221a144: sub r13, r10
    r13 = t204;

    // 0x14221a147: mov rsi, r13
    rsi = v5550;

    // 0x14221a14a: imul rsi, rax
    rsi = t205;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v4386;

    // 0x14221a152: mov rax, r14
    rax = v5564;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v4267;

    // 0x14221a159: or rax, r12
    rax = v5568;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v2805;

    // 0x14221a181: mov r8, rcx
    r8 = v5601;

    // 0x14221a184: sub r8, r10
    r8 = t206;

    // 0x14221a187: sub r8, rsi
    r8 = t207;

    // 0x14221a18a: imul r8, rax
    r8 = v5619;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t208;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v5216;

    // 0x14221a196: sub r11, r9
    r11 = t209;

    // 0x14221a199: add r9, r8
    r9 = t210;

    // 0x14221a19c: sub r11, r8
    r11 = t211;

    // 0x14221a19f: add r8, rsi
    r8 = t212;

    // 0x14221a1a2: sub r13, r8
    r13 = t213;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v4817;

    // 0x14221a1a9: imul r11, rax
    r11 = v5651;

    // 0x14221a1ad: add r9, r11
    r9 = t214;

    // 0x14221a1b0: sub r13, r11
    r13 = t215;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v4891;

    // 0x14221a1b7: imul r13, r11
    r13 = t216;

    // 0x14221a1bb: add r13, r9
    r13 = t217;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5177;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t218;

    // 0x14221a1cf: add r8, rsi
    r8 = t219;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4362;

    // 0x14221a1e0: or r11, rax
    r11 = t220;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t221;

    // 0x14221a1fc: or rdx, r11
    rdx = v5740;

    // 0x14221a1ff: imul r8, rdx
    r8 = t222;

    // 0x14221a203: add r8, rcx
    r8 = t223;

    // 0x14221a21a: mov cl, byte ptr [rbp - 2]
    rcx = t224;

    // 0x14221a21d: or cl, byte ptr [rbp - 1]
    rcx = t224;

    // 0x14221a220: and dil, cl
    rdi = t225;

    // 0x14221a223: movzx ecx, dil
    rcx = t226;

    // 0x14221a227: mov rax, r11
    rax = v5740;

    // 0x14221a22a: or rax, r12
    rax = t227;

    // 0x14221a22d: or rcx, r14
    rcx = v5835;

    // 0x14221a230: or rcx, rax
    rcx = t228;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v5203;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5190;

    // 0x14221a23e: sub rax, rdi
    rax = t229;

    // 0x14221a241: imul rax, rdx
    rax = t230;

    // 0x14221a245: add rax, rdi
    rax = t231;

    // 0x14221a25d: imul rcx, rax
    rcx = t232;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v3895;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = t233;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = t234;

    // 0x14221a26d: imul r10, rax
    r10 = t235;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v5141;

    // 0x14221a27f: mov r9, rax
    r9 = v5934;

    // 0x14221a282: and r9, rdx
    r9 = t236;

    // 0x14221a285: add r9, r9
    r9 = t237;

    // 0x14221a288: add rdx, rax
    rdx = t238;

    // 0x14221a28b: mov rsi, rdx
    rsi = v5953;

    // 0x14221a28e: sub rdx, r9
    rdx = t239;

    // 0x14221a29b: and rsi, r9
    rsi = t240;

    // 0x14221a29e: and rdx, r9
    rdx = t241;

    // 0x14221a2ae: add rcx, r9
    rcx = t242;

    // 0x14221a2b1: mov r15, rax
    r15 = v5934;

    // 0x14221a2b4: shr r15, 0x2a
    r15 = t243;

    // 0x14221a2b8: shr rax, 0x29
    rax = t244;

    // 0x14221a2bc: and eax, 0x2a2d9a
    rax = t245;

    // 0x14221a2c1: mov r12, rax
    r12 = v6022;

    // 0x14221a2c9: seta al
    rax = t246;

    // 0x14221a2cc: or eax, r12d
    rax = t247;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v5027;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5876;

    // 0x14221a2fe: mov r13, rsi
    r13 = v6066;

    // 0x14221a301: adc r15d, 0
    r15 = t248;

    // 0x14221a305: sub r15d, eax
    r15 = t249;

    // 0x14221a308: add r15d, 0x1516cd
    r15 = t250;

    // 0x14221a30f: shl r15, 0x2a
    r15 = t251;

    // 0x14221a313: or r15, rdx
    r15 = t252;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = t253;

    // 0x14221a31a: mov rax, r15
    rax = v6163;

    // 0x14221a31d: sub rax, r10
    rax = t254;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5570;

    // 0x14221a324: imul rax, rdx
    rax = v6180;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5216;

    // 0x14221a32c: sub rcx, r10
    rcx = t255;

    // 0x14221a32f: sub rcx, rax
    rcx = t256;

    // 0x14221a332: imul rcx, r11
    rcx = t257;

    // 0x14221a336: add rax, r10
    rax = t258;

    // 0x14221a339: add rax, rcx
    rax = t259;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5229;

    // 0x14221a34a: sub rcx, rbx
    rcx = t260;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t261;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = t262;

    // 0x14221a356: sub r15, rbx
    r15 = t263;

    // 0x14221a359: sub r14, rax
    r14 = t264;

    // 0x14221a35c: add r15, r14
    r15 = t265;

    // 0x14221a35f: imul r15, rdx
    r15 = v6275;

    // 0x14221a363: add rdi, r14
    rdi = t266;

    // 0x14221a366: add r14, rcx
    r14 = t267;

    // 0x14221a369: add rax, r9
    rax = t268;

    // 0x14221a36c: sub rdi, r15
    rdi = t269;

    // 0x14221a36f: sub r14, r15
    r14 = t270;

    // 0x14221a372: add rax, r15
    rax = t271;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v4817;

    // 0x14221a379: imul rdi, r9
    rdi = v6311;

    // 0x14221a37d: sub r14, rdi
    r14 = t272;

    // 0x14221a380: add rax, rdi
    rax = t273;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v4891;

    // 0x14221a387: imul r14, r10
    r14 = t274;

    // 0x14221a38b: add rax, r14
    rax = t275;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3966;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4455;

    // 0x14221a3a3: sub rcx, rdx
    rcx = t276;

    // 0x14221a3b0: add rax, rcx
    rax = t277;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4386;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4920;

    // 0x14221a3c2: sub rcx, rdx
    rcx = t278;

    // 0x14221a3c5: sub rcx, rax
    rcx = v6412;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v6420;

    // 0x14221a3d5: add rcx, rsi
    rcx = t279;

    // 0x14221a3d8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t280;

    // 0x14221a3df: add rdx, rax
    rdx = v6440;

    // 0x14221a3ec: add rax, rdx
    rax = t281;

    // 0x14221a3ef: imul rcx, r10
    rcx = t282;

    // 0x14221a3f3: add rax, rcx
    rax = t283;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v3862;

    // 0x14221a40b: imul rax, r8
    rax = v6489;

    // 0x14221a419: imul r8, rcx
    r8 = v6497;

    // 0x14221a42a: imul rcx, qword ptr [rbp - 0x28]
    rcx = t284;

    // 0x14221a42f: sub r8, rcx
    r8 = t285;

    // 0x14221a43c: add rdx, r8
    rdx = t286;

    // 0x14221a43f: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6527;

    // 0x14221a444: sub r8, rdx
    r8 = t287;

    // 0x14221a451: add rsi, r8
    rsi = t288;

    // 0x14221a458: sub r8, rsi
    r8 = v6539;

    // 0x14221a465: add rdi, r8
    rdi = t289;

    // 0x14221a468: imul rdi, r9
    rdi = v6571;

    // 0x14221a46c: sub r8, rdi
    r8 = t290;

    // 0x14221a46f: mov r9, r8
    r9 = v6583;

    // 0x14221a47c: add r8, r9
    r8 = t291;

    // 0x14221a47f: imul r8, r10
    r8 = t292;

    // 0x14221a48a: add rax, rcx
    rax = t293;

    // 0x14221a48d: add rax, rdx
    rax = t294;

    // 0x14221a490: add rax, rsi
    rax = v6623;

    // 0x14221a493: add rax, rdi
    rax = t295;

    // 0x14221a496: add rax, r8
    rax = t296;

    // 0x14221a4a3: add rcx, rax
    rcx = t297;

    // 0x14221a4a6: add rcx, qword ptr [rbp - 0x60]
    rcx = t298;

    // 0x14221a4aa: mov r12, r13
    r12 = v6127;

    // 0x14221a4b4: pop rbp
    rbp = v2057;

    // 0x140487e8e: mov rsp, r12
    rsp = v6673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5703;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5792;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5997;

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
    r9 = v6114;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6224;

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
    rdx = v6363;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f8670: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x1400f8674: mov rax, rcx
    rax = v6701;

    // 0x1400f8677: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400f8681: mov rbx, rcx
    rbx = v6701;

    // 0x1400f8684: imul rbx, r8
    rbx = t299;

    // 0x1400f8688: mov r9, rbx
    r9 = v6841;

    // 0x1400f868b: shr r9, 0x20
    r9 = t300;

    // 0x1400f868f: mov rcx, rbx
    rcx = v6841;

    // 0x1400f8692: shr rcx, 0x3c
    rcx = t301;

    // 0x1400f8696: shr r9, cl
    r9 = t302;

    // 0x1400f8699: mov rsi, rdx
    rsi = v6757;

    // 0x1400f869c: mov rdx, qword ptr [rdx + 8]
    rdx = t303;

    // 0x1400f86a0: add rsi, 8
    rsi = t304;

    // 0x1400f86a9: xor rbx, r9
    rbx = t305;

    // 0x1400f86ac: imul rbx, r8
    rbx = t306;

    // 0x1400f86b0: xor rbx, rax
    rbx = t307;

    // 0x1400f86bd: imul rcx, rbx
    rcx = t308;

    // 0x1400f86cb: xor rdi, rax
    rdi = t309;

    // 0x1400f86ce: xor rdi, rcx
    rdi = t310;

    // 0x1400f86db: imul rax, rbx
    rax = t311;

    // 0x1400f86e6: sub r14, rax
    r14 = t312;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    rcx = t313;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    rcx = t314;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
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
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x1403c4112: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400666c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400666d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400666eb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0x84058865b52c166d;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x84058865b52c166e;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2840;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3ebd66a9b3da3bef;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x3ebd66a9b3da3bf0;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2976;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x2874e57ccdc4111a;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3126;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3184;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xd2;
    *(uint8_t*)0x7fff001fed66 = 0x1e;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0xea;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xe2;
    *(uint64_t*)0x7fff001fed60 = v3456;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x142219b49: and esi, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3862;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2e = t401;

    // 0x142219c6e: and ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v3895;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v3966;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe2;
    *(uint8_t*)0x7fff001fed76 = 0x90;
    *(uint8_t*)0x7fff001fed75 = 0x2d;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0x74;
    *(uint8_t*)0x7fff001fed71 = 0x30;
    *(uint64_t*)0x7fff001fed70 = v4190;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x32;
    *(uint8_t*)0x7fff001fed7e = 0x3d;
    *(uint8_t*)0x7fff001fed7d = 0xb4;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0xc8;
    *(uint64_t*)0x7fff001fed78 = v4230;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4267;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x72;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0xba;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0x23;
    *(uint8_t*)0x7fff001fed92 = 0x54;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v4362;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4386;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x37;
    *(uint8_t*)0x7fff001fed6e = 0xdf;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x47;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0xd0;
    *(uint8_t*)0x7fff001fed69 = 0xfa;
    *(uint64_t*)0x7fff001fed68 = v4455;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xec;
    *(uint8_t*)0x7fff001fedae = 0xe2;
    *(uint8_t*)0x7fff001fedad = 0x93;
    *(uint8_t*)0x7fff001fedac = 0x4;
    *(uint8_t*)0x7fff001fedab = 0x14;
    *(uint8_t*)0x7fff001fedaa = 0x6;
    *(uint8_t*)0x7fff001feda9 = 0x90;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4817;

    // 0x142219fa7: and r15d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v4891;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v4920;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0x59;
    *(uint8_t*)0x7fff001fed8c = 0xfa;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v4984;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t432;
    *(uint8_t*)0x7fff001fedd6 = t433;
    *(uint8_t*)0x7fff001fedd5 = t434;
    *(uint8_t*)0x7fff001fedd4 = t435;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v5027;

    // 0x14221a00c: mov esi, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x14221a00f: and esi, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14221a011: mov eax, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x14221a014: and eax, 0x144918
    *(bytes<0>*)<sym> = t441;

    // 0x14221a019: add eax, eax
    *(bytes<0>*)<sym> = t442;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    *(bytes<0>*)<sym> = t443;

    // 0x14221a022: and r12d, edx
    *(bytes<0>*)<sym> = t444;

    // 0x14221a025: neg eax
    *(bytes<0>*)<sym> = t445;

    // 0x14221a027: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t446;

    // 0x14221a02b: add r15d, 0x344918
    *(bytes<0>*)<sym> = t447;

    // 0x14221a032: and r15d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x14221a03c: mov ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x14221a03e: and ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x14221a04a: and edi, 0x33575f
    *(bytes<0>*)<sym> = t451;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t453;
    *(uint8_t*)0x7fff001fedbe = t454;
    *(uint8_t*)0x7fff001fedbd = t455;
    *(uint8_t*)0x7fff001fedbc = t456;
    *(uint8_t*)0x7fff001fedbb = t457;
    *(uint8_t*)0x7fff001fedba = t458;
    *(uint8_t*)0x7fff001fedb9 = t459;
    *(uint64_t*)0x7fff001fedb8 = v5177;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v5190;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v5203;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t467;
    *(uint8_t*)0x7fff001fedde = t468;
    *(uint8_t*)0x7fff001feddd = t469;
    *(uint8_t*)0x7fff001feddc = t470;
    *(uint8_t*)0x7fff001feddb = t471;
    *(uint8_t*)0x7fff001fedda = t472;
    *(uint8_t*)0x7fff001fedd9 = t473;
    *(uint64_t*)0x7fff001fedd8 = v5216;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t474;
    *(uint8_t*)0x7fff001fed9e = t475;
    *(uint8_t*)0x7fff001fed9d = t476;
    *(uint8_t*)0x7fff001fed9c = t477;
    *(uint8_t*)0x7fff001fed9b = t478;
    *(uint8_t*)0x7fff001fed9a = t479;
    *(uint8_t*)0x7fff001fed99 = t480;
    *(uint64_t*)0x7fff001fed98 = v5229;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x60;
    *(uint8_t*)0x7fff001fede6 = 0x6b;
    *(uint8_t*)0x7fff001fede5 = 0x97;
    *(uint8_t*)0x7fff001fede4 = 0xda;
    *(uint8_t*)0x7fff001fede3 = 0xe2;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0x8c;
    *(uint64_t*)0x7fff001fede0 = v5242;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x86;
    *(uint64_t*)0x7fff001ff008 = v5257;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x14221a0b6: adc eax, 0x39abaf
    *(bytes<0>*)<sym> = t482;

    // 0x14221a0bd: sub esi, edi
    *(bytes<0>*)<sym> = t483;

    // 0x14221a0bf: sub esi, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x14221a0cc: and r12d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14221a0cf: and eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v5141;

    // 0x14221a0e3: and r8d, 0x449c3
    *(bytes<0>*)<sym> = t494;

    // 0x14221a0ea: add edi, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x14221a0ed: neg edi
    *(bytes<0>*)<sym> = t496;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t497;

    // 0x14221a0fc: and r9d, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x14221a108: or edi, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x14221a10b: add edi, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x14221a110: adc edx, 0
    *(bytes<0>*)<sym> = t503;

    // 0x14221a113: sub edx, edi
    *(bytes<0>*)<sym> = t504;

    // 0x14221a122: add edx, 0x224e1
    *(bytes<0>*)<sym> = t505;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t407;
    *(uint8_t*)0x7fff001fee12 = t408;
    *(uint8_t*)0x7fff001fee11 = t409;
    *(uint64_t*)0x7fff001fee10 = v5532;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5570;

    // 0x14221a223: movzx ecx, dil
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t512;
    *(uint8_t*)0x7fff001fee26 = t513;
    *(uint8_t*)0x7fff001fee25 = t514;
    *(uint8_t*)0x7fff001fee24 = t515;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
    *(uint64_t*)0x7fff001fee20 = v5876;

    // 0x14221a2bc: and eax, 0x2a2d9a
    *(bytes<0>*)<sym> = t519;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t520;

    // 0x14221a2cc: or eax, r12d
    *(bytes<0>*)<sym> = t521;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = t522;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t523;
    *(uint8_t*)0x7fff001fee46 = t524;
    *(uint8_t*)0x7fff001fee45 = t525;
    *(uint8_t*)0x7fff001fee44 = t526;
    *(uint8_t*)0x7fff001fee43 = t527;
    *(uint8_t*)0x7fff001fee42 = t528;
    *(uint8_t*)0x7fff001fee41 = t529;
    *(uint64_t*)0x7fff001fee40 = v6068;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v5703;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v5792;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t544;
    *(uint8_t*)0x7fff001fee8e = t545;
    *(uint8_t*)0x7fff001fee8d = t546;
    *(uint8_t*)0x7fff001fee8c = t547;
    *(uint8_t*)0x7fff001fee8b = t548;
    *(uint8_t*)0x7fff001fee8a = t549;
    *(uint8_t*)0x7fff001fee89 = t550;
    *(uint64_t*)0x7fff001fee88 = v5997;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v6114;

    // 0x14221a301: adc r15d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x14221a305: sub r15d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x14221a308: add r15d, 0x1516cd
    *(bytes<0>*)<sym> = t560;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v6224;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v6363;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t575;
    *(uint8_t*)0x7fff001fefde = t576;
    *(uint8_t*)0x7fff001fefdd = t577;
    *(uint8_t*)0x7fff001fefdc = t578;
    *(uint8_t*)0x7fff001fefdb = t579;
    *(uint8_t*)0x7fff001fefda = t580;
    *(uint8_t*)0x7fff001fefd9 = t581;
    *(uint64_t*)0x7fff001fefd8 = v6470;

    // 0x140487e91: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x140487e96;

    // 0x140487e9e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x140487ea2;

    // 0x1400f866b: push r14
    *(uint8_t*)0x7fff001feff7 = t582;
    *(uint8_t*)0x7fff001feff6 = t583;
    *(uint8_t*)0x7fff001feff5 = t584;
    *(uint8_t*)0x7fff001feff4 = t585;
    *(uint8_t*)0x7fff001feff3 = t586;
    *(uint8_t*)0x7fff001feff2 = t587;
    *(uint8_t*)0x7fff001feff1 = t588;
    *(uint64_t*)0x7fff001feff0 = v6713;

    // 0x1400f866d: push rsi
    *(uint8_t*)0x7fff001fefef = t589;
    *(uint8_t*)0x7fff001fefee = t590;
    *(uint8_t*)0x7fff001fefed = t591;
    *(uint8_t*)0x7fff001fefec = t592;
    *(uint8_t*)0x7fff001fefeb = t593;
    *(uint8_t*)0x7fff001fefea = t594;
    *(uint8_t*)0x7fff001fefe9 = t595;
    *(uint64_t*)0x7fff001fefe8 = v6721;

    // 0x1400f866e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t596;
    *(uint8_t*)0x7fff001fefe6 = t597;
    *(uint8_t*)0x7fff001fefe5 = t598;
    *(uint8_t*)0x7fff001fefe4 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v6753;

    // 0x1400f866f: push rbx
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v6751;

    // 0x1400f86a4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t610;

    // 0x1400f86e9: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = t611;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    *(bytes<0>*)<sym> = t612;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    *(bytes<0>*)<sym> = t613;
```
