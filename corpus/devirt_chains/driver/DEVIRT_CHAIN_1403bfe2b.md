# Devirtualized pseudocode — chain driver_1403bfe2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bfe2b` |
| seed | `0xa0ff885f2b761fde` |
| insns_emulated | `3084` |
| expected_insns | `645` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1292` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 632 |
| raw mem_writes | 5613 |
| stmts after lifting | 1575 |
| constant-only writes before fold | 778 |
| constant-only writes after fold  | 778 |
| byte-stores coalesced | 79 |
| stmts killed by DCE | 316 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1294
```

## CSE common sub-expressions

```
    t1 = (v2866 >> 0x21)
    t2 = (v3107 & v3165)
    t3 = (v3140 >> 0x22)
    t4 = zext<?>(v3198)
    t5 = (v3109 & v3165)
    t6 = (v3237 << 0x22)
    t7 = (v3245 | v3207)
    t8 = (v3278 - v3270)
    t9 = (v3288 + v3280)
   t10 = (v3310 ^ v3308)
   t11 = (v3312 * v3308)
   t12 = (v3323 >> 0x3c)
   t13 = (v3332 >> 0x20)
   t14 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t15 = (v3300 + v3348)
   t16 = (v3341 ^ v3319)
   t17 = (v3360 * v3308)
   t18 = (v3373 ^ v3371)
   t19 = (v3375 * v3371)
   t20 = (v3386 >> 0x3c)
   t21 = (v3395 >> 0x20)
   t22 = (v3397 >> (zext<64>(extract<7:0>(v3388)) & 0x3f))
   t23 = (v3404 ^ v3382)
   t24 = (v3411 * v3371)
   t25 = (v3418 ^ v3367)
   t26 = (v3431 ^ v3429)
   t27 = (v3433 * v3429)
   t28 = (v3444 >> 0x3c)
   t29 = (v3453 >> 0x20)
   t30 = (v3455 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t31 = (v3469 + v3422)
   t32 = (v3462 ^ v3440)
   t33 = (v3479 * v3429)
   t34 = (v3486 ^ v3367)
   t35 = (v3499 ^ v3497)
   t36 = (v3501 * v3497)
   t37 = (v3512 >> 0x3c)
   t38 = (v3521 >> 0x20)
   t39 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t40 = (v3537 ^ v3490)
   t41 = (v3530 ^ v3508)
   t42 = (v3546 * v3497)
   t43 = (v3557 * v3570)
   t44 = (v3572 + v2049)
   t45 = (v3553 ^ v3367)
   t46 = (v3602 ^ v3595)
   t47 = (v3604 | v3539)
   t48 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t49 = (v3629 ^ v3627)
   t50 = (v3631 * v3627)
   t51 = (v3642 >> 0x3c)
   t52 = (v3653 >> 0x20)
   t53 = (v3655 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t54 = (v3662 ^ v3638)
   t55 = (v3762 * v3627)
   t56 = (v3769 ^ v3367)
   t57 = concat(0x0, ((v3795 == 1) ? 0x1 : 0x0))
   t58 = (v3803 ^ v3801)
   t59 = (v3805 * v3801)
   t60 = (v3816 >> 0x3c)
   t61 = (v3825 >> 0x20)
   t62 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t63 = zext<?>(v3841)
   t64 = (v3834 ^ v3812)
   t65 = (v3862 * v3801)
   t66 = (v3875 ^ v3873)
   t67 = (v3877 * v3873)
   t68 = (v3888 >> 0x3c)
   t69 = (v3897 >> 0x20)
   t70 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t71 = (v3906 ^ v3884)
   t72 = (v3913 * v3873)
   t73 = (v3920 ^ v3869)
   t74 = (v3931 ^ v3924)
   t75 = (v3942 ^ v3940)
   t76 = (v3944 * v3940)
   t77 = (v3955 >> 0x3c)
   t78 = (v3964 >> 0x20)
   t79 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t80 = (v3973 ^ v3951)
   t81 = (v3980 * v3940)
   t82 = (v3987 ^ v3869)
   t83 = (v3998 ^ v3991)
   t84 = (v3471 * v3849)
   t85 = (v4022 - v4007)
   t86 = (v4000 | v3933)
   t87 = concat(extract<63:8>(v4049), ((v4054 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v4049), (((v4054 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v4078 ^ v4076)
   t90 = (v4080 * v4076)
   t91 = (v4091 >> 0x3c)
   t92 = (v4100 >> 0x20)
   t93 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t94 = (v4109 ^ v4087)
   t95 = (v4116 * v4076)
   t96 = (v4123 ^ v3869)
   t97 = (v4134 ^ v4127)
   t98 = concat(0x0, ((v4148 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4164)
  t100 = zext<?>(v4167)
  t101 = (v3235 ^ v4175)
  t102 = (v4177 * v4175)
  t103 = (v4188 >> 0x3c)
  t104 = (v4197 >> 0x20)
  t105 = (v4199 >> (zext<64>(extract<7:0>(v4190)) & 0x3f))
  t106 = (v4206 ^ v4184)
  t107 = (v4213 * v4175)
  t108 = (v4220 ^ v3869)
  t109 = (v4045 + v4007)
  t110 = (v4224 - v4231)
  t111 = (v4247 + v4239)
  t112 = (v4249 * v4168)
  t113 = (v4257 + v4231)
  t114 = (v4560 - v4322)
  t115 = (v4688 - v4322)
  t116 = (v4690 - v4583)
  t117 = (v4706 + v4698)
  t118 = (v4720 ^ v4716)
  t119 = (v4722 * v4716)
  t120 = (v4733 >> 0x3c)
  t121 = (v4742 >> 0x20)
  t122 = (v4744 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
  t123 = (v4760 ^ v4758)
  t124 = (v4762 * v4758)
  t125 = (v4773 >> 0x3c)
  t126 = (v4782 >> 0x20)
  t127 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
  t128 = (v4751 ^ v4729)
  t129 = (v4798 * v4716)
  t130 = (v4791 ^ v4769)
  t131 = (v4809 * v4758)
  t132 = (v4816 ^ v4805)
  t133 = (v4827 ^ v4820)
  t134 = (v4838 ^ v4836)
  t135 = (v4840 * v4836)
  t136 = (v4851 >> 0x3c)
  t137 = (v4860 >> 0x20)
  t138 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
  t139 = (v4869 ^ v4847)
  t140 = (v4876 * v4836)
  t141 = (v4883 ^ v4805)
  t142 = (v4894 ^ v4887)
  t143 = (v4931 + v4322)
  t144 = (v4941 - v4933)
  t145 = (v4896 | v4829)
  t146 = concat(extract<63:8>(v4829), ((v4960 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v4829), (((v4960 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v4973 ^ v4971)
  t149 = (v4975 * v4971)
  t150 = (v4986 >> 0x3c)
  t151 = (v4995 >> 0x20)
  t152 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t153 = (v5004 ^ v4982)
  t154 = (v5011 * v4971)
  t155 = (v5018 ^ v4805)
  t156 = concat(0x0, ((v5044 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5049)
  t158 = zext<?>(v5052)
  t159 = (v5060 ^ v5062)
  t160 = (v5064 * v5062)
  t161 = (v5075 >> 0x3c)
  t162 = (v5084 >> 0x20)
  t163 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
  t164 = (v5093 ^ v5071)
  t165 = (v5100 * v5062)
  t166 = (v5107 ^ v4805)
  t167 = (v5118 - v4322)
  t168 = (v5120 - v4583)
  t169 = (v5136 - v4951)
  t170 = (v5152 + v5144)
  t171 = (v4933 + v3682)
  t172 = (v5162 + v4951)
  t173 = (v5178 + v5170)
  t174 = (v5154 * v5053)
  t175 = (v5180 + v5188)
  t176 = (v5213 | v4032)
  t177 = (v5235 - v5233)
  t178 = (v5249 | v5215)
  t179 = (v5263 * v5237)
  t180 = (v5269 - v5233)
  t181 = (v5271 - v5265)
  t182 = (v5237 - v5265)
  t183 = (v5265 + v5233)
  t184 = (v5295 + v5305)
  t185 = (v5287 - v5305)
  t186 = (v5317 * v5053)
  t187 = (v5325 + v5309)
  t188 = (v5381 | v5303)
  t189 = (v5373 * v5383)
  t190 = (v5233 - v3736)
  t191 = concat(extract<63:8>(v4322), 0x0)
  t192 = (v5421 | v4049)
  t193 = concat(extract<63:8>(v5423), ((v5428 == 0) ? 0x1 : 0x0))
  t194 = (v5467 * v5469)
  t195 = (v5475 + v5471)
  t196 = (v5477 * v5215)
  t197 = concat(extract<63:8>(v5423), 0x0)
  t198 = (v5471 - v5485)
  t199 = (v5511 + v5503)
  t200 = (v5547 | v5053)
  t201 = (v5554 * v5404)
  t202 = (v5561 + v3736)
  t203 = (v5383 | v5256)
  t204 = (v5591 * v5593)
  t205 = (v5601 * v5593)
  t206 = (v5608 * v5584)
  t207 = (v5612 + v5595)
  t208 = (v5584 * v3576)
  t209 = (v5635 + v5595)
  t210 = (v5680 + v5672)
  t211 = (v5682 * v5053)
  t212 = (v5700 + v5708)
  t213 = (v5731 * v5469)
  t214 = (v5503 - v5523)
  t215 = (v5745 + v5737)
  t216 = (v5767 + v5759)
  t217 = (v5759 - v5777)
  t218 = (v5789 + v5781)
  t219 = (v5791 * v5053)
  t220 = (v5733 + v3214)
  t221 = (v5803 + v5485)
  t222 = (v5811 + v5523)
  t223 = (v5827 + v5777)
  t224 = (v5835 + v5799)
  t225 = (v5851 + v5843)
  t226 = (v5853 + v5192)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = (extract<31:0>(v3181) + zext<?>(v3190))
  t312 = extract<63:56>(v3252)
  t313 = extract<55:48>(v3252)
  t314 = extract<47:40>(v3252)
  t315 = extract<39:32>(v3252)
  t316 = extract<31:24>(v3252)
  t317 = extract<23:16>(v3252)
  t318 = extract<15:8>(v3252)
  t319 = extract<63:56>(v3557)
  t320 = extract<55:48>(v3557)
  t321 = extract<47:40>(v3557)
  t322 = extract<39:32>(v3557)
  t323 = extract<31:24>(v3557)
  t324 = extract<23:16>(v3557)
  t325 = extract<15:8>(v3557)
  t326 = extract<63:56>(v3576)
  t327 = extract<55:48>(v3576)
  t328 = extract<47:40>(v3576)
  t329 = extract<39:32>(v3576)
  t330 = extract<31:24>(v3576)
  t331 = extract<23:16>(v3576)
  t332 = extract<15:8>(v3576)
  t333 = extract<63:56>(v3695)
  t334 = extract<55:48>(v3695)
  t335 = extract<47:40>(v3695)
  t336 = extract<39:32>(v3695)
  t337 = extract<31:24>(v3695)
  t338 = extract<23:16>(v3695)
  t339 = extract<15:8>(v3695)
  t340 = extract<63:56>(v3710)
  t341 = extract<55:48>(v3710)
  t342 = extract<47:40>(v3710)
  t343 = extract<39:32>(v3710)
  t344 = extract<31:24>(v3710)
  t345 = extract<23:16>(v3710)
  t346 = extract<15:8>(v3710)
  t347 = extract<63:56>(v3723)
  t348 = extract<55:48>(v3723)
  t349 = extract<47:40>(v3723)
  t350 = extract<39:32>(v3723)
  t351 = extract<31:24>(v3723)
  t352 = extract<23:16>(v3723)
  t353 = extract<15:8>(v3723)
  t354 = extract<63:56>(v3352)
  t355 = extract<55:48>(v3352)
  t356 = extract<47:40>(v3352)
  t357 = extract<39:32>(v3352)
  t358 = extract<31:24>(v3352)
  t359 = extract<23:16>(v3352)
  t360 = extract<15:8>(v3352)
  t361 = (v3773 - v3780)
  t362 = (extract<31:0>(v3799) & extract<31:0>(v3625))
  t363 = extract<63:56>(v3842)
  t364 = extract<55:48>(v3842)
  t365 = extract<47:40>(v3842)
  t366 = extract<39:32>(v3842)
  t367 = extract<31:24>(v3841)
  t368 = extract<23:16>(v3841)
  t369 = extract<15:8>(v3841)
  t370 = extract<63:56>(v4049)
  t371 = extract<55:48>(v4049)
  t372 = extract<47:40>(v4049)
  t373 = extract<39:32>(v4049)
  t374 = extract<31:24>(v4049)
  t375 = extract<23:16>(v4049)
  t376 = extract<15:8>(v4049)
  t377 = extract<63:56>(v4143)
  t378 = extract<55:48>(v4143)
  t379 = extract<47:40>(v4143)
  t380 = extract<39:32>(v4143)
  t381 = extract<31:24>(v4143)
  t382 = extract<23:16>(v4143)
  t383 = extract<15:8>(v4143)
  t384 = (((v4054 == 1) ? 0x1 : 0x0) & 0x1)
  t385 = zext<?>(v4163)
  t386 = (extract<31:0>(v4161) & v4164)
  t387 = (v5022 - v5029)
  t388 = (((v4960 == 1) ? 0x1 : 0x0) & 0x1)
  t389 = zext<?>(v5048)
  t390 = (extract<31:0>(v5046) & v5049)
  t391 = extract<63:56>(v5192)
  t392 = extract<55:48>(v5192)
  t393 = extract<47:40>(v5192)
  t394 = extract<39:32>(v5192)
  t395 = extract<31:24>(v5192)
  t396 = extract<23:16>(v5192)
  t397 = extract<15:8>(v5192)
  t398 = extract<63:56>(v5215)
  t399 = extract<55:48>(v5215)
  t400 = extract<47:40>(v5215)
  t401 = extract<39:32>(v5215)
  t402 = extract<31:24>(v5215)
  t403 = extract<23:16>(v5215)
  t404 = extract<15:8>(v5215)
  t405 = extract<63:56>(v5200)
  t406 = extract<55:48>(v5200)
  t407 = extract<47:40>(v5200)
  t408 = extract<39:32>(v5200)
  t409 = extract<31:24>(v5200)
  t410 = extract<23:16>(v5200)
  t411 = extract<15:8>(v5200)
  t412 = extract<63:56>(v5329)
  t413 = extract<55:48>(v5329)
  t414 = extract<47:40>(v5329)
  t415 = extract<39:32>(v5329)
  t416 = extract<31:24>(v5329)
  t417 = extract<23:16>(v5329)
  t418 = extract<15:8>(v5329)
  t419 = extract<63:56>(v5394)
  t420 = extract<55:48>(v5394)
  t421 = extract<47:40>(v5394)
  t422 = extract<39:32>(v5394)
  t423 = extract<31:24>(v5394)
  t424 = extract<23:16>(v5394)
  t425 = extract<15:8>(v5394)
  t426 = extract<63:56>(v5565)
  t427 = extract<55:48>(v5565)
  t428 = extract<47:40>(v5565)
  t429 = extract<39:32>(v5565)
  t430 = extract<31:24>(v5565)
  t431 = extract<23:16>(v5565)
  t432 = extract<15:8>(v5565)
  t433 = extract<63:56>(v5616)
  t434 = extract<55:48>(v5616)
  t435 = extract<47:40>(v5616)
  t436 = extract<39:32>(v5616)
  t437 = extract<31:24>(v5616)
  t438 = extract<23:16>(v5616)
  t439 = extract<15:8>(v5616)
  t440 = extract<63:56>(v5639)
  t441 = extract<55:48>(v5639)
  t442 = extract<47:40>(v5639)
  t443 = extract<39:32>(v5639)
  t444 = extract<31:24>(v5639)
  t445 = extract<23:16>(v5639)
  t446 = extract<15:8>(v5639)
  t447 = extract<63:56>(v5712)
  t448 = extract<55:48>(v5712)
  t449 = extract<47:40>(v5712)
  t450 = extract<39:32>(v5712)
  t451 = extract<31:24>(v5712)
  t452 = extract<23:16>(v5712)
  t453 = extract<15:8>(v5712)
  t454 = extract<7:0>(v5929)
  t455 = (0x2 * extract<7:0>(v5929))
  t456 = (0x3 * extract<7:0>(v5929))
  t457 = (0x4 * extract<7:0>(v5929))
  t458 = (0x5 * extract<7:0>(v5929))
  t459 = (0x6 * extract<7:0>(v5929))
  t460 = (0x7 * extract<7:0>(v5929))
  t461 = (0x8 * extract<7:0>(v5929))
  t462 = (0x9 * extract<7:0>(v5929))
  t463 = (0xa * extract<7:0>(v5929))
  t464 = (0xb * extract<7:0>(v5929))
  t465 = (0xc * extract<7:0>(v5929))
  t466 = (0xd * extract<7:0>(v5929))
  t467 = (0xe * extract<7:0>(v5929))
  t468 = (0xf * extract<7:0>(v5929))
  t469 = (0x10 * extract<7:0>(v5929))
  t470 = (0x11 * extract<7:0>(v5929))
  t471 = (0x12 * extract<7:0>(v5929))
  t472 = (0x13 * extract<7:0>(v5929))
  t473 = (0x14 * extract<7:0>(v5929))
  t474 = (0x15 * extract<7:0>(v5929))
  t475 = (0x16 * extract<7:0>(v5929))
  t476 = (0x17 * extract<7:0>(v5929))
  t477 = (0x18 * extract<7:0>(v5929))
  t478 = (0x19 * extract<7:0>(v5929))
  t479 = (0x1a * extract<7:0>(v5929))
  t480 = (0x1b * extract<7:0>(v5929))
  t481 = (0x1c * extract<7:0>(v5929))
  t482 = (0x1d * extract<7:0>(v5929))
  t483 = (0x1e * extract<7:0>(v5929))
  t484 = (0x1f * extract<7:0>(v5929))
  t485 = (0x20 * extract<7:0>(v5929))
  t486 = (0x21 * extract<7:0>(v5929))
  t487 = (0x22 * extract<7:0>(v5929))
  t488 = (0x23 * extract<7:0>(v5929))
  t489 = (0x24 * extract<7:0>(v5929))
  t490 = (0x25 * extract<7:0>(v5929))
  t491 = (0x26 * extract<7:0>(v5929))
  t492 = (0x27 * extract<7:0>(v5929))
  t493 = (0x28 * extract<7:0>(v5929))
  t494 = (0x29 * extract<7:0>(v5929))
  t495 = (0x2a * extract<7:0>(v5929))
  t496 = (0x2b * extract<7:0>(v5929))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402181e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14113a38c: mov rbp, rsp
    rbp = v2783;

    // 0x14113a396: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14113a39e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14113a3a6: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14113a3de: mov rsi, rdx
    rsi = v2851;

    // 0x14113a3e5: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14113a407: imul rdx, rsi
    rdx = v2888;

    // 0x14113a41e: mov r8, rsi
    r8 = v2917;

    // 0x14113a441: imul rsi, r8
    rsi = v2948;

    // 0x14113a445: mov r11, r8
    r11 = v2919;

    // 0x14113a469: mov rsi, rdi
    rsi = v2807;

    // 0x14113a484: mov rax, rsi
    rax = v3021;

    // 0x14113a48a: mov rdi, rax
    rdi = v3032;

    // 0x14113a49f: mov rax, rcx
    rax = v3014;

    // 0x14113a4a8: add rax, rdi
    rax = v3037;

    // 0x14113a4ab: lea rcx, [rax + r9]
    rcx = v2866;

    // 0x14113a4b1: mov rdi, rax
    rdi = v3072;

    // 0x14113a4b7: add rdi, rdi
    rdi = v3092;

    // 0x14113a4ba: mov rsi, rcx
    rsi = v3080;

    // 0x14113a4bd: sub rcx, rdi
    rcx = v3080;

    // 0x14113a4c3: mov r8, rax
    r8 = v3072;

    // 0x14113a4cd: mov rdx, r9
    rdx = v2866;

    // 0x14113a4d0: shr r9, 0x21
    r9 = t1;

    // 0x14113a4d4: mov rdi, rax
    rdi = v3072;

    // 0x14113a4eb: and rsi, r9
    rsi = t2;

    // 0x14113a4ee: shr rdx, 0x22
    rdx = t3;

    // 0x14113a4f5: mov rdi, r8
    rdi = v3133;

    // 0x14113a4f8: adc edi, edx
    rdi = t4;

    // 0x14113a4fa: and rcx, r9
    rcx = t5;

    // 0x14113a4fd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14113a50f: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14113a517: sbb edi, eax
    rdi = t4;

    // 0x14113a519: shl rdi, 0x22
    rdi = t6;

    // 0x14113a51d: or rdi, rcx
    rdi = t7;

    // 0x14113a52a: mov rax, rdi
    rax = v3252;

    // 0x14113a52d: sub rax, r10
    rax = t8;

    // 0x14113a53a: add rsi, rax
    rsi = t9;

    // 0x14113a554: mov r9, r8
    r9 = v3235;

    // 0x14113a557: xor r9, rdi
    r9 = t10;

    // 0x14113a55a: imul r9, rdi
    r9 = t11;

    // 0x14113a55e: mov rcx, r9
    rcx = v3319;

    // 0x14113a561: shr rcx, 0x3c
    rcx = t12;

    // 0x14113a565: mov r10, r9
    r10 = v3319;

    // 0x14113a568: shr r10, 0x20
    r10 = t13;

    // 0x14113a56c: shr r10, cl
    r10 = t14;

    // 0x14113a56f: imul rsi, r11
    rsi = v3290;

    // 0x14113a573: add rax, rsi
    rax = t15;

    // 0x14113a576: xor r10, r9
    r10 = t16;

    // 0x14113a579: imul r10, rdi
    r10 = t17;

    // 0x14113a587: mov rdi, r8
    rdi = v3235;

    // 0x14113a58a: xor rdi, rsi
    rdi = t18;

    // 0x14113a58d: imul rdi, rsi
    rdi = t19;

    // 0x14113a591: mov rcx, rdi
    rcx = v3382;

    // 0x14113a594: shr rcx, 0x3c
    rcx = t20;

    // 0x14113a598: mov r9, rdi
    r9 = v3382;

    // 0x14113a59b: shr r9, 0x20
    r9 = t21;

    // 0x14113a59f: shr r9, cl
    r9 = t22;

    // 0x14113a5a2: xor r9, rdi
    r9 = t23;

    // 0x14113a5a5: imul r9, rsi
    r9 = t24;

    // 0x14113a5a9: xor r9, r10
    r9 = t25;

    // 0x14113a5b6: mov r15, r8
    r15 = v3235;

    // 0x14113a5b9: xor r15, r14
    r15 = t26;

    // 0x14113a5bc: imul r15, r14
    r15 = t27;

    // 0x14113a5c0: mov rcx, r15
    rcx = v3440;

    // 0x14113a5c3: shr rcx, 0x3c
    rcx = t28;

    // 0x14113a5c7: mov rdi, r15
    rdi = v3440;

    // 0x14113a5ca: shr rdi, 0x20
    rdi = t29;

    // 0x14113a5ce: shr rdi, cl
    rdi = t30;

    // 0x14113a5db: add rsi, r9
    rsi = t31;

    // 0x14113a5de: xor rdi, r15
    rdi = t32;

    // 0x14113a5e1: imul rdi, r14
    rdi = t33;

    // 0x14113a5e5: xor rdi, r10
    rdi = t34;

    // 0x14113a5f2: mov r14, r8
    r14 = v3235;

    // 0x14113a5f5: xor r14, r9
    r14 = t35;

    // 0x14113a5f8: imul r14, r9
    r14 = t36;

    // 0x14113a5fc: mov rcx, r14
    rcx = v3508;

    // 0x14113a5ff: shr rcx, 0x3c
    rcx = t37;

    // 0x14113a603: mov r15, r14
    r15 = v3508;

    // 0x14113a606: shr r15, 0x20
    r15 = t38;

    // 0x14113a60a: shr r15, cl
    r15 = t39;

    // 0x14113a617: xor rcx, rdi
    rcx = t40;

    // 0x14113a61a: xor r15, r14
    r15 = t41;

    // 0x14113a61d: imul r15, r9
    r15 = t42;

    // 0x14113a621: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14113a637: imul rdx, r9
    rdx = t43;

    // 0x14113a63b: add rdx, qword ptr [r12 + 0x170]
    rdx = t44;

    // 0x14113a64a: xor r15, r10
    r15 = t45;

    // 0x14113a657: xor rdi, r15
    rdi = t46;

    // 0x14113a65d: or rdi, rcx
    rdi = t47;

    // 0x14113a660: sete r9b
    r9 = t48;

    // 0x14113a66e: mov rdx, r8
    rdx = v3235;

    // 0x14113a671: xor rdx, r14
    rdx = t49;

    // 0x14113a674: imul rdx, r14
    rdx = t50;

    // 0x14113a678: mov rcx, rdx
    rcx = v3638;

    // 0x14113a67b: shr rcx, 0x3c
    rcx = t51;

    // 0x14113a67f: mov rdi, r12
    rdi = v2673;

    // 0x14113a682: mov r12, rdx
    r12 = v3638;

    // 0x14113a685: shr r12, 0x20
    r12 = t52;

    // 0x14113a689: shr r12, cl
    r12 = t53;

    // 0x14113a68c: mov rcx, rdi
    rcx = v3651;

    // 0x14113a696: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x14113a69d: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x14113a6a9: mov r15, qword ptr [rcx + 0x100]
    r15 = v2055;

    // 0x14113a6b4: mov r15, qword ptr [rcx + 0x158]
    r15 = v2059;

    // 0x14113a6bf: mov r15, qword ptr [rcx + 0x198]
    r15 = v2729;

    // 0x14113a6d8: xor r12, rdx
    r12 = t54;

    // 0x14113a6db: imul r12, r14
    r12 = t55;

    // 0x14113a6df: xor r12, r10
    r12 = t56;

    // 0x14113a6f1: sete cl
    rcx = t57;

    // 0x14113a6f4: mov rbx, rcx
    rbx = v3797;

    // 0x14113a701: mov r10, r8
    r10 = v3235;

    // 0x14113a704: xor r10, rdx
    r10 = t58;

    // 0x14113a707: imul r10, rdx
    r10 = t59;

    // 0x14113a70b: mov rcx, r10
    rcx = v3812;

    // 0x14113a70e: shr rcx, 0x3c
    rcx = t60;

    // 0x14113a712: mov rax, r10
    rax = v3812;

    // 0x14113a715: shr rax, 0x20
    rax = t61;

    // 0x14113a719: shr rax, cl
    rax = t62;

    // 0x14113a71c: and ebx, r9d
    rbx = t63;

    // 0x14113a71f: mov r14, rbx
    r14 = v3842;

    // 0x14113a726: xor rax, r10
    rax = t64;

    // 0x14113a729: imul rax, rdx
    rax = t65;

    // 0x14113a737: mov r9, r8
    r9 = v3235;

    // 0x14113a73a: xor r9, rdx
    r9 = t66;

    // 0x14113a73d: imul r9, rdx
    r9 = t67;

    // 0x14113a741: mov rcx, r9
    rcx = v3884;

    // 0x14113a744: shr rcx, 0x3c
    rcx = t68;

    // 0x14113a748: mov r10, r9
    r10 = v3884;

    // 0x14113a74b: shr r10, 0x20
    r10 = t69;

    // 0x14113a74f: shr r10, cl
    r10 = t70;

    // 0x14113a752: xor r10, r9
    r10 = t71;

    // 0x14113a755: imul r10, rdx
    r10 = t72;

    // 0x14113a759: xor r10, rax
    r10 = t73;

    // 0x14113a766: xor r9, r10
    r9 = t74;

    // 0x14113a773: mov r10, r8
    r10 = v3235;

    // 0x14113a776: xor r10, rdx
    r10 = t75;

    // 0x14113a779: imul r10, rdx
    r10 = t76;

    // 0x14113a77d: mov rcx, r10
    rcx = v3951;

    // 0x14113a780: shr rcx, 0x3c
    rcx = t77;

    // 0x14113a784: mov rbx, r10
    rbx = v3951;

    // 0x14113a787: shr rbx, 0x20
    rbx = t78;

    // 0x14113a78b: shr rbx, cl
    rbx = t79;

    // 0x14113a78e: xor rbx, r10
    rbx = t80;

    // 0x14113a791: imul rbx, rdx
    rbx = t81;

    // 0x14113a795: xor rbx, rax
    rbx = t82;

    // 0x14113a7a2: xor rdx, rbx
    rdx = t83;

    // 0x14113a7a5: imul rsi, r14
    rsi = t84;

    // 0x14113a7a9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2851;

    // 0x14113a7bd: sub rbx, rsi
    rbx = t85;

    // 0x14113a7c7: imul rbx, rcx
    rbx = v4024;

    // 0x14113a7cb: or rdx, r9
    rdx = t86;

    // 0x14113a7d2: sete dl
    rdx = t87;

    // 0x14113a7d5: and dl, r10b
    rdx = t88;

    // 0x14113a7e2: mov r10, r8
    r10 = v3235;

    // 0x14113a7e5: xor r10, r9
    r10 = t89;

    // 0x14113a7e8: imul r10, r9
    r10 = t90;

    // 0x14113a7ec: mov rcx, r10
    rcx = v4087;

    // 0x14113a7ef: shr rcx, 0x3c
    rcx = t91;

    // 0x14113a7f3: mov r14, r10
    r14 = v4087;

    // 0x14113a7f6: shr r14, 0x20
    r14 = t92;

    // 0x14113a7fa: shr r14, cl
    r14 = t93;

    // 0x14113a7fd: xor r14, r10
    r14 = t94;

    // 0x14113a800: imul r14, r9
    r14 = t95;

    // 0x14113a804: xor r14, rax
    r14 = t96;

    // 0x14113a814: xor rcx, r14
    rcx = t97;

    // 0x14113a81b: sete r12b
    r12 = t98;

    // 0x14113a81f: movzx ecx, dl
    rcx = t99;

    // 0x14113a822: and r12d, ecx
    r12 = t100;

    // 0x14113a82f: xor r8, rdx
    r8 = t101;

    // 0x14113a832: imul r8, rdx
    r8 = t102;

    // 0x14113a836: mov rcx, r8
    rcx = v4184;

    // 0x14113a839: shr rcx, 0x3c
    rcx = t103;

    // 0x14113a83d: mov r9, r8
    r9 = v4184;

    // 0x14113a840: shr r9, 0x20
    r9 = t104;

    // 0x14113a844: shr r9, cl
    r9 = t105;

    // 0x14113a847: xor r9, r8
    r9 = t106;

    // 0x14113a84a: imul r9, rdx
    r9 = t107;

    // 0x14113a84e: xor r9, rax
    r9 = t108;

    // 0x14113a851: add rbx, rsi
    rbx = t109;

    // 0x14113a854: sub r9, rbx
    r9 = t110;

    // 0x14113a861: add r14, r9
    r14 = t111;

    // 0x14113a864: imul r14, r12
    r14 = t112;

    // 0x14113a87a: mov r10, rcx
    r10 = v4278;

    // 0x14113a887: mov rdx, rdi
    rdx = v3708;

    // 0x14113a891: mov rcx, rdx
    rcx = v4293;

    // 0x14113a898: mov rsi, rdx
    rsi = v4293;

    // 0x14113a8a2: add r14, rbx
    r14 = t113;

    // 0x14113a8b6: mov r8, rdi
    r8 = v3708;

    // 0x14113a8c0: mov rcx, r8
    rcx = v4352;

    // 0x14113a8c7: mov rax, r8
    rax = v4352;

    // 0x14113a8ce: shr rax, cl
    rax = v4367;

    // 0x14113a8f2: mov r9, rdi
    r9 = v3708;

    // 0x14113a8fc: mov rcx, r9
    rcx = v4419;

    // 0x14113a903: mov rsi, r9
    rsi = v4419;

    // 0x14113a921: mov r8, rdi
    r8 = v3708;

    // 0x14113a92b: mov rcx, r8
    rcx = v4477;

    // 0x14113a932: mov r9, r8
    r9 = v4477;

    // 0x14113a966: mov r11, r10
    r11 = v4280;

    // 0x14113a976: sub r9, r14
    r9 = t114;

    // 0x14113a980: imul r9, rsi
    r9 = v4562;

    // 0x14113a9a5: mov rcx, rdi
    rcx = v4630;

    // 0x14113a9ac: mov rsi, rdi
    rsi = v4630;

    // 0x14113a9c4: mov rax, rsi
    rax = v4670;

    // 0x14113a9c7: sub rax, r14
    rax = t115;

    // 0x14113a9ca: sub rax, r9
    rax = t116;

    // 0x14113a9d7: add r8, rax
    r8 = t117;

    // 0x14113a9e4: mov r10, qword ptr [rbp - 0x18]
    r10 = v3723;

    // 0x14113a9e8: mov rsi, r10
    rsi = v4718;

    // 0x14113a9eb: xor rsi, rdx
    rsi = t118;

    // 0x14113a9ee: imul rsi, rdx
    rsi = t119;

    // 0x14113a9f2: mov rcx, rsi
    rcx = v4729;

    // 0x14113a9f5: shr rcx, 0x3c
    rcx = t120;

    // 0x14113a9f9: mov rax, rsi
    rax = v4729;

    // 0x14113a9fc: shr rax, 0x20
    rax = t121;

    // 0x14113aa00: shr rax, cl
    rax = t122;

    // 0x14113aa0d: mov r15, r10
    r15 = v4718;

    // 0x14113aa10: xor r15, rdi
    r15 = t123;

    // 0x14113aa13: imul r15, rdi
    r15 = t124;

    // 0x14113aa17: mov rcx, r15
    rcx = v4769;

    // 0x14113aa1a: shr rcx, 0x3c
    rcx = t125;

    // 0x14113aa1e: mov rbx, r15
    rbx = v4769;

    // 0x14113aa21: shr rbx, 0x20
    rbx = t126;

    // 0x14113aa25: shr rbx, cl
    rbx = t127;

    // 0x14113aa28: xor rax, rsi
    rax = t128;

    // 0x14113aa2b: imul rax, rdx
    rax = t129;

    // 0x14113aa2f: xor rbx, r15
    rbx = t130;

    // 0x14113aa32: imul rbx, rdi
    rbx = t131;

    // 0x14113aa36: xor rbx, rax
    rbx = t132;

    // 0x14113aa43: xor rdi, rbx
    rdi = t133;

    // 0x14113aa50: mov rsi, r10
    rsi = v4718;

    // 0x14113aa53: xor rsi, rdx
    rsi = t134;

    // 0x14113aa56: imul rsi, rdx
    rsi = t135;

    // 0x14113aa5a: mov rcx, rsi
    rcx = v4847;

    // 0x14113aa5d: shr rcx, 0x3c
    rcx = t136;

    // 0x14113aa61: mov rbx, rsi
    rbx = v4847;

    // 0x14113aa64: shr rbx, 0x20
    rbx = t137;

    // 0x14113aa68: shr rbx, cl
    rbx = t138;

    // 0x14113aa6b: xor rbx, rsi
    rbx = t139;

    // 0x14113aa6e: imul rbx, rdx
    rbx = t140;

    // 0x14113aa72: xor rbx, rax
    rbx = t141;

    // 0x14113aa7f: xor rcx, rbx
    rcx = t142;

    // 0x14113aa89: mov r15, qword ptr [rbp - 0x50]
    r15 = v2919;

    // 0x14113aa98: lea rdx, [r9 + r8]
    rdx = v4583;

    // 0x14113aa9c: add rdx, r14
    rdx = t143;

    // 0x14113aaa9: sub rsi, rdx
    rsi = t144;

    // 0x14113aaac: imul rsi, r11
    rsi = v4943;

    // 0x14113aab0: or rcx, rdi
    rcx = t145;

    // 0x14113aab3: sete dil
    rdi = t146;

    // 0x14113aab7: and dil, r15b
    rdi = t147;

    // 0x14113aac4: mov r13, r10
    r13 = v4718;

    // 0x14113aac7: xor r13, r11
    r13 = t148;

    // 0x14113aaca: imul r13, r11
    r13 = t149;

    // 0x14113aace: mov rcx, r13
    rcx = v4982;

    // 0x14113aad1: shr rcx, 0x3c
    rcx = t150;

    // 0x14113aad5: mov r15, r13
    r15 = v4982;

    // 0x14113aad8: shr r15, 0x20
    r15 = t151;

    // 0x14113aadc: shr r15, cl
    r15 = t152;

    // 0x14113aadf: xor r15, r13
    r15 = t153;

    // 0x14113aae2: imul r15, r11
    r15 = t154;

    // 0x14113aae6: xor r15, rax
    r15 = t155;

    // 0x14113aaf9: sete r13b
    r13 = t156;

    // 0x14113aafd: movzx ecx, dil
    rcx = t157;

    // 0x14113ab01: and r13d, ecx
    r13 = t158;

    // 0x14113ab04: mov r15, r10
    r15 = v4718;

    // 0x14113ab11: xor r15, r10
    r15 = t159;

    // 0x14113ab14: imul r15, r10
    r15 = t160;

    // 0x14113ab18: mov rcx, r15
    rcx = v5071;

    // 0x14113ab1b: shr rcx, 0x3c
    rcx = t161;

    // 0x14113ab1f: mov rdi, r15
    rdi = v5071;

    // 0x14113ab22: shr rdi, 0x20
    rdi = t162;

    // 0x14113ab26: shr rdi, cl
    rdi = t163;

    // 0x14113ab29: xor rdi, r15
    rdi = t164;

    // 0x14113ab2c: imul rdi, r10
    rdi = t165;

    // 0x14113ab30: xor rdi, rax
    rdi = t166;

    // 0x14113ab33: mov rax, rdi
    rax = v5111;

    // 0x14113ab36: sub rax, r14
    rax = t167;

    // 0x14113ab39: sub rax, r9
    rax = t168;

    // 0x14113ab3c: sub rax, r8
    rax = v5128;

    // 0x14113ab3f: sub rax, rsi
    rax = t169;

    // 0x14113ab4c: add r8, rax
    r8 = t170;

    // 0x14113ab4f: add rdx, qword ptr [rbp - 0x48]
    rdx = t171;

    // 0x14113ab53: add rdx, rsi
    rdx = t172;

    // 0x14113ab60: add rax, rdx
    rax = t173;

    // 0x14113ab63: imul r8, r13
    r8 = t174;

    // 0x14113ab67: add rax, r8
    rax = t175;

    // 0x14113ab6a: mov r10, rax
    r10 = v5192;

    // 0x14113ab71: mov rdx, r12
    rdx = v4168;

    // 0x14113ab74: or rdx, qword ptr [rbp - 0x20]
    rdx = t176;

    // 0x14113ab7c: mov r12, qword ptr [rbp - 0x70]
    r12 = v3710;

    // 0x14113ab80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3695;

    // 0x14113ab84: sub rcx, r12
    rcx = t177;

    // 0x14113ab87: mov rax, qword ptr [rbp - 0x10]
    rax = v4570;

    // 0x14113ab8b: mov r8, qword ptr [rbp - 0x30]
    r8 = v4603;

    // 0x14113ab8f: or rax, r8
    rax = v5245;

    // 0x14113ab92: or rax, rdx
    rax = t178;

    // 0x14113ab95: mov rdx, rax
    rdx = v5256;

    // 0x14113ab98: imul rdx, rcx
    rdx = t179;

    // 0x14113ab9c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3557;

    // 0x14113aba0: sub rsi, r12
    rsi = t180;

    // 0x14113aba3: sub rsi, rdx
    rsi = t181;

    // 0x14113aba6: sub rcx, rdx
    rcx = t182;

    // 0x14113aba9: add rdx, r12
    rdx = t183;

    // 0x14113abac: mov r11, qword ptr [rbp - 0x28]
    r11 = v4918;

    // 0x14113abb0: imul rsi, r11
    rsi = v5279;

    // 0x14113abb4: add rdx, rsi
    rdx = t184;

    // 0x14113abb7: sub rcx, rsi
    rcx = t185;

    // 0x14113abba: imul rcx, r13
    rcx = t186;

    // 0x14113abbe: add rcx, rdx
    rcx = t187;

    // 0x14113abc1: mov rdx, r8
    rdx = v5247;

    // 0x14113abc4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2807;

    // 0x14113abeb: add rsi, r9
    rsi = v5339;

    // 0x14113abee: sub r8, r9
    r8 = v5353;

    // 0x14113abf1: add r8, qword ptr [rbp - 0x90]
    r8 = v3252;

    // 0x14113abf8: mov rdx, r13
    rdx = v5053;

    // 0x14113abfb: or rdx, r11
    rdx = t188;

    // 0x14113abfe: imul r8, rdx
    r8 = t189;

    // 0x14113ac02: add r8, rsi
    r8 = v5390;

    // 0x14113ac07: sub r12, qword ptr [rbp - 0x38]
    r12 = t190;

    // 0x14113ac0b: mov r14b, byte ptr [rbp - 1]
    r14 = t191;

    // 0x14113ac12: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4143;

    // 0x14113ac16: or rsi, qword ptr [rbp - 0x68]
    rsi = t192;

    // 0x14113ac1a: mov r15, qword ptr [rbp - 0x88]
    r15 = v3651;

    // 0x14113ac2f: setne sil
    rsi = t193;

    // 0x14113ac3d: mov r11, qword ptr [rbp - 0x80]
    r11 = v3842;

    // 0x14113ac41: imul r9, r11
    r9 = t194;

    // 0x14113ac4f: add r8, r9
    r8 = t195;

    // 0x14113ac52: imul r8, qword ptr [rbp - 0x20]
    r8 = t196;

    // 0x14113ac57: or sil, r14b
    rsi = t193;

    // 0x14113ac5a: and sil, bl
    rsi = t197;

    // 0x14113ac5d: sub r9, r8
    r9 = t198;

    // 0x14113ac6a: add rbx, r9
    rbx = t199;

    // 0x14113ac6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v4570;

    // 0x14113ac71: imul rbx, r14
    rbx = v5513;

    // 0x14113ac75: mov r10, qword ptr [rbp - 0x28]
    r10 = v4918;

    // 0x14113ac79: or r14, r10
    r14 = v5521;

    // 0x14113ac7c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4603;

    // 0x14113ac80: or r14, rcx
    r14 = v5529;

    // 0x14113ac87: or r14, rsi
    r14 = v5538;

    // 0x14113ac8a: or r14, r13
    r14 = t200;

    // 0x14113ac8d: imul r14, r12
    r14 = t201;

    // 0x14113ac91: add r14, qword ptr [rbp - 0x38]
    r14 = t202;

    // 0x14113ac9c: or rdx, rax
    rdx = t203;

    // 0x14113aca9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3557;

    // 0x14113acad: imul rax, r14
    rax = t204;

    // 0x14113acbe: imul rsi, r14
    rsi = t205;

    // 0x14113acc2: imul rsi, rdx
    rsi = t206;

    // 0x14113acc6: add rsi, rax
    rsi = t207;

    // 0x14113acd0: imul rdx, qword ptr [rbp - 0x98]
    rdx = t208;

    // 0x14113acd8: add rdx, rax
    rdx = t209;

    // 0x14113acf4: sub rdi, rax
    rdi = v5111;

    // 0x14113ad01: add rdx, rdi
    rdx = t210;

    // 0x14113ad04: add rax, qword ptr [rbp - 0x48]
    rax = v3682;

    // 0x14113ad15: imul rdx, r13
    rdx = t211;

    // 0x14113ad19: add rsi, rdx
    rsi = t212;

    // 0x14113ad2d: imul rax, r11
    rax = t213;

    // 0x14113ad31: sub r9, rbx
    r9 = t214;

    // 0x14113ad3e: add rdx, r9
    rdx = t215;

    // 0x14113ad45: sub r9, rdx
    r9 = v5737;

    // 0x14113ad52: add rsi, r9
    rsi = t216;

    // 0x14113ad55: imul rsi, r10
    rsi = v5769;

    // 0x14113ad59: sub r9, rsi
    r9 = t217;

    // 0x14113ad66: add rdi, r9
    rdi = t218;

    // 0x14113ad69: imul rdi, r13
    rdi = t219;

    // 0x14113ad6d: add rax, qword ptr [rbp - 0xa8]
    rax = t220;

    // 0x14113ad74: add rax, r8
    rax = t221;

    // 0x14113ad77: add rax, rbx
    rax = t222;

    // 0x14113ad7a: add rax, rdx
    rax = v5819;

    // 0x14113ad7d: add rax, rsi
    rax = t223;

    // 0x14113ad80: add rax, rdi
    rax = t224;

    // 0x14113ad8d: add rdx, rax
    rdx = t225;

    // 0x14113ad90: add rdx, qword ptr [rbp - 0x18]
    rdx = t226;

    // 0x14113ad94: mov r12, r15
    r12 = v5430;

    // 0x14113ad9e: pop rbp
    rbp = v2057;

    // 0x140486a53: mov rsp, r12
    rsp = v5869;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5329;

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
    rax = v5394;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5565;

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
    rbx = v5616;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5639;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140486a63: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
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
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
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

    // 0x1403bfe42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402181f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140218207: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14021821c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf3;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0x35;
    *(uint8_t*)0x7fff001fefe4 = 0x76;
    *(uint8_t*)0x7fff001fefe3 = 0x57;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0x58;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14113a38b: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14113a3c5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8454487d6eb6432d;

    // 0x14113a3c8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14113a3d8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8454487d6eb6432e;

    // 0x14113a3e1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x14113a417: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2bd1dc58dc6f782c;

    // 0x14113a448: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2919;

    // 0x14113a46c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x14113a4f2: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3174;

    // 0x14113a4f8: adc edi, edx
    *(bytes<0>*)<sym> = t311;

    // 0x14113a505: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3214;

    // 0x14113a50c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113a520: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t312;
    *(uint8_t*)0x7fff001feda6 = t313;
    *(uint8_t*)0x7fff001feda5 = t314;
    *(uint8_t*)0x7fff001feda4 = t315;
    *(uint8_t*)0x7fff001feda3 = t316;
    *(uint8_t*)0x7fff001feda2 = t317;
    *(uint8_t*)0x7fff001feda1 = t318;
    *(uint64_t*)0x7fff001feda0 = v3252;

    // 0x14113a629: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v3557;

    // 0x14113a643: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t326;
    *(uint8_t*)0x7fff001fed9e = t327;
    *(uint8_t*)0x7fff001fed9d = t328;
    *(uint8_t*)0x7fff001fed9c = t329;
    *(uint8_t*)0x7fff001fed9b = t330;
    *(uint8_t*)0x7fff001fed9a = t331;
    *(uint8_t*)0x7fff001fed99 = t332;
    *(uint64_t*)0x7fff001fed98 = v3576;

    // 0x14113a68f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3651;

    // 0x14113a699: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xa2;
    *(uint8_t*)0x7fff001fedee = 0x46;
    *(uint8_t*)0x7fff001feded = 0x8b;
    *(uint8_t*)0x7fff001fedec = 0x6c;
    *(uint8_t*)0x7fff001fedeb = 0x33;
    *(uint8_t*)0x7fff001fedea = 0x9f;
    *(uint8_t*)0x7fff001fede9 = 0x1d;
    *(uint64_t*)0x7fff001fede8 = v3682;

    // 0x14113a6a1: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t333;
    *(uint8_t*)0x7fff001fedbe = t334;
    *(uint8_t*)0x7fff001fedbd = t335;
    *(uint8_t*)0x7fff001fedbc = t336;
    *(uint8_t*)0x7fff001fedbb = t337;
    *(uint8_t*)0x7fff001fedba = t338;
    *(uint8_t*)0x7fff001fedb9 = t339;
    *(uint64_t*)0x7fff001fedb8 = v3695;

    // 0x14113a6b0: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t340;
    *(uint8_t*)0x7fff001fedc6 = t341;
    *(uint8_t*)0x7fff001fedc5 = t342;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint8_t*)0x7fff001fedc3 = t344;
    *(uint8_t*)0x7fff001fedc2 = t345;
    *(uint8_t*)0x7fff001fedc1 = t346;
    *(uint64_t*)0x7fff001fedc0 = v3710;

    // 0x14113a6bb: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t347;
    *(uint8_t*)0x7fff001fee1e = t348;
    *(uint8_t*)0x7fff001fee1d = t349;
    *(uint8_t*)0x7fff001fee1c = t350;
    *(uint8_t*)0x7fff001fee1b = t351;
    *(uint8_t*)0x7fff001fee1a = t352;
    *(uint8_t*)0x7fff001fee19 = t353;
    *(uint64_t*)0x7fff001fee18 = v3723;

    // 0x14113a6c6: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x4a;
    *(uint8_t*)0x7fff001fedfe = 0x9a;
    *(uint8_t*)0x7fff001fedfd = 0xe1;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0x2b;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xcf;
    *(uint64_t*)0x7fff001fedf8 = v3736;

    // 0x14113a6d4: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = t354;
    *(uint8_t*)0x7fff001ff00e = t355;
    *(uint8_t*)0x7fff001ff00d = t356;
    *(uint8_t*)0x7fff001ff00c = t357;
    *(uint8_t*)0x7fff001ff00b = t358;
    *(uint8_t*)0x7fff001ff00a = t359;
    *(uint8_t*)0x7fff001ff009 = t360;
    *(uint64_t*)0x7fff001ff008 = v3352;

    // 0x14113a6ee: cmp r12, rax
    *(bytes<0>*)<sym> = t361;

    // 0x14113a71c: and ebx, r9d
    *(bytes<0>*)<sym> = t362;

    // 0x14113a722: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v3842;

    // 0x14113a7c3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4032;

    // 0x14113a7ce: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v4049;

    // 0x14113a817: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v4143;

    // 0x14113a81f: movzx ecx, dl
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x14113a822: and r12d, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x14113a874: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6ba70dd6e8fdd186;

    // 0x14113a97c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4570;

    // 0x14113a990: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4603;

    // 0x14113a9c0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xf4;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0xf2;
    *(uint8_t*)0x7fff001feddb = 0x10;
    *(uint8_t*)0x7fff001fedda = 0x92;
    *(uint8_t*)0x7fff001fedd9 = 0x60;
    *(uint64_t*)0x7fff001fedd8 = v4670;

    // 0x14113aa94: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4918;

    // 0x14113aaf6: cmp r15, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x14113aafd: movzx ecx, dil
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x14113ab01: and r13d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x14113ab6d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v5192;

    // 0x14113ab78: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t398;
    *(uint8_t*)0x7fff001fee16 = t399;
    *(uint8_t*)0x7fff001fee15 = t400;
    *(uint8_t*)0x7fff001fee14 = t401;
    *(uint8_t*)0x7fff001fee13 = t402;
    *(uint8_t*)0x7fff001fee12 = t403;
    *(uint8_t*)0x7fff001fee11 = t404;
    *(uint64_t*)0x7fff001fee10 = v5215;

    // 0x14113ac21: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v5200;

    // 0x14113ac24: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
    *(uint64_t*)0x7fff001fee48 = v5329;

    // 0x14113ac28: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
    *(uint64_t*)0x7fff001fef30 = v5394;

    // 0x14113ac95: mov qword ptr [r15 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
    *(uint64_t*)0x7fff001fef40 = v5565;

    // 0x14113acc9: mov qword ptr [r15 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v5616;

    // 0x14113acdb: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v5639;

    // 0x14113ad1c: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v5712;

    // 0x140486a56: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x140486a5b;

    // 0x140486a63: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x140486a67;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;
```
