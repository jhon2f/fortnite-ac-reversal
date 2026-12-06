# Devirtualized pseudocode — chain driver_1403cb172

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb172` |
| seed | `0xb20a99934c959f5f` |
| insns_emulated | `4000` |
| expected_insns | `664` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140214e6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2920 |
| raw mem_writes | 9124 |
| stmts after lifting | 12044 |
| constant-only writes before fold | 8240 |
| constant-only writes after fold  | 8240 |
| byte-stores coalesced | 1016 |
| stmts killed by DCE | 7346 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.29 |

## Final register state (meta.final_regs)

```
   rax = 0x3a7578
   rcx = 0x0
   rdx = 0x7fff001fedb8
   r12 = 0x7fff001fedb8
   r13 = 0x0
   rsp = 0x7fff001feda8
   rip = 0x140214e71
```

## CSE common sub-expressions

```
    t1 = (v3083 ^ v3081)
    t2 = (v3085 * v3081)
    t3 = (v3096 >> 0x3c)
    t4 = (v3105 >> 0x20)
    t5 = (v3107 >> (zext<64>(extract<7:0>(v3098)) & 0x3f))
    t6 = (v3123 ^ v3121)
    t7 = (v3125 * v3121)
    t8 = (v3136 >> 0x3c)
    t9 = (v3145 >> 0x20)
   t10 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t11 = (v3114 ^ v3092)
   t12 = (v3161 * v3081)
   t13 = (v3154 ^ v3132)
   t14 = (v3172 * v3121)
   t15 = (v3168 ^ v3179)
   t16 = (v3190 + v3183)
   t17 = (v3202 ^ v3200)
   t18 = (v3204 * v3200)
   t19 = (v3215 >> 0x3c)
   t20 = (v3224 >> 0x20)
   t21 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t22 = (v3233 ^ v3211)
   t23 = (v3240 * v3200)
   t24 = (v3247 ^ v3179)
   t25 = (v3258 ^ v3251)
   t26 = (v3269 ^ v3267)
   t27 = (v3271 * v3267)
   t28 = (v3282 >> 0x3c)
   t29 = (v3291 >> 0x20)
   t30 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t31 = (v3300 ^ v3278)
   t32 = (v3307 * v3267)
   t33 = (v3314 ^ v3179)
   t34 = (v3325 ^ v3318)
   t35 = (v3327 | v3260)
   t36 = concat(0x0, ((v3350 == 1) ? 0x1 : 0x0))
   t37 = (v2831 ^ v3354)
   t38 = (v3356 * v3354)
   t39 = (v3367 >> 0x3c)
   t40 = (v3376 >> 0x20)
   t41 = (v3378 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t42 = (v3385 ^ v3363)
   t43 = (v3392 * v3354)
   t44 = (v3399 ^ v3179)
   t45 = concat(0x0, ((v3425 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3429)
   t47 = (v3430 * v3192)
   t48 = (v3478 ^ v3476)
   t49 = (v3480 * v3476)
   t50 = (v3491 >> 0x3c)
   t51 = (v3500 >> 0x20)
   t52 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t53 = (v3509 ^ v3487)
   t54 = (v3633 * v3476)
   t55 = (v3646 ^ v3644)
   t56 = (v3648 * v3644)
   t57 = (v3659 >> 0x3c)
   t58 = (v3668 >> 0x20)
   t59 = (v3670 >> (zext<64>(extract<7:0>(v3661)) & 0x3f))
   t60 = (v3677 ^ v3655)
   t61 = (v3684 * v3644)
   t62 = (v3640 ^ v3691)
   t63 = (v3702 ^ v3695)
   t64 = (v3713 ^ v3711)
   t65 = (v3715 * v3711)
   t66 = (v3726 >> 0x3c)
   t67 = (v3735 >> 0x20)
   t68 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t69 = (v3744 ^ v3722)
   t70 = (v3751 * v3711)
   t71 = (v3758 ^ v3691)
   t72 = (v3771 ^ v3769)
   t73 = (v3784 * v3769)
   t74 = (v3795 >> 0x3c)
   t75 = (v3804 >> 0x20)
   t76 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t77 = (v3820 ^ v3762)
   t78 = (v3822 | v3704)
   t79 = (v3813 ^ v3791)
   t80 = (v3836 * v3769)
   t81 = (v3843 ^ v3691)
   t82 = (v3854 ^ v3847)
   t83 = (v3896 - v3437)
   t84 = (v3898 + 0x38a65)
   t85 = (v3856 | v3829)
   t86 = concat(0x0, ((v3923 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3929)
   t88 = (v3474 ^ v3950)
   t89 = (v3952 * v3950)
   t90 = (v3963 >> 0x3c)
   t91 = (v3972 >> 0x20)
   t92 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t93 = (v3981 ^ v3959)
   t94 = (v3988 * v3950)
   t95 = (v3995 ^ v3691)
   t96 = (v3914 + v3437)
   t97 = (v4025 - v4017)
   t98 = (v4035 + v4027)
   t99 = (v4037 * v3937)
  t100 = (v4051 ^ v4049)
  t101 = (v4053 * v4049)
  t102 = (v4064 >> 0x3c)
  t103 = (v4073 >> 0x20)
  t104 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
  t105 = (v4045 + v4017)
  t106 = (v4082 ^ v4060)
  t107 = (v4097 * v4049)
  t108 = (v4110 ^ v4108)
  t109 = (v4112 * v4108)
  t110 = (v4123 >> 0x3c)
  t111 = (v4132 >> 0x20)
  t112 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
  t113 = (v4141 ^ v4119)
  t114 = (v4148 * v4108)
  t115 = (v4155 ^ v4104)
  t116 = (v4166 ^ v4159)
  t117 = (v4177 ^ v4175)
  t118 = (v4179 * v4175)
  t119 = (v4190 >> 0x3c)
  t120 = (v4199 >> 0x20)
  t121 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
  t122 = (v4208 ^ v4186)
  t123 = (v4215 * v4175)
  t124 = (v4222 ^ v4104)
  t125 = (v4235 ^ v4233)
  t126 = (v4237 * v4233)
  t127 = (v4248 >> 0x3c)
  t128 = (v4257 >> 0x20)
  t129 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
  t130 = (v4273 ^ v4226)
  t131 = (v4275 | v4168)
  t132 = (v4266 ^ v4244)
  t133 = (v4289 * v4233)
  t134 = (v4296 ^ v4104)
  t135 = (v4307 ^ v4300)
  t136 = (v4353 - v4089)
  t137 = (v4309 | v4282)
  t138 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v4391)
  t140 = (v4401 ^ v4399)
  t141 = (v4403 * v4399)
  t142 = (v4414 >> 0x3c)
  t143 = (v4423 >> 0x20)
  t144 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
  t145 = (v4432 ^ v4410)
  t146 = (v4439 * v4399)
  t147 = (v4446 ^ v4104)
  t148 = (v4468 - v4089)
  t149 = (v4470 - v4376)
  t150 = (v4486 + v4478)
  t151 = (v4498 ^ v4496)
  t152 = (v4500 * v4496)
  t153 = (v4511 >> 0x3c)
  t154 = (v4520 >> 0x20)
  t155 = (v4522 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
  t156 = (v4529 ^ v4507)
  t157 = (v4545 ^ v4543)
  t158 = (v4547 * v4543)
  t159 = (v4558 >> 0x3c)
  t160 = (v4567 >> 0x20)
  t161 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
  t162 = (v4536 * v4496)
  t163 = (v4576 ^ v4554)
  t164 = (v4587 * v4543)
  t165 = (v4594 ^ v4583)
  t166 = (v4607 ^ v4605)
  t167 = (v4609 * v4605)
  t168 = (v4620 >> 0x3c)
  t169 = (v4629 >> 0x20)
  t170 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
  t171 = (v4645 ^ v4598)
  t172 = (v4638 ^ v4616)
  t173 = (v4654 * v4605)
  t174 = (v4661 ^ v4583)
  t175 = (v4672 ^ v4665)
  t176 = (v4674 | v4647)
  t177 = (v4690 ^ v4688)
  t178 = (v4692 * v4688)
  t179 = (v4703 >> 0x3c)
  t180 = (v4712 >> 0x20)
  t181 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t182 = (v4721 ^ v4699)
  t183 = (v4728 * v4688)
  t184 = (v4735 ^ v4583)
  t185 = (v4746 ^ v4739)
  t186 = (v4488 * v4392)
  t187 = (v4376 + v4755)
  t188 = (v4781 + v4089)
  t189 = (v4791 - v4783)
  t190 = (v4748 | v4681)
  t191 = concat(0x0, ((v4830 == 1) ? 0x1 : 0x0))
  t192 = (v3568 ^ v4834)
  t193 = (v4836 * v4834)
  t194 = (v4847 >> 0x3c)
  t195 = (v4856 >> 0x20)
  t196 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
  t197 = zext<?>(v4872)
  t198 = (v4865 ^ v4843)
  t199 = (v4880 * v4834)
  t200 = (v4887 ^ v4583)
  t201 = (v4891 - v4089)
  t202 = (v4898 - v4376)
  t203 = (v4906 - v4755)
  t204 = (v4914 - v4814)
  t205 = (v4930 + v4922)
  t206 = (v4783 + v3516)
  t207 = (v4940 + v4814)
  t208 = (v4956 + v4948)
  t209 = (v4932 * v4873)
  t210 = (v4958 + v4966)
  t211 = (v5006 - v5004)
  t212 = (v5018 - v5004)
  t213 = (v5008 + v5028)
  t214 = concat(extract<63:8>(v4970), 0x0)
  t215 = concat(extract<63:8>(v4843), 0xe8)
  t216 = concat(extract<63:8>(v4970), 0xe8)
  t217 = (v5065 * v5030)
  t218 = (v5020 - v5067)
  t219 = (v5071 + v5028)
  t220 = (v5030 - v5067)
  t221 = (v5067 + v5089)
  t222 = (v5105 + v5002)
  t223 = (v5125 - v5121)
  t224 = (v5113 + v5121)
  t225 = (v5127 * v4873)
  t226 = (v5135 + v5143)
  t227 = zext<?>(v5207)
  t228 = concat(extract<63:8>(v5208), 0xe8)
  t229 = (v5217 - v5016)
  t230 = zext<?>(v5231)
  t231 = (v5250 * v5257)
  t232 = (v5273 * v5259)
  t233 = (v5283 + v5275)
  t234 = (v5275 - v5299)
  t235 = (v5281 + v5303)
  t236 = (v5311 + v5190)
  t237 = (v5190 - v5219)
  t238 = (v5239 * v5221)
  t239 = (v5337 + v5219)
  t240 = (v5327 + v5279)
  t241 = (v5343 - v5337)
  t242 = (v5335 - v5337)
  t243 = (v5341 + v5369)
  t244 = (v5359 - v5369)
  t245 = (v5381 * v4873)
  t246 = (v5391 + v5373)
  t247 = (v5259 * v5426)
  t248 = (v5428 + v5422)
  t249 = (v5432 + v5299)
  t250 = (v5462 + v5303)
  t251 = (v5474 + v5303)
  t252 = (v5478 * v5494)
  t253 = (v5440 + v5496)
  t254 = (v5319 - v5496)
  t255 = (v5486 - v5496)
  t256 = (v5500 + v5524)
  t257 = (v5516 - v5524)
  t258 = (v5536 * v5389)
  t259 = (v5544 + v5528)
  t260 = (v5599 * v5607)
  t261 = (v5593 - v5609)
  t262 = (v5621 + v5613)
  t263 = (v5613 - v5631)
  t264 = (v5635 + v5641)
  t265 = (v5649 * v5494)
  t266 = (v5641 - v5657)
  t267 = (v5669 + v5661)
  t268 = (v5661 - v5679)
  t269 = (v5693 + v5691)
  t270 = (v5582 | v5607)
  t271 = zext<?>(v5712)
  t272 = zext<?>(v5720)
  t273 = (v5695 * v5548)
  t274 = (v5548 | v5494)
  t275 = (v5732 | v5703)
  t276 = (v5746 - v5748)
  t277 = (v5739 * v5750)
  t278 = (v5758 + v5748)
  t279 = (v5783 - v5781)
  t280 = (v5721 * v5785)
  t281 = (v5793 + v5781)
  t282 = (v5816 + v3999)
  t283 = (v5818 * v5710)
  t284 = (v5830 - v5826)
  t285 = (v5840 + v5832)
  t286 = (v5842 * v5494)
  t287 = (v5826 + v3516)
  t288 = (v5862 + v5854)
  t289 = (v5864 + v5850)
  t290 = (v5891 + v5609)
  t291 = (v5899 + v5631)
  t292 = (v5907 + v5657)
  t293 = (v5915 + v5679)
  t294 = (v5923 + v5728)
  t295 = (v5939 + v5931)
  t296 = (v5941 + v4970)
  t297 = zext<?>(v6763)
  t298 = zext<?>(v6840)
  t299 = zext<?>(v6917)
  t300 = zext<?>(v7070)
  t301 = zext<?>(v7299)
  t302 = zext<?>(v7338)
  t303 = zext<?>(v7415)
  t304 = zext<?>(v7530)
  t305 = zext<?>(v7569)
  t306 = zext<?>(v7608)
  t307 = (v7758 ^ v5983)
  t308 = zext<?>(v8893)
  t309 = zext<?>(v8970)
  t310 = zext<?>(v9123)
  t311 = zext<?>(v9390)
  t312 = zext<?>(v9467)
  t313 = zext<?>(v9582)
  t314 = zext<?>(v9621)
  t315 = zext<?>(v9660)
  t316 = zext<?>(v10738)
  t317 = (0x4 + v12302)
  t318 = concat(extract<63:8>(v11611), 0x1)
  t319 = concat(extract<63:8>(v12403), 0x0)
  t320 = concat(extract<63:8>(v12403), 0x1)
  t321 = (0x6 + v12302)
  t322 = zext<?>(v12686)
  t323 = zext<?>(v12777)
  t324 = zext<?>(v12808)
  t325 = zext<?>(v12839)
  t326 = zext<?>(v12930)
  t327 = zext<?>(v12991)
  t328 = zext<?>(v13202)
  t329 = zext<?>(v13323)
  t330 = (v14338 - v14332)
  t331 = (v14342 - v14484)
  t332 = (v14697 + v14705)
  t333 = (v14734 - v14730)
  t334 = (v14707 - v14730)
  t335 = (v14332 + v14754)
  t336 = (v14773 + v14730)
  t337 = (v14744 - v14791)
  t338 = (v14781 + v14791)
  t339 = (v14811 - v14563)
  t340 = (v14813 - v14484)
  t341 = (v14855 + v14863)
  t342 = (v14510 - v14875)
  t343 = (v14865 - v14875)
  t344 = (v14895 + v14563)
  t345 = (v14875 + v14897)
  t346 = (v14887 - v14913)
  t347 = (v14905 + v14913)
  t348 = (v16516 - v16437)
  t349 = (v16526 + v16518)
  t350 = (v16716 + v16518)
  t351 = (v16731 + v16723)
  t352 = -(v19035)
  t353 = (v19064 - v19035)
  t354 = (v19053 - v19088)
  t355 = (v19088 + v19035)
  t356 = -(v19088)
  t357 = (v19104 + v19116)
  t358 = (v19096 - v19116)
  t359 = -(v19192)
  t360 = (v19218 - v19210)
  t361 = (v19196 - v19243)
  t362 = (v19259 - v19210)
  t363 = (v19261 - v19228)
  t364 = (v19228 + v19210)
  t365 = (v19251 - v19287)
  t366 = (v19277 + v19287)
  t367 = (v19319 + v14563)
  t368 = (v19396 - v19392)
  t369 = (v19392 + v19025)
  t370 = -(v19489)
  t371 = -(v20142)
  t372 = -(v20177)
  t373 = -(v20212)
  t374 = -(v20249)
  t375 = (v20282 - v20212)
  t376 = (v20249 - v20212)
  t377 = (v20339 + v20335)
  t378 = (v20355 - v20335)
  t379 = zext<?>(v21566)
  t380 = zext<?>(v21643)
  t381 = zext<?>(v21720)
  t382 = zext<?>(v21873)
  t383 = zext<?>(v22140)
  t384 = zext<?>(v22217)
  t385 = zext<?>(v22332)
  t386 = zext<?>(v22371)
  t387 = zext<?>(v22410)
  t388 = (v22560 ^ v20786)
  t389 = zext<?>(v23695)
  t390 = zext<?>(v23772)
  t391 = zext<?>(v23925)
  t392 = zext<?>(v24192)
  t393 = zext<?>(v24269)
  t394 = zext<?>(v24384)
  t395 = zext<?>(v24423)
  t396 = zext<?>(v24462)
  t397 = zext<?>(v25540)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = (v3403 - v3410)
  t483 = (extract<31:0>(v3427) & extract<31:0>(v3352))
  t484 = extract<63:56>(v3529)
  t485 = extract<55:48>(v3529)
  t486 = extract<47:40>(v3529)
  t487 = extract<39:32>(v3529)
  t488 = extract<31:24>(v3529)
  t489 = extract<23:16>(v3529)
  t490 = extract<15:8>(v3529)
  t491 = extract<63:56>(v3542)
  t492 = extract<55:48>(v3542)
  t493 = extract<47:40>(v3542)
  t494 = extract<39:32>(v3542)
  t495 = extract<31:24>(v3542)
  t496 = extract<23:16>(v3542)
  t497 = extract<15:8>(v3542)
  t498 = extract<63:56>(v3570)
  t499 = extract<55:48>(v3570)
  t500 = extract<47:40>(v3570)
  t501 = extract<39:32>(v3570)
  t502 = extract<31:24>(v3570)
  t503 = extract<23:16>(v3570)
  t504 = extract<15:8>(v3570)
  t505 = extract<63:56>(v3583)
  t506 = extract<55:48>(v3583)
  t507 = extract<47:40>(v3583)
  t508 = extract<39:32>(v3583)
  t509 = extract<31:24>(v3583)
  t510 = extract<23:16>(v3583)
  t511 = extract<15:8>(v3583)
  t512 = extract<63:56>(v3596)
  t513 = extract<55:48>(v3596)
  t514 = extract<47:40>(v3596)
  t515 = extract<39:32>(v3596)
  t516 = extract<31:24>(v3596)
  t517 = extract<23:16>(v3596)
  t518 = extract<15:8>(v3596)
  t519 = extract<63:56>(v3474)
  t520 = extract<55:48>(v3474)
  t521 = extract<47:40>(v3474)
  t522 = extract<39:32>(v3474)
  t523 = extract<31:24>(v3474)
  t524 = extract<23:16>(v3474)
  t525 = extract<15:8>(v3474)
  t526 = (extract<31:0>(v3927) & 0x1)
  t527 = extract<63:56>(v3930)
  t528 = extract<55:48>(v3930)
  t529 = extract<47:40>(v3930)
  t530 = extract<39:32>(v3930)
  t531 = extract<31:24>(v3929)
  t532 = extract<23:16>(v3929)
  t533 = extract<15:8>(v3929)
  t534 = extract<63:56>(v3999)
  t535 = extract<55:48>(v3999)
  t536 = extract<47:40>(v3999)
  t537 = extract<39:32>(v3999)
  t538 = extract<31:24>(v3999)
  t539 = extract<23:16>(v3999)
  t540 = extract<15:8>(v3999)
  t541 = (extract<31:0>(v4389) & 0x1)
  t542 = extract<63:56>(v4450)
  t543 = extract<55:48>(v4450)
  t544 = extract<47:40>(v4450)
  t545 = extract<39:32>(v4450)
  t546 = extract<31:24>(v4450)
  t547 = extract<23:16>(v4450)
  t548 = extract<15:8>(v4450)
  t549 = extract<63:56>(v4392)
  t550 = extract<55:48>(v4392)
  t551 = extract<47:40>(v4392)
  t552 = extract<39:32>(v4392)
  t553 = extract<31:24>(v4391)
  t554 = extract<23:16>(v4391)
  t555 = extract<15:8>(v4391)
  t556 = (extract<31:0>(v4832) & 0x1)
  t557 = extract<63:56>(v4970)
  t558 = extract<55:48>(v4970)
  t559 = extract<47:40>(v4970)
  t560 = extract<39:32>(v4970)
  t561 = extract<31:24>(v4970)
  t562 = extract<23:16>(v4970)
  t563 = extract<15:8>(v4970)
  t564 = extract<63:56>(v4978)
  t565 = extract<55:48>(v4978)
  t566 = extract<47:40>(v4978)
  t567 = extract<39:32>(v4978)
  t568 = extract<31:24>(v4978)
  t569 = extract<23:16>(v4978)
  t570 = extract<15:8>(v4978)
  t571 = extract<63:56>(v5147)
  t572 = extract<55:48>(v5147)
  t573 = extract<47:40>(v5147)
  t574 = extract<39:32>(v5147)
  t575 = extract<31:24>(v5147)
  t576 = extract<23:16>(v5147)
  t577 = extract<15:8>(v5147)
  t578 = extract<31:0>(v5040)
  t579 = (0xe8 & v4391)
  t580 = extract<63:56>(v5395)
  t581 = extract<55:48>(v5395)
  t582 = extract<47:40>(v5395)
  t583 = extract<39:32>(v5395)
  t584 = extract<31:24>(v5395)
  t585 = extract<23:16>(v5395)
  t586 = extract<15:8>(v5395)
  t587 = extract<63:56>(v5550)
  t588 = extract<55:48>(v5550)
  t589 = extract<47:40>(v5550)
  t590 = extract<39:32>(v5550)
  t591 = extract<31:24>(v5550)
  t592 = extract<23:16>(v5550)
  t593 = extract<15:8>(v5550)
  t594 = (v5231 & 0x1)
  t595 = (v5712 | v4872)
  t596 = extract<63:56>(v5762)
  t597 = extract<55:48>(v5762)
  t598 = extract<47:40>(v5762)
  t599 = extract<39:32>(v5762)
  t600 = extract<31:24>(v5762)
  t601 = extract<23:16>(v5762)
  t602 = extract<15:8>(v5762)
  t603 = extract<63:56>(v5797)
  t604 = extract<55:48>(v5797)
  t605 = extract<47:40>(v5797)
  t606 = extract<39:32>(v5797)
  t607 = extract<31:24>(v5797)
  t608 = extract<23:16>(v5797)
  t609 = extract<15:8>(v5797)
  t610 = extract<63:56>(v5872)
  t611 = extract<55:48>(v5872)
  t612 = extract<47:40>(v5872)
  t613 = extract<39:32>(v5872)
  t614 = extract<31:24>(v5872)
  t615 = extract<23:16>(v5872)
  t616 = extract<15:8>(v5872)
  t617 = extract<63:56>(v5983)
  t618 = extract<55:48>(v5983)
  t619 = extract<47:40>(v5983)
  t620 = extract<39:32>(v5983)
  t621 = extract<31:24>(v5983)
  t622 = extract<23:16>(v5983)
  t623 = extract<15:8>(v5983)
  t624 = extract<63:56>(v5989)
  t625 = extract<55:48>(v5989)
  t626 = extract<47:40>(v5989)
  t627 = extract<39:32>(v5989)
  t628 = extract<31:24>(v5989)
  t629 = extract<23:16>(v5989)
  t630 = extract<15:8>(v5989)
  t631 = extract<63:56>(v5993)
  t632 = extract<55:48>(v5993)
  t633 = extract<47:40>(v5993)
  t634 = extract<39:32>(v5993)
  t635 = extract<31:24>(v5993)
  t636 = extract<23:16>(v5993)
  t637 = extract<15:8>(v5993)
  t638 = extract<63:56>(v5995)
  t639 = extract<55:48>(v5995)
  t640 = extract<47:40>(v5995)
  t641 = extract<39:32>(v5995)
  t642 = extract<31:24>(v5995)
  t643 = extract<23:16>(v5995)
  t644 = extract<15:8>(v5995)
  t645 = extract<63:56>(v6003)
  t646 = extract<55:48>(v6003)
  t647 = extract<47:40>(v6003)
  t648 = extract<39:32>(v6003)
  t649 = extract<31:24>(v6003)
  t650 = extract<23:16>(v6003)
  t651 = extract<15:8>(v6003)
  t652 = extract<63:56>(v6033)
  t653 = extract<55:48>(v6033)
  t654 = extract<47:40>(v6033)
  t655 = extract<39:32>(v6033)
  t656 = extract<31:24>(v6033)
  t657 = extract<23:16>(v6033)
  t658 = extract<15:8>(v6033)
  t659 = extract<63:56>(v6013)
  t660 = extract<55:48>(v6013)
  t661 = extract<47:40>(v6013)
  t662 = extract<39:32>(v6013)
  t663 = extract<31:24>(v6013)
  t664 = extract<23:16>(v6013)
  t665 = extract<15:8>(v6013)
  t666 = extract<63:56>(v6017)
  t667 = extract<55:48>(v6017)
  t668 = extract<47:40>(v6017)
  t669 = extract<39:32>(v6017)
  t670 = extract<31:24>(v6017)
  t671 = extract<23:16>(v6017)
  t672 = extract<15:8>(v6017)
  t673 = extract<63:56>(v6019)
  t674 = extract<55:48>(v6019)
  t675 = extract<47:40>(v6019)
  t676 = extract<39:32>(v6019)
  t677 = extract<31:24>(v6019)
  t678 = extract<23:16>(v6019)
  t679 = extract<15:8>(v6019)
  t680 = extract<63:56>(v6025)
  t681 = extract<55:48>(v6025)
  t682 = extract<47:40>(v6025)
  t683 = extract<39:32>(v6025)
  t684 = extract<31:24>(v6025)
  t685 = extract<23:16>(v6025)
  t686 = extract<15:8>(v6025)
  t687 = extract<63:56>(v6405)
  t688 = extract<55:48>(v6405)
  t689 = extract<47:40>(v6405)
  t690 = extract<39:32>(v6405)
  t691 = extract<31:24>(v6405)
  t692 = extract<23:16>(v6405)
  t693 = extract<15:8>(v6405)
  t694 = extract<63:56>(v6035)
  t695 = extract<55:48>(v6035)
  t696 = extract<47:40>(v6035)
  t697 = extract<39:32>(v6035)
  t698 = extract<31:24>(v6035)
  t699 = extract<23:16>(v6035)
  t700 = extract<15:8>(v6035)
  t701 = extract<63:56>(v6039)
  t702 = extract<55:48>(v6039)
  t703 = extract<47:40>(v6039)
  t704 = extract<39:32>(v6039)
  t705 = extract<31:24>(v6039)
  t706 = extract<23:16>(v6039)
  t707 = extract<15:8>(v6039)
  t708 = concat(v6096, v6097, v6098, v6099, v6100, v6101, v6102, v6103, v6077, v6078, v6079, v6080, v6081, v6082, v6083, v6084)
  t709 = concat(v6126, v6127, v6128, v6129, v6130, v6131, v6132, v6133, v6107, v6108, v6109, v6110, v6111, v6112, v6113, v6114)
  t710 = concat(v6167, v6168, v6169, v6170, v6171, v6172, v6173, v6174, v6156, v6157, v6158, v6159, v6160, v6161, v6162, v6163)
  t711 = concat(v6273, v6274, v6275, v6276, v6277, v6278, v6279, v6280, v6235, v6236, v6237, v6238, v6239, v6240, v6241, v6242)
  t712 = concat(v6463, v6464, v6465, v6466, v6467, v6468, v6469, v6470, v6452, v6453, v6454, v6455, v6456, v6457, v6458, v6459)
  t713 = concat(v6485, v6486, v6487, v6488, v6489, v6490, v6491, v6492, v6474, v6475, v6476, v6477, v6478, v6479, v6480, v6481)
  t714 = concat(v6526, v6527, v6528, v6529, v6530, v6531, v6532, v6533, v6507, v6508, v6509, v6510, v6511, v6512, v6513, v6514)
  t715 = concat(v6586, v6587, v6588, v6589, v6590, v6591, v6592, v6593, v6567, v6568, v6569, v6570, v6571, v6572, v6573, v6574)
  t716 = concat(v6616, v6617, v6618, v6619, v6620, v6621, v6622, v6623, v6597, v6598, v6599, v6600, v6601, v6602, v6603, v6604)
  t717 = concat(v6627, v6628, v6629, v6630, v6631, v6632, v6633, v6634, v6608, v6609, v6610, v6611, v6612, v6613, v6614, v6615)
  t718 = extract<63:56>(v7752)
  t719 = extract<55:48>(v7752)
  t720 = extract<47:40>(v7752)
  t721 = extract<39:32>(v7752)
  t722 = extract<31:24>(v7752)
  t723 = extract<23:16>(v7752)
  t724 = extract<15:8>(v7752)
  t725 = extract<63:56>(v7744)
  t726 = extract<55:48>(v7744)
  t727 = extract<47:40>(v7744)
  t728 = extract<39:32>(v7744)
  t729 = extract<31:24>(v7744)
  t730 = extract<23:16>(v7744)
  t731 = extract<15:8>(v7744)
  t732 = extract<63:56>(v7746)
  t733 = extract<55:48>(v7746)
  t734 = extract<47:40>(v7746)
  t735 = extract<39:32>(v7746)
  t736 = extract<31:24>(v7746)
  t737 = extract<23:16>(v7746)
  t738 = extract<15:8>(v7746)
  t739 = extract<63:56>(v7756)
  t740 = extract<55:48>(v7756)
  t741 = extract<47:40>(v7756)
  t742 = extract<39:32>(v7756)
  t743 = extract<31:24>(v7756)
  t744 = extract<23:16>(v7756)
  t745 = extract<15:8>(v7756)
  t746 = extract<63:56>(v7754)
  t747 = extract<55:48>(v7754)
  t748 = extract<47:40>(v7754)
  t749 = extract<39:32>(v7754)
  t750 = extract<31:24>(v7754)
  t751 = extract<23:16>(v7754)
  t752 = extract<15:8>(v7754)
  t753 = extract<63:56>(v7742)
  t754 = extract<55:48>(v7742)
  t755 = extract<47:40>(v7742)
  t756 = extract<39:32>(v7742)
  t757 = extract<31:24>(v7742)
  t758 = extract<23:16>(v7742)
  t759 = extract<15:8>(v7742)
  t760 = extract<63:56>(v7760)
  t761 = extract<55:48>(v7760)
  t762 = extract<47:40>(v7760)
  t763 = extract<39:32>(v7760)
  t764 = extract<31:24>(v7760)
  t765 = extract<23:16>(v7760)
  t766 = extract<15:8>(v7760)
  t767 = extract<63:56>(v7767)
  t768 = extract<55:48>(v7767)
  t769 = extract<47:40>(v7767)
  t770 = extract<39:32>(v7767)
  t771 = extract<31:24>(v7767)
  t772 = extract<23:16>(v7767)
  t773 = extract<15:8>(v7767)
  t774 = extract<63:56>(v7953)
  t775 = extract<55:48>(v7953)
  t776 = extract<47:40>(v7953)
  t777 = extract<39:32>(v7953)
  t778 = extract<31:24>(v7953)
  t779 = extract<23:16>(v7953)
  t780 = extract<15:8>(v7953)
  t781 = extract<63:56>(v7955)
  t782 = extract<55:48>(v7955)
  t783 = extract<47:40>(v7955)
  t784 = extract<39:32>(v7955)
  t785 = extract<31:24>(v7955)
  t786 = extract<23:16>(v7955)
  t787 = extract<15:8>(v7955)
  t788 = extract<63:56>(v8043)
  t789 = extract<55:48>(v8043)
  t790 = extract<47:40>(v8043)
  t791 = extract<39:32>(v8043)
  t792 = extract<31:24>(v8043)
  t793 = extract<23:16>(v8043)
  t794 = extract<15:8>(v8043)
  t795 = extract<63:56>(v8047)
  t796 = extract<55:48>(v8047)
  t797 = extract<47:40>(v8047)
  t798 = extract<39:32>(v8047)
  t799 = extract<31:24>(v8047)
  t800 = extract<23:16>(v8047)
  t801 = extract<15:8>(v8047)
  t802 = extract<63:56>(v8057)
  t803 = extract<55:48>(v8057)
  t804 = extract<47:40>(v8057)
  t805 = extract<39:32>(v8057)
  t806 = extract<31:24>(v8057)
  t807 = extract<23:16>(v8057)
  t808 = extract<15:8>(v8057)
  t809 = extract<63:56>(v8087)
  t810 = extract<55:48>(v8087)
  t811 = extract<47:40>(v8087)
  t812 = extract<39:32>(v8087)
  t813 = extract<31:24>(v8087)
  t814 = extract<23:16>(v8087)
  t815 = extract<15:8>(v8087)
  t816 = extract<63:56>(v8071)
  t817 = extract<55:48>(v8071)
  t818 = extract<47:40>(v8071)
  t819 = extract<39:32>(v8071)
  t820 = extract<31:24>(v8071)
  t821 = extract<23:16>(v8071)
  t822 = extract<15:8>(v8071)
  t823 = extract<63:56>(v8079)
  t824 = extract<55:48>(v8079)
  t825 = extract<47:40>(v8079)
  t826 = extract<39:32>(v8079)
  t827 = extract<31:24>(v8079)
  t828 = extract<23:16>(v8079)
  t829 = extract<15:8>(v8079)
  t830 = extract<63:56>(v8459)
  t831 = extract<55:48>(v8459)
  t832 = extract<47:40>(v8459)
  t833 = extract<39:32>(v8459)
  t834 = extract<31:24>(v8459)
  t835 = extract<23:16>(v8459)
  t836 = extract<15:8>(v8459)
  t837 = extract<63:56>(v8089)
  t838 = extract<55:48>(v8089)
  t839 = extract<47:40>(v8089)
  t840 = extract<39:32>(v8089)
  t841 = extract<31:24>(v8089)
  t842 = extract<23:16>(v8089)
  t843 = extract<15:8>(v8089)
  t844 = extract<63:56>(v8093)
  t845 = extract<55:48>(v8093)
  t846 = extract<47:40>(v8093)
  t847 = extract<39:32>(v8093)
  t848 = extract<31:24>(v8093)
  t849 = extract<23:16>(v8093)
  t850 = extract<15:8>(v8093)
  t851 = concat(v8180, v8181, v8182, v8183, v8184, v8185, v8186, v8187, v8161, v8162, v8163, v8164, v8165, v8166, v8167, v8168)
  t852 = concat(v8221, v8222, v8223, v8224, v8225, v8226, v8227, v8228, v8210, v8211, v8212, v8213, v8214, v8215, v8216, v8217)
  t853 = concat(v8327, v8328, v8329, v8330, v8331, v8332, v8333, v8334, v8289, v8290, v8291, v8292, v8293, v8294, v8295, v8296)
  t854 = concat(v8539, v8540, v8541, v8542, v8543, v8544, v8545, v8546, v8528, v8529, v8530, v8531, v8532, v8533, v8534, v8535)
  t855 = concat(v8580, v8581, v8582, v8583, v8584, v8585, v8586, v8587, v8561, v8562, v8563, v8564, v8565, v8566, v8567, v8568)
  t856 = concat(v8640, v8641, v8642, v8643, v8644, v8645, v8646, v8647, v8621, v8622, v8623, v8624, v8625, v8626, v8627, v8628)
  t857 = concat(v8670, v8671, v8672, v8673, v8674, v8675, v8676, v8677, v8651, v8652, v8653, v8654, v8655, v8656, v8657, v8658)
  t858 = concat(v8681, v8682, v8683, v8684, v8685, v8686, v8687, v8688, v8662, v8663, v8664, v8665, v8666, v8667, v8668, v8669)
  t859 = extract<63:56>(v9794)
  t860 = extract<55:48>(v9794)
  t861 = extract<47:40>(v9794)
  t862 = extract<39:32>(v9794)
  t863 = extract<31:24>(v9794)
  t864 = extract<23:16>(v9794)
  t865 = extract<15:8>(v9794)
  t866 = extract<63:56>(v10666)
  t867 = extract<55:48>(v10666)
  t868 = extract<47:40>(v10666)
  t869 = extract<39:32>(v10666)
  t870 = extract<31:24>(v10666)
  t871 = extract<23:16>(v10666)
  t872 = extract<15:8>(v10666)
  t873 = concat(v10680, v10681, v10682, v10683, v10684, v10685, v10686, v10687, v10669, v10670, v10671, v10672, v10673, v10674, v10675, v10676)
  t874 = extract<63:56>(v11539)
  t875 = extract<55:48>(v11539)
  t876 = extract<47:40>(v11539)
  t877 = extract<39:32>(v11539)
  t878 = extract<31:24>(v11539)
  t879 = extract<23:16>(v11539)
  t880 = extract<15:8>(v11539)
  t881 = extract<63:56>(v11587)
  t882 = extract<55:48>(v11587)
  t883 = extract<47:40>(v11587)
  t884 = extract<39:32>(v11587)
  t885 = extract<31:24>(v11587)
  t886 = extract<23:16>(v11587)
  t887 = extract<15:8>(v11587)
  t888 = extract<63:56>(v11597)
  t889 = extract<55:48>(v11597)
  t890 = extract<47:40>(v11597)
  t891 = extract<39:32>(v11597)
  t892 = extract<31:24>(v11597)
  t893 = extract<23:16>(v11597)
  t894 = extract<15:8>(v11597)
  t895 = extract<63:56>(v11627)
  t896 = extract<55:48>(v11627)
  t897 = extract<47:40>(v11627)
  t898 = extract<39:32>(v11627)
  t899 = extract<31:24>(v11627)
  t900 = extract<23:16>(v11627)
  t901 = extract<15:8>(v11627)
  t902 = extract<63:56>(v11611)
  t903 = extract<55:48>(v11611)
  t904 = extract<47:40>(v11611)
  t905 = extract<39:32>(v11611)
  t906 = extract<31:24>(v11611)
  t907 = extract<23:16>(v11611)
  t908 = extract<15:8>(v11611)
  t909 = extract<63:56>(v11619)
  t910 = extract<55:48>(v11619)
  t911 = extract<47:40>(v11619)
  t912 = extract<39:32>(v11619)
  t913 = extract<31:24>(v11619)
  t914 = extract<23:16>(v11619)
  t915 = extract<15:8>(v11619)
  t916 = extract<63:56>(v11988)
  t917 = extract<55:48>(v11988)
  t918 = extract<47:40>(v11988)
  t919 = extract<39:32>(v11988)
  t920 = extract<31:24>(v11988)
  t921 = extract<23:16>(v11988)
  t922 = extract<15:8>(v11988)
  t923 = extract<63:56>(v11629)
  t924 = extract<55:48>(v11629)
  t925 = extract<47:40>(v11629)
  t926 = extract<39:32>(v11629)
  t927 = extract<31:24>(v11629)
  t928 = extract<23:16>(v11629)
  t929 = extract<15:8>(v11629)
  t930 = extract<63:56>(v11633)
  t931 = extract<55:48>(v11633)
  t932 = extract<47:40>(v11633)
  t933 = extract<39:32>(v11633)
  t934 = extract<31:24>(v11633)
  t935 = extract<23:16>(v11633)
  t936 = extract<15:8>(v11633)
  t937 = extract<63:56>(v12310)
  t938 = extract<55:48>(v12310)
  t939 = extract<47:40>(v12310)
  t940 = extract<39:32>(v12310)
  t941 = extract<31:24>(v12310)
  t942 = extract<23:16>(v12310)
  t943 = extract<15:8>(v12310)
  t944 = extract<63:56>(v12323)
  t945 = extract<55:48>(v12323)
  t946 = extract<47:40>(v12323)
  t947 = extract<39:32>(v12323)
  t948 = extract<31:24>(v12323)
  t949 = extract<23:16>(v12323)
  t950 = extract<15:8>(v12323)
  t951 = extract<63:56>(v12550)
  t952 = extract<55:48>(v12550)
  t953 = extract<47:40>(v12550)
  t954 = extract<39:32>(v12550)
  t955 = extract<31:24>(v12550)
  t956 = extract<23:16>(v12550)
  t957 = extract<15:8>(v12550)
  t958 = extract<63:56>(v12548)
  t959 = extract<55:48>(v12548)
  t960 = extract<47:40>(v12548)
  t961 = extract<39:32>(v12548)
  t962 = extract<31:24>(v12548)
  t963 = extract<23:16>(v12548)
  t964 = extract<15:8>(v12548)
  t965 = extract<63:56>(v12542)
  t966 = extract<55:48>(v12542)
  t967 = extract<47:40>(v12542)
  t968 = extract<39:32>(v12542)
  t969 = extract<31:24>(v12542)
  t970 = extract<23:16>(v12542)
  t971 = extract<15:8>(v12542)
  t972 = extract<63:56>(v12546)
  t973 = extract<55:48>(v12546)
  t974 = extract<47:40>(v12546)
  t975 = extract<39:32>(v12546)
  t976 = extract<31:24>(v12546)
  t977 = extract<23:16>(v12546)
  t978 = extract<15:8>(v12546)
  t979 = extract<63:56>(v12552)
  t980 = extract<55:48>(v12552)
  t981 = extract<47:40>(v12552)
  t982 = extract<39:32>(v12552)
  t983 = extract<31:24>(v12552)
  t984 = extract<23:16>(v12552)
  t985 = extract<15:8>(v12552)
  t986 = concat(v12623, v12624, v12625, v12626, v12627, v12628, v12629, v12630, v12612, v12613, v12614, v12615, v12616, v12617, v12618, v12619)
  t987 = concat(v12210, v12211, v12212, v12213, v12214, v12215, v12216, v12217, v12191, v12192, v12193, v12194, v12195, v12196, v12197, v12198)
  t988 = concat(v12199, v12200, v12201, v12202, v12203, v12204, v12205, v12206, v12601, v12602, v12603, v12604, v12605, v12606, v12607, v12608)
  t989 = concat(v12590, v12591, v12592, v12593, v12594, v12595, v12596, v12597, v12150, v12151, v12152, v12153, v12154, v12155, v12156, v12157)
  t990 = concat(v12109, v12110, v12111, v12112, v12113, v12114, v12115, v12116, v12090, v12091, v12092, v12093, v12094, v12095, v12096, v12097)
  t991 = concat(v12068, v12069, v12070, v12071, v12072, v12073, v12074, v12075, v12057, v12058, v12059, v12060, v12061, v12062, v12063, v12064)
  t992 = concat(v11856, v11857, v11858, v11859, v11860, v11861, v11862, v11863, v12566, v12567, v12568, v12569, v12570, v12571, v12572, v12573)
  t993 = concat(v12555, v12556, v12557, v12558, v12559, v12560, v12561, v12562, v11739, v11740, v11741, v11742, v11743, v11744, v11745, v11746)
  t994 = extract<63:56>(v13494)
  t995 = extract<55:48>(v13494)
  t996 = extract<47:40>(v13494)
  t997 = extract<39:32>(v13494)
  t998 = extract<31:24>(v13494)
  t999 = extract<23:16>(v13494)
  t1000 = extract<15:8>(v13494)
  t1001 = extract<63:56>(v13542)
  t1002 = extract<55:48>(v13542)
  t1003 = extract<47:40>(v13542)
  t1004 = extract<39:32>(v13542)
  t1005 = extract<31:24>(v13542)
  t1006 = extract<23:16>(v13542)
  t1007 = extract<15:8>(v13542)
  t1008 = extract<63:56>(v13544)
  t1009 = extract<55:48>(v13544)
  t1010 = extract<47:40>(v13544)
  t1011 = extract<39:32>(v13544)
  t1012 = extract<31:24>(v13544)
  t1013 = extract<23:16>(v13544)
  t1014 = extract<15:8>(v13544)
  t1015 = extract<63:56>(v13552)
  t1016 = extract<55:48>(v13552)
  t1017 = extract<47:40>(v13552)
  t1018 = extract<39:32>(v13552)
  t1019 = extract<31:24>(v13552)
  t1020 = extract<23:16>(v13552)
  t1021 = extract<15:8>(v13552)
  t1022 = extract<63:56>(v13582)
  t1023 = extract<55:48>(v13582)
  t1024 = extract<47:40>(v13582)
  t1025 = extract<39:32>(v13582)
  t1026 = extract<31:24>(v13582)
  t1027 = extract<23:16>(v13582)
  t1028 = extract<15:8>(v13582)
  t1029 = extract<63:56>(v13566)
  t1030 = extract<55:48>(v13566)
  t1031 = extract<47:40>(v13566)
  t1032 = extract<39:32>(v13566)
  t1033 = extract<31:24>(v13566)
  t1034 = extract<23:16>(v13566)
  t1035 = extract<15:8>(v13566)
  t1036 = extract<63:56>(v13568)
  t1037 = extract<55:48>(v13568)
  t1038 = extract<47:40>(v13568)
  t1039 = extract<39:32>(v13568)
  t1040 = extract<31:24>(v13568)
  t1041 = extract<23:16>(v13568)
  t1042 = extract<15:8>(v13568)
  t1043 = extract<63:56>(v13574)
  t1044 = extract<55:48>(v13574)
  t1045 = extract<47:40>(v13574)
  t1046 = extract<39:32>(v13574)
  t1047 = extract<31:24>(v13574)
  t1048 = extract<23:16>(v13574)
  t1049 = extract<15:8>(v13574)
  t1050 = extract<63:56>(v13943)
  t1051 = extract<55:48>(v13943)
  t1052 = extract<47:40>(v13943)
  t1053 = extract<39:32>(v13943)
  t1054 = extract<31:24>(v13943)
  t1055 = extract<23:16>(v13943)
  t1056 = extract<15:8>(v13943)
  t1057 = extract<63:56>(v13584)
  t1058 = extract<55:48>(v13584)
  t1059 = extract<47:40>(v13584)
  t1060 = extract<39:32>(v13584)
  t1061 = extract<31:24>(v13584)
  t1062 = extract<23:16>(v13584)
  t1063 = extract<15:8>(v13584)
  t1064 = extract<63:56>(v13588)
  t1065 = extract<55:48>(v13588)
  t1066 = extract<47:40>(v13588)
  t1067 = extract<39:32>(v13588)
  t1068 = extract<31:24>(v13588)
  t1069 = extract<23:16>(v13588)
  t1070 = extract<15:8>(v13588)
  t1071 = extract<63:56>(v14565)
  t1072 = extract<55:48>(v14565)
  t1073 = extract<47:40>(v14565)
  t1074 = extract<39:32>(v14565)
  t1075 = extract<31:24>(v14565)
  t1076 = extract<23:16>(v14565)
  t1077 = extract<15:8>(v14565)
  t1078 = extract<63:56>(v14578)
  t1079 = extract<55:48>(v14578)
  t1080 = extract<47:40>(v14578)
  t1081 = extract<39:32>(v14578)
  t1082 = extract<31:24>(v14578)
  t1083 = extract<23:16>(v14578)
  t1084 = extract<15:8>(v14578)
  t1085 = extract<63:56>(v14630)
  t1086 = extract<55:48>(v14630)
  t1087 = extract<47:40>(v14630)
  t1088 = extract<39:32>(v14630)
  t1089 = extract<31:24>(v14630)
  t1090 = extract<23:16>(v14630)
  t1091 = extract<15:8>(v14630)
  t1092 = extract<63:56>(v14643)
  t1093 = extract<55:48>(v14643)
  t1094 = extract<47:40>(v14643)
  t1095 = extract<39:32>(v14643)
  t1096 = extract<31:24>(v14643)
  t1097 = extract<23:16>(v14643)
  t1098 = extract<15:8>(v14643)
  t1099 = extract<63:56>(v14656)
  t1100 = extract<55:48>(v14656)
  t1101 = extract<47:40>(v14656)
  t1102 = extract<39:32>(v14656)
  t1103 = extract<31:24>(v14656)
  t1104 = extract<23:16>(v14656)
  t1105 = extract<15:8>(v14656)
  t1106 = extract<63:56>(v14669)
  t1107 = extract<55:48>(v14669)
  t1108 = extract<47:40>(v14669)
  t1109 = extract<39:32>(v14669)
  t1110 = extract<31:24>(v14669)
  t1111 = extract<23:16>(v14669)
  t1112 = extract<15:8>(v14669)
  t1113 = extract<63:56>(v14682)
  t1114 = extract<55:48>(v14682)
  t1115 = extract<47:40>(v14682)
  t1116 = extract<39:32>(v14682)
  t1117 = extract<31:24>(v14682)
  t1118 = extract<23:16>(v14682)
  t1119 = extract<15:8>(v14682)
  t1120 = extract<63:56>(v14563)
  t1121 = extract<55:48>(v14563)
  t1122 = extract<47:40>(v14563)
  t1123 = extract<39:32>(v14563)
  t1124 = extract<31:24>(v14563)
  t1125 = extract<23:16>(v14563)
  t1126 = extract<15:8>(v14563)
  t1127 = extract<63:56>(v19173)
  t1128 = extract<55:48>(v19173)
  t1129 = extract<47:40>(v19173)
  t1130 = extract<39:32>(v19173)
  t1131 = extract<31:24>(v19173)
  t1132 = extract<23:16>(v19173)
  t1133 = extract<15:8>(v19173)
  t1134 = extract<63:56>(v19470)
  t1135 = extract<55:48>(v19470)
  t1136 = extract<47:40>(v19470)
  t1137 = extract<39:32>(v19470)
  t1138 = extract<31:24>(v19470)
  t1139 = extract<23:16>(v19470)
  t1140 = extract<15:8>(v19470)
  t1141 = extract<63:56>(v19505)
  t1142 = extract<55:48>(v19505)
  t1143 = extract<47:40>(v19505)
  t1144 = extract<39:32>(v19505)
  t1145 = extract<31:24>(v19505)
  t1146 = extract<23:16>(v19505)
  t1147 = extract<15:8>(v19505)
  t1148 = extract<63:56>(v19886)
  t1149 = extract<55:48>(v19886)
  t1150 = extract<47:40>(v19886)
  t1151 = extract<39:32>(v19886)
  t1152 = extract<31:24>(v19886)
  t1153 = extract<23:16>(v19886)
  t1154 = extract<15:8>(v19886)
  t1155 = extract<63:56>(v19311)
  t1156 = extract<55:48>(v19311)
  t1157 = extract<47:40>(v19311)
  t1158 = extract<39:32>(v19311)
  t1159 = extract<31:24>(v19311)
  t1160 = extract<23:16>(v19311)
  t1161 = extract<15:8>(v19311)
  t1162 = extract<63:56>(v19429)
  t1163 = extract<55:48>(v19429)
  t1164 = extract<47:40>(v19429)
  t1165 = extract<39:32>(v19429)
  t1166 = extract<31:24>(v19429)
  t1167 = extract<23:16>(v19429)
  t1168 = extract<15:8>(v19429)
  t1169 = extract<63:56>(v19921)
  t1170 = extract<55:48>(v19921)
  t1171 = extract<47:40>(v19921)
  t1172 = extract<39:32>(v19921)
  t1173 = extract<31:24>(v19921)
  t1174 = extract<23:16>(v19921)
  t1175 = extract<15:8>(v19921)
  t1176 = extract<63:56>(v19934)
  t1177 = extract<55:48>(v19934)
  t1178 = extract<47:40>(v19934)
  t1179 = extract<39:32>(v19934)
  t1180 = extract<31:24>(v19934)
  t1181 = extract<23:16>(v19934)
  t1182 = extract<15:8>(v19934)
  t1183 = extract<63:56>(v20158)
  t1184 = extract<55:48>(v20158)
  t1185 = extract<47:40>(v20158)
  t1186 = extract<39:32>(v20158)
  t1187 = extract<31:24>(v20158)
  t1188 = extract<23:16>(v20158)
  t1189 = extract<15:8>(v20158)
  t1190 = extract<63:56>(v20193)
  t1191 = extract<55:48>(v20193)
  t1192 = extract<47:40>(v20193)
  t1193 = extract<39:32>(v20193)
  t1194 = extract<31:24>(v20193)
  t1195 = extract<23:16>(v20193)
  t1196 = extract<15:8>(v20193)
  t1197 = extract<63:56>(v20228)
  t1198 = extract<55:48>(v20228)
  t1199 = extract<47:40>(v20228)
  t1200 = extract<39:32>(v20228)
  t1201 = extract<31:24>(v20228)
  t1202 = extract<23:16>(v20228)
  t1203 = extract<15:8>(v20228)
  t1204 = extract<63:56>(v20263)
  t1205 = extract<55:48>(v20263)
  t1206 = extract<47:40>(v20263)
  t1207 = extract<39:32>(v20263)
  t1208 = extract<31:24>(v20263)
  t1209 = extract<23:16>(v20263)
  t1210 = extract<15:8>(v20263)
  t1211 = extract<63:56>(v20377)
  t1212 = extract<55:48>(v20377)
  t1213 = extract<47:40>(v20377)
  t1214 = extract<39:32>(v20377)
  t1215 = extract<31:24>(v20377)
  t1216 = extract<23:16>(v20377)
  t1217 = extract<15:8>(v20377)
  t1218 = extract<63:56>(v20786)
  t1219 = extract<55:48>(v20786)
  t1220 = extract<47:40>(v20786)
  t1221 = extract<39:32>(v20786)
  t1222 = extract<31:24>(v20786)
  t1223 = extract<23:16>(v20786)
  t1224 = extract<15:8>(v20786)
  t1225 = extract<63:56>(v20792)
  t1226 = extract<55:48>(v20792)
  t1227 = extract<47:40>(v20792)
  t1228 = extract<39:32>(v20792)
  t1229 = extract<31:24>(v20792)
  t1230 = extract<23:16>(v20792)
  t1231 = extract<15:8>(v20792)
  t1232 = extract<63:56>(v20796)
  t1233 = extract<55:48>(v20796)
  t1234 = extract<47:40>(v20796)
  t1235 = extract<39:32>(v20796)
  t1236 = extract<31:24>(v20796)
  t1237 = extract<23:16>(v20796)
  t1238 = extract<15:8>(v20796)
  t1239 = extract<63:56>(v20798)
  t1240 = extract<55:48>(v20798)
  t1241 = extract<47:40>(v20798)
  t1242 = extract<39:32>(v20798)
  t1243 = extract<31:24>(v20798)
  t1244 = extract<23:16>(v20798)
  t1245 = extract<15:8>(v20798)
  t1246 = extract<63:56>(v20806)
  t1247 = extract<55:48>(v20806)
  t1248 = extract<47:40>(v20806)
  t1249 = extract<39:32>(v20806)
  t1250 = extract<31:24>(v20806)
  t1251 = extract<23:16>(v20806)
  t1252 = extract<15:8>(v20806)
  t1253 = extract<63:56>(v20836)
  t1254 = extract<55:48>(v20836)
  t1255 = extract<47:40>(v20836)
  t1256 = extract<39:32>(v20836)
  t1257 = extract<31:24>(v20836)
  t1258 = extract<23:16>(v20836)
  t1259 = extract<15:8>(v20836)
  t1260 = extract<63:56>(v20820)
  t1261 = extract<55:48>(v20820)
  t1262 = extract<47:40>(v20820)
  t1263 = extract<39:32>(v20820)
  t1264 = extract<31:24>(v20820)
  t1265 = extract<23:16>(v20820)
  t1266 = extract<15:8>(v20820)
  t1267 = extract<63:56>(v20822)
  t1268 = extract<55:48>(v20822)
  t1269 = extract<47:40>(v20822)
  t1270 = extract<39:32>(v20822)
  t1271 = extract<31:24>(v20822)
  t1272 = extract<23:16>(v20822)
  t1273 = extract<15:8>(v20822)
  t1274 = extract<63:56>(v20828)
  t1275 = extract<55:48>(v20828)
  t1276 = extract<47:40>(v20828)
  t1277 = extract<39:32>(v20828)
  t1278 = extract<31:24>(v20828)
  t1279 = extract<23:16>(v20828)
  t1280 = extract<15:8>(v20828)
  t1281 = extract<63:56>(v21208)
  t1282 = extract<55:48>(v21208)
  t1283 = extract<47:40>(v21208)
  t1284 = extract<39:32>(v21208)
  t1285 = extract<31:24>(v21208)
  t1286 = extract<23:16>(v21208)
  t1287 = extract<15:8>(v21208)
  t1288 = extract<63:56>(v20838)
  t1289 = extract<55:48>(v20838)
  t1290 = extract<47:40>(v20838)
  t1291 = extract<39:32>(v20838)
  t1292 = extract<31:24>(v20838)
  t1293 = extract<23:16>(v20838)
  t1294 = extract<15:8>(v20838)
  t1295 = extract<63:56>(v20842)
  t1296 = extract<55:48>(v20842)
  t1297 = extract<47:40>(v20842)
  t1298 = extract<39:32>(v20842)
  t1299 = extract<31:24>(v20842)
  t1300 = extract<23:16>(v20842)
  t1301 = extract<15:8>(v20842)
  t1302 = concat(v20899, v20900, v20901, v20902, v20903, v20904, v20905, v20906, v20880, v20881, v20882, v20883, v20884, v20885, v20886, v20887)
  t1303 = concat(v20929, v20930, v20931, v20932, v20933, v20934, v20935, v20936, v20910, v20911, v20912, v20913, v20914, v20915, v20916, v20917)
  t1304 = concat(v20970, v20971, v20972, v20973, v20974, v20975, v20976, v20977, v20959, v20960, v20961, v20962, v20963, v20964, v20965, v20966)
  t1305 = concat(v21076, v21077, v21078, v21079, v21080, v21081, v21082, v21083, v21038, v21039, v21040, v21041, v21042, v21043, v21044, v21045)
  t1306 = concat(v21288, v21289, v21290, v21291, v21292, v21293, v21294, v21295, v21277, v21278, v21279, v21280, v21281, v21282, v21283, v21284)
  t1307 = concat(v21329, v21330, v21331, v21332, v21333, v21334, v21335, v21336, v21310, v21311, v21312, v21313, v21314, v21315, v21316, v21317)
  t1308 = concat(v21389, v21390, v21391, v21392, v21393, v21394, v21395, v21396, v21370, v21371, v21372, v21373, v21374, v21375, v21376, v21377)
  t1309 = concat(v21419, v21420, v21421, v21422, v21423, v21424, v21425, v21426, v21400, v21401, v21402, v21403, v21404, v21405, v21406, v21407)
  t1310 = concat(v21430, v21431, v21432, v21433, v21434, v21435, v21436, v21437, v21411, v21412, v21413, v21414, v21415, v21416, v21417, v21418)
  t1311 = extract<63:56>(v22554)
  t1312 = extract<55:48>(v22554)
  t1313 = extract<47:40>(v22554)
  t1314 = extract<39:32>(v22554)
  t1315 = extract<31:24>(v22554)
  t1316 = extract<23:16>(v22554)
  t1317 = extract<15:8>(v22554)
  t1318 = extract<63:56>(v22546)
  t1319 = extract<55:48>(v22546)
  t1320 = extract<47:40>(v22546)
  t1321 = extract<39:32>(v22546)
  t1322 = extract<31:24>(v22546)
  t1323 = extract<23:16>(v22546)
  t1324 = extract<15:8>(v22546)
  t1325 = extract<63:56>(v22548)
  t1326 = extract<55:48>(v22548)
  t1327 = extract<47:40>(v22548)
  t1328 = extract<39:32>(v22548)
  t1329 = extract<31:24>(v22548)
  t1330 = extract<23:16>(v22548)
  t1331 = extract<15:8>(v22548)
  t1332 = extract<63:56>(v22558)
  t1333 = extract<55:48>(v22558)
  t1334 = extract<47:40>(v22558)
  t1335 = extract<39:32>(v22558)
  t1336 = extract<31:24>(v22558)
  t1337 = extract<23:16>(v22558)
  t1338 = extract<15:8>(v22558)
  t1339 = extract<63:56>(v22556)
  t1340 = extract<55:48>(v22556)
  t1341 = extract<47:40>(v22556)
  t1342 = extract<39:32>(v22556)
  t1343 = extract<31:24>(v22556)
  t1344 = extract<23:16>(v22556)
  t1345 = extract<15:8>(v22556)
  t1346 = extract<63:56>(v22544)
  t1347 = extract<55:48>(v22544)
  t1348 = extract<47:40>(v22544)
  t1349 = extract<39:32>(v22544)
  t1350 = extract<31:24>(v22544)
  t1351 = extract<23:16>(v22544)
  t1352 = extract<15:8>(v22544)
  t1353 = extract<63:56>(v22562)
  t1354 = extract<55:48>(v22562)
  t1355 = extract<47:40>(v22562)
  t1356 = extract<39:32>(v22562)
  t1357 = extract<31:24>(v22562)
  t1358 = extract<23:16>(v22562)
  t1359 = extract<15:8>(v22562)
  t1360 = extract<63:56>(v22569)
  t1361 = extract<55:48>(v22569)
  t1362 = extract<47:40>(v22569)
  t1363 = extract<39:32>(v22569)
  t1364 = extract<31:24>(v22569)
  t1365 = extract<23:16>(v22569)
  t1366 = extract<15:8>(v22569)
  t1367 = extract<63:56>(v22755)
  t1368 = extract<55:48>(v22755)
  t1369 = extract<47:40>(v22755)
  t1370 = extract<39:32>(v22755)
  t1371 = extract<31:24>(v22755)
  t1372 = extract<23:16>(v22755)
  t1373 = extract<15:8>(v22755)
  t1374 = extract<63:56>(v22757)
  t1375 = extract<55:48>(v22757)
  t1376 = extract<47:40>(v22757)
  t1377 = extract<39:32>(v22757)
  t1378 = extract<31:24>(v22757)
  t1379 = extract<23:16>(v22757)
  t1380 = extract<15:8>(v22757)
  t1381 = extract<63:56>(v22845)
  t1382 = extract<55:48>(v22845)
  t1383 = extract<47:40>(v22845)
  t1384 = extract<39:32>(v22845)
  t1385 = extract<31:24>(v22845)
  t1386 = extract<23:16>(v22845)
  t1387 = extract<15:8>(v22845)
  t1388 = extract<63:56>(v22849)
  t1389 = extract<55:48>(v22849)
  t1390 = extract<47:40>(v22849)
  t1391 = extract<39:32>(v22849)
  t1392 = extract<31:24>(v22849)
  t1393 = extract<23:16>(v22849)
  t1394 = extract<15:8>(v22849)
  t1395 = extract<63:56>(v22859)
  t1396 = extract<55:48>(v22859)
  t1397 = extract<47:40>(v22859)
  t1398 = extract<39:32>(v22859)
  t1399 = extract<31:24>(v22859)
  t1400 = extract<23:16>(v22859)
  t1401 = extract<15:8>(v22859)
  t1402 = extract<63:56>(v22889)
  t1403 = extract<55:48>(v22889)
  t1404 = extract<47:40>(v22889)
  t1405 = extract<39:32>(v22889)
  t1406 = extract<31:24>(v22889)
  t1407 = extract<23:16>(v22889)
  t1408 = extract<15:8>(v22889)
  t1409 = extract<63:56>(v22873)
  t1410 = extract<55:48>(v22873)
  t1411 = extract<47:40>(v22873)
  t1412 = extract<39:32>(v22873)
  t1413 = extract<31:24>(v22873)
  t1414 = extract<23:16>(v22873)
  t1415 = extract<15:8>(v22873)
  t1416 = extract<63:56>(v22881)
  t1417 = extract<55:48>(v22881)
  t1418 = extract<47:40>(v22881)
  t1419 = extract<39:32>(v22881)
  t1420 = extract<31:24>(v22881)
  t1421 = extract<23:16>(v22881)
  t1422 = extract<15:8>(v22881)
  t1423 = extract<63:56>(v23261)
  t1424 = extract<55:48>(v23261)
  t1425 = extract<47:40>(v23261)
  t1426 = extract<39:32>(v23261)
  t1427 = extract<31:24>(v23261)
  t1428 = extract<23:16>(v23261)
  t1429 = extract<15:8>(v23261)
  t1430 = extract<63:56>(v22891)
  t1431 = extract<55:48>(v22891)
  t1432 = extract<47:40>(v22891)
  t1433 = extract<39:32>(v22891)
  t1434 = extract<31:24>(v22891)
  t1435 = extract<23:16>(v22891)
  t1436 = extract<15:8>(v22891)
  t1437 = extract<63:56>(v22895)
  t1438 = extract<55:48>(v22895)
  t1439 = extract<47:40>(v22895)
  t1440 = extract<39:32>(v22895)
  t1441 = extract<31:24>(v22895)
  t1442 = extract<23:16>(v22895)
  t1443 = extract<15:8>(v22895)
  t1444 = concat(v22982, v22983, v22984, v22985, v22986, v22987, v22988, v22989, v22963, v22964, v22965, v22966, v22967, v22968, v22969, v22970)
  t1445 = concat(v23023, v23024, v23025, v23026, v23027, v23028, v23029, v23030, v23012, v23013, v23014, v23015, v23016, v23017, v23018, v23019)
  t1446 = concat(v23129, v23130, v23131, v23132, v23133, v23134, v23135, v23136, v23091, v23092, v23093, v23094, v23095, v23096, v23097, v23098)
  t1447 = concat(v23341, v23342, v23343, v23344, v23345, v23346, v23347, v23348, v23330, v23331, v23332, v23333, v23334, v23335, v23336, v23337)
  t1448 = concat(v23382, v23383, v23384, v23385, v23386, v23387, v23388, v23389, v23363, v23364, v23365, v23366, v23367, v23368, v23369, v23370)
  t1449 = concat(v23442, v23443, v23444, v23445, v23446, v23447, v23448, v23449, v23423, v23424, v23425, v23426, v23427, v23428, v23429, v23430)
  t1450 = concat(v23472, v23473, v23474, v23475, v23476, v23477, v23478, v23479, v23453, v23454, v23455, v23456, v23457, v23458, v23459, v23460)
  t1451 = concat(v23483, v23484, v23485, v23486, v23487, v23488, v23489, v23490, v23464, v23465, v23466, v23467, v23468, v23469, v23470, v23471)
  t1452 = extract<63:56>(v24596)
  t1453 = extract<55:48>(v24596)
  t1454 = extract<47:40>(v24596)
  t1455 = extract<39:32>(v24596)
  t1456 = extract<31:24>(v24596)
  t1457 = extract<23:16>(v24596)
  t1458 = extract<15:8>(v24596)
  t1459 = extract<63:56>(v25468)
  t1460 = extract<55:48>(v25468)
  t1461 = extract<47:40>(v25468)
  t1462 = extract<39:32>(v25468)
  t1463 = extract<31:24>(v25468)
  t1464 = extract<23:16>(v25468)
  t1465 = extract<15:8>(v25468)
  t1466 = concat(v25482, v25483, v25484, v25485, v25486, v25487, v25488, v25489, v25471, v25472, v25473, v25474, v25475, v25476, v25477, v25478)
  t1467 = extract<63:56>(v26341)
  t1468 = extract<55:48>(v26341)
  t1469 = extract<47:40>(v26341)
  t1470 = extract<39:32>(v26341)
  t1471 = extract<31:24>(v26341)
  t1472 = extract<23:16>(v26341)
  t1473 = extract<15:8>(v26341)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a6bd6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14078c160: mov rbp, rsp
    rbp = v2783;

    // 0x14078c16a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14078c176: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14078c185: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14078c18d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x14078c1b9: mov rdi, rsi
    rdi = v2866;

    // 0x14078c1c7: mov rcx, rdx
    rcx = v2805;

    // 0x14078c1ea: imul rsi, rdi
    rsi = v2912;

    // 0x14078c215: mov r9, rdi
    r9 = v2963;

    // 0x14078c262: imul rsi, r9
    rsi = v3030;

    // 0x14078c266: mov r13, r9
    r13 = v2965;

    // 0x14078c28a: mov r10, rax
    r10 = v2831;

    // 0x14078c28d: xor r10, r9
    r10 = t1;

    // 0x14078c290: imul r10, r9
    r10 = t2;

    // 0x14078c294: mov rcx, r10
    rcx = v3092;

    // 0x14078c297: shr rcx, 0x3c
    rcx = t3;

    // 0x14078c29b: mov r8, r10
    r8 = v3092;

    // 0x14078c29e: shr r8, 0x20
    r8 = t4;

    // 0x14078c2a2: shr r8, cl
    r8 = t5;

    // 0x14078c2af: mov r14, rax
    r14 = v2831;

    // 0x14078c2b2: xor r14, rbx
    r14 = t6;

    // 0x14078c2b5: imul r14, rbx
    r14 = t7;

    // 0x14078c2b9: mov rcx, r14
    rcx = v3132;

    // 0x14078c2bc: shr rcx, 0x3c
    rcx = t8;

    // 0x14078c2c0: mov rsi, r14
    rsi = v3132;

    // 0x14078c2c3: shr rsi, 0x20
    rsi = t9;

    // 0x14078c2c7: shr rsi, cl
    rsi = t10;

    // 0x14078c2ca: xor r8, r10
    r8 = t11;

    // 0x14078c2cd: imul r8, r9
    r8 = t12;

    // 0x14078c2d1: xor rsi, r14
    rsi = t13;

    // 0x14078c2d4: imul rsi, rbx
    rsi = t14;

    // 0x14078c2d8: xor r8, rsi
    r8 = t15;

    // 0x14078c2e5: add r10, r8
    r10 = t16;

    // 0x14078c2f2: mov r9, rax
    r9 = v2831;

    // 0x14078c2f5: xor r9, r8
    r9 = t17;

    // 0x14078c2f8: imul r9, r8
    r9 = t18;

    // 0x14078c2fc: mov rcx, r9
    rcx = v3211;

    // 0x14078c2ff: shr rcx, 0x3c
    rcx = t19;

    // 0x14078c303: mov rbx, r9
    rbx = v3211;

    // 0x14078c306: shr rbx, 0x20
    rbx = t20;

    // 0x14078c30a: shr rbx, cl
    rbx = t21;

    // 0x14078c30d: xor rbx, r9
    rbx = t22;

    // 0x14078c310: imul rbx, r8
    rbx = t23;

    // 0x14078c314: xor rbx, rsi
    rbx = t24;

    // 0x14078c321: xor r8, rbx
    r8 = t25;

    // 0x14078c32e: mov rbx, rax
    rbx = v2831;

    // 0x14078c331: xor rbx, r9
    rbx = t26;

    // 0x14078c334: imul rbx, r9
    rbx = t27;

    // 0x14078c338: mov rcx, rbx
    rcx = v3278;

    // 0x14078c33b: shr rcx, 0x3c
    rcx = t28;

    // 0x14078c33f: mov r14, rbx
    r14 = v3278;

    // 0x14078c342: shr r14, 0x20
    r14 = t29;

    // 0x14078c346: shr r14, cl
    r14 = t30;

    // 0x14078c349: xor r14, rbx
    r14 = t31;

    // 0x14078c34c: imul r14, r9
    r14 = t32;

    // 0x14078c350: xor r14, rsi
    r14 = t33;

    // 0x14078c35d: xor rcx, r14
    rcx = t34;

    // 0x14078c360: imul rdi, r13
    rdi = v2994;

    // 0x14078c366: or rcx, r8
    rcx = t35;

    // 0x14078c369: sete bl
    rbx = t36;

    // 0x14078c376: xor rax, r8
    rax = t37;

    // 0x14078c379: imul rax, r8
    rax = t38;

    // 0x14078c37d: mov rcx, rax
    rcx = v3363;

    // 0x14078c380: shr rcx, 0x3c
    rcx = t39;

    // 0x14078c384: mov r9, rax
    r9 = v3363;

    // 0x14078c387: shr r9, 0x20
    r9 = t40;

    // 0x14078c38b: shr r9, cl
    r9 = t41;

    // 0x14078c38e: xor r9, rax
    r9 = t42;

    // 0x14078c391: imul r9, r8
    r9 = t43;

    // 0x14078c395: xor r9, rsi
    r9 = t44;

    // 0x14078c3a8: sete r8b
    r8 = t45;

    // 0x14078c3ac: and r8d, ebx
    r8 = t46;

    // 0x14078c3af: imul r8, r10
    r8 = t47;

    // 0x14078c3d6: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x14078c3e5: mov r14, rbx
    r14 = v3474;

    // 0x14078c3e8: xor r14, rsi
    r14 = t48;

    // 0x14078c3eb: imul r14, rsi
    r14 = t49;

    // 0x14078c3ef: mov rcx, r14
    rcx = v3487;

    // 0x14078c3f2: shr rcx, 0x3c
    rcx = t50;

    // 0x14078c3f6: mov r10, r14
    r10 = v3487;

    // 0x14078c3f9: shr r10, 0x20
    r10 = t51;

    // 0x14078c3fd: shr r10, cl
    r10 = t52;

    // 0x14078c400: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14078c408: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14078c411: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14078c423: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14078c42b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14078c43a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14078c449: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14078c458: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14078c46b: xor r10, r14
    r10 = t53;

    // 0x14078c46e: imul r10, rsi
    r10 = t54;

    // 0x14078c47c: mov rdi, rbx
    rdi = v3474;

    // 0x14078c47f: xor rdi, rsi
    rdi = t55;

    // 0x14078c482: imul rdi, rsi
    rdi = t56;

    // 0x14078c486: mov rcx, rdi
    rcx = v3655;

    // 0x14078c489: shr rcx, 0x3c
    rcx = t57;

    // 0x14078c48d: mov rdx, rdi
    rdx = v3655;

    // 0x14078c490: shr rdx, 0x20
    rdx = t58;

    // 0x14078c494: shr rdx, cl
    rdx = t59;

    // 0x14078c497: xor rdx, rdi
    rdx = t60;

    // 0x14078c49a: imul rdx, rsi
    rdx = t61;

    // 0x14078c49e: xor r10, rdx
    r10 = t62;

    // 0x14078c4ab: xor rsi, r10
    rsi = t63;

    // 0x14078c4b8: mov r11, rbx
    r11 = v3474;

    // 0x14078c4bb: xor r11, r10
    r11 = t64;

    // 0x14078c4be: imul r11, r10
    r11 = t65;

    // 0x14078c4c2: mov rcx, r11
    rcx = v3722;

    // 0x14078c4c5: shr rcx, 0x3c
    rcx = t66;

    // 0x14078c4c9: mov rdi, r11
    rdi = v3722;

    // 0x14078c4cc: shr rdi, 0x20
    rdi = t67;

    // 0x14078c4d0: shr rdi, cl
    rdi = t68;

    // 0x14078c4d3: xor rdi, r11
    rdi = t69;

    // 0x14078c4d6: imul rdi, r10
    rdi = t70;

    // 0x14078c4da: xor rdi, rdx
    rdi = t71;

    // 0x14078c4e7: mov r11, rbx
    r11 = v3474;

    // 0x14078c4ee: xor r11, r10
    r11 = t72;

    // 0x14078c4f1: imul r11, r10
    r11 = t73;

    // 0x14078c4f5: mov rcx, r11
    rcx = v3791;

    // 0x14078c4f8: shr rcx, 0x3c
    rcx = t74;

    // 0x14078c4fc: mov r14, r11
    r14 = v3791;

    // 0x14078c4ff: shr r14, 0x20
    r14 = t75;

    // 0x14078c503: shr r14, cl
    r14 = t76;

    // 0x14078c510: xor rcx, rdi
    rcx = t77;

    // 0x14078c513: or rcx, rsi
    rcx = t78;

    // 0x14078c516: xor r14, r11
    r14 = t79;

    // 0x14078c519: imul r14, r10
    r14 = t80;

    // 0x14078c51d: xor r14, rdx
    r14 = t81;

    // 0x14078c52a: xor rsi, r14
    rsi = t82;

    // 0x14078c548: sub rdi, r8
    rdi = t83;

    // 0x14078c54b: add rdi, 0x38a65
    rdi = t84;

    // 0x14078c552: imul rdi, r9
    rdi = v3906;

    // 0x14078c556: or rsi, rcx
    rsi = t85;

    // 0x14078c55e: sete cl
    rcx = t86;

    // 0x14078c561: and ecx, eax
    rcx = t87;

    // 0x14078c563: mov r10, rcx
    r10 = v3930;

    // 0x14078c574: xor rbx, rax
    rbx = t88;

    // 0x14078c577: imul rbx, rax
    rbx = t89;

    // 0x14078c57b: mov rcx, rbx
    rcx = v3959;

    // 0x14078c57e: shr rcx, 0x3c
    rcx = t90;

    // 0x14078c582: mov r9, rbx
    r9 = v3959;

    // 0x14078c585: shr r9, 0x20
    r9 = t91;

    // 0x14078c589: shr r9, cl
    r9 = t92;

    // 0x14078c58c: xor r9, rbx
    r9 = t93;

    // 0x14078c58f: imul r9, rax
    r9 = t94;

    // 0x14078c593: xor r9, rdx
    r9 = t95;

    // 0x14078c59d: add rdi, r8
    rdi = t96;

    // 0x14078c5a0: mov rax, r9
    rax = v3999;

    // 0x14078c5a3: sub rax, rdi
    rax = t97;

    // 0x14078c5b0: add r11, rax
    r11 = t98;

    // 0x14078c5b3: imul r11, r10
    r11 = t99;

    // 0x14078c5c1: mov rsi, r13
    rsi = v3568;

    // 0x14078c5c4: xor rsi, rdx
    rsi = t100;

    // 0x14078c5c7: imul rsi, rdx
    rsi = t101;

    // 0x14078c5cb: mov rcx, rsi
    rcx = v4060;

    // 0x14078c5ce: shr rcx, 0x3c
    rcx = t102;

    // 0x14078c5d2: mov rax, rsi
    rax = v4060;

    // 0x14078c5d5: shr rax, 0x20
    rax = t103;

    // 0x14078c5d9: shr rax, cl
    rax = t104;

    // 0x14078c5dc: add r11, rdi
    r11 = t105;

    // 0x14078c5df: xor rax, rsi
    rax = t106;

    // 0x14078c5e2: imul rax, rdx
    rax = t107;

    // 0x14078c5f0: mov rsi, r13
    rsi = v3568;

    // 0x14078c5f3: xor rsi, rdx
    rsi = t108;

    // 0x14078c5f6: imul rsi, rdx
    rsi = t109;

    // 0x14078c5fa: mov rcx, rsi
    rcx = v4119;

    // 0x14078c5fd: shr rcx, 0x3c
    rcx = t110;

    // 0x14078c601: mov rdi, rsi
    rdi = v4119;

    // 0x14078c604: shr rdi, 0x20
    rdi = t111;

    // 0x14078c608: shr rdi, cl
    rdi = t112;

    // 0x14078c60b: xor rdi, rsi
    rdi = t113;

    // 0x14078c60e: imul rdi, rdx
    rdi = t114;

    // 0x14078c612: xor rdi, rax
    rdi = t115;

    // 0x14078c61f: xor rdx, rdi
    rdx = t116;

    // 0x14078c62c: mov r8, r13
    r8 = v3568;

    // 0x14078c62f: xor r8, rdi
    r8 = t117;

    // 0x14078c632: imul r8, rdi
    r8 = t118;

    // 0x14078c636: mov rcx, r8
    rcx = v4186;

    // 0x14078c639: shr rcx, 0x3c
    rcx = t119;

    // 0x14078c63d: mov rsi, r8
    rsi = v4186;

    // 0x14078c640: shr rsi, 0x20
    rsi = t120;

    // 0x14078c644: shr rsi, cl
    rsi = t121;

    // 0x14078c647: xor rsi, r8
    rsi = t122;

    // 0x14078c64a: imul rsi, rdi
    rsi = t123;

    // 0x14078c64e: xor rsi, rax
    rsi = t124;

    // 0x14078c65b: mov r8, r13
    r8 = v3568;

    // 0x14078c65e: xor r8, rdi
    r8 = t125;

    // 0x14078c661: imul r8, rdi
    r8 = t126;

    // 0x14078c665: mov rcx, r8
    rcx = v4244;

    // 0x14078c668: shr rcx, 0x3c
    rcx = t127;

    // 0x14078c66c: mov r10, r8
    r10 = v4244;

    // 0x14078c66f: shr r10, 0x20
    r10 = t128;

    // 0x14078c673: shr r10, cl
    r10 = t129;

    // 0x14078c680: xor rcx, rsi
    rcx = t130;

    // 0x14078c683: or rcx, rdx
    rcx = t131;

    // 0x14078c686: xor r10, r8
    r10 = t132;

    // 0x14078c689: imul r10, rdi
    r10 = t133;

    // 0x14078c68d: xor r10, rax
    r10 = t134;

    // 0x14078c69a: xor rdx, r10
    rdx = t135;

    // 0x14078c6a6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2866;

    // 0x14078c6af: mov r12, r15
    r12 = v2833;

    // 0x14078c6c0: sub r10, r11
    r10 = t136;

    // 0x14078c6cb: imul r10, rsi
    r10 = v4355;

    // 0x14078c6cf: or rdx, rcx
    rdx = t137;

    // 0x14078c6d7: sete bl
    rbx = t138;

    // 0x14078c6da: and ebx, edi
    rbx = t139;

    // 0x14078c6e6: mov rsi, r13
    rsi = v3568;

    // 0x14078c6e9: xor rsi, rdx
    rsi = t140;

    // 0x14078c6ec: imul rsi, rdx
    rsi = t141;

    // 0x14078c6f0: mov rcx, rsi
    rcx = v4410;

    // 0x14078c6f3: shr rcx, 0x3c
    rcx = t142;

    // 0x14078c6f7: mov rdi, rsi
    rdi = v4410;

    // 0x14078c6fa: shr rdi, 0x20
    rdi = t143;

    // 0x14078c6fe: shr rdi, cl
    rdi = t144;

    // 0x14078c701: xor rdi, rsi
    rdi = t145;

    // 0x14078c704: imul rdi, rdx
    rdi = t146;

    // 0x14078c708: xor rdi, rax
    rdi = t147;

    // 0x14078c70f: mov rax, rdi
    rax = v4450;

    // 0x14078c712: sub rax, r11
    rax = t148;

    // 0x14078c715: sub rax, r10
    rax = t149;

    // 0x14078c722: add r8, rax
    r8 = t150;

    // 0x14078c72f: mov rdx, r13
    rdx = v3568;

    // 0x14078c732: xor rdx, rax
    rdx = t151;

    // 0x14078c735: imul rdx, rax
    rdx = t152;

    // 0x14078c739: mov rcx, rdx
    rcx = v4507;

    // 0x14078c73c: shr rcx, 0x3c
    rcx = t153;

    // 0x14078c740: mov rdi, rdx
    rdi = v4507;

    // 0x14078c743: shr rdi, 0x20
    rdi = t154;

    // 0x14078c747: shr rdi, cl
    rdi = t155;

    // 0x14078c74a: xor rdi, rdx
    rdi = t156;

    // 0x14078c757: mov r14, r13
    r14 = v3568;

    // 0x14078c75a: xor r14, rsi
    r14 = t157;

    // 0x14078c75d: imul r14, rsi
    r14 = t158;

    // 0x14078c761: mov rcx, r14
    rcx = v4554;

    // 0x14078c764: shr rcx, 0x3c
    rcx = t159;

    // 0x14078c768: mov rdx, r14
    rdx = v4554;

    // 0x14078c76b: shr rdx, 0x20
    rdx = t160;

    // 0x14078c76f: shr rdx, cl
    rdx = t161;

    // 0x14078c772: imul rdi, rax
    rdi = t162;

    // 0x14078c776: xor rdx, r14
    rdx = t163;

    // 0x14078c779: imul rdx, rsi
    rdx = t164;

    // 0x14078c77d: xor rdx, rdi
    rdx = t165;

    // 0x14078c78a: mov rsi, r13
    rsi = v3568;

    // 0x14078c78d: xor rsi, rax
    rsi = t166;

    // 0x14078c790: imul rsi, rax
    rsi = t167;

    // 0x14078c794: mov rcx, rsi
    rcx = v4616;

    // 0x14078c797: shr rcx, 0x3c
    rcx = t168;

    // 0x14078c79b: mov r14, rsi
    r14 = v4616;

    // 0x14078c79e: shr r14, 0x20
    r14 = t169;

    // 0x14078c7a2: shr r14, cl
    r14 = t170;

    // 0x14078c7af: xor rcx, rdx
    rcx = t171;

    // 0x14078c7b2: xor r14, rsi
    r14 = t172;

    // 0x14078c7b5: imul r14, rax
    r14 = t173;

    // 0x14078c7b9: xor r14, rdi
    r14 = t174;

    // 0x14078c7c6: xor rdx, r14
    rdx = t175;

    // 0x14078c7c9: or rdx, rcx
    rdx = t176;

    // 0x14078c7d6: mov rsi, r13
    rsi = v3568;

    // 0x14078c7d9: xor rsi, rax
    rsi = t177;

    // 0x14078c7dc: imul rsi, rax
    rsi = t178;

    // 0x14078c7e0: mov rcx, rsi
    rcx = v4699;

    // 0x14078c7e3: shr rcx, 0x3c
    rcx = t179;

    // 0x14078c7e7: mov r14, rsi
    r14 = v4699;

    // 0x14078c7ea: shr r14, 0x20
    r14 = t180;

    // 0x14078c7ee: shr r14, cl
    r14 = t181;

    // 0x14078c7f1: xor r14, rsi
    r14 = t182;

    // 0x14078c7f4: imul r14, rax
    r14 = t183;

    // 0x14078c7f8: xor r14, rdi
    r14 = t184;

    // 0x14078c805: xor rcx, r14
    rcx = t185;

    // 0x14078c808: imul r8, rbx
    r8 = t186;

    // 0x14078c810: mov r15, qword ptr [rbp - 0x18]
    r15 = v2965;

    // 0x14078c81a: lea rax, [r10 + r8]
    rax = t187;

    // 0x14078c81e: add rax, r11
    rax = t188;

    // 0x14078c82b: sub rsi, rax
    rsi = t189;

    // 0x14078c836: imul rsi, r9
    rsi = v4793;

    // 0x14078c83d: or rcx, rdx
    rcx = t190;

    // 0x14078c840: sete r12b
    r12 = t191;

    // 0x14078c84e: xor r13, rdx
    r13 = t192;

    // 0x14078c851: imul r13, rdx
    r13 = t193;

    // 0x14078c855: mov rcx, r13
    rcx = v4843;

    // 0x14078c858: shr rcx, 0x3c
    rcx = t194;

    // 0x14078c85c: mov r9, r13
    r9 = v4843;

    // 0x14078c85f: shr r9, 0x20
    r9 = t195;

    // 0x14078c863: shr r9, cl
    r9 = t196;

    // 0x14078c866: and r12d, r15d
    r12 = t197;

    // 0x14078c869: xor r9, r13
    r9 = t198;

    // 0x14078c86c: imul r9, rdx
    r9 = t199;

    // 0x14078c870: xor r9, rdi
    r9 = t200;

    // 0x14078c873: sub r9, r11
    r9 = t201;

    // 0x14078c876: sub r9, r10
    r9 = t202;

    // 0x14078c879: sub r9, r8
    r9 = t203;

    // 0x14078c87c: sub r9, rsi
    r9 = t204;

    // 0x14078c889: add rcx, r9
    rcx = t205;

    // 0x14078c88c: add rax, qword ptr [rbp - 0x48]
    rax = t206;

    // 0x14078c890: add rax, rsi
    rax = t207;

    // 0x14078c89d: add rdx, rax
    rdx = t208;

    // 0x14078c8a0: imul rcx, r12
    rcx = t209;

    // 0x14078c8a4: add rdx, rcx
    rdx = t210;

    // 0x14078c8a7: mov r11, rdx
    r11 = v4970;

    // 0x14078c8b8: mov r15, qword ptr [rbp - 0x50]
    r15 = v2833;

    // 0x14078c8bf: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x14078c8c7: mov r9, qword ptr [rbp - 0x68]
    r9 = v3529;

    // 0x14078c8cb: sub r9, rcx
    r9 = t211;

    // 0x14078c8ce: mov r10, qword ptr [rbp - 0x60]
    r10 = v3474;

    // 0x14078c8d2: mov rsi, r10
    rsi = v5016;

    // 0x14078c8d5: sub rsi, rcx
    rsi = t212;

    // 0x14078c8e2: add r9, rcx
    r9 = t213;

    // 0x14078c8e5: mov dl, byte ptr [rbp - 3]
    rdx = t214;

    // 0x14078c8e8: mov r13b, byte ptr [rbp - 1]
    r13 = t215;

    // 0x14078c8ec: or dl, r13b
    rdx = t216;

    // 0x14078c8f5: or rdx, rbx
    rdx = v4392;

    // 0x14078c8f8: mov rdi, rdx
    rdi = v5058;

    // 0x14078c8fb: imul rdi, r9
    rdi = t217;

    // 0x14078c8ff: sub rsi, rdi
    rsi = t218;

    // 0x14078c902: add rsi, rcx
    rsi = t219;

    // 0x14078c912: sub r9, rdi
    r9 = t220;

    // 0x14078c915: add rdi, r14
    rdi = t221;

    // 0x14078c918: add rdi, r8
    rdi = t222;

    // 0x14078c91b: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5079;

    // 0x14078c920: mov rax, r9
    rax = v5097;

    // 0x14078c923: sub rax, rsi
    rax = t223;

    // 0x14078c926: add rdi, rsi
    rdi = t224;

    // 0x14078c929: imul rax, r12
    rax = t225;

    // 0x14078c92d: add rdi, rax
    rdi = t226;

    // 0x14078c930: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x14078c95b: mov ebx, r13d
    rbx = t227;

    // 0x14078c95e: or bl, byte ptr [rbp - 4]
    rbx = t228;

    // 0x14078c961: mov r13, qword ptr [rbp - 0x80]
    r13 = v3542;

    // 0x14078c965: mov rcx, r10
    rcx = v5016;

    // 0x14078c968: sub r13, r10
    r13 = t229;

    // 0x14078c96f: and r15d, edx
    r15 = t230;

    // 0x14078c972: mov rbx, rdx
    rbx = v5058;

    // 0x14078c97d: or r9, qword ptr [rbp - 0x20]
    r9 = v3930;

    // 0x14078c981: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3555;

    // 0x14078c985: imul r9, rdx
    r9 = t231;

    // 0x14078c9a9: imul r8, r9
    r8 = t232;

    // 0x14078c9ad: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x14078c9b8: add r14, r8
    r14 = t233;

    // 0x14078c9bb: imul r14, qword ptr [rbp - 0x28]
    r14 = v5291;

    // 0x14078c9c0: sub r8, r14
    r8 = t234;

    // 0x14078c9c3: add rsi, r8
    rsi = t235;

    // 0x14078c9c6: add rsi, rdi
    rsi = t236;

    // 0x14078c9c9: sub rdi, rcx
    rdi = t237;

    // 0x14078c9cc: mov rax, r13
    rax = v5221;

    // 0x14078c9cf: imul rbx, r13
    rbx = t238;

    // 0x14078c9d3: lea r13, [rbx + rcx]
    r13 = t239;

    // 0x14078c9d7: add rdi, rdx
    rdi = t240;

    // 0x14078c9da: sub rdi, rbx
    rdi = t241;

    // 0x14078c9dd: sub rax, rbx
    rax = t242;

    // 0x14078c9e0: mov r11, qword ptr [rbp - 0x10]
    r11 = v4801;

    // 0x14078c9e4: imul rdi, r11
    rdi = v5351;

    // 0x14078c9e8: add r13, rdi
    r13 = t243;

    // 0x14078c9eb: sub rax, rdi
    rax = t244;

    // 0x14078c9ee: mov rbx, r12
    rbx = v4873;

    // 0x14078c9f1: imul rax, r12
    rax = t245;

    // 0x14078c9f5: add rax, r13
    rax = t246;

    // 0x14078c9f8: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x14078ca01: mov r13, qword ptr [rbp - 0x38]
    r13 = v3555;

    // 0x14078ca05: mov rdi, r13
    rdi = v5416;

    // 0x14078ca20: imul r9, rcx
    r9 = t247;

    // 0x14078ca24: add r9, rdi
    r9 = t248;

    // 0x14078ca27: add r9, r14
    r9 = t249;

    // 0x14078ca3e: mov rdx, r13
    rdx = v5416;

    // 0x14078ca4f: add rcx, r8
    rcx = t250;

    // 0x14078ca52: add rdx, r8
    rdx = t251;

    // 0x14078ca55: mov r13, qword ptr [rbp - 0x58]
    r13 = v4392;

    // 0x14078ca59: imul rcx, r13
    rcx = t252;

    // 0x14078ca5d: add r9, rcx
    r9 = t253;

    // 0x14078ca60: sub rsi, rcx
    rsi = t254;

    // 0x14078ca63: sub rdx, rcx
    rdx = t255;

    // 0x14078ca66: imul rsi, r11
    rsi = v5508;

    // 0x14078ca6a: add r9, rsi
    r9 = t256;

    // 0x14078ca6d: sub rdx, rsi
    rdx = t257;

    // 0x14078ca70: imul rdx, rbx
    rdx = t258;

    // 0x14078ca74: mov r14, rbx
    r14 = v5389;

    // 0x14078ca77: add rdx, r9
    rdx = t259;

    // 0x14078ca7f: mov rdx, r11
    rdx = v5367;

    // 0x14078ca82: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4363;

    // 0x14078ca89: mov r9, qword ptr [rbp - 0x78]
    r9 = v3883;

    // 0x14078ca90: mov rcx, r9
    rcx = v5580;

    // 0x14078ca9d: imul r9, rax
    r9 = v5591;

    // 0x14078caae: mov r10, qword ptr [rbp - 0x20]
    r10 = v3930;

    // 0x14078cab2: imul rdi, r10
    rdi = t260;

    // 0x14078cab6: sub r9, rdi
    r9 = t261;

    // 0x14078cac3: add r8, r9
    r8 = t262;

    // 0x14078cac6: imul r8, rsi
    r8 = v5623;

    // 0x14078cad4: imul rcx, rbx
    rcx = v5635;

    // 0x14078cad8: sub r9, r8
    r9 = t263;

    // 0x14078cadb: add rbx, r9
    rbx = t264;

    // 0x14078cade: imul rbx, r13
    rbx = t265;

    // 0x14078cae2: sub r9, rbx
    r9 = t266;

    // 0x14078caef: add rax, r9
    rax = t267;

    // 0x14078caf2: imul rax, r11
    rax = v5671;

    // 0x14078caf6: sub r9, rax
    r9 = t268;

    // 0x14078caf9: mov r11, r9
    r11 = v5683;

    // 0x14078cb06: add r9, r11
    r9 = t269;

    // 0x14078cb09: or rdx, r10
    rdx = t270;

    // 0x14078cb0c: mov r11, r10
    r11 = v5607;

    // 0x14078cb0f: and r15d, 1
    r15 = t271;

    // 0x14078cb13: or r15d, r14d
    r15 = t272;

    // 0x14078cb16: imul r9, r14
    r9 = t273;

    // 0x14078cb1a: or r14, r13
    r14 = t274;

    // 0x14078cb1d: or r14, rdx
    r14 = t275;

    // 0x14078cb20: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3570;

    // 0x14078cb27: mov r10, qword ptr [rbp - 0x90]
    r10 = v3609;

    // 0x14078cb2e: sub rdx, r10
    rdx = t276;

    // 0x14078cb31: imul r14, rdx
    r14 = t277;

    // 0x14078cb35: add r14, r10
    r14 = t278;

    // 0x14078cb40: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3583;

    // 0x14078cb47: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3596;

    // 0x14078cb4e: sub r10, rdx
    r10 = t279;

    // 0x14078cb51: imul r15, r10
    r15 = t280;

    // 0x14078cb55: add r15, rdx
    r15 = t281;

    // 0x14078cb6a: add rdx, qword ptr [rbp - 0x88]
    rdx = t282;

    // 0x14078cb71: imul rdx, r11
    rdx = t283;

    // 0x14078cb75: mov r10, qword ptr [rbp - 0x70]
    r10 = v4450;

    // 0x14078cb79: sub r10, rdx
    r10 = t284;

    // 0x14078cb86: add rsi, r10
    rsi = t285;

    // 0x14078cb89: imul rsi, r13
    rsi = t286;

    // 0x14078cb8d: add rdx, qword ptr [rbp - 0x48]
    rdx = t287;

    // 0x14078cb9b: add r10, rdx
    r10 = t288;

    // 0x14078cb9e: add r10, rsi
    r10 = t289;

    // 0x14078cbb0: add rcx, rdi
    rcx = t290;

    // 0x14078cbb3: add rcx, r8
    rcx = t291;

    // 0x14078cbb6: add rcx, rbx
    rcx = t292;

    // 0x14078cbb9: add rcx, rax
    rcx = t293;

    // 0x14078cbbc: add rcx, r9
    rcx = t294;

    // 0x14078cbc9: add rax, rcx
    rax = t295;

    // 0x14078cbcc: add rax, qword ptr [rbp - 0x18]
    rax = t296;

    // 0x14078cbd7: pop rbp
    rbp = v2057;

    // 0x140440afc: mov rsp, r12
    rsp = v5403;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5147;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5395;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5550;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5762;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5797;

    // 0x14038d2f8: pop rax
    rax = v6015;

    // 0x14038d313: pop rax
    rax = v6283;

    // 0x14038d3d5: pop rbx
    rbx = v6033;

    // 0x14038d3d6: pop rax
    rax = v6330;

    // 0x142ae1af1: mov rax, qword ptr [r12 + 0xb8]
    rax = v6392;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6708;

    // 0x14038efcd: mov rsp, r12
    rsp = v6675;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;
    zmm0 = t302;
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;
    zmm0 = t306;

    // 0x14038f004: mov r12, rsp
    r12 = v6748;

    // 0x14153a741: mov rcx, qword ptr [r12 + 0x28]
    rcx = v5989;

    // 0x14153a746: mov rdx, qword ptr [r12 + 0x48]
    rdx = v5995;

    // 0x14153a74b: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6003;

    // 0x14153a763: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6019;

    // 0x14153a76b: mov r9, qword ptr [r12 + 0x148]
    r9 = v6405;

    // 0x14153a773: mov r10, qword ptr [r12 + 0x150]
    r10 = v6035;

    // 0x14153a785: xor r11, qword ptr [r12]
    r11 = t307;

    // 0x14153a789: mov rbx, qword ptr [r12 + 0x168]
    rbx = v6039;

    // 0x142693db1: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v7870;

    // 0x142693dc1: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v7894;

    // 0x142693dc9: mov rdi, qword ptr [r12 + 0x148]
    rdi = v7760;

    // 0x142693dd1: mov r8, qword ptr [r12 + 0x150]
    r8 = v7767;

    // 0x1403d09ab: mov rsp, r12
    rsp = v7723;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v7945;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v7953;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v5993;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v7742;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v7951;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v7824;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6017;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7894;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6025;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7760;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7767;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v7955;

    // 0x14038d2f8: pop rax
    rax = v8069;

    // 0x14038d313: pop rax
    rax = v8337;

    // 0x14038d3d5: pop rbx
    rbx = v8087;

    // 0x14038d3d6: pop rax
    rax = v8384;

    // 0x141a7295e: mov rax, qword ptr [r12 + 0xb8]
    rax = v8446;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8762;

    // 0x14038efcd: mov rsp, r12
    rsp = v8729;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x14038f004: mov r12, rsp
    r12 = v8802;

    // 0x1401136c2: mov rax, qword ptr [r12 + 0x80]
    rax = v8057;

    // 0x1403ddef5: mov rbp, qword ptr [r12 + 0x190]
    rbp = v9854;

    // 0x141532d42: mov rcx, qword ptr [r12 + 0x190]
    rcx = v9878;

    // 0x14044706c: mov rbp, qword ptr [r12 + 0x190]
    rbp = v9919;

    // 0x14044707c: mov cr8, rax
    cr8 = v9943;

    // 0x14022292f: mov rbp, rsp
    rbp = v9985;

    // 0x14022293c: mov r8, qword ptr [r12]
    r8 = v9949;

    // 0x140222970: mov rax, qword ptr [r12 + 0x168]
    rax = v8093;

    // 0x14022299c: mov r10, r9
    r10 = v10048;

    // 0x14022299f: cmovne r10, rcx
    r10 = v10111;

    // 0x1402229ab: cmove r10, rcx
    r10 = v10127;

    // 0x1402229b6: cmovne r10, r9
    r10 = v10143;

    // 0x1402229c4: mov r9, r8
    r9 = v10009;

    // 0x1402229c7: mov r13, rdx
    r13 = v10007;

    // 0x1402229ce: cmovne r9, rdx
    r9 = v10007;

    // 0x1402229d4: cmove r13, r9
    r13 = v10178;

    // 0x1402229de: cmove r14, r10
    r14 = v10203;

    // 0x1402229e6: cmovb r13, r9
    r13 = v10191;

    // 0x1402229ea: cmovb r14, r10
    r14 = v10161;

    // 0x1402229f9: cmovae r11, rdx
    r11 = v10219;

    // 0x140222a05: cmovne r11, r8
    r11 = v10232;

    // 0x140222a0b: cmove r14, r10
    r14 = v10217;

    // 0x140222a11: cmove r14, rcx
    r14 = v10244;

    // 0x140222a17: cmovne r14, rcx
    r14 = v10111;

    // 0x140222a1d: cmove r11, r8
    r11 = v10234;

    // 0x140222a28: mov r10, r15
    r10 = v10061;

    // 0x140222a32: or rcx, r10
    rcx = v10277;

    // 0x140222a3b: cmove rdx, rcx
    rdx = v10303;

    // 0x140222a41: cmove r11, r8
    r11 = v10273;

    // 0x140222a47: cmove r11, r8
    r11 = v10315;

    // 0x140222a52: or rcx, r10
    rcx = v10329;

    // 0x140222a57: cmovne rcx, rdx
    rcx = v10305;

    // 0x140222a63: cmovne r11, rdx
    r11 = v10355;

    // 0x140222a69: cmove r14, qword ptr [rbp - 0x10]
    r14 = v10263;

    // 0x140222a6e: cmove r11, r8
    r11 = v10357;

    // 0x140222a72: cmove r13, r9
    r13 = v10215;

    // 0x140222a76: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10067;

    // 0x140222a82: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10009;

    // 0x140222a94: cmovne r10, r8
    r10 = v10403;

    // 0x140222a9a: cmovne r10, r8
    r10 = v10401;

    // 0x140222aa0: cmove r13, r9
    r13 = v10371;

    // 0x140222aa6: cmovne r13, r9
    r13 = v10191;

    // 0x140222ab2: mov rdi, rbx
    rdi = v10373;

    // 0x140222ac4: mov r10, qword ptr [rbp - 0x30]
    r10 = v10022;

    // 0x140222ad2: mov r8, r10
    r8 = v10473;

    // 0x140222add: or r8, rsi
    r8 = v10500;

    // 0x140222ae4: cmove r8, r10
    r8 = v10502;

    // 0x140222ae8: cmovne rcx, r15
    rcx = v10061;

    // 0x140222aef: cmovne r13, qword ptr [rbp - 0x28]
    r13 = v10434;

    // 0x140222af8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10091;

    // 0x140222b09: cmove rdx, r14
    rdx = v10367;

    // 0x140222b1d: cmove rax, rdi
    rax = v10448;

    // 0x140222b31: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10035;

    // 0x140222b49: cmovne r11, rax
    r11 = v10369;

    // 0x140222b54: pop rbp
    rbp = v9941;

    // 0x1403f12d2: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10606;

    // 0x1403f12da: mov rax, qword ptr [r12]
    rax = v10528;

    // 0x1403f12de: mov cr8, rax
    cr8 = v10645;

    // 0x1417ff79c: mov rax, qword ptr [r12 + 0xa0]
    rax = v9835;

    // 0x1417ff7b4: mov rax, qword ptr [rax + 0x28]
    rax = v9794;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v10690;

    // 0x14038d534: mov rsp, r12
    rsp = v9775;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t316;
    zmm0 = t315;
    zmm0 = t314;
    zmm0 = t313;
    zmm0 = t312;
    zmm0 = t311;
    zmm0 = t309;

    // 0x14038d56b: mov r12, rsp
    r12 = v11511;

    // 0x140214e5c: mov rax, qword ptr [r12 + 0x190]
    rax = v10666;

    // 0x1403ab33b: mov rsp, r12
    rsp = v11520;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v8047;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11539;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8071;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8079;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8459;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8089;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8093;

    // 0x14038d2f8: pop rax
    rax = v11609;

    // 0x14038d313: pop rax
    rax = v11866;

    // 0x14038d3d5: pop rbx
    rbx = v11627;

    // 0x14038d3d6: pop rax
    rax = v11913;

    // 0x141e911e7: mov rbp, rsp
    rbp = v12278;

    // 0x141e911ee: mov rdx, qword ptr [r12 + 0x48]
    rdx = v11589;

    // 0x141e911f3: mov r9, qword ptr [r12 + 0x80]
    r9 = v11597;

    // 0x141e911fb: mov r8, qword ptr [r12 + 0xa0]
    r8 = v11900;

    // 0x141e91203: mov r11, qword ptr [r12 + 0xb8]
    r11 = v11975;

    // 0x141e9120b: mov rax, qword ptr [r12 + 0xe8]
    rax = v11991;

    // 0x141e91213: mov rcx, qword ptr [r12 + 0x148]
    rcx = v11988;

    // 0x141e9121f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v11629;

    // 0x141e9122f: lea r10, [r9 + 4]
    r10 = t317;

    // 0x141e9123b: lea r15, [r9 + rdx*2]
    r15 = v12302;

    // 0x141e9123f: cmove r15, r10
    r15 = v12338;

    // 0x141e91257: cmove rdi, r10
    rdi = v12380;

    // 0x141e9125e: mov rcx, rdi
    rcx = v12384;

    // 0x141e91261: cmove rcx, rax
    rcx = v12308;

    // 0x141e91269: mov rax, r10
    rax = v12380;

    // 0x141e9126c: cmove rax, r9
    rax = v12302;

    // 0x141e91270: sete r13b
    r13 = t318;

    // 0x141e91284: sete al
    rax = t319;

    // 0x141e91287: or al, r13b
    rax = t320;

    // 0x141e912c4: lea rax, [r9 + 6]
    rax = t321;

    // 0x141e912c8: cmove rax, r10
    rax = v12509;

    // 0x141e912cf: cmove rcx, r10
    rcx = v12443;

    // 0x141e912d3: cmove rsi, r10
    rsi = v12445;

    // 0x141e912d7: cmove rdi, r10
    rdi = v12447;

    // 0x141e912db: cmove r13, r10
    r13 = v12449;

    // 0x141e912df: cmove r15, r10
    r15 = v12451;

    // 0x141e912e3: cmove r8, r10
    r8 = v12453;

    // 0x141e912ee: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12310;

    // 0x141e912f2: cmovne rcx, qword ptr [rsi]
    rcx = v7754;

    // 0x141e912f6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12323;

    // 0x141e912fa: cmovne rsi, qword ptr [rdi]
    rsi = v7756;

    // 0x141e912fe: cmovne r9, qword ptr [r13]
    r9 = v7746;

    // 0x141e91303: cmovne rdx, qword ptr [r15]
    rdx = v7744;

    // 0x141e91307: mov rax, qword ptr [r8]
    rax = v7752;

    // 0x141e91317: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12388;

    // 0x141e91347: mov rax, qword ptr [rbp - 8]
    rax = v12468;

    // 0x141e91353: cmove r11, qword ptr [rbp - 0x18]
    r11 = v12494;

    // 0x141e9135c: pop rbp
    rbp = v11619;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v12633;

    // 0x14038d534: mov rsp, r12
    rsp = v12258;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t322;
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;

    // 0x14038d56b: mov r12, rsp
    r12 = v13466;

    // 0x14021f2f4: mov rax, qword ptr [r12 + 0x190]
    rax = v12552;

    // 0x140498e2a: mov rsp, r12
    rsp = v13475;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v11587;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12550;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12548;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11611;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13494;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11619;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12542;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12546;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11633;

    // 0x14038d0ae: pop rax
    rax = v13564;

    // 0x14038d0c9: pop rax
    rax = v13821;

    // 0x14038d18b: pop rbx
    rbx = v13582;

    // 0x14038d18c: pop rax
    rax = v13868;

    // 0x1401bd02e: mov rax, qword ptr [r12]
    rax = v14217;

    // 0x14217e86a: mov rbp, rsp
    rbp = v14310;

    // 0x14217e874: mov r11, qword ptr [r12 + 0x100]
    r11 = v13568;

    // 0x14217e87c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v14271;

    // 0x14217e888: mov rcx, rdx
    rcx = v14336;

    // 0x14217e88b: mov r13, rdx
    r13 = v14336;

    // 0x14217e88e: sub rcx, r11
    rcx = t330;

    // 0x14217e8cc: mov r9, rsi
    r9 = v14400;

    // 0x14217e8f4: mov rax, rdi
    rax = v14334;

    // 0x14217e8fd: mov r10, r9
    r10 = v14402;

    // 0x14217e900: or rdx, r14
    rdx = v14367;

    // 0x14217e931: mov r8, rdx
    r8 = v14464;

    // 0x14217e938: mov r9, qword ptr [r12]
    r9 = v14250;

    // 0x14217e943: mov r9, qword ptr [r12 + 8]
    r9 = v13532;

    // 0x14217e94f: mov r9, qword ptr [r12 + 0x30]
    r9 = v13538;

    // 0x14217e95b: mov rbx, qword ptr [r12 + 0x48]
    rbx = v13542;

    // 0x14217e960: mov r9, qword ptr [r12 + 0x50]
    r9 = v13544;

    // 0x14217e96c: mov r9, qword ptr [r12 + 0x88]
    r9 = v13552;

    // 0x14217e97b: mov rax, qword ptr [r12 + 0xa8]
    rax = v13855;

    // 0x14217e987: mov r9, qword ptr [r12 + 0xc0]
    r9 = v13930;

    // 0x14217e996: mov r9, qword ptr [r12 + 0xf0]
    r9 = v13946;

    // 0x14217e9a5: mov r9, qword ptr [r12 + 0xf8]
    r9 = v13566;

    // 0x14217e9b4: mov r9, qword ptr [r12 + 0x120]
    r9 = v13574;

    // 0x14217e9c3: mov r9, qword ptr [r12 + 0x150]
    r9 = v13943;

    // 0x14217e9d2: mov r9, qword ptr [r12 + 0x158]
    r9 = v13584;

    // 0x14217e9e1: mov r9, qword ptr [r12 + 0x170]
    r9 = v13588;

    // 0x14217e9f4: sub rcx, rdi
    rcx = t331;

    // 0x14217ea01: add rcx, rax
    rcx = t332;

    // 0x14217ea04: mov r9, rcx
    r9 = v14707;

    // 0x14217ea07: mov r15, r10
    r15 = v14462;

    // 0x14217ea0e: imul r9, r10
    r9 = v14715;

    // 0x14217ea12: mov r10, rsi
    r10 = v14510;

    // 0x14217ea15: sub r10, r9
    r10 = t333;

    // 0x14217ea18: sub rcx, r9
    rcx = t334;

    // 0x14217ea2c: add r11, rax
    r11 = t335;

    // 0x14217ea2f: add r11, r9
    r11 = t336;

    // 0x14217ea32: mov rax, qword ptr [rbp - 0x30]
    rax = v14421;

    // 0x14217ea36: imul r10, rax
    r10 = v14736;

    // 0x14217ea3a: sub rcx, r10
    rcx = t337;

    // 0x14217ea3d: add r11, r10
    r11 = t338;

    // 0x14217ea40: mov r9, r13
    r9 = v14340;

    // 0x14217ea43: sub r9, rbx
    r9 = t339;

    // 0x14217ea62: sub r9, rdi
    r9 = t340;

    // 0x14217ea6f: add r9, rcx
    r9 = t341;

    // 0x14217ea72: mov rcx, r9
    rcx = v14865;

    // 0x14217ea75: imul rcx, r15
    rcx = v14873;

    // 0x14217ea79: sub rsi, rcx
    rsi = t342;

    // 0x14217ea7c: sub r9, rcx
    r9 = t343;

    // 0x14217ea7f: mov rdx, qword ptr [rbp - 8]
    rdx = v14754;

    // 0x14217ea83: add rdx, rbx
    rdx = t344;

    // 0x14217ea86: add rcx, rdx
    rcx = t345;

    // 0x14217ea89: imul rsi, rax
    rsi = v14879;

    // 0x14217ea8d: sub r9, rsi
    r9 = t346;

    // 0x14217ea90: add rcx, rsi
    rcx = t347;

    // 0x14217eabc: mov r12, rax
    r12 = v14959;

    // 0x14217eac3: mov rdx, r12
    rdx = v14974;

    // 0x14217eaf2: mov r14, r10
    r14 = v14825;

    // 0x14217eafc: mov r11, r8
    r11 = v14695;

    // 0x14217eb09: mov r9, rsi
    r9 = v15041;

    // 0x14217eb20: mov r8, rsi
    r8 = v15102;

    // 0x14217eba1: or r14, r11
    r14 = v15322;

    // 0x14217ebae: mov rdi, r14
    rdi = v15329;

    // 0x14217ebb8: mov rcx, rdi
    rcx = v15347;

    // 0x14217ebbf: mov rax, rdi
    rax = v15347;

    // 0x14217ebd3: mov r15, r14
    r15 = v15329;

    // 0x14217ebdd: mov rcx, r15
    rcx = v15387;

    // 0x14217ebe4: mov rdx, r15
    rdx = v15387;

    // 0x14217ebff: mov r9, rdx
    r9 = v15434;

    // 0x14217ec19: mov rsi, r14
    rsi = v15329;

    // 0x14217ec23: mov rcx, rsi
    rcx = v15467;

    // 0x14217ec2a: mov rdi, rsi
    rdi = v15467;

    // 0x14217ec61: mov rsi, r14
    rsi = v15329;

    // 0x14217ec6b: mov rcx, rsi
    rcx = v15561;

    // 0x14217ec72: mov rdi, rsi
    rdi = v15561;

    // 0x14217eca1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14994;

    // 0x14217ecb7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14451;

    // 0x14217ecbe: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14941;

    // 0x14217ecc2: lea r13, [rsi + rdx]
    r13 = v15668;

    // 0x14217ecf3: imul rsi, qword ptr [rbp - 0x18]
    rsi = v15682;

    // 0x14217ed16: or rbx, r11
    rbx = v15761;

    // 0x14217ed23: mov r8, rbx
    r8 = v15768;

    // 0x14217ed2d: mov rcx, r8
    rcx = v15786;

    // 0x14217ed34: mov r10, r8
    r10 = v15786;

    // 0x14217ed45: mov r11, r10
    r11 = v15822;

    // 0x14217ed52: mov r8, rbx
    r8 = v15768;

    // 0x14217ed5c: mov rcx, r8
    rcx = v15839;

    // 0x14217ed63: mov r10, r8
    r10 = v15839;

    // 0x14217ed77: mov r15, r11
    r15 = v15826;

    // 0x14217ed91: mov r10, rbx
    r10 = v15768;

    // 0x14217eda2: mov rcx, r10
    rcx = v15919;

    // 0x14217eda9: mov r11, r10
    r11 = v15919;

    // 0x14217ede7: mov rcx, rbx
    rcx = v16011;

    // 0x14217edee: mov r11, rbx
    r11 = v16011;

    // 0x14217ee2b: add rcx, rdi
    rcx = v16094;

    // 0x14217ee41: mov r8, qword ptr [rbp - 0x50]
    r8 = v14591;

    // 0x14217ee45: mov rdx, r8
    rdx = v16130;

    // 0x14217ee5d: mov r11, qword ptr [rbp - 0x48]
    r11 = v14451;

    // 0x14217ee67: mov rax, qword ptr [rbp - 0x30]
    rax = v14421;

    // 0x14217ee6b: imul rcx, rax
    rcx = v16120;

    // 0x14217ee82: mov r12, qword ptr [rbp - 0x28]
    r12 = v14941;

    // 0x14217ee89: mov r10, r8
    r10 = v16130;

    // 0x14217ee8c: add r12, qword ptr [rbp - 0x10]
    r12 = v16210;

    // 0x14217ee96: mov rbx, qword ptr [rbp - 0x38]
    rbx = v14367;

    // 0x14217ee9e: add r12, rdi
    r12 = v16236;

    // 0x14217eecb: mov r15, qword ptr [rbp - 0x18]
    r15 = v14462;

    // 0x14217eecf: imul rcx, r15
    rcx = v16286;

    // 0x14217eef3: imul rsi, rax
    rsi = v16327;

    // 0x14217ef07: mov r8, qword ptr [rbp - 0xd8]
    r8 = v14604;

    // 0x14217ef38: add rdx, rdi
    rdx = v16402;

    // 0x14217ef49: mov rdx, r10
    rdx = v16218;

    // 0x14217ef73: mov r10, qword ptr [rbp - 0x20]
    r10 = v15622;

    // 0x14217ef7f: mov rcx, r12
    rcx = v16480;

    // 0x14217ef85: mov rdi, rcx
    rdi = v16484;

    // 0x14217ef88: sub rdi, rsi
    rdi = v16492;

    // 0x14217ef8b: add rsi, rbx
    rsi = v16437;

    // 0x14217ef8e: imul rdi, r15
    rdi = v16494;

    // 0x14217ef96: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v14656;

    // 0x14217ef9d: sub rsi, rbx
    rsi = t348;

    // 0x14217efa0: mov rax, qword ptr [rbp - 8]
    rax = v14754;

    // 0x14217efa4: add rax, rsi
    rax = t349;

    // 0x14217efab: mov r8, rcx
    r8 = v16484;

    // 0x14217efae: sub r8, rax
    r8 = v16540;

    // 0x14217efb1: add rax, rbx
    rax = v16437;

    // 0x14217efb4: imul r8, r15
    r8 = v16542;

    // 0x14217efda: mov rax, r10
    rax = v16474;

    // 0x14217efe1: mov rdi, rcx
    rdi = v16484;

    // 0x14217efe4: sub rdi, r8
    rdi = v16600;

    // 0x14217efe7: add r8, rbx
    r8 = v16437;

    // 0x14217efea: imul rdi, r15
    rdi = v16602;

    // 0x14217eff2: mov r8, r10
    r8 = v16474;

    // 0x14217eff9: mov r10, rcx
    r10 = v16484;

    // 0x14217effc: sub r10, r8
    r10 = v16630;

    // 0x14217efff: add r8, rbx
    r8 = v16437;

    // 0x14217f002: imul r10, r15
    r10 = v16632;

    // 0x14217f02b: mov rdi, rcx
    rdi = v16484;

    // 0x14217f02e: sub rdi, rdx
    rdi = v16690;

    // 0x14217f031: add rdx, rbx
    rdx = v16437;

    // 0x14217f034: imul rdi, r15
    rdi = v16692;

    // 0x14217f048: add rdi, rsi
    rdi = t350;

    // 0x14217f055: add rsi, rdi
    rsi = t351;

    // 0x14217f05c: add rbx, rsi
    rbx = v16437;

    // 0x14217f05f: sub rcx, rsi
    rcx = v16484;

    // 0x14217f062: imul rcx, r15
    rcx = v16753;

    // 0x14217f105: mov r8, rdi
    r8 = v16875;

    // 0x14217f13c: mov r10, rdi
    r10 = v16915;

    // 0x14217f15c: mov r12, r8
    r12 = v16984;

    // 0x14217f177: mov rcx, r14
    rcx = v17022;

    // 0x14217f17e: mov r8, r14
    r8 = v17022;

    // 0x14217f1a8: mov rax, qword ptr [rbp - 0xc8]
    rax = v14825;

    // 0x14217f1af: mov r9, rax
    r9 = v17101;

    // 0x14217f1b9: mov rcx, r9
    rcx = v17112;

    // 0x14217f1c0: mov rdi, r9
    rdi = v17112;

    // 0x14217f1d4: mov r11, rax
    r11 = v17101;

    // 0x14217f1d7: mov r14, rax
    r14 = v17101;

    // 0x14217f1e1: mov rcx, r11
    rcx = v17154;

    // 0x14217f1e8: mov rax, r11
    rax = v17154;

    // 0x14217f21a: mov r9, r14
    r9 = v17145;

    // 0x14217f224: mov rcx, r9
    rcx = v17232;

    // 0x14217f22b: mov r10, r9
    r10 = v17232;

    // 0x14217f256: mov r10, r14
    r10 = v17145;

    // 0x14217f260: mov rcx, r10
    rcx = v17299;

    // 0x14217f267: mov r11, r10
    r11 = v17299;

    // 0x14217f28b: mov r8, qword ptr [rbp - 0x38]
    r8 = v14367;

    // 0x14217f2c6: mov rsi, rax
    rsi = v17368;

    // 0x14217f2e2: mov r12, qword ptr [rbp - 0x48]
    r12 = v14451;

    // 0x14217f309: add rdx, rax
    rdx = v17476;

    // 0x14217f313: mov rax, qword ptr [rbp - 8]
    rax = v16994;

    // 0x14217f31f: mov rax, qword ptr [rbp - 0x10]
    rax = v17051;

    // 0x14217f344: mov r14, rdx
    r14 = v17576;

    // 0x14217f355: mov r8, qword ptr [rbp - 0x98]
    r8 = v14617;

    // 0x14217f35c: mov rdx, r8
    rdx = v17598;

    // 0x14217f35f: xor rdx, rdi
    rdx = v17596;

    // 0x14217f366: mov rcx, rdx
    rcx = v17609;

    // 0x14217f36d: mov rsi, rdx
    rsi = v17609;

    // 0x14217f384: mov r10, r8
    r10 = v17598;

    // 0x14217f387: xor r10, r9
    r10 = v17645;

    // 0x14217f38e: mov rcx, r10
    rcx = v17656;

    // 0x14217f395: mov rdx, r10
    rdx = v17656;

    // 0x14217f3b7: mov r9, r8
    r9 = v17598;

    // 0x14217f3ba: xor r9, rdi
    r9 = v17707;

    // 0x14217f3c1: mov rcx, r9
    rcx = v17718;

    // 0x14217f3c8: mov r10, r9
    r10 = v17718;

    // 0x14217f3df: mov rbx, rcx
    rbx = v17749;

    // 0x14217f40e: mov r15, r12
    r15 = v17446;

    // 0x14217f411: mov r12, qword ptr [rbp - 0x18]
    r12 = v14462;

    // 0x14217f426: sub rsi, rax
    rsi = v17835;

    // 0x14217f429: imul rsi, rcx
    rsi = v17837;

    // 0x14217f42d: mov rcx, rbx
    rcx = v17756;

    // 0x14217f440: mov r9, r8
    r9 = v17598;

    // 0x14217f443: mov r14, r8
    r14 = v17598;

    // 0x14217f446: xor r9, rdi
    r9 = v17860;

    // 0x14217f44d: mov rcx, r9
    rcx = v17873;

    // 0x14217f454: mov r10, r9
    r10 = v17873;

    // 0x14217f465: mov r8, r12
    r8 = v17815;

    // 0x14217f491: mov r8, rdi
    r8 = v17955;

    // 0x14217f4a2: mov r9, r14
    r9 = v17864;

    // 0x14217f4a5: xor r9, rdi
    r9 = v17975;

    // 0x14217f4ac: mov rcx, r9
    rcx = v17986;

    // 0x14217f4b3: mov r10, r9
    r10 = v17986;

    // 0x14217f4c7: add rsi, rax
    rsi = v17845;

    // 0x14217f4de: add r13, rsi
    r13 = v18033;

    // 0x14217f4eb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v14695;

    // 0x14217f4f2: mov rsi, r8
    rsi = v18073;

    // 0x14217f4f5: xor rsi, rdx
    rsi = v18071;

    // 0x14217f4fc: mov rcx, rsi
    rcx = v18084;

    // 0x14217f503: mov rax, rsi
    rax = v18084;

    // 0x14217f517: mov r9, r8
    r9 = v18073;

    // 0x14217f51a: xor r9, rdi
    r9 = v18113;

    // 0x14217f521: mov rcx, r9
    rcx = v18124;

    // 0x14217f528: mov r10, r9
    r10 = v18124;

    // 0x14217f55a: mov rdi, r8
    rdi = v18073;

    // 0x14217f55d: xor rdi, rsi
    rdi = v18191;

    // 0x14217f564: mov rcx, rdi
    rcx = v18202;

    // 0x14217f56b: mov r9, rdi
    r9 = v18202;

    // 0x14217f596: mov r9, r8
    r9 = v18073;

    // 0x14217f599: xor r9, rdi
    r9 = v18258;

    // 0x14217f5a0: mov rcx, r9
    rcx = v18269;

    // 0x14217f5a7: mov r10, r9
    r10 = v18269;

    // 0x14217f5cb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14421;

    // 0x14217f5eb: imul r14, rcx
    r14 = v18345;

    // 0x14217f5ff: mov r8, rax
    r8 = v18388;

    // 0x14217f610: mov rdx, qword ptr [rbp - 0x88]
    rdx = v15768;

    // 0x14217f61e: mov rcx, rdx
    rcx = v18419;

    // 0x14217f625: mov rsi, rdx
    rsi = v18419;

    // 0x14217f641: mov rcx, rsi
    rcx = v18459;

    // 0x14217f661: mov rax, r11
    rax = v17370;

    // 0x14217f664: mov r9, r11
    r9 = v17370;

    // 0x14217f667: xor r9, rdi
    r9 = v18505;

    // 0x14217f66e: mov rcx, r9
    rcx = v18518;

    // 0x14217f675: mov rsi, r9
    rsi = v18518;

    // 0x14217f689: mov rbx, rax
    rbx = v18507;

    // 0x14217f68c: xor rbx, r11
    rbx = v18547;

    // 0x14217f693: mov rcx, rbx
    rcx = v18558;

    // 0x14217f69a: mov rdx, rbx
    rdx = v18558;

    // 0x14217f6cc: mov rdi, rax
    rdi = v18507;

    // 0x14217f6cf: xor rdi, rsi
    rdi = v18625;

    // 0x14217f6d6: mov rcx, rdi
    rcx = v18636;

    // 0x14217f6dd: mov r9, rdi
    r9 = v18636;

    // 0x14217f702: mov r12, r15
    r12 = v17813;

    // 0x14217f708: mov r8, qword ptr [rbp - 0x38]
    r8 = v14367;

    // 0x14217f70f: lea rsi, [r14 + r10]
    rsi = v18366;

    // 0x14217f73f: mov rbx, rax
    rbx = v18507;

    // 0x14217f749: xor rax, r8
    rax = v18751;

    // 0x14217f750: mov rcx, rax
    rcx = v18773;

    // 0x14217f757: mov r15, rax
    r15 = v18773;

    // 0x14217f77d: mov r15, rcx
    r15 = v18837;

    // 0x14217f78a: mov rax, rbx
    rax = v18753;

    // 0x14217f78d: xor rax, r8
    rax = v18841;

    // 0x14217f794: mov rcx, rax
    rcx = v18852;

    // 0x14217f79b: mov rbx, rax
    rbx = v18852;

    // 0x14217f7c0: sub rbx, r10
    rbx = v18927;

    // 0x14217f7c3: sub rbx, rdi
    rbx = v18935;

    // 0x14217f7da: add rsi, rdi
    rsi = v18961;

    // 0x14217f7ee: mov rdi, r15
    rdi = v18883;

    // 0x14217f7f5: add rax, rcx
    rax = v18979;

    // 0x14217f80a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14537;

    // 0x14217f811: mov rsi, qword ptr [rbp - 0x148]
    rsi = v14565;

    // 0x14217f818: sub r15, rsi
    r15 = t352;

    // 0x14217f81b: mov r8, qword ptr [rbp - 0x20]
    r8 = v17576;

    // 0x14217f81f: mov rcx, r8
    rcx = v19045;

    // 0x14217f826: mov r14, r15
    r14 = v19037;

    // 0x14217f829: mov r10, qword ptr [rbp - 0x18]
    r10 = v17955;

    // 0x14217f82d: or r10, qword ptr [rbp - 0x60]
    r10 = v17817;

    // 0x14217f831: mov rdx, rax
    rdx = v19025;

    // 0x14217f834: sub rdx, rsi
    rdx = t353;

    // 0x14217f837: sub rdx, rcx
    rdx = v19066;

    // 0x14217f83a: imul rdx, r10
    rdx = v19074;

    // 0x14217f83e: mov r11, r10
    r11 = v19057;

    // 0x14217f841: add rdx, rcx
    rdx = v19082;

    // 0x14217f844: sub r14, rdx
    r14 = t354;

    // 0x14217f847: lea rcx, [rdx + rsi]
    rcx = t355;

    // 0x14217f84b: neg rdx
    rdx = t356;

    // 0x14217f84e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v18353;

    // 0x14217f855: imul rdx, rbx
    rdx = v19106;

    // 0x14217f859: add rcx, rdx
    rcx = t357;

    // 0x14217f85c: sub r14, rdx
    r14 = t358;

    // 0x14217f85f: or r9, rdi
    r9 = v18991;

    // 0x14217f862: mov r10, qword ptr [rbp - 0x58]
    r10 = v18388;

    // 0x14217f866: mov rdx, r10
    rdx = v19143;

    // 0x14217f869: or rdx, r9
    rdx = v19136;

    // 0x14217f86c: mov r15, r9
    r15 = v19136;

    // 0x14217f873: mov r9, rdx
    r9 = v19147;

    // 0x14217f87a: add r14, rcx
    r14 = v19120;

    // 0x14217f884: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14669;

    // 0x14217f88b: mov rdi, qword ptr [rbp - 0x158]
    rdi = v14550;

    // 0x14217f892: sub rdi, rdx
    rdi = t359;

    // 0x14217f895: mov rcx, r8
    rcx = v19045;

    // 0x14217f89c: add rdx, rcx
    rdx = v19192;

    // 0x14217f89f: mov r14, rsi
    r14 = v19035;

    // 0x14217f8a2: sub r14, rdx
    r14 = t360;

    // 0x14217f8a5: imul r14, r11
    r14 = v19220;

    // 0x14217f8b0: add rcx, r14
    rcx = v19228;

    // 0x14217f8b3: sub rdi, rcx
    rdi = t361;

    // 0x14217f8b6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14656;

    // 0x14217f8bd: sub rcx, rdx
    rcx = t362;

    // 0x14217f8c0: sub rcx, r14
    rcx = t363;

    // 0x14217f8c3: add r14, rdx
    r14 = t364;

    // 0x14217f8c6: mov r8, rbx
    r8 = v19114;

    // 0x14217f8c9: imul rcx, rbx
    rcx = v19269;

    // 0x14217f8cd: sub rdi, rcx
    rdi = t365;

    // 0x14217f8d0: add r14, rcx
    r14 = t366;

    // 0x14217f8d7: add r14, rdi
    r14 = v19299;

    // 0x14217f8da: mov rdi, qword ptr [rbp - 0x120]
    rdi = v17476;

    // 0x14217f8e1: add rdi, qword ptr [rbp - 0x150]
    rdi = t367;

    // 0x14217f8e8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v17931;

    // 0x14217f91a: or r12, r10
    r12 = v19383;

    // 0x14217f91d: imul r12, rdi
    r12 = v19321;

    // 0x14217f921: mov rcx, qword ptr [rbp - 0x128]
    rcx = v17497;

    // 0x14217f928: sub rcx, r12
    rcx = t368;

    // 0x14217f92b: add r12, rax
    r12 = t369;

    // 0x14217f939: add r12, rcx
    r12 = v19406;

    // 0x14217f940: mov rax, qword ptr [rbp - 0x130]
    rax = v17429;

    // 0x14217f952: mov rax, qword ptr [rbp - 8]
    rax = v17518;

    // 0x14217f95a: sub rax, rsi
    rax = t352;

    // 0x14217f961: add rax, rsi
    rax = v19035;

    // 0x14217f968: mov rax, qword ptr [rbp - 0x168]
    rax = v14578;

    // 0x14217f96f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17410;

    // 0x14217f973: sub rcx, rax
    rcx = t370;

    // 0x14217f97a: add rcx, rax
    rcx = v19489;

    // 0x14217f981: mov rax, qword ptr [rbp - 0x40]
    rax = v16134;

    // 0x14217f989: add rax, qword ptr [rbp - 0x50]
    rax = v14591;

    // 0x14217f991: mov r13, qword ptr [rbp - 0xd0]
    r13 = v14695;

    // 0x14217f998: mov rax, r13
    rax = v19549;

    // 0x14217f99b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v14825;

    // 0x14217f9a2: add rax, rdi
    rax = v19553;

    // 0x14217f9a5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v15041;

    // 0x14217f9ac: mov rdx, rax
    rdx = v19555;

    // 0x14217f9af: sub rdx, rsi
    rdx = v19565;

    // 0x14217f9b2: sub rdx, rsi
    rdx = v19567;

    // 0x14217f9d4: or r10, rcx
    r10 = v19618;

    // 0x14217f9e9: mov r15, qword ptr [rbp - 0x160]
    r15 = v15102;

    // 0x14217f9f3: mov r9, qword ptr [rbp - 0x98]
    r9 = v14617;

    // 0x14217f9fd: mov r8, qword ptr [rbp - 0x20]
    r8 = v17576;

    // 0x14217fa01: or r8, r11
    r8 = v19086;

    // 0x14217fa04: imul r8, r9
    r8 = v19670;

    // 0x14217fa1b: mov rax, rsi
    rax = v19563;

    // 0x14217fa3a: mov rax, rdx
    rax = v19779;

    // 0x14217fa5c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17535;

    // 0x14217fa68: mov rdx, qword ptr [rbp - 0x170]
    rdx = v14213;

    // 0x14217fa6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19004;

    // 0x14217fa76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19173;

    // 0x14217fa89: mov rsi, qword ptr [rbp - 8]
    rsi = v19470;

    // 0x14217fa91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19505;

    // 0x14217fa9c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v19530;

    // 0x14217faa7: mov r12, rdx
    r12 = v19871;

    // 0x14217fad3: sub rdi, r10
    rdi = v20005;

    // 0x14217fad6: add rdi, rax
    rdi = v20027;

    // 0x14217fad9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v18353;

    // 0x14217fae0: imul rdi, r14
    rdi = v20035;

    // 0x14217fae7: sub r9, r8
    r9 = v19670;

    // 0x14217fafc: sub rax, r10
    rax = v20067;

    // 0x14217fb02: add rdi, r10
    rdi = v20045;

    // 0x14217fb05: mov r10, qword ptr [rbp - 0x58]
    r10 = v18388;

    // 0x14217fb0d: sub rax, r9
    rax = v20079;

    // 0x14217fb10: add rdi, r9
    rdi = v20087;

    // 0x14217fb13: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v19154;

    // 0x14217fb1e: add rdi, rax
    rdi = v20109;

    // 0x14217fb29: mov rax, qword ptr [rbp - 0x178]
    rax = v14630;

    // 0x14217fb30: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19441;

    // 0x14217fb37: sub rcx, rax
    rcx = t371;

    // 0x14217fb3e: add rcx, rax
    rcx = v20142;

    // 0x14217fb49: mov rax, qword ptr [rbp - 0x180]
    rax = v14643;

    // 0x14217fb50: mov rcx, qword ptr [rbp - 0x138]
    rcx = v17376;

    // 0x14217fb57: sub rcx, rax
    rcx = t372;

    // 0x14217fb5e: add rcx, rax
    rcx = v20177;

    // 0x14217fb69: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v14656;

    // 0x14217fb70: mov rax, qword ptr [rbp - 0x100]
    rax = v18507;

    // 0x14217fb77: sub rax, rsi
    rax = t373;

    // 0x14217fb7e: add rax, rsi
    rax = v20212;

    // 0x14217fb89: mov rax, qword ptr [rbp - 0x140]
    rax = v17393;

    // 0x14217fb90: mov r9, qword ptr [rbp - 0xe0]
    r9 = v14669;

    // 0x14217fb97: sub rax, r9
    rax = t374;

    // 0x14217fb9e: add rax, r9
    rax = v20249;

    // 0x14217fba9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v14682;

    // 0x14217fbb0: sub rdi, rsi
    rdi = t375;

    // 0x14217fbbd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17576;

    // 0x14217fbd7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v19086;

    // 0x14217fbe1: sub r9, rsi
    r9 = t376;

    // 0x14217fbe4: sub r9, rdx
    r9 = v20319;

    // 0x14217fbe7: imul r9, r8
    r9 = v20327;

    // 0x14217fbeb: add rsi, rdx
    rsi = v20212;

    // 0x14217fbee: sub rdi, rdx
    rdi = v20284;

    // 0x14217fbf1: mov rdx, rdi
    rdx = v20347;

    // 0x14217fbf4: add rsi, r9
    rsi = t377;

    // 0x14217fbf7: sub rdx, r9
    rdx = t378;

    // 0x14217fbff: add rdx, rsi
    rdx = v20357;

    // 0x14217fc0a: mov r8, qword ptr [rbp - 0x68]
    r8 = v17081;

    // 0x14217fc0e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18459;

    // 0x14217fc25: mov r9, r10
    r9 = v20095;

    // 0x14217fc2f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14524;

    // 0x14217fc36: sub r11, rdx
    r11 = v20424;

    // 0x14217fc4c: add r8, rdx
    r8 = v20460;

    // 0x14217fc60: add rdx, rsi
    rdx = v20478;

    // 0x14217fca1: mov r10, qword ptr [rbp - 0xd8]
    r10 = v14604;

    // 0x14217fcb8: add rsi, rdx
    rsi = v20565;

    // 0x14217fccd: add rdx, rcx
    rdx = v20592;

    // 0x14217fcd0: imul rdx, qword ptr [rbp - 0x60]
    rdx = v20594;

    // 0x14217fcea: sub rcx, rsi
    rcx = v20606;

    // 0x14217fcfa: imul rdi, r14
    rdi = v20638;

    // 0x14217fd12: sub rcx, r8
    rcx = v20650;

    // 0x14217fd26: add rax, r10
    rax = v20553;

    // 0x14217fd2c: add rax, rsi
    rax = v20702;

    // 0x14217fd32: add rax, r8
    rax = v20718;

    // 0x14217fd35: add rax, r9
    rax = v20726;

    // 0x14217fd50: pop rbp
    rbp = v13574;

    // 0x14047cdd2: mov rsp, r12
    rsp = v19960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19886;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19311;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v19429;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19921;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19934;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13562;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v20158;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13568;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13570;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v20193;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13576;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20228;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v20263;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20377;

    // 0x14038d2f8: pop rax
    rax = v20818;

    // 0x14038d313: pop rax
    rax = v21086;

    // 0x14038d3d5: pop rbx
    rbx = v20836;

    // 0x14038d3d6: pop rax
    rax = v21133;

    // 0x142ae1af1: mov rax, qword ptr [r12 + 0xb8]
    rax = v21195;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v21511;

    // 0x14038efcd: mov rsp, r12
    rsp = v21478;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t379;
    zmm0 = t380;
    zmm0 = t381;
    zmm0 = t382;
    zmm0 = t383;
    zmm0 = t384;
    zmm0 = t385;
    zmm0 = t386;
    zmm0 = t387;

    // 0x14038f004: mov r12, rsp
    r12 = v21551;

    // 0x14153a741: mov rcx, qword ptr [r12 + 0x28]
    rcx = v20792;

    // 0x14153a746: mov rdx, qword ptr [r12 + 0x48]
    rdx = v20798;

    // 0x14153a74b: mov rsi, qword ptr [r12 + 0x80]
    rsi = v20806;

    // 0x14153a763: mov r8, qword ptr [r12 + 0xf8]
    r8 = v20822;

    // 0x14153a76b: mov r9, qword ptr [r12 + 0x148]
    r9 = v21208;

    // 0x14153a773: mov r10, qword ptr [r12 + 0x150]
    r10 = v20838;

    // 0x14153a785: xor r11, qword ptr [r12]
    r11 = t388;

    // 0x14153a789: mov rbx, qword ptr [r12 + 0x168]
    rbx = v20842;

    // 0x142693db1: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v22672;

    // 0x142693dc1: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v22696;

    // 0x142693dc9: mov rdi, qword ptr [r12 + 0x148]
    rdi = v22562;

    // 0x142693dd1: mov r8, qword ptr [r12 + 0x150]
    r8 = v22569;

    // 0x1403d09ab: mov rsp, r12
    rsp = v22525;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v22747;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v22755;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v20796;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v22544;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v22753;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v22626;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v20820;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v22696;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v20828;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v22562;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v22569;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v22757;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v22871;

    // 0x14038d313: pop rax
    rax = v23139;

    // 0x14038d3d5: pop rbx
    rbx = v22889;

    // 0x14038d3d6: pop rax
    rax = v23186;

    // 0x141a7295e: mov rax, qword ptr [r12 + 0xb8]
    rax = v23248;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v23564;

    // 0x14038efcd: mov rsp, r12
    rsp = v23531;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t389;
    zmm0 = t390;
    zmm0 = t391;
    zmm0 = t392;
    zmm0 = t393;
    zmm0 = t394;
    zmm0 = t395;
    zmm0 = t396;

    // 0x14038f004: mov r12, rsp
    r12 = v23604;

    // 0x1401136c2: mov rax, qword ptr [r12 + 0x80]
    rax = v22859;

    // 0x1403ddef5: mov rbp, qword ptr [r12 + 0x190]
    rbp = v24656;

    // 0x1403ddefd: mov rax, cr8
    rax = v10647;

    // 0x141532d42: mov rcx, qword ptr [r12 + 0x190]
    rcx = v24680;

    // 0x14044706c: mov rbp, qword ptr [r12 + 0x190]
    rbp = v24721;

    // 0x14044707c: mov cr8, rax
    cr8 = v24745;

    // 0x14022292f: mov rbp, rsp
    rbp = v24787;

    // 0x14022293c: mov r8, qword ptr [r12]
    r8 = v24751;

    // 0x140222968: mov r15, qword ptr [r12 + 0x120]
    r15 = 0x0;

    // 0x140222970: mov rax, qword ptr [r12 + 0x168]
    rax = v22895;

    // 0x14022299c: mov r10, r9
    r10 = v24850;

    // 0x14022299f: cmovne r10, rcx
    r10 = v24913;

    // 0x1402229ab: cmove r10, rcx
    r10 = v24929;

    // 0x1402229b6: cmovne r10, r9
    r10 = v24945;

    // 0x1402229c4: mov r9, r8
    r9 = v24811;

    // 0x1402229c7: mov r13, rdx
    r13 = v24809;

    // 0x1402229ce: cmovne r9, rdx
    r9 = v24809;

    // 0x1402229d4: cmove r13, r9
    r13 = v24980;

    // 0x1402229de: cmove r14, r10
    r14 = v25005;

    // 0x1402229e6: cmovb r13, r9
    r13 = v24993;

    // 0x1402229ea: cmovb r14, r10
    r14 = v24963;

    // 0x1402229f9: cmovae r11, rdx
    r11 = v25021;

    // 0x140222a05: cmovne r11, r8
    r11 = v25034;

    // 0x140222a0b: cmove r14, r10
    r14 = v25019;

    // 0x140222a11: cmove r14, rcx
    r14 = v25046;

    // 0x140222a17: cmovne r14, rcx
    r14 = v24913;

    // 0x140222a1d: cmove r11, r8
    r11 = v25036;

    // 0x140222a28: mov r10, r15
    r10 = v24863;

    // 0x140222a32: or rcx, r10
    rcx = v25079;

    // 0x140222a3b: cmove rdx, rcx
    rdx = v25105;

    // 0x140222a41: cmove r11, r8
    r11 = v25075;

    // 0x140222a47: cmove r11, r8
    r11 = v25117;

    // 0x140222a52: or rcx, r10
    rcx = v25131;

    // 0x140222a57: cmovne rcx, rdx
    rcx = v25107;

    // 0x140222a63: cmovne r11, rdx
    r11 = v25157;

    // 0x140222a69: cmove r14, qword ptr [rbp - 0x10]
    r14 = v25065;

    // 0x140222a6e: cmove r11, r8
    r11 = v25159;

    // 0x140222a72: cmove r13, r9
    r13 = v25017;

    // 0x140222a76: mov rbx, qword ptr [rbp - 0x20]
    rbx = v24869;

    // 0x140222a82: mov rsi, qword ptr [rbp - 0x18]
    rsi = v24811;

    // 0x140222a94: cmovne r10, r8
    r10 = v25205;

    // 0x140222a9a: cmovne r10, r8
    r10 = v25203;

    // 0x140222aa0: cmove r13, r9
    r13 = v25173;

    // 0x140222aa6: cmovne r13, r9
    r13 = v24993;

    // 0x140222aac: sete r9b
    r9 = 0x1;

    // 0x140222ab2: mov rdi, rbx
    rdi = v25175;

    // 0x140222ac4: mov r10, qword ptr [rbp - 0x30]
    r10 = v24824;

    // 0x140222ad2: mov r8, r10
    r8 = v25275;

    // 0x140222ad9: movzx esi, sil
    rsi = 0x2;

    // 0x140222add: or r8, rsi
    r8 = v25302;

    // 0x140222ae4: cmove r8, r10
    r8 = v25304;

    // 0x140222ae8: cmovne rcx, r15
    rcx = v24863;

    // 0x140222aef: cmovne r13, qword ptr [rbp - 0x28]
    r13 = v25236;

    // 0x140222af8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v24893;

    // 0x140222b09: cmove rdx, r14
    rdx = v25169;

    // 0x140222b1d: cmove rax, rdi
    rax = v25250;

    // 0x140222b31: mov rcx, qword ptr [rbp - 0x40]
    rcx = v24837;

    // 0x140222b49: cmovne r11, rax
    r11 = v25171;

    // 0x140222b4d: add r11, rcx
    r11 = 0x1403f12d2;

    // 0x140222b54: pop rbp
    rbp = v24743;

    // 0x1403f12d2: mov rbp, qword ptr [r12 + 0x190]
    rbp = v25408;

    // 0x1403f12da: mov rax, qword ptr [r12]
    rax = v25330;

    // 0x1403f12de: mov cr8, rax
    cr8 = v25447;

    // 0x1417ff79c: mov rax, qword ptr [r12 + 0xa0]
    rax = v24637;

    // 0x1417ff7b4: mov rax, qword ptr [rax + 0x28]
    rax = v24596;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v25492;

    // 0x14038d534: mov rsp, r12
    rsp = v24577;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = 0x7fff001fedb8;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t397;
    zmm0 = t396;
    zmm0 = t395;
    zmm0 = t394;
    zmm0 = t393;
    zmm0 = t392;
    zmm0 = t390;

    // 0x14038d540: sub rcx, 0x10
    rcx = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = 0x0;

    // 0x14038d56b: mov r12, rsp
    r12 = v26313;

    // 0x14038d572: sub rsp, 8
    rsp = 0x7fff001feda8;

    // 0x140214e5c: mov rax, qword ptr [r12 + 0x190]
    rax = v25468;

    // 0x140214e6c: mov eax, 0x3a7578
    rax = 0x3a7578;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403cb189: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a6bd80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a6bd8e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a6bda3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14078c15f: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14078c172: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14078c17e: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x14078c19f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5c4fa7f99a163f19;

    // 0x14078c1b2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5c4fa7f99a163f1a;

    // 0x14078c1bc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x14078c1fb: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x16b887d36d9a7de5;

    // 0x14078c20e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x16b887d36d9a7de6;

    // 0x14078c269: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x14078c3a5: cmp r9, rax
    *(bytes<0>*)<sym> = t482;

    // 0x14078c3ac: and r8d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x14078c3bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd438425b9b921287;

    // 0x14078c3d0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd438425b9b921288;

    // 0x14078c404: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3516;

    // 0x14078c40d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v3529;

    // 0x14078c416: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t491;
    *(uint8_t*)0x7fff001fedb6 = t492;
    *(uint8_t*)0x7fff001fedb5 = t493;
    *(uint8_t*)0x7fff001fedb4 = t494;
    *(uint8_t*)0x7fff001fedb3 = t495;
    *(uint8_t*)0x7fff001fedb2 = t496;
    *(uint8_t*)0x7fff001fedb1 = t497;
    *(uint64_t*)0x7fff001fedb0 = v3542;

    // 0x14078c41f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3555;

    // 0x14078c433: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t498;
    *(uint8_t*)0x7fff001fed9e = t499;
    *(uint8_t*)0x7fff001fed9d = t500;
    *(uint8_t*)0x7fff001fed9c = t501;
    *(uint8_t*)0x7fff001fed9b = t502;
    *(uint8_t*)0x7fff001fed9a = t503;
    *(uint8_t*)0x7fff001fed99 = t504;
    *(uint64_t*)0x7fff001fed98 = v3570;

    // 0x14078c442: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t505;
    *(uint8_t*)0x7fff001fed8e = t506;
    *(uint8_t*)0x7fff001fed8d = t507;
    *(uint8_t*)0x7fff001fed8c = t508;
    *(uint8_t*)0x7fff001fed8b = t509;
    *(uint8_t*)0x7fff001fed8a = t510;
    *(uint8_t*)0x7fff001fed89 = t511;
    *(uint64_t*)0x7fff001fed88 = v3583;

    // 0x14078c451: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t512;
    *(uint8_t*)0x7fff001fed96 = t513;
    *(uint8_t*)0x7fff001fed95 = t514;
    *(uint8_t*)0x7fff001fed94 = t515;
    *(uint8_t*)0x7fff001fed93 = t516;
    *(uint8_t*)0x7fff001fed92 = t517;
    *(uint8_t*)0x7fff001fed91 = t518;
    *(uint64_t*)0x7fff001fed90 = v3596;

    // 0x14078c460: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3609;

    // 0x14078c467: mov qword ptr [rdi + r11], rdx
    *(uint64_t*)0x7fff001ff008 = v3073;

    // 0x14078c4ea: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t519;
    *(uint8_t*)0x7fff001fedd6 = t520;
    *(uint8_t*)0x7fff001fedd5 = t521;
    *(uint8_t*)0x7fff001fedd4 = t522;
    *(uint8_t*)0x7fff001fedd3 = t523;
    *(uint8_t*)0x7fff001fedd2 = t524;
    *(uint8_t*)0x7fff001fedd1 = t525;
    *(uint64_t*)0x7fff001fedd0 = v3474;

    // 0x14078c532: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14078c53a: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3883;

    // 0x14078c561: and ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x14078c566: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v3930;

    // 0x14078c596: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t534;
    *(uint8_t*)0x7fff001fedae = t535;
    *(uint8_t*)0x7fff001fedad = t536;
    *(uint8_t*)0x7fff001fedac = t537;
    *(uint8_t*)0x7fff001fedab = t538;
    *(uint8_t*)0x7fff001fedaa = t539;
    *(uint8_t*)0x7fff001feda9 = t540;
    *(uint64_t*)0x7fff001feda8 = v3999;

    // 0x14078c6b2: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x14078c6c7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4363;

    // 0x14078c6da: and ebx, edi
    *(bytes<0>*)<sym> = t541;

    // 0x14078c70b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v4450;

    // 0x14078c80c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t549;
    *(uint8_t*)0x7fff001fedde = t550;
    *(uint8_t*)0x7fff001feddd = t551;
    *(uint8_t*)0x7fff001feddc = t552;
    *(uint8_t*)0x7fff001feddb = t553;
    *(uint8_t*)0x7fff001fedda = t554;
    *(uint8_t*)0x7fff001fedd9 = t555;
    *(uint64_t*)0x7fff001fedd8 = v4392;

    // 0x14078c832: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4801;

    // 0x14078c866: and r12d, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x14078c8aa: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t557;
    *(uint8_t*)0x7fff001fee1e = t558;
    *(uint8_t*)0x7fff001fee1d = t559;
    *(uint8_t*)0x7fff001fee1c = t560;
    *(uint8_t*)0x7fff001fee1b = t561;
    *(uint8_t*)0x7fff001fee1a = t562;
    *(uint8_t*)0x7fff001fee19 = t563;
    *(uint64_t*)0x7fff001fee18 = v4970;

    // 0x14078c934: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v4978;

    // 0x14078c937: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v5147;

    // 0x14078c95b: mov ebx, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x14078c96f: and r15d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14078c9fc: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t580;
    *(uint8_t*)0x7fff001fee76 = t581;
    *(uint8_t*)0x7fff001fee75 = t582;
    *(uint8_t*)0x7fff001fee74 = t583;
    *(uint8_t*)0x7fff001fee73 = t584;
    *(uint8_t*)0x7fff001fee72 = t585;
    *(uint8_t*)0x7fff001fee71 = t586;
    *(uint64_t*)0x7fff001fee70 = v5395;

    // 0x14078ca7a: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t587;
    *(uint8_t*)0x7fff001fee8e = t588;
    *(uint8_t*)0x7fff001fee8d = t589;
    *(uint8_t*)0x7fff001fee8c = t590;
    *(uint8_t*)0x7fff001fee8b = t591;
    *(uint8_t*)0x7fff001fee8a = t592;
    *(uint8_t*)0x7fff001fee89 = t593;
    *(uint64_t*)0x7fff001fee88 = v5550;

    // 0x14078cb0f: and r15d, 1
    *(bytes<0>*)<sym> = t594;

    // 0x14078cb13: or r15d, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x14078cb38: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t596;
    *(uint8_t*)0x7fff001fef46 = t597;
    *(uint8_t*)0x7fff001fef45 = t598;
    *(uint8_t*)0x7fff001fef44 = t599;
    *(uint8_t*)0x7fff001fef43 = t600;
    *(uint8_t*)0x7fff001fef42 = t601;
    *(uint8_t*)0x7fff001fef41 = t602;
    *(uint64_t*)0x7fff001fef40 = v5762;

    // 0x14078cb58: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v5797;

    // 0x14078cba1: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v5872;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t617;
    *(uint8_t*)0x7fff001fee3e = t618;
    *(uint8_t*)0x7fff001fee3d = t619;
    *(uint8_t*)0x7fff001fee3c = t620;
    *(uint8_t*)0x7fff001fee3b = t621;
    *(uint8_t*)0x7fff001fee3a = t622;
    *(uint8_t*)0x7fff001fee39 = t623;
    *(uint64_t*)0x7fff001fee38 = v5983;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t624;
    *(uint8_t*)0x7fff001fee66 = t625;
    *(uint8_t*)0x7fff001fee65 = t626;
    *(uint8_t*)0x7fff001fee64 = t627;
    *(uint8_t*)0x7fff001fee63 = t628;
    *(uint8_t*)0x7fff001fee62 = t629;
    *(uint8_t*)0x7fff001fee61 = t630;
    *(uint64_t*)0x7fff001fee60 = v5989;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t631;
    *(uint8_t*)0x7fff001fee7e = t632;
    *(uint8_t*)0x7fff001fee7d = t633;
    *(uint8_t*)0x7fff001fee7c = t634;
    *(uint8_t*)0x7fff001fee7b = t635;
    *(uint8_t*)0x7fff001fee7a = t636;
    *(uint8_t*)0x7fff001fee79 = t637;
    *(uint64_t*)0x7fff001fee78 = v5993;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t638;
    *(uint8_t*)0x7fff001fee86 = t639;
    *(uint8_t*)0x7fff001fee85 = t640;
    *(uint8_t*)0x7fff001fee84 = t641;
    *(uint8_t*)0x7fff001fee83 = t642;
    *(uint8_t*)0x7fff001fee82 = t643;
    *(uint8_t*)0x7fff001fee81 = t644;
    *(uint64_t*)0x7fff001fee80 = v5995;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t645;
    *(uint8_t*)0x7fff001feebe = t646;
    *(uint8_t*)0x7fff001feebd = t647;
    *(uint8_t*)0x7fff001feebc = t648;
    *(uint8_t*)0x7fff001feebb = t649;
    *(uint8_t*)0x7fff001feeba = t650;
    *(uint8_t*)0x7fff001feeb9 = t651;
    *(uint64_t*)0x7fff001feeb8 = v6003;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6015;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6269;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v6283;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6317;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v6330;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t652;
    *(uint8_t*)0x7fff001fee1e = t653;
    *(uint8_t*)0x7fff001fee1d = t654;
    *(uint8_t*)0x7fff001fee1c = t655;
    *(uint8_t*)0x7fff001fee1b = t656;
    *(uint8_t*)0x7fff001fee1a = t657;
    *(uint8_t*)0x7fff001fee19 = t658;
    *(uint64_t*)0x7fff001fee18 = v6033;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v6392;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t659;
    *(uint8_t*)0x7fff001fef1e = t660;
    *(uint8_t*)0x7fff001fef1d = t661;
    *(uint8_t*)0x7fff001fef1c = t662;
    *(uint8_t*)0x7fff001fef1b = t663;
    *(uint8_t*)0x7fff001fef1a = t664;
    *(uint8_t*)0x7fff001fef19 = t665;
    *(uint64_t*)0x7fff001fef18 = v6013;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v6408;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v6017;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t673;
    *(uint8_t*)0x7fff001fef36 = t674;
    *(uint8_t*)0x7fff001fef35 = t675;
    *(uint8_t*)0x7fff001fef34 = t676;
    *(uint8_t*)0x7fff001fef33 = t677;
    *(uint8_t*)0x7fff001fef32 = t678;
    *(uint8_t*)0x7fff001fef31 = t679;
    *(uint64_t*)0x7fff001fef30 = v6019;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6021;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t680;
    *(uint8_t*)0x7fff001fef56 = t681;
    *(uint8_t*)0x7fff001fef55 = t682;
    *(uint8_t*)0x7fff001fef54 = t683;
    *(uint8_t*)0x7fff001fef53 = t684;
    *(uint8_t*)0x7fff001fef52 = t685;
    *(uint8_t*)0x7fff001fef51 = t686;
    *(uint64_t*)0x7fff001fef50 = v6025;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6027;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t687;
    *(uint8_t*)0x7fff001fef86 = t688;
    *(uint8_t*)0x7fff001fef85 = t689;
    *(uint8_t*)0x7fff001fef84 = t690;
    *(uint8_t*)0x7fff001fef83 = t691;
    *(uint8_t*)0x7fff001fef82 = t692;
    *(uint8_t*)0x7fff001fef81 = t693;
    *(uint64_t*)0x7fff001fef80 = v6405;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t694;
    *(uint8_t*)0x7fff001fef8e = t695;
    *(uint8_t*)0x7fff001fef8d = t696;
    *(uint8_t*)0x7fff001fef8c = t697;
    *(uint8_t*)0x7fff001fef8b = t698;
    *(uint8_t*)0x7fff001fef8a = t699;
    *(uint8_t*)0x7fff001fef89 = t700;
    *(uint64_t*)0x7fff001fef88 = v6035;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t701;
    *(uint8_t*)0x7fff001fefa6 = t702;
    *(uint8_t*)0x7fff001fefa5 = t703;
    *(uint8_t*)0x7fff001fefa4 = t704;
    *(uint8_t*)0x7fff001fefa3 = t705;
    *(uint8_t*)0x7fff001fefa2 = t706;
    *(uint8_t*)0x7fff001fefa1 = t707;
    *(uint64_t*)0x7fff001fefa0 = v6039;

    // 0x142ae1b0c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v6708;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v6730;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t708;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v6096;
    *(uint8_t*)0x7fff001fedce = v6097;
    *(uint8_t*)0x7fff001fedcd = v6098;
    *(uint8_t*)0x7fff001fedcc = v6099;
    *(uint8_t*)0x7fff001fedcb = v6100;
    *(uint8_t*)0x7fff001fedca = v6101;
    *(uint8_t*)0x7fff001fedc9 = v6102;
    *(uint8_t*)0x7fff001fedc7 = v6077;
    *(uint8_t*)0x7fff001fedc6 = v6078;
    *(uint8_t*)0x7fff001fedc5 = v6079;
    *(uint8_t*)0x7fff001fedc4 = v6080;
    *(uint8_t*)0x7fff001fedc3 = v6081;
    *(uint8_t*)0x7fff001fedc2 = v6082;
    *(uint8_t*)0x7fff001fedc1 = v6083;
    *(uint128_t*)0x7fff001fedc0 = v6763;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t709;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v6126;
    *(uint8_t*)0x7fff001fedee = v6127;
    *(uint8_t*)0x7fff001feded = v6128;
    *(uint8_t*)0x7fff001fedec = v6129;
    *(uint8_t*)0x7fff001fedeb = v6130;
    *(uint8_t*)0x7fff001fedea = v6131;
    *(uint8_t*)0x7fff001fede9 = v6132;
    *(uint8_t*)0x7fff001fede7 = v6107;
    *(uint8_t*)0x7fff001fede6 = v6108;
    *(uint8_t*)0x7fff001fede5 = v6109;
    *(uint8_t*)0x7fff001fede4 = v6110;
    *(uint8_t*)0x7fff001fede3 = v6111;
    *(uint8_t*)0x7fff001fede2 = v6112;
    *(uint8_t*)0x7fff001fede1 = v6113;
    *(uint128_t*)0x7fff001fede0 = v6840;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t710;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v6167;
    *(uint8_t*)0x7fff001fee0e = v6168;
    *(uint8_t*)0x7fff001fee0d = v6169;
    *(uint8_t*)0x7fff001fee0c = v6170;
    *(uint8_t*)0x7fff001fee0b = v6171;
    *(uint8_t*)0x7fff001fee0a = v6172;
    *(uint8_t*)0x7fff001fee09 = v6173;
    *(uint8_t*)0x7fff001fee07 = v6156;
    *(uint8_t*)0x7fff001fee06 = v6157;
    *(uint8_t*)0x7fff001fee05 = v6158;
    *(uint8_t*)0x7fff001fee04 = v6159;
    *(uint8_t*)0x7fff001fee03 = v6160;
    *(uint8_t*)0x7fff001fee02 = v6161;
    *(uint8_t*)0x7fff001fee01 = v6162;
    *(uint128_t*)0x7fff001fee00 = v6917;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t711;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v6273;
    *(uint8_t*)0x7fff001fee4e = v6274;
    *(uint8_t*)0x7fff001fee4d = v6275;
    *(uint8_t*)0x7fff001fee4c = v6276;
    *(uint8_t*)0x7fff001fee4b = v6277;
    *(uint8_t*)0x7fff001fee4a = v6278;
    *(uint8_t*)0x7fff001fee49 = v6279;
    *(uint8_t*)0x7fff001fee47 = v6235;
    *(uint8_t*)0x7fff001fee46 = v6236;
    *(uint8_t*)0x7fff001fee45 = v6237;
    *(uint8_t*)0x7fff001fee44 = v6238;
    *(uint8_t*)0x7fff001fee43 = v6239;
    *(uint8_t*)0x7fff001fee42 = v6240;
    *(uint8_t*)0x7fff001fee41 = v6241;
    *(uint128_t*)0x7fff001fee40 = v7070;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t712;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v6463;
    *(uint8_t*)0x7fff001feeae = v6464;
    *(uint8_t*)0x7fff001feead = v6465;
    *(uint8_t*)0x7fff001feeac = v6466;
    *(uint8_t*)0x7fff001feeab = v6467;
    *(uint8_t*)0x7fff001feeaa = v6468;
    *(uint8_t*)0x7fff001feea9 = v6469;
    *(uint8_t*)0x7fff001feea7 = v6452;
    *(uint8_t*)0x7fff001feea6 = v6453;
    *(uint8_t*)0x7fff001feea5 = v6454;
    *(uint8_t*)0x7fff001feea4 = v6455;
    *(uint8_t*)0x7fff001feea3 = v6456;
    *(uint8_t*)0x7fff001feea2 = v6457;
    *(uint8_t*)0x7fff001feea1 = v6458;
    *(uint128_t*)0x7fff001feea0 = v7299;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v6485;
    *(uint8_t*)0x7fff001feebe = v6486;
    *(uint8_t*)0x7fff001feebd = v6487;
    *(uint8_t*)0x7fff001feebc = v6488;
    *(uint8_t*)0x7fff001feebb = v6489;
    *(uint8_t*)0x7fff001feeba = v6490;
    *(uint8_t*)0x7fff001feeb9 = v6491;
    *(uint8_t*)0x7fff001feeb7 = v6474;
    *(uint8_t*)0x7fff001feeb6 = v6475;
    *(uint8_t*)0x7fff001feeb5 = v6476;
    *(uint8_t*)0x7fff001feeb4 = v6477;
    *(uint8_t*)0x7fff001feeb3 = v6478;
    *(uint8_t*)0x7fff001feeb2 = v6479;
    *(uint8_t*)0x7fff001feeb1 = v6480;
    *(uint128_t*)0x7fff001feeb0 = v7338;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t714;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v6526;
    *(uint8_t*)0x7fff001feede = v6527;
    *(uint8_t*)0x7fff001feedd = v6528;
    *(uint8_t*)0x7fff001feedc = v6529;
    *(uint8_t*)0x7fff001feedb = v6530;
    *(uint8_t*)0x7fff001feeda = v6531;
    *(uint8_t*)0x7fff001feed9 = v6532;
    *(uint8_t*)0x7fff001feed7 = v6507;
    *(uint8_t*)0x7fff001feed6 = v6508;
    *(uint8_t*)0x7fff001feed5 = v6509;
    *(uint8_t*)0x7fff001feed4 = v6510;
    *(uint8_t*)0x7fff001feed3 = v6511;
    *(uint8_t*)0x7fff001feed2 = v6512;
    *(uint8_t*)0x7fff001feed1 = v6513;
    *(uint128_t*)0x7fff001feed0 = v7415;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v6586;
    *(uint8_t*)0x7fff001fef0e = v6587;
    *(uint8_t*)0x7fff001fef0d = v6588;
    *(uint8_t*)0x7fff001fef0c = v6589;
    *(uint8_t*)0x7fff001fef0b = v6590;
    *(uint8_t*)0x7fff001fef0a = v6591;
    *(uint8_t*)0x7fff001fef09 = v6592;
    *(uint8_t*)0x7fff001fef07 = v6567;
    *(uint8_t*)0x7fff001fef06 = v6568;
    *(uint8_t*)0x7fff001fef05 = v6569;
    *(uint8_t*)0x7fff001fef04 = v6570;
    *(uint8_t*)0x7fff001fef03 = v6571;
    *(uint8_t*)0x7fff001fef02 = v6572;
    *(uint8_t*)0x7fff001fef01 = v6573;
    *(uint128_t*)0x7fff001fef00 = v7530;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t716;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v6616;
    *(uint8_t*)0x7fff001fef1e = v6617;
    *(uint8_t*)0x7fff001fef1d = v6618;
    *(uint8_t*)0x7fff001fef1c = v6619;
    *(uint8_t*)0x7fff001fef1b = v6620;
    *(uint8_t*)0x7fff001fef1a = v6621;
    *(uint8_t*)0x7fff001fef19 = v6622;
    *(uint8_t*)0x7fff001fef17 = v6597;
    *(uint8_t*)0x7fff001fef16 = v6598;
    *(uint8_t*)0x7fff001fef15 = v6599;
    *(uint8_t*)0x7fff001fef14 = v6600;
    *(uint8_t*)0x7fff001fef13 = v6601;
    *(uint8_t*)0x7fff001fef12 = v6602;
    *(uint8_t*)0x7fff001fef11 = v6603;
    *(uint128_t*)0x7fff001fef10 = v7569;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t717;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v6627;
    *(uint8_t*)0x7fff001fef2e = v6628;
    *(uint8_t*)0x7fff001fef2d = v6629;
    *(uint8_t*)0x7fff001fef2c = v6630;
    *(uint8_t*)0x7fff001fef2b = v6631;
    *(uint8_t*)0x7fff001fef2a = v6632;
    *(uint8_t*)0x7fff001fef29 = v6633;
    *(uint8_t*)0x7fff001fef27 = v6608;
    *(uint8_t*)0x7fff001fef26 = v6609;
    *(uint8_t*)0x7fff001fef25 = v6610;
    *(uint8_t*)0x7fff001fef24 = v6611;
    *(uint8_t*)0x7fff001fef23 = v6612;
    *(uint8_t*)0x7fff001fef22 = v6613;
    *(uint8_t*)0x7fff001fef21 = v6614;
    *(uint128_t*)0x7fff001fef20 = v7608;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153a791: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t718;
    *(uint8_t*)0x7fff001feff6 = t719;
    *(uint8_t*)0x7fff001feff5 = t720;
    *(uint8_t*)0x7fff001feff4 = t721;
    *(uint8_t*)0x7fff001feff3 = t722;
    *(uint8_t*)0x7fff001feff2 = t723;
    *(uint8_t*)0x7fff001feff1 = t724;
    *(uint64_t*)0x7fff001feff0 = v7752;

    // 0x14153a795: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t725;
    *(uint8_t*)0x7fff001fefee = t726;
    *(uint8_t*)0x7fff001fefed = t727;
    *(uint8_t*)0x7fff001fefec = t728;
    *(uint8_t*)0x7fff001fefeb = t729;
    *(uint8_t*)0x7fff001fefea = t730;
    *(uint8_t*)0x7fff001fefe9 = t731;
    *(uint64_t*)0x7fff001fefe8 = v7744;

    // 0x14153a799: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t732;
    *(uint8_t*)0x7fff001fefe6 = t733;
    *(uint8_t*)0x7fff001fefe5 = t734;
    *(uint8_t*)0x7fff001fefe4 = t735;
    *(uint8_t*)0x7fff001fefe3 = t736;
    *(uint8_t*)0x7fff001fefe2 = t737;
    *(uint8_t*)0x7fff001fefe1 = t738;
    *(uint64_t*)0x7fff001fefe0 = v7746;

    // 0x14153a79d: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v7756;

    // 0x14153a7a1: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t746;
    *(uint8_t*)0x7fff001fefd6 = t747;
    *(uint8_t*)0x7fff001fefd5 = t748;
    *(uint8_t*)0x7fff001fefd4 = t749;
    *(uint8_t*)0x7fff001fefd3 = t750;
    *(uint8_t*)0x7fff001fefd2 = t751;
    *(uint8_t*)0x7fff001fefd1 = t752;
    *(uint64_t*)0x7fff001fefd0 = v7754;

    // 0x14153a7b1: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v7824;

    // 0x14153a7c1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001fee47 = t753;
    *(uint8_t*)0x7fff001fee46 = t754;
    *(uint8_t*)0x7fff001fee45 = t755;
    *(uint8_t*)0x7fff001fee44 = t756;
    *(uint8_t*)0x7fff001fee43 = t757;
    *(uint8_t*)0x7fff001fee42 = t758;
    *(uint8_t*)0x7fff001fee41 = t759;
    *(uint64_t*)0x7fff001fee40 = v7742;

    // 0x14153a7cd: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fee60 = v7870;

    // 0x14153a7d5: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feea8 = v7824;

    // 0x14153a7e1: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001feeb8 = v7894;

    // 0x14153a7e9: mov qword ptr [r12 + 0x148], r11
    *(uint8_t*)0x7fff001fef0f = t760;
    *(uint8_t*)0x7fff001fef0e = t761;
    *(uint8_t*)0x7fff001fef0d = t762;
    *(uint8_t*)0x7fff001fef0c = t763;
    *(uint8_t*)0x7fff001fef0b = t764;
    *(uint8_t*)0x7fff001fef0a = t765;
    *(uint8_t*)0x7fff001fef09 = t766;
    *(uint64_t*)0x7fff001fef08 = v7760;

    // 0x14153a7f1: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef17 = t767;
    *(uint8_t*)0x7fff001fef16 = t768;
    *(uint8_t*)0x7fff001fef15 = t769;
    *(uint8_t*)0x7fff001fef14 = t770;
    *(uint8_t*)0x7fff001fef13 = t771;
    *(uint8_t*)0x7fff001fef12 = t772;
    *(uint8_t*)0x7fff001fef11 = t773;
    *(uint64_t*)0x7fff001fef10 = v7767;

    // 0x142693de0: mov qword ptr [rcx + 8], r9
    *(uint64_t*)0x7fff001fef88 = v7957;

    // 0x142693de4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fedc0 = v7945;

    // 0x142693de8: mov qword ptr [r12 + 0x28], rdi
    *(uint8_t*)0x7fff001fedef = t774;
    *(uint8_t*)0x7fff001fedee = t775;
    *(uint8_t*)0x7fff001feded = t776;
    *(uint8_t*)0x7fff001fedec = t777;
    *(uint8_t*)0x7fff001fedeb = t778;
    *(uint8_t*)0x7fff001fedea = t779;
    *(uint8_t*)0x7fff001fede9 = t780;
    *(uint64_t*)0x7fff001fede8 = v7953;

    // 0x142693ded: mov qword ptr [r12 + 0xe0], rsi
    *(uint64_t*)0x7fff001feea0 = v7951;

    // 0x142693df5: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fef2f = t781;
    *(uint8_t*)0x7fff001fef2e = t782;
    *(uint8_t*)0x7fff001fef2d = t783;
    *(uint8_t*)0x7fff001fef2c = t784;
    *(uint8_t*)0x7fff001fef2b = t785;
    *(uint8_t*)0x7fff001fef2a = t786;
    *(uint8_t*)0x7fff001fef29 = t787;
    *(uint64_t*)0x7fff001fef28 = v7955;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedb8 = v8037;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fede7 = t788;
    *(uint8_t*)0x7fff001fede6 = t789;
    *(uint8_t*)0x7fff001fede5 = t790;
    *(uint8_t*)0x7fff001fede4 = t791;
    *(uint8_t*)0x7fff001fede3 = t792;
    *(uint8_t*)0x7fff001fede2 = t793;
    *(uint8_t*)0x7fff001fede1 = t794;
    *(uint64_t*)0x7fff001fede0 = v8043;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fedff = t795;
    *(uint8_t*)0x7fff001fedfe = t796;
    *(uint8_t*)0x7fff001fedfd = t797;
    *(uint8_t*)0x7fff001fedfc = t798;
    *(uint8_t*)0x7fff001fedfb = t799;
    *(uint8_t*)0x7fff001fedfa = t800;
    *(uint8_t*)0x7fff001fedf9 = t801;
    *(uint64_t*)0x7fff001fedf8 = v8047;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fee00 = v8049;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee3f = t802;
    *(uint8_t*)0x7fff001fee3e = t803;
    *(uint8_t*)0x7fff001fee3d = t804;
    *(uint8_t*)0x7fff001fee3c = t805;
    *(uint8_t*)0x7fff001fee3b = t806;
    *(uint8_t*)0x7fff001fee3a = t807;
    *(uint8_t*)0x7fff001fee39 = t808;
    *(uint64_t*)0x7fff001fee38 = v8057;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001feda8 = v8069;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee40 = v8323;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001feda8 = v8337;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee58 = v8371;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001feda0 = v8384;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed9f = t809;
    *(uint8_t*)0x7fff001fed9e = t810;
    *(uint8_t*)0x7fff001fed9d = t811;
    *(uint8_t*)0x7fff001fed9c = t812;
    *(uint8_t*)0x7fff001fed9b = t813;
    *(uint8_t*)0x7fff001fed9a = t814;
    *(uint8_t*)0x7fff001fed99 = t815;
    *(uint64_t*)0x7fff001fed98 = v8087;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee70 = v8446;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fee98 = v8067;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feea0 = v8462;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feeaf = t816;
    *(uint8_t*)0x7fff001feeae = t817;
    *(uint8_t*)0x7fff001feead = t818;
    *(uint8_t*)0x7fff001feeac = t819;
    *(uint8_t*)0x7fff001feeab = t820;
    *(uint8_t*)0x7fff001feeaa = t821;
    *(uint8_t*)0x7fff001feea9 = t822;
    *(uint64_t*)0x7fff001feea8 = v8071;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001feeb0 = v8073;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feeb8 = v8075;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feed7 = t823;
    *(uint8_t*)0x7fff001feed6 = t824;
    *(uint8_t*)0x7fff001feed5 = t825;
    *(uint8_t*)0x7fff001feed4 = t826;
    *(uint8_t*)0x7fff001feed3 = t827;
    *(uint8_t*)0x7fff001feed2 = t828;
    *(uint8_t*)0x7fff001feed1 = t829;
    *(uint64_t*)0x7fff001feed0 = v8079;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feed8 = v8081;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef07 = t830;
    *(uint8_t*)0x7fff001fef06 = t831;
    *(uint8_t*)0x7fff001fef05 = t832;
    *(uint8_t*)0x7fff001fef04 = t833;
    *(uint8_t*)0x7fff001fef03 = t834;
    *(uint8_t*)0x7fff001fef02 = t835;
    *(uint8_t*)0x7fff001fef01 = t836;
    *(uint64_t*)0x7fff001fef00 = v8459;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef0f = t837;
    *(uint8_t*)0x7fff001fef0e = t838;
    *(uint8_t*)0x7fff001fef0d = t839;
    *(uint8_t*)0x7fff001fef0c = t840;
    *(uint8_t*)0x7fff001fef0b = t841;
    *(uint8_t*)0x7fff001fef0a = t842;
    *(uint8_t*)0x7fff001fef09 = t843;
    *(uint64_t*)0x7fff001fef08 = v8089;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef27 = t844;
    *(uint8_t*)0x7fff001fef26 = t845;
    *(uint8_t*)0x7fff001fef25 = t846;
    *(uint8_t*)0x7fff001fef24 = t847;
    *(uint8_t*)0x7fff001fef23 = t848;
    *(uint8_t*)0x7fff001fef22 = t849;
    *(uint8_t*)0x7fff001fef21 = t850;
    *(uint64_t*)0x7fff001fef20 = v8093;

    // 0x141a72979: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef50 = v8762;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8784;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t851;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = v8180;
    *(uint8_t*)0x7fff001fedb6 = v8181;
    *(uint8_t*)0x7fff001fedb5 = v8182;
    *(uint8_t*)0x7fff001fedb4 = v8183;
    *(uint8_t*)0x7fff001fedb3 = v8184;
    *(uint8_t*)0x7fff001fedb2 = v8185;
    *(uint8_t*)0x7fff001fedb1 = v8186;
    *(uint8_t*)0x7fff001fedaf = v8161;
    *(uint8_t*)0x7fff001fedae = v8162;
    *(uint8_t*)0x7fff001fedad = v8163;
    *(uint8_t*)0x7fff001fedac = v8164;
    *(uint8_t*)0x7fff001fedab = v8165;
    *(uint8_t*)0x7fff001fedaa = v8166;
    *(uint8_t*)0x7fff001feda9 = v8167;
    *(uint128_t*)0x7fff001feda8 = v8893;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t852;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = v8221;
    *(uint8_t*)0x7fff001fedd6 = v8222;
    *(uint8_t*)0x7fff001fedd5 = v8223;
    *(uint8_t*)0x7fff001fedd4 = v8224;
    *(uint8_t*)0x7fff001fedd3 = v8225;
    *(uint8_t*)0x7fff001fedd2 = v8226;
    *(uint8_t*)0x7fff001fedd1 = v8227;
    *(uint8_t*)0x7fff001fedcf = v8210;
    *(uint8_t*)0x7fff001fedce = v8211;
    *(uint8_t*)0x7fff001fedcd = v8212;
    *(uint8_t*)0x7fff001fedcc = v8213;
    *(uint8_t*)0x7fff001fedcb = v8214;
    *(uint8_t*)0x7fff001fedca = v8215;
    *(uint8_t*)0x7fff001fedc9 = v8216;
    *(uint128_t*)0x7fff001fedc8 = v8970;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t853;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v8327;
    *(uint8_t*)0x7fff001fee16 = v8328;
    *(uint8_t*)0x7fff001fee15 = v8329;
    *(uint8_t*)0x7fff001fee14 = v8330;
    *(uint8_t*)0x7fff001fee13 = v8331;
    *(uint8_t*)0x7fff001fee12 = v8332;
    *(uint8_t*)0x7fff001fee11 = v8333;
    *(uint8_t*)0x7fff001fee0f = v8289;
    *(uint8_t*)0x7fff001fee0e = v8290;
    *(uint8_t*)0x7fff001fee0d = v8291;
    *(uint8_t*)0x7fff001fee0c = v8292;
    *(uint8_t*)0x7fff001fee0b = v8293;
    *(uint8_t*)0x7fff001fee0a = v8294;
    *(uint8_t*)0x7fff001fee09 = v8295;
    *(uint128_t*)0x7fff001fee08 = v9123;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t854;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v8539;
    *(uint8_t*)0x7fff001fee86 = v8540;
    *(uint8_t*)0x7fff001fee85 = v8541;
    *(uint8_t*)0x7fff001fee84 = v8542;
    *(uint8_t*)0x7fff001fee83 = v8543;
    *(uint8_t*)0x7fff001fee82 = v8544;
    *(uint8_t*)0x7fff001fee81 = v8545;
    *(uint8_t*)0x7fff001fee7f = v8528;
    *(uint8_t*)0x7fff001fee7e = v8529;
    *(uint8_t*)0x7fff001fee7d = v8530;
    *(uint8_t*)0x7fff001fee7c = v8531;
    *(uint8_t*)0x7fff001fee7b = v8532;
    *(uint8_t*)0x7fff001fee7a = v8533;
    *(uint8_t*)0x7fff001fee79 = v8534;
    *(uint128_t*)0x7fff001fee78 = v9390;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t855;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v8580;
    *(uint8_t*)0x7fff001feea6 = v8581;
    *(uint8_t*)0x7fff001feea5 = v8582;
    *(uint8_t*)0x7fff001feea4 = v8583;
    *(uint8_t*)0x7fff001feea3 = v8584;
    *(uint8_t*)0x7fff001feea2 = v8585;
    *(uint8_t*)0x7fff001feea1 = v8586;
    *(uint8_t*)0x7fff001fee9f = v8561;
    *(uint8_t*)0x7fff001fee9e = v8562;
    *(uint8_t*)0x7fff001fee9d = v8563;
    *(uint8_t*)0x7fff001fee9c = v8564;
    *(uint8_t*)0x7fff001fee9b = v8565;
    *(uint8_t*)0x7fff001fee9a = v8566;
    *(uint8_t*)0x7fff001fee99 = v8567;
    *(uint128_t*)0x7fff001fee98 = v9467;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t856;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v8640;
    *(uint8_t*)0x7fff001feed6 = v8641;
    *(uint8_t*)0x7fff001feed5 = v8642;
    *(uint8_t*)0x7fff001feed4 = v8643;
    *(uint8_t*)0x7fff001feed3 = v8644;
    *(uint8_t*)0x7fff001feed2 = v8645;
    *(uint8_t*)0x7fff001feed1 = v8646;
    *(uint8_t*)0x7fff001feecf = v8621;
    *(uint8_t*)0x7fff001feece = v8622;
    *(uint8_t*)0x7fff001feecd = v8623;
    *(uint8_t*)0x7fff001feecc = v8624;
    *(uint8_t*)0x7fff001feecb = v8625;
    *(uint8_t*)0x7fff001feeca = v8626;
    *(uint8_t*)0x7fff001feec9 = v8627;
    *(uint128_t*)0x7fff001feec8 = v9582;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t857;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v8670;
    *(uint8_t*)0x7fff001feee6 = v8671;
    *(uint8_t*)0x7fff001feee5 = v8672;
    *(uint8_t*)0x7fff001feee4 = v8673;
    *(uint8_t*)0x7fff001feee3 = v8674;
    *(uint8_t*)0x7fff001feee2 = v8675;
    *(uint8_t*)0x7fff001feee1 = v8676;
    *(uint8_t*)0x7fff001feedf = v8651;
    *(uint8_t*)0x7fff001feede = v8652;
    *(uint8_t*)0x7fff001feedd = v8653;
    *(uint8_t*)0x7fff001feedc = v8654;
    *(uint8_t*)0x7fff001feedb = v8655;
    *(uint8_t*)0x7fff001feeda = v8656;
    *(uint8_t*)0x7fff001feed9 = v8657;
    *(uint128_t*)0x7fff001feed8 = v9621;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t858;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v8681;
    *(uint8_t*)0x7fff001feef6 = v8682;
    *(uint8_t*)0x7fff001feef5 = v8683;
    *(uint8_t*)0x7fff001feef4 = v8684;
    *(uint8_t*)0x7fff001feef3 = v8685;
    *(uint8_t*)0x7fff001feef2 = v8686;
    *(uint8_t*)0x7fff001feef1 = v8687;
    *(uint8_t*)0x7fff001feeef = v8662;
    *(uint8_t*)0x7fff001feeee = v8663;
    *(uint8_t*)0x7fff001feeed = v8664;
    *(uint8_t*)0x7fff001feeec = v8665;
    *(uint8_t*)0x7fff001feeeb = v8666;
    *(uint8_t*)0x7fff001feeea = v8667;
    *(uint8_t*)0x7fff001feee9 = v8668;
    *(uint128_t*)0x7fff001feee8 = v9660;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401136da: mov qword ptr [rcx - 8], rax
    *(uint8_t*)0x7fff001fef77 = t859;
    *(uint8_t*)0x7fff001fef76 = t860;
    *(uint8_t*)0x7fff001fef75 = t861;
    *(uint8_t*)0x7fff001fef74 = t862;
    *(uint8_t*)0x7fff001fef73 = t863;
    *(uint8_t*)0x7fff001fef72 = t864;
    *(uint8_t*)0x7fff001fef71 = t865;
    *(uint64_t*)0x7fff001fef70 = v9794;

    // 0x1401136ea: mov qword ptr [rdx + 0x373f55], rax
    *(uint64_t*)0x140377d18 = v9811;

    // 0x1401136f5: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fee28 = v9835;

    // 0x140113704: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v9854;

    // 0x1403ddf01: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v9878;

    // 0x141532d4a: mov qword ptr [r12 + 0x28], rcx
    *(uint64_t*)0x7fff001fedb0 = v9895;

    // 0x141532d62: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef18 = v9919;

    // 0x1416a2760: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fed88 = v9949;

    // 0x14022292e: push rbp
    *(uint64_t*)0x7fff001fed70 = v9941;

    // 0x140222940: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fed58 = v10009;

    // 0x14022294c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fed40 = v10022;

    // 0x140222958: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fed30 = v10035;

    // 0x140222964: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fed60 = v10048;

    // 0x140222983: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fed50 = v10067;

    // 0x140222990: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fed38 = v10091;

    // 0x1402229a3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1402229b4: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1402229bd: test bl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1402229ca: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fed48 = v10007;

    // 0x1402229d2: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1402229e2: cmp r15b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1402229fd: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a09: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a0f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a15: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a1b: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140222a35: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140222a3f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a45: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a55: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a5b: test bl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a67: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a86: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222a98: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a9e: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222aa4: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222aaa: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222ae0: cmp byte ptr [rbp - 1], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222aec: test r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222af4: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fed88 = v10528;

    // 0x140222afc: mov qword ptr [r12 + 0x80], rdx
    *(uint64_t*)0x7fff001fee08 = v10541;

    // 0x140222b0d: mov qword ptr [r12 + 0x88], r8
    *(uint64_t*)0x7fff001fee10 = v10517;

    // 0x140222b15: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee70 = v10556;

    // 0x140222b21: mov qword ptr [r12 + 0x100], rax
    *(uint64_t*)0x7fff001fee88 = v10580;

    // 0x140222b29: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001feea8 = v10519;

    // 0x140222b3c: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v10606;

    // 0x1417ff7b8: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef1f = t866;
    *(uint8_t*)0x7fff001fef1e = t867;
    *(uint8_t*)0x7fff001fef1d = t868;
    *(uint8_t*)0x7fff001fef1c = t869;
    *(uint8_t*)0x7fff001fef1b = t870;
    *(uint8_t*)0x7fff001fef1a = t871;
    *(uint8_t*)0x7fff001fef19 = t872;
    *(uint64_t*)0x7fff001fef18 = v10666;

    // 0x1417ff7d3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fef28 = v10690;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v10712;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t873;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v10680;
    *(uint8_t*)0x7fff001fef56 = v10681;
    *(uint8_t*)0x7fff001fef55 = v10682;
    *(uint8_t*)0x7fff001fef54 = v10683;
    *(uint8_t*)0x7fff001fef53 = v10684;
    *(uint8_t*)0x7fff001fef52 = v10685;
    *(uint8_t*)0x7fff001fef51 = v10686;
    *(uint8_t*)0x7fff001fef4f = v10669;
    *(uint8_t*)0x7fff001fef4e = v10670;
    *(uint8_t*)0x7fff001fef4d = v10671;
    *(uint8_t*)0x7fff001fef4c = v10672;
    *(uint8_t*)0x7fff001fef4b = v10673;
    *(uint8_t*)0x7fff001fef4a = v10674;
    *(uint8_t*)0x7fff001fef49 = v10675;
    *(uint128_t*)0x7fff001fef48 = v10738;
    *(uint8_t*)0x7fff001fef27 = v8681;
    *(uint8_t*)0x7fff001fef26 = v8682;
    *(uint8_t*)0x7fff001fef25 = v8683;
    *(uint8_t*)0x7fff001fef24 = v8684;
    *(uint8_t*)0x7fff001fef23 = v8685;
    *(uint8_t*)0x7fff001fef22 = v8686;
    *(uint8_t*)0x7fff001fef21 = v8687;
    *(uint8_t*)0x7fff001fef1f = v8662;
    *(uint8_t*)0x7fff001fef1e = v8663;
    *(uint8_t*)0x7fff001fef1d = v8664;
    *(uint8_t*)0x7fff001fef1c = v8665;
    *(uint8_t*)0x7fff001fef1b = v8666;
    *(uint8_t*)0x7fff001fef1a = v8667;
    *(uint8_t*)0x7fff001fef19 = v8668;
    *(uint128_t*)0x7fff001fef18 = v9660;
    *(uint8_t*)0x7fff001fef17 = v8670;
    *(uint8_t*)0x7fff001fef16 = v8671;
    *(uint8_t*)0x7fff001fef15 = v8672;
    *(uint8_t*)0x7fff001fef14 = v8673;
    *(uint8_t*)0x7fff001fef13 = v8674;
    *(uint8_t*)0x7fff001fef12 = v8675;
    *(uint8_t*)0x7fff001fef11 = v8676;
    *(uint8_t*)0x7fff001fef0f = v8651;
    *(uint8_t*)0x7fff001fef0e = v8652;
    *(uint8_t*)0x7fff001fef0d = v8653;
    *(uint8_t*)0x7fff001fef0c = v8654;
    *(uint8_t*)0x7fff001fef0b = v8655;
    *(uint8_t*)0x7fff001fef0a = v8656;
    *(uint8_t*)0x7fff001fef09 = v8657;
    *(uint128_t*)0x7fff001fef08 = v9621;
    *(uint8_t*)0x7fff001fef07 = v8640;
    *(uint8_t*)0x7fff001fef06 = v8641;
    *(uint8_t*)0x7fff001fef05 = v8642;
    *(uint8_t*)0x7fff001fef04 = v8643;
    *(uint8_t*)0x7fff001fef03 = v8644;
    *(uint8_t*)0x7fff001fef02 = v8645;
    *(uint8_t*)0x7fff001fef01 = v8646;
    *(uint8_t*)0x7fff001feeff = v8621;
    *(uint8_t*)0x7fff001feefe = v8622;
    *(uint8_t*)0x7fff001feefd = v8623;
    *(uint8_t*)0x7fff001feefc = v8624;
    *(uint8_t*)0x7fff001feefb = v8625;
    *(uint8_t*)0x7fff001feefa = v8626;
    *(uint8_t*)0x7fff001feef9 = v8627;
    *(uint128_t*)0x7fff001feef8 = v9582;
    *(uint8_t*)0x7fff001feed7 = v8580;
    *(uint8_t*)0x7fff001feed6 = v8581;
    *(uint8_t*)0x7fff001feed5 = v8582;
    *(uint8_t*)0x7fff001feed4 = v8583;
    *(uint8_t*)0x7fff001feed3 = v8584;
    *(uint8_t*)0x7fff001feed2 = v8585;
    *(uint8_t*)0x7fff001feed1 = v8586;
    *(uint8_t*)0x7fff001feecf = v8561;
    *(uint8_t*)0x7fff001feece = v8562;
    *(uint8_t*)0x7fff001feecd = v8563;
    *(uint8_t*)0x7fff001feecc = v8564;
    *(uint8_t*)0x7fff001feecb = v8565;
    *(uint8_t*)0x7fff001feeca = v8566;
    *(uint8_t*)0x7fff001feec9 = v8567;
    *(uint128_t*)0x7fff001feec8 = v9467;
    *(uint8_t*)0x7fff001feeb7 = v8539;
    *(uint8_t*)0x7fff001feeb6 = v8540;
    *(uint8_t*)0x7fff001feeb5 = v8541;
    *(uint8_t*)0x7fff001feeb4 = v8542;
    *(uint8_t*)0x7fff001feeb3 = v8543;
    *(uint8_t*)0x7fff001feeb2 = v8544;
    *(uint8_t*)0x7fff001feeb1 = v8545;
    *(uint8_t*)0x7fff001feeaf = v8528;
    *(uint8_t*)0x7fff001feeae = v8529;
    *(uint8_t*)0x7fff001feead = v8530;
    *(uint8_t*)0x7fff001feeac = v8531;
    *(uint8_t*)0x7fff001feeab = v8532;
    *(uint8_t*)0x7fff001feeaa = v8533;
    *(uint8_t*)0x7fff001feea9 = v8534;
    *(uint128_t*)0x7fff001feea8 = v9390;
    *(uint8_t*)0x7fff001fee07 = v8221;
    *(uint8_t*)0x7fff001fee06 = v8222;
    *(uint8_t*)0x7fff001fee05 = v8223;
    *(uint8_t*)0x7fff001fee04 = v8224;
    *(uint8_t*)0x7fff001fee03 = v8225;
    *(uint8_t*)0x7fff001fee02 = v8226;
    *(uint8_t*)0x7fff001fee01 = v8227;
    *(uint8_t*)0x7fff001fedff = v8210;
    *(uint8_t*)0x7fff001fedfe = v8211;
    *(uint8_t*)0x7fff001fedfd = v8212;
    *(uint8_t*)0x7fff001fedfc = v8213;
    *(uint8_t*)0x7fff001fedfb = v8214;
    *(uint8_t*)0x7fff001fedfa = v8215;
    *(uint8_t*)0x7fff001fedf9 = v8216;
    *(uint128_t*)0x7fff001fedf8 = v8970;

    // 0x140214e64: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001fee3f = t874;
    *(uint8_t*)0x7fff001fee3e = t875;
    *(uint8_t*)0x7fff001fee3d = t876;
    *(uint8_t*)0x7fff001fee3c = t877;
    *(uint8_t*)0x7fff001fee3b = t878;
    *(uint8_t*)0x7fff001fee3a = t879;
    *(uint8_t*)0x7fff001fee39 = t880;
    *(uint64_t*)0x7fff001fee38 = v11539;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedc0 = v11577;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fede8 = v11583;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee07 = t881;
    *(uint8_t*)0x7fff001fee06 = t882;
    *(uint8_t*)0x7fff001fee05 = t883;
    *(uint8_t*)0x7fff001fee04 = t884;
    *(uint8_t*)0x7fff001fee03 = t885;
    *(uint8_t*)0x7fff001fee02 = t886;
    *(uint8_t*)0x7fff001fee01 = t887;
    *(uint64_t*)0x7fff001fee00 = v11587;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fee08 = v11589;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee47 = t888;
    *(uint8_t*)0x7fff001fee46 = t889;
    *(uint8_t*)0x7fff001fee45 = t890;
    *(uint8_t*)0x7fff001fee44 = t891;
    *(uint8_t*)0x7fff001fee43 = t892;
    *(uint8_t*)0x7fff001fee42 = t893;
    *(uint8_t*)0x7fff001fee41 = t894;
    *(uint64_t*)0x7fff001fee40 = v11597;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fedb0 = v11609;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee48 = v11852;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fedb0 = v11866;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee60 = v11900;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001feda8 = v11913;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001feda7 = t895;
    *(uint8_t*)0x7fff001feda6 = t896;
    *(uint8_t*)0x7fff001feda5 = t897;
    *(uint8_t*)0x7fff001feda4 = t898;
    *(uint8_t*)0x7fff001feda3 = t899;
    *(uint8_t*)0x7fff001feda2 = t900;
    *(uint8_t*)0x7fff001feda1 = t901;
    *(uint64_t*)0x7fff001feda0 = v11627;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee78 = v11975;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001feea0 = v11607;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feea8 = v11991;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feeb7 = t902;
    *(uint8_t*)0x7fff001feeb6 = t903;
    *(uint8_t*)0x7fff001feeb5 = t904;
    *(uint8_t*)0x7fff001feeb4 = t905;
    *(uint8_t*)0x7fff001feeb3 = t906;
    *(uint8_t*)0x7fff001feeb2 = t907;
    *(uint8_t*)0x7fff001feeb1 = t908;
    *(uint64_t*)0x7fff001feeb0 = v11611;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001feeb8 = v11613;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feec0 = v11615;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feedf = t909;
    *(uint8_t*)0x7fff001feede = t910;
    *(uint8_t*)0x7fff001feedd = t911;
    *(uint8_t*)0x7fff001feedc = t912;
    *(uint8_t*)0x7fff001feedb = t913;
    *(uint8_t*)0x7fff001feeda = t914;
    *(uint8_t*)0x7fff001feed9 = t915;
    *(uint64_t*)0x7fff001feed8 = v11619;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feee0 = v11621;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef0f = t916;
    *(uint8_t*)0x7fff001fef0e = t917;
    *(uint8_t*)0x7fff001fef0d = t918;
    *(uint8_t*)0x7fff001fef0c = t919;
    *(uint8_t*)0x7fff001fef0b = t920;
    *(uint8_t*)0x7fff001fef0a = t921;
    *(uint8_t*)0x7fff001fef09 = t922;
    *(uint64_t*)0x7fff001fef08 = v11988;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef17 = t923;
    *(uint8_t*)0x7fff001fef16 = t924;
    *(uint8_t*)0x7fff001fef15 = t925;
    *(uint8_t*)0x7fff001fef14 = t926;
    *(uint8_t*)0x7fff001fef13 = t927;
    *(uint8_t*)0x7fff001fef12 = t928;
    *(uint8_t*)0x7fff001fef11 = t929;
    *(uint64_t*)0x7fff001fef10 = v11629;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef2f = t930;
    *(uint8_t*)0x7fff001fef2e = t931;
    *(uint8_t*)0x7fff001fef2d = t932;
    *(uint8_t*)0x7fff001fef2c = t933;
    *(uint8_t*)0x7fff001fef2b = t934;
    *(uint8_t*)0x7fff001fef2a = t935;
    *(uint8_t*)0x7fff001fef29 = t936;
    *(uint64_t*)0x7fff001fef28 = v11633;

    // 0x141e911e6: push rbp
    *(uint8_t*)0x7fff001fedb7 = t909;
    *(uint8_t*)0x7fff001fedb6 = t910;
    *(uint8_t*)0x7fff001fedb5 = t911;
    *(uint8_t*)0x7fff001fedb4 = t912;
    *(uint8_t*)0x7fff001fedb3 = t913;
    *(uint8_t*)0x7fff001fedb2 = t914;
    *(uint8_t*)0x7fff001fedb1 = t915;
    *(uint64_t*)0x7fff001fedb0 = v11619;

    // 0x141e9121b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fed97 = t937;
    *(uint8_t*)0x7fff001fed96 = t938;
    *(uint8_t*)0x7fff001fed95 = t939;
    *(uint8_t*)0x7fff001fed94 = t940;
    *(uint8_t*)0x7fff001fed93 = t941;
    *(uint8_t*)0x7fff001fed92 = t942;
    *(uint8_t*)0x7fff001fed91 = t943;
    *(uint64_t*)0x7fff001fed90 = v12310;

    // 0x141e91227: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fed8f = t944;
    *(uint8_t*)0x7fff001fed8e = t945;
    *(uint8_t*)0x7fff001fed8d = t946;
    *(uint8_t*)0x7fff001fed8c = t947;
    *(uint8_t*)0x7fff001fed8b = t948;
    *(uint8_t*)0x7fff001fed8a = t949;
    *(uint8_t*)0x7fff001fed89 = t950;
    *(uint64_t*)0x7fff001fed88 = v12323;

    // 0x141e91235: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e91239: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91265: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001feda0 = v12388;

    // 0x141e91276: mov word ptr [r15], di
    *(uint8_t*)0x7fff001ff03e = 0xff;
    *(uint8_t*)0x7fff001ff03d = 0xff;
    *(uint16_t*)0x7fff001ff03d = 0xffff;

    // 0x141e9127a: mov dword ptr [rax], 0xffffffff
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0xff;
    *(uint8_t*)0x7fff001ff03a = 0xff;
    *(uint8_t*)0x7fff001ff039 = 0xff;
    *(uint32_t*)0x7fff001ff039 = 0xffffffff;

    // 0x141e91280: cmp rdx, 2
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x141e912ac: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001feda8 = v12468;

    // 0x141e912b7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fed98 = v12481;

    // 0x141e912c2: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141e912cc: mov byte ptr [rax], r14b
    *(uint8_t*)0x7fff001ff03f = 0x80;

    // 0x141e9130a: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee0f = t951;
    *(uint8_t*)0x7fff001fee0e = t952;
    *(uint8_t*)0x7fff001fee0d = t953;
    *(uint8_t*)0x7fff001fee0c = t954;
    *(uint8_t*)0x7fff001fee0b = t955;
    *(uint8_t*)0x7fff001fee0a = t956;
    *(uint8_t*)0x7fff001fee09 = t957;
    *(uint64_t*)0x7fff001fee08 = v12550;

    // 0x141e9130f: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee47 = t958;
    *(uint8_t*)0x7fff001fee46 = t959;
    *(uint8_t*)0x7fff001fee45 = t960;
    *(uint8_t*)0x7fff001fee44 = t961;
    *(uint8_t*)0x7fff001fee43 = t962;
    *(uint8_t*)0x7fff001fee42 = t963;
    *(uint8_t*)0x7fff001fee41 = t964;
    *(uint64_t*)0x7fff001fee40 = v12548;

    // 0x141e9131b: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feea8 = v12576;

    // 0x141e91323: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fef0f = t965;
    *(uint8_t*)0x7fff001fef0e = t966;
    *(uint8_t*)0x7fff001fef0d = t967;
    *(uint8_t*)0x7fff001fef0c = t968;
    *(uint8_t*)0x7fff001fef0b = t969;
    *(uint8_t*)0x7fff001fef0a = t970;
    *(uint8_t*)0x7fff001fef09 = t971;
    *(uint64_t*)0x7fff001fef08 = v12542;

    // 0x141e9132b: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef17 = t972;
    *(uint8_t*)0x7fff001fef16 = t973;
    *(uint8_t*)0x7fff001fef15 = t974;
    *(uint8_t*)0x7fff001fef14 = t975;
    *(uint8_t*)0x7fff001fef13 = t976;
    *(uint8_t*)0x7fff001fef12 = t977;
    *(uint8_t*)0x7fff001fef11 = t978;
    *(uint64_t*)0x7fff001fef10 = v12546;

    // 0x141e91333: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef57 = t979;
    *(uint8_t*)0x7fff001fef56 = t980;
    *(uint8_t*)0x7fff001fef55 = t981;
    *(uint8_t*)0x7fff001fef54 = t982;
    *(uint8_t*)0x7fff001fef53 = t983;
    *(uint8_t*)0x7fff001fef52 = t984;
    *(uint8_t*)0x7fff001fef51 = t985;
    *(uint64_t*)0x7fff001fef50 = v12552;

    // 0x141e9134b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fef60 = v12633;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v12660;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t986;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v12623;
    *(uint8_t*)0x7fff001fefd6 = v12624;
    *(uint8_t*)0x7fff001fefd5 = v12625;
    *(uint8_t*)0x7fff001fefd4 = v12626;
    *(uint8_t*)0x7fff001fefd3 = v12627;
    *(uint8_t*)0x7fff001fefd2 = v12628;
    *(uint8_t*)0x7fff001fefd1 = v12629;
    *(uint8_t*)0x7fff001fefcf = v12612;
    *(uint8_t*)0x7fff001fefce = v12613;
    *(uint8_t*)0x7fff001fefcd = v12614;
    *(uint8_t*)0x7fff001fefcc = v12615;
    *(uint8_t*)0x7fff001fefcb = v12616;
    *(uint8_t*)0x7fff001fefca = v12617;
    *(uint8_t*)0x7fff001fefc9 = v12618;
    *(uint128_t*)0x7fff001fefc8 = v12686;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t987;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v12210;
    *(uint8_t*)0x7fff001fefa6 = v12211;
    *(uint8_t*)0x7fff001fefa5 = v12212;
    *(uint8_t*)0x7fff001fefa4 = v12213;
    *(uint8_t*)0x7fff001fefa3 = v12214;
    *(uint8_t*)0x7fff001fefa2 = v12215;
    *(uint8_t*)0x7fff001fefa1 = v12216;
    *(uint8_t*)0x7fff001fef9f = v12191;
    *(uint8_t*)0x7fff001fef9e = v12192;
    *(uint8_t*)0x7fff001fef9d = v12193;
    *(uint8_t*)0x7fff001fef9c = v12194;
    *(uint8_t*)0x7fff001fef9b = v12195;
    *(uint8_t*)0x7fff001fef9a = v12196;
    *(uint8_t*)0x7fff001fef99 = v12197;
    *(uint128_t*)0x7fff001fef98 = v12777;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t988;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v12199;
    *(uint8_t*)0x7fff001fef96 = v12200;
    *(uint8_t*)0x7fff001fef95 = v12201;
    *(uint8_t*)0x7fff001fef94 = v12202;
    *(uint8_t*)0x7fff001fef93 = v12203;
    *(uint8_t*)0x7fff001fef92 = v12204;
    *(uint8_t*)0x7fff001fef91 = v12205;
    *(uint8_t*)0x7fff001fef8f = v12601;
    *(uint8_t*)0x7fff001fef8e = v12602;
    *(uint8_t*)0x7fff001fef8d = v12603;
    *(uint8_t*)0x7fff001fef8c = v12604;
    *(uint8_t*)0x7fff001fef8b = v12605;
    *(uint8_t*)0x7fff001fef8a = v12606;
    *(uint8_t*)0x7fff001fef89 = v12607;
    *(uint128_t*)0x7fff001fef88 = v12808;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t989;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v12590;
    *(uint8_t*)0x7fff001fef86 = v12591;
    *(uint8_t*)0x7fff001fef85 = v12592;
    *(uint8_t*)0x7fff001fef84 = v12593;
    *(uint8_t*)0x7fff001fef83 = v12594;
    *(uint8_t*)0x7fff001fef82 = v12595;
    *(uint8_t*)0x7fff001fef81 = v12596;
    *(uint8_t*)0x7fff001fef7f = v12150;
    *(uint8_t*)0x7fff001fef7e = v12151;
    *(uint8_t*)0x7fff001fef7d = v12152;
    *(uint8_t*)0x7fff001fef7c = v12153;
    *(uint8_t*)0x7fff001fef7b = v12154;
    *(uint8_t*)0x7fff001fef7a = v12155;
    *(uint8_t*)0x7fff001fef79 = v12156;
    *(uint128_t*)0x7fff001fef78 = v12839;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t990;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v12109;
    *(uint8_t*)0x7fff001fef56 = v12110;
    *(uint8_t*)0x7fff001fef55 = v12111;
    *(uint8_t*)0x7fff001fef54 = v12112;
    *(uint8_t*)0x7fff001fef53 = v12113;
    *(uint8_t*)0x7fff001fef52 = v12114;
    *(uint8_t*)0x7fff001fef51 = v12115;
    *(uint8_t*)0x7fff001fef4f = v12090;
    *(uint8_t*)0x7fff001fef4e = v12091;
    *(uint8_t*)0x7fff001fef4d = v12092;
    *(uint8_t*)0x7fff001fef4c = v12093;
    *(uint8_t*)0x7fff001fef4b = v12094;
    *(uint8_t*)0x7fff001fef4a = v12095;
    *(uint8_t*)0x7fff001fef49 = v12096;
    *(uint128_t*)0x7fff001fef48 = v12930;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t991;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v12068;
    *(uint8_t*)0x7fff001fef36 = v12069;
    *(uint8_t*)0x7fff001fef35 = v12070;
    *(uint8_t*)0x7fff001fef34 = v12071;
    *(uint8_t*)0x7fff001fef33 = v12072;
    *(uint8_t*)0x7fff001fef32 = v12073;
    *(uint8_t*)0x7fff001fef31 = v12074;
    *(uint8_t*)0x7fff001fef2f = v12057;
    *(uint8_t*)0x7fff001fef2e = v12058;
    *(uint8_t*)0x7fff001fef2d = v12059;
    *(uint8_t*)0x7fff001fef2c = v12060;
    *(uint8_t*)0x7fff001fef2b = v12061;
    *(uint8_t*)0x7fff001fef2a = v12062;
    *(uint8_t*)0x7fff001fef29 = v12063;
    *(uint128_t*)0x7fff001fef28 = v12991;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t992;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v11856;
    *(uint8_t*)0x7fff001feec6 = v11857;
    *(uint8_t*)0x7fff001feec5 = v11858;
    *(uint8_t*)0x7fff001feec4 = v11859;
    *(uint8_t*)0x7fff001feec3 = v11860;
    *(uint8_t*)0x7fff001feec2 = v11861;
    *(uint8_t*)0x7fff001feec1 = v11862;
    *(uint8_t*)0x7fff001feebf = v12566;
    *(uint8_t*)0x7fff001feebe = v12567;
    *(uint8_t*)0x7fff001feebd = v12568;
    *(uint8_t*)0x7fff001feebc = v12569;
    *(uint8_t*)0x7fff001feebb = v12570;
    *(uint8_t*)0x7fff001feeba = v12571;
    *(uint8_t*)0x7fff001feeb9 = v12572;
    *(uint128_t*)0x7fff001feeb8 = v13202;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t993;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v12555;
    *(uint8_t*)0x7fff001fee86 = v12556;
    *(uint8_t*)0x7fff001fee85 = v12557;
    *(uint8_t*)0x7fff001fee84 = v12558;
    *(uint8_t*)0x7fff001fee83 = v12559;
    *(uint8_t*)0x7fff001fee82 = v12560;
    *(uint8_t*)0x7fff001fee81 = v12561;
    *(uint8_t*)0x7fff001fee7f = v11739;
    *(uint8_t*)0x7fff001fee7e = v11740;
    *(uint8_t*)0x7fff001fee7d = v11741;
    *(uint8_t*)0x7fff001fee7c = v11742;
    *(uint8_t*)0x7fff001fee7b = v11743;
    *(uint8_t*)0x7fff001fee7a = v11744;
    *(uint8_t*)0x7fff001fee79 = v11745;
    *(uint128_t*)0x7fff001fee78 = v13323;

    // 0x14021f2fc: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t994;
    *(uint8_t*)0x7fff001fef36 = t995;
    *(uint8_t*)0x7fff001fef35 = t996;
    *(uint8_t*)0x7fff001fef34 = t997;
    *(uint8_t*)0x7fff001fef33 = t998;
    *(uint8_t*)0x7fff001fef32 = t999;
    *(uint8_t*)0x7fff001fef31 = t1000;
    *(uint64_t*)0x7fff001fef30 = v13494;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v13532;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v13538;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = t1001;
    *(uint8_t*)0x7fff001fee8e = t1002;
    *(uint8_t*)0x7fff001fee8d = t1003;
    *(uint8_t*)0x7fff001fee8c = t1004;
    *(uint8_t*)0x7fff001fee8b = t1005;
    *(uint8_t*)0x7fff001fee8a = t1006;
    *(uint8_t*)0x7fff001fee89 = t1007;
    *(uint64_t*)0x7fff001fee88 = v13542;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1008;
    *(uint8_t*)0x7fff001fee96 = t1009;
    *(uint8_t*)0x7fff001fee95 = t1010;
    *(uint8_t*)0x7fff001fee94 = t1011;
    *(uint8_t*)0x7fff001fee93 = t1012;
    *(uint8_t*)0x7fff001fee92 = t1013;
    *(uint8_t*)0x7fff001fee91 = t1014;
    *(uint64_t*)0x7fff001fee90 = v13544;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1015;
    *(uint8_t*)0x7fff001feece = t1016;
    *(uint8_t*)0x7fff001feecd = t1017;
    *(uint8_t*)0x7fff001feecc = t1018;
    *(uint8_t*)0x7fff001feecb = t1019;
    *(uint8_t*)0x7fff001feeca = t1020;
    *(uint8_t*)0x7fff001feec9 = t1021;
    *(uint64_t*)0x7fff001feec8 = v13552;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13564;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v13807;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v13821;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v13855;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v13868;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1022;
    *(uint8_t*)0x7fff001fee26 = t1023;
    *(uint8_t*)0x7fff001fee25 = t1024;
    *(uint8_t*)0x7fff001fee24 = t1025;
    *(uint8_t*)0x7fff001fee23 = t1026;
    *(uint8_t*)0x7fff001fee22 = t1027;
    *(uint8_t*)0x7fff001fee21 = t1028;
    *(uint64_t*)0x7fff001fee20 = v13582;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v13930;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v13562;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v13946;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1029;
    *(uint8_t*)0x7fff001fef3e = t1030;
    *(uint8_t*)0x7fff001fef3d = t1031;
    *(uint8_t*)0x7fff001fef3c = t1032;
    *(uint8_t*)0x7fff001fef3b = t1033;
    *(uint8_t*)0x7fff001fef3a = t1034;
    *(uint8_t*)0x7fff001fef39 = t1035;
    *(uint64_t*)0x7fff001fef38 = v13566;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1036;
    *(uint8_t*)0x7fff001fef46 = t1037;
    *(uint8_t*)0x7fff001fef45 = t1038;
    *(uint8_t*)0x7fff001fef44 = t1039;
    *(uint8_t*)0x7fff001fef43 = t1040;
    *(uint8_t*)0x7fff001fef42 = t1041;
    *(uint8_t*)0x7fff001fef41 = t1042;
    *(uint64_t*)0x7fff001fef40 = v13568;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v13570;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1043;
    *(uint8_t*)0x7fff001fef66 = t1044;
    *(uint8_t*)0x7fff001fef65 = t1045;
    *(uint8_t*)0x7fff001fef64 = t1046;
    *(uint8_t*)0x7fff001fef63 = t1047;
    *(uint8_t*)0x7fff001fef62 = t1048;
    *(uint8_t*)0x7fff001fef61 = t1049;
    *(uint64_t*)0x7fff001fef60 = v13574;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v13576;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1050;
    *(uint8_t*)0x7fff001fef96 = t1051;
    *(uint8_t*)0x7fff001fef95 = t1052;
    *(uint8_t*)0x7fff001fef94 = t1053;
    *(uint8_t*)0x7fff001fef93 = t1054;
    *(uint8_t*)0x7fff001fef92 = t1055;
    *(uint8_t*)0x7fff001fef91 = t1056;
    *(uint64_t*)0x7fff001fef90 = v13943;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1057;
    *(uint8_t*)0x7fff001fef9e = t1058;
    *(uint8_t*)0x7fff001fef9d = t1059;
    *(uint8_t*)0x7fff001fef9c = t1060;
    *(uint8_t*)0x7fff001fef9b = t1061;
    *(uint8_t*)0x7fff001fef9a = t1062;
    *(uint8_t*)0x7fff001fef99 = t1063;
    *(uint64_t*)0x7fff001fef98 = v13584;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t1064;
    *(uint8_t*)0x7fff001fefb6 = t1065;
    *(uint8_t*)0x7fff001fefb5 = t1066;
    *(uint8_t*)0x7fff001fefb4 = t1067;
    *(uint8_t*)0x7fff001fefb3 = t1068;
    *(uint8_t*)0x7fff001fefb2 = t1069;
    *(uint8_t*)0x7fff001fefb1 = t1070;
    *(uint64_t*)0x7fff001fefb0 = v13588;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140440b27: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14217;

    // 0x1401bd03f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14250;

    // 0x1401bd050: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14271;

    // 0x14217e869: push rbp
    *(uint8_t*)0x7fff001fee37 = t1043;
    *(uint8_t*)0x7fff001fee36 = t1044;
    *(uint8_t*)0x7fff001fee35 = t1045;
    *(uint8_t*)0x7fff001fee34 = t1046;
    *(uint8_t*)0x7fff001fee33 = t1047;
    *(uint8_t*)0x7fff001fee32 = t1048;
    *(uint8_t*)0x7fff001fee31 = t1049;
    *(uint64_t*)0x7fff001fee30 = v13574;

    // 0x14217e89e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfda2faa75515f276;

    // 0x14217e8af: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x93edea407633df21;

    // 0x14217e8c5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x93edea407633df22;

    // 0x14217e8db: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3686fffd8a3c8432;

    // 0x14217e8e1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14421;

    // 0x14217e8f1: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3686fffd8a3c8431;

    // 0x14217e90d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14451;

    // 0x14217e93c: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v14524;

    // 0x14217e948: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v14537;

    // 0x14217e954: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14550;

    // 0x14217e965: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t1071;
    *(uint8_t*)0x7fff001fecee = t1072;
    *(uint8_t*)0x7fff001feced = t1073;
    *(uint8_t*)0x7fff001fecec = t1074;
    *(uint8_t*)0x7fff001feceb = t1075;
    *(uint8_t*)0x7fff001fecea = t1076;
    *(uint8_t*)0x7fff001fece9 = t1077;
    *(uint64_t*)0x7fff001fece8 = v14565;

    // 0x14217e974: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t1078;
    *(uint8_t*)0x7fff001fecce = t1079;
    *(uint8_t*)0x7fff001feccd = t1080;
    *(uint8_t*)0x7fff001feccc = t1081;
    *(uint8_t*)0x7fff001feccb = t1082;
    *(uint8_t*)0x7fff001fecca = t1083;
    *(uint8_t*)0x7fff001fecc9 = t1084;
    *(uint64_t*)0x7fff001fecc8 = v14578;

    // 0x14217e983: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14591;

    // 0x14217e98f: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v14604;

    // 0x14217e99e: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v14617;

    // 0x14217e9ad: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t1085;
    *(uint8_t*)0x7fff001fecbe = t1086;
    *(uint8_t*)0x7fff001fecbd = t1087;
    *(uint8_t*)0x7fff001fecbc = t1088;
    *(uint8_t*)0x7fff001fecbb = t1089;
    *(uint8_t*)0x7fff001fecba = t1090;
    *(uint8_t*)0x7fff001fecb9 = t1091;
    *(uint64_t*)0x7fff001fecb8 = v14630;

    // 0x14217e9bc: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t1092;
    *(uint8_t*)0x7fff001fecb6 = t1093;
    *(uint8_t*)0x7fff001fecb5 = t1094;
    *(uint8_t*)0x7fff001fecb4 = t1095;
    *(uint8_t*)0x7fff001fecb3 = t1096;
    *(uint8_t*)0x7fff001fecb2 = t1097;
    *(uint8_t*)0x7fff001fecb1 = t1098;
    *(uint64_t*)0x7fff001fecb0 = v14643;

    // 0x14217e9cb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t1099;
    *(uint8_t*)0x7fff001fed86 = t1100;
    *(uint8_t*)0x7fff001fed85 = t1101;
    *(uint8_t*)0x7fff001fed84 = t1102;
    *(uint8_t*)0x7fff001fed83 = t1103;
    *(uint8_t*)0x7fff001fed82 = t1104;
    *(uint8_t*)0x7fff001fed81 = t1105;
    *(uint64_t*)0x7fff001fed80 = v14656;

    // 0x14217e9da: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t1106;
    *(uint8_t*)0x7fff001fed56 = t1107;
    *(uint8_t*)0x7fff001fed55 = t1108;
    *(uint8_t*)0x7fff001fed54 = t1109;
    *(uint8_t*)0x7fff001fed53 = t1110;
    *(uint8_t*)0x7fff001fed52 = t1111;
    *(uint8_t*)0x7fff001fed51 = t1112;
    *(uint64_t*)0x7fff001fed50 = v14669;

    // 0x14217e9e9: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t1113;
    *(uint8_t*)0x7fff001fecae = t1114;
    *(uint8_t*)0x7fff001fecad = t1115;
    *(uint8_t*)0x7fff001fecac = t1116;
    *(uint8_t*)0x7fff001fecab = t1117;
    *(uint8_t*)0x7fff001fecaa = t1118;
    *(uint8_t*)0x7fff001feca9 = t1119;
    *(uint64_t*)0x7fff001feca8 = v14682;

    // 0x14217ea0a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v14462;

    // 0x14217ea28: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v14754;

    // 0x14217ea4e: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t1120;
    *(uint8_t*)0x7fff001fece6 = t1121;
    *(uint8_t*)0x7fff001fece5 = t1122;
    *(uint8_t*)0x7fff001fece4 = t1123;
    *(uint8_t*)0x7fff001fece3 = t1124;
    *(uint8_t*)0x7fff001fece2 = t1125;
    *(uint8_t*)0x7fff001fece1 = t1126;
    *(uint64_t*)0x7fff001fece0 = v14563;

    // 0x14217ea55: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v14367;

    // 0x14217eaaa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v14941;

    // 0x14217eab5: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v14213;

    // 0x14217ead6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14994;

    // 0x14217eaf5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v14825;

    // 0x14217eaff: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v14695;

    // 0x14217eb0c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v15041;

    // 0x14217eb16: mov dword ptr [rbp - 0xb4], edi
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint32_t*)0x7fff001fed7c = 0xffffffff;

    // 0x14217eb23: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v15102;

    // 0x14217eb34: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x1ffff;

    // 0x14217eb4a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb4d: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x1ffff;

    // 0x14217eb53: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x14217eb81: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217eb86: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ec3e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v15445;

    // 0x14217ec90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9ad5ca84d4397d8b;

    // 0x14217ec9d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15622;

    // 0x14217eca9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15642;

    // 0x14217ecf8: cmp r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217ed94: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v15768;

    // 0x14217edba: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v15886;

    // 0x14217ee0c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x391cd8a587235cae;

    // 0x14217ee19: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v16072;

    // 0x14217ee4c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v16134;

    // 0x14217ef45: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x7a;
    *(uint64_t*)0x7fff001ff008 = v16414;

    // 0x14217efb8: mov word ptr [r8 + rax], di
    *(uint16_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f006: mov dword ptr [r10 + r8], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14217f162: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16994;

    // 0x14217f18b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v17051;

    // 0x14217f19a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v17081;

    // 0x14217f2a3: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17376;

    // 0x14217f2b3: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17393;

    // 0x14217f2c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v17410;

    // 0x14217f2d1: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17429;

    // 0x14217f2ed: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v17455;

    // 0x14217f2fe: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x6f;
    *(uint8_t*)0x7fff001fed16 = 0x6;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0x5;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0x52;
    *(uint8_t*)0x7fff001fed11 = 0xa0;
    *(uint64_t*)0x7fff001fed10 = v17476;

    // 0x14217f30c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x6f;
    *(uint8_t*)0x7fff001fed0e = 0x6;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0x5;
    *(uint8_t*)0x7fff001fed0b = 0x1c;
    *(uint8_t*)0x7fff001fed0a = 0x52;
    *(uint8_t*)0x7fff001fed09 = 0xa0;
    *(uint64_t*)0x7fff001fed08 = v17497;

    // 0x14217f31b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v17518;

    // 0x14217f327: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17535;

    // 0x14217f347: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17576;

    // 0x14217f3e2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0xc1;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0x79;
    *(uint8_t*)0x7fff001fed1b = 0x97;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0xb8;
    *(uint64_t*)0x7fff001fed18 = v17749;

    // 0x14217f400: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x64;
    *(uint8_t*)0x7fff001fed26 = 0x76;
    *(uint8_t*)0x7fff001fed25 = 0x84;
    *(uint8_t*)0x7fff001fed24 = 0xa4;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xdc;
    *(uint8_t*)0x7fff001fed21 = 0x2b;
    *(uint64_t*)0x7fff001fed20 = v17789;

    // 0x14217f418: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v17817;

    // 0x14217f47b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe0;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0x4d;
    *(uint8_t*)0x7fff001fed2b = 0xbd;
    *(uint8_t*)0x7fff001fed2a = 0x5e;
    *(uint8_t*)0x7fff001fed29 = 0xdb;
    *(uint64_t*)0x7fff001fed28 = v17931;

    // 0x14217f494: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v17955;

    // 0x14217f5e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v18353;

    // 0x14217f602: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v18388;

    // 0x14217f63a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v18459;

    // 0x14217f742: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v18507;

    // 0x14217f777: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7fcf7755c5caac3;

    // 0x14217f7b6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v18901;

    // 0x14217f7f1: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v18883;

    // 0x14217f7f8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v19004;

    // 0x14217f876: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v19147;

    // 0x14217f87d: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t1127;
    *(uint8_t*)0x7fff001fed96 = t1128;
    *(uint8_t*)0x7fff001fed95 = t1129;
    *(uint8_t*)0x7fff001fed94 = t1130;
    *(uint8_t*)0x7fff001fed93 = t1131;
    *(uint8_t*)0x7fff001fed92 = t1132;
    *(uint8_t*)0x7fff001fed91 = t1133;
    *(uint64_t*)0x7fff001fed90 = v19173;

    // 0x14217f8a9: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v19086;

    // 0x14217f92e: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v19154;

    // 0x14217f94b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v19441;

    // 0x14217f964: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1134;
    *(uint8_t*)0x7fff001fee2e = t1135;
    *(uint8_t*)0x7fff001fee2d = t1136;
    *(uint8_t*)0x7fff001fee2c = t1137;
    *(uint8_t*)0x7fff001fee2b = t1138;
    *(uint8_t*)0x7fff001fee2a = t1139;
    *(uint8_t*)0x7fff001fee29 = t1140;
    *(uint64_t*)0x7fff001fee28 = v19470;

    // 0x14217f97d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1141;
    *(uint8_t*)0x7fff001fee0e = t1142;
    *(uint8_t*)0x7fff001fee0d = t1143;
    *(uint8_t*)0x7fff001fee0c = t1144;
    *(uint8_t*)0x7fff001fee0b = t1145;
    *(uint8_t*)0x7fff001fee0a = t1146;
    *(uint8_t*)0x7fff001fee09 = t1147;
    *(uint64_t*)0x7fff001fee08 = v19505;

    // 0x14217f98d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v19530;

    // 0x14217f9b7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217f9bd: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa12: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14217fa23: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa2b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v19756;

    // 0x14217fa46: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x14217fa4e: test edi, edi
    *(bytes<0>*)<sym> = 0xff;

    // 0x14217fa5a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fa73: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v19873;

    // 0x14217fa7d: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1148;
    *(uint8_t*)0x7fff001fee4e = t1149;
    *(uint8_t*)0x7fff001fee4d = t1150;
    *(uint8_t*)0x7fff001fee4c = t1151;
    *(uint8_t*)0x7fff001fee4b = t1152;
    *(uint8_t*)0x7fff001fee4a = t1153;
    *(uint8_t*)0x7fff001fee49 = t1154;
    *(uint64_t*)0x7fff001fee48 = v19886;

    // 0x14217fa81: mov qword ptr [rdx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t1155;
    *(uint8_t*)0x7fff001fee76 = t1156;
    *(uint8_t*)0x7fff001fee75 = t1157;
    *(uint8_t*)0x7fff001fee74 = t1158;
    *(uint8_t*)0x7fff001fee73 = t1159;
    *(uint8_t*)0x7fff001fee72 = t1160;
    *(uint8_t*)0x7fff001fee71 = t1161;
    *(uint64_t*)0x7fff001fee70 = v19311;

    // 0x14217fa85: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t1162;
    *(uint8_t*)0x7fff001fee8e = t1163;
    *(uint8_t*)0x7fff001fee8d = t1164;
    *(uint8_t*)0x7fff001fee8c = t1165;
    *(uint8_t*)0x7fff001fee8b = t1166;
    *(uint8_t*)0x7fff001fee8a = t1167;
    *(uint8_t*)0x7fff001fee89 = t1168;
    *(uint64_t*)0x7fff001fee88 = v19429;

    // 0x14217fa8d: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t1169;
    *(uint8_t*)0x7fff001fee96 = t1170;
    *(uint8_t*)0x7fff001fee95 = t1171;
    *(uint8_t*)0x7fff001fee94 = t1172;
    *(uint8_t*)0x7fff001fee93 = t1173;
    *(uint8_t*)0x7fff001fee92 = t1174;
    *(uint8_t*)0x7fff001fee91 = t1175;
    *(uint64_t*)0x7fff001fee90 = v19921;

    // 0x14217fa95: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1176;
    *(uint8_t*)0x7fff001feece = t1177;
    *(uint8_t*)0x7fff001feecd = t1178;
    *(uint8_t*)0x7fff001feecc = t1179;
    *(uint8_t*)0x7fff001feecb = t1180;
    *(uint8_t*)0x7fff001feeca = t1181;
    *(uint8_t*)0x7fff001feec9 = t1182;
    *(uint64_t*)0x7fff001feec8 = v19934;

    // 0x14217faa0: mov qword ptr [rdx + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v19947;

    // 0x14217faaf: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217fb21: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v20123;

    // 0x14217fb41: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1183;
    *(uint8_t*)0x7fff001fef3e = t1184;
    *(uint8_t*)0x7fff001fef3d = t1185;
    *(uint8_t*)0x7fff001fef3c = t1186;
    *(uint8_t*)0x7fff001fef3b = t1187;
    *(uint8_t*)0x7fff001fef3a = t1188;
    *(uint8_t*)0x7fff001fef39 = t1189;
    *(uint64_t*)0x7fff001fef38 = v20158;

    // 0x14217fb61: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1190;
    *(uint8_t*)0x7fff001fef66 = t1191;
    *(uint8_t*)0x7fff001fef65 = t1192;
    *(uint8_t*)0x7fff001fef64 = t1193;
    *(uint8_t*)0x7fff001fef63 = t1194;
    *(uint8_t*)0x7fff001fef62 = t1195;
    *(uint8_t*)0x7fff001fef61 = t1196;
    *(uint64_t*)0x7fff001fef60 = v20193;

    // 0x14217fb81: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1197;
    *(uint8_t*)0x7fff001fef96 = t1198;
    *(uint8_t*)0x7fff001fef95 = t1199;
    *(uint8_t*)0x7fff001fef94 = t1200;
    *(uint8_t*)0x7fff001fef93 = t1201;
    *(uint8_t*)0x7fff001fef92 = t1202;
    *(uint8_t*)0x7fff001fef91 = t1203;
    *(uint64_t*)0x7fff001fef90 = v20228;

    // 0x14217fba1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1204;
    *(uint8_t*)0x7fff001fef9e = t1205;
    *(uint8_t*)0x7fff001fef9d = t1206;
    *(uint8_t*)0x7fff001fef9c = t1207;
    *(uint8_t*)0x7fff001fef9b = t1208;
    *(uint8_t*)0x7fff001fef9a = t1209;
    *(uint8_t*)0x7fff001fef99 = t1210;
    *(uint64_t*)0x7fff001fef98 = v20263;

    // 0x14217fc02: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1211;
    *(uint8_t*)0x7fff001fefb6 = t1212;
    *(uint8_t*)0x7fff001fefb5 = t1213;
    *(uint8_t*)0x7fff001fefb4 = t1214;
    *(uint8_t*)0x7fff001fefb3 = t1215;
    *(uint8_t*)0x7fff001fefb2 = t1216;
    *(uint8_t*)0x7fff001fefb1 = t1217;
    *(uint64_t*)0x7fff001fefb0 = v20377;

    // 0x14217fc63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v20490;

    // 0x14217fc86: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v20520;

    // 0x14217fcbb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v20573;

    // 0x14047cde2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14047cde6;

    // 0x140497eba: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140497ebf;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t1218;
    *(uint8_t*)0x7fff001fee3e = t1219;
    *(uint8_t*)0x7fff001fee3d = t1220;
    *(uint8_t*)0x7fff001fee3c = t1221;
    *(uint8_t*)0x7fff001fee3b = t1222;
    *(uint8_t*)0x7fff001fee3a = t1223;
    *(uint8_t*)0x7fff001fee39 = t1224;
    *(uint64_t*)0x7fff001fee38 = v20786;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t1225;
    *(uint8_t*)0x7fff001fee66 = t1226;
    *(uint8_t*)0x7fff001fee65 = t1227;
    *(uint8_t*)0x7fff001fee64 = t1228;
    *(uint8_t*)0x7fff001fee63 = t1229;
    *(uint8_t*)0x7fff001fee62 = t1230;
    *(uint8_t*)0x7fff001fee61 = t1231;
    *(uint64_t*)0x7fff001fee60 = v20792;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t1232;
    *(uint8_t*)0x7fff001fee7e = t1233;
    *(uint8_t*)0x7fff001fee7d = t1234;
    *(uint8_t*)0x7fff001fee7c = t1235;
    *(uint8_t*)0x7fff001fee7b = t1236;
    *(uint8_t*)0x7fff001fee7a = t1237;
    *(uint8_t*)0x7fff001fee79 = t1238;
    *(uint64_t*)0x7fff001fee78 = v20796;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1239;
    *(uint8_t*)0x7fff001fee86 = t1240;
    *(uint8_t*)0x7fff001fee85 = t1241;
    *(uint8_t*)0x7fff001fee84 = t1242;
    *(uint8_t*)0x7fff001fee83 = t1243;
    *(uint8_t*)0x7fff001fee82 = t1244;
    *(uint8_t*)0x7fff001fee81 = t1245;
    *(uint64_t*)0x7fff001fee80 = v20798;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1246;
    *(uint8_t*)0x7fff001feebe = t1247;
    *(uint8_t*)0x7fff001feebd = t1248;
    *(uint8_t*)0x7fff001feebc = t1249;
    *(uint8_t*)0x7fff001feebb = t1250;
    *(uint8_t*)0x7fff001feeba = t1251;
    *(uint8_t*)0x7fff001feeb9 = t1252;
    *(uint64_t*)0x7fff001feeb8 = v20806;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v20818;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v21072;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v21086;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v21120;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v21133;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t1253;
    *(uint8_t*)0x7fff001fee1e = t1254;
    *(uint8_t*)0x7fff001fee1d = t1255;
    *(uint8_t*)0x7fff001fee1c = t1256;
    *(uint8_t*)0x7fff001fee1b = t1257;
    *(uint8_t*)0x7fff001fee1a = t1258;
    *(uint8_t*)0x7fff001fee19 = t1259;
    *(uint64_t*)0x7fff001fee18 = v20836;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v21195;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fef18 = v20816;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v21211;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1260;
    *(uint8_t*)0x7fff001fef2e = t1261;
    *(uint8_t*)0x7fff001fef2d = t1262;
    *(uint8_t*)0x7fff001fef2c = t1263;
    *(uint8_t*)0x7fff001fef2b = t1264;
    *(uint8_t*)0x7fff001fef2a = t1265;
    *(uint8_t*)0x7fff001fef29 = t1266;
    *(uint64_t*)0x7fff001fef28 = v20820;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1267;
    *(uint8_t*)0x7fff001fef36 = t1268;
    *(uint8_t*)0x7fff001fef35 = t1269;
    *(uint8_t*)0x7fff001fef34 = t1270;
    *(uint8_t*)0x7fff001fef33 = t1271;
    *(uint8_t*)0x7fff001fef32 = t1272;
    *(uint8_t*)0x7fff001fef31 = t1273;
    *(uint64_t*)0x7fff001fef30 = v20822;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v20824;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1274;
    *(uint8_t*)0x7fff001fef56 = t1275;
    *(uint8_t*)0x7fff001fef55 = t1276;
    *(uint8_t*)0x7fff001fef54 = t1277;
    *(uint8_t*)0x7fff001fef53 = t1278;
    *(uint8_t*)0x7fff001fef52 = t1279;
    *(uint8_t*)0x7fff001fef51 = t1280;
    *(uint64_t*)0x7fff001fef50 = v20828;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v20830;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1281;
    *(uint8_t*)0x7fff001fef86 = t1282;
    *(uint8_t*)0x7fff001fef85 = t1283;
    *(uint8_t*)0x7fff001fef84 = t1284;
    *(uint8_t*)0x7fff001fef83 = t1285;
    *(uint8_t*)0x7fff001fef82 = t1286;
    *(uint8_t*)0x7fff001fef81 = t1287;
    *(uint64_t*)0x7fff001fef80 = v21208;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1288;
    *(uint8_t*)0x7fff001fef8e = t1289;
    *(uint8_t*)0x7fff001fef8d = t1290;
    *(uint8_t*)0x7fff001fef8c = t1291;
    *(uint8_t*)0x7fff001fef8b = t1292;
    *(uint8_t*)0x7fff001fef8a = t1293;
    *(uint8_t*)0x7fff001fef89 = t1294;
    *(uint64_t*)0x7fff001fef88 = v20838;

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
    *(uint8_t*)0x7fff001fefa7 = t1295;
    *(uint8_t*)0x7fff001fefa6 = t1296;
    *(uint8_t*)0x7fff001fefa5 = t1297;
    *(uint8_t*)0x7fff001fefa4 = t1298;
    *(uint8_t*)0x7fff001fefa3 = t1299;
    *(uint8_t*)0x7fff001fefa2 = t1300;
    *(uint8_t*)0x7fff001fefa1 = t1301;
    *(uint64_t*)0x7fff001fefa0 = v20842;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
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

    // 0x142ae1b0c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v21511;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v21533;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1302;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v20899;
    *(uint8_t*)0x7fff001fedce = v20900;
    *(uint8_t*)0x7fff001fedcd = v20901;
    *(uint8_t*)0x7fff001fedcc = v20902;
    *(uint8_t*)0x7fff001fedcb = v20903;
    *(uint8_t*)0x7fff001fedca = v20904;
    *(uint8_t*)0x7fff001fedc9 = v20905;
    *(uint8_t*)0x7fff001fedc7 = v20880;
    *(uint8_t*)0x7fff001fedc6 = v20881;
    *(uint8_t*)0x7fff001fedc5 = v20882;
    *(uint8_t*)0x7fff001fedc4 = v20883;
    *(uint8_t*)0x7fff001fedc3 = v20884;
    *(uint8_t*)0x7fff001fedc2 = v20885;
    *(uint8_t*)0x7fff001fedc1 = v20886;
    *(uint128_t*)0x7fff001fedc0 = v21566;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1303;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v20929;
    *(uint8_t*)0x7fff001fedee = v20930;
    *(uint8_t*)0x7fff001feded = v20931;
    *(uint8_t*)0x7fff001fedec = v20932;
    *(uint8_t*)0x7fff001fedeb = v20933;
    *(uint8_t*)0x7fff001fedea = v20934;
    *(uint8_t*)0x7fff001fede9 = v20935;
    *(uint8_t*)0x7fff001fede7 = v20910;
    *(uint8_t*)0x7fff001fede6 = v20911;
    *(uint8_t*)0x7fff001fede5 = v20912;
    *(uint8_t*)0x7fff001fede4 = v20913;
    *(uint8_t*)0x7fff001fede3 = v20914;
    *(uint8_t*)0x7fff001fede2 = v20915;
    *(uint8_t*)0x7fff001fede1 = v20916;
    *(uint128_t*)0x7fff001fede0 = v21643;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1304;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v20970;
    *(uint8_t*)0x7fff001fee0e = v20971;
    *(uint8_t*)0x7fff001fee0d = v20972;
    *(uint8_t*)0x7fff001fee0c = v20973;
    *(uint8_t*)0x7fff001fee0b = v20974;
    *(uint8_t*)0x7fff001fee0a = v20975;
    *(uint8_t*)0x7fff001fee09 = v20976;
    *(uint8_t*)0x7fff001fee07 = v20959;
    *(uint8_t*)0x7fff001fee06 = v20960;
    *(uint8_t*)0x7fff001fee05 = v20961;
    *(uint8_t*)0x7fff001fee04 = v20962;
    *(uint8_t*)0x7fff001fee03 = v20963;
    *(uint8_t*)0x7fff001fee02 = v20964;
    *(uint8_t*)0x7fff001fee01 = v20965;
    *(uint128_t*)0x7fff001fee00 = v21720;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1305;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v21076;
    *(uint8_t*)0x7fff001fee4e = v21077;
    *(uint8_t*)0x7fff001fee4d = v21078;
    *(uint8_t*)0x7fff001fee4c = v21079;
    *(uint8_t*)0x7fff001fee4b = v21080;
    *(uint8_t*)0x7fff001fee4a = v21081;
    *(uint8_t*)0x7fff001fee49 = v21082;
    *(uint8_t*)0x7fff001fee47 = v21038;
    *(uint8_t*)0x7fff001fee46 = v21039;
    *(uint8_t*)0x7fff001fee45 = v21040;
    *(uint8_t*)0x7fff001fee44 = v21041;
    *(uint8_t*)0x7fff001fee43 = v21042;
    *(uint8_t*)0x7fff001fee42 = v21043;
    *(uint8_t*)0x7fff001fee41 = v21044;
    *(uint128_t*)0x7fff001fee40 = v21873;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0xffffffff00007fff001fefa6;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1306;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v21288;
    *(uint8_t*)0x7fff001feebe = v21289;
    *(uint8_t*)0x7fff001feebd = v21290;
    *(uint8_t*)0x7fff001feebc = v21291;
    *(uint8_t*)0x7fff001feebb = v21292;
    *(uint8_t*)0x7fff001feeba = v21293;
    *(uint8_t*)0x7fff001feeb9 = v21294;
    *(uint8_t*)0x7fff001feeb7 = v21277;
    *(uint8_t*)0x7fff001feeb6 = v21278;
    *(uint8_t*)0x7fff001feeb5 = v21279;
    *(uint8_t*)0x7fff001feeb4 = v21280;
    *(uint8_t*)0x7fff001feeb3 = v21281;
    *(uint8_t*)0x7fff001feeb2 = v21282;
    *(uint8_t*)0x7fff001feeb1 = v21283;
    *(uint128_t*)0x7fff001feeb0 = v22140;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1307;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v21329;
    *(uint8_t*)0x7fff001feede = v21330;
    *(uint8_t*)0x7fff001feedd = v21331;
    *(uint8_t*)0x7fff001feedc = v21332;
    *(uint8_t*)0x7fff001feedb = v21333;
    *(uint8_t*)0x7fff001feeda = v21334;
    *(uint8_t*)0x7fff001feed9 = v21335;
    *(uint8_t*)0x7fff001feed7 = v21310;
    *(uint8_t*)0x7fff001feed6 = v21311;
    *(uint8_t*)0x7fff001feed5 = v21312;
    *(uint8_t*)0x7fff001feed4 = v21313;
    *(uint8_t*)0x7fff001feed3 = v21314;
    *(uint8_t*)0x7fff001feed2 = v21315;
    *(uint8_t*)0x7fff001feed1 = v21316;
    *(uint128_t*)0x7fff001feed0 = v22217;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1308;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v21389;
    *(uint8_t*)0x7fff001fef0e = v21390;
    *(uint8_t*)0x7fff001fef0d = v21391;
    *(uint8_t*)0x7fff001fef0c = v21392;
    *(uint8_t*)0x7fff001fef0b = v21393;
    *(uint8_t*)0x7fff001fef0a = v21394;
    *(uint8_t*)0x7fff001fef09 = v21395;
    *(uint8_t*)0x7fff001fef07 = v21370;
    *(uint8_t*)0x7fff001fef06 = v21371;
    *(uint8_t*)0x7fff001fef05 = v21372;
    *(uint8_t*)0x7fff001fef04 = v21373;
    *(uint8_t*)0x7fff001fef03 = v21374;
    *(uint8_t*)0x7fff001fef02 = v21375;
    *(uint8_t*)0x7fff001fef01 = v21376;
    *(uint128_t*)0x7fff001fef00 = v22332;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1309;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v21419;
    *(uint8_t*)0x7fff001fef1e = v21420;
    *(uint8_t*)0x7fff001fef1d = v21421;
    *(uint8_t*)0x7fff001fef1c = v21422;
    *(uint8_t*)0x7fff001fef1b = v21423;
    *(uint8_t*)0x7fff001fef1a = v21424;
    *(uint8_t*)0x7fff001fef19 = v21425;
    *(uint8_t*)0x7fff001fef17 = v21400;
    *(uint8_t*)0x7fff001fef16 = v21401;
    *(uint8_t*)0x7fff001fef15 = v21402;
    *(uint8_t*)0x7fff001fef14 = v21403;
    *(uint8_t*)0x7fff001fef13 = v21404;
    *(uint8_t*)0x7fff001fef12 = v21405;
    *(uint8_t*)0x7fff001fef11 = v21406;
    *(uint128_t*)0x7fff001fef10 = v22371;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1310;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v21430;
    *(uint8_t*)0x7fff001fef2e = v21431;
    *(uint8_t*)0x7fff001fef2d = v21432;
    *(uint8_t*)0x7fff001fef2c = v21433;
    *(uint8_t*)0x7fff001fef2b = v21434;
    *(uint8_t*)0x7fff001fef2a = v21435;
    *(uint8_t*)0x7fff001fef29 = v21436;
    *(uint8_t*)0x7fff001fef27 = v21411;
    *(uint8_t*)0x7fff001fef26 = v21412;
    *(uint8_t*)0x7fff001fef25 = v21413;
    *(uint8_t*)0x7fff001fef24 = v21414;
    *(uint8_t*)0x7fff001fef23 = v21415;
    *(uint8_t*)0x7fff001fef22 = v21416;
    *(uint8_t*)0x7fff001fef21 = v21417;
    *(uint128_t*)0x7fff001fef20 = v22410;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153a791: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t1311;
    *(uint8_t*)0x7fff001feff6 = t1312;
    *(uint8_t*)0x7fff001feff5 = t1313;
    *(uint8_t*)0x7fff001feff4 = t1314;
    *(uint8_t*)0x7fff001feff3 = t1315;
    *(uint8_t*)0x7fff001feff2 = t1316;
    *(uint8_t*)0x7fff001feff1 = t1317;
    *(uint64_t*)0x7fff001feff0 = v22554;

    // 0x14153a795: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t1318;
    *(uint8_t*)0x7fff001fefee = t1319;
    *(uint8_t*)0x7fff001fefed = t1320;
    *(uint8_t*)0x7fff001fefec = t1321;
    *(uint8_t*)0x7fff001fefeb = t1322;
    *(uint8_t*)0x7fff001fefea = t1323;
    *(uint8_t*)0x7fff001fefe9 = t1324;
    *(uint64_t*)0x7fff001fefe8 = v22546;

    // 0x14153a799: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t1325;
    *(uint8_t*)0x7fff001fefe6 = t1326;
    *(uint8_t*)0x7fff001fefe5 = t1327;
    *(uint8_t*)0x7fff001fefe4 = t1328;
    *(uint8_t*)0x7fff001fefe3 = t1329;
    *(uint8_t*)0x7fff001fefe2 = t1330;
    *(uint8_t*)0x7fff001fefe1 = t1331;
    *(uint64_t*)0x7fff001fefe0 = v22548;

    // 0x14153a79d: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t1332;
    *(uint8_t*)0x7fff001fefde = t1333;
    *(uint8_t*)0x7fff001fefdd = t1334;
    *(uint8_t*)0x7fff001fefdc = t1335;
    *(uint8_t*)0x7fff001fefdb = t1336;
    *(uint8_t*)0x7fff001fefda = t1337;
    *(uint8_t*)0x7fff001fefd9 = t1338;
    *(uint64_t*)0x7fff001fefd8 = v22558;

    // 0x14153a7a1: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t1339;
    *(uint8_t*)0x7fff001fefd6 = t1340;
    *(uint8_t*)0x7fff001fefd5 = t1341;
    *(uint8_t*)0x7fff001fefd4 = t1342;
    *(uint8_t*)0x7fff001fefd3 = t1343;
    *(uint8_t*)0x7fff001fefd2 = t1344;
    *(uint8_t*)0x7fff001fefd1 = t1345;
    *(uint64_t*)0x7fff001fefd0 = v22556;

    // 0x14153a7a9: mov qword ptr [rdi - 0x30], 0xeac1ff3
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe;
    *(uint8_t*)0x7fff001fefca = 0xac;
    *(uint8_t*)0x7fff001fefc9 = 0x1f;
    *(uint64_t*)0x7fff001fefc8 = 0xeac1ff3;

    // 0x14153a7b1: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v22626;

    // 0x14153a7c1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001fee47 = t1346;
    *(uint8_t*)0x7fff001fee46 = t1347;
    *(uint8_t*)0x7fff001fee45 = t1348;
    *(uint8_t*)0x7fff001fee44 = t1349;
    *(uint8_t*)0x7fff001fee43 = t1350;
    *(uint8_t*)0x7fff001fee42 = t1351;
    *(uint8_t*)0x7fff001fee41 = t1352;
    *(uint64_t*)0x7fff001fee40 = v22544;

    // 0x14153a7cd: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fee60 = v22672;

    // 0x14153a7d5: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feea8 = v22626;

    // 0x14153a7e1: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001feeb8 = v22696;

    // 0x14153a7e9: mov qword ptr [r12 + 0x148], r11
    *(uint8_t*)0x7fff001fef0f = t1353;
    *(uint8_t*)0x7fff001fef0e = t1354;
    *(uint8_t*)0x7fff001fef0d = t1355;
    *(uint8_t*)0x7fff001fef0c = t1356;
    *(uint8_t*)0x7fff001fef0b = t1357;
    *(uint8_t*)0x7fff001fef0a = t1358;
    *(uint8_t*)0x7fff001fef09 = t1359;
    *(uint64_t*)0x7fff001fef08 = v22562;

    // 0x14153a7f1: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef17 = t1360;
    *(uint8_t*)0x7fff001fef16 = t1361;
    *(uint8_t*)0x7fff001fef15 = t1362;
    *(uint8_t*)0x7fff001fef14 = t1363;
    *(uint8_t*)0x7fff001fef13 = t1364;
    *(uint8_t*)0x7fff001fef12 = t1365;
    *(uint8_t*)0x7fff001fef11 = t1366;
    *(uint64_t*)0x7fff001fef10 = v22569;

    // 0x142693de0: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0xd;
    *(uint8_t*)0x7fff001fef89 = 0x79;
    *(uint64_t*)0x7fff001fef88 = v22759;

    // 0x142693de4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fedc0 = v22747;

    // 0x142693de8: mov qword ptr [r12 + 0x28], rdi
    *(uint8_t*)0x7fff001fedef = t1367;
    *(uint8_t*)0x7fff001fedee = t1368;
    *(uint8_t*)0x7fff001feded = t1369;
    *(uint8_t*)0x7fff001fedec = t1370;
    *(uint8_t*)0x7fff001fedeb = t1371;
    *(uint8_t*)0x7fff001fedea = t1372;
    *(uint8_t*)0x7fff001fede9 = t1373;
    *(uint64_t*)0x7fff001fede8 = v22755;

    // 0x142693ded: mov qword ptr [r12 + 0xe0], rsi
    *(uint64_t*)0x7fff001feea0 = v22753;

    // 0x142693df5: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fef2f = t1374;
    *(uint8_t*)0x7fff001fef2e = t1375;
    *(uint8_t*)0x7fff001fef2d = t1376;
    *(uint8_t*)0x7fff001fef2c = t1377;
    *(uint8_t*)0x7fff001fef2b = t1378;
    *(uint8_t*)0x7fff001fef2a = t1379;
    *(uint8_t*)0x7fff001fef29 = t1380;
    *(uint64_t*)0x7fff001fef28 = v22757;

    // 0x1403d09bb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x3d;
    *(uint8_t*)0x7fff001fef79 = 0x9;
    *(uint64_t*)0x7fff001fef78 = 0x1403d09bf;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedb8 = v22839;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fede7 = t1381;
    *(uint8_t*)0x7fff001fede6 = t1382;
    *(uint8_t*)0x7fff001fede5 = t1383;
    *(uint8_t*)0x7fff001fede4 = t1384;
    *(uint8_t*)0x7fff001fede3 = t1385;
    *(uint8_t*)0x7fff001fede2 = t1386;
    *(uint8_t*)0x7fff001fede1 = t1387;
    *(uint64_t*)0x7fff001fede0 = v22845;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fedff = t1388;
    *(uint8_t*)0x7fff001fedfe = t1389;
    *(uint8_t*)0x7fff001fedfd = t1390;
    *(uint8_t*)0x7fff001fedfc = t1391;
    *(uint8_t*)0x7fff001fedfb = t1392;
    *(uint8_t*)0x7fff001fedfa = t1393;
    *(uint8_t*)0x7fff001fedf9 = t1394;
    *(uint64_t*)0x7fff001fedf8 = v22849;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fee00 = v22851;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee3f = t1395;
    *(uint8_t*)0x7fff001fee3e = t1396;
    *(uint8_t*)0x7fff001fee3d = t1397;
    *(uint8_t*)0x7fff001fee3c = t1398;
    *(uint8_t*)0x7fff001fee3b = t1399;
    *(uint8_t*)0x7fff001fee3a = t1400;
    *(uint8_t*)0x7fff001fee39 = t1401;
    *(uint64_t*)0x7fff001fee38 = v22859;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001feda8 = v22871;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee40 = v23125;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001feda8 = v23139;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee58 = v23173;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001feda8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001feda0 = v23186;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed9f = t1402;
    *(uint8_t*)0x7fff001fed9e = t1403;
    *(uint8_t*)0x7fff001fed9d = t1404;
    *(uint8_t*)0x7fff001fed9c = t1405;
    *(uint8_t*)0x7fff001fed9b = t1406;
    *(uint8_t*)0x7fff001fed9a = t1407;
    *(uint8_t*)0x7fff001fed99 = t1408;
    *(uint64_t*)0x7fff001fed98 = v22889;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee70 = v23248;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fee98 = v22869;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feea0 = v23264;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feeaf = t1409;
    *(uint8_t*)0x7fff001feeae = t1410;
    *(uint8_t*)0x7fff001feead = t1411;
    *(uint8_t*)0x7fff001feeac = t1412;
    *(uint8_t*)0x7fff001feeab = t1413;
    *(uint8_t*)0x7fff001feeaa = t1414;
    *(uint8_t*)0x7fff001feea9 = t1415;
    *(uint64_t*)0x7fff001feea8 = v22873;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001feeb0 = v22875;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feeb8 = v22877;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feed7 = t1416;
    *(uint8_t*)0x7fff001feed6 = t1417;
    *(uint8_t*)0x7fff001feed5 = t1418;
    *(uint8_t*)0x7fff001feed4 = t1419;
    *(uint8_t*)0x7fff001feed3 = t1420;
    *(uint8_t*)0x7fff001feed2 = t1421;
    *(uint8_t*)0x7fff001feed1 = t1422;
    *(uint64_t*)0x7fff001feed0 = v22881;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feed8 = v22883;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef07 = t1423;
    *(uint8_t*)0x7fff001fef06 = t1424;
    *(uint8_t*)0x7fff001fef05 = t1425;
    *(uint8_t*)0x7fff001fef04 = t1426;
    *(uint8_t*)0x7fff001fef03 = t1427;
    *(uint8_t*)0x7fff001fef02 = t1428;
    *(uint8_t*)0x7fff001fef01 = t1429;
    *(uint64_t*)0x7fff001fef00 = v23261;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef0f = t1430;
    *(uint8_t*)0x7fff001fef0e = t1431;
    *(uint8_t*)0x7fff001fef0d = t1432;
    *(uint8_t*)0x7fff001fef0c = t1433;
    *(uint8_t*)0x7fff001fef0b = t1434;
    *(uint8_t*)0x7fff001fef0a = t1435;
    *(uint8_t*)0x7fff001fef09 = t1436;
    *(uint64_t*)0x7fff001fef08 = v22891;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef27 = t1437;
    *(uint8_t*)0x7fff001fef26 = t1438;
    *(uint8_t*)0x7fff001fef25 = t1439;
    *(uint8_t*)0x7fff001fef24 = t1440;
    *(uint8_t*)0x7fff001fef23 = t1441;
    *(uint8_t*)0x7fff001fef22 = t1442;
    *(uint8_t*)0x7fff001fef21 = t1443;
    *(uint64_t*)0x7fff001fef20 = v22895;

    // 0x141a72966: mov qword ptr [r12 + 0x190], 0xffffffffffffffd0
    *(uint64_t*)0x7fff001fef48 = 0xffffffffffffffd0;

    // 0x141a72979: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef50 = v23564;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v23586;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1444;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = v22982;
    *(uint8_t*)0x7fff001fedb6 = v22983;
    *(uint8_t*)0x7fff001fedb5 = v22984;
    *(uint8_t*)0x7fff001fedb4 = v22985;
    *(uint8_t*)0x7fff001fedb3 = v22986;
    *(uint8_t*)0x7fff001fedb2 = v22987;
    *(uint8_t*)0x7fff001fedb1 = v22988;
    *(uint8_t*)0x7fff001fedaf = v22963;
    *(uint8_t*)0x7fff001fedae = v22964;
    *(uint8_t*)0x7fff001fedad = v22965;
    *(uint8_t*)0x7fff001fedac = v22966;
    *(uint8_t*)0x7fff001fedab = v22967;
    *(uint8_t*)0x7fff001fedaa = v22968;
    *(uint8_t*)0x7fff001feda9 = v22969;
    *(uint128_t*)0x7fff001feda8 = v23695;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1445;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = v23023;
    *(uint8_t*)0x7fff001fedd6 = v23024;
    *(uint8_t*)0x7fff001fedd5 = v23025;
    *(uint8_t*)0x7fff001fedd4 = v23026;
    *(uint8_t*)0x7fff001fedd3 = v23027;
    *(uint8_t*)0x7fff001fedd2 = v23028;
    *(uint8_t*)0x7fff001fedd1 = v23029;
    *(uint8_t*)0x7fff001fedcf = v23012;
    *(uint8_t*)0x7fff001fedce = v23013;
    *(uint8_t*)0x7fff001fedcd = v23014;
    *(uint8_t*)0x7fff001fedcc = v23015;
    *(uint8_t*)0x7fff001fedcb = v23016;
    *(uint8_t*)0x7fff001fedca = v23017;
    *(uint8_t*)0x7fff001fedc9 = v23018;
    *(uint128_t*)0x7fff001fedc8 = v23772;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1446;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v23129;
    *(uint8_t*)0x7fff001fee16 = v23130;
    *(uint8_t*)0x7fff001fee15 = v23131;
    *(uint8_t*)0x7fff001fee14 = v23132;
    *(uint8_t*)0x7fff001fee13 = v23133;
    *(uint8_t*)0x7fff001fee12 = v23134;
    *(uint8_t*)0x7fff001fee11 = v23135;
    *(uint8_t*)0x7fff001fee0f = v23091;
    *(uint8_t*)0x7fff001fee0e = v23092;
    *(uint8_t*)0x7fff001fee0d = v23093;
    *(uint8_t*)0x7fff001fee0c = v23094;
    *(uint8_t*)0x7fff001fee0b = v23095;
    *(uint8_t*)0x7fff001fee0a = v23096;
    *(uint8_t*)0x7fff001fee09 = v23097;
    *(uint128_t*)0x7fff001fee08 = v23925;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1447;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v23341;
    *(uint8_t*)0x7fff001fee86 = v23342;
    *(uint8_t*)0x7fff001fee85 = v23343;
    *(uint8_t*)0x7fff001fee84 = v23344;
    *(uint8_t*)0x7fff001fee83 = v23345;
    *(uint8_t*)0x7fff001fee82 = v23346;
    *(uint8_t*)0x7fff001fee81 = v23347;
    *(uint8_t*)0x7fff001fee7f = v23330;
    *(uint8_t*)0x7fff001fee7e = v23331;
    *(uint8_t*)0x7fff001fee7d = v23332;
    *(uint8_t*)0x7fff001fee7c = v23333;
    *(uint8_t*)0x7fff001fee7b = v23334;
    *(uint8_t*)0x7fff001fee7a = v23335;
    *(uint8_t*)0x7fff001fee79 = v23336;
    *(uint128_t*)0x7fff001fee78 = v24192;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1448;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v23382;
    *(uint8_t*)0x7fff001feea6 = v23383;
    *(uint8_t*)0x7fff001feea5 = v23384;
    *(uint8_t*)0x7fff001feea4 = v23385;
    *(uint8_t*)0x7fff001feea3 = v23386;
    *(uint8_t*)0x7fff001feea2 = v23387;
    *(uint8_t*)0x7fff001feea1 = v23388;
    *(uint8_t*)0x7fff001fee9f = v23363;
    *(uint8_t*)0x7fff001fee9e = v23364;
    *(uint8_t*)0x7fff001fee9d = v23365;
    *(uint8_t*)0x7fff001fee9c = v23366;
    *(uint8_t*)0x7fff001fee9b = v23367;
    *(uint8_t*)0x7fff001fee9a = v23368;
    *(uint8_t*)0x7fff001fee99 = v23369;
    *(uint128_t*)0x7fff001fee98 = v24269;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1449;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v23442;
    *(uint8_t*)0x7fff001feed6 = v23443;
    *(uint8_t*)0x7fff001feed5 = v23444;
    *(uint8_t*)0x7fff001feed4 = v23445;
    *(uint8_t*)0x7fff001feed3 = v23446;
    *(uint8_t*)0x7fff001feed2 = v23447;
    *(uint8_t*)0x7fff001feed1 = v23448;
    *(uint8_t*)0x7fff001feecf = v23423;
    *(uint8_t*)0x7fff001feece = v23424;
    *(uint8_t*)0x7fff001feecd = v23425;
    *(uint8_t*)0x7fff001feecc = v23426;
    *(uint8_t*)0x7fff001feecb = v23427;
    *(uint8_t*)0x7fff001feeca = v23428;
    *(uint8_t*)0x7fff001feec9 = v23429;
    *(uint128_t*)0x7fff001feec8 = v24384;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1450;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v23472;
    *(uint8_t*)0x7fff001feee6 = v23473;
    *(uint8_t*)0x7fff001feee5 = v23474;
    *(uint8_t*)0x7fff001feee4 = v23475;
    *(uint8_t*)0x7fff001feee3 = v23476;
    *(uint8_t*)0x7fff001feee2 = v23477;
    *(uint8_t*)0x7fff001feee1 = v23478;
    *(uint8_t*)0x7fff001feedf = v23453;
    *(uint8_t*)0x7fff001feede = v23454;
    *(uint8_t*)0x7fff001feedd = v23455;
    *(uint8_t*)0x7fff001feedc = v23456;
    *(uint8_t*)0x7fff001feedb = v23457;
    *(uint8_t*)0x7fff001feeda = v23458;
    *(uint8_t*)0x7fff001feed9 = v23459;
    *(uint128_t*)0x7fff001feed8 = v24423;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1451;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v23483;
    *(uint8_t*)0x7fff001feef6 = v23484;
    *(uint8_t*)0x7fff001feef5 = v23485;
    *(uint8_t*)0x7fff001feef4 = v23486;
    *(uint8_t*)0x7fff001feef3 = v23487;
    *(uint8_t*)0x7fff001feef2 = v23488;
    *(uint8_t*)0x7fff001feef1 = v23489;
    *(uint8_t*)0x7fff001feeef = v23464;
    *(uint8_t*)0x7fff001feeee = v23465;
    *(uint8_t*)0x7fff001feeed = v23466;
    *(uint8_t*)0x7fff001feeec = v23467;
    *(uint8_t*)0x7fff001feeeb = v23468;
    *(uint8_t*)0x7fff001feeea = v23469;
    *(uint8_t*)0x7fff001feee9 = v23470;
    *(uint128_t*)0x7fff001feee8 = v24462;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401136da: mov qword ptr [rcx - 8], rax
    *(uint8_t*)0x7fff001fef77 = t1452;
    *(uint8_t*)0x7fff001fef76 = t1453;
    *(uint8_t*)0x7fff001fef75 = t1454;
    *(uint8_t*)0x7fff001fef74 = t1455;
    *(uint8_t*)0x7fff001fef73 = t1456;
    *(uint8_t*)0x7fff001fef72 = t1457;
    *(uint8_t*)0x7fff001fef71 = t1458;
    *(uint64_t*)0x7fff001fef70 = v24596;

    // 0x1401136ea: mov qword ptr [rdx + 0x373f55], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v24613;

    // 0x1401136f5: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fee28 = v24637;

    // 0x140113704: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v24656;

    // 0x1403ddf01: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v24680;

    // 0x141532d4a: mov qword ptr [r12 + 0x28], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v24697;

    // 0x141532d62: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fef18 = v24721;

    // 0x1416a2760: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fed88 = v24751;

    // 0x14022292e: push rbp
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x41;
    *(uint8_t*)0x7fff001fed71 = 0x1e;
    *(uint64_t*)0x7fff001fed70 = v24743;

    // 0x140222940: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v24811;

    // 0x14022294c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v24824;

    // 0x140222958: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v24837;

    // 0x140222964: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v24850;

    // 0x140222983: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v24869;

    // 0x140222990: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v24893;

    // 0x1402229a3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1402229a8: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fed6e = 0x0;

    // 0x1402229b4: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1402229bd: test bl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1402229c0: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fed6f = 0x1;

    // 0x1402229ca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v24809;

    // 0x1402229d2: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1402229e2: cmp r15b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1402229fd: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a09: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a0f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a15: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a1b: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140222a35: cmp al, 2
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140222a3f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a45: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a55: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222a5b: test bl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222a67: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a86: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222a98: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140222a9e: cmp al, 4
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140222aa4: test edi, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222aaa: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222ab8: mov word ptr [r10], ax
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint16_t*)0x7fff001fed6c = 0x0;

    // 0x140222ae0: cmp byte ptr [rbp - 1], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x140222aec: test r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140222af4: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v25330;

    // 0x140222afc: mov qword ptr [r12 + 0x80], rdx
    *(uint64_t*)0x7fff001fee08 = v25343;

    // 0x140222b0d: mov qword ptr [r12 + 0x88], r8
    *(uint64_t*)0x7fff001fee10 = v25319;

    // 0x140222b15: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee70 = v25358;

    // 0x140222b21: mov qword ptr [r12 + 0x100], rax
    *(uint64_t*)0x7fff001fee88 = v25382;

    // 0x140222b29: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001feea8 = v25321;

    // 0x140222b3c: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fef18 = v25408;

    // 0x1417ff7ac: mov qword ptr [rax + 0x20], 0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x1417ff7b8: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef1f = t1459;
    *(uint8_t*)0x7fff001fef1e = t1460;
    *(uint8_t*)0x7fff001fef1d = t1461;
    *(uint8_t*)0x7fff001fef1c = t1462;
    *(uint8_t*)0x7fff001fef1b = t1463;
    *(uint8_t*)0x7fff001fef1a = t1464;
    *(uint8_t*)0x7fff001fef19 = t1465;
    *(uint64_t*)0x7fff001fef18 = v25468;

    // 0x1417ff7c0: mov qword ptr [r12 + 0x198], 0x30
    *(uint64_t*)0x7fff001fef20 = 0x30;

    // 0x1417ff7d3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fef28 = v25492;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v25514;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1466;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v25482;
    *(uint8_t*)0x7fff001fef56 = v25483;
    *(uint8_t*)0x7fff001fef55 = v25484;
    *(uint8_t*)0x7fff001fef54 = v25485;
    *(uint8_t*)0x7fff001fef53 = v25486;
    *(uint8_t*)0x7fff001fef52 = v25487;
    *(uint8_t*)0x7fff001fef51 = v25488;
    *(uint8_t*)0x7fff001fef4f = v25471;
    *(uint8_t*)0x7fff001fef4e = v25472;
    *(uint8_t*)0x7fff001fef4d = v25473;
    *(uint8_t*)0x7fff001fef4c = v25474;
    *(uint8_t*)0x7fff001fef4b = v25475;
    *(uint8_t*)0x7fff001fef4a = v25476;
    *(uint8_t*)0x7fff001fef49 = v25477;
    *(uint128_t*)0x7fff001fef48 = v25540;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = v23483;
    *(uint8_t*)0x7fff001fef26 = v23484;
    *(uint8_t*)0x7fff001fef25 = v23485;
    *(uint8_t*)0x7fff001fef24 = v23486;
    *(uint8_t*)0x7fff001fef23 = v23487;
    *(uint8_t*)0x7fff001fef22 = v23488;
    *(uint8_t*)0x7fff001fef21 = v23489;
    *(uint8_t*)0x7fff001fef1f = v23464;
    *(uint8_t*)0x7fff001fef1e = v23465;
    *(uint8_t*)0x7fff001fef1d = v23466;
    *(uint8_t*)0x7fff001fef1c = v23467;
    *(uint8_t*)0x7fff001fef1b = v23468;
    *(uint8_t*)0x7fff001fef1a = v23469;
    *(uint8_t*)0x7fff001fef19 = v23470;
    *(uint128_t*)0x7fff001fef18 = v24462;
    *(uint8_t*)0x7fff001fef17 = v23472;
    *(uint8_t*)0x7fff001fef16 = v23473;
    *(uint8_t*)0x7fff001fef15 = v23474;
    *(uint8_t*)0x7fff001fef14 = v23475;
    *(uint8_t*)0x7fff001fef13 = v23476;
    *(uint8_t*)0x7fff001fef12 = v23477;
    *(uint8_t*)0x7fff001fef11 = v23478;
    *(uint8_t*)0x7fff001fef0f = v23453;
    *(uint8_t*)0x7fff001fef0e = v23454;
    *(uint8_t*)0x7fff001fef0d = v23455;
    *(uint8_t*)0x7fff001fef0c = v23456;
    *(uint8_t*)0x7fff001fef0b = v23457;
    *(uint8_t*)0x7fff001fef0a = v23458;
    *(uint8_t*)0x7fff001fef09 = v23459;
    *(uint128_t*)0x7fff001fef08 = v24423;
    *(uint8_t*)0x7fff001fef07 = v23442;
    *(uint8_t*)0x7fff001fef06 = v23443;
    *(uint8_t*)0x7fff001fef05 = v23444;
    *(uint8_t*)0x7fff001fef04 = v23445;
    *(uint8_t*)0x7fff001fef03 = v23446;
    *(uint8_t*)0x7fff001fef02 = v23447;
    *(uint8_t*)0x7fff001fef01 = v23448;
    *(uint8_t*)0x7fff001feeff = v23423;
    *(uint8_t*)0x7fff001feefe = v23424;
    *(uint8_t*)0x7fff001feefd = v23425;
    *(uint8_t*)0x7fff001feefc = v23426;
    *(uint8_t*)0x7fff001feefb = v23427;
    *(uint8_t*)0x7fff001feefa = v23428;
    *(uint8_t*)0x7fff001feef9 = v23429;
    *(uint128_t*)0x7fff001feef8 = v24384;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = v23382;
    *(uint8_t*)0x7fff001feed6 = v23383;
    *(uint8_t*)0x7fff001feed5 = v23384;
    *(uint8_t*)0x7fff001feed4 = v23385;
    *(uint8_t*)0x7fff001feed3 = v23386;
    *(uint8_t*)0x7fff001feed2 = v23387;
    *(uint8_t*)0x7fff001feed1 = v23388;
    *(uint8_t*)0x7fff001feecf = v23363;
    *(uint8_t*)0x7fff001feece = v23364;
    *(uint8_t*)0x7fff001feecd = v23365;
    *(uint8_t*)0x7fff001feecc = v23366;
    *(uint8_t*)0x7fff001feecb = v23367;
    *(uint8_t*)0x7fff001feeca = v23368;
    *(uint8_t*)0x7fff001feec9 = v23369;
    *(uint128_t*)0x7fff001feec8 = v24269;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = v23341;
    *(uint8_t*)0x7fff001feeb6 = v23342;
    *(uint8_t*)0x7fff001feeb5 = v23343;
    *(uint8_t*)0x7fff001feeb4 = v23344;
    *(uint8_t*)0x7fff001feeb3 = v23345;
    *(uint8_t*)0x7fff001feeb2 = v23346;
    *(uint8_t*)0x7fff001feeb1 = v23347;
    *(uint8_t*)0x7fff001feeaf = v23330;
    *(uint8_t*)0x7fff001feeae = v23331;
    *(uint8_t*)0x7fff001feead = v23332;
    *(uint8_t*)0x7fff001feeac = v23333;
    *(uint8_t*)0x7fff001feeab = v23334;
    *(uint8_t*)0x7fff001feeaa = v23335;
    *(uint8_t*)0x7fff001feea9 = v23336;
    *(uint128_t*)0x7fff001feea8 = v24192;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x7f;
    *(uint8_t*)0x7fff001fee9c = 0xff;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x1f;
    *(uint8_t*)0x7fff001fee99 = 0xef;
    *(uint128_t*)0x7fff001fee98 = 0x7fff001fefa6;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x3d;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x140003dc30000000000000000;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xef;
    *(uint128_t*)0x7fff001fee58 = 0x7fff001fef48;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x20000000000000000;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;
    *(uint8_t*)0x7fff001fee07 = v23023;
    *(uint8_t*)0x7fff001fee06 = v23024;
    *(uint8_t*)0x7fff001fee05 = v23025;
    *(uint8_t*)0x7fff001fee04 = v23026;
    *(uint8_t*)0x7fff001fee03 = v23027;
    *(uint8_t*)0x7fff001fee02 = v23028;
    *(uint8_t*)0x7fff001fee01 = v23029;
    *(uint8_t*)0x7fff001fedff = v23012;
    *(uint8_t*)0x7fff001fedfe = v23013;
    *(uint8_t*)0x7fff001fedfd = v23014;
    *(uint8_t*)0x7fff001fedfc = v23015;
    *(uint8_t*)0x7fff001fedfb = v23016;
    *(uint8_t*)0x7fff001fedfa = v23017;
    *(uint8_t*)0x7fff001fedf9 = v23018;
    *(uint128_t*)0x7fff001fedf8 = v23772;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x140214e64: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001fee3f = t1467;
    *(uint8_t*)0x7fff001fee3e = t1468;
    *(uint8_t*)0x7fff001fee3d = t1469;
    *(uint8_t*)0x7fff001fee3c = t1470;
    *(uint8_t*)0x7fff001fee3b = t1471;
    *(uint8_t*)0x7fff001fee3a = t1472;
    *(uint8_t*)0x7fff001fee39 = t1473;
    *(uint64_t*)0x7fff001fee38 = v26341;
```
