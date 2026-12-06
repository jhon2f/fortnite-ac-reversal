# Devirtualized pseudocode — chain driver_140448b3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140448b3a` |
| seed | `0x4eea3f927342359d` |
| insns_emulated | `3531` |
| expected_insns | `834` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeda36a2bd000478b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 818 |
| raw mem_writes | 6364 |
| stmts after lifting | 2058 |
| constant-only writes before fold | 1067 |
| constant-only writes after fold  | 1067 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 505 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xeda36a2bd0003333
   rcx = 0xd0d375844bc1a70d
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xeda36a2bd000478d
```

## CSE common sub-expressions

```
    t1 = (v3161 ^ v3157)
    t2 = (v3163 * v3157)
    t3 = (v3174 >> 0x3c)
    t4 = (v3183 >> 0x20)
    t5 = (v3185 >> (zext<64>(extract<7:0>(v3176)) & 0x3f))
    t6 = (v3201 ^ v3199)
    t7 = (v3205 * v3199)
    t8 = (v3216 >> 0x3c)
    t9 = (v3225 >> 0x20)
   t10 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t11 = (v3192 ^ v3170)
   t12 = (v3241 * v3157)
   t13 = (v3234 ^ v3212)
   t14 = (v3252 * v3199)
   t15 = (v3259 ^ v3248)
   t16 = (v3270 ^ v3263)
   t17 = (v3307 ^ v3294)
   t18 = (v3309 * v3294)
   t19 = (v3320 >> 0x3c)
   t20 = (v3329 >> 0x20)
   t21 = (v3331 >> (zext<64>(extract<7:0>(v3322)) & 0x3f))
   t22 = (v3338 ^ v3316)
   t23 = (v3345 * v3294)
   t24 = (v3352 ^ v3248)
   t25 = (v3374 ^ v3367)
   t26 = (v3400 ^ v3398)
   t27 = (v3402 * v3398)
   t28 = (v3413 >> 0x3c)
   t29 = (v3422 >> 0x20)
   t30 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t31 = (v3431 ^ v3409)
   t32 = (v3438 * v3398)
   t33 = (v3445 ^ v3248)
   t34 = concat(0x0, ((v3471 == 1) ? 0x1 : 0x0))
   t35 = (v3494 ^ v3492)
   t36 = (v3498 * v3492)
   t37 = (v3509 >> 0x3c)
   t38 = (v3518 >> 0x20)
   t39 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t40 = (v3527 ^ v3505)
   t41 = (v3534 * v3492)
   t42 = (v3549 ^ v3547)
   t43 = (v3551 * v3547)
   t44 = (v3562 >> 0x3c)
   t45 = (v3571 >> 0x20)
   t46 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t47 = (v3580 ^ v3558)
   t48 = (v3587 * v3547)
   t49 = (v3594 ^ v3545)
   t50 = (v3609 ^ v3607)
   t51 = (v3622 * v3607)
   t52 = (v3633 >> 0x3c)
   t53 = (v3642 >> 0x20)
   t54 = (v3644 >> (zext<64>(extract<7:0>(v3635)) & 0x3f))
   t55 = (v3658 ^ v3598)
   t56 = (v3651 ^ v3629)
   t57 = (v3667 * v3607)
   t58 = (v3674 ^ v3605)
   t59 = (v3696 ^ v3678)
   t60 = (v3714 | v3698)
   t61 = concat(0x59a44aebac49d1, ((v3721 == 1) ? 0x1 : 0x0))
   t62 = (v3727 ^ v3725)
   t63 = (v3729 * v3725)
   t64 = (v3740 >> 0x3c)
   t65 = (v3749 >> 0x20)
   t66 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t67 = (v3758 ^ v3736)
   t68 = (v3765 * v3725)
   t69 = (v3772 ^ v3605)
   t70 = (v3794 ^ v3787)
   t71 = concat(0x0, ((v3808 == 1) ? 0x1 : 0x0))
   t72 = (v3838 ^ v3836)
   t73 = (v3840 * v3836)
   t74 = (v3851 >> 0x3c)
   t75 = (v3860 >> 0x20)
   t76 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t77 = (v3878 ^ v3876)
   t78 = (v3880 * v3876)
   t79 = (v3891 >> 0x3c)
   t80 = (v3900 >> 0x20)
   t81 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t82 = (v3869 ^ v3847)
   t83 = (v3916 * v3836)
   t84 = (v3909 ^ v3887)
   t85 = (v3927 * v3876)
   t86 = (v3934 ^ v3923)
   t87 = (v3945 ^ v3938)
   t88 = (v3956 ^ v3954)
   t89 = (v3969 * v3954)
   t90 = (v3980 >> 0x3c)
   t91 = (v3989 >> 0x20)
   t92 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t93 = (v3998 ^ v3976)
   t94 = (v4005 * v3954)
   t95 = (v4012 ^ v3923)
   t96 = (v4023 ^ v4016)
   t97 = (v4025 | v3947)
   t98 = concat(extract<63:8>(v4041), ((v4046 == 1) ? 0x1 : 0x0))
   t99 = (v3823 ^ v4050)
  t100 = (v4052 * v4050)
  t101 = (v4063 >> 0x3c)
  t102 = (v4072 >> 0x20)
  t103 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
  t104 = (v4081 ^ v4059)
  t105 = (v4088 * v4050)
  t106 = concat(extract<63:8>(v4041), 0x0)
  t107 = (v4095 ^ v3923)
  t108 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
  t109 = (v3803 | v3660)
  t110 = concat(extract<63:8>(v3660), 0x1)
  t111 = (v4136 | v3698)
  t112 = concat(0x0, ((v4207 == 0) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v4207 == 0) ? 0x1 : 0x0) | 0x1))
  t114 = concat(0x0, ((((v4207 == 0) ? 0x1 : 0x0) | 0x1) & 0x9))
  t115 = zext<?>(v4226)
  t116 = (v4247 * v4229)
  t117 = (v4253 + v4249)
  t118 = concat(0x5552e543504846, ((v3471 == 0) ? 0x1 : 0x0))
  t119 = concat(0x5552e543504846, (((v3471 == 0) ? 0x1 : 0x0) | ((v3277 == 0) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v3660), ((v3381 == 0) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v3660), (((v3381 == 0) ? 0x1 : 0x0) | 0x1))
  t122 = concat(extract<63:8>(v3660), ((((v3381 == 0) ? 0x1 : 0x0) | 0x1) | (((v3471 == 0) ? 0x1 : 0x0) | ((v3277 == 0) ? 0x1 : 0x0))))
  t123 = concat(extract<63:8>(v3660), (((((v3381 == 0) ? 0x1 : 0x0) | 0x1) | (((v3471 == 0) ? 0x1 : 0x0) | ((v3277 == 0) ? 0x1 : 0x0))) & 0x9))
  t124 = (v4263 * v2055)
  t125 = zext<?>(v4378)
  t126 = (v4406 * v4399)
  t127 = (v4399 * v4412)
  t128 = extract<127:64>((zext<?>(v4399) * 0xf6b3e707e8ae48e0))
  t129 = (v4415 + v4408)
  t130 = (v4414 + v4427)
  t131 = ((v4450 + v4419) + zext<?>(v4431))
  t132 = (v4919 | v3272)
  t133 = concat(extract<63:8>(v4921), ((v4926 == 1) ? 0x1 : 0x0))
  t134 = (v4950 ^ v4948)
  t135 = (v4952 * v4948)
  t136 = (v4963 >> 0x3c)
  t137 = (v4972 >> 0x20)
  t138 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
  t139 = (v4981 ^ v4959)
  t140 = (v4988 * v4948)
  t141 = (v4995 ^ v3248)
  t142 = (v5035 + v5027)
  t143 = (v5056 ^ v5054)
  t144 = (v5058 * v5054)
  t145 = (v5069 >> 0x3c)
  t146 = (v5078 >> 0x20)
  t147 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
  t148 = (v5087 ^ v5065)
  t149 = (v5117 * v5054)
  t150 = (v5124 ^ v3605)
  t151 = (v5195 ^ v5193)
  t152 = (v5197 * v5193)
  t153 = (v5208 >> 0x3c)
  t154 = (v5217 >> 0x20)
  t155 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t156 = (v5233 + v5185)
  t157 = (v5226 ^ v5204)
  t158 = (v5243 * v5193)
  t159 = (v5250 ^ v3923)
  t160 = (v5347 + v5339)
  t161 = zext<?>(v5425)
  t162 = zext<?>(v5428)
  t163 = (v5429 + v5429)
  t164 = (v5444 + v5421)
  t165 = (v5446 - v5436)
  t166 = (v5466 & v5464)
  t167 = (v5454 & v5464)
  t168 = (v5482 >> 0x21)
  t169 = (v5502 >> 0x20)
  t170 = zext<?>(v5511)
  t171 = zext<?>(v5527)
  t172 = zext<?>(v5530)
  t173 = (v5456 & v5464)
  t174 = zext<?>(v5554)
  t175 = zext<?>(v5563)
  t176 = (v5564 << 0x21)
  t177 = (v5572 | v5539)
  t178 = (v5597 * v5595)
  t179 = (v5599 - v5579)
  t180 = (v5634 - v5617)
  t181 = (v5595 - v5617)
  t182 = (v5786 - v5953)
  t183 = (v6029 * v4229)
  t184 = (v6035 + v6031)
  t185 = (v6037 * v4530)
  t186 = (v6065 * v6058)
  t187 = (v6071 + v6067)
  t188 = (v6073 * v6081)
  t189 = (v5788 - v6096)
  t190 = (v6104 + v6112)
  t191 = (v6126 * v6058)
  t192 = (v6132 + v6128)
  t193 = (v6134 * v3203)
  t194 = zext<?>(v6188)
  t195 = zext<?>(v6191)
  t196 = zext<?>(v6199)
  t197 = (v5421 + v6208)
  t198 = (v6210 - v6200)
  t199 = (v6212 & v6222)
  t200 = (v6214 & v6222)
  t201 = (v6256 - v6096)
  t202 = (v6258 + v6112)
  t203 = (v5421 >> 0x22)
  t204 = zext<?>(v6298)
  t205 = concat(0x0, (((~(v6315) & ~(v6319)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6323)
  t207 = zext<?>(v6465)
  t208 = zext<?>(v6474)
  t209 = zext<?>(v6483)
  t210 = (v6484 << 0x22)
  t211 = (v6492 | v6231)
  t212 = (v6524 * v6499)
  t213 = (v6516 + v6499)
  t214 = (v6526 + v6516)
  t215 = (v6506 + v6258)
  t216 = (v6633 + v4999)
  t217 = (v6657 + v6649)
  t218 = (v6769 + v5254)
  t219 = (v7114 * v7112)
  t220 = (v7120 >> 0x20)
  t221 = (v7129 >> 0x3c)
  t222 = (v7122 >> (zext<64>(extract<7:0>(v7131)) & 0x3f))
  t223 = (v7138 ^ v7116)
  t224 = (v7145 * v7112)
  t225 = (v7152 ^ v7108)
  t226 = (v7176 * v7156)
  t227 = (v7182 ^ v7108)
  t228 = (v7184 ^ v7178)
  t229 = (v7156 * v7110)
  t230 = (v7202 - v7198)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v3272)
  t316 = extract<55:48>(v3272)
  t317 = extract<47:40>(v3272)
  t318 = extract<39:32>(v3272)
  t319 = extract<31:24>(v3272)
  t320 = extract<23:16>(v3272)
  t321 = extract<15:8>(v3272)
  t322 = extract<63:56>(v3203)
  t323 = extract<55:48>(v3203)
  t324 = extract<47:40>(v3203)
  t325 = extract<39:32>(v3203)
  t326 = extract<31:24>(v3203)
  t327 = extract<23:16>(v3203)
  t328 = extract<15:8>(v3203)
  t329 = extract<63:56>(v3248)
  t330 = extract<55:48>(v3248)
  t331 = extract<47:40>(v3248)
  t332 = extract<39:32>(v3248)
  t333 = extract<31:24>(v3248)
  t334 = extract<23:16>(v3248)
  t335 = extract<15:8>(v3248)
  t336 = extract<63:56>(v3376)
  t337 = extract<55:48>(v3376)
  t338 = extract<47:40>(v3376)
  t339 = extract<39:32>(v3376)
  t340 = extract<31:24>(v3376)
  t341 = extract<23:16>(v3376)
  t342 = extract<15:8>(v3376)
  t343 = (v3449 - v3456)
  t344 = extract<63:56>(v3496)
  t345 = extract<55:48>(v3496)
  t346 = extract<47:40>(v3496)
  t347 = extract<39:32>(v3496)
  t348 = extract<31:24>(v3496)
  t349 = extract<23:16>(v3496)
  t350 = extract<15:8>(v3496)
  t351 = extract<63:56>(v3605)
  t352 = extract<55:48>(v3605)
  t353 = extract<47:40>(v3605)
  t354 = extract<39:32>(v3605)
  t355 = extract<31:24>(v3605)
  t356 = extract<23:16>(v3605)
  t357 = extract<15:8>(v3605)
  t358 = extract<63:56>(v3823)
  t359 = extract<55:48>(v3823)
  t360 = extract<47:40>(v3823)
  t361 = extract<39:32>(v3823)
  t362 = extract<31:24>(v3823)
  t363 = extract<23:16>(v3823)
  t364 = extract<15:8>(v3823)
  t365 = (v4106 - v4113)
  t366 = ((((v4207 == 0) ? 0x1 : 0x0) | 0x1) & 0x9)
  t367 = zext<?>(v4225)
  t368 = extract<63:56>(v4229)
  t369 = extract<55:48>(v4229)
  t370 = extract<47:40>(v4229)
  t371 = extract<39:32>(v4229)
  t372 = extract<31:24>(v4226)
  t373 = extract<23:16>(v4226)
  t374 = extract<15:8>(v4226)
  t375 = extract<63:56>(v4353)
  t376 = extract<55:48>(v4353)
  t377 = extract<47:40>(v4353)
  t378 = extract<39:32>(v4353)
  t379 = extract<31:24>(v4353)
  t380 = extract<23:16>(v4353)
  t381 = extract<15:8>(v4353)
  t382 = (((((v3381 == 0) ? 0x1 : 0x0) | 0x1) | (((v3471 == 0) ? 0x1 : 0x0) | ((v3277 == 0) ? 0x1 : 0x0))) & 0x9)
  t383 = zext<?>(v4377)
  t384 = extract<63:56>(v4379)
  t385 = extract<55:48>(v4379)
  t386 = extract<47:40>(v4379)
  t387 = extract<39:32>(v4379)
  t388 = extract<31:24>(v4378)
  t389 = extract<23:16>(v4378)
  t390 = extract<15:8>(v4378)
  t391 = extract<63:56>(v4429)
  t392 = extract<55:48>(v4429)
  t393 = extract<47:40>(v4429)
  t394 = extract<39:32>(v4429)
  t395 = extract<31:24>(v4429)
  t396 = extract<23:16>(v4429)
  t397 = extract<15:8>(v4429)
  t398 = extract<63:56>(v4452)
  t399 = extract<55:48>(v4452)
  t400 = extract<47:40>(v4452)
  t401 = extract<39:32>(v4452)
  t402 = extract<31:24>(v4452)
  t403 = extract<23:16>(v4452)
  t404 = extract<15:8>(v4452)
  t405 = extract<63:56>(v4999)
  t406 = extract<55:48>(v4999)
  t407 = extract<47:40>(v4999)
  t408 = extract<39:32>(v4999)
  t409 = extract<31:24>(v4999)
  t410 = extract<23:16>(v4999)
  t411 = extract<15:8>(v4999)
  t412 = extract<63:56>(v5128)
  t413 = extract<55:48>(v5128)
  t414 = extract<47:40>(v5128)
  t415 = extract<39:32>(v5128)
  t416 = extract<31:24>(v5128)
  t417 = extract<23:16>(v5128)
  t418 = extract<15:8>(v5128)
  t419 = extract<63:56>(v5254)
  t420 = extract<55:48>(v5254)
  t421 = extract<47:40>(v5254)
  t422 = extract<39:32>(v5254)
  t423 = extract<31:24>(v5254)
  t424 = extract<23:16>(v5254)
  t425 = extract<15:8>(v5254)
  t426 = extract<31:0>(v5421)
  t427 = (v5425 & 0x1ac91ce5)
  t428 = extract<63:56>(v5484)
  t429 = extract<55:48>(v5484)
  t430 = extract<47:40>(v5484)
  t431 = extract<39:32>(v5484)
  t432 = extract<31:24>(v5484)
  t433 = extract<23:16>(v5484)
  t434 = extract<15:8>(v5484)
  t435 = (extract<31:0>(v5504) & 0x3b7dba57)
  t436 = (v5475 - v5468)
  t437 = extract<31:0>(v5484)
  t438 = (v5527 + zext<?>(v5521))
  t439 = (v5475 - v5539)
  t440 = (v5530 - (v5511 + zext<?>(v5548)))
  t441 = (v5554 + 0x1dbedd2b)
  t442 = extract<63:56>(v5676)
  t443 = extract<55:48>(v5676)
  t444 = extract<47:40>(v5676)
  t445 = extract<39:32>(v5676)
  t446 = extract<31:24>(v5676)
  t447 = extract<23:16>(v5676)
  t448 = extract<15:8>(v5676)
  t449 = (v6188 & 0x1acc3166)
  t450 = (v6191 + v6191)
  t451 = extract<63:56>(v6258)
  t452 = extract<55:48>(v6258)
  t453 = extract<47:40>(v6258)
  t454 = extract<39:32>(v6258)
  t455 = extract<31:24>(v6258)
  t456 = extract<23:16>(v6258)
  t457 = extract<15:8>(v6258)
  t458 = (extract<31:0>(v6296) & 0x2399cdb8)
  t459 = (v6231 - v6224)
  t460 = (extract<31:0>(v6321) | v6298)
  t461 = (v6224 - v6331)
  t462 = extract<63:56>(v6356)
  t463 = extract<55:48>(v6356)
  t464 = extract<47:40>(v6356)
  t465 = extract<39:32>(v6356)
  t466 = extract<31:24>(v6356)
  t467 = extract<23:16>(v6356)
  t468 = extract<15:8>(v6356)
  t469 = extract<63:56>(v6045)
  t470 = extract<55:48>(v6045)
  t471 = extract<47:40>(v6045)
  t472 = extract<39:32>(v6045)
  t473 = extract<31:24>(v6045)
  t474 = extract<23:16>(v6045)
  t475 = extract<15:8>(v6045)
  t476 = extract<63:56>(v6083)
  t477 = extract<55:48>(v6083)
  t478 = extract<47:40>(v6083)
  t479 = extract<39:32>(v6083)
  t480 = extract<31:24>(v6083)
  t481 = extract<23:16>(v6083)
  t482 = extract<15:8>(v6083)
  t483 = extract<63:56>(v6404)
  t484 = extract<55:48>(v6404)
  t485 = extract<47:40>(v6404)
  t486 = extract<39:32>(v6404)
  t487 = extract<31:24>(v6404)
  t488 = extract<23:16>(v6404)
  t489 = extract<15:8>(v6404)
  t490 = extract<63:56>(v6142)
  t491 = extract<55:48>(v6142)
  t492 = extract<47:40>(v6142)
  t493 = extract<39:32>(v6142)
  t494 = extract<31:24>(v6142)
  t495 = extract<23:16>(v6142)
  t496 = extract<15:8>(v6142)
  t497 = (extract<31:0>(v6289) + zext<?>(v6335))
  t498 = (v6465 - v6323)
  t499 = (v6474 + 0x31cce6dc)
  t500 = extract<63:56>(v6984)
  t501 = extract<55:48>(v6984)
  t502 = extract<47:40>(v6984)
  t503 = extract<39:32>(v6984)
  t504 = extract<31:24>(v6984)
  t505 = extract<23:16>(v6984)
  t506 = extract<15:8>(v6984)
  t507 = extract<63:56>(v6992)
  t508 = extract<55:48>(v6992)
  t509 = extract<47:40>(v6992)
  t510 = extract<39:32>(v6992)
  t511 = extract<31:24>(v6992)
  t512 = extract<23:16>(v6992)
  t513 = extract<15:8>(v6992)
  t514 = extract<63:56>(v7024)
  t515 = extract<55:48>(v7024)
  t516 = extract<47:40>(v7024)
  t517 = extract<39:32>(v7024)
  t518 = extract<31:24>(v7024)
  t519 = extract<23:16>(v7024)
  t520 = extract<15:8>(v7024)
  t521 = extract<7:0>(v7204)
  t522 = (0x2 * extract<7:0>(v7204))
  t523 = (0x3 * extract<7:0>(v7204))
  t524 = (0x4 * extract<7:0>(v7204))
  t525 = (0x5 * extract<7:0>(v7204))
  t526 = (0x6 * extract<7:0>(v7204))
  t527 = (0x7 * extract<7:0>(v7204))
  t528 = (0x8 * extract<7:0>(v7204))
  t529 = (0x9 * extract<7:0>(v7204))
  t530 = (0xa * extract<7:0>(v7204))
  t531 = (0xb * extract<7:0>(v7204))
  t532 = (0xc * extract<7:0>(v7204))
  t533 = (0xd * extract<7:0>(v7204))
  t534 = (0xe * extract<7:0>(v7204))
  t535 = (0xf * extract<7:0>(v7204))
  t536 = (0x10 * extract<7:0>(v7204))
  t537 = (0x11 * extract<7:0>(v7204))
  t538 = (0x12 * extract<7:0>(v7204))
  t539 = (0x13 * extract<7:0>(v7204))
  t540 = (0x14 * extract<7:0>(v7204))
  t541 = (0x15 * extract<7:0>(v7204))
  t542 = (0x16 * extract<7:0>(v7204))
  t543 = (0x17 * extract<7:0>(v7204))
  t544 = (0x18 * extract<7:0>(v7204))
  t545 = (0x19 * extract<7:0>(v7204))
  t546 = (0x1a * extract<7:0>(v7204))
  t547 = (0x1b * extract<7:0>(v7204))
  t548 = (0x1c * extract<7:0>(v7204))
  t549 = (0x1d * extract<7:0>(v7204))
  t550 = (0x1e * extract<7:0>(v7204))
  t551 = (0x1f * extract<7:0>(v7204))
  t552 = (0x20 * extract<7:0>(v7204))
  t553 = (0x21 * extract<7:0>(v7204))
  t554 = (0x22 * extract<7:0>(v7204))
  t555 = (0x23 * extract<7:0>(v7204))
  t556 = (0x24 * extract<7:0>(v7204))
  t557 = (0x25 * extract<7:0>(v7204))
  t558 = (0x26 * extract<7:0>(v7204))
  t559 = (0x27 * extract<7:0>(v7204))
  t560 = (0x28 * extract<7:0>(v7204))
  t561 = (0x29 * extract<7:0>(v7204))
  t562 = (0x2a * extract<7:0>(v7204))
  t563 = (0x2b * extract<7:0>(v7204))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140171eb2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c15f26: mov rbp, rsp
    rbp = v2770;

    // 0x141c15f30: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141c15f38: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141c15f75: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141c15fa5: mov rcx, rax
    rcx = v2893;

    // 0x141c15fd0: mov r10, rsi
    r10 = v2938;

    // 0x141c15fe3: sub rdx, rcx
    rdx = v2951;

    // 0x141c15ff7: mov rbx, r10
    rbx = v2940;

    // 0x141c1600e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141c16016: sub rax, rcx
    rax = v2893;

    // 0x141c16019: sub rax, rsi
    rax = v3004;

    // 0x141c16023: add r11, rcx
    r11 = v3024;

    // 0x141c16026: add r11, rsi
    r11 = v3032;

    // 0x141c16029: add r11, rax
    r11 = v3040;

    // 0x141c16061: mov r11, rbx
    r11 = v2981;

    // 0x141c16078: add rcx, rdx
    rcx = v3130;

    // 0x141c1608c: mov r8, r10
    r8 = v3002;

    // 0x141c1608f: mov rdx, r10
    rdx = v3002;

    // 0x141c16092: xor rdx, rax
    rdx = t1;

    // 0x141c16095: imul rdx, rax
    rdx = t2;

    // 0x141c16099: mov rcx, rdx
    rcx = v3170;

    // 0x141c1609c: shr rcx, 0x3c
    rcx = t3;

    // 0x141c160a0: mov r10, rdx
    r10 = v3170;

    // 0x141c160a3: shr r10, 0x20
    r10 = t4;

    // 0x141c160a7: shr r10, cl
    r10 = t5;

    // 0x141c160b4: mov rdi, r8
    rdi = v3159;

    // 0x141c160b7: mov r9, r8
    r9 = v3159;

    // 0x141c160ba: xor rdi, rsi
    rdi = t6;

    // 0x141c160bd: imul rdi, rsi
    rdi = t7;

    // 0x141c160c1: mov rcx, rdi
    rcx = v3212;

    // 0x141c160c4: shr rcx, 0x3c
    rcx = t8;

    // 0x141c160c8: mov r8, rdi
    r8 = v3212;

    // 0x141c160cb: shr r8, 0x20
    r8 = t9;

    // 0x141c160cf: shr r8, cl
    r8 = t10;

    // 0x141c160d2: xor r10, rdx
    r10 = t11;

    // 0x141c160d5: imul r10, rax
    r10 = t12;

    // 0x141c160d9: xor r8, rdi
    r8 = t13;

    // 0x141c160dc: imul r8, rsi
    r8 = t14;

    // 0x141c160e0: xor r8, r10
    r8 = t15;

    // 0x141c160ed: xor rax, r8
    rax = t16;

    // 0x141c16106: mov rdx, r9
    rdx = v3203;

    // 0x141c16109: xor rdx, rax
    rdx = t17;

    // 0x141c1610c: imul rdx, rax
    rdx = t18;

    // 0x141c16110: mov rcx, rdx
    rcx = v3316;

    // 0x141c16113: shr rcx, 0x3c
    rcx = t19;

    // 0x141c16117: mov rsi, rdx
    rsi = v3316;

    // 0x141c1611a: shr rsi, 0x20
    rsi = t20;

    // 0x141c1611e: shr rsi, cl
    rsi = t21;

    // 0x141c16121: xor rsi, rdx
    rsi = t22;

    // 0x141c16124: imul rsi, rax
    rsi = t23;

    // 0x141c1612c: xor rsi, r10
    rsi = t24;

    // 0x141c16139: xor rax, rsi
    rax = t25;

    // 0x141c1614e: mov rdx, r9
    rdx = v3203;

    // 0x141c16151: xor rdx, rax
    rdx = t26;

    // 0x141c16154: imul rdx, rax
    rdx = t27;

    // 0x141c16158: mov rcx, rdx
    rcx = v3409;

    // 0x141c1615b: shr rcx, 0x3c
    rcx = t28;

    // 0x141c1615f: mov rsi, rdx
    rsi = v3409;

    // 0x141c16162: shr rsi, 0x20
    rsi = t29;

    // 0x141c16166: shr rsi, cl
    rsi = t30;

    // 0x141c16169: xor rsi, rdx
    rsi = t31;

    // 0x141c1616c: imul rsi, rax
    rsi = t32;

    // 0x141c16170: xor rsi, r10
    rsi = t33;

    // 0x141c16182: sete cl
    rcx = t34;

    // 0x141c16190: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c161a2: mov rdx, rcx
    rdx = v3490;

    // 0x141c161a5: mov r8, rcx
    r8 = v3490;

    // 0x141c161a8: xor rdx, rax
    rdx = t35;

    // 0x141c161ab: imul rdx, rax
    rdx = t36;

    // 0x141c161af: mov rcx, rdx
    rcx = v3505;

    // 0x141c161b2: shr rcx, 0x3c
    rcx = t37;

    // 0x141c161b6: mov rsi, rdx
    rsi = v3505;

    // 0x141c161b9: shr rsi, 0x20
    rsi = t38;

    // 0x141c161bd: shr rsi, cl
    rsi = t39;

    // 0x141c161c0: xor rsi, rdx
    rsi = t40;

    // 0x141c161c3: imul rsi, rax
    rsi = t41;

    // 0x141c161c7: mov rdi, rsi
    rdi = v3541;

    // 0x141c161d4: mov rsi, r8
    rsi = v3496;

    // 0x141c161d7: xor rsi, rdx
    rsi = t42;

    // 0x141c161da: imul rsi, rdx
    rsi = t43;

    // 0x141c161de: mov rcx, rsi
    rcx = v3558;

    // 0x141c161e1: shr rcx, 0x3c
    rcx = t44;

    // 0x141c161e5: mov rax, rsi
    rax = v3558;

    // 0x141c161e8: shr rax, 0x20
    rax = t45;

    // 0x141c161ec: shr rax, cl
    rax = t46;

    // 0x141c161ef: xor rax, rsi
    rax = t47;

    // 0x141c161f2: imul rax, rdx
    rax = t48;

    // 0x141c161f6: xor rax, rdi
    rax = t49;

    // 0x141c161f9: mov rdx, rdi
    rdx = v3545;

    // 0x141c16206: mov rdi, r8
    rdi = v3496;

    // 0x141c1620d: xor rdi, rsi
    rdi = t50;

    // 0x141c16210: imul rdi, rsi
    rdi = t51;

    // 0x141c16214: mov rcx, rdi
    rcx = v3629;

    // 0x141c16217: shr rcx, 0x3c
    rcx = t52;

    // 0x141c1621b: mov r10, rdi
    r10 = v3629;

    // 0x141c1621e: shr r10, 0x20
    r10 = t53;

    // 0x141c16222: shr r10, cl
    r10 = t54;

    // 0x141c1622f: xor rbx, rax
    rbx = t55;

    // 0x141c16232: xor r10, rdi
    r10 = t56;

    // 0x141c16235: imul r10, rsi
    r10 = t57;

    // 0x141c16239: xor r10, rdx
    r10 = t58;

    // 0x141c1624a: xor r15, r10
    r15 = t59;

    // 0x141c1624d: mov r9, r13
    r9 = v2794;

    // 0x141c16254: mov rax, rbx
    rax = v3660;

    // 0x141c16257: or rax, r15
    rax = t60;

    // 0x141c1625a: sete sil
    rsi = t61;

    // 0x141c16268: mov rdi, r8
    rdi = v3496;

    // 0x141c1626b: xor rdi, rax
    rdi = t62;

    // 0x141c1626e: imul rdi, rax
    rdi = t63;

    // 0x141c16272: mov rcx, rdi
    rcx = v3736;

    // 0x141c16275: shr rcx, 0x3c
    rcx = t64;

    // 0x141c16279: mov r10, rdi
    r10 = v3736;

    // 0x141c1627c: shr r10, 0x20
    r10 = t65;

    // 0x141c16280: shr r10, cl
    r10 = t66;

    // 0x141c16283: xor r10, rdi
    r10 = t67;

    // 0x141c16286: imul r10, rax
    r10 = t68;

    // 0x141c16291: xor r10, rdx
    r10 = t69;

    // 0x141c162a0: xor r8, r10
    r8 = t70;

    // 0x141c162a3: sete al
    rax = t71;

    // 0x141c162ad: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141c162c6: mov r10, rsi
    r10 = v3823;

    // 0x141c162c9: xor r10, r12
    r10 = t72;

    // 0x141c162cc: imul r10, r12
    r10 = t73;

    // 0x141c162d0: mov rcx, r10
    rcx = v3847;

    // 0x141c162d3: shr rcx, 0x3c
    rcx = t74;

    // 0x141c162d7: mov r11, r10
    r11 = v3847;

    // 0x141c162da: shr r11, 0x20
    r11 = t75;

    // 0x141c162de: shr r11, cl
    r11 = t76;

    // 0x141c162eb: mov rdx, rsi
    rdx = v3823;

    // 0x141c162ee: xor rdx, rdi
    rdx = t77;

    // 0x141c162f1: imul rdx, rdi
    rdx = t78;

    // 0x141c162f5: mov rcx, rdx
    rcx = v3887;

    // 0x141c162f8: shr rcx, 0x3c
    rcx = t79;

    // 0x141c162fc: mov rax, rdx
    rax = v3887;

    // 0x141c162ff: shr rax, 0x20
    rax = t80;

    // 0x141c16303: shr rax, cl
    rax = t81;

    // 0x141c16306: xor r11, r10
    r11 = t82;

    // 0x141c16309: imul r11, r12
    r11 = t83;

    // 0x141c1630d: xor rax, rdx
    rax = t84;

    // 0x141c16310: imul rax, rdi
    rax = t85;

    // 0x141c16314: xor rax, r11
    rax = t86;

    // 0x141c16321: xor rdx, rax
    rdx = t87;

    // 0x141c1632e: mov rdi, rsi
    rdi = v3823;

    // 0x141c16335: xor rdi, rax
    rdi = t88;

    // 0x141c16338: imul rdi, rax
    rdi = t89;

    // 0x141c1633c: mov rcx, rdi
    rcx = v3976;

    // 0x141c1633f: shr rcx, 0x3c
    rcx = t90;

    // 0x141c16343: mov r10, rdi
    r10 = v3976;

    // 0x141c16346: shr r10, 0x20
    r10 = t91;

    // 0x141c1634a: shr r10, cl
    r10 = t92;

    // 0x141c1634d: xor r10, rdi
    r10 = t93;

    // 0x141c16350: imul r10, rax
    r10 = t94;

    // 0x141c16354: xor r10, r11
    r10 = t95;

    // 0x141c16361: xor rax, r10
    rax = t96;

    // 0x141c1636a: or rax, rdx
    rax = t97;

    // 0x141c1636d: sete al
    rax = t98;

    // 0x141c1637a: xor rsi, rdx
    rsi = t99;

    // 0x141c1637d: imul rsi, rdx
    rsi = t100;

    // 0x141c16381: mov rcx, rsi
    rcx = v4059;

    // 0x141c16384: shr rcx, 0x3c
    rcx = t101;

    // 0x141c16388: mov r10, rsi
    r10 = v4059;

    // 0x141c1638b: shr r10, 0x20
    r10 = t102;

    // 0x141c1638f: shr r10, cl
    r10 = t103;

    // 0x141c16392: xor r10, rsi
    r10 = t104;

    // 0x141c16395: imul r10, rdx
    r10 = t105;

    // 0x141c16399: and al, r14b
    rax = t106;

    // 0x141c1639c: xor r10, r11
    r10 = t107;

    // 0x141c163b1: sete cl
    rcx = t108;

    // 0x141c163b9: or r8, rbx
    r8 = t109;

    // 0x141c163c4: mov rax, rcx
    rax = v4129;

    // 0x141c163c7: mov rdi, rcx
    rdi = v4129;

    // 0x141c163d1: or rax, rdx
    rax = v4143;

    // 0x141c163d4: mov rdx, rax
    rdx = v4171;

    // 0x141c163e1: mov bl, byte ptr [rbp - 0x80]
    rbx = t110;

    // 0x141c163e6: or r8, r15
    r8 = t111;

    // 0x141c163e9: setne cl
    rcx = t112;

    // 0x141c163ec: or cl, bl
    rcx = t113;

    // 0x141c163ee: and cl, al
    rcx = t114;

    // 0x141c163f0: movzx ecx, cl
    rcx = t115;

    // 0x141c163f3: or rcx, rdx
    rcx = v4227;

    // 0x141c16407: imul rax, rcx
    rax = t116;

    // 0x141c16415: add rcx, rax
    rcx = t117;

    // 0x141c16418: mov rsi, rcx
    rsi = v4255;

    // 0x141c1641e: mov r8, r9
    r8 = v3705;

    // 0x141c16427: mov r12, qword ptr [rbp - 0x30]
    r12 = v2981;

    // 0x141c16435: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3810;

    // 0x141c1643e: mov r9b, byte ptr [rbp - 0x50]
    r9 = t118;

    // 0x141c16442: or r9b, byte ptr [rbp - 0x78]
    r9 = t119;

    // 0x141c1644c: mov bl, byte ptr [rbp - 0x70]
    rbx = t120;

    // 0x141c1644f: or bl, al
    rbx = t121;

    // 0x141c16451: or bl, r9b
    rbx = t122;

    // 0x141c16454: and bl, r13b
    rbx = t123;

    // 0x141c16457: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x141c1645e: imul rsi, qword ptr [r14 + 0x100]
    rsi = t124;

    // 0x141c1646c: mov r13, rdx
    r13 = v4303;

    // 0x141c1646f: movzx eax, bl
    rax = t125;

    // 0x141c16476: or rax, rdi
    rax = v4379;

    // 0x141c16479: or rax, rcx
    rax = v4392;

    // 0x141c16486: imul rcx, rax
    rcx = t126;

    // 0x141c16494: mul rdx
    rax = t127;
    rdx = t128;

    // 0x141c16497: add rdx, rcx
    rdx = t129;

    // 0x141c164a4: add rax, rcx
    rax = t130;

    // 0x141c164a7: mov rbx, rax
    rbx = v4429;

    // 0x141c164b8: adc rax, rdx
    rax = t131;

    // 0x141c164cd: mov rsi, rax
    rsi = v4471;

    // 0x141c164d0: mov rdi, rax
    rdi = v4471;

    // 0x141c164da: mov rcx, rsi
    rcx = v4486;

    // 0x141c164e1: mov rax, rsi
    rax = v4486;

    // 0x141c164e8: shr rax, cl
    rax = v4501;

    // 0x141c164fc: mov rsi, rdi
    rsi = v4477;

    // 0x141c164ff: mov r15, rdi
    r15 = v4477;

    // 0x141c16509: mov rcx, rsi
    rcx = v4539;

    // 0x141c16510: mov rdi, rsi
    rdi = v4539;

    // 0x141c1652e: mov r10, r15
    r10 = v4530;

    // 0x141c16538: mov rcx, r10
    rcx = v4597;

    // 0x141c1653f: mov rsi, r10
    rsi = v4597;

    // 0x141c1656a: mov r9, r15
    r9 = v4530;

    // 0x141c1657b: mov rcx, r9
    rcx = v4676;

    // 0x141c16582: mov r10, r9
    r10 = v4676;

    // 0x141c165d2: mov r9, r15
    r9 = v4530;

    // 0x141c165dc: mov rcx, r9
    rcx = v4785;

    // 0x141c165e3: mov r10, r9
    r10 = v4785;

    // 0x141c1660f: mov r9, r8
    r9 = v4267;

    // 0x141c1661c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2836;

    // 0x141c16630: sub rdx, rax
    rdx = v4897;

    // 0x141c1663e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3376;

    // 0x141c16642: or rcx, qword ptr [rbp - 0x68]
    rcx = t132;

    // 0x141c16646: sete cl
    rcx = t133;

    // 0x141c16650: mov r15, qword ptr [rbp - 0x90]
    r15 = v3473;

    // 0x141c16664: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3203;

    // 0x141c16668: xor rdi, rsi
    rdi = t134;

    // 0x141c1666b: imul rdi, rsi
    rdi = t135;

    // 0x141c1666f: mov rcx, rdi
    rcx = v4959;

    // 0x141c16672: shr rcx, 0x3c
    rcx = t136;

    // 0x141c16676: mov r8, rdi
    r8 = v4959;

    // 0x141c16679: shr r8, 0x20
    r8 = t137;

    // 0x141c1667d: shr r8, cl
    r8 = t138;

    // 0x141c16680: xor r8, rdi
    r8 = t139;

    // 0x141c16683: imul r8, rsi
    r8 = t140;

    // 0x141c16687: xor r8, qword ptr [rbp - 0x60]
    r8 = t141;

    // 0x141c1668f: add rdx, rax
    rdx = v4858;

    // 0x141c16692: mov rcx, r8
    rcx = v4999;

    // 0x141c16695: sub rcx, rdx
    rcx = v5025;

    // 0x141c166a2: add rax, rcx
    rax = t142;

    // 0x141c166b5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3496;

    // 0x141c166b9: xor rdi, rsi
    rdi = t143;

    // 0x141c166bc: imul rdi, rsi
    rdi = t144;

    // 0x141c166c0: mov rcx, rdi
    rcx = v5065;

    // 0x141c166c3: shr rcx, 0x3c
    rcx = t145;

    // 0x141c166c7: mov r8, rdi
    r8 = v5065;

    // 0x141c166ca: shr r8, 0x20
    r8 = t146;

    // 0x141c166ce: shr r8, cl
    r8 = t147;

    // 0x141c166dc: add rax, rdx
    rax = v5017;

    // 0x141c166df: xor r8, rdi
    r8 = t148;

    // 0x141c166e2: imul r8, rsi
    r8 = t149;

    // 0x141c166e6: xor r8, qword ptr [rbp - 0x40]
    r8 = t150;

    // 0x141c166f8: sub rdx, rax
    rdx = v5146;

    // 0x141c16702: mov rbx, rcx
    rbx = v5156;

    // 0x141c16709: mov rsi, r8
    rsi = v5128;

    // 0x141c1670c: sub rsi, rax
    rsi = v5175;

    // 0x141c1670f: sub rsi, rdx
    rsi = v5177;

    // 0x141c1671c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3823;

    // 0x141c16720: xor r9, rdi
    r9 = t151;

    // 0x141c16723: imul r9, rdi
    r9 = t152;

    // 0x141c16727: mov rcx, r9
    rcx = v5204;

    // 0x141c1672a: shr rcx, 0x3c
    rcx = t153;

    // 0x141c1672e: mov r8, r9
    r8 = v5204;

    // 0x141c16731: shr r8, 0x20
    r8 = t154;

    // 0x141c16735: shr r8, cl
    r8 = t155;

    // 0x141c16742: add rcx, rsi
    rcx = t156;

    // 0x141c16745: xor r8, r9
    r8 = t157;

    // 0x141c16748: imul r8, rdi
    r8 = t158;

    // 0x141c1674c: xor r8, r11
    r8 = t159;

    // 0x141c16753: mov r9, r13
    r9 = v4375;

    // 0x141c16765: add rsi, rax
    rsi = v5109;

    // 0x141c16768: mov rdi, r8
    rdi = v5254;

    // 0x141c1676b: sub rdi, rax
    rdi = v5299;

    // 0x141c1676e: sub rdi, rdx
    rdi = v5301;

    // 0x141c16771: sub rdi, rcx
    rdi = v5309;

    // 0x141c1677e: sub rax, rsi
    rax = v5325;

    // 0x141c16786: sub rdi, rax
    rdi = v5317;

    // 0x141c16793: add rcx, rdi
    rcx = t160;

    // 0x141c16796: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x141c1679d: add rsi, rdx
    rsi = v5357;

    // 0x141c167a0: add rsi, rax
    rsi = v5370;

    // 0x141c167b0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4129;

    // 0x141c167bb: add rax, rcx
    rax = v5388;

    // 0x141c167c2: mov r11, qword ptr [r14 + 0x88]
    r11 = v2058;

    // 0x141c167c9: mov r10, r14
    r10 = v4351;

    // 0x141c167cc: mov ecx, r11d
    rcx = t161;

    // 0x141c167cf: and ecx, 0x1ac91ce5
    rcx = t162;

    // 0x141c167d5: add rcx, rcx
    rcx = t163;

    // 0x141c167e2: add rax, r11
    rax = t164;

    // 0x141c167e5: mov rdx, rax
    rdx = v5446;

    // 0x141c167e8: sub rax, rcx
    rax = t165;

    // 0x141c167f5: mov rcx, r11
    rcx = v5421;

    // 0x141c167f8: and rcx, r13
    rcx = t166;

    // 0x141c167fb: and rdx, r13
    rdx = t167;

    // 0x141c167fe: mov rdi, r11
    rdi = v5421;

    // 0x141c16801: shr rdi, 0x21
    rdi = t168;

    // 0x141c16809: mov rsi, r11
    rsi = v5421;

    // 0x141c1680c: shr rsi, 0x20
    rsi = t169;

    // 0x141c16810: and esi, 0x3b7dba57
    rsi = t170;

    // 0x141c16819: mov ecx, edi
    rcx = t171;

    // 0x141c1681b: adc ecx, 0
    rcx = t172;

    // 0x141c1681e: and rax, r13
    rax = t173;

    // 0x141c16824: sbb ecx, esi
    rcx = t174;

    // 0x141c16826: add ecx, 0x1dbedd2b
    rcx = t175;

    // 0x141c1682c: shl rcx, 0x21
    rcx = t176;

    // 0x141c16830: or rcx, rax
    rcx = t177;

    // 0x141c16833: mov r14, qword ptr [rbp - 8]
    r14 = v4879;

    // 0x141c16837: or r14, r15
    r14 = v4941;

    // 0x141c1683a: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x141c16848: imul rdx, rax
    rdx = t178;

    // 0x141c1684c: sub rdx, rcx
    rdx = t179;

    // 0x141c16853: mov r15, r14
    r15 = v5588;

    // 0x141c16856: add rdx, rcx
    rdx = v5579;

    // 0x141c16859: mov r8, r9
    r8 = v5272;

    // 0x141c1685c: or r8, rbx
    r8 = v5162;

    // 0x141c1685f: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x141c16866: sub rcx, rdx
    rcx = t180;

    // 0x141c1686d: sub rax, rdx
    rax = t181;

    // 0x141c16870: sub rax, rcx
    rax = v5648;

    // 0x141c16873: add rcx, rdx
    rcx = v5617;

    // 0x141c1687e: add rcx, rax
    rcx = v5664;

    // 0x141c16888: mov rdi, qword ptr [r10 + 0xf0]
    rdi = v2406;

    // 0x141c168b1: mov rax, rdi
    rax = v5723;

    // 0x141c168b7: mov rsi, rax
    rsi = v5734;

    // 0x141c168cc: mov rax, rcx
    rax = v5699;

    // 0x141c168d4: add rax, rsi
    rax = v5739;

    // 0x141c168d9: mov r9, qword ptr [r10 + 0x30]
    r9 = v2050;

    // 0x141c168dd: mov r14, qword ptr [r10 + 0x150]
    r14 = v2403;

    // 0x141c168f5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3048;

    // 0x141c168fc: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3138;

    // 0x141c16919: add rsi, rax
    rsi = v5818;

    // 0x141c1691c: add rcx, rcx
    rcx = v5811;

    // 0x141c1691f: mov rdi, rsi
    rdi = v5820;

    // 0x141c16922: sub rsi, rcx
    rsi = v5820;

    // 0x141c16928: mov rcx, rax
    rcx = v5770;

    // 0x141c1693d: mov rdx, rdi
    rdx = v5869;

    // 0x141c16962: or r8, qword ptr [rbp - 0x10]
    r8 = v4143;

    // 0x141c16966: mov rax, r15
    rax = v5615;

    // 0x141c16969: mov r13, r15
    r13 = v5615;

    // 0x141c16970: mov rdx, r12
    rdx = v5396;

    // 0x141c16973: or rax, r12
    rax = v5396;

    // 0x141c16976: or rax, r8
    rax = v5960;

    // 0x141c16979: sub r9, rcx
    r9 = t182;

    // 0x141c16980: add r9, rcx
    r9 = v5953;

    // 0x141c16991: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t183;

    // 0x141c169a3: add r12, rcx
    r12 = t184;

    // 0x141c169a6: imul r12, qword ptr [rbp - 0xc0]
    r12 = t185;

    // 0x141c169ae: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4379;

    // 0x141c169b2: or rsi, rdx
    rsi = v6049;

    // 0x141c169b5: or rsi, r8
    rsi = v6051;

    // 0x141c169c2: imul rcx, rsi
    rcx = t186;

    // 0x141c169d0: add r15, rcx
    r15 = t187;

    // 0x141c169d3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x141c169da: imul r15, rcx
    r15 = t188;

    // 0x141c169f2: sub r14, r9
    r14 = t189;

    // 0x141c169ff: add r14, r8
    r14 = t190;

    // 0x141c16a10: imul rax, rsi
    rax = t191;

    // 0x141c16a1e: add r10, rax
    r10 = t192;

    // 0x141c16a21: imul r10, qword ptr [rbp - 0x20]
    r10 = t193;

    // 0x141c16a26: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4452;

    // 0x141c16a2e: mov rax, qword ptr [rbp - 0x48]
    rax = v4429;

    // 0x141c16a39: mov rdi, rdx
    rdi = v6155;

    // 0x141c16a3c: add rdi, rcx
    rdi = v6148;

    // 0x141c16a3f: add rdi, qword ptr [rbp - 0x50]
    rdi = v4743;

    // 0x141c16a43: mov eax, r11d
    rax = t194;

    // 0x141c16a46: and eax, 0x1acc3166
    rax = t195;

    // 0x141c16a4b: add eax, eax
    rax = t196;

    // 0x141c16a52: lea rdx, [r11 + rcx]
    rdx = t197;

    // 0x141c16a56: mov rsi, rdx
    rsi = v6210;

    // 0x141c16a59: sub rdx, rax
    rdx = t198;

    // 0x141c16a66: and rsi, rax
    rsi = t199;

    // 0x141c16a69: and rdx, rax
    rdx = t200;

    // 0x141c16a79: add r14, rbx
    r14 = v6240;

    // 0x141c16a7c: mov rax, qword ptr [rbp - 0x28]
    rax = v3823;

    // 0x141c16a80: sub rax, r9
    rax = t201;

    // 0x141c16a87: add rax, r8
    rax = t202;

    // 0x141c16a8e: shr r11, 0x22
    r11 = t203;

    // 0x141c16a92: mov r13, qword ptr [rbp - 0x30]
    r13 = v5484;

    // 0x141c16a96: and r13d, 0x2399cdb8
    r13 = t204;

    // 0x141c16aa2: seta cl
    rcx = t205;

    // 0x141c16aa5: or ecx, r13d
    rcx = t206;

    // 0x141c16ab1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x141c16ab8: mov r13, qword ptr [rbp - 0x18]
    r13 = v5402;

    // 0x141c16abf: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5676;

    // 0x141c16aca: mov r13, qword ptr [rbp - 0x10]
    r13 = v6010;

    // 0x141c16add: mov r15, qword ptr [rbp - 0x80]
    r15 = v4353;

    // 0x141c16af6: mov r10, qword ptr [rbp - 0x20]
    r10 = v6154;

    // 0x141c16b08: mov r12, rsi
    r12 = v6341;

    // 0x141c16b0b: adc r11d, 0
    r11 = t207;

    // 0x141c16b0f: sub r11d, ecx
    r11 = t208;

    // 0x141c16b12: add r11d, 0x31cce6dc
    r11 = t209;

    // 0x141c16b19: shl r11, 0x22
    r11 = t210;

    // 0x141c16b1d: or r11, rdx
    r11 = t211;

    // 0x141c16b20: sub r8, rax
    r8 = v6112;

    // 0x141c16b23: mov rcx, r8
    rcx = v6506;

    // 0x141c16b33: imul rdx, r11
    rdx = t212;

    // 0x141c16b37: lea rsi, [rcx + r11]
    rsi = t213;

    // 0x141c16b3b: add rdx, rcx
    rdx = t214;

    // 0x141c16b3e: add r8, qword ptr [rbp - 0x28]
    r8 = t215;

    // 0x141c16b42: add rax, rbx
    rax = v6240;

    // 0x141c16b45: mov r10, qword ptr [rbp - 0x38]
    r10 = v5156;

    // 0x141c16b4d: sub rdx, rsi
    rdx = v6532;

    // 0x141c16b50: sub r8, rsi
    r8 = v6540;

    // 0x141c16b53: add rax, rsi
    rax = v6548;

    // 0x141c16b56: mov r9, qword ptr [rbp - 0x88]
    r9 = v4375;

    // 0x141c16b61: sub r8, rdx
    r8 = v6570;

    // 0x141c16b64: add rax, rdx
    rax = v6578;

    // 0x141c16b67: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4171;

    // 0x141c16b72: add rax, r8
    rax = v6600;

    // 0x141c16b87: add rax, qword ptr [rbp - 0x68]
    rax = t216;

    // 0x141c16b93: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5128;

    // 0x141c16b97: sub rdx, rax
    rdx = v6647;

    // 0x141c16ba4: add rcx, rdx
    rcx = t217;

    // 0x141c16bbc: sub rdx, rax
    rdx = v6669;

    // 0x141c16bbf: mov r8, qword ptr [rbp - 0x40]
    r8 = v5357;

    // 0x141c16bc3: sub rdx, rcx
    rdx = v6680;

    // 0x141c16bd6: add rax, r8
    rax = v6688;

    // 0x141c16bd9: mov rdx, r8
    rdx = v6688;

    // 0x141c16bdc: add rax, rcx
    rax = v6716;

    // 0x141c16bf0: mov r8, rdi
    r8 = v6608;

    // 0x141c16bf3: add rcx, rsi
    rcx = v6736;

    // 0x141c16c08: add rax, qword ptr [rbp - 0x58]
    rax = t218;

    // 0x141c16c14: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2849;

    // 0x141c16c2b: add rcx, rax
    rcx = v6795;

    // 0x141c16c40: mov rsi, qword ptr [rbp - 8]
    rsi = v5615;

    // 0x141c16c60: add rcx, rsi
    rcx = v6836;

    // 0x141c16c67: sub rsi, rcx
    rsi = v6832;

    // 0x141c16c74: add rdx, rsi
    rdx = v6858;

    // 0x141c16c7b: sub rsi, rdx
    rsi = v6850;

    // 0x141c16c7e: mov r9, rsi
    r9 = v6872;

    // 0x141c16c8b: add rsi, r9
    rsi = v6882;

    // 0x141c16c92: add rax, rdi
    rax = v6783;

    // 0x141c16c95: add rax, rcx
    rax = v6896;

    // 0x141c16c98: add rax, rdx
    rax = v6904;

    // 0x141c16c9b: add rax, rsi
    rax = v6912;

    // 0x141c16cb6: pop rbp
    rbp = v2057;

    // 0x1403af0d6: mov rsp, r12
    rsp = v6463;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6356;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6369;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6045;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6404;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6248;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6142;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6614;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7028;

    // 0x14001603c: mov rax, rcx
    rax = v6972;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v6972;

    // 0x140016056: imul r10, r9
    r10 = t219;

    // 0x14001605a: mov rbx, r10
    rbx = v7116;

    // 0x14001605d: shr rbx, 0x20
    rbx = t220;

    // 0x140016061: mov rcx, r10
    rcx = v7116;

    // 0x140016064: shr rcx, 0x3c
    rcx = t221;

    // 0x140016068: shr rbx, cl
    rbx = t222;

    // 0x14001606b: xor rbx, r10
    rbx = t223;

    // 0x14001606e: imul rbx, r9
    rbx = t224;

    // 0x140016072: xor rbx, rax
    rbx = t225;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t226;

    // 0x140016099: xor rdi, rax
    rdi = t227;

    // 0x14001609c: xor rdi, rcx
    rdi = t228;

    // 0x14001609f: imul rbx, rdx
    rbx = t229;

    // 0x1400160aa: sub rax, rbx
    rax = t230;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7191;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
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
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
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

    // 0x140448b51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140171ec3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140171ed4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c15f25: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c15f57: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd7a7dc2a818a2a23;

    // 0x141c15f6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd7a7dc2a818a2a24;

    // 0x141c15f71: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x141c15f7d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2849;

    // 0x141c15f8e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141c15fb6: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd00d8990472bf98d;

    // 0x141c15fc9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd00d8990472bf98e;

    // 0x141c16007: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x82bf9bac3d543872;

    // 0x141c1602c: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0xa4;
    *(uint8_t*)0x7fff001fed5d = 0xe2;
    *(uint8_t*)0x7fff001fed5c = 0xdf;
    *(uint8_t*)0x7fff001fed5b = 0x5a;
    *(uint8_t*)0x7fff001fed5a = 0x12;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v3048;

    // 0x141c16064: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x141c1607b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x1;
    *(uint8_t*)0x7fff001fed61 = 0x60;
    *(uint64_t*)0x7fff001fed60 = v3138;

    // 0x141c160f0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t315;
    *(uint8_t*)0x7fff001fedce = t316;
    *(uint8_t*)0x7fff001fedcd = t317;
    *(uint8_t*)0x7fff001fedcc = t318;
    *(uint8_t*)0x7fff001fedcb = t319;
    *(uint8_t*)0x7fff001fedca = t320;
    *(uint8_t*)0x7fff001fedc9 = t321;
    *(uint64_t*)0x7fff001fedc8 = v3272;

    // 0x141c16102: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t322;
    *(uint8_t*)0x7fff001fee16 = t323;
    *(uint8_t*)0x7fff001fee15 = t324;
    *(uint8_t*)0x7fff001fee14 = t325;
    *(uint8_t*)0x7fff001fee13 = t326;
    *(uint8_t*)0x7fff001fee12 = t327;
    *(uint8_t*)0x7fff001fee11 = t328;
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x141c16128: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t329;
    *(uint8_t*)0x7fff001fedd6 = t330;
    *(uint8_t*)0x7fff001fedd5 = t331;
    *(uint8_t*)0x7fff001fedd4 = t332;
    *(uint8_t*)0x7fff001fedd3 = t333;
    *(uint8_t*)0x7fff001fedd2 = t334;
    *(uint8_t*)0x7fff001fedd1 = t335;
    *(uint64_t*)0x7fff001fedd0 = v3248;

    // 0x141c1613c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t336;
    *(uint8_t*)0x7fff001fedde = t337;
    *(uint8_t*)0x7fff001feddd = t338;
    *(uint8_t*)0x7fff001feddc = t339;
    *(uint8_t*)0x7fff001feddb = t340;
    *(uint8_t*)0x7fff001fedda = t341;
    *(uint8_t*)0x7fff001fedd9 = t342;
    *(uint64_t*)0x7fff001fedd8 = v3376;

    // 0x141c1617f: cmp rsi, rax
    *(bytes<0>*)<sym> = t343;

    // 0x141c16185: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3473;

    // 0x141c16209: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t344;
    *(uint8_t*)0x7fff001fedfe = t345;
    *(uint8_t*)0x7fff001fedfd = t346;
    *(uint8_t*)0x7fff001fedfc = t347;
    *(uint8_t*)0x7fff001fedfb = t348;
    *(uint8_t*)0x7fff001fedfa = t349;
    *(uint8_t*)0x7fff001fedf9 = t350;
    *(uint64_t*)0x7fff001fedf8 = v3496;

    // 0x141c1623c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v3605;

    // 0x141c162a6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3810;

    // 0x141c162b5: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141c16331: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t358;
    *(uint8_t*)0x7fff001fee0e = t359;
    *(uint8_t*)0x7fff001fee0d = t360;
    *(uint8_t*)0x7fff001fee0c = t361;
    *(uint8_t*)0x7fff001fee0b = t362;
    *(uint8_t*)0x7fff001fee0a = t363;
    *(uint8_t*)0x7fff001fee09 = t364;
    *(uint64_t*)0x7fff001fee08 = v3823;

    // 0x141c163a9: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x141c163c0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4143;

    // 0x141c163ca: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4129;

    // 0x141c163d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4171;

    // 0x141c163f0: movzx ecx, cl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x141c163f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v4229;

    // 0x141c16466: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t375;
    *(uint8_t*)0x7fff001fedb6 = t376;
    *(uint8_t*)0x7fff001fedb5 = t377;
    *(uint8_t*)0x7fff001fedb4 = t378;
    *(uint8_t*)0x7fff001fedb3 = t379;
    *(uint8_t*)0x7fff001fedb2 = t380;
    *(uint8_t*)0x7fff001fedb1 = t381;
    *(uint64_t*)0x7fff001fedb0 = v4353;

    // 0x141c1646f: movzx eax, bl
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x141c16472: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t384;
    *(uint8_t*)0x7fff001fedc6 = t385;
    *(uint8_t*)0x7fff001fedc5 = t386;
    *(uint8_t*)0x7fff001fedc4 = t387;
    *(uint8_t*)0x7fff001fedc3 = t388;
    *(uint8_t*)0x7fff001fedc2 = t389;
    *(uint8_t*)0x7fff001fedc1 = t390;
    *(uint64_t*)0x7fff001fedc0 = v4379;

    // 0x141c164aa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t391;
    *(uint8_t*)0x7fff001fedee = t392;
    *(uint8_t*)0x7fff001feded = t393;
    *(uint8_t*)0x7fff001fedec = t394;
    *(uint8_t*)0x7fff001fedeb = t395;
    *(uint8_t*)0x7fff001fedea = t396;
    *(uint8_t*)0x7fff001fede9 = t397;
    *(uint64_t*)0x7fff001fede8 = v4429;

    // 0x141c164bb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t398;
    *(uint8_t*)0x7fff001fedbe = t399;
    *(uint8_t*)0x7fff001fedbd = t400;
    *(uint8_t*)0x7fff001fedbc = t401;
    *(uint8_t*)0x7fff001fedbb = t402;
    *(uint8_t*)0x7fff001fedba = t403;
    *(uint8_t*)0x7fff001fedb9 = t404;
    *(uint64_t*)0x7fff001fedb8 = v4452;

    // 0x141c1656d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4530;

    // 0x141c165bb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4743;

    // 0x141c16603: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8723312fc0339e27;

    // 0x141c16612: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x55;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0xe5;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0x50;
    *(uint8_t*)0x7fff001fed8a = 0x48;
    *(uint8_t*)0x7fff001fed89 = 0x46;
    *(uint64_t*)0x7fff001fed88 = v4267;

    // 0x141c16622: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4879;

    // 0x141c1668b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t405;
    *(uint8_t*)0x7fff001fedce = t406;
    *(uint8_t*)0x7fff001fedcd = t407;
    *(uint8_t*)0x7fff001fedcc = t408;
    *(uint8_t*)0x7fff001fedcb = t409;
    *(uint8_t*)0x7fff001fedca = t410;
    *(uint8_t*)0x7fff001fedc9 = t411;
    *(uint64_t*)0x7fff001fedc8 = v4999;

    // 0x141c166d5: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4941;

    // 0x141c166ea: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t412;
    *(uint8_t*)0x7fff001fedd6 = t413;
    *(uint8_t*)0x7fff001fedd5 = t414;
    *(uint8_t*)0x7fff001fedd4 = t415;
    *(uint8_t*)0x7fff001fedd3 = t416;
    *(uint8_t*)0x7fff001fedd2 = t417;
    *(uint8_t*)0x7fff001fedd1 = t418;
    *(uint64_t*)0x7fff001fedd0 = v5128;

    // 0x141c16705: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5156;

    // 0x141c1674f: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v5254;

    // 0x141c16756: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4375;

    // 0x141c16799: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x6f;
    *(uint8_t*)0x7fff001fedf6 = 0x96;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0x82;
    *(uint8_t*)0x7fff001fedf3 = 0xf3;
    *(uint8_t*)0x7fff001fedf2 = 0x8c;
    *(uint8_t*)0x7fff001fedf1 = 0x98;
    *(uint64_t*)0x7fff001fedf0 = v5357;

    // 0x141c167be: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xd;
    *(uint8_t*)0x7fff001fee1d = 0x8d;
    *(uint8_t*)0x7fff001fee1c = 0x53;
    *(uint8_t*)0x7fff001fee1b = 0xe8;
    *(uint8_t*)0x7fff001fee1a = 0xfc;
    *(uint8_t*)0x7fff001fee19 = 0xcf;
    *(uint64_t*)0x7fff001fee18 = v5402;

    // 0x141c167cc: mov ecx, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141c167cf: and ecx, 0x1ac91ce5
    *(bytes<0>*)<sym> = t427;

    // 0x141c16805: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t428;
    *(uint8_t*)0x7fff001fee06 = t429;
    *(uint8_t*)0x7fff001fee05 = t430;
    *(uint8_t*)0x7fff001fee04 = t431;
    *(uint8_t*)0x7fff001fee03 = t432;
    *(uint8_t*)0x7fff001fee02 = t433;
    *(uint8_t*)0x7fff001fee01 = t434;
    *(uint64_t*)0x7fff001fee00 = v5484;

    // 0x141c16810: and esi, 0x3b7dba57
    *(bytes<0>*)<sym> = t435;

    // 0x141c16816: cmp rdx, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x141c16819: mov ecx, edi
    *(bytes<0>*)<sym> = t437;

    // 0x141c1681b: adc ecx, 0
    *(bytes<0>*)<sym> = t438;

    // 0x141c16821: cmp rdx, rax
    *(bytes<0>*)<sym> = t439;

    // 0x141c16824: sbb ecx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x141c16826: add ecx, 0x1dbedd2b
    *(bytes<0>*)<sym> = t441;

    // 0x141c16881: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t442;
    *(uint8_t*)0x7fff001fed7e = t443;
    *(uint8_t*)0x7fff001fed7d = t444;
    *(uint8_t*)0x7fff001fed7c = t445;
    *(uint8_t*)0x7fff001fed7b = t446;
    *(uint8_t*)0x7fff001fed7a = t447;
    *(uint8_t*)0x7fff001fed79 = t448;
    *(uint64_t*)0x7fff001fed78 = v5676;

    // 0x141c16903: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5796;

    // 0x141c16944: cmp edx, 0x7cbbf913
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c16950: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1696c: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5615;

    // 0x141c16983: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x71;
    *(uint8_t*)0x7fff001fee26 = 0x61;
    *(uint8_t*)0x7fff001fee25 = 0x44;
    *(uint8_t*)0x7fff001fee24 = 0xb5;
    *(uint8_t*)0x7fff001fee23 = 0xf2;
    *(uint8_t*)0x7fff001fee22 = 0xef;
    *(uint8_t*)0x7fff001fee21 = 0xe4;
    *(uint64_t*)0x7fff001fee20 = v6010;

    // 0x141c16a35: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6154;

    // 0x141c16a43: mov eax, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141c16a46: and eax, 0x1acc3166
    *(bytes<0>*)<sym> = t449;

    // 0x141c16a4b: add eax, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141c16a83: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v6258;

    // 0x141c16a96: and r13d, 0x2399cdb8
    *(bytes<0>*)<sym> = t458;

    // 0x141c16a9f: cmp rdx, rsi
    *(bytes<0>*)<sym> = t459;

    // 0x141c16aa5: or ecx, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x141c16aae: cmp rsi, r13
    *(bytes<0>*)<sym> = t461;

    // 0x141c16abc: mov qword ptr [rsi], r13
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0xd;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v6343;

    // 0x141c16ac6: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v6356;

    // 0x141c16ace: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v6369;

    // 0x141c16ad2: mov qword ptr [rsi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t469;
    *(uint8_t*)0x7fff001fee8e = t470;
    *(uint8_t*)0x7fff001fee8d = t471;
    *(uint8_t*)0x7fff001fee8c = t472;
    *(uint8_t*)0x7fff001fee8b = t473;
    *(uint8_t*)0x7fff001fee8a = t474;
    *(uint8_t*)0x7fff001fee89 = t475;
    *(uint64_t*)0x7fff001fee88 = v6045;

    // 0x141c16ad6: mov qword ptr [rsi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t476;
    *(uint8_t*)0x7fff001feeee = t477;
    *(uint8_t*)0x7fff001feeed = t478;
    *(uint8_t*)0x7fff001feeec = t479;
    *(uint8_t*)0x7fff001feeeb = t480;
    *(uint8_t*)0x7fff001feeea = t481;
    *(uint8_t*)0x7fff001feee9 = t482;
    *(uint64_t*)0x7fff001feee8 = v6083;

    // 0x141c16ae1: mov qword ptr [rsi + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v6404;

    // 0x141c16ae8: mov qword ptr [rsi + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf1;
    *(uint64_t*)0x7fff001fef90 = v6248;

    // 0x141c16aef: mov qword ptr [rsi + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t490;
    *(uint8_t*)0x7fff001fef9e = t491;
    *(uint8_t*)0x7fff001fef9d = t492;
    *(uint8_t*)0x7fff001fef9c = t493;
    *(uint8_t*)0x7fff001fef9b = t494;
    *(uint8_t*)0x7fff001fef9a = t495;
    *(uint8_t*)0x7fff001fef99 = t496;
    *(uint64_t*)0x7fff001fef98 = v6142;

    // 0x141c16afa: mov qword ptr [rsi + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6439;

    // 0x141c16b01: mov qword ptr [rsi + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v6180;

    // 0x141c16b0b: adc r11d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x141c16b0f: sub r11d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x141c16b12: add r11d, 0x31cce6dc
    *(bytes<0>*)<sym> = t499;

    // 0x141c16b75: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf1;
    *(uint64_t*)0x7fff001fefb0 = v6614;

    // 0x141c16bf6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6750;

    // 0x141c16c2e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6803;

    // 0x1403af0d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403af0de;

    // 0x1403af0e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1403af0ea;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t500;
    *(uint8_t*)0x7fff001feff6 = t501;
    *(uint8_t*)0x7fff001feff5 = t502;
    *(uint8_t*)0x7fff001feff4 = t503;
    *(uint8_t*)0x7fff001feff3 = t504;
    *(uint8_t*)0x7fff001feff2 = t505;
    *(uint8_t*)0x7fff001feff1 = t506;
    *(uint64_t*)0x7fff001feff0 = v6984;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t507;
    *(uint8_t*)0x7fff001fefee = t508;
    *(uint8_t*)0x7fff001fefed = t509;
    *(uint8_t*)0x7fff001fefec = t510;
    *(uint8_t*)0x7fff001fefeb = t511;
    *(uint8_t*)0x7fff001fefea = t512;
    *(uint8_t*)0x7fff001fefe9 = t513;
    *(uint64_t*)0x7fff001fefe8 = v6992;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v7024;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v7022;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff147 = 0x71;
    *(uint8_t*)0x7fff001ff146 = 0x61;
    *(uint8_t*)0x7fff001ff145 = 0x44;
    *(uint8_t*)0x7fff001ff144 = 0xb5;
    *(uint8_t*)0x7fff001ff143 = 0xf2;
    *(uint8_t*)0x7fff001ff142 = 0xef;
    *(uint8_t*)0x7fff001ff141 = 0xe4;
    *(uint64_t*)0x7fff001ff140 = v6978;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xeda36a2bd0003333: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t521;
    *(uint8_t*)0xeda36a2bd0003333 = t521;

    // 0xeda36a2bd0003335: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t522;
    *(uint8_t*)0xeda36a2bd0003333 = t522;

    // 0xeda36a2bd0003337: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t523;
    *(uint8_t*)0xeda36a2bd0003333 = t523;

    // 0xeda36a2bd0003339: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t524;
    *(uint8_t*)0xeda36a2bd0003333 = t524;

    // 0xeda36a2bd000333b: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t525;
    *(uint8_t*)0xeda36a2bd0003333 = t525;

    // 0xeda36a2bd000333d: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t526;
    *(uint8_t*)0xeda36a2bd0003333 = t526;

    // 0xeda36a2bd000333f: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t527;
    *(uint8_t*)0xeda36a2bd0003333 = t527;

    // 0xeda36a2bd0003341: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t528;
    *(uint8_t*)0xeda36a2bd0003333 = t528;

    // 0xeda36a2bd0003343: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t529;
    *(uint8_t*)0xeda36a2bd0003333 = t529;

    // 0xeda36a2bd0003345: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t530;
    *(uint8_t*)0xeda36a2bd0003333 = t530;

    // 0xeda36a2bd0003347: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t531;
    *(uint8_t*)0xeda36a2bd0003333 = t531;

    // 0xeda36a2bd0003349: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t532;
    *(uint8_t*)0xeda36a2bd0003333 = t532;

    // 0xeda36a2bd000334b: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t533;
    *(uint8_t*)0xeda36a2bd0003333 = t533;

    // 0xeda36a2bd000334d: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t534;
    *(uint8_t*)0xeda36a2bd0003333 = t534;

    // 0xeda36a2bd000334f: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t535;
    *(uint8_t*)0xeda36a2bd0003333 = t535;

    // 0xeda36a2bd0003351: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t536;
    *(uint8_t*)0xeda36a2bd0003333 = t536;

    // 0xeda36a2bd0003353: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t537;
    *(uint8_t*)0xeda36a2bd0003333 = t537;

    // 0xeda36a2bd0003355: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t538;
    *(uint8_t*)0xeda36a2bd0003333 = t538;

    // 0xeda36a2bd0003357: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t539;
    *(uint8_t*)0xeda36a2bd0003333 = t539;

    // 0xeda36a2bd0003359: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t540;
    *(uint8_t*)0xeda36a2bd0003333 = t540;

    // 0xeda36a2bd000335b: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t541;
    *(uint8_t*)0xeda36a2bd0003333 = t541;

    // 0xeda36a2bd000335d: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t542;
    *(uint8_t*)0xeda36a2bd0003333 = t542;

    // 0xeda36a2bd000335f: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t543;
    *(uint8_t*)0xeda36a2bd0003333 = t543;

    // 0xeda36a2bd0003361: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t544;
    *(uint8_t*)0xeda36a2bd0003333 = t544;

    // 0xeda36a2bd0003363: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t545;
    *(uint8_t*)0xeda36a2bd0003333 = t545;

    // 0xeda36a2bd0003365: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t546;
    *(uint8_t*)0xeda36a2bd0003333 = t546;

    // 0xeda36a2bd0003367: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t547;
    *(uint8_t*)0xeda36a2bd0003333 = t547;

    // 0xeda36a2bd0003369: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t548;
    *(uint8_t*)0xeda36a2bd0003333 = t548;

    // 0xeda36a2bd000336b: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t549;
    *(uint8_t*)0xeda36a2bd0003333 = t549;

    // 0xeda36a2bd000336d: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t550;
    *(uint8_t*)0xeda36a2bd0003333 = t550;

    // 0xeda36a2bd000336f: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t551;
    *(uint8_t*)0xeda36a2bd0003333 = t551;

    // 0xeda36a2bd0003371: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t552;
    *(uint8_t*)0xeda36a2bd0003333 = t552;

    // 0xeda36a2bd0003373: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t553;
    *(uint8_t*)0xeda36a2bd0003333 = t553;

    // 0xeda36a2bd0003375: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t554;
    *(uint8_t*)0xeda36a2bd0003333 = t554;

    // 0xeda36a2bd0003377: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t555;
    *(uint8_t*)0xeda36a2bd0003333 = t555;

    // 0xeda36a2bd0003379: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t556;
    *(uint8_t*)0xeda36a2bd0003333 = t556;

    // 0xeda36a2bd000337b: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t557;
    *(uint8_t*)0xeda36a2bd0003333 = t557;

    // 0xeda36a2bd000337d: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t558;
    *(uint8_t*)0xeda36a2bd0003333 = t558;

    // 0xeda36a2bd000337f: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t559;
    *(uint8_t*)0xeda36a2bd0003333 = t559;

    // 0xeda36a2bd0003381: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t560;
    *(uint8_t*)0xeda36a2bd0003333 = t560;

    // 0xeda36a2bd0003383: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t561;
    *(uint8_t*)0xeda36a2bd0003333 = t561;

    // 0xeda36a2bd0003385: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t562;
    *(uint8_t*)0xeda36a2bd0003333 = t562;

    // 0xeda36a2bd0003387: add byte ptr [rax], al
    *(uint8_t*)0xeda36a2bd0003333 = t563;
    *(uint8_t*)0xeda36a2bd0003333 = t563;
```
