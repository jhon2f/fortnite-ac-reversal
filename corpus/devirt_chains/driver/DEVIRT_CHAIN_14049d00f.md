# Devirtualized pseudocode — chain driver_14049d00f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049d00f` |
| seed | `0x4242958f0517df25` |
| insns_emulated | `964` |
| expected_insns | `820` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 833 |
| raw mem_writes | 1435 |
| stmts after lifting | 2268 |
| constant-only writes before fold | 1152 |
| constant-only writes after fold  | 1152 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 616 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3039 ^ v3035)
    t3 = (v3041 * v3035)
    t4 = (v3052 >> 0x3c)
    t5 = (v3061 >> 0x26)
    t6 = zext<?>(v3072)
    t7 = (v3065 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
    t8 = (v3084 ^ v3082)
    t9 = (v3086 * v3082)
   t10 = (v3097 >> 0x3c)
   t11 = (v3106 >> 0x26)
   t12 = zext<?>(v3117)
   t13 = (v3110 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t14 = (v3075 ^ v3048)
   t15 = (v3127 * v3035)
   t16 = (v3120 ^ v3093)
   t17 = (v3138 * v3082)
   t18 = (v3145 ^ v3134)
   t19 = (v3156 ^ v3149)
   t20 = concat(0x0, ((v3170 == 0) ? 0x1 : 0x0))
   t21 = (v3209 ^ v3196)
   t22 = (v3211 * v3196)
   t23 = (v3222 >> 0x3c)
   t24 = (v3231 >> 0x26)
   t25 = zext<?>(v3246)
   t26 = (v3239 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
   t27 = (v3249 ^ v3218)
   t28 = (v3256 * v3196)
   t29 = (v3263 ^ v3134)
   t30 = (v3285 ^ v3278)
   t31 = concat(0x0, ((v3299 == 0) ? 0x1 : 0x0))
   t32 = (v3327 ^ v3325)
   t33 = (v3329 * v3325)
   t34 = (v3340 >> 0x3c)
   t35 = (v3349 >> 0x26)
   t36 = zext<?>(v3360)
   t37 = (v3353 >> (zext<64>(extract<7:0>(v3342)) & 0x3f))
   t38 = (v3363 ^ v3336)
   t39 = (v3370 * v3325)
   t40 = (v3377 ^ v3134)
   t41 = concat(0x0, ((v3410 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3410 == 0) ? 0x1 : 0x0))
   t43 = (v3442 ^ v3440)
   t44 = (v3446 * v3440)
   t45 = (v3457 >> 0x3c)
   t46 = (v3483 >> 0x20)
   t47 = zext<?>(v3494)
   t48 = (v3487 >> (zext<64>(extract<7:0>(v3459)) & 0x3f))
   t49 = (v3497 ^ v3453)
   t50 = (v3504 * v3440)
   t51 = (v3517 ^ v3515)
   t52 = (v3521 * v3515)
   t53 = (v3532 >> 0x3c)
   t54 = (v3541 >> 0x20)
   t55 = zext<?>(v3554)
   t56 = (v3547 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t57 = (v3557 ^ v3528)
   t58 = (v3564 * v3515)
   t59 = (v3571 ^ v3511)
   t60 = (v3582 ^ v3575)
   t61 = (v3593 ^ v3591)
   t62 = (v3606 * v3591)
   t63 = (v3617 >> 0x3c)
   t64 = (v3626 >> 0x20)
   t65 = zext<?>(v3641)
   t66 = (v3634 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t67 = (v3644 ^ v3613)
   t68 = (v3651 * v3591)
   t69 = (v3658 ^ v3511)
   t70 = (v3682 ^ v3662)
   t71 = (v3684 | v3584)
   t72 = concat(extract<63:8>(v3584), ((v3705 == 1) ? 0x1 : 0x0))
   t73 = (v3722 ^ v3720)
   t74 = (v3724 * v3720)
   t75 = (v3735 >> 0x3c)
   t76 = (v3744 >> 0x20)
   t77 = zext<?>(v3755)
   t78 = (v3748 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t79 = (v3758 ^ v3731)
   t80 = (v3765 * v3720)
   t81 = concat(0x0, (0x1 & ((v3705 == 1) ? 0x1 : 0x0)))
   t82 = (v3772 ^ v3669)
   t83 = (v3790 ^ v3783)
   t84 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3815)
   t86 = zext<?>(v3818)
   t87 = (v3841 ^ v3839)
   t88 = (v3845 * v3839)
   t89 = (v3856 >> 0x3c)
   t90 = (v3884 >> 0x22)
   t91 = zext<?>(v3897)
   t92 = (v3890 >> (zext<64>(extract<7:0>(v3858)) & 0x3f))
   t93 = (v3900 ^ v3852)
   t94 = (v3907 * v3839)
   t95 = (v3920 ^ v3918)
   t96 = (v3924 * v3918)
   t97 = (v3935 >> 0x3c)
   t98 = (v3944 >> 0x22)
   t99 = zext<?>(v3955)
  t100 = (v3948 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
  t101 = (v3958 ^ v3931)
  t102 = (v3965 * v3918)
  t103 = (v3914 ^ v3972)
  t104 = (v3983 ^ v3976)
  t105 = (v3994 ^ v3992)
  t106 = (v4009 * v3992)
  t107 = (v4020 >> 0x3c)
  t108 = (v4029 >> 0x22)
  t109 = zext<?>(v4044)
  t110 = (v4037 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
  t111 = (v4047 ^ v4016)
  t112 = (v4054 * v3992)
  t113 = (v4061 ^ v3972)
  t114 = (v4083 ^ v4065)
  t115 = (v4085 | v3985)
  t116 = concat(0xac4eb4d6631bb2, ((v4110 == 1) ? 0x1 : 0x0))
  t117 = (v4127 ^ v4125)
  t118 = (v4129 * v4125)
  t119 = (v4140 >> 0x3c)
  t120 = (v4149 >> 0x22)
  t121 = zext<?>(v4160)
  t122 = (v4153 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
  t123 = (v4163 ^ v4136)
  t124 = (v4170 * v4125)
  t125 = (v4177 ^ v3972)
  t126 = (v4195 ^ v4188)
  t127 = concat(0x0, ((v4202 == 1) ? 0x1 : 0x0))
  t128 = (v4243 ^ v4241)
  t129 = (v4245 * v4241)
  t130 = (v4256 >> 0x3c)
  t131 = (v4293 >> 0x20)
  t132 = zext<?>(v4304)
  t133 = (v4297 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
  t134 = (v4307 ^ v4252)
  t135 = (v4314 * v4241)
  t136 = (v4327 ^ v4325)
  t137 = (v4329 * v4325)
  t138 = (v4340 >> 0x3c)
  t139 = (v4349 >> 0x20)
  t140 = zext<?>(v4360)
  t141 = (v4353 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t142 = (v4363 ^ v4336)
  t143 = (v4370 * v4325)
  t144 = (v4377 ^ v4321)
  t145 = (v4388 ^ v4381)
  t146 = (v4399 ^ v4397)
  t147 = (v4412 * v4397)
  t148 = (v4423 >> 0x3c)
  t149 = (v4432 >> 0x20)
  t150 = zext<?>(v4447)
  t151 = (v4440 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
  t152 = (v4450 ^ v4419)
  t153 = (v4457 * v4397)
  t154 = (v4464 ^ v4321)
  t155 = (v4475 ^ v4468)
  t156 = (v4477 | v4390)
  t157 = concat(extract<63:8>(v4390), ((v4500 == 1) ? 0x1 : 0x0))
  t158 = (v4239 ^ v4504)
  t159 = (v4506 * v4504)
  t160 = (v4517 >> 0x3c)
  t161 = (v4526 >> 0x20)
  t162 = zext<?>(v4537)
  t163 = (v4530 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
  t164 = (v4540 ^ v4513)
  t165 = (v4547 * v4504)
  t166 = concat(extract<63:8>(v4390), 0x0)
  t167 = (v4554 ^ v4321)
  t168 = concat(0x0, ((v4580 == 1) ? 0x1 : 0x0))
  t169 = (v4621 | v4608)
  t170 = (v4623 | v3183)
  t171 = (v4630 | v3312)
  t172 = (v4730 | v4677)
  t173 = (v4755 * v4737)
  t174 = (v4761 + v4757)
  t175 = (v4763 * 0x600000000400)
  t176 = zext<?>(v4881)
  t177 = (0x35 + v4954)
  t178 = (v4958 & v4956)
  t179 = (v4967 >> 0x29)
  t180 = zext<?>(v4984)
  t181 = (v4985 << 0x29)
  t182 = (v4960 - v5000)
  t183 = (v5002 + v4993)
  t184 = (v5195 ^ v5193)
  t185 = (v5197 * v5193)
  t186 = (v5208 >> 0x3c)
  t187 = (v5217 >> 0x26)
  t188 = zext<?>(v5228)
  t189 = (v5221 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t190 = (v5231 ^ v5204)
  t191 = (v5246 * v5193)
  t192 = (v5253 ^ v3134)
  t193 = (v5275 + v5257)
  t194 = (v5292 | v3165)
  t195 = concat(0x0, ((v5299 == 1) ? 0x1 : 0x0))
  t196 = (v5305 ^ v5303)
  t197 = (v5307 * v5303)
  t198 = (v5318 >> 0x3c)
  t199 = concat(extract<63:8>(v5229), 0x20)
  t200 = (v5327 >> 0x20)
  t201 = zext<?>(v5338)
  t202 = (v5331 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
  t203 = zext<?>(v5363)
  t204 = (v5341 ^ v5314)
  t205 = (v5382 * v5303)
  t206 = (v5389 ^ v3511)
  t207 = (v5277 * v5364)
  t208 = (v5404 - v5400)
  t209 = (v5414 + v5400)
  t210 = (v5426 - v5418)
  t211 = (v5436 + v5428)
  t212 = (v5438 * v4728)
  t213 = (v5446 + v5418)
  t214 = (v4954 ^ v5458)
  t215 = (v5460 * v5458)
  t216 = (v5471 >> 0x3c)
  t217 = concat(extract<63:8>(v5428), 0xe2)
  t218 = (v5480 >> 0x22)
  t219 = zext<?>(v5491)
  t220 = (v5484 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t221 = (v5501 - v5450)
  t222 = (v5494 ^ v5467)
  t223 = (v5515 * v5458)
  t224 = (v5522 ^ v3972)
  t225 = (v5526 - v5450)
  t226 = (v5549 + v5541)
  t227 = (v5565 ^ v5563)
  t228 = (v5567 * v5563)
  t229 = (v5578 >> 0x3c)
  t230 = concat(extract<63:8>(v5574), 0x60)
  t231 = (v5587 >> 0x20)
  t232 = zext<?>(v5600)
  t233 = (v5593 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t234 = (v5603 ^ v5589)
  t235 = (v5610 * v5563)
  t236 = (v5617 ^ v4321)
  t237 = (v5621 - v5450)
  t238 = (v5662 - v5630)
  t239 = (v5686 + v5678)
  t240 = (v5630 + v4786)
  t241 = (v5712 + v5704)
  t242 = (v4799 - v5758)
  t243 = (v5775 + v5783)
  t244 = concat(extract<63:8>(v5678), 0x0)
  t245 = (v5804 | v3700)
  t246 = concat(extract<63:8>(v5806), ((v5811 == 0) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v5806), (((v5811 == 0) ? 0x1 : 0x0) & 0xac))
  t248 = zext<?>(v5830)
  t249 = (v5840 * v5785)
  t250 = zext<?>(v5867)
  t251 = (v5868 - v5758)
  t252 = (v5875 - v5842)
  t253 = (v5883 + v5783)
  t254 = (v5785 - v5842)
  t255 = (v5842 + v5758)
  t256 = (v5937 + v5929)
  t257 = (v5963 - v5961)
  t258 = (v5973 * v5965)
  t259 = (v5979 - v5961)
  t260 = (v5961 + v5975)
  t261 = (v5981 - v5975)
  t262 = (v5965 - v5975)
  t263 = (v5865 >> 0x2)
  t264 = (v6069 - v6054)
  t265 = (v6104 + v6054)
  t266 = (v6126 | v3819)
  t267 = (v6187 - v6189)
  t268 = (v6208 | v4105)
  t269 = concat(extract<63:8>(v6108), ((v6215 == 0) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v6108), (((v6215 == 0) ? 0x1 : 0x0) | 0x1))
  t271 = concat(extract<63:8>(v6108), ((((v6215 == 0) ? 0x1 : 0x0) | 0x1) & 0xad))
  t272 = zext<?>(v6304)
  t273 = (v6307 * v6191)
  t274 = (v6314 + v6189)
  t275 = (v6337 * v4737)
  t276 = (v6343 + v6339)
  t277 = (v6345 * v3037)
  t278 = (v6379 ^ v6185)
  t279 = (v5833 * v6398)
  t280 = (v6410 - v6406)
  t281 = (v6398 - v6406)
  t282 = (v6483 + v5257)
  t283 = (v6485 * v6493)
  t284 = (v5393 - v6495)
  t285 = (v6507 + v6499)
  t286 = (v6495 + v4786)
  t287 = (v6525 + v6517)
  t288 = (v6509 * v6535)
  t289 = (v6527 + v6537)
  t290 = (v6560 * v6493)
  t291 = (v6566 * v6493)
  t292 = (v6572 + v6568)
  t293 = (v6568 - v6582)
  t294 = (v6594 + v6586)
  t295 = (v6596 * v6535)
  t296 = (v6586 - v6604)
  t297 = (v6616 + v6608)
  t298 = (v6638 + v6630)
  t299 = (v6660 + v6652)
  t300 = (v6562 + v4816)
  t301 = (v6674 + v6582)
  t302 = (v6682 + v6604)
  t303 = (v6722 + v6714)
  t304 = (v6724 + v6217)
  t305 = (v6824 * v7039)
  t306 = (v7045 >> 0x20)
  t307 = (v7054 >> 0x3c)
  t308 = (v7047 >> (zext<64>(extract<7:0>(v7056)) & 0x3f))
  t309 = (v7063 ^ v7041)
  t310 = (v7072 * v7039)
  t311 = (v7079 ^ v7035)
  t312 = (v7090 * v7083)
  t313 = (v7096 ^ v7092)
  t314 = concat(extract<63:8>(v7098), 0x0)
  t315 = concat(extract<63:8>(v7098), 0x8)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<31:0>(v3054)
  t401 = extract<31:0>(v3099)
  t402 = extract<63:56>(v3165)
  t403 = extract<55:48>(v3165)
  t404 = extract<47:40>(v3165)
  t405 = extract<39:32>(v3165)
  t406 = extract<31:24>(v3165)
  t407 = extract<23:16>(v3165)
  t408 = extract<15:8>(v3165)
  t409 = extract<63:56>(v3037)
  t410 = extract<55:48>(v3037)
  t411 = extract<47:40>(v3037)
  t412 = extract<39:32>(v3037)
  t413 = extract<31:24>(v3037)
  t414 = extract<23:16>(v3037)
  t415 = extract<15:8>(v3037)
  t416 = extract<31:0>(v3224)
  t417 = extract<63:56>(v3134)
  t418 = extract<55:48>(v3134)
  t419 = extract<47:40>(v3134)
  t420 = extract<39:32>(v3134)
  t421 = extract<31:24>(v3134)
  t422 = extract<23:16>(v3134)
  t423 = extract<15:8>(v3134)
  t424 = extract<63:56>(v3294)
  t425 = extract<55:48>(v3294)
  t426 = extract<47:40>(v3294)
  t427 = extract<39:32>(v3294)
  t428 = extract<31:24>(v3294)
  t429 = extract<23:16>(v3294)
  t430 = extract<15:8>(v3294)
  t431 = extract<31:0>(v3342)
  t432 = (v3381 - v3388)
  t433 = extract<31:0>(v3459)
  t434 = extract<31:0>(v3534)
  t435 = extract<63:56>(v3519)
  t436 = extract<55:48>(v3519)
  t437 = extract<47:40>(v3519)
  t438 = extract<39:32>(v3519)
  t439 = extract<31:24>(v3519)
  t440 = extract<23:16>(v3519)
  t441 = extract<15:8>(v3519)
  t442 = extract<31:0>(v3619)
  t443 = extract<63:56>(v3511)
  t444 = extract<55:48>(v3511)
  t445 = extract<47:40>(v3511)
  t446 = extract<39:32>(v3511)
  t447 = extract<31:24>(v3511)
  t448 = extract<23:16>(v3511)
  t449 = extract<15:8>(v3511)
  t450 = extract<63:56>(v3700)
  t451 = extract<55:48>(v3700)
  t452 = extract<47:40>(v3700)
  t453 = extract<39:32>(v3700)
  t454 = extract<31:24>(v3700)
  t455 = extract<23:16>(v3700)
  t456 = extract<15:8>(v3700)
  t457 = extract<31:0>(v3737)
  t458 = extract<63:56>(v3792)
  t459 = extract<55:48>(v3792)
  t460 = extract<47:40>(v3792)
  t461 = extract<39:32>(v3792)
  t462 = extract<31:24>(v3792)
  t463 = extract<23:16>(v3792)
  t464 = extract<15:8>(v3792)
  t465 = (0x1 & ((v3705 == 1) ? 0x1 : 0x0))
  t466 = zext<?>(v3814)
  t467 = (extract<31:0>(v3812) & v3815)
  t468 = extract<63:56>(v3819)
  t469 = extract<55:48>(v3819)
  t470 = extract<47:40>(v3819)
  t471 = extract<39:32>(v3819)
  t472 = extract<31:24>(v3818)
  t473 = extract<23:16>(v3818)
  t474 = extract<15:8>(v3818)
  t475 = extract<31:0>(v3858)
  t476 = extract<31:0>(v3937)
  t477 = extract<63:56>(v3922)
  t478 = extract<55:48>(v3922)
  t479 = extract<47:40>(v3922)
  t480 = extract<39:32>(v3922)
  t481 = extract<31:24>(v3922)
  t482 = extract<23:16>(v3922)
  t483 = extract<15:8>(v3922)
  t484 = extract<31:0>(v4022)
  t485 = extract<63:56>(v3972)
  t486 = extract<55:48>(v3972)
  t487 = extract<47:40>(v3972)
  t488 = extract<39:32>(v3972)
  t489 = extract<31:24>(v3972)
  t490 = extract<23:16>(v3972)
  t491 = extract<15:8>(v3972)
  t492 = extract<63:56>(v4105)
  t493 = extract<55:48>(v4105)
  t494 = extract<47:40>(v4105)
  t495 = extract<39:32>(v4105)
  t496 = extract<31:24>(v4105)
  t497 = extract<23:16>(v4105)
  t498 = extract<15:8>(v4105)
  t499 = extract<31:0>(v4142)
  t500 = extract<63:56>(v4197)
  t501 = extract<55:48>(v4197)
  t502 = extract<47:40>(v4197)
  t503 = extract<39:32>(v4197)
  t504 = extract<31:24>(v4197)
  t505 = extract<23:16>(v4197)
  t506 = extract<15:8>(v4197)
  t507 = extract<31:0>(v4258)
  t508 = extract<31:0>(v4342)
  t509 = extract<63:56>(v4239)
  t510 = extract<55:48>(v4239)
  t511 = extract<47:40>(v4239)
  t512 = extract<39:32>(v4239)
  t513 = extract<31:24>(v4239)
  t514 = extract<23:16>(v4239)
  t515 = extract<15:8>(v4239)
  t516 = extract<31:0>(v4425)
  t517 = extract<31:0>(v4519)
  t518 = (v4565 - v4572)
  t519 = extract<63:56>(v4677)
  t520 = extract<55:48>(v4677)
  t521 = extract<47:40>(v4677)
  t522 = extract<39:32>(v4677)
  t523 = extract<31:24>(v4677)
  t524 = extract<23:16>(v4677)
  t525 = extract<15:8>(v4677)
  t526 = extract<63:56>(v4737)
  t527 = extract<55:48>(v4737)
  t528 = extract<47:40>(v4737)
  t529 = extract<39:32>(v4737)
  t530 = extract<31:24>(v4737)
  t531 = extract<23:16>(v4737)
  t532 = extract<15:8>(v4737)
  t533 = extract<63:56>(v4771)
  t534 = extract<55:48>(v4771)
  t535 = extract<47:40>(v4771)
  t536 = extract<39:32>(v4771)
  t537 = extract<31:24>(v4771)
  t538 = extract<23:16>(v4771)
  t539 = extract<15:8>(v4771)
  t540 = extract<63:56>(v4803)
  t541 = extract<55:48>(v4803)
  t542 = extract<47:40>(v4803)
  t543 = extract<39:32>(v4803)
  t544 = extract<31:24>(v4803)
  t545 = extract<23:16>(v4803)
  t546 = extract<15:8>(v4803)
  t547 = extract<63:56>(v4829)
  t548 = extract<55:48>(v4829)
  t549 = extract<47:40>(v4829)
  t550 = extract<39:32>(v4829)
  t551 = extract<31:24>(v4829)
  t552 = extract<23:16>(v4829)
  t553 = extract<15:8>(v4829)
  t554 = extract<63:56>(v4855)
  t555 = extract<55:48>(v4855)
  t556 = extract<47:40>(v4855)
  t557 = extract<39:32>(v4855)
  t558 = extract<31:24>(v4855)
  t559 = extract<23:16>(v4855)
  t560 = extract<15:8>(v4855)
  t561 = extract<63:56>(v4868)
  t562 = extract<55:48>(v4868)
  t563 = extract<47:40>(v4868)
  t564 = extract<39:32>(v4868)
  t565 = extract<31:24>(v4868)
  t566 = extract<23:16>(v4868)
  t567 = extract<15:8>(v4868)
  t568 = extract<31:0>(v2057)
  t569 = extract<63:56>(v4882)
  t570 = extract<55:48>(v4882)
  t571 = extract<47:40>(v4882)
  t572 = extract<39:32>(v4882)
  t573 = extract<63:56>(v4895)
  t574 = extract<55:48>(v4895)
  t575 = extract<47:40>(v4895)
  t576 = extract<39:32>(v4895)
  t577 = extract<31:24>(v4895)
  t578 = extract<23:16>(v4895)
  t579 = extract<15:8>(v4895)
  t580 = (v4960 - 0x35)
  t581 = (extract<31:0>(v4969) + zext<?>(v4978))
  t582 = extract<31:0>(v5210)
  t583 = extract<63:56>(v5257)
  t584 = extract<55:48>(v5257)
  t585 = extract<47:40>(v5257)
  t586 = extract<39:32>(v5257)
  t587 = extract<31:24>(v5257)
  t588 = extract<23:16>(v5257)
  t589 = extract<15:8>(v5257)
  t590 = extract<31:0>(v5320)
  t591 = (extract<31:0>(v5361) & extract<31:0>(v5301))
  t592 = extract<63:56>(v5364)
  t593 = extract<55:48>(v5364)
  t594 = extract<47:40>(v5364)
  t595 = extract<39:32>(v5364)
  t596 = extract<31:24>(v5363)
  t597 = extract<23:16>(v5363)
  t598 = extract<15:8>(v5363)
  t599 = extract<31:0>(v5473)
  t600 = extract<31:0>(v5580)
  t601 = extract<63:56>(v5728)
  t602 = extract<55:48>(v5728)
  t603 = extract<47:40>(v5728)
  t604 = extract<39:32>(v5728)
  t605 = extract<31:24>(v5728)
  t606 = extract<23:16>(v5728)
  t607 = extract<15:8>(v5728)
  t608 = (((v5811 == 0) ? 0x1 : 0x0) & 0xac)
  t609 = zext<?>(v5829)
  t610 = (0x2e704743 & extract<31:0>(v5865))
  t611 = extract<63:56>(v6217)
  t612 = extract<55:48>(v6217)
  t613 = extract<47:40>(v6217)
  t614 = extract<39:32>(v6217)
  t615 = extract<31:24>(v6217)
  t616 = extract<23:16>(v6217)
  t617 = extract<15:8>(v6217)
  t618 = extract<63:56>(v5953)
  t619 = extract<55:48>(v5953)
  t620 = extract<47:40>(v5953)
  t621 = extract<39:32>(v5953)
  t622 = extract<31:24>(v5953)
  t623 = extract<23:16>(v5953)
  t624 = extract<15:8>(v5953)
  t625 = extract<63:56>(v6061)
  t626 = extract<55:48>(v6061)
  t627 = extract<47:40>(v6061)
  t628 = extract<39:32>(v6061)
  t629 = extract<31:24>(v6061)
  t630 = extract<23:16>(v6061)
  t631 = extract<15:8>(v6061)
  t632 = extract<63:56>(v6252)
  t633 = extract<55:48>(v6252)
  t634 = extract<47:40>(v6252)
  t635 = extract<39:32>(v6252)
  t636 = extract<31:24>(v6252)
  t637 = extract<23:16>(v6252)
  t638 = extract<15:8>(v6252)
  t639 = extract<63:56>(v6108)
  t640 = extract<55:48>(v6108)
  t641 = extract<47:40>(v6108)
  t642 = extract<39:32>(v6108)
  t643 = extract<31:24>(v6108)
  t644 = extract<23:16>(v6108)
  t645 = extract<15:8>(v6108)
  t646 = ((((v6215 == 0) ? 0x1 : 0x0) | 0x1) & 0xad)
  t647 = zext<?>(v6303)
  t648 = extract<63:56>(v6318)
  t649 = extract<55:48>(v6318)
  t650 = extract<47:40>(v6318)
  t651 = extract<39:32>(v6318)
  t652 = extract<31:24>(v6318)
  t653 = extract<23:16>(v6318)
  t654 = extract<15:8>(v6318)
  t655 = extract<63:56>(v6353)
  t656 = extract<55:48>(v6353)
  t657 = extract<47:40>(v6353)
  t658 = extract<39:32>(v6353)
  t659 = extract<31:24>(v6353)
  t660 = extract<23:16>(v6353)
  t661 = extract<15:8>(v6353)
  t662 = extract<63:56>(v6464)
  t663 = extract<55:48>(v6464)
  t664 = extract<47:40>(v6464)
  t665 = extract<39:32>(v6464)
  t666 = extract<31:24>(v6464)
  t667 = extract<23:16>(v6464)
  t668 = extract<15:8>(v6464)
  t669 = extract<63:56>(v6541)
  t670 = extract<55:48>(v6541)
  t671 = extract<47:40>(v6541)
  t672 = extract<39:32>(v6541)
  t673 = extract<31:24>(v6541)
  t674 = extract<23:16>(v6541)
  t675 = extract<15:8>(v6541)
  t676 = extract<63:56>(v6804)
  t677 = extract<55:48>(v6804)
  t678 = extract<47:40>(v6804)
  t679 = extract<39:32>(v6804)
  t680 = extract<31:24>(v6804)
  t681 = extract<23:16>(v6804)
  t682 = extract<15:8>(v6804)
  t683 = extract<63:56>(v6780)
  t684 = extract<55:48>(v6780)
  t685 = extract<47:40>(v6780)
  t686 = extract<39:32>(v6780)
  t687 = extract<31:24>(v6780)
  t688 = extract<23:16>(v6780)
  t689 = extract<15:8>(v6780)
  t690 = extract<63:56>(v6802)
  t691 = extract<55:48>(v6802)
  t692 = extract<47:40>(v6802)
  t693 = extract<39:32>(v6802)
  t694 = extract<31:24>(v6802)
  t695 = extract<23:16>(v6802)
  t696 = extract<15:8>(v6802)
  t697 = extract<63:56>(v6778)
  t698 = extract<55:48>(v6778)
  t699 = extract<47:40>(v6778)
  t700 = extract<39:32>(v6778)
  t701 = extract<31:24>(v6778)
  t702 = extract<23:16>(v6778)
  t703 = extract<15:8>(v6778)
  t704 = extract<63:56>(v6788)
  t705 = extract<55:48>(v6788)
  t706 = extract<47:40>(v6788)
  t707 = extract<39:32>(v6788)
  t708 = extract<31:24>(v6788)
  t709 = extract<23:16>(v6788)
  t710 = extract<15:8>(v6788)
  t711 = extract<63:56>(v6820)
  t712 = extract<55:48>(v6820)
  t713 = extract<47:40>(v6820)
  t714 = extract<39:32>(v6820)
  t715 = extract<31:24>(v6820)
  t716 = extract<23:16>(v6820)
  t717 = extract<15:8>(v6820)
  t718 = extract<63:56>(v6818)
  t719 = extract<55:48>(v6818)
  t720 = extract<47:40>(v6818)
  t721 = extract<39:32>(v6818)
  t722 = extract<31:24>(v6818)
  t723 = extract<23:16>(v6818)
  t724 = extract<15:8>(v6818)
  t725 = (v7098 - 0x40)
  t726 = (v7098 - 0x320)
  t727 = extract<63:56>(v7037)
  t728 = extract<55:48>(v7037)
  t729 = extract<47:40>(v7037)
  t730 = extract<39:32>(v7037)
  t731 = extract<31:24>(v7037)
  t732 = extract<23:16>(v7037)
  t733 = extract<15:8>(v7037)
  t734 = extract<63:56>(v7098)
  t735 = extract<55:48>(v7098)
  t736 = extract<47:40>(v7098)
  t737 = extract<39:32>(v7098)
  t738 = extract<31:24>(v7098)
  t739 = extract<23:16>(v7098)
  t740 = extract<15:8>(v7098)
  t741 = extract<63:56>(v7035)
  t742 = extract<55:48>(v7035)
  t743 = extract<47:40>(v7035)
  t744 = extract<39:32>(v7035)
  t745 = extract<31:24>(v7035)
  t746 = extract<23:16>(v7035)
  t747 = extract<15:8>(v7035)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141846bf6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141de8172: mov rbp, rsp
    rbp = v2783;

    // 0x141de817c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141de8188: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x141de81bb: seta bl
    rbx = t1;

    // 0x141de81d4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141de8221: add r10, rcx
    r10 = v2959;

    // 0x141de8234: mov rbx, r8
    rbx = v2818;

    // 0x141de8259: mov rax, rdx
    rax = v2878;

    // 0x141de825c: mov r8, rdx
    r8 = v2878;

    // 0x141de825f: xor r8, rsi
    r8 = t2;

    // 0x141de8262: imul r8, rsi
    r8 = t3;

    // 0x141de8266: mov rdx, r8
    rdx = v3048;

    // 0x141de8269: shr rdx, 0x3c
    rdx = t4;

    // 0x141de826d: mov r14, r8
    r14 = v3048;

    // 0x141de8273: shr r14, cl
    r14 = t5;

    // 0x141de8276: mov ecx, edx
    rcx = t6;

    // 0x141de8278: shr r14, cl
    r14 = t7;

    // 0x141de8285: mov r10, rax
    r10 = v3037;

    // 0x141de8288: xor r10, r9
    r10 = t8;

    // 0x141de828b: imul r10, r9
    r10 = t9;

    // 0x141de828f: mov rdx, r10
    rdx = v3093;

    // 0x141de8292: shr rdx, 0x3c
    rdx = t10;

    // 0x141de8296: mov r11, r10
    r11 = v3093;

    // 0x141de829c: shr r11, cl
    r11 = t11;

    // 0x141de829f: mov ecx, edx
    rcx = t12;

    // 0x141de82a1: shr r11, cl
    r11 = t13;

    // 0x141de82a4: xor r14, r8
    r14 = t14;

    // 0x141de82a7: imul r14, rsi
    r14 = t15;

    // 0x141de82ab: xor r11, r10
    r11 = t16;

    // 0x141de82ae: imul r11, r9
    r11 = t17;

    // 0x141de82b2: xor r11, r14
    r11 = t18;

    // 0x141de82c1: xor rcx, r11
    rcx = t19;

    // 0x141de82cb: setne dl
    rdx = t20;

    // 0x141de82e0: mov r8, rax
    r8 = v3037;

    // 0x141de82e3: xor r8, rsi
    r8 = t21;

    // 0x141de82e6: imul r8, rsi
    r8 = t22;

    // 0x141de82ea: mov rdx, r8
    rdx = v3218;

    // 0x141de82ed: shr rdx, 0x3c
    rdx = t23;

    // 0x141de82f1: mov r10, r8
    r10 = v3218;

    // 0x141de82fb: shr r10, cl
    r10 = t24;

    // 0x141de82fe: mov ecx, edx
    rcx = t25;

    // 0x141de8300: shr r10, cl
    r10 = t26;

    // 0x141de8303: xor r10, r8
    r10 = t27;

    // 0x141de8306: imul r10, rsi
    r10 = t28;

    // 0x141de8311: xor r10, r14
    r10 = t29;

    // 0x141de8320: xor rcx, r10
    rcx = t30;

    // 0x141de832a: setne dl
    rdx = t31;

    // 0x141de833b: mov r8, rax
    r8 = v3037;

    // 0x141de833e: xor r8, rsi
    r8 = t32;

    // 0x141de8341: imul r8, rsi
    r8 = t33;

    // 0x141de8345: mov rdx, r8
    rdx = v3336;

    // 0x141de8348: shr rdx, 0x3c
    rdx = t34;

    // 0x141de834c: mov r10, r8
    r10 = v3336;

    // 0x141de8352: shr r10, cl
    r10 = t35;

    // 0x141de8355: mov ecx, edx
    rcx = t36;

    // 0x141de8357: shr r10, cl
    r10 = t37;

    // 0x141de835a: xor r10, r8
    r10 = t38;

    // 0x141de835d: imul r10, rsi
    r10 = t39;

    // 0x141de8361: xor r10, r14
    r10 = t40;

    // 0x141de8375: sete al
    rax = t41;

    // 0x141de837c: setne dl
    rdx = t42;

    // 0x141de8383: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141de8395: mov r8, rax
    r8 = v3438;

    // 0x141de8398: mov r9, rax
    r9 = v3438;

    // 0x141de839b: xor r8, rdx
    r8 = t43;

    // 0x141de839e: imul r8, rdx
    r8 = t44;

    // 0x141de83a2: mov rsi, r8
    rsi = v3453;

    // 0x141de83a5: shr rsi, 0x3c
    rsi = t45;

    // 0x141de83b1: mov rax, r8
    rax = v3453;

    // 0x141de83b7: shr rax, cl
    rax = t46;

    // 0x141de83ba: mov ecx, esi
    rcx = t47;

    // 0x141de83bc: shr rax, cl
    rax = t48;

    // 0x141de83bf: xor rax, r8
    rax = t49;

    // 0x141de83c2: imul rax, rdx
    rax = t50;

    // 0x141de83d0: mov r8, r9
    r8 = v3444;

    // 0x141de83d3: mov r14, r9
    r14 = v3444;

    // 0x141de83d6: xor r8, rdx
    r8 = t51;

    // 0x141de83d9: imul r8, rdx
    r8 = t52;

    // 0x141de83dd: mov rsi, r8
    rsi = v3528;

    // 0x141de83e0: shr rsi, 0x3c
    rsi = t53;

    // 0x141de83e4: mov r10, r8
    r10 = v3528;

    // 0x141de83ed: shr r10, cl
    r10 = t54;

    // 0x141de83f0: mov ecx, esi
    rcx = t55;

    // 0x141de83f2: shr r10, cl
    r10 = t56;

    // 0x141de83f5: xor r10, r8
    r10 = t57;

    // 0x141de83f8: imul r10, rdx
    r10 = t58;

    // 0x141de83fc: xor r10, rax
    r10 = t59;

    // 0x141de8409: xor rdx, r10
    rdx = t60;

    // 0x141de8416: mov r10, r14
    r10 = v3519;

    // 0x141de8420: xor r10, r8
    r10 = t61;

    // 0x141de8423: imul r10, r8
    r10 = t62;

    // 0x141de8427: mov rsi, r10
    rsi = v3613;

    // 0x141de842a: shr rsi, 0x3c
    rsi = t63;

    // 0x141de842e: mov r11, r10
    r11 = v3613;

    // 0x141de8438: shr r11, cl
    r11 = t64;

    // 0x141de843b: mov ecx, esi
    rcx = t65;

    // 0x141de843d: shr r11, cl
    r11 = t66;

    // 0x141de8440: xor r11, r10
    r11 = t67;

    // 0x141de8443: imul r11, r8
    r11 = t68;

    // 0x141de8447: xor r11, rax
    r11 = t69;

    // 0x141de844a: mov r8, rax
    r8 = v3511;

    // 0x141de845e: xor rax, r11
    rax = t70;

    // 0x141de8467: or rax, rdx
    rax = t71;

    // 0x141de8471: sete dl
    rdx = t72;

    // 0x141de847e: mov r11, r14
    r11 = v3519;

    // 0x141de8481: xor r11, r10
    r11 = t73;

    // 0x141de8484: imul r11, r10
    r11 = t74;

    // 0x141de8488: mov rsi, r11
    rsi = v3731;

    // 0x141de848b: shr rsi, 0x3c
    rsi = t75;

    // 0x141de848f: mov r14, r11
    r14 = v3731;

    // 0x141de8495: shr r14, cl
    r14 = t76;

    // 0x141de8498: mov ecx, esi
    rcx = t77;

    // 0x141de849a: shr r14, cl
    r14 = t78;

    // 0x141de849d: xor r14, r11
    r14 = t79;

    // 0x141de84a0: imul r14, r10
    r14 = t80;

    // 0x141de84a4: and dil, dl
    rdi = t81;

    // 0x141de84a7: xor r14, r8
    r14 = t82;

    // 0x141de84b4: xor rax, r14
    rax = t83;

    // 0x141de84c3: sete al
    rax = t84;

    // 0x141de84c6: movzx ecx, dil
    rcx = t85;

    // 0x141de84ca: and eax, ecx
    rax = t86;

    // 0x141de84d0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141de84e2: mov r10, rax
    r10 = v3837;

    // 0x141de84e5: mov r8, rax
    r8 = v3837;

    // 0x141de84e8: xor r10, rdi
    r10 = t87;

    // 0x141de84eb: imul r10, rdi
    r10 = t88;

    // 0x141de84ef: mov rsi, r10
    rsi = v3852;

    // 0x141de84f2: shr rsi, 0x3c
    rsi = t89;

    // 0x141de84f8: mov r9, rbx
    r9 = v2995;

    // 0x141de84ff: mov rdx, r10
    rdx = v3852;

    // 0x141de8506: shr rdx, cl
    rdx = t90;

    // 0x141de8509: mov ecx, esi
    rcx = t91;

    // 0x141de850b: shr rdx, cl
    rdx = t92;

    // 0x141de850e: xor rdx, r10
    rdx = t93;

    // 0x141de8511: imul rdx, rdi
    rdx = t94;

    // 0x141de851f: mov r10, r8
    r10 = v3843;

    // 0x141de8522: mov r11, r8
    r11 = v3843;

    // 0x141de8525: xor r10, rdi
    r10 = t95;

    // 0x141de8528: imul r10, rdi
    r10 = t96;

    // 0x141de852c: mov rsi, r10
    rsi = v3931;

    // 0x141de852f: shr rsi, 0x3c
    rsi = t97;

    // 0x141de8533: mov r8, r10
    r8 = v3931;

    // 0x141de8538: shr r8, cl
    r8 = t98;

    // 0x141de853b: mov ecx, esi
    rcx = t99;

    // 0x141de853d: shr r8, cl
    r8 = t100;

    // 0x141de8540: xor r8, r10
    r8 = t101;

    // 0x141de8543: imul r8, rdi
    r8 = t102;

    // 0x141de8547: xor rdx, r8
    rdx = t103;

    // 0x141de8554: xor rdi, rdx
    rdi = t104;

    // 0x141de8561: mov r10, r11
    r10 = v3922;

    // 0x141de8564: mov r14, r11
    r14 = v3922;

    // 0x141de856b: xor r10, rdx
    r10 = t105;

    // 0x141de856e: imul r10, rdx
    r10 = t106;

    // 0x141de8572: mov rsi, r10
    rsi = v4016;

    // 0x141de8575: shr rsi, 0x3c
    rsi = t107;

    // 0x141de8579: mov r11, r10
    r11 = v4016;

    // 0x141de8581: shr r11, cl
    r11 = t108;

    // 0x141de8584: mov ecx, esi
    rcx = t109;

    // 0x141de8586: shr r11, cl
    r11 = t110;

    // 0x141de8589: xor r11, r10
    r11 = t111;

    // 0x141de858c: imul r11, rdx
    r11 = t112;

    // 0x141de8590: xor r11, r8
    r11 = t113;

    // 0x141de85a4: xor rax, r11
    rax = t114;

    // 0x141de85a7: mov r11, r9
    r11 = v3867;

    // 0x141de85b4: or rax, rdi
    rax = t115;

    // 0x141de85be: sete dl
    rdx = t116;

    // 0x141de85cb: mov r10, r14
    r10 = v3996;

    // 0x141de85ce: xor r10, rdi
    r10 = t117;

    // 0x141de85d1: imul r10, rdi
    r10 = t118;

    // 0x141de85d5: mov rsi, r10
    rsi = v4136;

    // 0x141de85d8: shr rsi, 0x3c
    rsi = t119;

    // 0x141de85dc: mov r14, r10
    r14 = v4136;

    // 0x141de85e1: shr r14, cl
    r14 = t120;

    // 0x141de85e4: mov ecx, esi
    rcx = t121;

    // 0x141de85e6: shr r14, cl
    r14 = t122;

    // 0x141de85e9: xor r14, r10
    r14 = t123;

    // 0x141de85ec: imul r14, rdi
    r14 = t124;

    // 0x141de85f3: xor r14, r8
    r14 = t125;

    // 0x141de8600: xor rax, r14
    rax = t126;

    // 0x141de860f: sete al
    rax = t127;

    // 0x141de861b: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141de862a: mov rsi, r8
    rsi = v4239;

    // 0x141de862d: xor rsi, rdx
    rsi = t128;

    // 0x141de8630: imul rsi, rdx
    rsi = t129;

    // 0x141de8634: mov rdi, rsi
    rdi = v4252;

    // 0x141de8637: shr rdi, 0x3c
    rdi = t130;

    // 0x141de864a: mov r14, rsi
    r14 = v4252;

    // 0x141de8650: shr r14, cl
    r14 = t131;

    // 0x141de8653: mov ecx, edi
    rcx = t132;

    // 0x141de8655: shr r14, cl
    r14 = t133;

    // 0x141de8658: xor r14, rsi
    r14 = t134;

    // 0x141de865b: imul r14, rdx
    r14 = t135;

    // 0x141de8669: mov rsi, r8
    rsi = v4239;

    // 0x141de866c: xor rsi, rdx
    rsi = t136;

    // 0x141de866f: imul rsi, rdx
    rsi = t137;

    // 0x141de8673: mov rdi, rsi
    rdi = v4336;

    // 0x141de8676: shr rdi, 0x3c
    rdi = t138;

    // 0x141de867a: mov r10, rsi
    r10 = v4336;

    // 0x141de8680: shr r10, cl
    r10 = t139;

    // 0x141de8683: mov ecx, edi
    rcx = t140;

    // 0x141de8685: shr r10, cl
    r10 = t141;

    // 0x141de8688: xor r10, rsi
    r10 = t142;

    // 0x141de868b: imul r10, rdx
    r10 = t143;

    // 0x141de868f: xor r10, r14
    r10 = t144;

    // 0x141de869c: xor rdx, r10
    rdx = t145;

    // 0x141de86a9: mov r10, r8
    r10 = v4239;

    // 0x141de86b3: xor r10, rsi
    r10 = t146;

    // 0x141de86b6: imul r10, rsi
    r10 = t147;

    // 0x141de86ba: mov rdi, r10
    rdi = v4419;

    // 0x141de86bd: shr rdi, 0x3c
    rdi = t148;

    // 0x141de86c1: mov rbx, r10
    rbx = v4419;

    // 0x141de86cb: shr rbx, cl
    rbx = t149;

    // 0x141de86ce: mov ecx, edi
    rcx = t150;

    // 0x141de86d0: shr rbx, cl
    rbx = t151;

    // 0x141de86d3: xor rbx, r10
    rbx = t152;

    // 0x141de86d6: imul rbx, rsi
    rbx = t153;

    // 0x141de86da: xor rbx, r14
    rbx = t154;

    // 0x141de86e7: xor rcx, rbx
    rcx = t155;

    // 0x141de86ed: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3005;

    // 0x141de86f7: or rcx, rdx
    rcx = t156;

    // 0x141de86fa: sete dl
    rdx = t157;

    // 0x141de8707: xor r8, r11
    r8 = t158;

    // 0x141de870a: imul r8, r11
    r8 = t159;

    // 0x141de870e: mov rax, r8
    rax = v4513;

    // 0x141de8711: shr rax, 0x3c
    rax = t160;

    // 0x141de8715: mov r10, r8
    r10 = v4513;

    // 0x141de871b: shr r10, cl
    r10 = t161;

    // 0x141de871e: mov ecx, eax
    rcx = t162;

    // 0x141de8720: shr r10, cl
    r10 = t163;

    // 0x141de8723: xor r10, r8
    r10 = t164;

    // 0x141de8726: imul r10, r11
    r10 = t165;

    // 0x141de872a: and dl, sil
    rdx = t166;

    // 0x141de872d: xor r10, r14
    r10 = t167;

    // 0x141de8742: sete cl
    rcx = t168;

    // 0x141de874a: mov rdx, rcx
    rdx = v4588;

    // 0x141de8759: mov r13, qword ptr [rbp - 0x50]
    r13 = v3425;

    // 0x141de875d: or r13, rax
    r13 = t169;

    // 0x141de8760: or r13, qword ptr [rbp - 0x20]
    r13 = t170;

    // 0x141de8764: or r13, qword ptr [rbp - 0x18]
    r13 = t171;

    // 0x141de8773: mov rax, qword ptr [rbp - 0x10]
    rax = v4221;

    // 0x141de8777: or rax, rcx
    rax = v4644;

    // 0x141de877e: or r13, rax
    r13 = v4637;

    // 0x141de878c: mov rcx, rax
    rcx = v4695;

    // 0x141de878f: or rcx, rdx
    rcx = v4595;

    // 0x141de8799: mov r15, qword ptr [rbp - 0x48]
    r15 = v3819;

    // 0x141de879d: or rcx, r15
    rcx = v4728;

    // 0x141de87a0: or rcx, r13
    rcx = t172;

    // 0x141de87b4: imul rax, rcx
    rax = t173;

    // 0x141de87c2: add rcx, rax
    rcx = t174;

    // 0x141de87c5: imul rcx, qword ptr [r12 + 0x48]
    rcx = t175;

    // 0x141de87d2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141de87da: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x141de87df: mov r13, r12
    r13 = v2673;

    // 0x141de87e2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141de87ee: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141de87fd: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141de880c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141de881b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141de882a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141de8839: mov eax, dword ptr [r12 + 0x120]
    rax = t176;

    // 0x141de8848: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141de8857: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141de8870: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2967;

    // 0x141de8886: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4092;

    // 0x141de8891: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3922;

    // 0x141de8895: lea rax, [rbx + 0x35]
    rax = t177;

    // 0x141de88a3: and rcx, rax
    rcx = t178;

    // 0x141de88a6: mov rax, rbx
    rax = v4954;

    // 0x141de88a9: shr rax, 0x29
    rax = t179;

    // 0x141de88b1: adc eax, 0
    rax = t180;

    // 0x141de88b4: shl rax, 0x29
    rax = t181;

    // 0x141de88bf: sub rcx, rdx
    rcx = t182;

    // 0x141de88c2: add rcx, rax
    rcx = t183;

    // 0x141de88e8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x141de8914: sub rcx, rax
    rcx = v5081;

    // 0x141de8928: add r8, rax
    r8 = v5107;

    // 0x141de892f: add r8, rdx
    r8 = v5115;

    // 0x141de897a: mov r10, qword ptr [rbp - 0x80]
    r10 = v3037;

    // 0x141de897e: xor r10, rax
    r10 = t184;

    // 0x141de8981: imul r10, rax
    r10 = t185;

    // 0x141de8985: mov rdi, r10
    rdi = v5204;

    // 0x141de8988: shr rdi, 0x3c
    rdi = t186;

    // 0x141de898c: mov r9, r10
    r9 = v5204;

    // 0x141de8992: shr r9, cl
    r9 = t187;

    // 0x141de8995: mov ecx, edi
    rcx = t188;

    // 0x141de8997: shr r9, cl
    r9 = t189;

    // 0x141de899a: add rsi, rdx
    rsi = v5185;

    // 0x141de899d: xor r9, r10
    r9 = t190;

    // 0x141de89a0: imul r9, rax
    r9 = t191;

    // 0x141de89a4: xor r9, qword ptr [rbp - 0x118]
    r9 = t192;

    // 0x141de89b9: add rdx, r9
    rdx = t193;

    // 0x141de89bf: mov rax, qword ptr [rbp - 0x120]
    rax = v3294;

    // 0x141de89c6: or rax, qword ptr [rbp - 0x130]
    rax = t194;

    // 0x141de89cd: sete r10b
    r10 = t195;

    // 0x141de89db: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3519;

    // 0x141de89e2: xor rdi, r9
    rdi = t196;

    // 0x141de89e5: imul rdi, r9
    rdi = t197;

    // 0x141de89e9: mov rax, rdi
    rax = v5314;

    // 0x141de89ec: shr rax, 0x3c
    rax = t198;

    // 0x141de89f0: mov r12, rdi
    r12 = v5314;

    // 0x141de89f3: mov cl, byte ptr [rbp - 4]
    rcx = t199;

    // 0x141de89f6: shr r12, cl
    r12 = t200;

    // 0x141de89f9: mov ecx, eax
    rcx = t201;

    // 0x141de89fb: shr r12, cl
    r12 = t202;

    // 0x141de8a0c: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x141de8a10: and eax, r10d
    rax = t203;

    // 0x141de8a17: xor r12, rdi
    r12 = t204;

    // 0x141de8a1a: imul r12, r9
    r12 = t205;

    // 0x141de8a1e: xor r12, qword ptr [rbp - 0xf8]
    r12 = t206;

    // 0x141de8a25: imul rdx, rax
    rdx = t207;

    // 0x141de8a33: sub rax, rdx
    rax = t208;

    // 0x141de8a36: imul rax, qword ptr [rbp - 0x28]
    rax = v5406;

    // 0x141de8a3b: add rax, rdx
    rax = t209;

    // 0x141de8a3e: mov rcx, r12
    rcx = v5393;

    // 0x141de8a41: sub rcx, rax
    rcx = t210;

    // 0x141de8a4e: add r8, rcx
    r8 = t211;

    // 0x141de8a51: imul r8, r15
    r8 = t212;

    // 0x141de8a55: add r8, rax
    r8 = t213;

    // 0x141de8a62: xor rbx, rdx
    rbx = t214;

    // 0x141de8a65: imul rbx, rdx
    rbx = t215;

    // 0x141de8a69: mov rax, rbx
    rax = v5467;

    // 0x141de8a6c: shr rax, 0x3c
    rax = t216;

    // 0x141de8a70: mov r10, rbx
    r10 = v5467;

    // 0x141de8a73: mov cl, byte ptr [rbp - 3]
    rcx = t217;

    // 0x141de8a76: shr r10, cl
    r10 = t218;

    // 0x141de8a79: mov ecx, eax
    rcx = t219;

    // 0x141de8a7b: shr r10, cl
    r10 = t220;

    // 0x141de8a88: sub rsi, r8
    rsi = t221;

    // 0x141de8a93: xor r10, rbx
    r10 = t222;

    // 0x141de8a96: imul r10, rdx
    r10 = t223;

    // 0x141de8a9a: xor r10, qword ptr [rbp - 0xc0]
    r10 = t224;

    // 0x141de8aa1: sub r10, r8
    r10 = t225;

    // 0x141de8aa4: sub r10, rsi
    r10 = v5533;

    // 0x141de8ab1: add rdx, r10
    rdx = t226;

    // 0x141de8ac3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4239;

    // 0x141de8aca: xor rcx, rdi
    rcx = t227;

    // 0x141de8acd: imul rcx, rdi
    rcx = t228;

    // 0x141de8ad1: mov rax, rcx
    rax = v5574;

    // 0x141de8ad4: shr rax, 0x3c
    rax = t229;

    // 0x141de8ad8: mov r10, rcx
    r10 = v5574;

    // 0x141de8adb: mov r9, rcx
    r9 = v5574;

    // 0x141de8ade: mov cl, byte ptr [rbp - 1]
    rcx = t230;

    // 0x141de8ae1: shr r10, cl
    r10 = t231;

    // 0x141de8ae4: mov ecx, eax
    rcx = t232;

    // 0x141de8ae6: shr r10, cl
    r10 = t233;

    // 0x141de8ae9: xor r10, r9
    r10 = t234;

    // 0x141de8aec: imul r10, rdi
    r10 = t235;

    // 0x141de8af0: xor r10, r14
    r10 = t236;

    // 0x141de8af7: add rcx, r8
    rcx = v5450;

    // 0x141de8afa: sub r10, r8
    r10 = t237;

    // 0x141de8afd: sub r10, rsi
    r10 = v5638;

    // 0x141de8b00: sub r10, rdx
    r10 = v5646;

    // 0x141de8b0d: sub rax, rcx
    rax = t238;

    // 0x141de8b10: mov r8, qword ptr [rbp - 0x68]
    r8 = v4695;

    // 0x141de8b18: sub r10, rax
    r10 = v5654;

    // 0x141de8b25: add rdx, r10
    rdx = t239;

    // 0x141de8b28: add rcx, qword ptr [rbp - 0x20]
    rcx = t240;

    // 0x141de8b2c: add rcx, rax
    rcx = v5696;

    // 0x141de8b39: add rax, rcx
    rax = t241;

    // 0x141de8b3c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4588;

    // 0x141de8b44: add rax, rdx
    rax = v5714;

    // 0x141de8b55: mov r14, qword ptr [rbp - 0x40]
    r14 = v4092;

    // 0x141de8b66: sub r11, rcx
    r11 = t242;

    // 0x141de8b73: add r11, rax
    r11 = t243;

    // 0x141de8b78: mov r10b, byte ptr [rbp - 6]
    r10 = t244;

    // 0x141de8b7f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3792;

    // 0x141de8b86: or rdi, qword ptr [rbp - 0x148]
    rdi = t245;

    // 0x141de8b8d: setne dil
    rdi = t246;

    // 0x141de8b91: or dil, r10b
    rdi = t246;

    // 0x141de8b94: and dil, dl
    rdi = t247;

    // 0x141de8b97: movzx r9d, dil
    r9 = t248;

    // 0x141de8b9b: or r9, qword ptr [rbp - 0x18]
    r9 = v5831;

    // 0x141de8b9f: mov r10, r9
    r10 = v5833;

    // 0x141de8ba2: imul r10, r11
    r10 = t249;

    // 0x141de8ba9: mov rdx, r14
    rdx = v5749;

    // 0x141de8bb8: mov r15, qword ptr [rbp - 0x98]
    r15 = v4855;

    // 0x141de8bbf: and edi, r15d
    rdi = t250;

    // 0x141de8bc2: sub rdi, rcx
    rdi = t251;

    // 0x141de8bc5: sub rdi, r10
    rdi = t252;

    // 0x141de8bc8: add rdi, rax
    rdi = t253;

    // 0x141de8bcb: sub r11, r10
    r11 = t254;

    // 0x141de8bce: add r10, rcx
    r10 = t255;

    // 0x141de8bd1: mov rax, r8
    rax = v5672;

    // 0x141de8bd8: sub r11, rdi
    r11 = v5899;

    // 0x141de8bdb: add r10, rdi
    r10 = v5907;

    // 0x141de8be8: add r8, r10
    r8 = t256;

    // 0x141de8beb: mov r10, rsi
    r10 = v5722;

    // 0x141de8bf2: add r8, r11
    r8 = v5939;

    // 0x141de8bf5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3922;

    // 0x141de8bf9: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4803;

    // 0x141de8c00: sub r14, rdi
    r14 = t257;

    // 0x141de8c03: mov rcx, r9
    rcx = v5833;

    // 0x141de8c06: imul rcx, r14
    rcx = t258;

    // 0x141de8c0a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4882;

    // 0x141de8c11: sub rsi, rdi
    rsi = t259;

    // 0x141de8c14: add rdi, rcx
    rdi = t260;

    // 0x141de8c17: sub rsi, rcx
    rsi = t261;

    // 0x141de8c1a: sub r14, rcx
    r14 = t262;

    // 0x141de8c21: add rdi, rsi
    rdi = v5989;

    // 0x141de8c24: sub r14, rsi
    r14 = v6005;

    // 0x141de8c33: shr r15, cl
    r15 = t263;

    // 0x141de8c36: add r14, rdi
    r14 = v6017;

    // 0x141de8c39: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4829;

    // 0x141de8c40: sub rdx, r15
    rdx = t264;

    // 0x141de8c4e: or rcx, r10
    rcx = v6090;

    // 0x141de8c51: imul rcx, rdx
    rcx = v6071;

    // 0x141de8c55: add rcx, r15
    rcx = t265;

    // 0x141de8c66: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4842;

    // 0x141de8c71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4677;

    // 0x141de8c75: or rsi, qword ptr [rbp - 0x48]
    rsi = t266;

    // 0x141de8c8b: add r11, r10
    r11 = v6122;

    // 0x141de8ca0: add rsi, r10
    rsi = v6155;

    // 0x141de8ca3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4710;

    // 0x141de8cae: add rsi, r11
    rsi = v6145;

    // 0x141de8cb1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4868;

    // 0x141de8cb8: mov rdi, r15
    rdi = v6185;

    // 0x141de8cbb: mov rax, qword ptr [rbp - 0xc8]
    rax = v4908;

    // 0x141de8cc2: sub rdi, rax
    rdi = t267;

    // 0x141de8ccc: mov r11, qword ptr [rbp - 0x140]
    r11 = v4197;

    // 0x141de8cd3: or r11, qword ptr [rbp - 0x150]
    r11 = t268;

    // 0x141de8cda: mov r11, qword ptr [rbp - 0x10]
    r11 = v5728;

    // 0x141de8cea: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4771;

    // 0x141de8d03: setne cl
    rcx = t269;

    // 0x141de8d06: or cl, r10b
    rcx = t270;

    // 0x141de8d09: and cl, bl
    rcx = t271;

    // 0x141de8d0b: movzx ecx, cl
    rcx = t272;

    // 0x141de8d0e: or rcx, rdx
    rcx = v6305;

    // 0x141de8d11: imul rcx, rdi
    rcx = t273;

    // 0x141de8d15: add rcx, rax
    rcx = t274;

    // 0x141de8d29: imul rcx, qword ptr [rbp - 0x100]
    rcx = t275;

    // 0x141de8d3b: add rsi, rcx
    rsi = t276;

    // 0x141de8d3e: imul rsi, qword ptr [rbp - 0x80]
    rsi = t277;

    // 0x141de8d65: xor rsi, r15
    rsi = t278;

    // 0x141de8d68: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4895;

    // 0x141de8d6f: mov rax, qword ptr [rbp - 0x30]
    rax = v4925;

    // 0x141de8d73: sub rdi, rax
    rdi = v6394;

    // 0x141de8d76: imul r9, rdi
    r9 = t279;

    // 0x141de8d7a: sub rsi, rax
    rsi = v6387;

    // 0x141de8d7d: lea rcx, [r9 + rax]
    rcx = v6406;

    // 0x141de8d81: sub rsi, r9
    rsi = t280;

    // 0x141de8d84: sub rdi, r9
    rdi = t281;

    // 0x141de8d87: mov r10, qword ptr [rbp - 0x68]
    r10 = v4695;

    // 0x141de8d8f: add rcx, rsi
    rcx = v6418;

    // 0x141de8d92: sub rdi, rsi
    rdi = v6428;

    // 0x141de8d95: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4588;

    // 0x141de8d9d: add rdi, rcx
    rdi = v6442;

    // 0x141de8db1: add rcx, qword ptr [rbp - 0x38]
    rcx = t282;

    // 0x141de8db5: mov rax, qword ptr [rbp - 0x58]
    rax = v5364;

    // 0x141de8db9: imul rcx, rax
    rcx = t283;

    // 0x141de8dbd: sub r12, rcx
    r12 = t284;

    // 0x141de8dca: add rdx, r12
    rdx = t285;

    // 0x141de8dcd: add rcx, qword ptr [rbp - 0x20]
    rcx = t286;

    // 0x141de8ddb: add rsi, rcx
    rsi = t287;

    // 0x141de8dde: mov r8, qword ptr [rbp - 0x48]
    r8 = v3819;

    // 0x141de8de2: imul rdx, r8
    rdx = t288;

    // 0x141de8de6: add rsi, rdx
    rsi = t289;

    // 0x141de8dfa: imul rcx, rax
    rcx = t290;

    // 0x141de8e08: imul rsi, rax
    rsi = t291;

    // 0x141de8e16: add rdx, rsi
    rdx = t292;

    // 0x141de8e19: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6574;

    // 0x141de8e1e: sub rsi, rdx
    rsi = t293;

    // 0x141de8e2b: add rdi, rsi
    rdi = t294;

    // 0x141de8e2e: imul rdi, r8
    rdi = t295;

    // 0x141de8e32: sub rsi, rdi
    rsi = t296;

    // 0x141de8e3f: add r8, rsi
    r8 = t297;

    // 0x141de8e47: sub rsi, r8
    rsi = v6608;

    // 0x141de8e54: add r9, rsi
    r9 = t298;

    // 0x141de8e5b: sub rsi, r9
    rsi = v6630;

    // 0x141de8e68: add r10, rsi
    r10 = t299;

    // 0x141de8e6f: add rcx, qword ptr [rbp - 0x110]
    rcx = t300;

    // 0x141de8e76: add rcx, rdx
    rcx = t301;

    // 0x141de8e79: add rcx, rdi
    rcx = t302;

    // 0x141de8e7c: add rcx, r8
    rcx = v6690;

    // 0x141de8e7f: add rcx, r9
    rcx = v6698;

    // 0x141de8e82: add rcx, r10
    rcx = v6706;

    // 0x141de8e8f: add rdx, rcx
    rdx = t303;

    // 0x141de8e92: add rdx, r11
    rdx = t304;

    // 0x141de8e95: mov r12, r13
    r12 = v4801;

    // 0x141de8e9f: pop rbp
    rbp = v2057;

    // 0x14038f6c5: mov rsp, r12
    rsp = v6740;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5953;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6061;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6252;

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
    r9 = v6108;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6177;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6318;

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
    rdi = v6353;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6464;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v6774;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v6824;

    // 0x14001ac30: mov rdi, rcx
    rdi = v6768;

    // 0x14001ac3d: imul rdx, rax
    rdx = t305;

    // 0x14001ac41: mov r15, rdx
    r15 = v7041;

    // 0x14001ac44: shr r15, 0x20
    r15 = t306;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7041;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t307;

    // 0x14001ac4f: shr r15, cl
    r15 = t308;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t309;

    // 0x14001ac5f: imul r15, rax
    r15 = t310;

    // 0x14001ac63: xor r15, rbx
    r15 = t311;

    // 0x14001ac70: imul rax, r15
    rax = t312;

    // 0x14001ac7e: xor r8, rax
    r8 = t313;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7112;

    // 0x14027c200: mov rax, rcx
    rax = v7114;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t314;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t315;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049d026: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141846c07: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141846c15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141846c2a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141de8171: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141de8184: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141de81a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xef678d6a0e1c1be5;

    // 0x141de81b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0xef678d6a0e1c1be6;

    // 0x141de81cd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x20a0c73aa05bbab0;

    // 0x141de81e6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x20a0c73aa05bbaaf;

    // 0x141de81f5: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2903;

    // 0x141de8206: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x141de8224: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x141de8237: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdb15a33ecfb0e514;

    // 0x141de823d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3005;

    // 0x141de8276: mov ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x141de829f: mov ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141de82c4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t402;
    *(uint8_t*)0x7fff001fed06 = t403;
    *(uint8_t*)0x7fff001fed05 = t404;
    *(uint8_t*)0x7fff001fed04 = t405;
    *(uint8_t*)0x7fff001fed03 = t406;
    *(uint8_t*)0x7fff001fed02 = t407;
    *(uint8_t*)0x7fff001fed01 = t408;
    *(uint64_t*)0x7fff001fed00 = v3165;

    // 0x141de82ce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3183;

    // 0x141de82dc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t409;
    *(uint8_t*)0x7fff001fedb6 = t410;
    *(uint8_t*)0x7fff001fedb5 = t411;
    *(uint8_t*)0x7fff001fedb4 = t412;
    *(uint8_t*)0x7fff001fedb3 = t413;
    *(uint8_t*)0x7fff001fedb2 = t414;
    *(uint8_t*)0x7fff001fedb1 = t415;
    *(uint64_t*)0x7fff001fedb0 = v3037;

    // 0x141de82fe: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x141de830a: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t417;
    *(uint8_t*)0x7fff001fed1e = t418;
    *(uint8_t*)0x7fff001fed1d = t419;
    *(uint8_t*)0x7fff001fed1c = t420;
    *(uint8_t*)0x7fff001fed1b = t421;
    *(uint8_t*)0x7fff001fed1a = t422;
    *(uint8_t*)0x7fff001fed19 = t423;
    *(uint64_t*)0x7fff001fed18 = v3134;

    // 0x141de8323: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t424;
    *(uint8_t*)0x7fff001fed16 = t425;
    *(uint8_t*)0x7fff001fed15 = t426;
    *(uint8_t*)0x7fff001fed14 = t427;
    *(uint8_t*)0x7fff001fed13 = t428;
    *(uint8_t*)0x7fff001fed12 = t429;
    *(uint8_t*)0x7fff001fed11 = t430;
    *(uint64_t*)0x7fff001fed10 = v3294;

    // 0x141de832d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3312;

    // 0x141de8355: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x141de8372: cmp r10, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x141de8378: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x141de837f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3425;

    // 0x141de83ba: mov ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x141de83f0: mov ecx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x141de8419: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v3519;

    // 0x141de843b: mov ecx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x141de844d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t443;
    *(uint8_t*)0x7fff001fed3e = t444;
    *(uint8_t*)0x7fff001fed3d = t445;
    *(uint8_t*)0x7fff001fed3c = t446;
    *(uint8_t*)0x7fff001fed3b = t447;
    *(uint8_t*)0x7fff001fed3a = t448;
    *(uint8_t*)0x7fff001fed39 = t449;
    *(uint64_t*)0x7fff001fed38 = v3511;

    // 0x141de846a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t450;
    *(uint8_t*)0x7fff001fecee = t451;
    *(uint8_t*)0x7fff001feced = t452;
    *(uint8_t*)0x7fff001fecec = t453;
    *(uint8_t*)0x7fff001feceb = t454;
    *(uint8_t*)0x7fff001fecea = t455;
    *(uint8_t*)0x7fff001fece9 = t456;
    *(uint64_t*)0x7fff001fece8 = v3700;

    // 0x141de8498: mov ecx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x141de84b7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t458;
    *(uint8_t*)0x7fff001fecfe = t459;
    *(uint8_t*)0x7fff001fecfd = t460;
    *(uint8_t*)0x7fff001fecfc = t461;
    *(uint8_t*)0x7fff001fecfb = t462;
    *(uint8_t*)0x7fff001fecfa = t463;
    *(uint8_t*)0x7fff001fecf9 = t464;
    *(uint64_t*)0x7fff001fecf8 = v3792;

    // 0x141de84c6: movzx ecx, dil
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x141de84ca: and eax, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x141de84cc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v3819;

    // 0x141de8509: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x141de853b: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x141de8567: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t477;
    *(uint8_t*)0x7fff001fedd6 = t478;
    *(uint8_t*)0x7fff001fedd5 = t479;
    *(uint8_t*)0x7fff001fedd4 = t480;
    *(uint8_t*)0x7fff001fedd3 = t481;
    *(uint8_t*)0x7fff001fedd2 = t482;
    *(uint8_t*)0x7fff001fedd1 = t483;
    *(uint64_t*)0x7fff001fedd0 = v3922;

    // 0x141de8584: mov ecx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x141de8593: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t485;
    *(uint8_t*)0x7fff001fed76 = t486;
    *(uint8_t*)0x7fff001fed75 = t487;
    *(uint8_t*)0x7fff001fed74 = t488;
    *(uint8_t*)0x7fff001fed73 = t489;
    *(uint8_t*)0x7fff001fed72 = t490;
    *(uint8_t*)0x7fff001fed71 = t491;
    *(uint64_t*)0x7fff001fed70 = v3972;

    // 0x141de85b7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t492;
    *(uint8_t*)0x7fff001fece6 = t493;
    *(uint8_t*)0x7fff001fece5 = t494;
    *(uint8_t*)0x7fff001fece4 = t495;
    *(uint8_t*)0x7fff001fece3 = t496;
    *(uint8_t*)0x7fff001fece2 = t497;
    *(uint8_t*)0x7fff001fece1 = t498;
    *(uint64_t*)0x7fff001fece0 = v4105;

    // 0x141de85e4: mov ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x141de8603: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t500;
    *(uint8_t*)0x7fff001fecf6 = t501;
    *(uint8_t*)0x7fff001fecf5 = t502;
    *(uint8_t*)0x7fff001fecf4 = t503;
    *(uint8_t*)0x7fff001fecf3 = t504;
    *(uint8_t*)0x7fff001fecf2 = t505;
    *(uint8_t*)0x7fff001fecf1 = t506;
    *(uint64_t*)0x7fff001fecf0 = v4197;

    // 0x141de8617: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4221;

    // 0x141de863e: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xb3;
    *(uint8_t*)0x7fff001fedf6 = 0xec;
    *(uint8_t*)0x7fff001fedf5 = 0x2;
    *(uint8_t*)0x7fff001fedf4 = 0x3e;
    *(uint8_t*)0x7fff001fedf3 = 0xb3;
    *(uint8_t*)0x7fff001fedf2 = 0x19;
    *(uint8_t*)0x7fff001fedf1 = 0x7b;
    *(uint64_t*)0x7fff001fedf0 = v4092;

    // 0x141de8653: mov ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141de8683: mov ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x141de86ac: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t509;
    *(uint8_t*)0x7fff001feda6 = t510;
    *(uint8_t*)0x7fff001feda5 = t511;
    *(uint8_t*)0x7fff001feda4 = t512;
    *(uint8_t*)0x7fff001feda3 = t513;
    *(uint8_t*)0x7fff001feda2 = t514;
    *(uint8_t*)0x7fff001feda1 = t515;
    *(uint64_t*)0x7fff001feda0 = v4239;

    // 0x141de86ce: mov ecx, edi
    *(bytes<0>*)<sym> = t516;

    // 0x141de871e: mov ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x141de873a: cmp r10, rax
    *(bytes<0>*)<sym> = t518;

    // 0x141de874d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4588;

    // 0x141de8755: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4608;

    // 0x141de876c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4644;

    // 0x141de877a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4659;

    // 0x141de8781: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t519;
    *(uint8_t*)0x7fff001fede6 = t520;
    *(uint8_t*)0x7fff001fede5 = t521;
    *(uint8_t*)0x7fff001fede4 = t522;
    *(uint8_t*)0x7fff001fede3 = t523;
    *(uint8_t*)0x7fff001fede2 = t524;
    *(uint8_t*)0x7fff001fede1 = t525;
    *(uint64_t*)0x7fff001fede0 = v4677;

    // 0x141de8788: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4695;

    // 0x141de8792: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4710;

    // 0x141de87a3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t526;
    *(uint8_t*)0x7fff001fed36 = t527;
    *(uint8_t*)0x7fff001fed35 = t528;
    *(uint8_t*)0x7fff001fed34 = t529;
    *(uint8_t*)0x7fff001fed33 = t530;
    *(uint8_t*)0x7fff001fed32 = t531;
    *(uint8_t*)0x7fff001fed31 = t532;
    *(uint64_t*)0x7fff001fed30 = v4737;

    // 0x141de87cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t533;
    *(uint8_t*)0x7fff001fed4e = t534;
    *(uint8_t*)0x7fff001fed4d = t535;
    *(uint8_t*)0x7fff001fed4c = t536;
    *(uint8_t*)0x7fff001fed4b = t537;
    *(uint8_t*)0x7fff001fed4a = t538;
    *(uint8_t*)0x7fff001fed49 = t539;
    *(uint64_t*)0x7fff001fed48 = v4771;

    // 0x141de87d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4786;

    // 0x141de87e7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t540;
    *(uint8_t*)0x7fff001fed8e = t541;
    *(uint8_t*)0x7fff001fed8d = t542;
    *(uint8_t*)0x7fff001fed8c = t543;
    *(uint8_t*)0x7fff001fed8b = t544;
    *(uint8_t*)0x7fff001fed8a = t545;
    *(uint8_t*)0x7fff001fed89 = t546;
    *(uint64_t*)0x7fff001fed88 = v4803;

    // 0x141de87f6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v4816;

    // 0x141de8805: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t547;
    *(uint8_t*)0x7fff001fed7e = t548;
    *(uint8_t*)0x7fff001fed7d = t549;
    *(uint8_t*)0x7fff001fed7c = t550;
    *(uint8_t*)0x7fff001fed7b = t551;
    *(uint8_t*)0x7fff001fed7a = t552;
    *(uint8_t*)0x7fff001fed79 = t553;
    *(uint64_t*)0x7fff001fed78 = v4829;

    // 0x141de8814: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4842;

    // 0x141de8823: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t554;
    *(uint8_t*)0x7fff001fed9e = t555;
    *(uint8_t*)0x7fff001fed9d = t556;
    *(uint8_t*)0x7fff001fed9c = t557;
    *(uint8_t*)0x7fff001fed9b = t558;
    *(uint8_t*)0x7fff001fed9a = t559;
    *(uint8_t*)0x7fff001fed99 = t560;
    *(uint64_t*)0x7fff001fed98 = v4855;

    // 0x141de8832: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t561;
    *(uint8_t*)0x7fff001fed66 = t562;
    *(uint8_t*)0x7fff001fed65 = t563;
    *(uint8_t*)0x7fff001fed64 = t564;
    *(uint8_t*)0x7fff001fed63 = t565;
    *(uint8_t*)0x7fff001fed62 = t566;
    *(uint8_t*)0x7fff001fed61 = t567;
    *(uint64_t*)0x7fff001fed60 = v4868;

    // 0x141de8839: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t568;

    // 0x141de8841: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t569;
    *(uint8_t*)0x7fff001fed96 = t570;
    *(uint8_t*)0x7fff001fed95 = t571;
    *(uint8_t*)0x7fff001fed94 = t572;
    *(uint8_t*)0x7fff001fed93 = t376;
    *(uint8_t*)0x7fff001fed92 = t377;
    *(uint8_t*)0x7fff001fed91 = t378;
    *(uint64_t*)0x7fff001fed90 = v4882;

    // 0x141de8850: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t573;
    *(uint8_t*)0x7fff001fed2e = t574;
    *(uint8_t*)0x7fff001fed2d = t575;
    *(uint8_t*)0x7fff001fed2c = t576;
    *(uint8_t*)0x7fff001fed2b = t577;
    *(uint8_t*)0x7fff001fed2a = t578;
    *(uint8_t*)0x7fff001fed29 = t579;
    *(uint64_t*)0x7fff001fed28 = v4895;

    // 0x141de885f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xed;
    *(uint8_t*)0x7fff001fed6e = 0x64;
    *(uint8_t*)0x7fff001fed6d = 0x94;
    *(uint8_t*)0x7fff001fed6c = 0xc3;
    *(uint8_t*)0x7fff001fed6b = 0x93;
    *(uint8_t*)0x7fff001fed6a = 0xd8;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v4908;

    // 0x141de8878: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4925;

    // 0x141de888a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdb15a33ecfb0e513;

    // 0x141de88ad: cmp rcx, 0x35
    *(bytes<0>*)<sym> = t580;

    // 0x141de88b1: adc eax, 0
    *(bytes<0>*)<sym> = t581;

    // 0x141de88d7: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5024;

    // 0x141de8995: mov ecx, edi
    *(bytes<0>*)<sym> = t582;

    // 0x141de89ab: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t583;
    *(uint8_t*)0x7fff001fedfe = t584;
    *(uint8_t*)0x7fff001fedfd = t585;
    *(uint8_t*)0x7fff001fedfc = t586;
    *(uint8_t*)0x7fff001fedfb = t587;
    *(uint8_t*)0x7fff001fedfa = t588;
    *(uint8_t*)0x7fff001fedf9 = t589;
    *(uint64_t*)0x7fff001fedf8 = v5257;

    // 0x141de89f9: mov ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x141de8a08: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5238;

    // 0x141de8a10: and eax, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141de8a13: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v5364;

    // 0x141de8a79: mov ecx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x141de8ae4: mov ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141de8b47: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v5728;

    // 0x141de8b97: movzx r9d, dil
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x141de8bbf: and edi, r15d
    *(bytes<0>*)<sym> = t610;

    // 0x141de8cde: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t611;
    *(uint8_t*)0x7fff001fee46 = t612;
    *(uint8_t*)0x7fff001fee45 = t613;
    *(uint8_t*)0x7fff001fee44 = t614;
    *(uint8_t*)0x7fff001fee43 = t615;
    *(uint8_t*)0x7fff001fee42 = t616;
    *(uint8_t*)0x7fff001fee41 = t617;
    *(uint64_t*)0x7fff001fee40 = v6217;

    // 0x141de8ce2: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t618;
    *(uint8_t*)0x7fff001fee4e = t619;
    *(uint8_t*)0x7fff001fee4d = t620;
    *(uint8_t*)0x7fff001fee4c = t621;
    *(uint8_t*)0x7fff001fee4b = t622;
    *(uint8_t*)0x7fff001fee4a = t623;
    *(uint8_t*)0x7fff001fee49 = t624;
    *(uint64_t*)0x7fff001fee48 = v5953;

    // 0x141de8ce6: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t625;
    *(uint8_t*)0x7fff001fee76 = t626;
    *(uint8_t*)0x7fff001fee75 = t627;
    *(uint8_t*)0x7fff001fee74 = t628;
    *(uint8_t*)0x7fff001fee73 = t629;
    *(uint8_t*)0x7fff001fee72 = t630;
    *(uint8_t*)0x7fff001fee71 = t631;
    *(uint64_t*)0x7fff001fee70 = v6061;

    // 0x141de8cf1: mov qword ptr [r13 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t632;
    *(uint8_t*)0x7fff001fee8e = t633;
    *(uint8_t*)0x7fff001fee8d = t634;
    *(uint8_t*)0x7fff001fee8c = t635;
    *(uint8_t*)0x7fff001fee8b = t636;
    *(uint8_t*)0x7fff001fee8a = t637;
    *(uint8_t*)0x7fff001fee89 = t638;
    *(uint64_t*)0x7fff001fee88 = v6252;

    // 0x141de8cf5: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v6108;

    // 0x141de8cfc: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6177;

    // 0x141de8d0b: movzx ecx, cl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x141de8d18: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t648;
    *(uint8_t*)0x7fff001fef46 = t649;
    *(uint8_t*)0x7fff001fef45 = t650;
    *(uint8_t*)0x7fff001fef44 = t651;
    *(uint8_t*)0x7fff001fef43 = t652;
    *(uint8_t*)0x7fff001fef42 = t653;
    *(uint8_t*)0x7fff001fef41 = t654;
    *(uint64_t*)0x7fff001fef40 = v6318;

    // 0x141de8d43: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t655;
    *(uint8_t*)0x7fff001fef9e = t656;
    *(uint8_t*)0x7fff001fef9d = t657;
    *(uint8_t*)0x7fff001fef9c = t658;
    *(uint8_t*)0x7fff001fef9b = t659;
    *(uint8_t*)0x7fff001fef9a = t660;
    *(uint8_t*)0x7fff001fef99 = t661;
    *(uint64_t*)0x7fff001fef98 = v6353;

    // 0x141de8da0: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v6464;

    // 0x141de8de9: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v6541;

    // 0x14038f6c8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x14038f6cd;

    // 0x14038f6d5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x14038f6d9;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t676;
    *(uint8_t*)0x7fff001feff6 = t677;
    *(uint8_t*)0x7fff001feff5 = t678;
    *(uint8_t*)0x7fff001feff4 = t679;
    *(uint8_t*)0x7fff001feff3 = t680;
    *(uint8_t*)0x7fff001feff2 = t681;
    *(uint8_t*)0x7fff001feff1 = t682;
    *(uint64_t*)0x7fff001feff0 = v6804;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t683;
    *(uint8_t*)0x7fff001fefee = t684;
    *(uint8_t*)0x7fff001fefed = t685;
    *(uint8_t*)0x7fff001fefec = t686;
    *(uint8_t*)0x7fff001fefeb = t687;
    *(uint8_t*)0x7fff001fefea = t688;
    *(uint8_t*)0x7fff001fefe9 = t689;
    *(uint64_t*)0x7fff001fefe8 = v6780;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t690;
    *(uint8_t*)0x7fff001fefe6 = t691;
    *(uint8_t*)0x7fff001fefe5 = t692;
    *(uint8_t*)0x7fff001fefe4 = t693;
    *(uint8_t*)0x7fff001fefe3 = t694;
    *(uint8_t*)0x7fff001fefe2 = t695;
    *(uint8_t*)0x7fff001fefe1 = t696;
    *(uint64_t*)0x7fff001fefe0 = v6802;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t697;
    *(uint8_t*)0x7fff001fefde = t698;
    *(uint8_t*)0x7fff001fefdd = t699;
    *(uint8_t*)0x7fff001fefdc = t700;
    *(uint8_t*)0x7fff001fefdb = t701;
    *(uint8_t*)0x7fff001fefda = t702;
    *(uint8_t*)0x7fff001fefd9 = t703;
    *(uint64_t*)0x7fff001fefd8 = v6778;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t704;
    *(uint8_t*)0x7fff001fefd6 = t705;
    *(uint8_t*)0x7fff001fefd5 = t706;
    *(uint8_t*)0x7fff001fefd4 = t707;
    *(uint8_t*)0x7fff001fefd3 = t708;
    *(uint8_t*)0x7fff001fefd2 = t709;
    *(uint8_t*)0x7fff001fefd1 = t710;
    *(uint64_t*)0x7fff001fefd0 = v6788;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t711;
    *(uint8_t*)0x7fff001fefce = t712;
    *(uint8_t*)0x7fff001fefcd = t713;
    *(uint8_t*)0x7fff001fefcc = t714;
    *(uint8_t*)0x7fff001fefcb = t715;
    *(uint8_t*)0x7fff001fefca = t716;
    *(uint8_t*)0x7fff001fefc9 = t717;
    *(uint64_t*)0x7fff001fefc8 = v6820;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t718;
    *(uint8_t*)0x7fff001fefc6 = t719;
    *(uint8_t*)0x7fff001fefc5 = t720;
    *(uint8_t*)0x7fff001fefc4 = t721;
    *(uint8_t*)0x7fff001fefc3 = t722;
    *(uint8_t*)0x7fff001fefc2 = t723;
    *(uint8_t*)0x7fff001fefc1 = t724;
    *(uint64_t*)0x7fff001fefc0 = v6818;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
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

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t725;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t726;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t727;
    *(uint8_t*)0x7fff001fee96 = t728;
    *(uint8_t*)0x7fff001fee95 = t729;
    *(uint8_t*)0x7fff001fee94 = t730;
    *(uint8_t*)0x7fff001fee93 = t731;
    *(uint8_t*)0x7fff001fee92 = t732;
    *(uint8_t*)0x7fff001fee91 = t733;
    *(uint64_t*)0x7fff001fee90 = v7037;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v7139;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t734;
    *(uint8_t*)0x7fff001fee7e = t735;
    *(uint8_t*)0x7fff001fee7d = t736;
    *(uint8_t*)0x7fff001fee7c = t737;
    *(uint8_t*)0x7fff001fee7b = t738;
    *(uint8_t*)0x7fff001fee7a = t739;
    *(uint8_t*)0x7fff001fee79 = t740;
    *(uint64_t*)0x7fff001fee78 = v7098;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7141;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7114;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7135;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t741;
    *(uint8_t*)0x7fff001fee26 = t742;
    *(uint8_t*)0x7fff001fee25 = t743;
    *(uint8_t*)0x7fff001fee24 = t744;
    *(uint8_t*)0x7fff001fee23 = t745;
    *(uint8_t*)0x7fff001fee22 = t746;
    *(uint8_t*)0x7fff001fee21 = t747;
    *(uint64_t*)0x7fff001fee20 = v7035;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
