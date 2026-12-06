# Devirtualized pseudocode — chain driver_1404236bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404236bd` |
| seed | `0xc59db0ddfc2594be` |
| insns_emulated | `3431` |
| expected_insns | `743` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0ab6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 738 |
| raw mem_writes | 6244 |
| stmts after lifting | 1868 |
| constant-only writes before fold | 963 |
| constant-only writes after fold  | 963 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 408 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0ab8
```

## CSE common sub-expressions

```
    t1 = (v3019 ^ v3017)
    t2 = (v3021 * v3017)
    t3 = (v3032 >> 0x3c)
    t4 = (v3041 >> 0x20)
    t5 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
    t6 = (v3050 ^ v3028)
    t7 = (v3069 * v3017)
    t8 = (v3082 ^ v3080)
    t9 = (v3084 * v3080)
   t10 = (v3095 >> 0x3c)
   t11 = (v3104 >> 0x20)
   t12 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t13 = (v3113 ^ v3091)
   t14 = (v3120 * v3080)
   t15 = (v3127 ^ v3076)
   t16 = (v3140 ^ v3138)
   t17 = (v3142 * v3138)
   t18 = (v3153 >> 0x3c)
   t19 = (v3162 >> 0x20)
   t20 = (v3164 >> (zext<64>(extract<7:0>(v3155)) & 0x3f))
   t21 = (v3178 ^ v3131)
   t22 = (v3171 ^ v3149)
   t23 = (v3187 * v3138)
   t24 = (v3194 ^ v3076)
   t25 = (v3216 ^ v3198)
   t26 = (v3218 | v3180)
   t27 = concat(0x0, ((v3271 == 1) ? 0x1 : 0x0))
   t28 = (v3277 ^ v3275)
   t29 = (v3279 * v3275)
   t30 = (v3290 >> 0x3c)
   t31 = (v3299 >> 0x20)
   t32 = (v3301 >> (zext<64>(extract<7:0>(v3292)) & 0x3f))
   t33 = (v3308 ^ v3286)
   t34 = (v3315 * v3275)
   t35 = (v3322 ^ v3076)
   t36 = concat(0x0, ((v3341 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3347)
   t38 = (v3370 ^ v3368)
   t39 = (v3372 * v3368)
   t40 = (v3383 >> 0x3c)
   t41 = (v3392 >> 0x20)
   t42 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t43 = (v3410 ^ v3408)
   t44 = (v3412 * v3408)
   t45 = (v3423 >> 0x3c)
   t46 = (v3443 >> 0x20)
   t47 = (v3445 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t48 = (v3401 ^ v3379)
   t49 = (v3459 * v3368)
   t50 = (v3452 ^ v3419)
   t51 = (v3470 * v3408)
   t52 = (v3466 ^ v3477)
   t53 = (v3488 ^ v3481)
   t54 = (v3510 ^ v3497)
   t55 = (v3512 * v3497)
   t56 = (v3523 >> 0x3c)
   t57 = (v3532 >> 0x20)
   t58 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t59 = (v3541 ^ v3519)
   t60 = (v3548 * v3497)
   t61 = (v3555 ^ v3477)
   t62 = (v3566 ^ v3559)
   t63 = (v3577 ^ v3575)
   t64 = (v3579 * v3575)
   t65 = (v3590 >> 0x3c)
   t66 = (v3599 >> 0x20)
   t67 = (v3601 >> (zext<64>(extract<7:0>(v3592)) & 0x3f))
   t68 = (v3568 | v3490)
   t69 = (v3608 ^ v3586)
   t70 = (v3622 * v3575)
   t71 = (v3629 ^ v3477)
   t72 = (v3640 ^ v3633)
   t73 = (v3642 | v3615)
   t74 = concat(0x0, ((v3692 == 1) ? 0x1 : 0x0))
   t75 = (v3698 ^ v3696)
   t76 = (v3700 * v3696)
   t77 = (v3711 >> 0x3c)
   t78 = (v3720 >> 0x20)
   t79 = (v3722 >> (zext<64>(extract<7:0>(v3713)) & 0x3f))
   t80 = (v3729 ^ v3707)
   t81 = (v3745 ^ v3743)
   t82 = (v3747 * v3743)
   t83 = (v3758 >> 0x3c)
   t84 = (v3767 >> 0x20)
   t85 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t86 = (v3736 * v3696)
   t87 = (v3776 ^ v3754)
   t88 = (v3787 * v3743)
   t89 = (v3783 ^ v3794)
   t90 = (v3807 ^ v3805)
   t91 = (v3809 * v3805)
   t92 = (v3820 >> 0x3c)
   t93 = (v3829 >> 0x20)
   t94 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t95 = (v3845 ^ v3798)
   t96 = (v3838 ^ v3816)
   t97 = (v3854 * v3805)
   t98 = (v3861 ^ v3794)
   t99 = (v3872 ^ v3865)
  t100 = zext<?>(v3881)
  t101 = (v3874 | v3847)
  t102 = concat(extract<63:8>(v3913), ((v3918 == 1) ? 0x1 : 0x0))
  t103 = (v3924 ^ v3922)
  t104 = (v3926 * v3922)
  t105 = (v3937 >> 0x3c)
  t106 = (v3946 >> 0x20)
  t107 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
  t108 = (v3955 ^ v3933)
  t109 = (v3962 * v3922)
  t110 = concat(extract<63:8>(v3913), (((v3918 == 1) ? 0x1 : 0x0) & 0x1))
  t111 = (v3969 ^ v3794)
  t112 = concat(0x0, ((v3995 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4002)
  t114 = zext<?>(v4005)
  t115 = (v4026 ^ v4024)
  t116 = (v4028 * v4024)
  t117 = (v4039 >> 0x3c)
  t118 = (v4048 >> 0x20)
  t119 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
  t120 = (v4066 ^ v4064)
  t121 = (v4068 * v4064)
  t122 = (v4079 >> 0x3c)
  t123 = (v4088 >> 0x20)
  t124 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
  t125 = (v4057 ^ v4035)
  t126 = (v4104 * v4024)
  t127 = (v4097 ^ v4075)
  t128 = (v4115 * v4064)
  t129 = (v4122 ^ v4111)
  t130 = (v4133 ^ v4126)
  t131 = (v4144 ^ v4142)
  t132 = (v4146 * v4142)
  t133 = (v4157 >> 0x3c)
  t134 = (v4166 >> 0x20)
  t135 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
  t136 = (v4175 ^ v4153)
  t137 = (v4182 * v4142)
  t138 = (v4189 ^ v4111)
  t139 = (v4200 ^ v4193)
  t140 = (v4202 | v4135)
  t141 = concat(extract<63:8>(v4135), ((v4225 == 1) ? 0x1 : 0x0))
  t142 = (v4231 ^ v4229)
  t143 = (v4233 * v4229)
  t144 = (v4244 >> 0x3c)
  t145 = (v4253 >> 0x20)
  t146 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
  t147 = (v4262 ^ v4240)
  t148 = (v4269 * v4229)
  t149 = concat(extract<63:8>(v4135), 0x0)
  t150 = (v4276 ^ v4111)
  t151 = concat(0x0, ((v4304 == 1) ? 0x1 : 0x0))
  t152 = (v4376 | v3882)
  t153 = (v4397 | v4006)
  t154 = (v4399 | v4390)
  t155 = (v4424 * v4406)
  t156 = (v4430 + v4426)
  t157 = (v4440 * v2057)
  t158 = (v5107 ^ v5105)
  t159 = (v5109 * v5105)
  t160 = (v5120 >> 0x3c)
  t161 = (v5129 >> 0x20)
  t162 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t163 = (v5138 ^ v5116)
  t164 = (v5145 * v5105)
  t165 = (v5152 ^ v3076)
  t166 = (v5163 + v5156)
  t167 = (v5175 ^ v5173)
  t168 = (v5177 * v5173)
  t169 = (v5188 >> 0x3c)
  t170 = (v5197 >> 0x20)
  t171 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t172 = (v5206 ^ v5184)
  t173 = (v5213 * v5173)
  t174 = (v5220 ^ v3477)
  t175 = (v5165 * v3348)
  t176 = (v5235 - v5231)
  t177 = (v5245 + v5231)
  t178 = (v5257 - v5249)
  t179 = (v5267 + v5259)
  t180 = (v5279 ^ v5277)
  t181 = (v5281 * v5277)
  t182 = (v5292 >> 0x3c)
  t183 = (v5301 >> 0x20)
  t184 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
  t185 = (v5269 * v3882)
  t186 = (v5317 + v5249)
  t187 = (v5310 ^ v5288)
  t188 = (v5329 * v5277)
  t189 = (v5336 ^ v3794)
  t190 = (v5347 - v5321)
  t191 = (v5361 - v5321)
  t192 = (v5363 - v5357)
  t193 = (v5379 + v5371)
  t194 = (v2872 ^ v5389)
  t195 = (v5391 * v5389)
  t196 = (v5402 >> 0x3c)
  t197 = (v5411 >> 0x20)
  t198 = (v5413 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
  t199 = (v5420 ^ v5398)
  t200 = (v5427 * v5389)
  t201 = (v5434 ^ v4111)
  t202 = (v5381 * v5445)
  t203 = (v5357 + v5447)
  t204 = (v5451 + v5321)
  t205 = (v5438 - v5321)
  t206 = (v5461 - v5357)
  t207 = (v5469 - v5447)
  t208 = (v5485 - v5453)
  t209 = (v5507 + v5499)
  t210 = (v5453 + v4687)
  t211 = (v5533 + v5525)
  t212 = (v5602 * v5604)
  t213 = (v5610 + v5606)
  t214 = (v4700 - v5620)
  t215 = (v5641 * v5622)
  t216 = (v5612 * v5647)
  t217 = (v5647 - v5620)
  t218 = (v5653 - v5643)
  t219 = (v5622 - v5643)
  t220 = (v5643 + v5620)
  t221 = (v5677 + v5687)
  t222 = (v5669 - v5687)
  t223 = (v5707 | v5632)
  t224 = (v5699 * v5732)
  t225 = (v5739 + v5691)
  t226 = (v5620 - v5781)
  t227 = (v5796 + v5788)
  t228 = (v5798 * v5604)
  t229 = (v5812 + v5806)
  t230 = (v5723 | v5730)
  t231 = (v5850 * v5839)
  t232 = (v5858 + v4928)
  t233 = (v6037 - v6029)
  t234 = (v6039 + v6047)
  t235 = (v5634 * v6049)
  t236 = (v6063 - v6057)
  t237 = (v6071 + v6047)
  t238 = (v6049 - v6057)
  t239 = (v6093 - v6089)
  t240 = (v6101 * v5732)
  t241 = (v6057 + v6029)
  t242 = (v6113 + v6089)
  t243 = (v6129 + v6121)
  t244 = (v6131 + v6109)
  t245 = (v6158 + v5224)
  t246 = (v6160 * v6168)
  t247 = (v5340 - v6170)
  t248 = (v6182 + v6174)
  t249 = (v6184 * v5846)
  t250 = (v6192 + v6170)
  t251 = (v6204 - v6196)
  t252 = (v6196 + v4687)
  t253 = (v6222 + v6214)
  t254 = (v6257 * v6259)
  t255 = (v6265 * v6259)
  t256 = (v6271 + v6267)
  t257 = (v6267 - v6281)
  t258 = (v6293 + v6285)
  t259 = (v6295 * v6168)
  t260 = (v6285 - v6303)
  t261 = (v6315 + v6307)
  t262 = (v6307 - v6325)
  t263 = (v6337 + v6329)
  t264 = (v6339 * v5846)
  t265 = (v6329 - v6347)
  t266 = (v6359 + v6351)
  t267 = (v6381 + v6373)
  t268 = (v6261 + v4715)
  t269 = (v6395 + v6281)
  t270 = (v6403 + v6303)
  t271 = (v6411 + v6325)
  t272 = (v6419 + v6347)
  t273 = (v6451 + v6443)
  t274 = (v6453 + v5547)
  t275 = (v6611 * v6609)
  t276 = (v6617 >> 0x20)
  t277 = (v6626 >> 0x3c)
  t278 = (v6619 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
  t279 = (v6635 ^ v6613)
  t280 = (v6642 * v6609)
  t281 = (v6649 ^ v6553)
  t282 = concat(extract<63:8>(v6547), 0x0)
  t283 = (v6664 * v6653)
  t284 = (v6670 ^ v6553)
  t285 = (v6672 ^ v6666)
  t286 = (v6686 * v6653)
  t287 = (v6692 - v6688)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v3076)
  t373 = extract<55:48>(v3076)
  t374 = extract<47:40>(v3076)
  t375 = extract<39:32>(v3076)
  t376 = extract<31:24>(v3076)
  t377 = extract<23:16>(v3076)
  t378 = extract<15:8>(v3076)
  t379 = (v3326 - v3333)
  t380 = (extract<31:0>(v3345) & extract<31:0>(v3273))
  t381 = extract<63:56>(v3348)
  t382 = extract<55:48>(v3348)
  t383 = extract<47:40>(v3348)
  t384 = extract<39:32>(v3348)
  t385 = extract<31:24>(v3347)
  t386 = extract<23:16>(v3347)
  t387 = extract<15:8>(v3347)
  t388 = extract<63:56>(v3366)
  t389 = extract<55:48>(v3366)
  t390 = extract<47:40>(v3366)
  t391 = extract<39:32>(v3366)
  t392 = extract<31:24>(v3366)
  t393 = extract<23:16>(v3366)
  t394 = extract<15:8>(v3366)
  t395 = (extract<31:0>(v3694) & 0x1)
  t396 = extract<63:56>(v3882)
  t397 = extract<55:48>(v3882)
  t398 = extract<47:40>(v3882)
  t399 = extract<39:32>(v3882)
  t400 = extract<31:24>(v3881)
  t401 = extract<23:16>(v3881)
  t402 = extract<15:8>(v3881)
  t403 = (v3980 - v3987)
  t404 = (((v3918 == 1) ? 0x1 : 0x0) & 0x1)
  t405 = zext<?>(v4001)
  t406 = (extract<31:0>(v3999) & v4002)
  t407 = extract<63:56>(v4006)
  t408 = extract<55:48>(v4006)
  t409 = extract<47:40>(v4006)
  t410 = extract<39:32>(v4006)
  t411 = extract<31:24>(v4005)
  t412 = extract<23:16>(v4005)
  t413 = extract<15:8>(v4005)
  t414 = (v4289 - v4296)
  t415 = extract<63:56>(v4406)
  t416 = extract<55:48>(v4406)
  t417 = extract<47:40>(v4406)
  t418 = extract<39:32>(v4406)
  t419 = extract<31:24>(v4406)
  t420 = extract<23:16>(v4406)
  t421 = extract<15:8>(v4406)
  t422 = extract<63:56>(v4569)
  t423 = extract<55:48>(v4569)
  t424 = extract<47:40>(v4569)
  t425 = extract<39:32>(v4569)
  t426 = extract<31:24>(v4569)
  t427 = extract<23:16>(v4569)
  t428 = extract<15:8>(v4569)
  t429 = extract<63:56>(v4702)
  t430 = extract<55:48>(v4702)
  t431 = extract<47:40>(v4702)
  t432 = extract<39:32>(v4702)
  t433 = extract<31:24>(v4702)
  t434 = extract<23:16>(v4702)
  t435 = extract<15:8>(v4702)
  t436 = extract<63:56>(v4728)
  t437 = extract<55:48>(v4728)
  t438 = extract<47:40>(v4728)
  t439 = extract<39:32>(v4728)
  t440 = extract<31:24>(v4728)
  t441 = extract<23:16>(v4728)
  t442 = extract<15:8>(v4728)
  t443 = extract<63:56>(v4767)
  t444 = extract<55:48>(v4767)
  t445 = extract<47:40>(v4767)
  t446 = extract<39:32>(v4767)
  t447 = extract<31:24>(v4767)
  t448 = extract<23:16>(v4767)
  t449 = extract<15:8>(v4767)
  t450 = extract<63:56>(v5547)
  t451 = extract<55:48>(v5547)
  t452 = extract<47:40>(v5547)
  t453 = extract<39:32>(v5547)
  t454 = extract<31:24>(v5547)
  t455 = extract<23:16>(v5547)
  t456 = extract<15:8>(v5547)
  t457 = extract<63:56>(v5753)
  t458 = extract<55:48>(v5753)
  t459 = extract<47:40>(v5753)
  t460 = extract<39:32>(v5753)
  t461 = extract<31:24>(v5753)
  t462 = extract<23:16>(v5753)
  t463 = extract<15:8>(v5753)
  t464 = extract<63:56>(v5743)
  t465 = extract<55:48>(v5743)
  t466 = extract<47:40>(v5743)
  t467 = extract<39:32>(v5743)
  t468 = extract<31:24>(v5743)
  t469 = extract<23:16>(v5743)
  t470 = extract<15:8>(v5743)
  t471 = extract<63:56>(v5820)
  t472 = extract<55:48>(v5820)
  t473 = extract<47:40>(v5820)
  t474 = extract<39:32>(v5820)
  t475 = extract<31:24>(v5820)
  t476 = extract<23:16>(v5820)
  t477 = extract<15:8>(v5820)
  t478 = extract<63:56>(v5862)
  t479 = extract<55:48>(v5862)
  t480 = extract<47:40>(v5862)
  t481 = extract<39:32>(v5862)
  t482 = extract<31:24>(v5862)
  t483 = extract<23:16>(v5862)
  t484 = extract<15:8>(v5862)
  t485 = extract<63:56>(v5649)
  t486 = extract<55:48>(v5649)
  t487 = extract<47:40>(v5649)
  t488 = extract<39:32>(v5649)
  t489 = extract<31:24>(v5649)
  t490 = extract<23:16>(v5649)
  t491 = extract<15:8>(v5649)
  t492 = extract<63:56>(v5892)
  t493 = extract<55:48>(v5892)
  t494 = extract<47:40>(v5892)
  t495 = extract<39:32>(v5892)
  t496 = extract<31:24>(v5892)
  t497 = extract<23:16>(v5892)
  t498 = extract<15:8>(v5892)
  t499 = extract<63:56>(v6139)
  t500 = extract<55:48>(v6139)
  t501 = extract<47:40>(v6139)
  t502 = extract<39:32>(v6139)
  t503 = extract<31:24>(v6139)
  t504 = extract<23:16>(v6139)
  t505 = extract<15:8>(v6139)
  t506 = extract<63:56>(v6238)
  t507 = extract<55:48>(v6238)
  t508 = extract<47:40>(v6238)
  t509 = extract<39:32>(v6238)
  t510 = extract<31:24>(v6238)
  t511 = extract<23:16>(v6238)
  t512 = extract<15:8>(v6238)
  t513 = extract<63:56>(v6517)
  t514 = extract<55:48>(v6517)
  t515 = extract<47:40>(v6517)
  t516 = extract<39:32>(v6517)
  t517 = extract<31:24>(v6517)
  t518 = extract<23:16>(v6517)
  t519 = extract<15:8>(v6517)
  t520 = extract<63:56>(v6547)
  t521 = extract<55:48>(v6547)
  t522 = extract<47:40>(v6547)
  t523 = extract<39:32>(v6547)
  t524 = extract<31:24>(v6547)
  t525 = extract<23:16>(v6547)
  t526 = extract<15:8>(v6547)
  t527 = extract<7:0>(v6688)
  t528 = (0x2 * extract<7:0>(v6688))
  t529 = (0x3 * extract<7:0>(v6688))
  t530 = (0x4 * extract<7:0>(v6688))
  t531 = (0x5 * extract<7:0>(v6688))
  t532 = (0x6 * extract<7:0>(v6688))
  t533 = (0x7 * extract<7:0>(v6688))
  t534 = (0x8 * extract<7:0>(v6688))
  t535 = (0x9 * extract<7:0>(v6688))
  t536 = (0xa * extract<7:0>(v6688))
  t537 = (0xb * extract<7:0>(v6688))
  t538 = (0xc * extract<7:0>(v6688))
  t539 = (0xd * extract<7:0>(v6688))
  t540 = (0xe * extract<7:0>(v6688))
  t541 = (0xf * extract<7:0>(v6688))
  t542 = (0x10 * extract<7:0>(v6688))
  t543 = (0x11 * extract<7:0>(v6688))
  t544 = (0x12 * extract<7:0>(v6688))
  t545 = (0x13 * extract<7:0>(v6688))
  t546 = (0x14 * extract<7:0>(v6688))
  t547 = (0x15 * extract<7:0>(v6688))
  t548 = (0x16 * extract<7:0>(v6688))
  t549 = (0x17 * extract<7:0>(v6688))
  t550 = (0x18 * extract<7:0>(v6688))
  t551 = (0x19 * extract<7:0>(v6688))
  t552 = (0x1a * extract<7:0>(v6688))
  t553 = (0x1b * extract<7:0>(v6688))
  t554 = (0x1c * extract<7:0>(v6688))
  t555 = (0x1d * extract<7:0>(v6688))
  t556 = (0x1e * extract<7:0>(v6688))
  t557 = (0x1f * extract<7:0>(v6688))
  t558 = (0x20 * extract<7:0>(v6688))
  t559 = (0x21 * extract<7:0>(v6688))
  t560 = (0x22 * extract<7:0>(v6688))
  t561 = (0x23 * extract<7:0>(v6688))
  t562 = (0x24 * extract<7:0>(v6688))
  t563 = (0x25 * extract<7:0>(v6688))
  t564 = (0x26 * extract<7:0>(v6688))
  t565 = (0x27 * extract<7:0>(v6688))
  t566 = (0x28 * extract<7:0>(v6688))
  t567 = (0x29 * extract<7:0>(v6688))
  t568 = (0x2a * extract<7:0>(v6688))
  t569 = (0x2b * extract<7:0>(v6688))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fcdb14: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406f1e87: mov rbp, rsp
    rbp = v2770;

    // 0x1406f1e91: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1406f1ea0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1406f1ee4: mov r14, rax
    r14 = v2868;

    // 0x1406f1ee7: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1406f1f19: mov r8, rax
    r8 = v2921;

    // 0x1406f1f3a: mov rdi, rsi
    rdi = v2947;

    // 0x1406f1f4e: imul rax, r8
    rax = v2978;

    // 0x1406f1f65: mov rdx, rax
    rdx = v2986;

    // 0x1406f1f72: mov r8, r15
    r8 = v2872;

    // 0x1406f1f75: xor r8, rdi
    r8 = t1;

    // 0x1406f1f78: imul r8, rdi
    r8 = t2;

    // 0x1406f1f7c: mov rcx, r8
    rcx = v3028;

    // 0x1406f1f7f: shr rcx, 0x3c
    rcx = t3;

    // 0x1406f1f83: mov rax, r8
    rax = v3028;

    // 0x1406f1f86: shr rax, 0x20
    rax = t4;

    // 0x1406f1f8a: shr rax, cl
    rax = t5;

    // 0x1406f1f9a: mov r11, rcx
    r11 = v3059;

    // 0x1406f1f9d: xor rax, r8
    rax = t6;

    // 0x1406f1fa0: imul rax, rdi
    rax = t7;

    // 0x1406f1fae: mov r8, r15
    r8 = v2872;

    // 0x1406f1fb1: xor r8, rdi
    r8 = t8;

    // 0x1406f1fb4: imul r8, rdi
    r8 = t9;

    // 0x1406f1fb8: mov rcx, r8
    rcx = v3091;

    // 0x1406f1fbb: shr rcx, 0x3c
    rcx = t10;

    // 0x1406f1fbf: mov rsi, r8
    rsi = v3091;

    // 0x1406f1fc2: shr rsi, 0x20
    rsi = t11;

    // 0x1406f1fc6: shr rsi, cl
    rsi = t12;

    // 0x1406f1fc9: xor rsi, r8
    rsi = t13;

    // 0x1406f1fcc: imul rsi, rdi
    rsi = t14;

    // 0x1406f1fd0: xor rsi, rax
    rsi = t15;

    // 0x1406f1fdd: mov r8, r15
    r8 = v2872;

    // 0x1406f1fe0: xor r8, rdi
    r8 = t16;

    // 0x1406f1fe3: imul r8, rdi
    r8 = t17;

    // 0x1406f1fe7: mov rcx, r8
    rcx = v3149;

    // 0x1406f1fea: shr rcx, 0x3c
    rcx = t18;

    // 0x1406f1fee: mov r9, r8
    r9 = v3149;

    // 0x1406f1ff1: shr r9, 0x20
    r9 = t19;

    // 0x1406f1ff5: shr r9, cl
    r9 = t20;

    // 0x1406f2002: xor rcx, rsi
    rcx = t21;

    // 0x1406f2005: xor r9, r8
    r9 = t22;

    // 0x1406f2008: imul r9, rdi
    r9 = t23;

    // 0x1406f200c: xor r9, rax
    r9 = t24;

    // 0x1406f201d: xor rdi, r9
    rdi = t25;

    // 0x1406f2031: or rdi, rcx
    rdi = t26;

    // 0x1406f2034: sete sil
    rsi = t27;

    // 0x1406f2042: mov r8, r15
    r8 = v2872;

    // 0x1406f2045: xor r8, rdi
    r8 = t28;

    // 0x1406f2048: imul r8, rdi
    r8 = t29;

    // 0x1406f204c: mov rcx, r8
    rcx = v3286;

    // 0x1406f204f: shr rcx, 0x3c
    rcx = t30;

    // 0x1406f2053: mov r9, r8
    r9 = v3286;

    // 0x1406f2056: shr r9, 0x20
    r9 = t31;

    // 0x1406f205a: shr r9, cl
    r9 = t32;

    // 0x1406f205d: xor r9, r8
    r9 = t33;

    // 0x1406f2060: imul r9, rdi
    r9 = t34;

    // 0x1406f2064: xor r9, rax
    r9 = t35;

    // 0x1406f2079: sete al
    rax = t36;

    // 0x1406f207c: and eax, esi
    rax = t37;

    // 0x1406f2082: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1406f2094: mov r8, rax
    r8 = v3366;

    // 0x1406f2097: xor r8, rsi
    r8 = t38;

    // 0x1406f209a: imul r8, rsi
    r8 = t39;

    // 0x1406f209e: mov rcx, r8
    rcx = v3379;

    // 0x1406f20a1: shr rcx, 0x3c
    rcx = t40;

    // 0x1406f20a5: mov rdi, r8
    rdi = v3379;

    // 0x1406f20a8: shr rdi, 0x20
    rdi = t41;

    // 0x1406f20ac: shr rdi, cl
    rdi = t42;

    // 0x1406f20b9: mov r10, rax
    r10 = v3366;

    // 0x1406f20bc: xor r10, r9
    r10 = t43;

    // 0x1406f20bf: imul r10, r9
    r10 = t44;

    // 0x1406f20c3: mov rcx, r10
    rcx = v3419;

    // 0x1406f20c6: shr rcx, 0x3c
    rcx = t45;

    // 0x1406f20ce: mov r12, r10
    r12 = v3419;

    // 0x1406f20d1: shr r12, 0x20
    r12 = t46;

    // 0x1406f20d5: shr r12, cl
    r12 = t47;

    // 0x1406f20d8: xor rdi, r8
    rdi = t48;

    // 0x1406f20db: imul rdi, rsi
    rdi = t49;

    // 0x1406f20df: xor r12, r10
    r12 = t50;

    // 0x1406f20e2: imul r12, r9
    r12 = t51;

    // 0x1406f20e6: xor rdi, r12
    rdi = t52;

    // 0x1406f20f3: xor rsi, rdi
    rsi = t53;

    // 0x1406f2107: mov r8, rax
    r8 = v3366;

    // 0x1406f210a: xor r8, rdi
    r8 = t54;

    // 0x1406f210d: imul r8, rdi
    r8 = t55;

    // 0x1406f2111: mov rcx, r8
    rcx = v3519;

    // 0x1406f2114: shr rcx, 0x3c
    rcx = t56;

    // 0x1406f2118: mov r9, r8
    r9 = v3519;

    // 0x1406f211b: shr r9, 0x20
    r9 = t57;

    // 0x1406f211f: shr r9, cl
    r9 = t58;

    // 0x1406f2122: xor r9, r8
    r9 = t59;

    // 0x1406f2125: imul r9, rdi
    r9 = t60;

    // 0x1406f2129: xor r9, r12
    r9 = t61;

    // 0x1406f2136: xor rdi, r9
    rdi = t62;

    // 0x1406f2143: mov r9, rax
    r9 = v3366;

    // 0x1406f2146: xor r9, r8
    r9 = t63;

    // 0x1406f2149: imul r9, r8
    r9 = t64;

    // 0x1406f214d: mov rcx, r9
    rcx = v3586;

    // 0x1406f2150: shr rcx, 0x3c
    rcx = t65;

    // 0x1406f2154: mov r10, r9
    r10 = v3586;

    // 0x1406f2157: shr r10, 0x20
    r10 = t66;

    // 0x1406f215b: shr r10, cl
    r10 = t67;

    // 0x1406f215e: or rdi, rsi
    rdi = t68;

    // 0x1406f2161: xor r10, r9
    r10 = t69;

    // 0x1406f2164: imul r10, r8
    r10 = t70;

    // 0x1406f2168: xor r10, r12
    r10 = t71;

    // 0x1406f2175: xor rcx, r10
    rcx = t72;

    // 0x1406f2188: or rcx, rdi
    rcx = t73;

    // 0x1406f218b: sete al
    rax = t74;

    // 0x1406f2198: mov r8, r15
    r8 = v2872;

    // 0x1406f219b: xor r8, rdi
    r8 = t75;

    // 0x1406f219e: imul r8, rdi
    r8 = t76;

    // 0x1406f21a2: mov rcx, r8
    rcx = v3707;

    // 0x1406f21a5: shr rcx, 0x3c
    rcx = t77;

    // 0x1406f21a9: mov rsi, r8
    rsi = v3707;

    // 0x1406f21ac: shr rsi, 0x20
    rsi = t78;

    // 0x1406f21b0: shr rsi, cl
    rsi = t79;

    // 0x1406f21b3: xor rsi, r8
    rsi = t80;

    // 0x1406f21c0: mov r9, r15
    r9 = v2872;

    // 0x1406f21c3: xor r9, r8
    r9 = t81;

    // 0x1406f21c6: imul r9, r8
    r9 = t82;

    // 0x1406f21ca: mov rcx, r9
    rcx = v3754;

    // 0x1406f21cd: shr rcx, 0x3c
    rcx = t83;

    // 0x1406f21d1: mov r11, r9
    r11 = v3754;

    // 0x1406f21d4: shr r11, 0x20
    r11 = t84;

    // 0x1406f21d8: shr r11, cl
    r11 = t85;

    // 0x1406f21db: imul rsi, rdi
    rsi = t86;

    // 0x1406f21df: xor r11, r9
    r11 = t87;

    // 0x1406f21e2: imul r11, r8
    r11 = t88;

    // 0x1406f21e6: xor rsi, r11
    rsi = t89;

    // 0x1406f21f3: mov r8, r15
    r8 = v2872;

    // 0x1406f21f6: xor r8, rdi
    r8 = t90;

    // 0x1406f21f9: imul r8, rdi
    r8 = t91;

    // 0x1406f21fd: mov rcx, r8
    rcx = v3816;

    // 0x1406f2200: shr rcx, 0x3c
    rcx = t92;

    // 0x1406f2204: mov r9, r8
    r9 = v3816;

    // 0x1406f2207: shr r9, 0x20
    r9 = t93;

    // 0x1406f220b: shr r9, cl
    r9 = t94;

    // 0x1406f2218: xor rcx, rsi
    rcx = t95;

    // 0x1406f221b: xor r9, r8
    r9 = t96;

    // 0x1406f221e: imul r9, rdi
    r9 = t97;

    // 0x1406f2222: xor r9, r11
    r9 = t98;

    // 0x1406f222f: xor rsi, r9
    rsi = t99;

    // 0x1406f2232: and eax, r14d
    rax = t100;

    // 0x1406f223c: mov r14, r13
    r14 = v2805;

    // 0x1406f223f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2921;

    // 0x1406f2245: or rsi, rcx
    rsi = t101;

    // 0x1406f2248: sete sil
    rsi = t102;

    // 0x1406f2256: mov r8, r15
    r8 = v2872;

    // 0x1406f2259: xor r8, rdi
    r8 = t103;

    // 0x1406f225c: imul r8, rdi
    r8 = t104;

    // 0x1406f2260: mov rcx, r8
    rcx = v3933;

    // 0x1406f2263: shr rcx, 0x3c
    rcx = t105;

    // 0x1406f2267: mov r9, r8
    r9 = v3933;

    // 0x1406f226a: shr r9, 0x20
    r9 = t106;

    // 0x1406f226e: shr r9, cl
    r9 = t107;

    // 0x1406f2271: xor r9, r8
    r9 = t108;

    // 0x1406f2274: imul r9, rdi
    r9 = t109;

    // 0x1406f2278: and sil, dl
    rsi = t110;

    // 0x1406f227b: xor r9, r11
    r9 = t111;

    // 0x1406f2290: sete dl
    rdx = t112;

    // 0x1406f2293: movzx ecx, sil
    rcx = t113;

    // 0x1406f2297: and edx, ecx
    rdx = t114;

    // 0x1406f22aa: mov rdi, r15
    rdi = v2872;

    // 0x1406f22ad: xor rdi, rsi
    rdi = t115;

    // 0x1406f22b0: imul rdi, rsi
    rdi = t116;

    // 0x1406f22b4: mov rcx, rdi
    rcx = v4035;

    // 0x1406f22b7: shr rcx, 0x3c
    rcx = t117;

    // 0x1406f22bb: mov rbx, rdi
    rbx = v4035;

    // 0x1406f22be: shr rbx, 0x20
    rbx = t118;

    // 0x1406f22c2: shr rbx, cl
    rbx = t119;

    // 0x1406f22cf: mov r10, r15
    r10 = v2872;

    // 0x1406f22d2: xor r10, r9
    r10 = t120;

    // 0x1406f22d5: imul r10, r9
    r10 = t121;

    // 0x1406f22d9: mov rcx, r10
    rcx = v4075;

    // 0x1406f22dc: shr rcx, 0x3c
    rcx = t122;

    // 0x1406f22e0: mov r13, r10
    r13 = v4075;

    // 0x1406f22e3: shr r13, 0x20
    r13 = t123;

    // 0x1406f22e7: shr r13, cl
    r13 = t124;

    // 0x1406f22ea: xor rbx, rdi
    rbx = t125;

    // 0x1406f22ed: imul rbx, rsi
    rbx = t126;

    // 0x1406f22f1: xor r13, r10
    r13 = t127;

    // 0x1406f22f4: imul r13, r9
    r13 = t128;

    // 0x1406f22f8: xor r13, rbx
    r13 = t129;

    // 0x1406f2305: xor rdi, r13
    rdi = t130;

    // 0x1406f2312: mov r9, r15
    r9 = v2872;

    // 0x1406f2315: xor r9, rsi
    r9 = t131;

    // 0x1406f2318: imul r9, rsi
    r9 = t132;

    // 0x1406f231c: mov rcx, r9
    rcx = v4153;

    // 0x1406f231f: shr rcx, 0x3c
    rcx = t133;

    // 0x1406f2323: mov r10, r9
    r10 = v4153;

    // 0x1406f2326: shr r10, 0x20
    r10 = t134;

    // 0x1406f232a: shr r10, cl
    r10 = t135;

    // 0x1406f232d: xor r10, r9
    r10 = t136;

    // 0x1406f2330: imul r10, rsi
    r10 = t137;

    // 0x1406f2334: xor r10, rbx
    r10 = t138;

    // 0x1406f2341: xor rcx, r10
    rcx = t139;

    // 0x1406f2344: mov r8, qword ptr [rbp - 0x18]
    r8 = v2891;

    // 0x1406f234e: or rcx, rdi
    rcx = t140;

    // 0x1406f2351: sete dil
    rdi = t141;

    // 0x1406f235f: mov r10, r15
    r10 = v2872;

    // 0x1406f2362: xor r10, r9
    r10 = t142;

    // 0x1406f2365: imul r10, r9
    r10 = t143;

    // 0x1406f2369: mov rcx, r10
    rcx = v4240;

    // 0x1406f236c: shr rcx, 0x3c
    rcx = t144;

    // 0x1406f2370: mov r13, r10
    r13 = v4240;

    // 0x1406f2373: shr r13, 0x20
    r13 = t145;

    // 0x1406f2377: shr r13, cl
    r13 = t146;

    // 0x1406f237a: xor r13, r10
    r13 = t147;

    // 0x1406f237d: imul r13, r9
    r13 = t148;

    // 0x1406f2381: and dil, r8b
    rdi = t149;

    // 0x1406f2384: mov r10, r8
    r10 = v4209;

    // 0x1406f2387: xor r13, rbx
    r13 = t150;

    // 0x1406f239d: sete r8b
    r8 = t151;

    // 0x1406f23b7: or r8, rcx
    r8 = v4330;

    // 0x1406f23c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3662;

    // 0x1406f23cf: or rcx, qword ptr [rbp - 0x30]
    rcx = t152;

    // 0x1406f23d3: or rcx, r8
    rcx = v4383;

    // 0x1406f23d6: mov rax, qword ptr [rbp - 0x70]
    rax = v3348;

    // 0x1406f23da: or rax, rdx
    rax = t153;

    // 0x1406f23dd: or rax, rcx
    rax = t154;

    // 0x1406f23f1: imul rcx, rax
    rcx = t155;

    // 0x1406f23ff: add rax, rcx
    rax = t156;

    // 0x1406f2402: mov rdi, rax
    rdi = v4432;

    // 0x1406f2416: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2947;

    // 0x1406f242a: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4474;

    // 0x1406f244f: imul r13, qword ptr [rbp - 0x10]
    r13 = v4513;

    // 0x1406f2457: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x1406f245b: mov r8, qword ptr [r9 + 0xf0]
    r8 = v2406;

    // 0x1406f2462: mov rsi, r8
    rsi = v4535;

    // 0x1406f2473: mov rax, rsi
    rax = v4539;

    // 0x1406f2479: mov rcx, rax
    rcx = v4550;

    // 0x1406f2484: imul rdi, qword ptr [r9 + 0x120]
    rdi = t157;

    // 0x1406f24a4: mov rax, r8
    rax = v4535;

    // 0x1406f24d8: add rax, rcx
    rax = v4555;

    // 0x1406f24dd: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1406f24e4: mov r14, qword ptr [r9 + 8]
    r14 = v2048;

    // 0x1406f24e8: mov rsi, qword ptr [r9 + 0x50]
    rsi = v2054;

    // 0x1406f24f3: mov r8, qword ptr [r9 + 0xc0]
    r8 = v2390;

    // 0x1406f24fe: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x1406f2528: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x1406f2536: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3225;

    // 0x1406f253a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3244;

    // 0x1406f2553: add rsi, rsi
    rsi = v4799;

    // 0x1406f2560: lea rcx, [rax + r9]
    rcx = v4814;

    // 0x1406f2564: mov rdi, rcx
    rdi = v4816;

    // 0x1406f2567: sub rcx, rsi
    rcx = v4816;

    // 0x1406f256d: mov rsi, rax
    rsi = v4671;

    // 0x1406f25b1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3902;

    // 0x1406f25cb: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4964;

    // 0x1406f25d3: mov rax, qword ptr [rbp - 0x38]
    rax = v4640;

    // 0x1406f25dc: mov rax, r10
    rax = v4784;

    // 0x1406f2637: mov rdx, r15
    rdx = v2872;

    // 0x1406f263a: xor rdx, rax
    rdx = t158;

    // 0x1406f263d: imul rdx, rax
    rdx = t159;

    // 0x1406f2641: mov rcx, rdx
    rcx = v5116;

    // 0x1406f2644: shr rcx, 0x3c
    rcx = t160;

    // 0x1406f2648: mov rdi, rdx
    rdi = v5116;

    // 0x1406f264b: shr rdi, 0x20
    rdi = t161;

    // 0x1406f264f: shr rdi, cl
    rdi = t162;

    // 0x1406f2652: xor rdi, rdx
    rdi = t163;

    // 0x1406f2655: imul rdi, rax
    rdi = t164;

    // 0x1406f2659: xor rdi, qword ptr [rbp - 0x58]
    rdi = t165;

    // 0x1406f2667: add r13, rdi
    r13 = t166;

    // 0x1406f2674: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3366;

    // 0x1406f267b: xor rdi, rax
    rdi = t167;

    // 0x1406f267e: imul rdi, rax
    rdi = t168;

    // 0x1406f2682: mov rcx, rdi
    rcx = v5184;

    // 0x1406f2685: shr rcx, 0x3c
    rcx = t169;

    // 0x1406f2689: mov r10, rdi
    r10 = v5184;

    // 0x1406f268c: shr r10, 0x20
    r10 = t170;

    // 0x1406f2690: shr r10, cl
    r10 = t171;

    // 0x1406f2693: xor r10, rdi
    r10 = t172;

    // 0x1406f2696: imul r10, rax
    r10 = t173;

    // 0x1406f269a: xor r10, r12
    r10 = t174;

    // 0x1406f269d: imul r13, qword ptr [rbp - 0x70]
    r13 = t175;

    // 0x1406f26ac: sub rax, r13
    rax = t176;

    // 0x1406f26af: imul rax, qword ptr [rbp - 0x68]
    rax = v5237;

    // 0x1406f26b4: add rax, r13
    rax = t177;

    // 0x1406f26b7: mov rcx, r10
    rcx = v5224;

    // 0x1406f26ba: sub rcx, rax
    rcx = t178;

    // 0x1406f26c7: add r13, rcx
    r13 = t179;

    // 0x1406f26d4: mov r9, r15
    r9 = v2872;

    // 0x1406f26d7: xor r9, rdi
    r9 = t180;

    // 0x1406f26da: imul r9, rdi
    r9 = t181;

    // 0x1406f26de: mov rcx, r9
    rcx = v5288;

    // 0x1406f26e1: shr rcx, 0x3c
    rcx = t182;

    // 0x1406f26e5: mov r12, r9
    r12 = v5288;

    // 0x1406f26e8: shr r12, 0x20
    r12 = t183;

    // 0x1406f26ec: shr r12, cl
    r12 = t184;

    // 0x1406f26ef: imul r13, qword ptr [rbp - 0x30]
    r13 = t185;

    // 0x1406f26f4: add r13, rax
    r13 = t186;

    // 0x1406f26f7: xor r12, r9
    r12 = t187;

    // 0x1406f26fa: imul r12, rdi
    r12 = t188;

    // 0x1406f26fe: xor r12, r11
    r12 = t189;

    // 0x1406f270b: sub r11, r13
    r11 = t190;

    // 0x1406f270e: imul r11, qword ptr [rbp - 0x60]
    r11 = v5349;

    // 0x1406f2713: mov rcx, r12
    rcx = v5340;

    // 0x1406f2716: sub rcx, r13
    rcx = t191;

    // 0x1406f2719: sub rcx, r11
    rcx = t192;

    // 0x1406f2726: add rax, rcx
    rax = t193;

    // 0x1406f2733: xor r15, rdi
    r15 = t194;

    // 0x1406f2736: imul r15, rdi
    r15 = t195;

    // 0x1406f273a: mov rcx, r15
    rcx = v5398;

    // 0x1406f273d: shr rcx, 0x3c
    rcx = t196;

    // 0x1406f2741: mov r9, r15
    r9 = v5398;

    // 0x1406f2744: shr r9, 0x20
    r9 = t197;

    // 0x1406f2748: shr r9, cl
    r9 = t198;

    // 0x1406f274b: xor r9, r15
    r9 = t199;

    // 0x1406f274e: imul r9, rdi
    r9 = t200;

    // 0x1406f2752: xor r9, rbx
    r9 = t201;

    // 0x1406f2755: mov r8, qword ptr [rbp - 0x90]
    r8 = v4006;

    // 0x1406f275c: imul rax, r8
    rax = t202;

    // 0x1406f2760: lea rdi, [r11 + rax]
    rdi = t203;

    // 0x1406f2764: add rdi, r13
    rdi = t204;

    // 0x1406f2767: sub r9, r13
    r9 = t205;

    // 0x1406f276a: sub r9, r11
    r9 = t206;

    // 0x1406f276d: sub r9, rax
    r9 = t207;

    // 0x1406f277a: sub rax, rdi
    rax = t208;

    // 0x1406f2785: sub r9, rax
    r9 = v5477;

    // 0x1406f2792: add r11, r9
    r11 = t209;

    // 0x1406f2795: add rdi, qword ptr [rbp - 0x20]
    rdi = t210;

    // 0x1406f2799: add rdi, rax
    rdi = v5517;

    // 0x1406f27a6: add rax, rdi
    rax = t211;

    // 0x1406f27ae: add rax, r11
    rax = v5535;

    // 0x1406f27b5: mov rax, qword ptr [rbp - 0x28]
    rax = v3902;

    // 0x1406f27c7: or r15, qword ptr [rbp - 0xe8]
    r15 = v2838;

    // 0x1406f27d8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4406;

    // 0x1406f27df: imul r9, rdi
    r9 = t212;

    // 0x1406f27ed: add rdx, r9
    rdx = t213;

    // 0x1406f27f0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4702;

    // 0x1406f27f7: sub r14, rcx
    r14 = t214;

    // 0x1406f27fa: mov r11, r15
    r11 = v5595;

    // 0x1406f27fd: mov r13, qword ptr [rbp - 0x30]
    r13 = v3882;

    // 0x1406f2801: or r11, r13
    r11 = v5632;

    // 0x1406f2804: mov r9, r11
    r9 = v5634;

    // 0x1406f2807: imul r9, r14
    r9 = t215;

    // 0x1406f280b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4728;

    // 0x1406f2812: imul rdx, rbx
    rdx = t216;

    // 0x1406f2816: sub rbx, rcx
    rbx = t217;

    // 0x1406f2819: sub rbx, r9
    rbx = t218;

    // 0x1406f281c: sub r14, r9
    r14 = t219;

    // 0x1406f281f: add r9, rcx
    r9 = t220;

    // 0x1406f2822: mov rax, qword ptr [rbp - 0x60]
    rax = v4361;

    // 0x1406f2826: imul rbx, rax
    rbx = v5661;

    // 0x1406f282a: add r9, rbx
    r9 = t221;

    // 0x1406f282d: sub r14, rbx
    r14 = t222;

    // 0x1406f2830: or r15, rax
    r15 = v5685;

    // 0x1406f2833: or r15, r13
    r15 = t223;

    // 0x1406f2836: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4343;

    // 0x1406f283d: or r15, r13
    r15 = v5714;

    // 0x1406f2840: mov rax, r8
    rax = v5445;

    // 0x1406f2843: or r13, r8
    r13 = v5445;

    // 0x1406f2846: imul r14, r13
    r14 = t224;

    // 0x1406f284a: add r14, r9
    r14 = t225;

    // 0x1406f284d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x1406f2851: mov r9, qword ptr [rbp - 0x10]
    r9 = v5547;

    // 0x1406f285c: mov r14, r8
    r14 = v5751;

    // 0x1406f286d: sub rcx, r8
    rcx = t226;

    // 0x1406f287a: add r9, rcx
    r9 = t227;

    // 0x1406f287d: imul r9, rdi
    r9 = t228;

    // 0x1406f288e: add rbx, r9
    rbx = t229;

    // 0x1406f2895: or r15, rax
    r15 = t230;

    // 0x1406f2898: mov rbx, rax
    rbx = v5730;

    // 0x1406f289b: mov rax, qword ptr [rbp - 0xb8]
    rax = v4535;

    // 0x1406f28a5: imul rax, r15
    rax = t231;

    // 0x1406f28a9: add rax, rsi
    rax = t232;

    // 0x1406f28ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v4569;

    // 0x1406f28c8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4754;

    // 0x1406f28dd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4741;

    // 0x1406f28f7: mov rdx, rcx
    rdx = v5937;

    // 0x1406f28fa: mov rax, qword ptr [rbp - 0x58]
    rax = v5575;

    // 0x1406f2907: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4312;

    // 0x1406f290b: or rax, rcx
    rax = v5958;

    // 0x1406f290e: imul rdx, rax
    rdx = v5945;

    // 0x1406f2912: imul rax, rsi
    rax = v5929;

    // 0x1406f2941: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4767;

    // 0x1406f2948: sub rdx, rax
    rdx = t233;

    // 0x1406f2955: add rdx, rsi
    rdx = t234;

    // 0x1406f2958: imul r11, rdx
    r11 = t235;

    // 0x1406f295c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4784;

    // 0x1406f2963: sub rdi, r11
    rdi = t236;

    // 0x1406f2966: add rdi, rsi
    rdi = t237;

    // 0x1406f2969: mov r9, qword ptr [rbp - 0x60]
    r9 = v4361;

    // 0x1406f296d: imul rdi, r9
    rdi = v6079;

    // 0x1406f2971: sub rdx, r11
    rdx = t238;

    // 0x1406f2974: sub rdx, rdi
    rdx = t239;

    // 0x1406f2977: imul rdx, r13
    rdx = t240;

    // 0x1406f297b: add r11, rax
    r11 = t241;

    // 0x1406f297e: add r11, rdi
    r11 = t242;

    // 0x1406f298b: add rax, r11
    rax = t243;

    // 0x1406f298e: add rax, rdx
    rax = t244;

    // 0x1406f29a2: add rax, r10
    rax = t245;

    // 0x1406f29a5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3882;

    // 0x1406f29a9: imul rax, r8
    rax = t246;

    // 0x1406f29ad: sub r12, rax
    r12 = t247;

    // 0x1406f29ba: add rdx, r12
    rdx = t248;

    // 0x1406f29bd: imul rdx, rbx
    rdx = t249;

    // 0x1406f29c1: add rdx, rax
    rdx = t250;

    // 0x1406f29ce: sub rax, rdx
    rax = t251;

    // 0x1406f29d1: add rdx, qword ptr [rbp - 0x20]
    rdx = t252;

    // 0x1406f29df: add rsi, rdx
    rsi = t253;

    // 0x1406f29e2: mov r11, qword ptr [rbp - 0x88]
    r11 = v4330;

    // 0x1406f29ed: add rsi, rax
    rsi = v6224;

    // 0x1406f2a01: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3348;

    // 0x1406f2a05: imul rax, rdx
    rax = t254;

    // 0x1406f2a13: imul rsi, rdx
    rsi = t255;

    // 0x1406f2a21: add rdx, rsi
    rdx = t256;

    // 0x1406f2a24: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6273;

    // 0x1406f2a29: sub rsi, rdx
    rsi = t257;

    // 0x1406f2a36: add rdi, rsi
    rdi = t258;

    // 0x1406f2a39: imul rdi, r8
    rdi = t259;

    // 0x1406f2a3d: sub rsi, rdi
    rsi = t260;

    // 0x1406f2a4a: add r8, rsi
    r8 = t261;

    // 0x1406f2a4d: imul r8, r9
    r8 = v6317;

    // 0x1406f2a51: sub rsi, r8
    rsi = t262;

    // 0x1406f2a5e: add r9, rsi
    r9 = t263;

    // 0x1406f2a61: imul r9, rbx
    r9 = t264;

    // 0x1406f2a65: sub rsi, r9
    rsi = t265;

    // 0x1406f2a72: add r10, rsi
    r10 = t266;

    // 0x1406f2a79: sub rsi, r10
    rsi = v6351;

    // 0x1406f2a86: add r11, rsi
    r11 = t267;

    // 0x1406f2a8d: add rax, qword ptr [rbp - 0x40]
    rax = t268;

    // 0x1406f2a91: add rax, rdx
    rax = t269;

    // 0x1406f2a94: add rax, rdi
    rax = t270;

    // 0x1406f2a97: add rax, r8
    rax = t271;

    // 0x1406f2a9a: add rax, r9
    rax = t272;

    // 0x1406f2a9d: add rax, r10
    rax = v6427;

    // 0x1406f2aa0: add rax, r11
    rax = v6435;

    // 0x1406f2aad: add rdx, rax
    rdx = t273;

    // 0x1406f2ab0: add rdx, qword ptr [rbp - 0x10]
    rdx = t274;

    // 0x1406f2ab4: mov r12, r14
    r12 = v5777;

    // 0x1406f2abe: pop rbp
    rbp = v2057;

    // 0x140393c16: mov rsp, r12
    rsp = v6469;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5820;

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
    rax = v5862;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5649;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5892;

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
    rdx = v6139;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v6497;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v6553;

    // 0x14000b692: imul r9, r8
    r9 = t275;

    // 0x14000b696: mov r10, r9
    r10 = v6613;

    // 0x14000b699: shr r10, 0x20
    r10 = t276;

    // 0x14000b69d: mov rcx, r9
    rcx = v6613;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t277;

    // 0x14000b6a4: shr r10, cl
    r10 = t278;

    // 0x14000b6a7: xor r10, r9
    r10 = t279;

    // 0x14000b6aa: imul r10, r8
    r10 = t280;

    // 0x14000b6ae: xor r10, rdx
    r10 = t281;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t282;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t283;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t284;

    // 0x14000b6d8: xor rcx, rax
    rcx = t285;

    // 0x14000b6e5: imul rax, r10
    rax = t286;

    // 0x14000b6f0: sub rdx, rax
    rdx = t287;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x1404236d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fcdb25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fcdb36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406f1e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406f1e99: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1406f1eb2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd5e9f62ad46a0649;

    // 0x1406f1eb5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1406f1ec5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x50e1797e166544b5;

    // 0x1406f1ecb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2838;

    // 0x1406f1ede: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x50e1797e166544b6;

    // 0x1406f1efc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd5e9f62ad46a064a;

    // 0x1406f1f03: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x1406f1f13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x26acd0bde2708372;

    // 0x1406f1f1c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x1406f1f3d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2947;

    // 0x1406f200f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v3076;

    // 0x1406f2023: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3225;

    // 0x1406f202b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3244;

    // 0x1406f2071: cmp r9, rcx
    *(bytes<0>*)<sym> = t379;

    // 0x1406f207c: and eax, esi
    *(bytes<0>*)<sym> = t380;

    // 0x1406f207e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t381;
    *(uint8_t*)0x7fff001fedc6 = t382;
    *(uint8_t*)0x7fff001fedc5 = t383;
    *(uint8_t*)0x7fff001fedc4 = t384;
    *(uint8_t*)0x7fff001fedc3 = t385;
    *(uint8_t*)0x7fff001fedc2 = t386;
    *(uint8_t*)0x7fff001fedc1 = t387;
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x1406f20ca: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1406f2100: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t388;
    *(uint8_t*)0x7fff001fed56 = t389;
    *(uint8_t*)0x7fff001fed55 = t390;
    *(uint8_t*)0x7fff001fed54 = t391;
    *(uint8_t*)0x7fff001fed53 = t392;
    *(uint8_t*)0x7fff001fed52 = t393;
    *(uint8_t*)0x7fff001fed51 = t394;
    *(uint64_t*)0x7fff001fed50 = v3366;

    // 0x1406f217b: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2870;

    // 0x1406f2182: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3662;

    // 0x1406f2232: and eax, r14d
    *(bytes<0>*)<sym> = t395;

    // 0x1406f2235: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t396;
    *(uint8_t*)0x7fff001fee06 = t397;
    *(uint8_t*)0x7fff001fee05 = t398;
    *(uint8_t*)0x7fff001fee04 = t399;
    *(uint8_t*)0x7fff001fee03 = t400;
    *(uint8_t*)0x7fff001fee02 = t401;
    *(uint8_t*)0x7fff001fee01 = t402;
    *(uint64_t*)0x7fff001fee00 = v3882;

    // 0x1406f2288: cmp r9, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x1406f2293: movzx ecx, sil
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x1406f2297: and edx, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1406f2299: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t407;
    *(uint8_t*)0x7fff001feda6 = t408;
    *(uint8_t*)0x7fff001feda5 = t409;
    *(uint8_t*)0x7fff001feda4 = t410;
    *(uint8_t*)0x7fff001feda3 = t411;
    *(uint8_t*)0x7fff001feda2 = t412;
    *(uint8_t*)0x7fff001feda1 = t413;
    *(uint64_t*)0x7fff001feda0 = v4006;

    // 0x1406f2394: cmp r13, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x1406f23a8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4312;

    // 0x1406f23b0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4330;

    // 0x1406f23ba: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4343;

    // 0x1406f23c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4361;

    // 0x1406f23e0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t415;
    *(uint8_t*)0x7fff001fed66 = t416;
    *(uint8_t*)0x7fff001fed65 = t417;
    *(uint8_t*)0x7fff001fed64 = t418;
    *(uint8_t*)0x7fff001fed63 = t419;
    *(uint8_t*)0x7fff001fed62 = t420;
    *(uint8_t*)0x7fff001fed61 = t421;
    *(uint64_t*)0x7fff001fed60 = v4406;

    // 0x1406f240f: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x86;
    *(uint8_t*)0x7fff001fee0e = 0x5d;
    *(uint8_t*)0x7fff001fee0d = 0xa2;
    *(uint8_t*)0x7fff001fee0c = 0x58;
    *(uint8_t*)0x7fff001fee0b = 0x9e;
    *(uint8_t*)0x7fff001fee0a = 0x2b;
    *(uint8_t*)0x7fff001fee09 = 0x11;
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x1406f248c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t422;
    *(uint8_t*)0x7fff001fed76 = t423;
    *(uint8_t*)0x7fff001fed75 = t424;
    *(uint8_t*)0x7fff001fed74 = t425;
    *(uint8_t*)0x7fff001fed73 = t426;
    *(uint8_t*)0x7fff001fed72 = t427;
    *(uint8_t*)0x7fff001fed71 = t428;
    *(uint64_t*)0x7fff001fed70 = v4569;

    // 0x1406f249d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4535;

    // 0x1406f24cd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4640;

    // 0x1406f24e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x6f;
    *(uint8_t*)0x7fff001fee16 = 0x63;
    *(uint8_t*)0x7fff001fee15 = 0x66;
    *(uint8_t*)0x7fff001fee14 = 0x84;
    *(uint8_t*)0x7fff001fee13 = 0x78;
    *(uint8_t*)0x7fff001fee12 = 0x4c;
    *(uint8_t*)0x7fff001fee11 = 0xbb;
    *(uint64_t*)0x7fff001fee10 = v4687;

    // 0x1406f24ec: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t429;
    *(uint8_t*)0x7fff001fed9e = t430;
    *(uint8_t*)0x7fff001fed9d = t431;
    *(uint8_t*)0x7fff001fed9c = t432;
    *(uint8_t*)0x7fff001fed9b = t433;
    *(uint8_t*)0x7fff001fed9a = t434;
    *(uint8_t*)0x7fff001fed99 = t435;
    *(uint64_t*)0x7fff001fed98 = v4702;

    // 0x1406f24fa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v4715;

    // 0x1406f2505: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t436;
    *(uint8_t*)0x7fff001fed96 = t437;
    *(uint8_t*)0x7fff001fed95 = t438;
    *(uint8_t*)0x7fff001fed94 = t439;
    *(uint8_t*)0x7fff001fed93 = t440;
    *(uint8_t*)0x7fff001fed92 = t441;
    *(uint8_t*)0x7fff001fed91 = t442;
    *(uint64_t*)0x7fff001fed90 = v4728;

    // 0x1406f2513: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4741;

    // 0x1406f2521: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4754;

    // 0x1406f252f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v4767;

    // 0x1406f2542: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4784;

    // 0x1406f258c: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f2595: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f25d7: mov qword ptr [r13 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v4976;

    // 0x1406f25fb: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xda;
    *(uint8_t*)0x7fff001fedfe = 0x23;
    *(uint8_t*)0x7fff001fedfd = 0x8;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xdc;
    *(uint8_t*)0x7fff001fedf9 = 0xad;
    *(uint64_t*)0x7fff001fedf8 = v5015;

    // 0x1406f260e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x43;
    *(uint8_t*)0x7fff001fedee = 0xab;
    *(uint8_t*)0x7fff001feded = 0x99;
    *(uint8_t*)0x7fff001fedec = 0x73;
    *(uint8_t*)0x7fff001fedeb = 0xfe;
    *(uint8_t*)0x7fff001fedea = 0xf;
    *(uint8_t*)0x7fff001fede9 = 0x32;
    *(uint64_t*)0x7fff001fede8 = v5042;

    // 0x1406f2616: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5061;

    // 0x1406f2628: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x43;
    *(uint8_t*)0x7fff001fed36 = 0xab;
    *(uint8_t*)0x7fff001fed35 = 0x99;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0xfe;
    *(uint8_t*)0x7fff001fed32 = 0xf;
    *(uint8_t*)0x7fff001fed31 = 0x32;
    *(uint128_t*)0x7fff001fed30 = 0x43ab9973fe0f3270;

    // 0x1406f27b1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v5547;

    // 0x1406f27bf: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5575;

    // 0x1406f2855: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v5753;

    // 0x1406f2858: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v5743;

    // 0x1406f2891: mov qword ptr [r14 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
    *(uint64_t*)0x7fff001fee90 = v5820;

    // 0x1406f28ac: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t478;
    *(uint8_t*)0x7fff001fef36 = t479;
    *(uint8_t*)0x7fff001fef35 = t480;
    *(uint8_t*)0x7fff001fef34 = t481;
    *(uint8_t*)0x7fff001fef33 = t482;
    *(uint8_t*)0x7fff001fef32 = t483;
    *(uint8_t*)0x7fff001fef31 = t484;
    *(uint64_t*)0x7fff001fef30 = v5862;

    // 0x1406f28b3: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t485;
    *(uint8_t*)0x7fff001fef46 = t486;
    *(uint8_t*)0x7fff001fef45 = t487;
    *(uint8_t*)0x7fff001fef44 = t488;
    *(uint8_t*)0x7fff001fef43 = t489;
    *(uint8_t*)0x7fff001fef42 = t490;
    *(uint8_t*)0x7fff001fef41 = t491;
    *(uint64_t*)0x7fff001fef40 = v5649;

    // 0x1406f28c1: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
    *(uint64_t*)0x7fff001fef60 = v5892;

    // 0x1406f291e: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5990;

    // 0x1406f2925: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5982;

    // 0x1406f2991: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v6139;

    // 0x1406f29f0: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t506;
    *(uint8_t*)0x7fff001fefde = t507;
    *(uint8_t*)0x7fff001fefdd = t508;
    *(uint8_t*)0x7fff001fefdc = t509;
    *(uint8_t*)0x7fff001fefdb = t510;
    *(uint8_t*)0x7fff001fefda = t511;
    *(uint8_t*)0x7fff001fefd9 = t512;
    *(uint64_t*)0x7fff001fefd8 = v6238;

    // 0x140393c19: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140393c1e;

    // 0x140393c26: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140393c2a;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t513;
    *(uint8_t*)0x7fff001feff6 = t514;
    *(uint8_t*)0x7fff001feff5 = t515;
    *(uint8_t*)0x7fff001feff4 = t516;
    *(uint8_t*)0x7fff001feff3 = t517;
    *(uint8_t*)0x7fff001feff2 = t518;
    *(uint8_t*)0x7fff001feff1 = t519;
    *(uint64_t*)0x7fff001feff0 = v6517;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t520;
    *(uint8_t*)0x7fff001fefee = t521;
    *(uint8_t*)0x7fff001fefed = t522;
    *(uint8_t*)0x7fff001fefec = t523;
    *(uint8_t*)0x7fff001fefeb = t524;
    *(uint8_t*)0x7fff001fefea = t525;
    *(uint8_t*)0x7fff001fefe9 = t526;
    *(uint64_t*)0x7fff001fefe8 = v6547;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;
```
