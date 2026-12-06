# Devirtualized pseudocode — chain driver_1404569f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404569f0` |
| seed | `0x16cfea8f413f8ce8` |
| insns_emulated | `3495` |
| expected_insns | `684` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3ff71003b1e547d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 765 |
| raw mem_writes | 6348 |
| stmts after lifting | 2011 |
| constant-only writes before fold | 839 |
| constant-only writes after fold  | 839 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 434 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2c199a8d3e22290a
   rdx = 0x4
   r12 = 0x0
   r13 = 0x4
   rsp = 0x7fff001fef58
   rip = 0x3ff71003b1e547f
```

## CSE common sub-expressions

```
    t1 = (v3066 ^ v3064)
    t2 = (v3068 * v3064)
    t3 = (v3079 >> 0x3c)
    t4 = (v3088 >> 0x20)
    t5 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
    t6 = (v3106 ^ v3104)
    t7 = (v3108 * v3104)
    t8 = (v3119 >> 0x3c)
    t9 = (v3128 >> 0x20)
   t10 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t11 = (v3097 ^ v3075)
   t12 = (v3144 * v3064)
   t13 = (v3137 ^ v3115)
   t14 = (v3155 * v3104)
   t15 = (v3162 ^ v3151)
   t16 = (v3173 + v3166)
   t17 = (v3185 ^ v3183)
   t18 = (v3187 * v3183)
   t19 = (v3198 >> 0x3c)
   t20 = (v3207 >> 0x20)
   t21 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t22 = (v3216 ^ v3194)
   t23 = (v3223 * v3183)
   t24 = (v3230 ^ v3151)
   t25 = (v3241 ^ v3234)
   t26 = (v3252 ^ v3250)
   t27 = (v3265 * v3250)
   t28 = (v3276 >> 0x3c)
   t29 = (v3285 >> 0x20)
   t30 = (v3287 >> (zext<64>(extract<7:0>(v3278)) & 0x3f))
   t31 = (v3294 ^ v3272)
   t32 = (v3301 * v3250)
   t33 = (v3308 ^ v3151)
   t34 = (v3319 ^ v3312)
   t35 = (v3321 | v3243)
   t36 = concat(0x0, ((v3340 == 1) ? 0x1 : 0x0))
   t37 = (v3346 ^ v3344)
   t38 = (v3348 * v3344)
   t39 = (v3359 >> 0x3c)
   t40 = (v3368 >> 0x20)
   t41 = (v3370 >> (zext<64>(extract<7:0>(v3361)) & 0x3f))
   t42 = (v3377 ^ v3355)
   t43 = (v3384 * v3344)
   t44 = (v3391 ^ v3151)
   t45 = concat(0x0, ((v3417 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3421)
   t47 = (v3422 * v3175)
   t48 = (v3456 ^ v3454)
   t49 = (v3458 * v3454)
   t50 = (v3469 >> 0x3c)
   t51 = (v3478 >> 0x20)
   t52 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t53 = (v3487 ^ v3465)
   t54 = (v3503 ^ v3501)
   t55 = (v3505 * v3501)
   t56 = (v3516 >> 0x3c)
   t57 = (v3525 >> 0x20)
   t58 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t59 = (v3494 * v3454)
   t60 = (v3534 ^ v3512)
   t61 = (v3545 * v3501)
   t62 = (v3552 ^ v3541)
   t63 = (v3565 ^ v3563)
   t64 = (v3567 * v3563)
   t65 = (v3578 >> 0x3c)
   t66 = (v3587 >> 0x20)
   t67 = (v3589 >> (zext<64>(extract<7:0>(v3580)) & 0x3f))
   t68 = (v3603 ^ v3556)
   t69 = (v3596 ^ v3574)
   t70 = (v3612 * v3563)
   t71 = (v3619 ^ v3541)
   t72 = (v3630 ^ v3623)
   t73 = (v3632 | v3605)
   t74 = (v3648 ^ v3646)
   t75 = (v3650 * v3646)
   t76 = (v3661 >> 0x3c)
   t77 = (v3670 >> 0x20)
   t78 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t79 = (v3679 ^ v3657)
   t80 = (v3686 * v3646)
   t81 = (v3693 ^ v3541)
   t82 = (v3704 ^ v3697)
   t83 = (v3746 - v3429)
   t84 = (v3756 + v3429)
   t85 = -(v3429)
   t86 = (v3748 + 0x2c15c)
   t87 = (v3706 | v3639)
   t88 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v3830)
   t90 = (v3851 ^ v3849)
   t91 = (v3853 * v3849)
   t92 = (v3864 >> 0x3c)
   t93 = (v3873 >> 0x20)
   t94 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t95 = (v3882 ^ v3860)
   t96 = (v3889 * v3849)
   t97 = (v3896 ^ v3541)
   t98 = (v3911 ^ v3909)
   t99 = (v3913 * v3909)
  t100 = (v3924 >> 0x3c)
  t101 = (v3933 >> 0x20)
  t102 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
  t103 = (v3949 + v3900)
  t104 = (v3942 ^ v3920)
  t105 = (v3959 * v3909)
  t106 = (v3972 ^ v3970)
  t107 = (v3974 * v3970)
  t108 = (v3985 >> 0x3c)
  t109 = (v3994 >> 0x20)
  t110 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
  t111 = (v4003 ^ v3981)
  t112 = (v4010 * v3970)
  t113 = (v4017 ^ v3966)
  t114 = (v4030 ^ v4028)
  t115 = (v4032 * v4028)
  t116 = (v4043 >> 0x3c)
  t117 = (v4052 >> 0x20)
  t118 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
  t119 = (v4068 ^ v4021)
  t120 = (v4061 ^ v4039)
  t121 = (v4077 * v4028)
  t122 = (v4084 ^ v3966)
  t123 = (v4095 ^ v4088)
  t124 = (v4097 | v4070)
  t125 = (v4113 ^ v4111)
  t126 = (v4115 * v4111)
  t127 = (v4126 >> 0x3c)
  t128 = (v4135 >> 0x20)
  t129 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
  t130 = (v4144 ^ v4122)
  t131 = (v4151 * v4111)
  t132 = (v4158 ^ v3966)
  t133 = (v4169 ^ v4162)
  t134 = (v3788 - v3815)
  t135 = (v3951 + v4178)
  t136 = (v4186 * v3831)
  t137 = (v4178 - v4194)
  t138 = (v4228 + v4220)
  t139 = (v4171 | v4104)
  t140 = concat(0x0, ((v4267 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v4271)
  t142 = (v4292 ^ v4290)
  t143 = (v4294 * v4290)
  t144 = (v4305 >> 0x3c)
  t145 = (v4314 >> 0x20)
  t146 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
  t147 = (v4323 ^ v4301)
  t148 = (v4330 * v4290)
  t149 = (v4337 ^ v3966)
  t150 = (v4220 + v4341)
  t151 = (v4359 - v4251)
  t152 = (v4369 + v4361)
  t153 = (v4371 * v4272)
  t154 = (v4251 + v4379)
  t155 = (v4396 - v4383)
  t156 = (v4406 + v4398)
  t157 = (v4429 ^ v4416)
  t158 = (v4431 * v4416)
  t159 = (v4442 >> 0x3c)
  t160 = (v4451 >> 0x20)
  t161 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
  t162 = (v4469 ^ v4467)
  t163 = (v4471 * v4467)
  t164 = (v4482 >> 0x3c)
  t165 = (v4491 >> 0x20)
  t166 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
  t167 = (v4460 ^ v4438)
  t168 = (v4507 * v4416)
  t169 = (v4500 ^ v4478)
  t170 = (v4518 * v4467)
  t171 = (v4525 ^ v4514)
  t172 = (v4536 ^ v4529)
  t173 = (v4547 ^ v4545)
  t174 = (v4549 * v4545)
  t175 = (v4560 >> 0x3c)
  t176 = (v4569 >> 0x20)
  t177 = (v4571 >> (zext<64>(extract<7:0>(v4562)) & 0x3f))
  t178 = (v4578 ^ v4556)
  t179 = (v4585 * v4545)
  t180 = (v4592 ^ v4514)
  t181 = (v4603 ^ v4596)
  t182 = (v4614 ^ v4612)
  t183 = (v4616 * v4612)
  t184 = (v4627 >> 0x3c)
  t185 = (v4636 >> 0x20)
  t186 = (v4638 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
  t187 = (v4605 | v4538)
  t188 = (v4645 ^ v4623)
  t189 = (v4659 * v4612)
  t190 = (v4666 ^ v4514)
  t191 = (v4677 ^ v4670)
  t192 = (v4679 | v4652)
  t193 = concat(0x0, ((v4728 == 1) ? 0x1 : 0x0))
  t194 = (v3450 ^ v4732)
  t195 = (v4734 * v4732)
  t196 = (v4745 >> 0x3c)
  t197 = (v4754 >> 0x20)
  t198 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
  t199 = (v4763 ^ v4741)
  t200 = (v4788 * v4732)
  t201 = (v4795 ^ v4514)
  t202 = (v4220 + v4799)
  t203 = (v4817 - v4251)
  t204 = (v4825 - v4379)
  t205 = (v4849 + v4841)
  t206 = (v3815 + v3769)
  t207 = (v4859 + v4194)
  t208 = (v4867 + v4383)
  t209 = (v4891 + v4883)
  t210 = zext<?>(v4926)
  t211 = zext<?>(v4929)
  t212 = zext<?>(v4937)
  t213 = zext<?>(v4946)
  t214 = zext<?>(v4951)
  t215 = zext<?>(v4959)
  t216 = zext<?>(v4968)
  t217 = zext<?>(v4977)
  t218 = zext<?>(v4986)
  t219 = (v4994 >> 0x1f)
  t220 = (v5003 >> 0x1e)
  t221 = zext<?>(v5012)
  t222 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v5046) & ~(v5050)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v5054)
  t225 = zext<?>(v5065)
  t226 = zext<?>(v5070)
  t227 = zext<?>(v5078)
  t228 = zext<?>(v5087)
  t229 = zext<?>(v5096)
  t230 = (v5088 << 0x1f)
  t231 = (v4987 | v5104)
  t232 = (v5118 >> 0x3e)
  t233 = concat(0x583335, ((v5129 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v5055), ((v5142 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((v5029 == 1) ? 0x1 : 0x0) & ((v5142 == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, ((((v5029 == 1) ? 0x1 : 0x0) & ((v5142 == 1) ? 0x1 : 0x0)) | ((v5129 == 1) ? 0x1 : 0x0)))
  t237 = zext<?>(v5160)
  t238 = zext<?>(v5168)
  t239 = concat(extract<63:8>(v5169), ((v5182 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, ((((~(v5046) & ~(v5050)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)))
  t241 = concat(extract<63:8>(v5071), (((~(v5195) & ~(v5199)) == 1) ? 0x1 : 0x0))
  t242 = concat(extract<63:8>(v5071), ((((~(v5195) & ~(v5199)) == 1) ? 0x1 : 0x0) | ((((~(v5046) & ~(v5050)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0))))
  t243 = concat(0x0, (((((v5029 == 1) ? 0x1 : 0x0) & ((v5142 == 1) ? 0x1 : 0x0)) | ((v5129 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5120)))
  t244 = concat(0x0, ((((((v5029 == 1) ? 0x1 : 0x0) & ((v5142 == 1) ? 0x1 : 0x0)) | ((v5129 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5120)) - (((((~(v5195) & ~(v5199)) == 1) ? 0x1 : 0x0) | ((((~(v5046) & ~(v5050)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0))) + zext<?>(v5315))))
  t245 = (v5342 & v5111)
  t246 = zext<?>(v5352)
  t247 = (v5353 << 0x3e)
  t248 = (v5344 | v5355)
  t249 = (v5427 + v4341)
  t250 = (v5445 - v2796)
  t251 = (v5455 + v5447)
  t252 = (v5494 * v3831)
  t253 = (v5488 - v5502)
  t254 = (v5525 + v5517)
  t255 = (v5443 * v5568)
  t256 = (v5417 - v5570)
  t257 = (v5604 + v5585)
  t258 = (v5517 - v5535)
  t259 = (v5628 + v5620)
  t260 = (v5630 * v5568)
  t261 = (v5620 - v5638)
  t262 = (v5661 + v5642)
  t263 = (v5700 * v5702)
  t264 = (v5702 - v5362)
  t265 = (v5708 * v5693)
  t266 = (v5704 - v5362)
  t267 = (v5720 - v5716)
  t268 = (v5742 + v5362)
  t269 = (v5796 * v5798)
  t270 = (v5552 + v5804)
  t271 = (v5806 + v5800)
  t272 = (v5822 - v5814)
  t273 = (v5832 + v5824)
  t274 = (v5788 + v5804)
  t275 = (v5842 + v5800)
  t276 = (v5834 * v5858)
  t277 = (v5850 + v5865)
  t278 = (v5888 - v5798)
  t279 = (v5890 * v5858)
  t280 = (v5898 + v5798)
  t281 = (v5956 * v5858)
  t282 = (v5987 + v4799)
  t283 = (v6007 + v6005)
  t284 = (v6017 + v5570)
  t285 = (v6041 + v6033)
  t286 = (v6076 + v6074)
  t287 = (v6086 + v6078)
  t288 = (v6088 + v5465)
  t289 = (v6125 + v6117)
  t290 = (v6139 + v5502)
  t291 = (v6147 + v5535)
  t292 = (v6155 + v5638)
  t293 = (v6187 + v6179)
  t294 = (v6189 + v4905)
  t295 = (v6419 * v6417)
  t296 = (v6425 >> 0x20)
  t297 = (v6434 >> 0x3c)
  t298 = (v6427 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t299 = (v6443 ^ v6421)
  t300 = (v6454 * v6417)
  t301 = (v6461 ^ v6415)
  t302 = (v6472 - v6287)
  t303 = (v6482 * v6465)
  t304 = (v6488 ^ v6484)
  t305 = (v6517 * v6465)
  t306 = (v6523 ^ v6519)
  t307 = (v6532 * v6465)
  t308 = (v6538 ^ v6534)
  t309 = (v6547 * v6465)
  t310 = (v6553 ^ v6549)
  t311 = (v6562 * v6465)
  t312 = (v6568 ^ v6564)
  t313 = (v6588 * v6465)
  t314 = (v6605 - v6601)
  t315 = (v6626 - v6601)
  t316 = (v6662 - v6647)
  t317 = zext<?>(v6681)
  t318 = (v6664 >>a (zext<64>(extract<7:0>(v6540)) & 0x3f))
  t319 = (v6647 + (v6684 * 0x4))
  t320 = (0xfffffffffffffffc + v6450)
  t321 = (v6695 - v6647)
  t322 = zext<?>(v6705)
  t323 = (v6697 >>a (zext<64>(extract<7:0>(v6555)) & 0x3f))
  t324 = (v6708 + v6525)
  t325 = zext<?>(v6732)
  t326 = (v6724 >> (zext<64>(extract<7:0>(v6540)) & 0x3f))
  t327 = zext<?>(v6744)
  t328 = (v6742 << (zext<64>(extract<7:0>(v6525)) & 0x3f))
  t329 = -(v6780)
  t330 = (v6735 * 0x4)
  t331 = -(v6790)
  t332 = -(v6824)
  t333 = (v6747 << 0x2)
  t334 = -(v6834)
  t335 = (v6910 + 0x4)
  t336 = zext<?>(v6977)
  t337 = (v6975 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
  t338 = zext<?>(v6987)
  t339 = (v6413 >> (zext<64>(extract<7:0>(v6555)) & 0x3f))
  t340 = (v6990 + v6980)
  t341 = (v7005 - v6647)
  t342 = (v6649 - v6920)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v2809)
  t428 = extract<55:48>(v2809)
  t429 = extract<47:40>(v2809)
  t430 = extract<39:32>(v2809)
  t431 = extract<31:24>(v2809)
  t432 = extract<23:16>(v2809)
  t433 = extract<15:8>(v2809)
  t434 = (v3395 - v3402)
  t435 = (extract<31:0>(v3419) & extract<31:0>(v3342))
  t436 = extract<63:56>(v3769)
  t437 = extract<55:48>(v3769)
  t438 = extract<47:40>(v3769)
  t439 = extract<39:32>(v3769)
  t440 = extract<31:24>(v3769)
  t441 = extract<23:16>(v3769)
  t442 = extract<15:8>(v3769)
  t443 = extract<63:56>(v3788)
  t444 = extract<55:48>(v3788)
  t445 = extract<47:40>(v3788)
  t446 = extract<39:32>(v3788)
  t447 = extract<31:24>(v3788)
  t448 = extract<23:16>(v3788)
  t449 = extract<15:8>(v3788)
  t450 = (extract<31:0>(v3828) & 0x1)
  t451 = extract<63:56>(v3831)
  t452 = extract<55:48>(v3831)
  t453 = extract<47:40>(v3831)
  t454 = extract<39:32>(v3831)
  t455 = extract<31:24>(v3830)
  t456 = extract<23:16>(v3830)
  t457 = extract<15:8>(v3830)
  t458 = extract<63:56>(v4194)
  t459 = extract<55:48>(v4194)
  t460 = extract<47:40>(v4194)
  t461 = extract<39:32>(v4194)
  t462 = extract<31:24>(v4194)
  t463 = extract<23:16>(v4194)
  t464 = extract<15:8>(v4194)
  t465 = (0x1 & extract<31:0>(v4269))
  t466 = extract<63:56>(v4272)
  t467 = extract<55:48>(v4272)
  t468 = extract<47:40>(v4272)
  t469 = extract<39:32>(v4272)
  t470 = extract<31:24>(v4271)
  t471 = extract<23:16>(v4271)
  t472 = extract<15:8>(v4271)
  t473 = extract<63:56>(v4341)
  t474 = extract<55:48>(v4341)
  t475 = extract<47:40>(v4341)
  t476 = extract<39:32>(v4341)
  t477 = extract<31:24>(v4341)
  t478 = extract<23:16>(v4341)
  t479 = extract<15:8>(v4341)
  t480 = extract<63:56>(v4383)
  t481 = extract<55:48>(v4383)
  t482 = extract<47:40>(v4383)
  t483 = extract<39:32>(v4383)
  t484 = extract<31:24>(v4383)
  t485 = extract<23:16>(v4383)
  t486 = extract<15:8>(v4383)
  t487 = extract<63:56>(v4799)
  t488 = extract<55:48>(v4799)
  t489 = extract<47:40>(v4799)
  t490 = extract<39:32>(v4799)
  t491 = extract<31:24>(v4799)
  t492 = extract<23:16>(v4799)
  t493 = extract<15:8>(v4799)
  t494 = extract<63:56>(v4905)
  t495 = extract<55:48>(v4905)
  t496 = extract<47:40>(v4905)
  t497 = extract<39:32>(v4905)
  t498 = extract<31:24>(v4905)
  t499 = extract<23:16>(v4905)
  t500 = extract<15:8>(v4905)
  t501 = extract<31:0>(v3907)
  t502 = (v4926 & 0x3e22290a)
  t503 = (v4929 + v4929)
  t504 = extract<31:0>((v3907 + v4924))
  t505 = (v4946 & 0x7fffffff)
  t506 = -(v4937)
  t507 = (v4959 + extract<31:0>(v3907))
  t508 = (v4968 + 0x3e22290a)
  t509 = (v4977 & 0x7fffffff)
  t510 = (extract<31:0>(v5005) & 0x30666a34)
  t511 = (v4951 - 0x3e22290a)
  t512 = (v4986 - v4951)
  t513 = (extract<31:0>(v4996) + extract<31:0>(v5035))
  t514 = extract<31:0>((v5055 + v5063))
  t515 = (v5065 & 0x7fffffff)
  t516 = (v5065 - v5012)
  t517 = (v5078 - extract<31:0>(v5052))
  t518 = (0x7fffffff & v5087)
  t519 = (v5070 - 0x5833351a)
  t520 = (v5054 & 0x7fffffff)
  t521 = (v5012 | extract<31:0>(v5052))
  t522 = -(v5160)
  t523 = (v5168 & 0x7fffffff)
  t524 = (v5096 - v5070)
  t525 = extract<63:56>(v5203)
  t526 = extract<55:48>(v5203)
  t527 = extract<47:40>(v5203)
  t528 = extract<39:32>(v5203)
  t529 = extract<31:24>(v5203)
  t530 = extract<23:16>(v5203)
  t531 = extract<15:8>(v5203)
  t532 = extract<63:56>(v5216)
  t533 = extract<55:48>(v5216)
  t534 = extract<47:40>(v5216)
  t535 = extract<39:32>(v5216)
  t536 = extract<31:24>(v5216)
  t537 = extract<23:16>(v5216)
  t538 = extract<15:8>(v5216)
  t539 = extract<63:56>(v5229)
  t540 = extract<55:48>(v5229)
  t541 = extract<47:40>(v5229)
  t542 = extract<39:32>(v5229)
  t543 = extract<31:24>(v5229)
  t544 = extract<23:16>(v5229)
  t545 = extract<15:8>(v5229)
  t546 = extract<63:56>(v5255)
  t547 = extract<55:48>(v5255)
  t548 = extract<47:40>(v5255)
  t549 = extract<39:32>(v5255)
  t550 = extract<31:24>(v5255)
  t551 = extract<23:16>(v5255)
  t552 = extract<15:8>(v5255)
  t553 = extract<63:56>(v5268)
  t554 = extract<55:48>(v5268)
  t555 = extract<47:40>(v5268)
  t556 = extract<39:32>(v5268)
  t557 = extract<31:24>(v5268)
  t558 = extract<23:16>(v5268)
  t559 = extract<15:8>(v5268)
  t560 = ((((((v5029 == 1) ? 0x1 : 0x0) & ((v5142 == 1) ? 0x1 : 0x0)) | ((v5129 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5120)) - (((((~(v5195) & ~(v5199)) == 1) ? 0x1 : 0x0) | ((((~(v5046) & ~(v5050)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0))) + zext<?>(v5315)))
  t561 = zext<?>(v5351)
  t562 = extract<63:56>(v5465)
  t563 = extract<55:48>(v5465)
  t564 = extract<47:40>(v5465)
  t565 = extract<39:32>(v5465)
  t566 = extract<31:24>(v5465)
  t567 = extract<23:16>(v5465)
  t568 = extract<15:8>(v5465)
  t569 = extract<63:56>(v5502)
  t570 = extract<55:48>(v5502)
  t571 = extract<47:40>(v5502)
  t572 = extract<39:32>(v5502)
  t573 = extract<31:24>(v5502)
  t574 = extract<23:16>(v5502)
  t575 = extract<15:8>(v5502)
  t576 = extract<63:56>(v5535)
  t577 = extract<55:48>(v5535)
  t578 = extract<47:40>(v5535)
  t579 = extract<39:32>(v5535)
  t580 = extract<31:24>(v5535)
  t581 = extract<23:16>(v5535)
  t582 = extract<15:8>(v5535)
  t583 = extract<63:56>(v5570)
  t584 = extract<55:48>(v5570)
  t585 = extract<47:40>(v5570)
  t586 = extract<39:32>(v5570)
  t587 = extract<31:24>(v5570)
  t588 = extract<23:16>(v5570)
  t589 = extract<15:8>(v5570)
  t590 = extract<63:56>(v5585)
  t591 = extract<55:48>(v5585)
  t592 = extract<47:40>(v5585)
  t593 = extract<39:32>(v5585)
  t594 = extract<31:24>(v5585)
  t595 = extract<23:16>(v5585)
  t596 = extract<15:8>(v5585)
  t597 = extract<63:56>(v5642)
  t598 = extract<55:48>(v5642)
  t599 = extract<47:40>(v5642)
  t600 = extract<39:32>(v5642)
  t601 = extract<31:24>(v5642)
  t602 = extract<23:16>(v5642)
  t603 = extract<15:8>(v5642)
  t604 = extract<63:56>(v5758)
  t605 = extract<55:48>(v5758)
  t606 = extract<47:40>(v5758)
  t607 = extract<39:32>(v5758)
  t608 = extract<31:24>(v5758)
  t609 = extract<23:16>(v5758)
  t610 = extract<15:8>(v5758)
  t611 = extract<63:56>(v5750)
  t612 = extract<55:48>(v5750)
  t613 = extract<47:40>(v5750)
  t614 = extract<39:32>(v5750)
  t615 = extract<31:24>(v5750)
  t616 = extract<23:16>(v5750)
  t617 = extract<15:8>(v5750)
  t618 = extract<63:56>(v5869)
  t619 = extract<55:48>(v5869)
  t620 = extract<47:40>(v5869)
  t621 = extract<39:32>(v5869)
  t622 = extract<31:24>(v5869)
  t623 = extract<23:16>(v5869)
  t624 = extract<15:8>(v5869)
  t625 = extract<63:56>(v5902)
  t626 = extract<55:48>(v5902)
  t627 = extract<47:40>(v5902)
  t628 = extract<39:32>(v5902)
  t629 = extract<31:24>(v5902)
  t630 = extract<23:16>(v5902)
  t631 = extract<15:8>(v5902)
  t632 = extract<63:56>(v5968)
  t633 = extract<55:48>(v5968)
  t634 = extract<47:40>(v5968)
  t635 = extract<39:32>(v5968)
  t636 = extract<31:24>(v5968)
  t637 = extract<23:16>(v5968)
  t638 = extract<15:8>(v5968)
  t639 = extract<63:56>(v6055)
  t640 = extract<55:48>(v6055)
  t641 = extract<47:40>(v6055)
  t642 = extract<39:32>(v6055)
  t643 = extract<31:24>(v6055)
  t644 = extract<23:16>(v6055)
  t645 = extract<15:8>(v6055)
  t646 = extract<63:56>(v6096)
  t647 = extract<55:48>(v6096)
  t648 = extract<47:40>(v6096)
  t649 = extract<39:32>(v6096)
  t650 = extract<31:24>(v6096)
  t651 = extract<23:16>(v6096)
  t652 = extract<15:8>(v6096)
  t653 = extract<63:56>(v6267)
  t654 = extract<55:48>(v6267)
  t655 = extract<47:40>(v6267)
  t656 = extract<39:32>(v6267)
  t657 = extract<31:24>(v6267)
  t658 = extract<23:16>(v6267)
  t659 = extract<15:8>(v6267)
  t660 = extract<63:56>(v6243)
  t661 = extract<55:48>(v6243)
  t662 = extract<47:40>(v6243)
  t663 = extract<39:32>(v6243)
  t664 = extract<31:24>(v6243)
  t665 = extract<23:16>(v6243)
  t666 = extract<15:8>(v6243)
  t667 = extract<63:56>(v6265)
  t668 = extract<55:48>(v6265)
  t669 = extract<47:40>(v6265)
  t670 = extract<39:32>(v6265)
  t671 = extract<31:24>(v6265)
  t672 = extract<23:16>(v6265)
  t673 = extract<15:8>(v6265)
  t674 = extract<63:56>(v6251)
  t675 = extract<55:48>(v6251)
  t676 = extract<47:40>(v6251)
  t677 = extract<39:32>(v6251)
  t678 = extract<31:24>(v6251)
  t679 = extract<23:16>(v6251)
  t680 = extract<15:8>(v6251)
  t681 = extract<63:56>(v6283)
  t682 = extract<55:48>(v6283)
  t683 = extract<47:40>(v6283)
  t684 = extract<39:32>(v6283)
  t685 = extract<31:24>(v6283)
  t686 = extract<23:16>(v6283)
  t687 = extract<15:8>(v6283)
  t688 = extract<63:56>(v6273)
  t689 = extract<55:48>(v6273)
  t690 = extract<47:40>(v6273)
  t691 = extract<39:32>(v6273)
  t692 = extract<31:24>(v6273)
  t693 = extract<23:16>(v6273)
  t694 = extract<15:8>(v6273)
  t695 = extract<63:56>(v6281)
  t696 = extract<55:48>(v6281)
  t697 = extract<47:40>(v6281)
  t698 = extract<39:32>(v6281)
  t699 = extract<31:24>(v6281)
  t700 = extract<23:16>(v6281)
  t701 = extract<15:8>(v6281)
  t702 = extract<63:56>(v6490)
  t703 = extract<55:48>(v6490)
  t704 = extract<47:40>(v6490)
  t705 = extract<39:32>(v6490)
  t706 = extract<31:24>(v6490)
  t707 = extract<23:16>(v6490)
  t708 = extract<15:8>(v6490)
  t709 = (v6474 - v6490)
  t710 = extract<63:56>(v6570)
  t711 = extract<55:48>(v6570)
  t712 = extract<47:40>(v6570)
  t713 = extract<39:32>(v6570)
  t714 = extract<31:24>(v6570)
  t715 = extract<23:16>(v6570)
  t716 = extract<15:8>(v6570)
  t717 = extract<63:56>(v6465)
  t718 = extract<55:48>(v6465)
  t719 = extract<47:40>(v6465)
  t720 = extract<39:32>(v6465)
  t721 = extract<31:24>(v6465)
  t722 = extract<23:16>(v6465)
  t723 = extract<15:8>(v6465)
  t724 = extract<63:56>(v6607)
  t725 = extract<55:48>(v6607)
  t726 = extract<47:40>(v6607)
  t727 = extract<39:32>(v6607)
  t728 = extract<31:24>(v6607)
  t729 = extract<23:16>(v6607)
  t730 = extract<15:8>(v6607)
  t731 = extract<63:56>(v6628)
  t732 = extract<55:48>(v6628)
  t733 = extract<47:40>(v6628)
  t734 = extract<39:32>(v6628)
  t735 = extract<31:24>(v6628)
  t736 = extract<23:16>(v6628)
  t737 = extract<15:8>(v6628)
  t738 = extract<63:56>(v6540)
  t739 = extract<55:48>(v6540)
  t740 = extract<47:40>(v6540)
  t741 = extract<39:32>(v6540)
  t742 = extract<31:24>(v6540)
  t743 = extract<23:16>(v6540)
  t744 = extract<15:8>(v6540)
  t745 = (v6413 - v6525)
  t746 = extract<31:0>(v6540)
  t747 = extract<31:0>(v6555)
  t748 = (v6708 - v6570)
  t749 = extract<31:0>(v6525)
  t750 = (v6647 - v6691)
  t751 = (v6912 - v6450)
  t752 = (v6933 - v6450)
  t753 = (v6647 - v6931)
  t754 = (v6955 - v6647)
  t755 = extract<31:0>(v6886)
  t756 = (v7007 - v7015)
  t757 = extract<7:0>(v7015)
  t758 = (0x2 * extract<7:0>(v7015))
  t759 = (0x3 * extract<7:0>(v7015))
  t760 = (0x4 * extract<7:0>(v7015))
  t761 = (0x5 * extract<7:0>(v7015))
  t762 = (0x6 * extract<7:0>(v7015))
  t763 = (0x7 * extract<7:0>(v7015))
  t764 = (0x8 * extract<7:0>(v7015))
  t765 = (0x9 * extract<7:0>(v7015))
  t766 = (0xa * extract<7:0>(v7015))
  t767 = (0xb * extract<7:0>(v7015))
  t768 = (0xc * extract<7:0>(v7015))
  t769 = (0xd * extract<7:0>(v7015))
  t770 = (0xe * extract<7:0>(v7015))
  t771 = (0xf * extract<7:0>(v7015))
  t772 = (0x10 * extract<7:0>(v7015))
  t773 = (0x11 * extract<7:0>(v7015))
  t774 = (0x12 * extract<7:0>(v7015))
  t775 = (0x13 * extract<7:0>(v7015))
  t776 = (0x14 * extract<7:0>(v7015))
  t777 = (0x15 * extract<7:0>(v7015))
  t778 = (0x16 * extract<7:0>(v7015))
  t779 = (0x17 * extract<7:0>(v7015))
  t780 = (0x18 * extract<7:0>(v7015))
  t781 = (0x19 * extract<7:0>(v7015))
  t782 = (0x1a * extract<7:0>(v7015))
  t783 = (0x1b * extract<7:0>(v7015))
  t784 = (0x1c * extract<7:0>(v7015))
  t785 = (0x1d * extract<7:0>(v7015))
  t786 = (0x1e * extract<7:0>(v7015))
  t787 = (0x1f * extract<7:0>(v7015))
  t788 = (0x20 * extract<7:0>(v7015))
  t789 = (0x21 * extract<7:0>(v7015))
  t790 = (0x22 * extract<7:0>(v7015))
  t791 = (0x23 * extract<7:0>(v7015))
  t792 = (0x24 * extract<7:0>(v7015))
  t793 = (0x25 * extract<7:0>(v7015))
  t794 = (0x26 * extract<7:0>(v7015))
  t795 = (0x27 * extract<7:0>(v7015))
  t796 = (0x28 * extract<7:0>(v7015))
  t797 = (0x29 * extract<7:0>(v7015))
  t798 = (0x2a * extract<7:0>(v7015))
  t799 = (0x2b * extract<7:0>(v7015))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140084f3b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142285514: mov rbp, rsp
    rbp = v2770;

    // 0x14228551e: mov r13, r12
    r13 = v2673;

    // 0x142285521: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142285529: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142285535: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14228553d: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1422855a1: mov rsi, rdx
    rsi = v2909;

    // 0x1422855bb: add r11, rdi
    r11 = v2941;

    // 0x1422855e6: add rdi, rsi
    rdi = v2999;

    // 0x142285618: mov rsi, r10
    rsi = v2809;

    // 0x14228561b: xor rsi, rdx
    rsi = t1;

    // 0x14228561e: imul rsi, rdx
    rsi = t2;

    // 0x142285622: mov rcx, rsi
    rcx = v3075;

    // 0x142285625: shr rcx, 0x3c
    rcx = t3;

    // 0x142285629: mov rax, rsi
    rax = v3075;

    // 0x14228562c: shr rax, 0x20
    rax = t4;

    // 0x142285630: shr rax, cl
    rax = t5;

    // 0x14228563d: mov r8, r10
    r8 = v2809;

    // 0x142285640: xor r8, rdi
    r8 = t6;

    // 0x142285643: imul r8, rdi
    r8 = t7;

    // 0x142285647: mov rcx, r8
    rcx = v3115;

    // 0x14228564a: shr rcx, 0x3c
    rcx = t8;

    // 0x14228564e: mov r9, r8
    r9 = v3115;

    // 0x142285651: shr r9, 0x20
    r9 = t9;

    // 0x142285655: shr r9, cl
    r9 = t10;

    // 0x142285658: xor rax, rsi
    rax = t11;

    // 0x14228565b: imul rax, rdx
    rax = t12;

    // 0x14228565f: xor r9, r8
    r9 = t13;

    // 0x142285662: imul r9, rdi
    r9 = t14;

    // 0x142285666: xor r9, rax
    r9 = t15;

    // 0x142285673: add rdx, r9
    rdx = t16;

    // 0x142285680: mov rdi, r10
    rdi = v2809;

    // 0x142285683: xor rdi, rsi
    rdi = t17;

    // 0x142285686: imul rdi, rsi
    rdi = t18;

    // 0x14228568a: mov rcx, rdi
    rcx = v3194;

    // 0x14228568d: shr rcx, 0x3c
    rcx = t19;

    // 0x142285691: mov r8, rdi
    r8 = v3194;

    // 0x142285694: shr r8, 0x20
    r8 = t20;

    // 0x142285698: shr r8, cl
    r8 = t21;

    // 0x14228569b: xor r8, rdi
    r8 = t22;

    // 0x14228569e: imul r8, rsi
    r8 = t23;

    // 0x1422856a2: xor r8, rax
    r8 = t24;

    // 0x1422856af: xor rdi, r8
    rdi = t25;

    // 0x1422856bc: mov r8, r10
    r8 = v2809;

    // 0x1422856c6: xor r8, rsi
    r8 = t26;

    // 0x1422856c9: imul r8, rsi
    r8 = t27;

    // 0x1422856cd: mov rcx, r8
    rcx = v3272;

    // 0x1422856d0: shr rcx, 0x3c
    rcx = t28;

    // 0x1422856d4: mov r9, r8
    r9 = v3272;

    // 0x1422856d7: shr r9, 0x20
    r9 = t29;

    // 0x1422856db: shr r9, cl
    r9 = t30;

    // 0x1422856de: xor r9, r8
    r9 = t31;

    // 0x1422856e1: imul r9, rsi
    r9 = t32;

    // 0x1422856e5: xor r9, rax
    r9 = t33;

    // 0x1422856f2: xor rcx, r9
    rcx = t34;

    // 0x1422856f7: or rcx, rdi
    rcx = t35;

    // 0x1422856fa: sete sil
    rsi = t36;

    // 0x142285708: mov r8, r10
    r8 = v2809;

    // 0x14228570b: xor r8, rdi
    r8 = t37;

    // 0x14228570e: imul r8, rdi
    r8 = t38;

    // 0x142285712: mov rcx, r8
    rcx = v3355;

    // 0x142285715: shr rcx, 0x3c
    rcx = t39;

    // 0x142285719: mov r9, r8
    r9 = v3355;

    // 0x14228571c: shr r9, 0x20
    r9 = t40;

    // 0x142285720: shr r9, cl
    r9 = t41;

    // 0x142285723: xor r9, r8
    r9 = t42;

    // 0x142285726: imul r9, rdi
    r9 = t43;

    // 0x14228572a: xor r9, rax
    r9 = t44;

    // 0x14228573c: sete bl
    rbx = t45;

    // 0x14228573f: and ebx, esi
    rbx = t46;

    // 0x142285741: imul rbx, rdx
    rbx = t47;

    // 0x142285754: mov r15, qword ptr [r13 + 0x50]
    r15 = v2054;

    // 0x142285765: mov rdi, r15
    rdi = v3450;

    // 0x142285768: xor rdi, rax
    rdi = t48;

    // 0x14228576b: imul rdi, rax
    rdi = t49;

    // 0x14228576f: mov rcx, rdi
    rcx = v3465;

    // 0x142285772: shr rcx, 0x3c
    rcx = t50;

    // 0x142285776: mov rsi, rdi
    rsi = v3465;

    // 0x142285779: shr rsi, 0x20
    rsi = t51;

    // 0x14228577d: shr rsi, cl
    rsi = t52;

    // 0x142285780: xor rsi, rdi
    rsi = t53;

    // 0x14228578d: mov r10, r15
    r10 = v3450;

    // 0x142285790: xor r10, r8
    r10 = t54;

    // 0x142285793: imul r10, r8
    r10 = t55;

    // 0x142285797: mov rcx, r10
    rcx = v3512;

    // 0x14228579a: shr rcx, 0x3c
    rcx = t56;

    // 0x14228579e: mov rdi, r10
    rdi = v3512;

    // 0x1422857a1: shr rdi, 0x20
    rdi = t57;

    // 0x1422857a5: shr rdi, cl
    rdi = t58;

    // 0x1422857a8: imul rsi, rax
    rsi = t59;

    // 0x1422857ac: xor rdi, r10
    rdi = t60;

    // 0x1422857af: imul rdi, r8
    rdi = t61;

    // 0x1422857b3: xor rdi, rsi
    rdi = t62;

    // 0x1422857c0: mov r8, r15
    r8 = v3450;

    // 0x1422857c3: xor r8, rax
    r8 = t63;

    // 0x1422857c6: imul r8, rax
    r8 = t64;

    // 0x1422857ca: mov rcx, r8
    rcx = v3574;

    // 0x1422857cd: shr rcx, 0x3c
    rcx = t65;

    // 0x1422857d1: mov r10, r8
    r10 = v3574;

    // 0x1422857d4: shr r10, 0x20
    r10 = t66;

    // 0x1422857d8: shr r10, cl
    r10 = t67;

    // 0x1422857e5: xor rcx, rdi
    rcx = t68;

    // 0x1422857e8: xor r10, r8
    r10 = t69;

    // 0x1422857eb: imul r10, rax
    r10 = t70;

    // 0x1422857ef: xor r10, rsi
    r10 = t71;

    // 0x1422857fc: xor rax, r10
    rax = t72;

    // 0x1422857ff: or rax, rcx
    rax = t73;

    // 0x14228580c: mov r8, r15
    r8 = v3450;

    // 0x14228580f: xor r8, rdi
    r8 = t74;

    // 0x142285812: imul r8, rdi
    r8 = t75;

    // 0x142285816: mov rcx, r8
    rcx = v3657;

    // 0x142285819: shr rcx, 0x3c
    rcx = t76;

    // 0x14228581d: mov r10, r8
    r10 = v3657;

    // 0x142285820: shr r10, 0x20
    r10 = t77;

    // 0x142285824: shr r10, cl
    r10 = t78;

    // 0x142285827: xor r10, r8
    r10 = t79;

    // 0x14228582a: imul r10, rdi
    r10 = t80;

    // 0x14228582e: xor r10, rsi
    r10 = t81;

    // 0x14228583b: xor rcx, r10
    rcx = t82;

    // 0x142285859: sub rdi, rbx
    rdi = t83;

    // 0x14228585c: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x142285864: add r8, rbx
    r8 = t84;

    // 0x14228586b: neg rbx
    rbx = t85;

    // 0x142285875: add rdi, 0x2c15c
    rdi = t86;

    // 0x14228587c: imul rdi, r9
    rdi = v3807;

    // 0x142285880: or rcx, rax
    rcx = t87;

    // 0x142285889: sete r14b
    r14 = t88;

    // 0x14228588d: and r14d, edx
    r14 = t89;

    // 0x14228589e: mov r8, r15
    r8 = v3450;

    // 0x1422858a1: xor r8, rdx
    r8 = t90;

    // 0x1422858a4: imul r8, rdx
    r8 = t91;

    // 0x1422858a8: mov rcx, r8
    rcx = v3860;

    // 0x1422858ab: shr rcx, 0x3c
    rcx = t92;

    // 0x1422858af: mov rax, r8
    rax = v3860;

    // 0x1422858b2: shr rax, 0x20
    rax = t93;

    // 0x1422858b6: shr rax, cl
    rax = t94;

    // 0x1422858b9: xor rax, r8
    rax = t95;

    // 0x1422858bc: imul rax, rdx
    rax = t96;

    // 0x1422858c0: xor rax, rsi
    rax = t97;

    // 0x1422858c3: mov r10, qword ptr [r13 + 0x88]
    r10 = v2058;

    // 0x1422858d4: mov r8, r10
    r8 = v3907;

    // 0x1422858d7: xor r8, rsi
    r8 = t98;

    // 0x1422858da: imul r8, rsi
    r8 = t99;

    // 0x1422858de: mov rcx, r8
    rcx = v3920;

    // 0x1422858e1: shr rcx, 0x3c
    rcx = t100;

    // 0x1422858e5: mov rdx, r8
    rdx = v3920;

    // 0x1422858e8: shr rdx, 0x20
    rdx = t101;

    // 0x1422858ec: shr rdx, cl
    rdx = t102;

    // 0x1422858f9: add r9, rax
    r9 = t103;

    // 0x1422858fc: xor rdx, r8
    rdx = t104;

    // 0x1422858ff: imul rdx, rsi
    rdx = t105;

    // 0x14228590d: mov r8, r10
    r8 = v3907;

    // 0x142285910: xor r8, rsi
    r8 = t106;

    // 0x142285913: imul r8, rsi
    r8 = t107;

    // 0x142285917: mov rcx, r8
    rcx = v3981;

    // 0x14228591a: shr rcx, 0x3c
    rcx = t108;

    // 0x14228591e: mov rax, r8
    rax = v3981;

    // 0x142285921: shr rax, 0x20
    rax = t109;

    // 0x142285925: shr rax, cl
    rax = t110;

    // 0x142285928: xor rax, r8
    rax = t111;

    // 0x14228592b: imul rax, rsi
    rax = t112;

    // 0x14228592f: xor rax, rdx
    rax = t113;

    // 0x14228593c: mov r8, r10
    r8 = v3907;

    // 0x14228593f: xor r8, rsi
    r8 = t114;

    // 0x142285942: imul r8, rsi
    r8 = t115;

    // 0x142285946: mov rcx, r8
    rcx = v4039;

    // 0x142285949: shr rcx, 0x3c
    rcx = t116;

    // 0x14228594d: mov r11, r8
    r11 = v4039;

    // 0x142285950: shr r11, 0x20
    r11 = t117;

    // 0x142285954: shr r11, cl
    r11 = t118;

    // 0x142285961: xor rcx, rax
    rcx = t119;

    // 0x142285964: xor r11, r8
    r11 = t120;

    // 0x142285967: imul r11, rsi
    r11 = t121;

    // 0x14228596b: xor r11, rdx
    r11 = t122;

    // 0x142285978: xor rax, r11
    rax = t123;

    // 0x14228597b: or rax, rcx
    rax = t124;

    // 0x142285988: mov r8, r10
    r8 = v3907;

    // 0x14228598b: xor r8, rsi
    r8 = t125;

    // 0x14228598e: imul r8, rsi
    r8 = t126;

    // 0x142285992: mov rcx, r8
    rcx = v4122;

    // 0x142285995: shr rcx, 0x3c
    rcx = t127;

    // 0x142285999: mov r11, r8
    r11 = v4122;

    // 0x14228599c: shr r11, 0x20
    r11 = t128;

    // 0x1422859a0: shr r11, cl
    r11 = t129;

    // 0x1422859a3: xor r11, r8
    r11 = t130;

    // 0x1422859a6: imul r11, rsi
    r11 = t131;

    // 0x1422859aa: xor r11, rdx
    r11 = t132;

    // 0x1422859b7: xor rcx, r11
    rcx = t133;

    // 0x1422859ba: sub rbx, rdi
    rbx = t134;

    // 0x1422859bd: add r9, rbx
    r9 = t135;

    // 0x1422859c0: imul r9, r14
    r9 = t136;

    // 0x1422859cb: mov r14, qword ptr [rbp - 0x48]
    r14 = v2869;

    // 0x1422859d2: sub rbx, r9
    rbx = t137;

    // 0x1422859df: add r8, rbx
    r8 = t138;

    // 0x1422859ea: imul r8, rsi
    r8 = v4230;

    // 0x1422859f0: or rcx, rax
    rcx = t139;

    // 0x1422859f3: sete sil
    rsi = t140;

    // 0x1422859f7: and r14d, esi
    r14 = t141;

    // 0x142285a08: mov rsi, r10
    rsi = v3907;

    // 0x142285a0b: xor rsi, rax
    rsi = t142;

    // 0x142285a0e: imul rsi, rax
    rsi = t143;

    // 0x142285a12: mov rcx, rsi
    rcx = v4301;

    // 0x142285a15: shr rcx, 0x3c
    rcx = t144;

    // 0x142285a19: mov r9, rsi
    r9 = v4301;

    // 0x142285a1c: shr r9, 0x20
    r9 = t145;

    // 0x142285a20: shr r9, cl
    r9 = t146;

    // 0x142285a23: xor r9, rsi
    r9 = t147;

    // 0x142285a26: imul r9, rax
    r9 = t148;

    // 0x142285a2a: xor r9, rdx
    r9 = t149;

    // 0x142285a34: lea rax, [rbx + r9]
    rax = t150;

    // 0x142285a38: sub rax, r8
    rax = t151;

    // 0x142285a45: add rdx, rax
    rdx = t152;

    // 0x142285a48: imul rdx, r14
    rdx = t153;

    // 0x142285a4c: lea rcx, [r8 + rdx]
    rcx = t154;

    // 0x142285a54: mov rax, rbx
    rax = v4220;

    // 0x142285a57: sub rax, rcx
    rax = t155;

    // 0x142285a64: add rsi, rax
    rsi = t156;

    // 0x142285a75: mov r12, r15
    r12 = v3450;

    // 0x142285a78: xor r12, r11
    r12 = t157;

    // 0x142285a7b: imul r12, r11
    r12 = t158;

    // 0x142285a7f: mov rcx, r12
    rcx = v4438;

    // 0x142285a82: shr rcx, 0x3c
    rcx = t159;

    // 0x142285a86: mov rax, r12
    rax = v4438;

    // 0x142285a89: shr rax, 0x20
    rax = t160;

    // 0x142285a8d: shr rax, cl
    rax = t161;

    // 0x142285a9a: mov r14, r15
    r14 = v3450;

    // 0x142285a9d: xor r14, r13
    r14 = t162;

    // 0x142285aa0: imul r14, r13
    r14 = t163;

    // 0x142285aa4: mov rcx, r14
    rcx = v4478;

    // 0x142285aa7: shr rcx, 0x3c
    rcx = t164;

    // 0x142285aab: mov r9, r14
    r9 = v4478;

    // 0x142285aae: shr r9, 0x20
    r9 = t165;

    // 0x142285ab2: shr r9, cl
    r9 = t166;

    // 0x142285ab5: xor rax, r12
    rax = t167;

    // 0x142285ab8: imul rax, r11
    rax = t168;

    // 0x142285abc: xor r9, r14
    r9 = t169;

    // 0x142285abf: imul r9, r13
    r9 = t170;

    // 0x142285ac3: xor r9, rax
    r9 = t171;

    // 0x142285ad0: xor r11, r9
    r11 = t172;

    // 0x142285add: mov r14, r15
    r14 = v3450;

    // 0x142285ae0: xor r14, r9
    r14 = t173;

    // 0x142285ae3: imul r14, r9
    r14 = t174;

    // 0x142285ae7: mov rcx, r14
    rcx = v4556;

    // 0x142285aea: shr rcx, 0x3c
    rcx = t175;

    // 0x142285aee: mov r13, r14
    r13 = v4556;

    // 0x142285af1: shr r13, 0x20
    r13 = t176;

    // 0x142285af5: shr r13, cl
    r13 = t177;

    // 0x142285af8: xor r13, r14
    r13 = t178;

    // 0x142285afb: imul r13, r9
    r13 = t179;

    // 0x142285aff: xor r13, rax
    r13 = t180;

    // 0x142285b0c: xor r12, r13
    r12 = t181;

    // 0x142285b19: mov r14, r15
    r14 = v3450;

    // 0x142285b1c: xor r14, r9
    r14 = t182;

    // 0x142285b1f: imul r14, r9
    r14 = t183;

    // 0x142285b23: mov rcx, r14
    rcx = v4623;

    // 0x142285b26: shr rcx, 0x3c
    rcx = t184;

    // 0x142285b2a: mov r13, r14
    r13 = v4623;

    // 0x142285b2d: shr r13, 0x20
    r13 = t185;

    // 0x142285b31: shr r13, cl
    r13 = t186;

    // 0x142285b34: or r12, r11
    r12 = t187;

    // 0x142285b37: xor r13, r14
    r13 = t188;

    // 0x142285b3a: imul r13, r9
    r13 = t189;

    // 0x142285b3e: xor r13, rax
    r13 = t190;

    // 0x142285b4b: xor rcx, r13
    rcx = t191;

    // 0x142285b4e: mov r14, qword ptr [rbp - 0x60]
    r14 = v2839;

    // 0x142285b55: mov r13, qword ptr [rbp - 0x80]
    r13 = v2811;

    // 0x142285b6e: or rcx, r12
    rcx = t192;

    // 0x142285b71: sete r9b
    r9 = t193;

    // 0x142285b7f: xor r15, r11
    r15 = t194;

    // 0x142285b82: imul r15, r11
    r15 = t195;

    // 0x142285b86: mov rcx, r15
    rcx = v4741;

    // 0x142285b89: shr rcx, 0x3c
    rcx = t196;

    // 0x142285b8d: mov r12, r15
    r12 = v4741;

    // 0x142285b90: shr r12, 0x20
    r12 = t197;

    // 0x142285b94: shr r12, cl
    r12 = t198;

    // 0x142285b9e: xor r12, r15
    r12 = t199;

    // 0x142285ba1: imul r12, r11
    r12 = t200;

    // 0x142285ba5: xor r12, rax
    r12 = t201;

    // 0x142285baf: add rbx, r12
    rbx = t202;

    // 0x142285bb2: sub rbx, r8
    rbx = t203;

    // 0x142285bb5: sub rbx, rdx
    rbx = t204;

    // 0x142285bb8: sub rbx, rsi
    rbx = v4833;

    // 0x142285bc5: add rax, rbx
    rax = t205;

    // 0x142285bc8: add rdi, qword ptr [rbp - 0x70]
    rdi = t206;

    // 0x142285bcc: add rdi, qword ptr [rbp - 8]
    rdi = t207;

    // 0x142285bd0: add rdi, qword ptr [rbp - 0x10]
    rdi = t208;

    // 0x142285bd4: add rdi, rsi
    rdi = v4875;

    // 0x142285be1: add rcx, rdi
    rcx = t209;

    // 0x142285be8: add rcx, rax
    rcx = v4893;

    // 0x142285bf4: mov eax, r10d
    rax = t210;

    // 0x142285bf7: and eax, edx
    rax = t211;

    // 0x142285bf9: add eax, eax
    rax = t212;

    // 0x142285bfb: lea ebx, [r10 + rdx]
    rbx = t213;

    // 0x142285c04: and ebx, esi
    rbx = t214;

    // 0x142285c06: neg eax
    rax = t215;

    // 0x142285c08: add eax, r10d
    rax = t216;

    // 0x142285c0b: add eax, 0x3e22290a
    rax = t217;

    // 0x142285c10: and eax, esi
    rax = t218;

    // 0x142285c12: mov r8, r10
    r8 = v3907;

    // 0x142285c15: shr r8, 0x1f
    r8 = t219;

    // 0x142285c19: mov rdi, r10
    rdi = v3907;

    // 0x142285c1c: shr rdi, 0x1e
    rdi = t220;

    // 0x142285c20: and edi, 0x30666a34
    rdi = t221;

    // 0x142285c2a: setb cl
    rcx = t222;

    // 0x142285c31: seta dl
    rdx = t223;

    // 0x142285c34: add r8d, ecx
    r8 = t224;

    // 0x142285c3d: lea r9d, [r8 + r11]
    r9 = t225;

    // 0x142285c41: mov ebx, r9d
    rbx = t225;

    // 0x142285c44: and ebx, esi
    rbx = t226;

    // 0x142285c46: sub r9d, edi
    r9 = t227;

    // 0x142285c49: sub r9d, edx
    r9 = t228;

    // 0x142285c4c: and esi, r9d
    rsi = t229;

    // 0x142285c4f: shl r9, 0x1f
    r9 = t230;

    // 0x142285c53: or rax, r9
    rax = t231;

    // 0x142285c56: mov r9, r10
    r9 = v3907;

    // 0x142285c59: shr r9, 0x3e
    r9 = t232;

    // 0x142285c60: setb r11b
    r11 = t233;

    // 0x142285c6b: sete r8b
    r8 = t234;

    // 0x142285c6f: and cl, r8b
    rcx = t235;

    // 0x142285c72: or cl, r11b
    rcx = t236;

    // 0x142285c75: or edi, edx
    rdi = t237;

    // 0x142285c77: neg edi
    rdi = t238;

    // 0x142285c7f: sete dil
    rdi = t239;

    // 0x142285c83: and dl, dil
    rdx = t240;

    // 0x142285c88: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x142285c8c: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x142285c97: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x142285ca2: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v2051;

    // 0x142285cb0: mov rdi, qword ptr [rsi + 0xf0]
    rdi = v2406;

    // 0x142285cbb: mov rdi, qword ptr [rsi + 0xf8]
    rdi = v2053;

    // 0x142285cc9: mov rdi, qword ptr [rsi + 0x100]
    rdi = v2055;

    // 0x142285ce1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2949;

    // 0x142285ced: seta bl
    rbx = t241;

    // 0x142285cf0: or bl, dl
    rbx = t242;

    // 0x142285cf2: add cl, r9b
    rcx = t243;

    // 0x142285cfa: sbb cl, bl
    rcx = t244;

    // 0x142285d06: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3007;

    // 0x142285d0a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3045;

    // 0x142285d1c: and rdi, rax
    rdi = t245;

    // 0x142285d1f: movzx eax, cl
    rax = t246;

    // 0x142285d22: shl rax, 0x3e
    rax = t247;

    // 0x142285d26: or rdi, rax
    rdi = t248;

    // 0x142285d33: mov rax, r13
    rax = v4690;

    // 0x142285d4a: mov r12, qword ptr [rbp - 0x50]
    r12 = v3733;

    // 0x142285d4e: imul r14, r12
    r14 = v5393;

    // 0x142285d52: mov r8, qword ptr [rbp - 0x58]
    r8 = v3756;

    // 0x142285d69: add rcx, qword ptr [rbp - 0xc0]
    rcx = t249;

    // 0x142285d70: mov rsi, rcx
    rsi = v5435;

    // 0x142285d73: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3788;

    // 0x142285d7a: sub rcx, qword ptr [rbp - 0x78]
    rcx = t250;

    // 0x142285d88: add rdx, rcx
    rdx = t251;

    // 0x142285d8b: imul rdx, r12
    rdx = v5457;

    // 0x142285d9d: imul r9, r12
    r9 = v5480;

    // 0x142285dab: imul r12, rcx
    r12 = v5486;

    // 0x142285dbc: imul rcx, qword ptr [rbp - 0x20]
    rcx = t252;

    // 0x142285dc5: sub r12, rcx
    r12 = t253;

    // 0x142285dd2: add rcx, r12
    rcx = t254;

    // 0x142285dd5: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5527;

    // 0x142285df0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4272;

    // 0x142285df4: imul rsi, rbx
    rsi = t255;

    // 0x142285dfc: sub r8, rsi
    r8 = t256;

    // 0x142285e0d: add r11, r8
    r11 = t257;

    // 0x142285e10: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4699;

    // 0x142285e1b: sub r12, rcx
    r12 = t258;

    // 0x142285e28: add r13, r12
    r13 = t259;

    // 0x142285e2b: imul r13, rbx
    r13 = t260;

    // 0x142285e2f: sub r12, r13
    r12 = t261;

    // 0x142285e40: add r15, r12
    r15 = t262;

    // 0x142285e54: or rcx, rbx
    rcx = v5568;

    // 0x142285e61: mov rax, qword ptr [rbp - 0x88]
    rax = v5203;

    // 0x142285e68: imul r12, rax
    r12 = t263;

    // 0x142285e6c: sub rax, rdi
    rax = t264;

    // 0x142285e6f: imul rax, rcx
    rax = t265;

    // 0x142285e73: sub r12, rdi
    r12 = t266;

    // 0x142285e76: sub r12, rax
    r12 = t267;

    // 0x142285e79: mov r10, qword ptr [rbp - 0x60]
    r10 = v4770;

    // 0x142285e81: add r12, rax
    r12 = v5716;

    // 0x142285e84: add r12, rdi
    r12 = t268;

    // 0x142285e87: mov rax, qword ptr [rbp - 8]
    rax = v4905;

    // 0x142285e8b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x142285e96: mov r12, rsi
    r12 = v5760;

    // 0x142285ea6: mov rbx, rax
    rbx = v5788;

    // 0x142285ea9: mov r8, qword ptr [rbp - 0x98]
    r8 = v5255;

    // 0x142285eb0: imul rbx, r8
    rbx = t269;

    // 0x142285eb4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5268;

    // 0x142285ebb: add rdx, rdi
    rdx = t270;

    // 0x142285ebe: add rdx, rbx
    rdx = t271;

    // 0x142285ec1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5216;

    // 0x142285ec8: sub rsi, rdx
    rsi = t272;

    // 0x142285ed5: add rdx, rsi
    rdx = t273;

    // 0x142285ed8: add rax, rdi
    rax = t274;

    // 0x142285edb: add rax, rbx
    rax = t275;

    // 0x142285ede: or rcx, r10
    rcx = v5693;

    // 0x142285ee1: imul rdx, rcx
    rdx = t276;

    // 0x142285ee5: add rax, rdx
    rax = t277;

    // 0x142285eed: mov rax, qword ptr [rbp - 0xa8]
    rax = v5229;

    // 0x142285ef4: sub rax, r8
    rax = t278;

    // 0x142285ef7: imul rax, rcx
    rax = t279;

    // 0x142285efb: add rax, r8
    rax = t280;

    // 0x142285f10: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5242;

    // 0x142285f1c: add rax, rsi
    rax = v5923;

    // 0x142285f27: mov rax, qword ptr [rbp - 0xd0]
    rax = v2809;

    // 0x142285f2e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5285;

    // 0x142285f32: sub rax, rsi
    rax = v5952;

    // 0x142285f35: imul rax, rcx
    rax = t281;

    // 0x142285f39: add rax, rsi
    rax = v5964;

    // 0x142285f44: mov rax, qword ptr [rbp - 0x58]
    rax = v5585;

    // 0x142285f48: add rax, qword ptr [rbp - 0xb8]
    rax = t282;

    // 0x142285f4f: sub rax, r11
    rax = v5989;

    // 0x142285f52: mov rcx, rax
    rcx = v5997;

    // 0x142285f5f: add rax, rcx
    rax = t283;

    // 0x142285f66: add r14, qword ptr [rbp - 0x40]
    r14 = t284;

    // 0x142285f6a: add r14, r11
    r14 = v6025;

    // 0x142285f77: add rcx, r14
    rcx = t285;

    // 0x142285f7e: add rcx, rax
    rcx = v6043;

    // 0x142285f89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2796;

    // 0x142285f8d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3769;

    // 0x142285f91: add rsi, rcx
    rsi = t286;

    // 0x142285f9e: add rax, rsi
    rax = t287;

    // 0x142285fa1: add rax, qword ptr [rbp - 0x28]
    rax = t288;

    // 0x142285fad: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5642;

    // 0x142285fb1: sub rsi, r15
    rsi = v6115;

    // 0x142285fbe: add rax, rsi
    rax = t289;

    // 0x142285fc8: add r9, qword ptr [rbp - 0x20]
    r9 = t290;

    // 0x142285fcc: add r9, qword ptr [rbp - 0x18]
    r9 = t291;

    // 0x142285fd0: add r9, r13
    r9 = t292;

    // 0x142285fd3: add r9, r15
    r9 = v6163;

    // 0x142285fd6: add r9, rax
    r9 = v6171;

    // 0x142285fe3: add rax, r9
    rax = t293;

    // 0x142285fe6: add rax, qword ptr [rbp - 8]
    rax = t294;

    // 0x142285ff1: pop rbp
    rbp = v2057;

    // 0x1403d149b: mov rsp, r12
    rsp = v5784;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5750;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5869;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5902;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5933;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v5968;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401fed8f: mov r12, r9
    r12 = v6261;

    // 0x1401fed92: mov rbx, rcx
    rbx = v6231;

    // 0x1401fed9f: mov r9, rcx
    r9 = v6231;

    // 0x1401feda2: imul r9, rax
    r9 = t295;

    // 0x1401feda6: mov r10, r9
    r10 = v6421;

    // 0x1401feda9: shr r10, 0x20
    r10 = t296;

    // 0x1401fedad: mov rcx, r9
    rcx = v6421;

    // 0x1401fedb0: shr rcx, 0x3c
    rcx = t297;

    // 0x1401fedb4: shr r10, cl
    r10 = t298;

    // 0x1401fedb7: mov r13, r8
    r13 = v6237;

    // 0x1401fedba: mov rbp, rdx
    rbp = v6287;

    // 0x1401fedbd: xor r10, r9
    r10 = t299;

    // 0x1401fedc0: imul r10, rax
    r10 = t300;

    // 0x1401fedc4: xor r10, rbx
    r10 = t301;

    // 0x1401fedc7: mov rax, r8
    rax = v6237;

    // 0x1401fedca: sub rax, rdx
    rax = t302;

    // 0x1401fedd7: imul rcx, r10
    rcx = t303;

    // 0x1401fede5: xor rdx, rcx
    rdx = t304;

    // 0x1401fee00: imul rax, r10
    rax = t305;

    // 0x1401fee0e: xor rdi, rax
    rdi = t306;

    // 0x1401fee1b: imul rax, r10
    rax = t307;

    // 0x1401fee29: xor r11, rax
    r11 = t308;

    // 0x1401fee36: imul rax, r10
    rax = t309;

    // 0x1401fee44: xor r15, rax
    r15 = t310;

    // 0x1401fee51: imul rax, r10
    rax = t311;

    // 0x1401fee5f: xor rcx, rax
    rcx = t312;

    // 0x1401fee76: imul rax, r10
    rax = t313;

    // 0x1401fee81: sub rcx, rax
    rcx = t314;

    // 0x1401fee90: sub rcx, rax
    rcx = t315;

    // 0x1401fee98: mov r14, rbp
    r14 = v6452;

    // 0x1401fee9b: mov rax, r13
    rax = v6450;

    // 0x1401feea3: mov rsi, r13
    rsi = v6450;

    // 0x1401feea6: sub rsi, r14
    rsi = t316;

    // 0x1401feeb2: mov ecx, r11d
    rcx = t317;

    // 0x1401feeb5: sar rsi, cl
    rsi = t318;

    // 0x1401feeb8: lea rdx, [r14 + rsi*4]
    rdx = t319;

    // 0x1401feebc: lea r8, [r13 - 4]
    r8 = t320;

    // 0x1401feec0: mov r9, r8
    r9 = v6693;

    // 0x1401feec3: sub r9, r14
    r9 = t321;

    // 0x1401feec6: mov ecx, r15d
    rcx = t322;

    // 0x1401feec9: sar r9, cl
    r9 = t323;

    // 0x1401feed7: add r9, rdi
    r9 = t324;

    // 0x1401feeda: mov ecx, r11d
    rcx = t325;

    // 0x1401feedd: shr r9, cl
    r9 = t326;

    // 0x1401feee0: mov r10, r9
    r10 = v6735;

    // 0x1401feee3: mov ecx, edi
    rcx = t327;

    // 0x1401feee5: shl r10, cl
    r10 = t328;

    // 0x1401feeff: mov rbp, rdi
    rbp = v6525;

    // 0x1401fef22: mov rcx, r9
    rcx = v6735;

    // 0x1401fef25: neg rcx
    rcx = t329;

    // 0x1401fef28: lea rdi, [r9*4]
    rdi = t330;

    // 0x1401fef30: neg rdi
    rdi = t331;

    // 0x1401fef65: mov r11, r10
    r11 = v6747;

    // 0x1401fef68: neg r11
    r11 = t332;

    // 0x1401fef6b: shl r10, 2
    r10 = t333;

    // 0x1401fef6f: neg r10
    r10 = t334;

    // 0x1401fefab: mov r10d, dword ptr [rdx]
    r10 = 0x0;

    // 0x1401fefc1: mov rdi, rbp
    rdi = v6767;

    // 0x1401fefc4: mov r11d, dword ptr [r8 + rcx*4]
    r11 = 0x0;

    // 0x1401ff012: mov r8, rdx
    r8 = v6691;

    // 0x1401ff027: lea rcx, [r14 + rsi*4]
    rcx = t319;

    // 0x1401ff02b: add rcx, 4
    rcx = t335;

    // 0x1401ff02f: mov rbp, rcx
    rbp = v6912;

    // 0x1401ff043: mov rdx, r8
    rdx = v6899;

    // 0x1401ff046: mov rcx, rbp
    rcx = v6920;

    // 0x1401ff0b2: mov rsi, r8
    rsi = v6899;

    // 0x1401ff0b5: mov r9, rdx
    r9 = v6931;

    // 0x1401ff14b: mov rdx, r12
    rdx = v6413;

    // 0x1401ff14e: mov ecx, edi
    rcx = t336;

    // 0x1401ff150: shr rdx, cl
    rdx = t337;

    // 0x1401ff153: mov ecx, r15d
    rcx = t338;

    // 0x1401ff156: shr r12, cl
    r12 = t339;

    // 0x1401ff159: add r12, rdx
    r12 = t340;

    // 0x1401ff15c: mov rcx, rsi
    rcx = v6953;

    // 0x1401ff15f: sub rcx, r14
    rcx = t341;

    // 0x1401ff162: sub rax, rbp
    rax = t342;

    // 0x1401ff182: mov rcx, rbx
    rcx = v6415;

    // 0x1401ff185: mov rdx, rbp
    rdx = v6920;

    // 0x1401ff188: mov r8, r13
    r8 = v6450;

    // 0x1401ff18b: mov r9, r12
    r9 = v6997;

    // 0x1401ff18e: call qword ptr [rsp + 0x48]
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140456a07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140084f4c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140084f5d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142285513: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142285531: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x14228555e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9d0976821522b834;

    // 0x142285564: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2839;

    // 0x142285574: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7ca18aeb628d2a8;

    // 0x14228557b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2869;

    // 0x142285589: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7ca18aeb628d2a7;

    // 0x1422855be: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x1422855e9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3007;

    // 0x14228560a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3045;

    // 0x1422856bf: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t427;
    *(uint8_t*)0x7fff001fed66 = t428;
    *(uint8_t*)0x7fff001fed65 = t429;
    *(uint8_t*)0x7fff001fed64 = t430;
    *(uint8_t*)0x7fff001fed63 = t431;
    *(uint8_t*)0x7fff001fed62 = t432;
    *(uint8_t*)0x7fff001fed61 = t433;
    *(uint64_t*)0x7fff001fed60 = v2809;

    // 0x142285739: cmp r9, rax
    *(bytes<0>*)<sym> = t434;

    // 0x14228573f: and ebx, esi
    *(bytes<0>*)<sym> = t435;

    // 0x142285751: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4bb6d8695afe8814;

    // 0x142285841: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x88;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0x38;
    *(uint8_t*)0x7fff001fedb4 = 0x88;
    *(uint8_t*)0x7fff001fedb3 = 0xa7;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0xb0;
    *(uint64_t*)0x7fff001fedb0 = v2811;

    // 0x14228584b: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3733;

    // 0x142285860: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3756;

    // 0x142285867: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t436;
    *(uint8_t*)0x7fff001fedc6 = t437;
    *(uint8_t*)0x7fff001fedc5 = t438;
    *(uint8_t*)0x7fff001fedc4 = t439;
    *(uint8_t*)0x7fff001fedc3 = t440;
    *(uint8_t*)0x7fff001fedc2 = t441;
    *(uint8_t*)0x7fff001fedc1 = t442;
    *(uint64_t*)0x7fff001fedc0 = v3769;

    // 0x14228586e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v3788;

    // 0x14228588d: and r14d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x142285890: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t451;
    *(uint8_t*)0x7fff001fee16 = t452;
    *(uint8_t*)0x7fff001fee15 = t453;
    *(uint8_t*)0x7fff001fee14 = t454;
    *(uint8_t*)0x7fff001fee13 = t455;
    *(uint8_t*)0x7fff001fee12 = t456;
    *(uint8_t*)0x7fff001fee11 = t457;
    *(uint64_t*)0x7fff001fee10 = v3831;

    // 0x1422859c4: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t458;
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2d = t460;
    *(uint8_t*)0x7fff001fee2c = t461;
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2a = t463;
    *(uint8_t*)0x7fff001fee29 = t464;
    *(uint64_t*)0x7fff001fee28 = v4194;

    // 0x1422859e6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4238;

    // 0x1422859f7: and r14d, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1422859fa: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t466;
    *(uint8_t*)0x7fff001fedee = t467;
    *(uint8_t*)0x7fff001feded = t468;
    *(uint8_t*)0x7fff001fedec = t469;
    *(uint8_t*)0x7fff001fedeb = t470;
    *(uint8_t*)0x7fff001fedea = t471;
    *(uint8_t*)0x7fff001fede9 = t472;
    *(uint64_t*)0x7fff001fede8 = v4272;

    // 0x142285a2d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t473;
    *(uint8_t*)0x7fff001fed76 = t474;
    *(uint8_t*)0x7fff001fed75 = t475;
    *(uint8_t*)0x7fff001fed74 = t476;
    *(uint8_t*)0x7fff001fed73 = t477;
    *(uint8_t*)0x7fff001fed72 = t478;
    *(uint8_t*)0x7fff001fed71 = t479;
    *(uint64_t*)0x7fff001fed70 = v4341;

    // 0x142285a50: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v4383;

    // 0x142285a71: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x142285b60: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4699;

    // 0x142285b9a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4770;

    // 0x142285ba8: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t487;
    *(uint8_t*)0x7fff001fed7e = t488;
    *(uint8_t*)0x7fff001fed7d = t489;
    *(uint8_t*)0x7fff001fed7c = t490;
    *(uint8_t*)0x7fff001fed7b = t491;
    *(uint8_t*)0x7fff001fed7a = t492;
    *(uint8_t*)0x7fff001fed79 = t493;
    *(uint64_t*)0x7fff001fed78 = v4799;

    // 0x142285beb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t494;
    *(uint8_t*)0x7fff001fee2e = t495;
    *(uint8_t*)0x7fff001fee2d = t496;
    *(uint8_t*)0x7fff001fee2c = t497;
    *(uint8_t*)0x7fff001fee2b = t498;
    *(uint8_t*)0x7fff001fee2a = t499;
    *(uint8_t*)0x7fff001fee29 = t500;
    *(uint64_t*)0x7fff001fee28 = v4905;

    // 0x142285bf4: mov eax, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x142285bf7: and eax, edx
    *(bytes<0>*)<sym> = t502;

    // 0x142285bf9: add eax, eax
    *(bytes<0>*)<sym> = t503;

    // 0x142285bfb: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t504;

    // 0x142285c04: and ebx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x142285c06: neg eax
    *(bytes<0>*)<sym> = t506;

    // 0x142285c08: add eax, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x142285c0b: add eax, 0x3e22290a
    *(bytes<0>*)<sym> = t508;

    // 0x142285c10: and eax, esi
    *(bytes<0>*)<sym> = t509;

    // 0x142285c20: and edi, 0x30666a34
    *(bytes<0>*)<sym> = t510;

    // 0x142285c28: cmp ebx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x142285c2f: cmp eax, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x142285c34: add r8d, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x142285c3d: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t514;

    // 0x142285c44: and ebx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x142285c46: sub r9d, edi
    *(bytes<0>*)<sym> = t516;

    // 0x142285c49: sub r9d, edx
    *(bytes<0>*)<sym> = t517;

    // 0x142285c4c: and esi, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x142285c5d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t519;

    // 0x142285c64: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t520;

    // 0x142285c75: or edi, edx
    *(bytes<0>*)<sym> = t521;

    // 0x142285c77: neg edi
    *(bytes<0>*)<sym> = t522;

    // 0x142285c79: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x142285c86: cmp esi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x142285c90: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v5203;

    // 0x142285c9b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v5216;

    // 0x142285ca9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v5229;

    // 0x142285cb7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5242;

    // 0x142285cc2: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t546;
    *(uint8_t*)0x7fff001fed9e = t547;
    *(uint8_t*)0x7fff001fed9d = t548;
    *(uint8_t*)0x7fff001fed9c = t549;
    *(uint8_t*)0x7fff001fed9b = t550;
    *(uint8_t*)0x7fff001fed9a = t551;
    *(uint8_t*)0x7fff001fed99 = t552;
    *(uint64_t*)0x7fff001fed98 = v5255;

    // 0x142285cd0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t553;
    *(uint8_t*)0x7fff001feda6 = t554;
    *(uint8_t*)0x7fff001feda5 = t555;
    *(uint8_t*)0x7fff001feda4 = t556;
    *(uint8_t*)0x7fff001feda3 = t557;
    *(uint8_t*)0x7fff001feda2 = t558;
    *(uint8_t*)0x7fff001feda1 = t559;
    *(uint64_t*)0x7fff001feda0 = v5268;

    // 0x142285ce9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5285;

    // 0x142285d0e: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v5329;

    // 0x142285d1f: movzx eax, cl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x142285d39: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x14;
    *(uint8_t*)0x7fff001fee06 = 0x24;
    *(uint8_t*)0x7fff001fee05 = 0x6d;
    *(uint8_t*)0x7fff001fee04 = 0xab;
    *(uint8_t*)0x7fff001fee03 = 0xd4;
    *(uint8_t*)0x7fff001fee02 = 0xce;
    *(uint8_t*)0x7fff001fee01 = 0x48;
    *(uint64_t*)0x7fff001fee00 = v5373;

    // 0x142285d8f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t562;
    *(uint8_t*)0x7fff001fee0e = t563;
    *(uint8_t*)0x7fff001fee0d = t564;
    *(uint8_t*)0x7fff001fee0c = t565;
    *(uint8_t*)0x7fff001fee0b = t566;
    *(uint8_t*)0x7fff001fee0a = t567;
    *(uint8_t*)0x7fff001fee09 = t568;
    *(uint64_t*)0x7fff001fee08 = v5465;

    // 0x142285dc1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t569;
    *(uint8_t*)0x7fff001fee16 = t570;
    *(uint8_t*)0x7fff001fee15 = t571;
    *(uint8_t*)0x7fff001fee14 = t572;
    *(uint8_t*)0x7fff001fee13 = t573;
    *(uint8_t*)0x7fff001fee12 = t574;
    *(uint8_t*)0x7fff001fee11 = t575;
    *(uint64_t*)0x7fff001fee10 = v5502;

    // 0x142285dda: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v5535;

    // 0x142285df8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t583;
    *(uint8_t*)0x7fff001fedf6 = t584;
    *(uint8_t*)0x7fff001fedf5 = t585;
    *(uint8_t*)0x7fff001fedf4 = t586;
    *(uint8_t*)0x7fff001fedf3 = t587;
    *(uint8_t*)0x7fff001fedf2 = t588;
    *(uint8_t*)0x7fff001fedf1 = t589;
    *(uint64_t*)0x7fff001fedf0 = v5570;

    // 0x142285dff: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t590;
    *(uint8_t*)0x7fff001fedde = t591;
    *(uint8_t*)0x7fff001feddd = t592;
    *(uint8_t*)0x7fff001feddc = t593;
    *(uint8_t*)0x7fff001feddb = t594;
    *(uint8_t*)0x7fff001fedda = t595;
    *(uint8_t*)0x7fff001fedd9 = t596;
    *(uint64_t*)0x7fff001fedd8 = v5585;

    // 0x142285e32: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v5642;

    // 0x142285e8f: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v5758;

    // 0x142285e92: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v5750;

    // 0x142285ee8: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t618;
    *(uint8_t*)0x7fff001fee76 = t619;
    *(uint8_t*)0x7fff001fee75 = t620;
    *(uint8_t*)0x7fff001fee74 = t621;
    *(uint8_t*)0x7fff001fee73 = t622;
    *(uint8_t*)0x7fff001fee72 = t623;
    *(uint8_t*)0x7fff001fee71 = t624;
    *(uint64_t*)0x7fff001fee70 = v5869;

    // 0x142285efe: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t625;
    *(uint8_t*)0x7fff001fef2e = t626;
    *(uint8_t*)0x7fff001fef2d = t627;
    *(uint8_t*)0x7fff001fef2c = t628;
    *(uint8_t*)0x7fff001fef2b = t629;
    *(uint8_t*)0x7fff001fef2a = t630;
    *(uint8_t*)0x7fff001fef29 = t631;
    *(uint64_t*)0x7fff001fef28 = v5902;

    // 0x142285f1f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5933;

    // 0x142285f3c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v5968;

    // 0x142285f81: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v6055;

    // 0x142285fa5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v6096;

    // 0x1403d149e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1403d14a3;

    // 0x1403d14ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1403d14af;

    // 0x1401fed7f: push r15
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v6267;

    // 0x1401fed81: push r14
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v6243;

    // 0x1401fed83: push r13
    *(uint8_t*)0x7fff001fefe7 = t667;
    *(uint8_t*)0x7fff001fefe6 = t668;
    *(uint8_t*)0x7fff001fefe5 = t669;
    *(uint8_t*)0x7fff001fefe4 = t670;
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint64_t*)0x7fff001fefe0 = v6265;

    // 0x1401fed85: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6241;

    // 0x1401fed87: push rsi
    *(uint8_t*)0x7fff001fefd7 = t674;
    *(uint8_t*)0x7fff001fefd6 = t675;
    *(uint8_t*)0x7fff001fefd5 = t676;
    *(uint8_t*)0x7fff001fefd4 = t677;
    *(uint8_t*)0x7fff001fefd3 = t678;
    *(uint8_t*)0x7fff001fefd2 = t679;
    *(uint8_t*)0x7fff001fefd1 = t680;
    *(uint64_t*)0x7fff001fefd0 = v6251;

    // 0x1401fed88: push rdi
    *(uint8_t*)0x7fff001fefcf = t681;
    *(uint8_t*)0x7fff001fefce = t682;
    *(uint8_t*)0x7fff001fefcd = t683;
    *(uint8_t*)0x7fff001fefcc = t684;
    *(uint8_t*)0x7fff001fefcb = t685;
    *(uint8_t*)0x7fff001fefca = t686;
    *(uint8_t*)0x7fff001fefc9 = t687;
    *(uint64_t*)0x7fff001fefc8 = v6283;

    // 0x1401fed89: push rbp
    *(uint8_t*)0x7fff001fefc7 = t688;
    *(uint8_t*)0x7fff001fefc6 = t689;
    *(uint8_t*)0x7fff001fefc5 = t690;
    *(uint8_t*)0x7fff001fefc4 = t691;
    *(uint8_t*)0x7fff001fefc3 = t692;
    *(uint8_t*)0x7fff001fefc2 = t693;
    *(uint8_t*)0x7fff001fefc1 = t694;
    *(uint64_t*)0x7fff001fefc0 = v6273;

    // 0x1401fed8a: push rbx
    *(uint8_t*)0x7fff001fefbf = t695;
    *(uint8_t*)0x7fff001fefbe = t696;
    *(uint8_t*)0x7fff001fefbd = t697;
    *(uint8_t*)0x7fff001fefbc = t698;
    *(uint8_t*)0x7fff001fefbb = t699;
    *(uint8_t*)0x7fff001fefba = t700;
    *(uint8_t*)0x7fff001fefb9 = t701;
    *(uint64_t*)0x7fff001fefb8 = v6281;

    // 0x1401fede8: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef8f = t702;
    *(uint8_t*)0x7fff001fef8e = t703;
    *(uint8_t*)0x7fff001fef8d = t704;
    *(uint8_t*)0x7fff001fef8c = t705;
    *(uint8_t*)0x7fff001fef8b = t706;
    *(uint8_t*)0x7fff001fef8a = t707;
    *(uint8_t*)0x7fff001fef89 = t708;
    *(uint64_t*)0x7fff001fef88 = v6490;

    // 0x1401feded: cmp rax, rdx
    *(bytes<0>*)<sym> = t709;

    // 0x1401fee62: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef9f = t710;
    *(uint8_t*)0x7fff001fef9e = t711;
    *(uint8_t*)0x7fff001fef9d = t712;
    *(uint8_t*)0x7fff001fef9c = t713;
    *(uint8_t*)0x7fff001fef9b = t714;
    *(uint8_t*)0x7fff001fef9a = t715;
    *(uint8_t*)0x7fff001fef99 = t716;
    *(uint64_t*)0x7fff001fef98 = v6570;

    // 0x1401fee71: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v6465;

    // 0x1401fee84: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v6607;

    // 0x1401fee93: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fefaf = t731;
    *(uint8_t*)0x7fff001fefae = t732;
    *(uint8_t*)0x7fff001fefad = t733;
    *(uint8_t*)0x7fff001fefac = t734;
    *(uint8_t*)0x7fff001fefab = t735;
    *(uint8_t*)0x7fff001fefaa = t736;
    *(uint8_t*)0x7fff001fefa9 = t737;
    *(uint64_t*)0x7fff001fefa8 = v6628;

    // 0x1401fee9e: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fefa7 = t738;
    *(uint8_t*)0x7fff001fefa6 = t739;
    *(uint8_t*)0x7fff001fefa5 = t740;
    *(uint8_t*)0x7fff001fefa4 = t741;
    *(uint8_t*)0x7fff001fefa3 = t742;
    *(uint8_t*)0x7fff001fefa2 = t743;
    *(uint8_t*)0x7fff001fefa1 = t744;
    *(uint64_t*)0x7fff001fefa0 = v6540;

    // 0x1401feea9: cmp r12, rdi
    *(bytes<0>*)<sym> = t745;

    // 0x1401feeb2: mov ecx, r11d
    *(bytes<0>*)<sym> = t746;

    // 0x1401feec6: mov ecx, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x1401feecc: cmp r9, qword ptr [rsp + 0x38]
    *(bytes<0>*)<sym> = t748;

    // 0x1401feeda: mov ecx, r11d
    *(bytes<0>*)<sym> = t746;

    // 0x1401feee3: mov ecx, edi
    *(bytes<0>*)<sym> = t749;

    // 0x1401feeef: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fef06: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fef39: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fef4b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fef7a: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fef8e: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fefb2: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401fefc8: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401ff015: cmp r14, rdx
    *(bytes<0>*)<sym> = t750;

    // 0x1401ff032: cmp rcx, r13
    *(bytes<0>*)<sym> = t751;

    // 0x1401ff049: cmp rcx, r13
    *(bytes<0>*)<sym> = t752;

    // 0x1401ff075: cmp r14, rdx
    *(bytes<0>*)<sym> = t753;

    // 0x1401ff0b8: cmp rcx, r13
    *(bytes<0>*)<sym> = t752;

    // 0x1401ff0bd: cmp r9, r14
    *(bytes<0>*)<sym> = t754;

    // 0x1401ff14e: mov ecx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1401ff153: mov ecx, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x1401ff165: cmp rcx, rax
    *(bytes<0>*)<sym> = t756;

    // 0x1401ff18e: call qword ptr [rsp + 0x48]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xf1;
    *(uint64_t*)0x7fff001fef58 = 0x1401ff192;

    // 0x3ff71003b1e403b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x3ff71003b1e403d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x3ff71003b1e403f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x3ff71003b1e4041: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x3ff71003b1e4043: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x3ff71003b1e4045: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x3ff71003b1e4047: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x3ff71003b1e4049: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x3ff71003b1e404b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x3ff71003b1e404d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x3ff71003b1e404f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x3ff71003b1e4051: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x3ff71003b1e4053: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x3ff71003b1e4055: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x3ff71003b1e4057: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x3ff71003b1e4059: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x3ff71003b1e405b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x3ff71003b1e405d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x3ff71003b1e405f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x3ff71003b1e4061: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x3ff71003b1e4063: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x3ff71003b1e4065: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x3ff71003b1e4067: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x3ff71003b1e4069: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x3ff71003b1e406b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x3ff71003b1e406d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x3ff71003b1e406f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x3ff71003b1e4071: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x3ff71003b1e4073: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x3ff71003b1e4075: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x3ff71003b1e4077: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x3ff71003b1e4079: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x3ff71003b1e407b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x3ff71003b1e407d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x3ff71003b1e407f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x3ff71003b1e4081: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x3ff71003b1e4083: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x3ff71003b1e4085: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x3ff71003b1e4087: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x3ff71003b1e4089: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x3ff71003b1e408b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x3ff71003b1e408d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x3ff71003b1e408f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;
```
