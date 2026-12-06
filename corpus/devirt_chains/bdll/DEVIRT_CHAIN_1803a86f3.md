# Devirtualized pseudocode — chain bdll_1803a86f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a86f3` |
| seed | `0xfa10da3890a7f6f` |
| insns_emulated | `10000` |
| expected_insns | `617` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47e0668` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 19081 |
| stmts after lifting | 20288 |
| constant-only writes before fold | 18926 |
| constant-only writes after fold  | 18926 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 18420 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47e066a
```

## CSE common sub-expressions

```
    t1 = (v2969 ^ v2967)
    t2 = (v2971 * v2967)
    t3 = (v2982 >> 0x3c)
    t4 = (v2991 >> 0x20)
    t5 = (v2993 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
    t6 = (v3009 ^ v3007)
    t7 = (v3011 * v3007)
    t8 = (v3022 >> 0x3c)
    t9 = (v3031 >> 0x20)
   t10 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t11 = (v3000 ^ v2978)
   t12 = (v3047 * v2967)
   t13 = (v3040 ^ v3018)
   t14 = (v3058 * v3007)
   t15 = (v3071 ^ v3069)
   t16 = (v3073 * v3069)
   t17 = (v3084 >> 0x3c)
   t18 = (v3093 >> 0x20)
   t19 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
   t20 = (v3102 ^ v3080)
   t21 = (v3109 * v3069)
   t22 = (v3116 ^ v3054)
   t23 = (v3129 ^ v3127)
   t24 = (v3131 * v3127)
   t25 = (v3142 >> 0x3c)
   t26 = (v3151 >> 0x20)
   t27 = (v3153 >> (zext<64>(extract<7:0>(v3144)) & 0x3f))
   t28 = (v3167 ^ v3120)
   t29 = (v3065 ^ v3054)
   t30 = (v3160 ^ v3138)
   t31 = (v3201 + v3176)
   t32 = (v3194 * v3127)
   t33 = (v3211 ^ v3054)
   t34 = (v3222 ^ v3215)
   t35 = (v3224 | v3169)
   t36 = concat(0x0, ((v3243 == 1) ? 0x1 : 0x0))
   t37 = (v3249 ^ v3247)
   t38 = (v3251 * v3247)
   t39 = (v3262 >> 0x3c)
   t40 = (v3271 >> 0x20)
   t41 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t42 = (v3280 ^ v3258)
   t43 = (v3287 * v3247)
   t44 = (v3294 ^ v3054)
   t45 = concat(0x0, ((v3320 == 1) ? 0x1 : 0x0))
   t46 = (v3328 ^ v3326)
   t47 = (v3330 * v3326)
   t48 = (v3341 >> 0x3c)
   t49 = (v3350 >> 0x20)
   t50 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t51 = zext<?>(v3366)
   t52 = (v3359 ^ v3337)
   t53 = (v3387 * v3326)
   t54 = (v3400 ^ v3398)
   t55 = (v3402 * v3398)
   t56 = (v3413 >> 0x3c)
   t57 = (v3422 >> 0x20)
   t58 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t59 = (v3431 ^ v3409)
   t60 = (v3438 * v3398)
   t61 = (v3394 ^ v3445)
   t62 = (v3456 ^ v3449)
   t63 = (v3467 ^ v3465)
   t64 = (v3469 * v3465)
   t65 = (v3480 >> 0x3c)
   t66 = (v3489 >> 0x20)
   t67 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t68 = (v3498 ^ v3476)
   t69 = (v3505 * v3465)
   t70 = (v3512 ^ v3445)
   t71 = (v3525 ^ v3523)
   t72 = (v3527 * v3523)
   t73 = (v3538 >> 0x3c)
   t74 = (v3547 >> 0x20)
   t75 = (v3549 >> (zext<64>(extract<7:0>(v3540)) & 0x3f))
   t76 = (v3563 ^ v3516)
   t77 = (v3565 | v3458)
   t78 = (v3556 ^ v3534)
   t79 = (v3579 * v3523)
   t80 = (v3586 ^ v3445)
   t81 = (v3597 ^ v3590)
   t82 = (v3203 * v3374)
   t83 = (v3630 - v3606)
   t84 = (v3599 | v3572)
   t85 = concat(0x0, ((v3656 == 1) ? 0x1 : 0x0))
   t86 = (v3664 ^ v3662)
   t87 = (v3666 * v3662)
   t88 = (v3677 >> 0x3c)
   t89 = (v3686 >> 0x20)
   t90 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
   t91 = (v3695 ^ v3673)
   t92 = (v3720 * v3662)
   t93 = (v3727 ^ v3445)
   t94 = (v3757 - v3749)
   t95 = (v3767 + v3759)
   t96 = (v3807 ^ v3805)
   t97 = (v3809 * v3805)
   t98 = (v3820 >> 0x3c)
   t99 = (v3829 >> 0x20)
  t100 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
  t101 = (v3847 ^ v3845)
  t102 = (v3849 * v3845)
  t103 = (v3860 >> 0x3c)
  t104 = (v3869 >> 0x20)
  t105 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
  t106 = (v3838 ^ v3816)
  t107 = (v3885 * v3805)
  t108 = (v3878 ^ v3856)
  t109 = (v3896 * v3845)
  t110 = (v3892 ^ v3903)
  t111 = (v3914 ^ v3907)
  t112 = (v3925 ^ v3923)
  t113 = (v3927 * v3923)
  t114 = (v3938 >> 0x3c)
  t115 = (v3947 >> 0x20)
  t116 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
  t117 = (v3956 ^ v3934)
  t118 = (v3963 * v3923)
  t119 = (v3970 ^ v3903)
  t120 = (v3981 ^ v3974)
  t121 = (v3999 - v3801)
  t122 = (v3983 | v3916)
  t123 = concat(0xbb38f, ((v4044 == 1) ? 0x1 : 0x0))
  t124 = (v4050 ^ v4048)
  t125 = (v4052 * v4048)
  t126 = (v4063 >> 0x3c)
  t127 = (v4072 >> 0x20)
  t128 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
  t129 = (v4081 ^ v4059)
  t130 = (v4088 * v4048)
  t131 = (v4095 ^ v3903)
  t132 = concat(0x0, ((v4128 == 1) ? 0x1 : 0x0))
  t133 = (v4136 ^ v4134)
  t134 = (v4138 * v4134)
  t135 = (v4149 >> 0x3c)
  t136 = (v4158 >> 0x20)
  t137 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
  t138 = (v4167 ^ v4145)
  t139 = (v4194 * v4134)
  t140 = (v4201 ^ v3903)
  t141 = (v4223 - v3801)
  t142 = (v4254 + v4233)
  t143 = (v4324 ^ v4320)
  t144 = (v4326 * v4320)
  t145 = (v4337 >> 0x3c)
  t146 = (v4346 >> 0x20)
  t147 = (v4348 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
  t148 = (v4355 ^ v4333)
  t149 = (v4362 * v4320)
  t150 = (v4375 ^ v4373)
  t151 = (v4377 * v4373)
  t152 = (v4388 >> 0x3c)
  t153 = (v4397 >> 0x20)
  t154 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
  t155 = (v4406 ^ v4384)
  t156 = (v4413 * v4373)
  t157 = (v4420 ^ v4369)
  t158 = (v4433 ^ v4431)
  t159 = (v4435 * v4431)
  t160 = (v4446 >> 0x3c)
  t161 = (v4455 >> 0x20)
  t162 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
  t163 = (v4471 ^ v4424)
  t164 = (v4464 ^ v4442)
  t165 = (v4480 * v4431)
  t166 = (v4487 ^ v4369)
  t167 = (v4498 ^ v4491)
  t168 = (v4500 | v4473)
  t169 = (v4516 ^ v4514)
  t170 = (v4518 * v4514)
  t171 = (v4529 >> 0x3c)
  t172 = (v4538 >> 0x20)
  t173 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
  t174 = (v4547 ^ v4525)
  t175 = (v4554 * v4514)
  t176 = (v4561 ^ v4369)
  t177 = (v4572 ^ v4565)
  t178 = (v4600 - v4592)
  t179 = (v4574 | v4507)
  t180 = concat(0x0, ((v4639 == 1) ? 0x1 : 0x0))
  t181 = (v4322 ^ v4709)
  t182 = (v4711 * v4709)
  t183 = (v4722 >> 0x3c)
  t184 = (v4731 >> 0x20)
  t185 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
  t186 = (v4740 ^ v4718)
  t187 = (v4784 * v4791)
  t188 = (v4793 ^ v4369)
  t189 = (v4804 - v3801)
  t190 = (v4838 + v4830)
  t191 = (v4592 + v4643)
  t192 = (v4864 + v4856)
  t193 = (v5017 * v5010)
  t194 = (v4671 - v3803)
  t195 = (v5061 * v5010)
  t196 = (v5069 + v3803)
  t197 = (v4673 - v4951)
  t198 = (v5092 * v5010)
  t199 = (v5100 + v4951)
  t200 = (v5125 * v5010)
  t201 = (v5188 + v3731)
  t202 = (v5206 & v5204)
  t203 = (0xc + v3803)
  t204 = (v5215 & v5204)
  t205 = (v3803 >> 0x23)
  t206 = zext<?>(v5243)
  t207 = (v5244 << 0x23)
  t208 = (v5252 | v5217)
  t209 = (v5282 + v5274)
  t210 = (v5296 + v4797)
  t211 = (v5354 + v5346)
  t212 = (v5423 * v5425)
  t213 = (v5427 + v5431)
  t214 = (v5431 - v5441)
  t215 = (v5451 + v5443)
  t216 = (v5467 - v5441)
  t217 = (v5487 + v5485)
  t218 = (v5441 + v5176)
  t219 = (v5513 + v5505)
  t220 = (v5548 * v5425)
  t221 = (v5554 + v5550)
  t222 = (v5576 + v5568)
  t223 = (v5598 + v5590)
  t224 = (v5620 + v5612)
  t225 = (v5642 + v5634)
  t226 = (v5664 + v5656)
  t227 = (v5726 + v5718)
  t228 = (v5728 + v4878)
  t229 = (v5932 << 0x34)
  t230 = (v5997 | v5788)
  t231 = (v6079 << 0x14)
  t232 = (v7072 ^ v7070)
  t233 = (v7074 * v7070)
  t234 = (v7085 >> 0x3c)
  t235 = (v7094 >> 0x20)
  t236 = (v7096 >> (zext<64>(extract<7:0>(v7087)) & 0x3f))
  t237 = (v7103 ^ v7081)
  t238 = (v7110 * v7070)
  t239 = (v7125 ^ v7123)
  t240 = (v7127 * v7123)
  t241 = (v7138 >> 0x3c)
  t242 = (v7147 >> 0x20)
  t243 = (v7149 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t244 = (v7156 ^ v7134)
  t245 = (v7172 ^ v7170)
  t246 = (v7174 * v7170)
  t247 = (v7185 >> 0x3c)
  t248 = (v7194 >> 0x20)
  t249 = (v7196 >> (zext<64>(extract<7:0>(v7187)) & 0x3f))
  t250 = (v7163 * v7123)
  t251 = (v7203 ^ v7181)
  t252 = (v7214 * v7170)
  t253 = (v7221 ^ v7210)
  t254 = (v7234 ^ v7232)
  t255 = (v7236 * v7232)
  t256 = (v7247 >> 0x3c)
  t257 = (v7256 >> 0x20)
  t258 = (v7258 >> (zext<64>(extract<7:0>(v7249)) & 0x3f))
  t259 = (v7272 ^ v7225)
  t260 = (v7265 ^ v7243)
  t261 = (v7281 * v7232)
  t262 = (v7288 ^ v7210)
  t263 = (v7299 ^ v7292)
  t264 = (v7121 ^ v7210)
  t265 = (v7326 + v7308)
  t266 = (v7301 | v7274)
  t267 = concat(0x0, ((v7348 == 1) ? 0x1 : 0x0))
  t268 = (v6972 ^ v7352)
  t269 = (v7354 * v7352)
  t270 = (v7365 >> 0x3c)
  t271 = (v7374 >> 0x20)
  t272 = (v7376 >> (zext<64>(extract<7:0>(v7367)) & 0x3f))
  t273 = (v7383 ^ v7361)
  t274 = (v7390 * v7352)
  t275 = (v7397 ^ v7210)
  t276 = concat(0x0, ((v7416 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v7422)
  t278 = (v7447 ^ v7445)
  t279 = (v7449 * v7445)
  t280 = (v7460 >> 0x3c)
  t281 = (v7469 >> 0x20)
  t282 = (v7471 >> (zext<64>(extract<7:0>(v7462)) & 0x3f))
  t283 = (v7478 ^ v7456)
  t284 = (v7494 ^ v7492)
  t285 = (v7496 * v7492)
  t286 = (v7507 >> 0x3c)
  t287 = (v7516 >> 0x20)
  t288 = (v7518 >> (zext<64>(extract<7:0>(v7509)) & 0x3f))
  t289 = (v7485 * v7445)
  t290 = (v7525 ^ v7503)
  t291 = (v7536 * v7492)
  t292 = (v7532 ^ v7543)
  t293 = (v7556 ^ v7554)
  t294 = (v7558 * v7554)
  t295 = (v7569 >> 0x3c)
  t296 = (v7578 >> 0x20)
  t297 = (v7580 >> (zext<64>(extract<7:0>(v7571)) & 0x3f))
  t298 = (v7594 ^ v7547)
  t299 = (v7587 ^ v7565)
  t300 = (v7603 * v7554)
  t301 = (v7610 ^ v7543)
  t302 = (v7621 ^ v7614)
  t303 = (v7328 * v7430)
  t304 = (v7643 - v7630)
  t305 = (v7623 | v7596)
  t306 = concat(extract<63:8>(v7670), ((v7675 == 1) ? 0x1 : 0x0))
  t307 = (v7681 ^ v7679)
  t308 = (v7683 * v7679)
  t309 = (v7694 >> 0x3c)
  t310 = (v7705 >> 0x20)
  t311 = (v7707 >> (zext<64>(extract<7:0>(v7696)) & 0x3f))
  t312 = concat(extract<63:8>(v7670), 0x0)
  t313 = (v7714 ^ v7690)
  t314 = (v7728 * v7679)
  t315 = (v7735 ^ v7543)
  t316 = concat(0x0, ((v7761 == 1) ? 0x1 : 0x0))
  t317 = (v7443 ^ v7767)
  t318 = (v7769 * v7767)
  t319 = (v7780 >> 0x3c)
  t320 = (v7789 >> 0x20)
  t321 = (v7791 >> (zext<64>(extract<7:0>(v7782)) & 0x3f))
  t322 = (v7798 ^ v7776)
  t323 = (v7825 * v7767)
  t324 = (v7832 ^ v7543)
  t325 = (v7862 - v7854)
  t326 = (v7872 + v7864)
  t327 = (v7886 - v7854)
  t328 = (v7908 ^ v7906)
  t329 = (v7910 * v7906)
  t330 = (v7921 >> 0x3c)
  t331 = (v7930 >> 0x20)
  t332 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
  t333 = (v7939 ^ v7917)
  t334 = (v7955 ^ v7953)
  t335 = (v7957 * v7953)
  t336 = (v7968 >> 0x3c)
  t337 = (v7977 >> 0x20)
  t338 = (v7979 >> (zext<64>(extract<7:0>(v7970)) & 0x3f))
  t339 = (v7946 * v7906)
  t340 = (v7986 ^ v7964)
  t341 = (v7997 * v7953)
  t342 = (v7993 ^ v8004)
  t343 = (v8017 ^ v8015)
  t344 = (v8019 * v8015)
  t345 = (v8030 >> 0x3c)
  t346 = (v8039 >> 0x20)
  t347 = (v8041 >> (zext<64>(extract<7:0>(v8032)) & 0x3f))
  t348 = (v8055 ^ v8008)
  t349 = (v8048 ^ v8026)
  t350 = (v8064 * v8015)
  t351 = (v8071 ^ v8004)
  t352 = (v8082 ^ v8075)
  t353 = (v8084 | v8057)
  t354 = (v8100 ^ v8098)
  t355 = (v8102 * v8098)
  t356 = (v8113 >> 0x3c)
  t357 = (v8122 >> 0x20)
  t358 = (v8124 >> (zext<64>(extract<7:0>(v8115)) & 0x3f))
  t359 = (v8131 ^ v8109)
  t360 = (v8138 * v8098)
  t361 = (v8145 ^ v8004)
  t362 = (v8156 ^ v8149)
  t363 = (v8158 | v8091)
  t364 = concat(0x0, ((v8205 == 1) ? 0x1 : 0x0))
  t365 = (v8211 ^ v8209)
  t366 = (v8213 * v8209)
  t367 = (v8224 >> 0x3c)
  t368 = (v8233 >> 0x20)
  t369 = (v8235 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t370 = (v8242 ^ v8220)
  t371 = (v8249 * v8209)
  t372 = (v8256 ^ v8004)
  t373 = (v8267 - v7854)
  t374 = (v8293 + v8285)
  t375 = (v7854 + v8303)
  t376 = (v8340 + v8332)
  t377 = (v8403 + v8363)
  t378 = (v8430 - v7904)
  t379 = (v8373 - v7904)
  t380 = (v8676 + v7904)
  t381 = (v8752 + v8750)
  t382 = (v8773 - v8754)
  t383 = (v8797 - v8789)
  t384 = (v8260 - v8789)
  t385 = (v8829 + v8821)
  t386 = (v8852 * v7423)
  t387 = (v8858 + v8854)
  t388 = (v8882 + v8874)
  t389 = (v8952 - v8614)
  t390 = (v8970 + v8962)
  t391 = (v9077 + v9069)
  t392 = (v9108 + v7836)
  t393 = (v9135 * v7423)
  t394 = (v9149 + v9141)
  t395 = (v9187 + v9179)
  t396 = (v9189 + v8411)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2051)
  t447 = extract<55:48>(v2051)
  t448 = extract<47:40>(v2051)
  t449 = extract<39:32>(v2051)
  t450 = extract<31:24>(v2051)
  t451 = extract<23:16>(v2051)
  t452 = extract<15:8>(v2051)
  t453 = extract<63:56>(v2247)
  t454 = extract<55:48>(v2247)
  t455 = extract<47:40>(v2247)
  t456 = extract<39:32>(v2247)
  t457 = extract<31:24>(v2247)
  t458 = extract<23:16>(v2247)
  t459 = extract<15:8>(v2247)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v3176)
  t482 = extract<55:48>(v3176)
  t483 = extract<47:40>(v3176)
  t484 = extract<39:32>(v3176)
  t485 = extract<31:24>(v3176)
  t486 = extract<23:16>(v3176)
  t487 = extract<15:8>(v3176)
  t488 = (v3298 - v3305)
  t489 = (extract<31:0>(v3324) & extract<31:0>(v3245))
  t490 = extract<63:56>(v3367)
  t491 = extract<55:48>(v3367)
  t492 = extract<47:40>(v3367)
  t493 = extract<39:32>(v3367)
  t494 = extract<31:24>(v3366)
  t495 = extract<23:16>(v3366)
  t496 = extract<15:8>(v3366)
  t497 = extract<63:56>(v3731)
  t498 = extract<55:48>(v3731)
  t499 = extract<47:40>(v3731)
  t500 = extract<39:32>(v3731)
  t501 = extract<31:24>(v3731)
  t502 = extract<23:16>(v3731)
  t503 = extract<15:8>(v3731)
  t504 = extract<63:56>(v3801)
  t505 = extract<55:48>(v3801)
  t506 = extract<47:40>(v3801)
  t507 = extract<39:32>(v3801)
  t508 = extract<31:24>(v3801)
  t509 = extract<23:16>(v3801)
  t510 = extract<15:8>(v3801)
  t511 = (v4106 - v4113)
  t512 = extract<63:56>(v4205)
  t513 = extract<55:48>(v4205)
  t514 = extract<47:40>(v4205)
  t515 = extract<39:32>(v4205)
  t516 = extract<31:24>(v4205)
  t517 = extract<23:16>(v4205)
  t518 = extract<15:8>(v4205)
  t519 = extract<63:56>(v4878)
  t520 = extract<55:48>(v4878)
  t521 = extract<47:40>(v4878)
  t522 = extract<39:32>(v4878)
  t523 = extract<31:24>(v4878)
  t524 = extract<23:16>(v4878)
  t525 = extract<15:8>(v4878)
  t526 = extract<63:56>(v5029)
  t527 = extract<55:48>(v5029)
  t528 = extract<47:40>(v5029)
  t529 = extract<39:32>(v5029)
  t530 = extract<31:24>(v5029)
  t531 = extract<23:16>(v5029)
  t532 = extract<15:8>(v5029)
  t533 = extract<63:56>(v5073)
  t534 = extract<55:48>(v5073)
  t535 = extract<47:40>(v5073)
  t536 = extract<39:32>(v5073)
  t537 = extract<31:24>(v5073)
  t538 = extract<23:16>(v5073)
  t539 = extract<15:8>(v5073)
  t540 = extract<63:56>(v5104)
  t541 = extract<55:48>(v5104)
  t542 = extract<47:40>(v5104)
  t543 = extract<39:32>(v5104)
  t544 = extract<31:24>(v5104)
  t545 = extract<23:16>(v5104)
  t546 = extract<15:8>(v5104)
  t547 = extract<63:56>(v5137)
  t548 = extract<55:48>(v5137)
  t549 = extract<47:40>(v5137)
  t550 = extract<39:32>(v5137)
  t551 = extract<31:24>(v5137)
  t552 = extract<23:16>(v5137)
  t553 = extract<15:8>(v5137)
  t554 = (v5217 - v5208)
  t555 = (extract<31:0>(v5228) + zext<?>(v5237))
  t556 = extract<63:56>(v5529)
  t557 = extract<55:48>(v5529)
  t558 = extract<47:40>(v5529)
  t559 = extract<39:32>(v5529)
  t560 = extract<31:24>(v5529)
  t561 = extract<23:16>(v5529)
  t562 = extract<15:8>(v5529)
  t563 = extract<63:56>(v5794)
  t564 = extract<55:48>(v5794)
  t565 = extract<47:40>(v5794)
  t566 = extract<39:32>(v5794)
  t567 = extract<31:24>(v5794)
  t568 = extract<23:16>(v5794)
  t569 = extract<15:8>(v5794)
  t570 = extract<63:56>(v5798)
  t571 = extract<55:48>(v5798)
  t572 = extract<47:40>(v5798)
  t573 = extract<39:32>(v5798)
  t574 = extract<31:24>(v5798)
  t575 = extract<23:16>(v5798)
  t576 = extract<15:8>(v5798)
  t577 = extract<63:56>(v5814)
  t578 = extract<55:48>(v5814)
  t579 = extract<47:40>(v5814)
  t580 = extract<39:32>(v5814)
  t581 = extract<31:24>(v5814)
  t582 = extract<23:16>(v5814)
  t583 = extract<15:8>(v5814)
  t584 = extract<63:56>(v5772)
  t585 = extract<55:48>(v5772)
  t586 = extract<47:40>(v5772)
  t587 = extract<39:32>(v5772)
  t588 = extract<31:24>(v5772)
  t589 = extract<23:16>(v5772)
  t590 = extract<15:8>(v5772)
  t591 = extract<63:56>(v5806)
  t592 = extract<55:48>(v5806)
  t593 = extract<47:40>(v5806)
  t594 = extract<39:32>(v5806)
  t595 = extract<31:24>(v5806)
  t596 = extract<23:16>(v5806)
  t597 = extract<15:8>(v5806)
  t598 = (v5930 - v6019)
  t599 = extract<63:56>(v5930)
  t600 = extract<55:48>(v5930)
  t601 = extract<47:40>(v5930)
  t602 = extract<39:32>(v5930)
  t603 = extract<31:24>(v5930)
  t604 = extract<23:16>(v5930)
  t605 = extract<15:8>(v5930)
  t606 = (v6083 - 0xf)
  t607 = extract<63:56>(v6150)
  t608 = extract<55:48>(v6150)
  t609 = extract<47:40>(v6150)
  t610 = extract<39:32>(v6150)
  t611 = extract<31:24>(v6150)
  t612 = extract<23:16>(v6150)
  t613 = extract<15:8>(v6150)
  t614 = extract<63:56>(v6106)
  t615 = extract<55:48>(v6106)
  t616 = extract<47:40>(v6106)
  t617 = extract<39:32>(v6106)
  t618 = extract<31:24>(v6106)
  t619 = extract<23:16>(v6106)
  t620 = extract<15:8>(v6106)
  t621 = extract<63:56>(v6083)
  t622 = extract<55:48>(v6083)
  t623 = extract<47:40>(v6083)
  t624 = extract<39:32>(v6083)
  t625 = extract<31:24>(v6083)
  t626 = extract<23:16>(v6083)
  t627 = extract<15:8>(v6083)
  t628 = extract<63:56>(v6230)
  t629 = extract<55:48>(v6230)
  t630 = extract<47:40>(v6230)
  t631 = extract<39:32>(v6230)
  t632 = extract<31:24>(v6230)
  t633 = extract<23:16>(v6230)
  t634 = extract<15:8>(v6230)
  t635 = extract<63:56>(v6147)
  t636 = extract<55:48>(v6147)
  t637 = extract<47:40>(v6147)
  t638 = extract<39:32>(v6147)
  t639 = extract<31:24>(v6147)
  t640 = extract<23:16>(v6147)
  t641 = extract<15:8>(v6147)
  t642 = extract<63:56>(v6090)
  t643 = extract<55:48>(v6090)
  t644 = extract<47:40>(v6090)
  t645 = extract<39:32>(v6090)
  t646 = extract<31:24>(v6090)
  t647 = extract<23:16>(v6090)
  t648 = extract<15:8>(v6090)
  t649 = extract<63:56>(v6092)
  t650 = extract<55:48>(v6092)
  t651 = extract<47:40>(v6092)
  t652 = extract<39:32>(v6092)
  t653 = extract<31:24>(v6092)
  t654 = extract<23:16>(v6092)
  t655 = extract<15:8>(v6092)
  t656 = extract<63:56>(v6162)
  t657 = extract<55:48>(v6162)
  t658 = extract<47:40>(v6162)
  t659 = extract<39:32>(v6162)
  t660 = extract<31:24>(v6162)
  t661 = extract<23:16>(v6162)
  t662 = extract<15:8>(v6162)
  t663 = extract<63:56>(v6159)
  t664 = extract<55:48>(v6159)
  t665 = extract<47:40>(v6159)
  t666 = extract<39:32>(v6159)
  t667 = extract<31:24>(v6159)
  t668 = extract<23:16>(v6159)
  t669 = extract<15:8>(v6159)
  t670 = extract<63:56>(v6357)
  t671 = extract<55:48>(v6357)
  t672 = extract<47:40>(v6357)
  t673 = extract<39:32>(v6357)
  t674 = extract<31:24>(v6357)
  t675 = extract<23:16>(v6357)
  t676 = extract<15:8>(v6357)
  t677 = extract<63:56>(v6354)
  t678 = extract<55:48>(v6354)
  t679 = extract<47:40>(v6354)
  t680 = extract<39:32>(v6354)
  t681 = extract<31:24>(v6354)
  t682 = extract<23:16>(v6354)
  t683 = extract<15:8>(v6354)
  t684 = extract<63:56>(v6153)
  t685 = extract<55:48>(v6153)
  t686 = extract<47:40>(v6153)
  t687 = extract<39:32>(v6153)
  t688 = extract<31:24>(v6153)
  t689 = extract<23:16>(v6153)
  t690 = extract<15:8>(v6153)
  t691 = extract<63:56>(v5818)
  t692 = extract<55:48>(v5818)
  t693 = extract<47:40>(v5818)
  t694 = extract<39:32>(v5818)
  t695 = extract<31:24>(v5818)
  t696 = extract<23:16>(v5818)
  t697 = extract<15:8>(v5818)
  t698 = extract<63:56>(v6518)
  t699 = extract<55:48>(v6518)
  t700 = extract<47:40>(v6518)
  t701 = extract<39:32>(v6518)
  t702 = extract<31:24>(v6518)
  t703 = extract<23:16>(v6518)
  t704 = extract<15:8>(v6518)
  t705 = extract<63:56>(v5828)
  t706 = extract<55:48>(v5828)
  t707 = extract<47:40>(v5828)
  t708 = extract<39:32>(v5828)
  t709 = extract<31:24>(v5828)
  t710 = extract<23:16>(v5828)
  t711 = extract<15:8>(v5828)
  t712 = extract<63:56>(v7308)
  t713 = extract<55:48>(v7308)
  t714 = extract<47:40>(v7308)
  t715 = extract<39:32>(v7308)
  t716 = extract<31:24>(v7308)
  t717 = extract<23:16>(v7308)
  t718 = extract<15:8>(v7308)
  t719 = (v7401 - v7408)
  t720 = (extract<31:0>(v7420) & extract<31:0>(v7350))
  t721 = extract<63:56>(v7423)
  t722 = extract<55:48>(v7423)
  t723 = extract<47:40>(v7423)
  t724 = extract<39:32>(v7423)
  t725 = extract<31:24>(v7422)
  t726 = extract<23:16>(v7422)
  t727 = extract<15:8>(v7422)
  t728 = (v7739 - v7746)
  t729 = extract<63:56>(v7836)
  t730 = extract<55:48>(v7836)
  t731 = extract<47:40>(v7836)
  t732 = extract<39:32>(v7836)
  t733 = extract<31:24>(v7836)
  t734 = extract<23:16>(v7836)
  t735 = extract<15:8>(v7836)
  t736 = extract<63:56>(v8377)
  t737 = extract<55:48>(v8377)
  t738 = extract<47:40>(v8377)
  t739 = extract<39:32>(v8377)
  t740 = extract<31:24>(v8377)
  t741 = extract<23:16>(v8377)
  t742 = extract<15:8>(v8377)
  t743 = extract<63:56>(v8411)
  t744 = extract<55:48>(v8411)
  t745 = extract<47:40>(v8411)
  t746 = extract<39:32>(v8411)
  t747 = extract<31:24>(v8411)
  t748 = extract<23:16>(v8411)
  t749 = extract<15:8>(v8411)
  t750 = extract<63:56>(v8363)
  t751 = extract<55:48>(v8363)
  t752 = extract<47:40>(v8363)
  t753 = extract<39:32>(v8363)
  t754 = extract<31:24>(v8363)
  t755 = extract<23:16>(v8363)
  t756 = extract<15:8>(v8363)
  t757 = extract<63:56>(v8680)
  t758 = extract<55:48>(v8680)
  t759 = extract<47:40>(v8680)
  t760 = extract<39:32>(v8680)
  t761 = extract<31:24>(v8680)
  t762 = extract<23:16>(v8680)
  t763 = extract<15:8>(v8680)
  t764 = extract<63:56>(v8754)
  t765 = extract<55:48>(v8754)
  t766 = extract<47:40>(v8754)
  t767 = extract<39:32>(v8754)
  t768 = extract<31:24>(v8754)
  t769 = extract<23:16>(v8754)
  t770 = extract<15:8>(v8754)
  t771 = extract<63:56>(v9087)
  t772 = extract<55:48>(v9087)
  t773 = extract<47:40>(v9087)
  t774 = extract<39:32>(v9087)
  t775 = extract<31:24>(v9087)
  t776 = extract<23:16>(v9087)
  t777 = extract<15:8>(v9087)
  t778 = extract<63:56>(v9116)
  t779 = extract<55:48>(v9116)
  t780 = extract<47:40>(v9116)
  t781 = extract<39:32>(v9116)
  t782 = extract<31:24>(v9116)
  t783 = extract<23:16>(v9116)
  t784 = extract<15:8>(v9116)
  t785 = extract<63:56>(v9255)
  t786 = extract<55:48>(v9255)
  t787 = extract<47:40>(v9255)
  t788 = extract<39:32>(v9255)
  t789 = extract<31:24>(v9255)
  t790 = extract<23:16>(v9255)
  t791 = extract<15:8>(v9255)
  t792 = extract<63:56>(v9259)
  t793 = extract<55:48>(v9259)
  t794 = extract<47:40>(v9259)
  t795 = extract<39:32>(v9259)
  t796 = extract<31:24>(v9259)
  t797 = extract<23:16>(v9259)
  t798 = extract<15:8>(v9259)
  t799 = extract<63:56>(v9275)
  t800 = extract<55:48>(v9275)
  t801 = extract<47:40>(v9275)
  t802 = extract<39:32>(v9275)
  t803 = extract<31:24>(v9275)
  t804 = extract<23:16>(v9275)
  t805 = extract<15:8>(v9275)
  t806 = extract<63:56>(v9233)
  t807 = extract<55:48>(v9233)
  t808 = extract<47:40>(v9233)
  t809 = extract<39:32>(v9233)
  t810 = extract<31:24>(v9233)
  t811 = extract<23:16>(v9233)
  t812 = extract<15:8>(v9233)
  t813 = extract<63:56>(v9267)
  t814 = extract<55:48>(v9267)
  t815 = extract<47:40>(v9267)
  t816 = extract<39:32>(v9267)
  t817 = extract<31:24>(v9267)
  t818 = extract<23:16>(v9267)
  t819 = extract<15:8>(v9267)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815f0103: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180752314: mov rbp, rsp
    rbp = v2770;

    // 0x18075231e: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180752323: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18075232b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180752360: mov rdx, rcx
    rdx = v2839;

    // 0x180752381: add r9, rsi
    r9 = v2871;

    // 0x1807523ac: add rsi, rdx
    rsi = v2940;

    // 0x1807523c0: mov rdi, r15
    rdi = v2792;

    // 0x1807523c3: xor rdi, rdx
    rdi = t1;

    // 0x1807523c6: imul rdi, rdx
    rdi = t2;

    // 0x1807523ca: mov rcx, rdi
    rcx = v2978;

    // 0x1807523cd: shr rcx, 0x3c
    rcx = t3;

    // 0x1807523d1: mov rsi, rdi
    rsi = v2978;

    // 0x1807523d4: shr rsi, 0x20
    rsi = t4;

    // 0x1807523d8: shr rsi, cl
    rsi = t5;

    // 0x1807523e5: mov r9, r15
    r9 = v2792;

    // 0x1807523e8: xor r9, r8
    r9 = t6;

    // 0x1807523eb: imul r9, r8
    r9 = t7;

    // 0x1807523ef: mov rcx, r9
    rcx = v3018;

    // 0x1807523f2: shr rcx, 0x3c
    rcx = t8;

    // 0x1807523f6: mov r10, r9
    r10 = v3018;

    // 0x1807523f9: shr r10, 0x20
    r10 = t9;

    // 0x1807523fd: shr r10, cl
    r10 = t10;

    // 0x180752400: xor rsi, rdi
    rsi = t11;

    // 0x180752403: imul rsi, rdx
    rsi = t12;

    // 0x180752407: xor r10, r9
    r10 = t13;

    // 0x18075240a: imul r10, r8
    r10 = t14;

    // 0x180752418: mov r8, r15
    r8 = v2792;

    // 0x18075241b: xor r8, rdi
    r8 = t15;

    // 0x18075241e: imul r8, rdi
    r8 = t16;

    // 0x180752422: mov rcx, r8
    rcx = v3080;

    // 0x180752425: shr rcx, 0x3c
    rcx = t17;

    // 0x180752429: mov rdx, r8
    rdx = v3080;

    // 0x18075242c: shr rdx, 0x20
    rdx = t18;

    // 0x180752430: shr rdx, cl
    rdx = t19;

    // 0x180752433: xor rdx, r8
    rdx = t20;

    // 0x180752436: imul rdx, rdi
    rdx = t21;

    // 0x18075243a: xor rdx, rsi
    rdx = t22;

    // 0x180752447: mov r8, r15
    r8 = v2792;

    // 0x18075244a: xor r8, rdi
    r8 = t23;

    // 0x18075244d: imul r8, rdi
    r8 = t24;

    // 0x180752451: mov rcx, r8
    rcx = v3138;

    // 0x180752454: shr rcx, 0x3c
    rcx = t25;

    // 0x180752458: mov r9, r8
    r9 = v3138;

    // 0x18075245b: shr r9, 0x20
    r9 = t26;

    // 0x18075245f: shr r9, cl
    r9 = t27;

    // 0x18075246c: xor rcx, rdx
    rcx = t28;

    // 0x18075246f: xor r10, rsi
    r10 = t29;

    // 0x180752479: xor r9, r8
    r9 = t30;

    // 0x180752486: add rdx, r10
    rdx = t31;

    // 0x180752489: imul r9, rdi
    r9 = t32;

    // 0x18075248d: xor r9, rsi
    r9 = t33;

    // 0x18075249a: xor r8, r9
    r8 = t34;

    // 0x18075249f: or r8, rcx
    r8 = t35;

    // 0x1807524a2: sete dil
    rdi = t36;

    // 0x1807524b0: mov r9, r15
    r9 = v2792;

    // 0x1807524b3: xor r9, r8
    r9 = t37;

    // 0x1807524b6: imul r9, r8
    r9 = t38;

    // 0x1807524ba: mov rcx, r9
    rcx = v3258;

    // 0x1807524bd: shr rcx, 0x3c
    rcx = t39;

    // 0x1807524c1: mov r10, r9
    r10 = v3258;

    // 0x1807524c4: shr r10, 0x20
    r10 = t40;

    // 0x1807524c8: shr r10, cl
    r10 = t41;

    // 0x1807524cb: xor r10, r9
    r10 = t42;

    // 0x1807524ce: imul r10, r8
    r10 = t43;

    // 0x1807524d2: xor r10, rsi
    r10 = t44;

    // 0x1807524e4: sete sil
    rsi = t45;

    // 0x1807524e8: mov r10, rsi
    r10 = v3322;

    // 0x1807524f5: mov r9, r15
    r9 = v2792;

    // 0x1807524f8: xor r9, rsi
    r9 = t46;

    // 0x1807524fb: imul r9, rsi
    r9 = t47;

    // 0x1807524ff: mov rcx, r9
    rcx = v3337;

    // 0x180752502: shr rcx, 0x3c
    rcx = t48;

    // 0x180752506: mov r8, r9
    r8 = v3337;

    // 0x180752509: shr r8, 0x20
    r8 = t49;

    // 0x18075250d: shr r8, cl
    r8 = t50;

    // 0x180752510: and r10d, edi
    r10 = t51;

    // 0x180752513: mov rbx, r10
    rbx = v3367;

    // 0x18075251a: xor r8, r9
    r8 = t52;

    // 0x18075251d: imul r8, rsi
    r8 = t53;

    // 0x18075252b: mov r9, r15
    r9 = v2792;

    // 0x18075252e: xor r9, rdi
    r9 = t54;

    // 0x180752531: imul r9, rdi
    r9 = t55;

    // 0x180752535: mov rcx, r9
    rcx = v3409;

    // 0x180752538: shr rcx, 0x3c
    rcx = t56;

    // 0x18075253c: mov rsi, r9
    rsi = v3409;

    // 0x18075253f: shr rsi, 0x20
    rsi = t57;

    // 0x180752543: shr rsi, cl
    rsi = t58;

    // 0x180752546: xor rsi, r9
    rsi = t59;

    // 0x180752549: imul rsi, rdi
    rsi = t60;

    // 0x18075254d: xor r8, rsi
    r8 = t61;

    // 0x18075255a: xor rdi, r8
    rdi = t62;

    // 0x180752567: mov r10, r15
    r10 = v2792;

    // 0x18075256a: xor r10, r9
    r10 = t63;

    // 0x18075256d: imul r10, r9
    r10 = t64;

    // 0x180752571: mov rcx, r10
    rcx = v3476;

    // 0x180752574: shr rcx, 0x3c
    rcx = t65;

    // 0x180752578: mov r8, r10
    r8 = v3476;

    // 0x18075257b: shr r8, 0x20
    r8 = t66;

    // 0x18075257f: shr r8, cl
    r8 = t67;

    // 0x180752582: xor r8, r10
    r8 = t68;

    // 0x180752585: imul r8, r9
    r8 = t69;

    // 0x180752589: xor r8, rsi
    r8 = t70;

    // 0x180752596: mov r10, r15
    r10 = v2792;

    // 0x180752599: xor r10, r9
    r10 = t71;

    // 0x18075259c: imul r10, r9
    r10 = t72;

    // 0x1807525a0: mov rcx, r10
    rcx = v3534;

    // 0x1807525a3: shr rcx, 0x3c
    rcx = t73;

    // 0x1807525a7: mov r11, r10
    r11 = v3534;

    // 0x1807525aa: shr r11, 0x20
    r11 = t74;

    // 0x1807525ae: shr r11, cl
    r11 = t75;

    // 0x1807525bb: xor rcx, r8
    rcx = t76;

    // 0x1807525be: or rcx, rdi
    rcx = t77;

    // 0x1807525c1: xor r11, r10
    r11 = t78;

    // 0x1807525c4: imul r11, r9
    r11 = t79;

    // 0x1807525c8: xor r11, rsi
    r11 = t80;

    // 0x1807525d5: xor r8, r11
    r8 = t81;

    // 0x1807525d8: imul rdx, rbx
    rdx = t82;

    // 0x1807525f0: sub rdi, rdx
    rdi = t83;

    // 0x1807525fa: or r8, rcx
    r8 = t84;

    // 0x1807525fd: sete r9b
    r9 = t85;

    // 0x180752601: mov r10, r9
    r10 = v3658;

    // 0x18075260e: mov r9, r15
    r9 = v2792;

    // 0x180752611: xor r9, r8
    r9 = t86;

    // 0x180752614: imul r9, r8
    r9 = t87;

    // 0x180752618: mov rcx, r9
    rcx = v3673;

    // 0x18075261b: shr rcx, 0x3c
    rcx = t88;

    // 0x18075261f: mov r11, r9
    r11 = v3673;

    // 0x180752622: shr r11, 0x20
    r11 = t89;

    // 0x180752626: shr r11, cl
    r11 = t90;

    // 0x180752630: xor r11, r9
    r11 = t91;

    // 0x180752633: imul r11, r8
    r11 = t92;

    // 0x180752637: xor r11, rsi
    r11 = t93;

    // 0x180752641: add rdi, rdx
    rdi = v3606;

    // 0x180752644: mov rax, r11
    rax = v3731;

    // 0x180752647: sub rax, rdi
    rax = t94;

    // 0x180752654: add rcx, rax
    rcx = t95;

    // 0x18075266b: add rcx, rdi
    rcx = v3749;

    // 0x18075266e: mov r13, rcx
    r13 = v3793;

    // 0x180752671: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180752683: mov r8, r9
    r8 = v3803;

    // 0x180752686: xor r8, rdi
    r8 = t96;

    // 0x180752689: imul r8, rdi
    r8 = t97;

    // 0x18075268d: mov rcx, r8
    rcx = v3816;

    // 0x180752690: shr rcx, 0x3c
    rcx = t98;

    // 0x180752694: mov rsi, r8
    rsi = v3816;

    // 0x180752697: shr rsi, 0x20
    rsi = t99;

    // 0x18075269b: shr rsi, cl
    rsi = t100;

    // 0x1807526a8: mov r11, r9
    r11 = v3803;

    // 0x1807526ab: xor r11, r10
    r11 = t101;

    // 0x1807526ae: imul r11, r10
    r11 = t102;

    // 0x1807526b2: mov rcx, r11
    rcx = v3856;

    // 0x1807526b5: shr rcx, 0x3c
    rcx = t103;

    // 0x1807526b9: mov rdx, r11
    rdx = v3856;

    // 0x1807526bc: shr rdx, 0x20
    rdx = t104;

    // 0x1807526c0: shr rdx, cl
    rdx = t105;

    // 0x1807526c3: xor rsi, r8
    rsi = t106;

    // 0x1807526c6: imul rsi, rdi
    rsi = t107;

    // 0x1807526ca: xor rdx, r11
    rdx = t108;

    // 0x1807526cd: imul rdx, r10
    rdx = t109;

    // 0x1807526d1: xor rsi, rdx
    rsi = t110;

    // 0x1807526de: xor rdi, rsi
    rdi = t111;

    // 0x1807526eb: mov r8, r9
    r8 = v3803;

    // 0x1807526ee: xor r8, rsi
    r8 = t112;

    // 0x1807526f1: imul r8, rsi
    r8 = t113;

    // 0x1807526f5: mov rcx, r8
    rcx = v3934;

    // 0x1807526f8: shr rcx, 0x3c
    rcx = t114;

    // 0x1807526fc: mov r10, r8
    r10 = v3934;

    // 0x1807526ff: shr r10, 0x20
    r10 = t115;

    // 0x180752703: shr r10, cl
    r10 = t116;

    // 0x180752706: xor r10, r8
    r10 = t117;

    // 0x180752709: imul r10, rsi
    r10 = t118;

    // 0x18075270d: xor r10, rdx
    r10 = t119;

    // 0x18075271a: xor rcx, r10
    rcx = t120;

    // 0x180752730: sub r8, r13
    r8 = t121;

    // 0x18075273e: mov r10, r8
    r10 = v4033;

    // 0x180752741: or rcx, rdi
    rcx = t122;

    // 0x180752744: sete bl
    rbx = t123;

    // 0x180752751: mov rdi, r9
    rdi = v3803;

    // 0x180752754: xor rdi, rsi
    rdi = t124;

    // 0x180752757: imul rdi, rsi
    rdi = t125;

    // 0x18075275b: mov rcx, rdi
    rcx = v4059;

    // 0x18075275e: shr rcx, 0x3c
    rcx = t126;

    // 0x180752762: mov r8, rdi
    r8 = v4059;

    // 0x180752765: shr r8, 0x20
    r8 = t127;

    // 0x180752769: shr r8, cl
    r8 = t128;

    // 0x18075276c: xor r8, rdi
    r8 = t129;

    // 0x18075276f: imul r8, rsi
    r8 = t130;

    // 0x180752775: xor r8, rdx
    r8 = t131;

    // 0x180752787: sete cl
    rcx = t132;

    // 0x18075278a: mov rdi, rcx
    rdi = v4130;

    // 0x180752797: mov rsi, r9
    rsi = v3803;

    // 0x18075279a: xor rsi, rax
    rsi = t133;

    // 0x18075279d: imul rsi, rax
    rsi = t134;

    // 0x1807527a1: mov rcx, rsi
    rcx = v4145;

    // 0x1807527a4: shr rcx, 0x3c
    rcx = t135;

    // 0x1807527a8: mov r8, rsi
    r8 = v4145;

    // 0x1807527ab: shr r8, 0x20
    r8 = t136;

    // 0x1807527af: shr r8, cl
    r8 = t137;

    // 0x1807527bb: xor r8, rsi
    r8 = t138;

    // 0x1807527be: imul r8, rax
    r8 = t139;

    // 0x1807527c2: xor r8, rdx
    r8 = t140;

    // 0x1807527cc: mov rax, r8
    rax = v4205;

    // 0x1807527cf: sub rax, r13
    rax = t141;

    // 0x1807527d2: sub rax, r10
    rax = v4225;

    // 0x1807527d5: mov r13, r10
    r13 = v4037;

    // 0x1807527e6: add r12, rax
    r12 = t142;

    // 0x180752817: mov r10, r15
    r10 = v2792;

    // 0x18075281a: mov rsi, r15
    rsi = v2792;

    // 0x18075281d: xor rsi, rax
    rsi = t143;

    // 0x180752820: imul rsi, rax
    rsi = t144;

    // 0x180752824: mov rcx, rsi
    rcx = v4333;

    // 0x180752827: shr rcx, 0x3c
    rcx = t145;

    // 0x18075282b: mov rdx, rsi
    rdx = v4333;

    // 0x18075282e: shr rdx, 0x20
    rdx = t146;

    // 0x180752832: shr rdx, cl
    rdx = t147;

    // 0x180752835: xor rdx, rsi
    rdx = t148;

    // 0x180752838: imul rdx, rax
    rdx = t149;

    // 0x180752846: mov rdi, r15
    rdi = v2792;

    // 0x180752849: xor rdi, rsi
    rdi = t150;

    // 0x18075284c: imul rdi, rsi
    rdi = t151;

    // 0x180752850: mov rcx, rdi
    rcx = v4384;

    // 0x180752853: shr rcx, 0x3c
    rcx = t152;

    // 0x180752857: mov rax, rdi
    rax = v4384;

    // 0x18075285a: shr rax, 0x20
    rax = t153;

    // 0x18075285e: shr rax, cl
    rax = t154;

    // 0x180752861: xor rax, rdi
    rax = t155;

    // 0x180752864: imul rax, rsi
    rax = t156;

    // 0x180752868: xor rax, rdx
    rax = t157;

    // 0x180752875: mov rdi, r15
    rdi = v2792;

    // 0x180752878: xor rdi, rsi
    rdi = t158;

    // 0x18075287b: imul rdi, rsi
    rdi = t159;

    // 0x18075287f: mov rcx, rdi
    rcx = v4442;

    // 0x180752882: shr rcx, 0x3c
    rcx = t160;

    // 0x180752886: mov r8, rdi
    r8 = v4442;

    // 0x180752889: shr r8, 0x20
    r8 = t161;

    // 0x18075288d: shr r8, cl
    r8 = t162;

    // 0x18075289a: xor rcx, rax
    rcx = t163;

    // 0x18075289d: xor r8, rdi
    r8 = t164;

    // 0x1807528a0: imul r8, rsi
    r8 = t165;

    // 0x1807528a4: xor r8, rdx
    r8 = t166;

    // 0x1807528b1: xor rdi, r8
    rdi = t167;

    // 0x1807528b4: or rdi, rcx
    rdi = t168;

    // 0x1807528c1: mov rsi, r15
    rsi = v2792;

    // 0x1807528c4: xor rsi, rax
    rsi = t169;

    // 0x1807528c7: imul rsi, rax
    rsi = t170;

    // 0x1807528cb: mov rcx, rsi
    rcx = v4525;

    // 0x1807528ce: shr rcx, 0x3c
    rcx = t171;

    // 0x1807528d2: mov r8, rsi
    r8 = v4525;

    // 0x1807528d5: shr r8, 0x20
    r8 = t172;

    // 0x1807528d9: shr r8, cl
    r8 = t173;

    // 0x1807528dc: xor r8, rsi
    r8 = t174;

    // 0x1807528df: imul r8, rax
    r8 = t175;

    // 0x1807528e3: xor r8, rdx
    r8 = t176;

    // 0x1807528f0: xor rcx, r8
    rcx = t177;

    // 0x1807528fd: add rax, qword ptr [rbp - 0x18]
    rax = v3801;

    // 0x18075290b: sub rsi, rax
    rsi = t178;

    // 0x18075291c: or rcx, rdi
    rcx = t179;

    // 0x18075291f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x180752923: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x18075292a: mov rdi, qword ptr [r14 + 0x38]
    rdi = v2050;

    // 0x18075292e: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x180752936: mov r8, qword ptr [r14 + 0x78]
    r8 = v2048;

    // 0x18075293a: mov r11, qword ptr [r14 + 0x80]
    r11 = v2049;

    // 0x180752941: mov r13, qword ptr [r14 + 0xc8]
    r13 = v2051;

    // 0x180752948: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2411;

    // 0x18075295d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2890;

    // 0x180752969: sete bl
    rbx = t180;

    // 0x180752976: xor r10, rcx
    r10 = t181;

    // 0x180752979: imul r10, rcx
    r10 = t182;

    // 0x18075297d: mov rcx, r10
    rcx = v4718;

    // 0x180752980: shr rcx, 0x3c
    rcx = t183;

    // 0x180752984: mov r14, r10
    r14 = v4718;

    // 0x180752987: shr r14, 0x20
    r14 = t184;

    // 0x18075298b: shr r14, cl
    r14 = t185;

    // 0x180752998: mov r12, qword ptr [rbp - 0x98]
    r12 = v2948;

    // 0x18075299f: mov r15, qword ptr [rbp - 0x10]
    r15 = v4694;

    // 0x1807529a7: mov r12, qword ptr [rbp - 8]
    r12 = v4307;

    // 0x1807529b2: xor r14, r10
    r14 = t186;

    // 0x1807529bf: imul r14, rcx
    r14 = t187;

    // 0x1807529c3: xor r14, rdx
    r14 = t188;

    // 0x1807529c6: mov rcx, r14
    rcx = v4797;

    // 0x1807529c9: sub rcx, qword ptr [rbp - 0x18]
    rcx = t189;

    // 0x1807529cd: sub rcx, qword ptr [rbp - 0x50]
    rcx = v4806;

    // 0x1807529d1: sub rcx, qword ptr [rbp - 0x58]
    rcx = v4814;

    // 0x1807529d5: sub rcx, rsi
    rcx = v4822;

    // 0x1807529e2: add rdx, rcx
    rdx = t190;

    // 0x1807529e5: add rax, qword ptr [rbp - 0x20]
    rax = t191;

    // 0x1807529e9: add rax, rsi
    rax = v4848;

    // 0x1807529f6: add rsi, rax
    rsi = t192;

    // 0x1807529fd: add rsi, rdx
    rsi = v4866;

    // 0x180752a1b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2796;

    // 0x180752a4d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4176;

    // 0x180752a51: or rcx, qword ptr [rbp - 0x40]
    rcx = v4020;

    // 0x180752a55: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3367;

    // 0x180752a59: mov r12, qword ptr [rbp - 0x80]
    r12 = v3612;

    // 0x180752a5d: or rbx, r12
    rbx = v4974;

    // 0x180752a60: or rbx, qword ptr [rbp - 0x30]
    rbx = v4978;

    // 0x180752a64: or rbx, rcx
    rbx = v4985;

    // 0x180752a67: mov r10, qword ptr [rbp - 0x78]
    r10 = v3702;

    // 0x180752a6b: mov r15, r10
    r15 = v4999;

    // 0x180752a6e: or r15, qword ptr [rbp - 8]
    r15 = v4766;

    // 0x180752a72: or r15, rbx
    r15 = v4992;

    // 0x180752a75: sub rdi, rax
    rdi = v4656;

    // 0x180752a78: imul rdi, r15
    rdi = t193;

    // 0x180752a7c: add rdi, rax
    rdi = v5025;

    // 0x180752a7f: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x180752a8a: sub r8, r9
    r8 = t194;

    // 0x180752a8d: imul r8, r15
    r8 = t195;

    // 0x180752a91: add r8, r9
    r8 = t196;

    // 0x180752a98: sub r11, rdx
    r11 = t197;

    // 0x180752a9b: imul r11, r15
    r11 = t198;

    // 0x180752a9f: add r11, rdx
    r11 = t199;

    // 0x180752aa9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4677;

    // 0x180752aad: sub r13, rdx
    r13 = v4675;

    // 0x180752ab0: imul r13, r15
    r13 = t200;

    // 0x180752ab4: add r13, rdx
    r13 = v5133;

    // 0x180752abe: mov r15, rax
    r15 = v5037;

    // 0x180752acb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4643;

    // 0x180752ad6: mov rdi, rdx
    rdi = v5160;

    // 0x180752ad9: mov r13, rdx
    r13 = v5160;

    // 0x180752adc: sub rdi, rax
    rdi = v5174;

    // 0x180752aec: add rdx, qword ptr [rbp - 0x90]
    rdx = t201;

    // 0x180752afd: mov r11, r9
    r11 = v3803;

    // 0x180752b00: and r11, r8
    r11 = t202;

    // 0x180752b03: lea rbx, [r9 + 0xc]
    rbx = t203;

    // 0x180752b07: and rbx, r8
    rbx = t204;

    // 0x180752b0e: shr r9, 0x23
    r9 = t205;

    // 0x180752b15: adc r9d, 0
    r9 = t206;

    // 0x180752b19: shl r9, 0x23
    r9 = t207;

    // 0x180752b1d: or r9, rbx
    r9 = t208;

    // 0x180752b20: sub r9, rax
    r9 = v5259;

    // 0x180752b23: sub r9, rdx
    r9 = v5266;

    // 0x180752b30: add r8, r9
    r8 = t209;

    // 0x180752b37: sub rdi, rdx
    rdi = v5178;

    // 0x180752b3a: mov rcx, rdi
    rcx = v5296;

    // 0x180752b3d: sub rcx, r8
    rcx = v5304;

    // 0x180752b4d: add rdi, r14
    rdi = t210;

    // 0x180752b50: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4610;

    // 0x180752b58: sub rdi, r8
    rdi = v5324;

    // 0x180752b5b: sub rdi, r9
    rdi = v5338;

    // 0x180752b68: add rcx, rdi
    rcx = t211;

    // 0x180752b6b: add rdx, rax
    rdx = v5170;

    // 0x180752b6e: add rdx, r8
    rdx = v5292;

    // 0x180752b71: add rdx, r9
    rdx = v5334;

    // 0x180752b7e: add rax, rdx
    rax = v5388;

    // 0x180752b81: mov r14, qword ptr [rbp - 8]
    r14 = v4766;

    // 0x180752b89: add rax, rcx
    rax = v5390;

    // 0x180752b9d: mov r8, qword ptr [rbp - 0x48]
    r8 = v3367;

    // 0x180752ba1: imul rcx, r8
    rcx = t212;

    // 0x180752ba5: mov rax, qword ptr [rbp - 0x70]
    rax = v4658;

    // 0x180752ba9: add rcx, rax
    rcx = t213;

    // 0x180752bac: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3176;

    // 0x180752bb3: sub rax, rdi
    rax = t214;

    // 0x180752bc0: add rdx, rax
    rdx = t215;

    // 0x180752bc3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4020;

    // 0x180752bcb: mov rax, qword ptr [rbp - 0x88]
    rax = v4205;

    // 0x180752bd2: sub rax, rdi
    rax = t216;

    // 0x180752bd5: sub rax, rdx
    rax = v5469;

    // 0x180752bd8: mov r11, rax
    r11 = v5477;

    // 0x180752be5: add rax, r11
    rax = t217;

    // 0x180752be8: add rdi, r13
    rdi = t218;

    // 0x180752beb: add rdi, rdx
    rdi = v5497;

    // 0x180752bf8: add rdx, rdi
    rdx = t219;

    // 0x180752bfb: mov r11, qword ptr [rbp - 0x38]
    r11 = v4176;

    // 0x180752c03: add rdx, rax
    rdx = v5515;

    // 0x180752c17: imul rax, r8
    rax = t220;

    // 0x180752c25: add rdx, rax
    rdx = t221;

    // 0x180752c2c: sub rax, rdx
    rax = v5550;

    // 0x180752c39: add rdi, rax
    rdi = t222;

    // 0x180752c40: sub rax, rdi
    rax = v5568;

    // 0x180752c4d: add r8, rax
    r8 = t223;

    // 0x180752c54: sub rax, r8
    rax = v5590;

    // 0x180752c61: add r9, rax
    r9 = t224;

    // 0x180752c68: sub rax, r9
    rax = v5612;

    // 0x180752c75: add r10, rax
    r10 = t225;

    // 0x180752c7c: sub rax, r10
    rax = v5634;

    // 0x180752c89: add r11, rax
    r11 = t226;

    // 0x180752c90: add rcx, rdx
    rcx = v5433;

    // 0x180752c93: add rcx, rdi
    rcx = v5678;

    // 0x180752c96: add rcx, r8
    rcx = v5686;

    // 0x180752c99: add rcx, r9
    rcx = v5694;

    // 0x180752c9c: add rcx, r10
    rcx = v5702;

    // 0x180752c9f: add rcx, r11
    rcx = v5710;

    // 0x180752cac: add rax, rcx
    rax = t227;

    // 0x180752caf: add rax, rsi
    rax = t228;

    // 0x180752cb2: mov r12, r15
    r12 = v5156;

    // 0x180752cbc: pop rbp
    rbp = v2057;

    // 0x1803dccd9: mov rsp, r12
    rsp = v5744;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5029;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5073;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5104;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5137;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v5800;

    // 0x1800117f0: mov rbx, r8
    rbx = v5778;

    // 0x1800117f3: mov rdi, rcx
    rdi = v5786;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v4751;

    // 0x18001181c: mov r15, rax
    r15 = v5936;

    // 0x180011823: mov r8, r15
    r8 = v5946;

    // 0x18001182a: mov rcx, r15
    rcx = v5946;

    // 0x180011848: xor r8, r15
    r8 = v5968;

    // 0x18001184f: xor r8, rax
    r8 = v5986;

    // 0x180011852: shl rbx, 0x34
    rbx = t229;

    // 0x180011856: or rbx, rdx
    rbx = t230;

    // 0x180011871: xor r11, rdx
    r11 = v6017;

    // 0x180011881: xor rcx, r10
    rcx = v5938;

    // 0x18001188f: mov r8, rsi
    r8 = v5930;

    // 0x180011895: shl r8, cl
    r8 = t231;

    // 0x180011898: mov rcx, rbx
    rcx = v6004;

    // 0x18001189b: mov rdx, rdi
    rdx = v5934;

    // 0x180291f30: mov rax, rcx
    rax = v6090;

    // 0x180011976: pop rbx
    rbx = v5806;

    // 0x180011977: pop rdi
    rdi = v5772;

    // 0x180011978: pop rsi
    rsi = v5814;

    // 0x180011979: pop r12
    r12 = v5808;

    // 0x18001197b: pop r14
    r14 = v5798;

    // 0x18001197d: pop r15
    r15 = v5794;

    // 0x180390143: pop rax
    rax = v6106;

    // 0x18039025e: pop rbx
    rbx = v6147;

    // 0x18039025f: pop rax
    rax = v6230;

    // 0x1803901b4: pop rax
    rax = v6357;

    // 0x180f9cde0: mov rax, qword ptr [r12]
    rax = v6784;

    // 0x180a52718: mov rbp, rsp
    rbp = v6877;

    // 0x180a52722: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v6505;

    // 0x180a5272e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6838;

    // 0x180a5276b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6518;

    // 0x180a52798: add r8, rsi
    r8 = v7017;

    // 0x180a527bf: mov rdi, rdx
    rdi = v6972;

    // 0x180a527c2: xor rdi, rsi
    rdi = t232;

    // 0x180a527c5: imul rdi, rsi
    rdi = t233;

    // 0x180a527c9: mov rcx, rdi
    rcx = v7081;

    // 0x180a527cc: shr rcx, 0x3c
    rcx = t234;

    // 0x180a527d0: mov r8, rdi
    r8 = v7081;

    // 0x180a527d3: shr r8, 0x20
    r8 = t235;

    // 0x180a527d7: shr r8, cl
    r8 = t236;

    // 0x180a527da: xor r8, rdi
    r8 = t237;

    // 0x180a527dd: imul r8, rsi
    r8 = t238;

    // 0x180a527e1: mov r10, r8
    r10 = v7117;

    // 0x180a527ee: mov r8, rdx
    r8 = v6972;

    // 0x180a527f1: xor r8, rsi
    r8 = t239;

    // 0x180a527f4: imul r8, rsi
    r8 = t240;

    // 0x180a527f8: mov rcx, r8
    rcx = v7134;

    // 0x180a527fb: shr rcx, 0x3c
    rcx = t241;

    // 0x180a527ff: mov rdi, r8
    rdi = v7134;

    // 0x180a52802: shr rdi, 0x20
    rdi = t242;

    // 0x180a52806: shr rdi, cl
    rdi = t243;

    // 0x180a52809: xor rdi, r8
    rdi = t244;

    // 0x180a52816: mov r14, rdx
    r14 = v6972;

    // 0x180a52819: xor r14, r9
    r14 = t245;

    // 0x180a5281c: imul r14, r9
    r14 = t246;

    // 0x180a52820: mov rcx, r14
    rcx = v7181;

    // 0x180a52823: shr rcx, 0x3c
    rcx = t247;

    // 0x180a52827: mov r8, r14
    r8 = v7181;

    // 0x180a5282a: shr r8, 0x20
    r8 = t248;

    // 0x180a5282e: shr r8, cl
    r8 = t249;

    // 0x180a52831: imul rdi, rsi
    rdi = t250;

    // 0x180a52835: xor r8, r14
    r8 = t251;

    // 0x180a52838: imul r8, r9
    r8 = t252;

    // 0x180a5283c: xor r8, rdi
    r8 = t253;

    // 0x180a52849: mov r9, rdx
    r9 = v6972;

    // 0x180a5284c: xor r9, rsi
    r9 = t254;

    // 0x180a5284f: imul r9, rsi
    r9 = t255;

    // 0x180a52853: mov rcx, r9
    rcx = v7243;

    // 0x180a52856: shr rcx, 0x3c
    rcx = t256;

    // 0x180a5285a: mov r14, r9
    r14 = v7243;

    // 0x180a5285d: shr r14, 0x20
    r14 = t257;

    // 0x180a52861: shr r14, cl
    r14 = t258;

    // 0x180a5286e: xor rcx, r8
    rcx = t259;

    // 0x180a52871: xor r14, r9
    r14 = t260;

    // 0x180a52874: imul r14, rsi
    r14 = t261;

    // 0x180a52878: xor r14, rdi
    r14 = t262;

    // 0x180a52885: xor r9, r14
    r9 = t263;

    // 0x180a52888: xor r10, rdi
    r10 = t264;

    // 0x180a52899: add rsi, r10
    rsi = t265;

    // 0x180a5289f: or r9, rcx
    r9 = t266;

    // 0x180a528a2: sete r8b
    r8 = t267;

    // 0x180a528b0: xor rdx, r9
    rdx = t268;

    // 0x180a528b3: imul rdx, r9
    rdx = t269;

    // 0x180a528b7: mov rcx, rdx
    rcx = v7361;

    // 0x180a528ba: shr rcx, 0x3c
    rcx = t270;

    // 0x180a528be: mov r14, rdx
    r14 = v7361;

    // 0x180a528c1: shr r14, 0x20
    r14 = t271;

    // 0x180a528c5: shr r14, cl
    r14 = t272;

    // 0x180a528c8: xor r14, rdx
    r14 = t273;

    // 0x180a528cb: imul r14, r9
    r14 = t274;

    // 0x180a528cf: xor r14, rdi
    r14 = t275;

    // 0x180a528e4: sete cl
    rcx = t276;

    // 0x180a528e7: and ecx, r8d
    rcx = t277;

    // 0x180a528ea: mov r10, rcx
    r10 = v7423;

    // 0x180a528f1: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v6159;

    // 0x180a52903: mov r8, rdi
    r8 = v7443;

    // 0x180a52906: xor r8, r9
    r8 = t278;

    // 0x180a52909: imul r8, r9
    r8 = t279;

    // 0x180a5290d: mov rcx, r8
    rcx = v7456;

    // 0x180a52910: shr rcx, 0x3c
    rcx = t280;

    // 0x180a52914: mov rdx, r8
    rdx = v7456;

    // 0x180a52917: shr rdx, 0x20
    rdx = t281;

    // 0x180a5291b: shr rdx, cl
    rdx = t282;

    // 0x180a5291e: xor rdx, r8
    rdx = t283;

    // 0x180a5292b: mov r15, rdi
    r15 = v7443;

    // 0x180a5292e: xor r15, r14
    r15 = t284;

    // 0x180a52931: imul r15, r14
    r15 = t285;

    // 0x180a52935: mov rcx, r15
    rcx = v7503;

    // 0x180a52938: shr rcx, 0x3c
    rcx = t286;

    // 0x180a5293c: mov r8, r15
    r8 = v7503;

    // 0x180a5293f: shr r8, 0x20
    r8 = t287;

    // 0x180a52943: shr r8, cl
    r8 = t288;

    // 0x180a52946: imul rdx, r9
    rdx = t289;

    // 0x180a5294a: xor r8, r15
    r8 = t290;

    // 0x180a5294d: imul r8, r14
    r8 = t291;

    // 0x180a52951: xor rdx, r8
    rdx = t292;

    // 0x180a5295e: mov r14, rdi
    r14 = v7443;

    // 0x180a52961: xor r14, r9
    r14 = t293;

    // 0x180a52964: imul r14, r9
    r14 = t294;

    // 0x180a52968: mov rcx, r14
    rcx = v7565;

    // 0x180a5296b: shr rcx, 0x3c
    rcx = t295;

    // 0x180a5296f: mov r15, r14
    r15 = v7565;

    // 0x180a52972: shr r15, 0x20
    r15 = t296;

    // 0x180a52976: shr r15, cl
    r15 = t297;

    // 0x180a52983: xor rcx, rdx
    rcx = t298;

    // 0x180a52986: xor r15, r14
    r15 = t299;

    // 0x180a52989: imul r15, r9
    r15 = t300;

    // 0x180a5298d: xor r15, r8
    r15 = t301;

    // 0x180a5299a: xor r9, r15
    r9 = t302;

    // 0x180a5299d: imul rsi, r10
    rsi = t303;

    // 0x180a529b1: sub rdx, rsi
    rdx = t304;

    // 0x180a529c0: or r9, rcx
    r9 = t305;

    // 0x180a529c3: sete r9b
    r9 = t306;

    // 0x180a529d1: mov r15, rdi
    r15 = v7443;

    // 0x180a529d4: xor r15, r14
    r15 = t307;

    // 0x180a529d7: imul r15, r14
    r15 = t308;

    // 0x180a529db: mov rcx, r15
    rcx = v7690;

    // 0x180a529de: shr rcx, 0x3c
    rcx = t309;

    // 0x180a529e2: mov r10, r12
    r10 = v6780;

    // 0x180a529e5: mov r12, r15
    r12 = v7690;

    // 0x180a529e8: shr r12, 0x20
    r12 = t310;

    // 0x180a529ec: shr r12, cl
    r12 = t311;

    // 0x180a529ef: and r9b, al
    r9 = t312;

    // 0x180a529f2: xor r12, r15
    r12 = t313;

    // 0x180a529f5: imul r12, r14
    r12 = t314;

    // 0x180a529f9: xor r12, r8
    r12 = t315;

    // 0x180a52a0b: sete cl
    rcx = t316;

    // 0x180a52a0e: mov r15, rcx
    r15 = v7763;

    // 0x180a52a1b: xor rdi, rax
    rdi = t317;

    // 0x180a52a1e: imul rdi, rax
    rdi = t318;

    // 0x180a52a22: mov rcx, rdi
    rcx = v7776;

    // 0x180a52a25: shr rcx, 0x3c
    rcx = t319;

    // 0x180a52a29: mov r14, rdi
    r14 = v7776;

    // 0x180a52a2c: shr r14, 0x20
    r14 = t320;

    // 0x180a52a30: shr r14, cl
    r14 = t321;

    // 0x180a52a3e: xor r14, rdi
    r14 = t322;

    // 0x180a52a41: imul r14, rax
    r14 = t323;

    // 0x180a52a45: xor r14, r8
    r14 = t324;

    // 0x180a52a4c: add rdx, rsi
    rdx = v7630;

    // 0x180a52a4f: mov rax, r14
    rax = v7836;

    // 0x180a52a52: sub rax, rdx
    rax = t325;

    // 0x180a52a5f: add rsi, rax
    rsi = t326;

    // 0x180a52a70: sub rdi, rdx
    rdi = t327;

    // 0x180a52a73: sub rdi, rsi
    rdi = v7888;

    // 0x180a52a76: mov r13, qword ptr [r10 + 8]
    r13 = v6150;

    // 0x180a52a84: mov r9, r13
    r9 = v7904;

    // 0x180a52a87: xor r9, r8
    r9 = t328;

    // 0x180a52a8a: imul r9, r8
    r9 = t329;

    // 0x180a52a8e: mov rcx, r9
    rcx = v7917;

    // 0x180a52a91: shr rcx, 0x3c
    rcx = t330;

    // 0x180a52a95: mov rax, r9
    rax = v7917;

    // 0x180a52a98: shr rax, 0x20
    rax = t331;

    // 0x180a52a9c: shr rax, cl
    rax = t332;

    // 0x180a52a9f: xor rax, r9
    rax = t333;

    // 0x180a52aac: mov r12, r13
    r12 = v7904;

    // 0x180a52aaf: xor r12, r9
    r12 = t334;

    // 0x180a52ab2: imul r12, r9
    r12 = t335;

    // 0x180a52ab6: mov rcx, r12
    rcx = v7964;

    // 0x180a52ab9: shr rcx, 0x3c
    rcx = t336;

    // 0x180a52abd: mov r14, r12
    r14 = v7964;

    // 0x180a52ac0: shr r14, 0x20
    r14 = t337;

    // 0x180a52ac4: shr r14, cl
    r14 = t338;

    // 0x180a52ac7: imul rax, r8
    rax = t339;

    // 0x180a52acb: xor r14, r12
    r14 = t340;

    // 0x180a52ace: imul r14, r9
    r14 = t341;

    // 0x180a52ad2: xor rax, r14
    rax = t342;

    // 0x180a52adf: mov r9, r13
    r9 = v7904;

    // 0x180a52ae2: xor r9, r8
    r9 = t343;

    // 0x180a52ae5: imul r9, r8
    r9 = t344;

    // 0x180a52ae9: mov rcx, r9
    rcx = v8026;

    // 0x180a52aec: shr rcx, 0x3c
    rcx = t345;

    // 0x180a52af0: mov r12, r9
    r12 = v8026;

    // 0x180a52af3: shr r12, 0x20
    r12 = t346;

    // 0x180a52af7: shr r12, cl
    r12 = t347;

    // 0x180a52b04: xor rcx, rax
    rcx = t348;

    // 0x180a52b07: xor r12, r9
    r12 = t349;

    // 0x180a52b0a: imul r12, r8
    r12 = t350;

    // 0x180a52b0e: xor r12, r14
    r12 = t351;

    // 0x180a52b1b: xor rax, r12
    rax = t352;

    // 0x180a52b1e: or rax, rcx
    rax = t353;

    // 0x180a52b2b: mov r9, r13
    r9 = v7904;

    // 0x180a52b2e: xor r9, r8
    r9 = t354;

    // 0x180a52b31: imul r9, r8
    r9 = t355;

    // 0x180a52b35: mov rcx, r9
    rcx = v8109;

    // 0x180a52b38: shr rcx, 0x3c
    rcx = t356;

    // 0x180a52b3c: mov r12, r9
    r12 = v8109;

    // 0x180a52b3f: shr r12, 0x20
    r12 = t357;

    // 0x180a52b43: shr r12, cl
    r12 = t358;

    // 0x180a52b46: xor r12, r9
    r12 = t359;

    // 0x180a52b49: imul r12, r8
    r12 = t360;

    // 0x180a52b4d: xor r12, r14
    r12 = t361;

    // 0x180a52b5a: xor rcx, r12
    rcx = t362;

    // 0x180a52b76: or rcx, rax
    rcx = t363;

    // 0x180a52b79: sete r9b
    r9 = t364;

    // 0x180a52b87: mov r12, r13
    r12 = v7904;

    // 0x180a52b8a: xor r12, r8
    r12 = t365;

    // 0x180a52b8d: imul r12, r8
    r12 = t366;

    // 0x180a52b91: mov rcx, r12
    rcx = v8220;

    // 0x180a52b94: shr rcx, 0x3c
    rcx = t367;

    // 0x180a52b98: mov rax, r12
    rax = v8220;

    // 0x180a52b9b: shr rax, 0x20
    rax = t368;

    // 0x180a52b9f: shr rax, cl
    rax = t369;

    // 0x180a52ba2: xor rax, r12
    rax = t370;

    // 0x180a52ba5: imul rax, r8
    rax = t371;

    // 0x180a52ba9: xor rax, r14
    rax = t372;

    // 0x180a52bac: mov rcx, rax
    rcx = v8260;

    // 0x180a52baf: sub rcx, rdx
    rcx = t373;

    // 0x180a52bb2: sub rcx, rsi
    rcx = v8269;

    // 0x180a52bb5: sub rcx, rdi
    rcx = v8277;

    // 0x180a52bc2: add r8, rcx
    r8 = t374;

    // 0x180a52bc5: mov rcx, qword ptr [r10]
    rcx = v6817;

    // 0x180a52bcc: add rdx, rcx
    rdx = t375;

    // 0x180a52bcf: add rdx, rsi
    rdx = v8316;

    // 0x180a52bd2: add rdx, rdi
    rdx = v8324;

    // 0x180a52bdf: add rdi, rdx
    rdi = t376;

    // 0x180a52bec: add rdi, r8
    rdi = v8342;

    // 0x180a52bef: mov rsi, r10
    rsi = v7703;

    // 0x180a52bf2: mov r11, qword ptr [r10 + 0x38]
    r11 = v6083;

    // 0x180a52bf6: mov r8, qword ptr [r10 + 0x78]
    r8 = v6090;

    // 0x180a52bfa: mov rcx, qword ptr [r10 + 0x80]
    rcx = v6092;

    // 0x180a52c05: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v6156;

    // 0x180a52c10: mov r12, qword ptr [r10 + 0x50]
    r12 = v6341;

    // 0x180a52c1e: mov rdx, qword ptr [rbp - 8]
    rdx = v7025;

    // 0x180a52c26: add r12, rdi
    r12 = t377;

    // 0x180a52c34: sub rcx, r13
    rcx = t378;

    // 0x180a52c4f: mov r15, qword ptr [rbp - 0x48]
    r15 = v6940;

    // 0x180a52c5c: imul rcx, rdx
    rcx = v8432;

    // 0x180a52c82: mov rcx, rbx
    rcx = v6912;

    // 0x180a52c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6899;

    // 0x180a52c90: mov r14, qword ptr [rbp - 0x10]
    r14 = v6976;

    // 0x180a52ca4: imul r12, rdx
    r12 = v8555;

    // 0x180a52cd9: sub r11, r13
    r11 = t379;

    // 0x180a52ce6: or r12, r9
    r12 = v8352;

    // 0x180a52ce9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8176;

    // 0x180a52ced: mov rcx, r15
    rcx = v8470;

    // 0x180a52cf0: or rcx, rbx
    rcx = v8651;

    // 0x180a52cf3: mov r15, qword ptr [rbp - 0x68]
    r15 = v7807;

    // 0x180a52cf7: or rcx, r15
    rcx = v8653;

    // 0x180a52cfa: or rcx, r12
    rcx = v8662;

    // 0x180a52cfd: imul rcx, r11
    rcx = v8623;

    // 0x180a52d01: add rcx, r13
    rcx = t380;

    // 0x180a52d0f: sub rdx, r10
    rdx = v8710;

    // 0x180a52d12: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7653;

    // 0x180a52d1a: sub r8, r10
    r8 = v8375;

    // 0x180a52d1d: add r10, rdx
    r10 = v8722;

    // 0x180a52d20: sub r8, rdx
    r8 = v8726;

    // 0x180a52d23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7308;

    // 0x180a52d27: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8303;

    // 0x180a52d2b: add rdx, rcx
    rdx = t381;

    // 0x180a52d3c: sub rsi, rdx
    rsi = t382;

    // 0x180a52d43: mov r13, r15
    r13 = v8660;

    // 0x180a52d46: add rcx, rsi
    rcx = v8750;

    // 0x180a52d53: sub r11, rcx
    r11 = t383;

    // 0x180a52d56: sub rax, rcx
    rax = t384;

    // 0x180a52d59: mov rcx, rbx
    rcx = v8649;

    // 0x180a52d60: sub rax, r11
    rax = v8807;

    // 0x180a52d6d: add rbx, rax
    rbx = t385;

    // 0x180a52d74: mov r15, r9
    r15 = v8352;

    // 0x180a52d77: or r15, rcx
    r15 = v8815;

    // 0x180a52d84: imul rdx, qword ptr [rbp - 0x38]
    rdx = t386;

    // 0x180a52d93: add rcx, rdx
    rcx = t387;

    // 0x180a52d96: mov rax, rdi
    rax = v8720;

    // 0x180a52d9d: sub rdx, rcx
    rdx = v8854;

    // 0x180a52daa: add rdi, rdx
    rdi = t388;

    // 0x180a52db1: or r13, r15
    r13 = v8845;

    // 0x180a52db8: add r8, r10
    r8 = v8734;

    // 0x180a52dbb: mov r9, qword ptr [rbp - 0x40]
    r9 = v8371;

    // 0x180a52dc3: mov r10, qword ptr [rbp - 0x18]
    r10 = v8524;

    // 0x180a52ddb: mov r10, qword ptr [rbp - 0x60]
    r10 = v8377;

    // 0x180a52ddf: sub r10, r14
    r10 = t389;

    // 0x180a52de2: sub r10, r8
    r10 = v8954;

    // 0x180a52def: add rax, r10
    rax = t390;

    // 0x180a52df6: add r8, r14
    r8 = v8614;

    // 0x180a52e06: add r14, rax
    r14 = v8994;

    // 0x180a52e10: mov r8, qword ptr [rbp - 0x58]
    r8 = v8457;

    // 0x180a52e14: or r8, r12
    r8 = v9021;

    // 0x180a52e21: imul rax, r8
    rax = v9030;

    // 0x180a52e32: imul r8, qword ptr [rbp - 0x28]
    r8 = v8390;

    // 0x180a52e3e: add rsi, qword ptr [rbp - 0x10]
    rsi = v8754;

    // 0x180a52e42: add rsi, r11
    rsi = v9061;

    // 0x180a52e4f: add rax, rsi
    rax = t391;

    // 0x180a52e52: add rax, rbx
    rax = v9079;

    // 0x180a52e6a: add rax, qword ptr [rbp - 0x78]
    rax = t392;

    // 0x180a52e7f: imul rax, qword ptr [rbp - 0x38]
    rax = t393;

    // 0x180a52e84: sub rdx, rdi
    rdx = v8874;

    // 0x180a52e91: add rsi, rdx
    rsi = t394;

    // 0x180a52e98: add rcx, rax
    rcx = v9137;

    // 0x180a52e9b: add rcx, rdi
    rcx = v9163;

    // 0x180a52e9e: add rcx, rsi
    rcx = v9171;

    // 0x180a52eab: add rax, rcx
    rax = t395;

    // 0x180a52eae: add rax, qword ptr [rbp - 8]
    rax = t396;

    // 0x180a52eb2: mov r12, r9
    r12 = v8915;

    // 0x180a52ebc: pop rbp
    rbp = v5828;

    // 0x1803b2415: mov rsp, r12
    rsp = v9205;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6150;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8680;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8907;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9002;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6019;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6162;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6159;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6122;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6354;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9046;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6153;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5818;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6518;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5828;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6108;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9249;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9247;

    // 0x180185aad: mov rdx, rcx
    rdx = v9247;

    // 0x180185ab4: mov r15, rdx
    r15 = v9399;

    // 0x180185abb: mov rcx, rdx
    rcx = v9399;

    // 0x180185ac5: xor r15, rdx
    r15 = v9421;

    // 0x180185acc: xor r15, rbx
    r15 = v9435;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v9524;

    // 0x180185b5a: xor r8, rax
    r8 = v9526;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v9546;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t418;
    *(uint8_t*)0x7fff001feebe = t419;
    *(uint8_t*)0x7fff001feebd = t420;
    *(uint8_t*)0x7fff001feebc = t421;
    *(uint8_t*)0x7fff001feebb = t422;
    *(uint8_t*)0x7fff001feeba = t423;
    *(uint8_t*)0x7fff001feeb9 = t424;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t425;
    *(uint8_t*)0x7fff001feec6 = t426;
    *(uint8_t*)0x7fff001feec5 = t427;
    *(uint8_t*)0x7fff001feec4 = t428;
    *(uint8_t*)0x7fff001feec3 = t429;
    *(uint8_t*)0x7fff001feec2 = t430;
    *(uint8_t*)0x7fff001feec1 = t431;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t432;
    *(uint8_t*)0x7fff001feee6 = t433;
    *(uint8_t*)0x7fff001feee5 = t434;
    *(uint8_t*)0x7fff001feee4 = t435;
    *(uint8_t*)0x7fff001feee3 = t436;
    *(uint8_t*)0x7fff001feee2 = t437;
    *(uint8_t*)0x7fff001feee1 = t438;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t439;
    *(uint8_t*)0x7fff001feefe = t440;
    *(uint8_t*)0x7fff001feefd = t441;
    *(uint8_t*)0x7fff001feefc = t442;
    *(uint8_t*)0x7fff001feefb = t443;
    *(uint8_t*)0x7fff001feefa = t444;
    *(uint8_t*)0x7fff001feef9 = t445;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t446;
    *(uint8_t*)0x7fff001fef0e = t447;
    *(uint8_t*)0x7fff001fef0d = t448;
    *(uint8_t*)0x7fff001fef0c = t449;
    *(uint8_t*)0x7fff001fef0b = t450;
    *(uint8_t*)0x7fff001fef0a = t451;
    *(uint8_t*)0x7fff001fef09 = t452;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t453;
    *(uint8_t*)0x7fff001fef36 = t454;
    *(uint8_t*)0x7fff001fef35 = t455;
    *(uint8_t*)0x7fff001fef34 = t456;
    *(uint8_t*)0x7fff001fef33 = t457;
    *(uint8_t*)0x7fff001fef32 = t458;
    *(uint8_t*)0x7fff001fef31 = t459;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t467;
    *(uint8_t*)0x7fff001fef7e = t468;
    *(uint8_t*)0x7fff001fef7d = t469;
    *(uint8_t*)0x7fff001fef7c = t470;
    *(uint8_t*)0x7fff001fef7b = t471;
    *(uint8_t*)0x7fff001fef7a = t472;
    *(uint8_t*)0x7fff001fef79 = t473;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a870a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815f0114: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815f0125: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180752313: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180752333: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180752350: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7fd218ca9a5aff4;

    // 0x18075237a: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180752384: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x1807523af: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x38;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0x18;
    *(uint8_t*)0x7fff001fed9c = 0xb9;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0xa2;
    *(uint8_t*)0x7fff001fed99 = 0x50;
    *(uint64_t*)0x7fff001fed98 = v2948;

    // 0x180752472: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t481;
    *(uint8_t*)0x7fff001fed8e = t482;
    *(uint8_t*)0x7fff001fed8d = t483;
    *(uint8_t*)0x7fff001fed8c = t484;
    *(uint8_t*)0x7fff001fed8b = t485;
    *(uint8_t*)0x7fff001fed8a = t486;
    *(uint8_t*)0x7fff001fed89 = t487;
    *(uint64_t*)0x7fff001fed88 = v3176;

    // 0x1807524e1: cmp r10, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x180752510: and r10d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x180752516: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t490;
    *(uint8_t*)0x7fff001fedee = t491;
    *(uint8_t*)0x7fff001feded = t492;
    *(uint8_t*)0x7fff001fedec = t493;
    *(uint8_t*)0x7fff001fedeb = t494;
    *(uint8_t*)0x7fff001fedea = t495;
    *(uint8_t*)0x7fff001fede9 = t496;
    *(uint64_t*)0x7fff001fede8 = v3367;

    // 0x1807525e2: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3612;

    // 0x18075262c: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3702;

    // 0x18075263a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t497;
    *(uint8_t*)0x7fff001feda6 = t498;
    *(uint8_t*)0x7fff001feda5 = t499;
    *(uint8_t*)0x7fff001feda4 = t500;
    *(uint8_t*)0x7fff001feda3 = t501;
    *(uint8_t*)0x7fff001feda2 = t502;
    *(uint8_t*)0x7fff001feda1 = t503;
    *(uint64_t*)0x7fff001feda0 = v3731;

    // 0x180752665: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcef348dff49b111c;

    // 0x18075272c: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v3801;

    // 0x180752736: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4020;

    // 0x180752784: cmp r8, rax
    *(bytes<0>*)<sym> = t511;

    // 0x1807527b7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4176;

    // 0x1807527c5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v4205;

    // 0x1807527d8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4037;

    // 0x1807527ed: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4264;

    // 0x1807527fe: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4008729b483b418e;

    // 0x180752801: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x180752809: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4307;

    // 0x180752912: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4610;

    // 0x180752926: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee13 = 0x6f;
    *(uint8_t*)0x7fff001fee12 = 0xf1;
    *(uint8_t*)0x7fff001fee11 = 0xd9;
    *(uint64_t*)0x7fff001fee10 = v4643;

    // 0x180752932: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4658;

    // 0x18075294f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4677;

    // 0x180752965: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4694;

    // 0x1807529a3: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4751;

    // 0x1807529ae: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4766;

    // 0x180752a83: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v4878;

    // 0x180752a86: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
    *(uint64_t*)0x7fff001fee78 = v5029;

    // 0x180752a94: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t533;
    *(uint8_t*)0x7fff001feebe = t534;
    *(uint8_t*)0x7fff001feebd = t535;
    *(uint8_t*)0x7fff001feebc = t536;
    *(uint8_t*)0x7fff001feebb = t537;
    *(uint8_t*)0x7fff001feeba = t538;
    *(uint8_t*)0x7fff001feeb9 = t539;
    *(uint64_t*)0x7fff001feeb8 = v5073;

    // 0x180752aa2: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t540;
    *(uint8_t*)0x7fff001feec6 = t541;
    *(uint8_t*)0x7fff001feec5 = t542;
    *(uint8_t*)0x7fff001feec4 = t543;
    *(uint8_t*)0x7fff001feec3 = t544;
    *(uint8_t*)0x7fff001feec2 = t545;
    *(uint8_t*)0x7fff001feec1 = t546;
    *(uint64_t*)0x7fff001feec0 = v5104;

    // 0x180752ab7: mov qword ptr [rax + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t547;
    *(uint8_t*)0x7fff001fef0e = t548;
    *(uint8_t*)0x7fff001fef0d = t549;
    *(uint8_t*)0x7fff001fef0c = t550;
    *(uint8_t*)0x7fff001fef0b = t551;
    *(uint8_t*)0x7fff001fef0a = t552;
    *(uint8_t*)0x7fff001fef09 = t553;
    *(uint64_t*)0x7fff001fef08 = v5137;

    // 0x180752b12: cmp rbx, r11
    *(bytes<0>*)<sym> = t554;

    // 0x180752b15: adc r9d, 0
    *(bytes<0>*)<sym> = t555;

    // 0x180752b8c: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5404;

    // 0x180752c06: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v5529;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t563;
    *(uint8_t*)0x7fff001feff6 = t564;
    *(uint8_t*)0x7fff001feff5 = t565;
    *(uint8_t*)0x7fff001feff4 = t566;
    *(uint8_t*)0x7fff001feff3 = t567;
    *(uint8_t*)0x7fff001feff2 = t568;
    *(uint8_t*)0x7fff001feff1 = t569;
    *(uint64_t*)0x7fff001feff0 = v5794;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t570;
    *(uint8_t*)0x7fff001fefee = t571;
    *(uint8_t*)0x7fff001fefed = t572;
    *(uint8_t*)0x7fff001fefec = t573;
    *(uint8_t*)0x7fff001fefeb = t574;
    *(uint8_t*)0x7fff001fefea = t575;
    *(uint8_t*)0x7fff001fefe9 = t576;
    *(uint64_t*)0x7fff001fefe8 = v5798;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v5808;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t577;
    *(uint8_t*)0x7fff001fefde = t578;
    *(uint8_t*)0x7fff001fefdd = t579;
    *(uint8_t*)0x7fff001fefdc = t580;
    *(uint8_t*)0x7fff001fefdb = t581;
    *(uint8_t*)0x7fff001fefda = t582;
    *(uint8_t*)0x7fff001fefd9 = t583;
    *(uint64_t*)0x7fff001fefd8 = v5814;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t584;
    *(uint8_t*)0x7fff001fefd6 = t585;
    *(uint8_t*)0x7fff001fefd5 = t586;
    *(uint8_t*)0x7fff001fefd4 = t587;
    *(uint8_t*)0x7fff001fefd3 = t588;
    *(uint8_t*)0x7fff001fefd2 = t589;
    *(uint8_t*)0x7fff001fefd1 = t590;
    *(uint64_t*)0x7fff001fefd0 = v5772;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t591;
    *(uint8_t*)0x7fff001fefce = t592;
    *(uint8_t*)0x7fff001fefcd = t593;
    *(uint8_t*)0x7fff001fefcc = t594;
    *(uint8_t*)0x7fff001fefcb = t595;
    *(uint8_t*)0x7fff001fefca = t596;
    *(uint8_t*)0x7fff001fefc9 = t597;
    *(uint64_t*)0x7fff001fefc8 = v5806;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t598;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff077 = t599;
    *(uint8_t*)0x7fff001ff076 = t600;
    *(uint8_t*)0x7fff001ff075 = t601;
    *(uint8_t*)0x7fff001ff074 = t602;
    *(uint8_t*)0x7fff001ff073 = t603;
    *(uint8_t*)0x7fff001ff072 = t604;
    *(uint8_t*)0x7fff001ff071 = t605;
    *(uint64_t*)0x7fff001ff070 = v5930;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff07f = 0xf5;
    *(uint8_t*)0x7fff001ff07e = 0xfc;
    *(uint8_t*)0x7fff001ff07d = 0xf7;
    *(uint8_t*)0x7fff001ff07c = 0x3d;
    *(uint8_t*)0x7fff001ff07b = 0xcf;
    *(uint8_t*)0x7fff001ff07a = 0x12;
    *(uint8_t*)0x7fff001ff079 = 0xff;
    *(uint64_t*)0x7fff001ff078 = v6050;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t606;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint16_t*)0x7fff001ff060 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v6150;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t614;
    *(uint8_t*)0x7fff001fee36 = t615;
    *(uint8_t*)0x7fff001fee35 = t616;
    *(uint8_t*)0x7fff001fee34 = t617;
    *(uint8_t*)0x7fff001fee33 = t618;
    *(uint8_t*)0x7fff001fee32 = t619;
    *(uint8_t*)0x7fff001fee31 = t620;
    *(uint64_t*)0x7fff001fee30 = v6106;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6216;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t621;
    *(uint8_t*)0x7fff001fee7e = t622;
    *(uint8_t*)0x7fff001fee7d = t623;
    *(uint8_t*)0x7fff001fee7c = t624;
    *(uint8_t*)0x7fff001fee7b = t625;
    *(uint8_t*)0x7fff001fee7a = t626;
    *(uint8_t*)0x7fff001fee79 = t627;
    *(uint64_t*)0x7fff001fee78 = v6083;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v6230;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v6147;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6341;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t642;
    *(uint8_t*)0x7fff001feebe = t643;
    *(uint8_t*)0x7fff001feebd = t644;
    *(uint8_t*)0x7fff001feebc = t645;
    *(uint8_t*)0x7fff001feebb = t646;
    *(uint8_t*)0x7fff001feeba = t647;
    *(uint8_t*)0x7fff001feeb9 = t648;
    *(uint64_t*)0x7fff001feeb8 = v6090;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t649;
    *(uint8_t*)0x7fff001feec6 = t650;
    *(uint8_t*)0x7fff001feec5 = t651;
    *(uint8_t*)0x7fff001feec4 = t652;
    *(uint8_t*)0x7fff001feec3 = t653;
    *(uint8_t*)0x7fff001feec2 = t654;
    *(uint8_t*)0x7fff001feec1 = t655;
    *(uint64_t*)0x7fff001feec0 = v6092;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v6019;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t656;
    *(uint8_t*)0x7fff001feee6 = t657;
    *(uint8_t*)0x7fff001feee5 = t658;
    *(uint8_t*)0x7fff001feee4 = t659;
    *(uint8_t*)0x7fff001feee3 = t660;
    *(uint8_t*)0x7fff001feee2 = t661;
    *(uint8_t*)0x7fff001feee1 = t662;
    *(uint64_t*)0x7fff001feee0 = v6162;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t663;
    *(uint8_t*)0x7fff001feefe = t664;
    *(uint8_t*)0x7fff001feefd = t665;
    *(uint8_t*)0x7fff001feefc = t666;
    *(uint8_t*)0x7fff001feefb = t667;
    *(uint8_t*)0x7fff001feefa = t668;
    *(uint8_t*)0x7fff001feef9 = t669;
    *(uint64_t*)0x7fff001feef8 = v6159;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t670;
    *(uint8_t*)0x7fff001fee36 = t671;
    *(uint8_t*)0x7fff001fee35 = t672;
    *(uint8_t*)0x7fff001fee34 = t673;
    *(uint8_t*)0x7fff001fee33 = t674;
    *(uint8_t*)0x7fff001fee32 = t675;
    *(uint8_t*)0x7fff001fee31 = t676;
    *(uint64_t*)0x7fff001fee30 = v6357;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6505;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v6122;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v6354;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6156;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t684;
    *(uint8_t*)0x7fff001fef66 = t685;
    *(uint8_t*)0x7fff001fef65 = t686;
    *(uint8_t*)0x7fff001fef64 = t687;
    *(uint8_t*)0x7fff001fef63 = t688;
    *(uint8_t*)0x7fff001fef62 = t689;
    *(uint8_t*)0x7fff001fef61 = t690;
    *(uint64_t*)0x7fff001fef60 = v6153;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t691;
    *(uint8_t*)0x7fff001fef7e = t692;
    *(uint8_t*)0x7fff001fef7d = t693;
    *(uint8_t*)0x7fff001fef7c = t694;
    *(uint8_t*)0x7fff001fef7b = t695;
    *(uint8_t*)0x7fff001fef7a = t696;
    *(uint8_t*)0x7fff001fef79 = t697;
    *(uint64_t*)0x7fff001fef78 = v5818;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v6518;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t705;
    *(uint8_t*)0x7fff001fefbe = t706;
    *(uint8_t*)0x7fff001fefbd = t707;
    *(uint8_t*)0x7fff001fefbc = t708;
    *(uint8_t*)0x7fff001fefbb = t709;
    *(uint8_t*)0x7fff001fefba = t710;
    *(uint8_t*)0x7fff001fefb9 = t711;
    *(uint64_t*)0x7fff001fefb8 = v5828;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6108;

    // 0x1803dcd05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6784;

    // 0x180f9cdf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6817;

    // 0x180f9ce02: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6838;

    // 0x180a52717: push rbp
    *(uint8_t*)0x7fff001fee37 = t705;
    *(uint8_t*)0x7fff001fee36 = t706;
    *(uint8_t*)0x7fff001fee35 = t707;
    *(uint8_t*)0x7fff001fee34 = t708;
    *(uint8_t*)0x7fff001fee33 = t709;
    *(uint8_t*)0x7fff001fee32 = t710;
    *(uint8_t*)0x7fff001fee31 = t711;
    *(uint64_t*)0x7fff001fee30 = v5828;

    // 0x180a5272a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6899;

    // 0x180a5274f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdddbbcf8a2a97ecd;

    // 0x180a52755: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6940;

    // 0x180a52765: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdddbbcf8a2a97ece;

    // 0x180a5277d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6976;

    // 0x180a5279b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v7025;

    // 0x180a527ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x78ad24d219533e7c;

    // 0x180a527b2: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180a5288b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t712;
    *(uint8_t*)0x7fff001fedb6 = t713;
    *(uint8_t*)0x7fff001fedb5 = t714;
    *(uint8_t*)0x7fff001fedb4 = t715;
    *(uint8_t*)0x7fff001fedb3 = t716;
    *(uint8_t*)0x7fff001fedb2 = t717;
    *(uint8_t*)0x7fff001fedb1 = t718;
    *(uint64_t*)0x7fff001fedb0 = v7308;

    // 0x180a528dc: cmp r14, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x180a528e7: and ecx, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x180a528ed: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t721;
    *(uint8_t*)0x7fff001fedfe = t722;
    *(uint8_t*)0x7fff001fedfd = t723;
    *(uint8_t*)0x7fff001fedfc = t724;
    *(uint8_t*)0x7fff001fedfb = t725;
    *(uint8_t*)0x7fff001fedfa = t726;
    *(uint8_t*)0x7fff001fedf9 = t727;
    *(uint64_t*)0x7fff001fedf8 = v7423;

    // 0x180a529b8: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7653;

    // 0x180a52a08: cmp r12, rax
    *(bytes<0>*)<sym> = t728;

    // 0x180a52a3a: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7807;

    // 0x180a52a48: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t729;
    *(uint8_t*)0x7fff001fedbe = t730;
    *(uint8_t*)0x7fff001fedbd = t731;
    *(uint8_t*)0x7fff001fedbc = t732;
    *(uint8_t*)0x7fff001fedbb = t733;
    *(uint8_t*)0x7fff001fedba = t734;
    *(uint8_t*)0x7fff001fedb9 = t735;
    *(uint64_t*)0x7fff001fedb8 = v7836;

    // 0x180a52b6b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8176;

    // 0x180a52bc8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xb8;
    *(uint8_t*)0x7fff001fee04 = 0x3d;
    *(uint8_t*)0x7fff001fee03 = 0x41;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0x9c;
    *(uint64_t*)0x7fff001fee00 = v8303;

    // 0x180a52c01: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t736;
    *(uint8_t*)0x7fff001fedd6 = t737;
    *(uint8_t*)0x7fff001fedd5 = t738;
    *(uint8_t*)0x7fff001fedd4 = t739;
    *(uint8_t*)0x7fff001fedd3 = t740;
    *(uint8_t*)0x7fff001fedd2 = t741;
    *(uint8_t*)0x7fff001fedd1 = t742;
    *(uint64_t*)0x7fff001fedd0 = v8377;

    // 0x180a52c0c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v8390;

    // 0x180a52c29: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t743;
    *(uint8_t*)0x7fff001fee2e = t744;
    *(uint8_t*)0x7fff001fee2d = t745;
    *(uint8_t*)0x7fff001fee2c = t746;
    *(uint8_t*)0x7fff001fee2b = t747;
    *(uint8_t*)0x7fff001fee2a = t748;
    *(uint8_t*)0x7fff001fee29 = t749;
    *(uint64_t*)0x7fff001fee28 = v8411;

    // 0x180a52c44: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x78ad24d219533e7b;

    // 0x180a52c4b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8457;

    // 0x180a52c8c: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xe6;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0x5;
    *(uint8_t*)0x7fff001fee1c = 0x76;
    *(uint8_t*)0x7fff001fee1b = 0x35;
    *(uint8_t*)0x7fff001fee1a = 0x34;
    *(uint8_t*)0x7fff001fee19 = 0x4a;
    *(uint64_t*)0x7fff001fee18 = v8524;

    // 0x180a52cc3: mov dword ptr [rbx + r12], edx
    *(uint8_t*)0x7fff001fedab = 0xd5;
    *(uint8_t*)0x7fff001fedaa = 0x9c;
    *(uint8_t*)0x7fff001feda9 = 0xb;
    *(uint32_t*)0x7fff001feda8 = 0xd59c0b3e;

    // 0x180a52cc7: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t750;
    *(uint8_t*)0x7fff001fee46 = t751;
    *(uint8_t*)0x7fff001fee45 = t752;
    *(uint8_t*)0x7fff001fee44 = t753;
    *(uint8_t*)0x7fff001fee43 = t754;
    *(uint8_t*)0x7fff001fee42 = t755;
    *(uint8_t*)0x7fff001fee41 = t756;
    *(uint64_t*)0x7fff001fee40 = v8363;

    // 0x180a52d04: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v8371;

    // 0x180a52d08: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t757;
    *(uint8_t*)0x7fff001fee7e = t758;
    *(uint8_t*)0x7fff001fee7d = t759;
    *(uint8_t*)0x7fff001fee7c = t760;
    *(uint8_t*)0x7fff001fee7b = t761;
    *(uint8_t*)0x7fff001fee7a = t762;
    *(uint8_t*)0x7fff001fee79 = t763;
    *(uint64_t*)0x7fff001fee78 = v8680;

    // 0x180a52d2e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t764;
    *(uint8_t*)0x7fff001fee26 = t765;
    *(uint8_t*)0x7fff001fee25 = t766;
    *(uint8_t*)0x7fff001fee24 = t767;
    *(uint8_t*)0x7fff001fee23 = t768;
    *(uint8_t*)0x7fff001fee22 = t769;
    *(uint8_t*)0x7fff001fee21 = t770;
    *(uint64_t*)0x7fff001fee20 = v8754;

    // 0x180a52dbf: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8907;

    // 0x180a52e09: mov qword ptr [r9 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9002;

    // 0x180a52e37: mov qword ptr [r9 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9046;

    // 0x180a52e55: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v9087;

    // 0x180a52e6e: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t778;
    *(uint8_t*)0x7fff001fefe6 = t779;
    *(uint8_t*)0x7fff001fefe5 = t780;
    *(uint8_t*)0x7fff001fefe4 = t781;
    *(uint8_t*)0x7fff001fefe3 = t782;
    *(uint8_t*)0x7fff001fefe2 = t783;
    *(uint8_t*)0x7fff001fefe1 = t784;
    *(uint64_t*)0x7fff001fefe0 = v9116;

    // 0x1803b2418: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803b241d;

    // 0x1803b2425: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803b242a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t785;
    *(uint8_t*)0x7fff001feff6 = t786;
    *(uint8_t*)0x7fff001feff5 = t787;
    *(uint8_t*)0x7fff001feff4 = t788;
    *(uint8_t*)0x7fff001feff3 = t789;
    *(uint8_t*)0x7fff001feff2 = t790;
    *(uint8_t*)0x7fff001feff1 = t791;
    *(uint64_t*)0x7fff001feff0 = v9255;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t792;
    *(uint8_t*)0x7fff001fefee = t793;
    *(uint8_t*)0x7fff001fefed = t794;
    *(uint8_t*)0x7fff001fefec = t795;
    *(uint8_t*)0x7fff001fefeb = t796;
    *(uint8_t*)0x7fff001fefea = t797;
    *(uint8_t*)0x7fff001fefe9 = t798;
    *(uint64_t*)0x7fff001fefe8 = v9259;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9269;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v9275;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t806;
    *(uint8_t*)0x7fff001fefd6 = t807;
    *(uint8_t*)0x7fff001fefd5 = t808;
    *(uint8_t*)0x7fff001fefd4 = t809;
    *(uint8_t*)0x7fff001fefd3 = t810;
    *(uint8_t*)0x7fff001fefd2 = t811;
    *(uint8_t*)0x7fff001fefd1 = t812;
    *(uint64_t*)0x7fff001fefd0 = v9233;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t813;
    *(uint8_t*)0x7fff001fefce = t814;
    *(uint8_t*)0x7fff001fefcd = t815;
    *(uint8_t*)0x7fff001fefcc = t816;
    *(uint8_t*)0x7fff001fefcb = t817;
    *(uint8_t*)0x7fff001fefca = t818;
    *(uint8_t*)0x7fff001fefc9 = t819;
    *(uint64_t*)0x7fff001fefc8 = v9267;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47e0668: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
