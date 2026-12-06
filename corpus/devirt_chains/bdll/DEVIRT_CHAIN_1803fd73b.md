# Devirtualized pseudocode — chain bdll_1803fd73b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd73b` |
| seed | `0x3263a8e05d632b78` |
| insns_emulated | `960` |
| expected_insns | `718` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 1288 |
| stmts after lifting | 2134 |
| constant-only writes before fold | 1008 |
| constant-only writes after fold  | 1008 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 512 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x4
   r13 = 0x0
   rsp = 0x7fff001feee0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (0x58 + v2816)
    t2 = (v2871 >> 0x25)
    t3 = (v2880 & v2869)
    t4 = zext<?>(v2897)
    t5 = (v2898 << 0x25)
    t6 = (v2882 - v2913)
    t7 = (v2915 + v2906)
    t8 = (v3010 & v3008)
    t9 = (v2869 & v3008)
   t10 = (v3026 >> 0x28)
   t11 = zext<?>(v3043)
   t12 = (v3044 << 0x28)
   t13 = (v3061 ^ v3059)
   t14 = (v3063 * v3059)
   t15 = (v3074 >> 0x3c)
   t16 = (v3083 >> 0x20)
   t17 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t18 = (v3019 - v2913)
   t19 = (v3099 + v3052)
   t20 = (v3092 ^ v3070)
   t21 = (v3115 * v3059)
   t22 = (v3128 ^ v3126)
   t23 = (v3130 * v3126)
   t24 = (v3141 >> 0x3c)
   t25 = (v3150 >> 0x20)
   t26 = (v3152 >> (zext<64>(extract<7:0>(v3143)) & 0x3f))
   t27 = (v3168 ^ v3166)
   t28 = (v3170 * v3166)
   t29 = (v3181 >> 0x3c)
   t30 = (v3190 >> 0x20)
   t31 = (v3192 >> (zext<64>(extract<7:0>(v3183)) & 0x3f))
   t32 = (v3159 ^ v3137)
   t33 = (v3206 * v3126)
   t34 = (v3199 ^ v3177)
   t35 = (v3217 * v3166)
   t36 = (v3224 ^ v3122)
   t37 = (v3235 ^ v3228)
   t38 = (v3246 ^ v3244)
   t39 = (v3248 * v3244)
   t40 = (v3259 >> 0x3c)
   t41 = (v3268 >> 0x20)
   t42 = (v3270 >> (zext<64>(extract<7:0>(v3261)) & 0x3f))
   t43 = (v3277 ^ v3255)
   t44 = (v3284 * v3244)
   t45 = (v3291 ^ v3122)
   t46 = (v3302 ^ v3295)
   t47 = (v3213 ^ v3122)
   t48 = (v3352 + v3334)
   t49 = (v3304 | v3237)
   t50 = concat(0x0, ((v3374 == 1) ? 0x1 : 0x0))
   t51 = (v3380 ^ v3378)
   t52 = (v3382 * v3378)
   t53 = (v3393 >> 0x3c)
   t54 = (v3402 >> 0x20)
   t55 = (v3404 >> (zext<64>(extract<7:0>(v3395)) & 0x3f))
   t56 = (v3411 ^ v3389)
   t57 = (v3418 * v3378)
   t58 = (v3425 ^ v3122)
   t59 = concat(0x0, ((v3444 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3450)
   t61 = (v3354 * v3451)
   t62 = (v3494 ^ v3492)
   t63 = (v3496 * v3492)
   t64 = (v3507 >> 0x3c)
   t65 = (v3516 >> 0x20)
   t66 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t67 = (v3525 ^ v3503)
   t68 = (v3532 * v3492)
   t69 = (v3545 ^ v3543)
   t70 = (v3547 * v3543)
   t71 = (v3558 >> 0x3c)
   t72 = (v3567 >> 0x20)
   t73 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t74 = (v3576 ^ v3554)
   t75 = (v3583 * v3543)
   t76 = (v3590 ^ v3539)
   t77 = (v3603 ^ v3601)
   t78 = (v3605 * v3601)
   t79 = (v3616 >> 0x3c)
   t80 = (v3625 >> 0x20)
   t81 = (v3627 >> (zext<64>(extract<7:0>(v3618)) & 0x3f))
   t82 = (v3641 ^ v3594)
   t83 = (v3634 ^ v3612)
   t84 = (v3650 * v3601)
   t85 = (v3657 ^ v3539)
   t86 = (v3668 ^ v3661)
   t87 = (v3670 | v3643)
   t88 = (v3686 ^ v3684)
   t89 = (v3688 * v3684)
   t90 = (v3699 >> 0x3c)
   t91 = (v3708 >> 0x20)
   t92 = (v3710 >> (zext<64>(extract<7:0>(v3701)) & 0x3f))
   t93 = (v3717 ^ v3695)
   t94 = (v3724 * v3684)
   t95 = (v3731 ^ v3539)
   t96 = (v3742 ^ v3735)
   t97 = (v3771 - v3469)
   t98 = (v3744 | v3677)
   t99 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
  t100 = (v3807 ^ v3803)
  t101 = (v3809 * v3803)
  t102 = (v3820 >> 0x3c)
  t103 = (v3829 >> 0x20)
  t104 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
  t105 = (v3838 ^ v3816)
  t106 = (v3863 * v3803)
  t107 = (v3870 ^ v3539)
  t108 = (v3900 - v3892)
  t109 = (v3910 + v3902)
  t110 = (v3936 ^ v3934)
  t111 = (v3938 * v3934)
  t112 = (v3949 >> 0x3c)
  t113 = (v3958 >> 0x20)
  t114 = (v3960 >> (zext<64>(extract<7:0>(v3951)) & 0x3f))
  t115 = (v3967 ^ v3945)
  t116 = (v3983 ^ v3981)
  t117 = (v3985 * v3981)
  t118 = (v3996 >> 0x3c)
  t119 = (v4005 >> 0x20)
  t120 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
  t121 = (v3974 * v3934)
  t122 = (v4014 ^ v3992)
  t123 = (v4025 * v3981)
  t124 = (v4021 ^ v4032)
  t125 = (v4045 ^ v4043)
  t126 = (v4047 * v4043)
  t127 = (v4058 >> 0x3c)
  t128 = (v4067 >> 0x20)
  t129 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
  t130 = (v4083 ^ v4036)
  t131 = (v4076 ^ v4054)
  t132 = (v4092 * v4043)
  t133 = (v4099 ^ v4032)
  t134 = (v4110 ^ v4103)
  t135 = (v4112 | v4085)
  t136 = (v4128 ^ v4126)
  t137 = (v4141 * v4126)
  t138 = (v4152 >> 0x3c)
  t139 = (v4161 >> 0x20)
  t140 = (v4163 >> (zext<64>(extract<7:0>(v4154)) & 0x3f))
  t141 = (v4170 ^ v4148)
  t142 = (v4177 * v4126)
  t143 = (v4184 ^ v4032)
  t144 = (v4195 ^ v4188)
  t145 = (v4224 - v3932)
  t146 = (v4197 | v4119)
  t147 = concat(0x0, ((v4258 == 1) ? 0x1 : 0x0))
  t148 = (v4286 ^ v4284)
  t149 = (v4288 * v4284)
  t150 = (v4299 >> 0x3c)
  t151 = (v4308 >> 0x20)
  t152 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
  t153 = (v4317 ^ v4295)
  t154 = (v4324 * v4284)
  t155 = (v4331 ^ v4032)
  t156 = (v4353 - v4226)
  t157 = (v4384 + v4376)
  t158 = (v4400 ^ v4398)
  t159 = (v4402 * v4398)
  t160 = (v4413 >> 0x3c)
  t161 = (v4422 >> 0x20)
  t162 = (v4424 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
  t163 = (v4440 ^ v4438)
  t164 = (v4442 * v4438)
  t165 = (v4453 >> 0x3c)
  t166 = (v4462 >> 0x20)
  t167 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
  t168 = (v4431 ^ v4409)
  t169 = (v4478 * v4398)
  t170 = (v4471 ^ v4449)
  t171 = (v4489 * v4438)
  t172 = (v4485 ^ v4496)
  t173 = (v4507 ^ v4500)
  t174 = (v4518 ^ v4516)
  t175 = (v4520 * v4516)
  t176 = (v4531 >> 0x3c)
  t177 = (v4540 >> 0x20)
  t178 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
  t179 = (v4549 ^ v4527)
  t180 = (v4556 * v4516)
  t181 = (v4563 ^ v4496)
  t182 = (v4574 ^ v4567)
  t183 = (v4610 - v4600)
  t184 = (v4576 | v4509)
  t185 = concat(extract<63:8>(v4509), ((v4642 == 1) ? 0x1 : 0x0))
  t186 = (v4648 ^ v4646)
  t187 = (v4650 * v4646)
  t188 = (v4661 >> 0x3c)
  t189 = (v4670 >> 0x20)
  t190 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
  t191 = concat(extract<63:8>(v4509), 0x0)
  t192 = (v4679 ^ v4657)
  t193 = (v4693 * v4646)
  t194 = (v4700 ^ v4496)
  t195 = concat(0x0, ((v4719 == 1) ? 0x1 : 0x0))
  t196 = (v4852 ^ v4850)
  t197 = (v4854 * v4850)
  t198 = (v4865 >> 0x3c)
  t199 = (v4874 >> 0x20)
  t200 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t201 = (v4883 ^ v4861)
  t202 = (v4890 * v4850)
  t203 = (v4897 ^ v4496)
  t204 = (v4901 - v4226)
  t205 = (v4951 + v4943)
  t206 = (v4600 + v4729)
  t207 = (v4988 + v4980)
  t208 = (v5043 * v5045)
  t209 = zext<?>(v5145)
  t210 = (v4729 + v5159)
  t211 = (v4396 - v5161)
  t212 = (v5112 + v5163)
  t213 = (v4809 - v5161)
  t214 = (v5224 - v5193)
  t215 = (v5248 - v5240)
  t216 = (v5291 + v5283)
  t217 = (v5336 - v5328)
  t218 = (v5427 * v5423)
  t219 = (v5433 * v5425)
  t220 = (v5445 + v5441)
  t221 = (v5480 + v5472)
  t222 = (v5515 + v5507)
  t223 = (v5550 + v5542)
  t224 = (v5423 + v5577)
  t225 = (v5633 - v5635)
  t226 = (v5645 + v5637)
  t227 = (v5661 - v5635)
  t228 = (v5679 + v5671)
  t229 = (v5711 + v5703)
  t230 = (v5729 + v5721)
  t231 = (v5812 * v5814)
  t232 = (v5820 - v5816)
  t233 = (v5816 + v5025)
  t234 = (v5840 + v5838)
  t235 = (v5895 * v5897)
  t236 = (v5899 + v5907)
  t237 = (v5907 + v5897)
  t238 = (v5915 * v5814)
  t239 = (v5923 - v5931)
  t240 = (v5956 - v5954)
  t241 = (v5958 * v5947)
  t242 = (v5966 + v5954)
  t243 = (v5931 + v5905)
  t244 = (v5997 + v5989)
  t245 = (v6026 - v6028)
  t246 = (v6030 * v5947)
  t247 = (v6038 + v6028)
  t248 = (v6178 + v6170)
  t249 = (v5429 + v6209)
  t250 = (v6322 + v6314)
  t251 = (v6324 + v5002)
  t252 = zext<?>(v6550)
  t253 = (v6557 * v6555)
  t254 = (v6563 >> 0x20)
  t255 = (v6572 >> 0x3c)
  t256 = (v6565 >> (zext<64>(extract<7:0>(v6574)) & 0x3f))
  t257 = (v6581 ^ v6559)
  t258 = (v6590 * v6555)
  t259 = (v6597 ^ v6384)
  t260 = (v6615 * v6601)
  t261 = (v6621 ^ v6617)
  t262 = (v6630 * v6601)
  t263 = (v6636 ^ v6632)
  t264 = (v6645 * v6601)
  t265 = (v6651 ^ v6647)
  t266 = (v6660 * v6601)
  t267 = zext<?>(v6673)
  t268 = (v6623 ^ v6674)
  t269 = (v6676 * v6638)
  t270 = (v6695 ^ v6687)
  t271 = zext<?>(v6713)
  t272 = (v6683 ^ v6714)
  t273 = (v6716 * v6638)
  t274 = (v6687 + v6653)
  t275 = (v6735 ^ v6727)
  t276 = zext<?>(v6753)
  t277 = (v6723 ^ v6754)
  t278 = (v6756 * v6638)
  t279 = (v6727 + v6653)
  t280 = (v6775 ^ v6767)
  t281 = zext<?>(v6793)
  t282 = (v6763 ^ v6794)
  t283 = (v6796 * v6638)
  t284 = (v6767 + v6653)
  t285 = (v6815 ^ v6807)
  t286 = (v6662 ^ v6588)
  t287 = zext<?>(v6849)
  t288 = (v6892 * v6601)
  t289 = (v6898 ^ v6384)
  t290 = (v6911 ^ v6894)
  t291 = (v6925 * v6601)
  t292 = (v6931 ^ v6927)
  t293 = (v6940 * v6601)
  t294 = (v6946 - v6942)
  t295 = (v7054 * v7052)
  t296 = (v7060 >> 0x20)
  t297 = (v7069 >> 0x3c)
  t298 = (v7062 >> (zext<64>(extract<7:0>(v7071)) & 0x3f))
  t299 = (v7078 ^ v7056)
  t300 = (v7085 * v7052)
  t301 = (v7092 ^ v7050)
  t302 = (v7103 * v7096)
  t303 = -(v7105)
  t304 = (v7121 * v7096)
  t305 = -(v7123)
  t306 = (v7139 * v7096)
  t307 = -(v7141)
  t308 = (v7157 * v7096)
  t309 = -(v7159)
  t310 = (v7175 * v7096)
  t311 = (v7181 ^ v7050)
  t312 = (v7183 ^ v7177)
  t313 = (v7197 * v7096)
  t314 = (v7203 - v7199)
  t315 = (v7267 * v7265)
  t316 = (v7273 >> 0x20)
  t317 = (v7282 >> 0x3c)
  t318 = (v7275 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
  t319 = (v7291 ^ v7269)
  t320 = (v7298 * v7265)
  t321 = (v7305 ^ v7190)
  t322 = (v7316 * v7309)
  t323 = (v7322 ^ v7318)
  t324 = (v7331 * v7309)
  t325 = (v7337 ^ v7333)
  t326 = (v7346 * v7309)
  t327 = (v7352 ^ v7348)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2247)
  t385 = extract<55:48>(v2247)
  t386 = extract<47:40>(v2247)
  t387 = extract<39:32>(v2247)
  t388 = extract<31:24>(v2247)
  t389 = extract<23:16>(v2247)
  t390 = extract<15:8>(v2247)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = (v2882 - 0x58)
  t413 = (extract<31:0>(v2873) + zext<?>(v2891))
  t414 = (v3019 - v3012)
  t415 = (extract<31:0>(v3028) + zext<?>(v3037))
  t416 = extract<63:56>(v3334)
  t417 = extract<55:48>(v3334)
  t418 = extract<47:40>(v3334)
  t419 = extract<39:32>(v3334)
  t420 = extract<31:24>(v3334)
  t421 = extract<23:16>(v3334)
  t422 = extract<15:8>(v3334)
  t423 = (v3429 - v3436)
  t424 = (extract<31:0>(v3448) & extract<31:0>(v3376))
  t425 = extract<63:56>(v3451)
  t426 = extract<55:48>(v3451)
  t427 = extract<47:40>(v3451)
  t428 = extract<39:32>(v3451)
  t429 = extract<31:24>(v3450)
  t430 = extract<23:16>(v3450)
  t431 = extract<15:8>(v3450)
  t432 = extract<63:56>(v3874)
  t433 = extract<55:48>(v3874)
  t434 = extract<47:40>(v3874)
  t435 = extract<39:32>(v3874)
  t436 = extract<31:24>(v3874)
  t437 = extract<23:16>(v3874)
  t438 = extract<15:8>(v3874)
  t439 = extract<63:56>(v3805)
  t440 = extract<55:48>(v3805)
  t441 = extract<47:40>(v3805)
  t442 = extract<39:32>(v3805)
  t443 = extract<31:24>(v3805)
  t444 = extract<23:16>(v3805)
  t445 = extract<15:8>(v3805)
  t446 = extract<63:56>(v4335)
  t447 = extract<55:48>(v4335)
  t448 = extract<47:40>(v4335)
  t449 = extract<39:32>(v4335)
  t450 = extract<31:24>(v4335)
  t451 = extract<23:16>(v4335)
  t452 = extract<15:8>(v4335)
  t453 = extract<63:56>(v4226)
  t454 = extract<55:48>(v4226)
  t455 = extract<47:40>(v4226)
  t456 = extract<39:32>(v4226)
  t457 = extract<31:24>(v4226)
  t458 = extract<23:16>(v4226)
  t459 = extract<15:8>(v4226)
  t460 = (v4704 - v4711)
  t461 = extract<63:56>(v4731)
  t462 = extract<55:48>(v4731)
  t463 = extract<47:40>(v4731)
  t464 = extract<39:32>(v4731)
  t465 = extract<31:24>(v4731)
  t466 = extract<23:16>(v4731)
  t467 = extract<15:8>(v4731)
  t468 = extract<63:56>(v4757)
  t469 = extract<55:48>(v4757)
  t470 = extract<47:40>(v4757)
  t471 = extract<39:32>(v4757)
  t472 = extract<31:24>(v4757)
  t473 = extract<23:16>(v4757)
  t474 = extract<15:8>(v4757)
  t475 = extract<63:56>(v4770)
  t476 = extract<55:48>(v4770)
  t477 = extract<47:40>(v4770)
  t478 = extract<39:32>(v4770)
  t479 = extract<31:24>(v4770)
  t480 = extract<23:16>(v4770)
  t481 = extract<15:8>(v4770)
  t482 = extract<63:56>(v4783)
  t483 = extract<55:48>(v4783)
  t484 = extract<47:40>(v4783)
  t485 = extract<39:32>(v4783)
  t486 = extract<31:24>(v4783)
  t487 = extract<23:16>(v4783)
  t488 = extract<15:8>(v4783)
  t489 = extract<63:56>(v4796)
  t490 = extract<55:48>(v4796)
  t491 = extract<47:40>(v4796)
  t492 = extract<39:32>(v4796)
  t493 = extract<31:24>(v4796)
  t494 = extract<23:16>(v4796)
  t495 = extract<15:8>(v4796)
  t496 = extract<63:56>(v4901)
  t497 = extract<55:48>(v4901)
  t498 = extract<47:40>(v4901)
  t499 = extract<39:32>(v4901)
  t500 = extract<31:24>(v4901)
  t501 = extract<23:16>(v4901)
  t502 = extract<15:8>(v4901)
  t503 = extract<63:56>(v5002)
  t504 = extract<55:48>(v5002)
  t505 = extract<47:40>(v5002)
  t506 = extract<39:32>(v5002)
  t507 = extract<31:24>(v5002)
  t508 = extract<23:16>(v5002)
  t509 = extract<15:8>(v5002)
  t510 = extract<63:56>(v5061)
  t511 = extract<55:48>(v5061)
  t512 = extract<47:40>(v5061)
  t513 = extract<39:32>(v5061)
  t514 = extract<31:24>(v5061)
  t515 = extract<23:16>(v5061)
  t516 = extract<15:8>(v5061)
  t517 = extract<63:56>(v5080)
  t518 = extract<55:48>(v5080)
  t519 = extract<47:40>(v5080)
  t520 = extract<39:32>(v5080)
  t521 = extract<31:24>(v5080)
  t522 = extract<23:16>(v5080)
  t523 = extract<15:8>(v5080)
  t524 = extract<63:56>(v5126)
  t525 = extract<55:48>(v5126)
  t526 = extract<47:40>(v5126)
  t527 = extract<39:32>(v5126)
  t528 = extract<31:24>(v5126)
  t529 = extract<23:16>(v5126)
  t530 = extract<15:8>(v5126)
  t531 = extract<31:0>(v4396)
  t532 = extract<63:56>(v5146)
  t533 = extract<55:48>(v5146)
  t534 = extract<47:40>(v5146)
  t535 = extract<39:32>(v5146)
  t536 = extract<31:24>(v4396)
  t537 = extract<23:16>(v4396)
  t538 = extract<15:8>(v4396)
  t539 = extract<63:56>(v5193)
  t540 = extract<55:48>(v5193)
  t541 = extract<47:40>(v5193)
  t542 = extract<39:32>(v5193)
  t543 = extract<31:24>(v5193)
  t544 = extract<23:16>(v5193)
  t545 = extract<15:8>(v5193)
  t546 = extract<63:56>(v5871)
  t547 = extract<55:48>(v5871)
  t548 = extract<47:40>(v5871)
  t549 = extract<39:32>(v5871)
  t550 = extract<31:24>(v5871)
  t551 = extract<23:16>(v5871)
  t552 = extract<15:8>(v5871)
  t553 = extract<63:56>(v5861)
  t554 = extract<55:48>(v5861)
  t555 = extract<47:40>(v5861)
  t556 = extract<39:32>(v5861)
  t557 = extract<31:24>(v5861)
  t558 = extract<23:16>(v5861)
  t559 = extract<15:8>(v5861)
  t560 = extract<63:56>(v5970)
  t561 = extract<55:48>(v5970)
  t562 = extract<47:40>(v5970)
  t563 = extract<39:32>(v5970)
  t564 = extract<31:24>(v5970)
  t565 = extract<23:16>(v5970)
  t566 = extract<15:8>(v5970)
  t567 = extract<63:56>(v6007)
  t568 = extract<55:48>(v6007)
  t569 = extract<47:40>(v6007)
  t570 = extract<39:32>(v6007)
  t571 = extract<31:24>(v6007)
  t572 = extract<23:16>(v6007)
  t573 = extract<15:8>(v6007)
  t574 = extract<63:56>(v6042)
  t575 = extract<55:48>(v6042)
  t576 = extract<47:40>(v6042)
  t577 = extract<39:32>(v6042)
  t578 = extract<31:24>(v6042)
  t579 = extract<23:16>(v6042)
  t580 = extract<15:8>(v6042)
  t581 = extract<63:56>(v6082)
  t582 = extract<55:48>(v6082)
  t583 = extract<47:40>(v6082)
  t584 = extract<39:32>(v6082)
  t585 = extract<31:24>(v6082)
  t586 = extract<23:16>(v6082)
  t587 = extract<15:8>(v6082)
  t588 = extract<63:56>(v6127)
  t589 = extract<55:48>(v6127)
  t590 = extract<47:40>(v6127)
  t591 = extract<39:32>(v6127)
  t592 = extract<31:24>(v6127)
  t593 = extract<23:16>(v6127)
  t594 = extract<15:8>(v6127)
  t595 = extract<63:56>(v6188)
  t596 = extract<55:48>(v6188)
  t597 = extract<47:40>(v6188)
  t598 = extract<39:32>(v6188)
  t599 = extract<31:24>(v6188)
  t600 = extract<23:16>(v6188)
  t601 = extract<15:8>(v6188)
  t602 = extract<63:56>(v6390)
  t603 = extract<55:48>(v6390)
  t604 = extract<47:40>(v6390)
  t605 = extract<39:32>(v6390)
  t606 = extract<31:24>(v6390)
  t607 = extract<23:16>(v6390)
  t608 = extract<15:8>(v6390)
  t609 = extract<63:56>(v6394)
  t610 = extract<55:48>(v6394)
  t611 = extract<47:40>(v6394)
  t612 = extract<39:32>(v6394)
  t613 = extract<31:24>(v6394)
  t614 = extract<23:16>(v6394)
  t615 = extract<15:8>(v6394)
  t616 = extract<63:56>(v6414)
  t617 = extract<55:48>(v6414)
  t618 = extract<47:40>(v6414)
  t619 = extract<39:32>(v6414)
  t620 = extract<31:24>(v6414)
  t621 = extract<23:16>(v6414)
  t622 = extract<15:8>(v6414)
  t623 = extract<63:56>(v6410)
  t624 = extract<55:48>(v6410)
  t625 = extract<47:40>(v6410)
  t626 = extract<39:32>(v6410)
  t627 = extract<31:24>(v6410)
  t628 = extract<23:16>(v6410)
  t629 = extract<15:8>(v6410)
  t630 = extract<63:56>(v6368)
  t631 = extract<55:48>(v6368)
  t632 = extract<47:40>(v6368)
  t633 = extract<39:32>(v6368)
  t634 = extract<31:24>(v6368)
  t635 = extract<23:16>(v6368)
  t636 = extract<15:8>(v6368)
  t637 = extract<63:56>(v6424)
  t638 = extract<55:48>(v6424)
  t639 = extract<47:40>(v6424)
  t640 = extract<39:32>(v6424)
  t641 = extract<31:24>(v6424)
  t642 = extract<23:16>(v6424)
  t643 = extract<15:8>(v6424)
  t644 = extract<63:56>(v6402)
  t645 = extract<55:48>(v6402)
  t646 = extract<47:40>(v6402)
  t647 = extract<39:32>(v6402)
  t648 = extract<31:24>(v6402)
  t649 = extract<23:16>(v6402)
  t650 = extract<15:8>(v6402)
  t651 = extract<31:0>(v6374)
  t652 = extract<31:24>(v6374)
  t653 = extract<23:16>(v6374)
  t654 = extract<15:8>(v6374)
  t655 = extract<7:0>(v6374)
  t656 = zext<?>(v6612)
  t657 = (v6697 - v6588)
  t658 = zext<?>(v6611)
  t659 = (v6737 - v6588)
  t660 = zext<?>(v6610)
  t661 = (v6777 - v6588)
  t662 = zext<?>(v6609)
  t663 = (v6817 - v6588)
  t664 = extract<31:0>(v6842)
  t665 = extract<31:24>(v6396)
  t666 = extract<23:16>(v6396)
  t667 = extract<15:8>(v6396)
  t668 = extract<7:0>(v6396)
  t669 = extract<31:0>(v6396)
  t670 = extract<63:56>(v6384)
  t671 = extract<55:48>(v6384)
  t672 = extract<47:40>(v6384)
  t673 = extract<39:32>(v6384)
  t674 = extract<31:24>(v6384)
  t675 = extract<23:16>(v6384)
  t676 = extract<15:8>(v6384)
  t677 = extract<63:56>(v6803)
  t678 = extract<55:48>(v6803)
  t679 = extract<47:40>(v6803)
  t680 = extract<39:32>(v6803)
  t681 = extract<31:24>(v6803)
  t682 = extract<23:16>(v6803)
  t683 = extract<15:8>(v6803)
  t684 = extract<63:56>(v6842)
  t685 = extract<55:48>(v6842)
  t686 = extract<47:40>(v6842)
  t687 = extract<39:32>(v6842)
  t688 = extract<31:24>(v6842)
  t689 = extract<23:16>(v6842)
  t690 = extract<15:8>(v6842)
  t691 = extract<63:56>(v6601)
  t692 = extract<55:48>(v6601)
  t693 = extract<47:40>(v6601)
  t694 = extract<39:32>(v6601)
  t695 = extract<31:24>(v6601)
  t696 = extract<23:16>(v6601)
  t697 = extract<15:8>(v6601)
  t698 = extract<63:56>(v6653)
  t699 = extract<55:48>(v6653)
  t700 = extract<47:40>(v6653)
  t701 = extract<39:32>(v6653)
  t702 = extract<31:24>(v6653)
  t703 = extract<23:16>(v6653)
  t704 = extract<15:8>(v6653)
  t705 = extract<63:56>(v6553)
  t706 = extract<55:48>(v6553)
  t707 = extract<47:40>(v6553)
  t708 = extract<39:32>(v6553)
  t709 = extract<31:24>(v6553)
  t710 = extract<23:16>(v6553)
  t711 = extract<15:8>(v6553)
  t712 = extract<63:56>(v7048)
  t713 = extract<55:48>(v7048)
  t714 = extract<47:40>(v7048)
  t715 = extract<39:32>(v7048)
  t716 = extract<31:24>(v7048)
  t717 = extract<23:16>(v7048)
  t718 = extract<15:8>(v7048)
  t719 = extract<63:56>(v7050)
  t720 = extract<55:48>(v7050)
  t721 = extract<47:40>(v7050)
  t722 = extract<39:32>(v7050)
  t723 = extract<31:24>(v7050)
  t724 = extract<23:16>(v7050)
  t725 = extract<15:8>(v7050)
  t726 = (v7339 & v7324)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181134271: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809cae35: mov rbp, rsp
    rbp = v2783;

    // 0x1809cae43: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x1809cae48: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1809cae7a: lea r11, [r14 + 0x58]
    r11 = t1;

    // 0x1809cae7e: mov rcx, r14
    rcx = v2816;

    // 0x1809cae81: shr rcx, 0x25
    rcx = t2;

    // 0x1809cae8f: and rdx, r11
    rdx = t3;

    // 0x1809cae96: adc ecx, 0
    rcx = t4;

    // 0x1809cae99: shl rcx, 0x25
    rcx = t5;

    // 0x1809caea4: sub rdx, r9
    rdx = t6;

    // 0x1809caea7: add rdx, rcx
    rdx = t7;

    // 0x1809caeae: mov r13, rdx
    r13 = v2931;

    // 0x1809caeeb: mov rdx, r14
    rdx = v2816;

    // 0x1809caeee: and rdx, rcx
    rdx = t8;

    // 0x1809caef1: and r11, rcx
    r11 = t9;

    // 0x1809caef4: mov rsi, r14
    rsi = v2816;

    // 0x1809caef7: shr rsi, 0x28
    rsi = t10;

    // 0x1809caefe: adc esi, 0
    rsi = t11;

    // 0x1809caf01: shl rsi, 0x28
    rsi = t12;

    // 0x1809caf0f: mov r8, r14
    r8 = v2816;

    // 0x1809caf12: xor r8, rdi
    r8 = t13;

    // 0x1809caf15: imul r8, rdi
    r8 = t14;

    // 0x1809caf19: mov rcx, r8
    rcx = v3070;

    // 0x1809caf1c: shr rcx, 0x3c
    rcx = t15;

    // 0x1809caf20: mov rdx, r8
    rdx = v3070;

    // 0x1809caf23: shr rdx, 0x20
    rdx = t16;

    // 0x1809caf27: shr rdx, cl
    rdx = t17;

    // 0x1809caf2a: sub r11, r9
    r11 = t18;

    // 0x1809caf2d: add r11, rsi
    r11 = t19;

    // 0x1809caf30: xor rdx, r8
    rdx = t20;

    // 0x1809caf33: imul rdx, rdi
    rdx = t21;

    // 0x1809caf41: mov rdi, r14
    rdi = v2816;

    // 0x1809caf44: xor rdi, rsi
    rdi = t22;

    // 0x1809caf47: imul rdi, rsi
    rdi = t23;

    // 0x1809caf4b: mov rcx, rdi
    rcx = v3137;

    // 0x1809caf4e: shr rcx, 0x3c
    rcx = t24;

    // 0x1809caf52: mov rbx, rdi
    rbx = v3137;

    // 0x1809caf55: shr rbx, 0x20
    rbx = t25;

    // 0x1809caf59: shr rbx, cl
    rbx = t26;

    // 0x1809caf66: mov r9, r14
    r9 = v2816;

    // 0x1809caf69: xor r9, r8
    r9 = t27;

    // 0x1809caf6c: imul r9, r8
    r9 = t28;

    // 0x1809caf70: mov rcx, r9
    rcx = v3177;

    // 0x1809caf73: shr rcx, 0x3c
    rcx = t29;

    // 0x1809caf77: mov r10, r9
    r10 = v3177;

    // 0x1809caf7a: shr r10, 0x20
    r10 = t30;

    // 0x1809caf7e: shr r10, cl
    r10 = t31;

    // 0x1809caf81: xor rbx, rdi
    rbx = t32;

    // 0x1809caf84: imul rbx, rsi
    rbx = t33;

    // 0x1809caf88: xor r10, r9
    r10 = t34;

    // 0x1809caf8b: imul r10, r8
    r10 = t35;

    // 0x1809caf8f: xor r10, rdx
    r10 = t36;

    // 0x1809caf9c: xor rdi, r10
    rdi = t37;

    // 0x1809cafa9: mov r8, r14
    r8 = v2816;

    // 0x1809cafac: xor r8, rsi
    r8 = t38;

    // 0x1809cafaf: imul r8, rsi
    r8 = t39;

    // 0x1809cafb3: mov rcx, r8
    rcx = v3255;

    // 0x1809cafb6: shr rcx, 0x3c
    rcx = t40;

    // 0x1809cafba: mov r9, r8
    r9 = v3255;

    // 0x1809cafbd: shr r9, 0x20
    r9 = t41;

    // 0x1809cafc1: shr r9, cl
    r9 = t42;

    // 0x1809cafc4: xor r9, r8
    r9 = t43;

    // 0x1809cafc7: imul r9, rsi
    r9 = t44;

    // 0x1809cafcb: xor r9, rdx
    r9 = t45;

    // 0x1809cafd8: xor rcx, r9
    rcx = t46;

    // 0x1809cafdb: sub r11, r13
    r11 = v3107;

    // 0x1809cafe6: xor rbx, rdx
    rbx = t47;

    // 0x1809caff7: add rsi, rbx
    rsi = t48;

    // 0x1809caffc: or rcx, rdi
    rcx = t49;

    // 0x1809cafff: sete bl
    rbx = t50;

    // 0x1809cb00c: mov r8, r14
    r8 = v2816;

    // 0x1809cb00f: xor r8, rdi
    r8 = t51;

    // 0x1809cb012: imul r8, rdi
    r8 = t52;

    // 0x1809cb016: mov rcx, r8
    rcx = v3389;

    // 0x1809cb019: shr rcx, 0x3c
    rcx = t53;

    // 0x1809cb01d: mov r9, r8
    r9 = v3389;

    // 0x1809cb020: shr r9, 0x20
    r9 = t54;

    // 0x1809cb024: shr r9, cl
    r9 = t55;

    // 0x1809cb027: xor r9, r8
    r9 = t56;

    // 0x1809cb02a: imul r9, rdi
    r9 = t57;

    // 0x1809cb02e: xor r9, rdx
    r9 = t58;

    // 0x1809cb043: sete cl
    rcx = t59;

    // 0x1809cb046: and ecx, ebx
    rcx = t60;

    // 0x1809cb04c: imul rsi, rcx
    rsi = t61;

    // 0x1809cb06c: mov r8, r14
    r8 = v2816;

    // 0x1809cb06f: xor r8, rdi
    r8 = t62;

    // 0x1809cb072: imul r8, rdi
    r8 = t63;

    // 0x1809cb076: mov rcx, r8
    rcx = v3503;

    // 0x1809cb079: shr rcx, 0x3c
    rcx = t64;

    // 0x1809cb07d: mov r9, r8
    r9 = v3503;

    // 0x1809cb080: shr r9, 0x20
    r9 = t65;

    // 0x1809cb084: shr r9, cl
    r9 = t66;

    // 0x1809cb087: xor r9, r8
    r9 = t67;

    // 0x1809cb08a: imul r9, rdi
    r9 = t68;

    // 0x1809cb098: mov r10, r14
    r10 = v2816;

    // 0x1809cb09b: xor r10, r8
    r10 = t69;

    // 0x1809cb09e: imul r10, r8
    r10 = t70;

    // 0x1809cb0a2: mov rcx, r10
    rcx = v3554;

    // 0x1809cb0a5: shr rcx, 0x3c
    rcx = t71;

    // 0x1809cb0a9: mov rdi, r10
    rdi = v3554;

    // 0x1809cb0ac: shr rdi, 0x20
    rdi = t72;

    // 0x1809cb0b0: shr rdi, cl
    rdi = t73;

    // 0x1809cb0b3: xor rdi, r10
    rdi = t74;

    // 0x1809cb0b6: imul rdi, r8
    rdi = t75;

    // 0x1809cb0ba: xor rdi, r9
    rdi = t76;

    // 0x1809cb0c7: mov r10, r14
    r10 = v2816;

    // 0x1809cb0ca: xor r10, r8
    r10 = t77;

    // 0x1809cb0cd: imul r10, r8
    r10 = t78;

    // 0x1809cb0d1: mov rcx, r10
    rcx = v3612;

    // 0x1809cb0d4: shr rcx, 0x3c
    rcx = t79;

    // 0x1809cb0d8: mov rbx, r10
    rbx = v3612;

    // 0x1809cb0db: shr rbx, 0x20
    rbx = t80;

    // 0x1809cb0df: shr rbx, cl
    rbx = t81;

    // 0x1809cb0ec: xor rcx, rdi
    rcx = t82;

    // 0x1809cb0ef: xor rbx, r10
    rbx = t83;

    // 0x1809cb0f2: imul rbx, r8
    rbx = t84;

    // 0x1809cb0f6: xor rbx, r9
    rbx = t85;

    // 0x1809cb103: xor rdi, rbx
    rdi = t86;

    // 0x1809cb106: or rdi, rcx
    rdi = t87;

    // 0x1809cb113: mov r10, r14
    r10 = v2816;

    // 0x1809cb116: xor r10, r8
    r10 = t88;

    // 0x1809cb119: imul r10, r8
    r10 = t89;

    // 0x1809cb11d: mov rcx, r10
    rcx = v3695;

    // 0x1809cb120: shr rcx, 0x3c
    rcx = t90;

    // 0x1809cb124: mov rbx, r10
    rbx = v3695;

    // 0x1809cb127: shr rbx, 0x20
    rbx = t91;

    // 0x1809cb12b: shr rbx, cl
    rbx = t92;

    // 0x1809cb12e: xor rbx, r10
    rbx = t93;

    // 0x1809cb131: imul rbx, r8
    rbx = t94;

    // 0x1809cb135: xor rbx, r9
    rbx = t95;

    // 0x1809cb142: xor rcx, rbx
    rcx = t96;

    // 0x1809cb15b: sub r10, rsi
    r10 = t97;

    // 0x1809cb165: or rcx, rdi
    rcx = t98;

    // 0x1809cb168: sete r8b
    r8 = t99;

    // 0x1809cb16c: mov rax, r8
    rax = v3799;

    // 0x1809cb179: mov rbx, r14
    rbx = v2816;

    // 0x1809cb17c: mov r8, r14
    r8 = v2816;

    // 0x1809cb17f: xor r8, rdi
    r8 = t100;

    // 0x1809cb182: imul r8, rdi
    r8 = t101;

    // 0x1809cb186: mov rcx, r8
    rcx = v3816;

    // 0x1809cb189: shr rcx, 0x3c
    rcx = t102;

    // 0x1809cb18d: mov r14, r8
    r14 = v3816;

    // 0x1809cb190: shr r14, 0x20
    r14 = t103;

    // 0x1809cb194: shr r14, cl
    r14 = t104;

    // 0x1809cb1a0: xor r14, r8
    r14 = t105;

    // 0x1809cb1a3: imul r14, rdi
    r14 = t106;

    // 0x1809cb1a7: xor r14, r9
    r14 = t107;

    // 0x1809cb1ae: add r10, rsi
    r10 = v3469;

    // 0x1809cb1b1: mov rcx, r14
    rcx = v3874;

    // 0x1809cb1b4: sub rcx, r10
    rcx = t108;

    // 0x1809cb1c1: add rdx, rcx
    rdx = t109;

    // 0x1809cb1c8: add rdx, r10
    rdx = v3892;

    // 0x1809cb1cb: mov rax, rdx
    rax = v3924;

    // 0x1809cb1d8: mov rdx, rbx
    rdx = v3805;

    // 0x1809cb1db: xor rdx, rsi
    rdx = t110;

    // 0x1809cb1de: imul rdx, rsi
    rdx = t111;

    // 0x1809cb1e2: mov rcx, rdx
    rcx = v3945;

    // 0x1809cb1e5: shr rcx, 0x3c
    rcx = t112;

    // 0x1809cb1e9: mov r9, rdx
    r9 = v3945;

    // 0x1809cb1ec: shr r9, 0x20
    r9 = t113;

    // 0x1809cb1f0: shr r9, cl
    r9 = t114;

    // 0x1809cb1f3: xor r9, rdx
    r9 = t115;

    // 0x1809cb200: mov r10, rbx
    r10 = v3805;

    // 0x1809cb203: xor r10, r8
    r10 = t116;

    // 0x1809cb206: imul r10, r8
    r10 = t117;

    // 0x1809cb20a: mov rcx, r10
    rcx = v3992;

    // 0x1809cb20d: shr rcx, 0x3c
    rcx = t118;

    // 0x1809cb211: mov rdx, r10
    rdx = v3992;

    // 0x1809cb214: shr rdx, 0x20
    rdx = t119;

    // 0x1809cb218: shr rdx, cl
    rdx = t120;

    // 0x1809cb21b: imul r9, rsi
    r9 = t121;

    // 0x1809cb21f: xor rdx, r10
    rdx = t122;

    // 0x1809cb222: imul rdx, r8
    rdx = t123;

    // 0x1809cb226: xor r9, rdx
    r9 = t124;

    // 0x1809cb233: mov r8, rbx
    r8 = v3805;

    // 0x1809cb236: xor r8, rsi
    r8 = t125;

    // 0x1809cb239: imul r8, rsi
    r8 = t126;

    // 0x1809cb23d: mov rcx, r8
    rcx = v4054;

    // 0x1809cb240: shr rcx, 0x3c
    rcx = t127;

    // 0x1809cb244: mov r10, r8
    r10 = v4054;

    // 0x1809cb247: shr r10, 0x20
    r10 = t128;

    // 0x1809cb24b: shr r10, cl
    r10 = t129;

    // 0x1809cb258: xor rcx, r9
    rcx = t130;

    // 0x1809cb25b: xor r10, r8
    r10 = t131;

    // 0x1809cb25e: imul r10, rsi
    r10 = t132;

    // 0x1809cb262: xor r10, rdx
    r10 = t133;

    // 0x1809cb26f: xor rsi, r10
    rsi = t134;

    // 0x1809cb272: or rsi, rcx
    rsi = t135;

    // 0x1809cb27f: mov r9, rbx
    r9 = v3805;

    // 0x1809cb289: xor r9, r8
    r9 = t136;

    // 0x1809cb28c: imul r9, r8
    r9 = t137;

    // 0x1809cb290: mov rcx, r9
    rcx = v4148;

    // 0x1809cb293: shr rcx, 0x3c
    rcx = t138;

    // 0x1809cb297: mov r10, r9
    r10 = v4148;

    // 0x1809cb29a: shr r10, 0x20
    r10 = t139;

    // 0x1809cb29e: shr r10, cl
    r10 = t140;

    // 0x1809cb2a1: xor r10, r9
    r10 = t141;

    // 0x1809cb2a4: imul r10, r8
    r10 = t142;

    // 0x1809cb2a8: xor r10, rdx
    r10 = t143;

    // 0x1809cb2b5: xor rcx, r10
    rcx = t144;

    // 0x1809cb2cc: mov rdi, rax
    rdi = v3932;

    // 0x1809cb2cf: sub r13, rax
    r13 = t145;

    // 0x1809cb2e1: or rcx, rsi
    rcx = t146;

    // 0x1809cb2e9: sete cl
    rcx = t147;

    // 0x1809cb2ef: mov r9, rcx
    r9 = v4264;

    // 0x1809cb303: mov rsi, rbx
    rsi = v3805;

    // 0x1809cb306: xor rsi, rax
    rsi = t148;

    // 0x1809cb309: imul rsi, rax
    rsi = t149;

    // 0x1809cb30d: mov rcx, rsi
    rcx = v4295;

    // 0x1809cb310: shr rcx, 0x3c
    rcx = t150;

    // 0x1809cb314: mov r8, rsi
    r8 = v4295;

    // 0x1809cb317: shr r8, 0x20
    r8 = t151;

    // 0x1809cb31b: shr r8, cl
    r8 = t152;

    // 0x1809cb31e: xor r8, rsi
    r8 = t153;

    // 0x1809cb321: imul r8, rax
    r8 = t154;

    // 0x1809cb325: xor r8, rdx
    r8 = t155;

    // 0x1809cb32f: mov rax, r8
    rax = v4335;

    // 0x1809cb332: sub rax, rdi
    rax = t156;

    // 0x1809cb335: mov r14, rdi
    r14 = v4226;

    // 0x1809cb33c: sub rax, r13
    rax = v4355;

    // 0x1809cb349: add r11, rax
    r11 = t157;

    // 0x1809cb34c: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1809cb350: mov rbx, qword ptr [rax + 0xf0]
    rbx = v2247;

    // 0x1809cb361: mov rsi, rbx
    rsi = v4396;

    // 0x1809cb364: xor rsi, rax
    rsi = t158;

    // 0x1809cb367: imul rsi, rax
    rsi = t159;

    // 0x1809cb36b: mov rcx, rsi
    rcx = v4409;

    // 0x1809cb36e: shr rcx, 0x3c
    rcx = t160;

    // 0x1809cb372: mov rdx, rsi
    rdx = v4409;

    // 0x1809cb375: shr rdx, 0x20
    rdx = t161;

    // 0x1809cb379: shr rdx, cl
    rdx = t162;

    // 0x1809cb386: mov r10, rbx
    r10 = v4396;

    // 0x1809cb389: xor r10, r8
    r10 = t163;

    // 0x1809cb38c: imul r10, r8
    r10 = t164;

    // 0x1809cb390: mov rcx, r10
    rcx = v4449;

    // 0x1809cb393: shr rcx, 0x3c
    rcx = t165;

    // 0x1809cb397: mov r12, r10
    r12 = v4449;

    // 0x1809cb39a: shr r12, 0x20
    r12 = t166;

    // 0x1809cb39e: shr r12, cl
    r12 = t167;

    // 0x1809cb3a1: xor rdx, rsi
    rdx = t168;

    // 0x1809cb3a4: imul rdx, rax
    rdx = t169;

    // 0x1809cb3a8: xor r12, r10
    r12 = t170;

    // 0x1809cb3ab: imul r12, r8
    r12 = t171;

    // 0x1809cb3af: xor rdx, r12
    rdx = t172;

    // 0x1809cb3bc: xor rax, rdx
    rax = t173;

    // 0x1809cb3c9: mov rsi, rbx
    rsi = v4396;

    // 0x1809cb3cc: xor rsi, rdx
    rsi = t174;

    // 0x1809cb3cf: imul rsi, rdx
    rsi = t175;

    // 0x1809cb3d3: mov rcx, rsi
    rcx = v4527;

    // 0x1809cb3d6: shr rcx, 0x3c
    rcx = t176;

    // 0x1809cb3da: mov r8, rsi
    r8 = v4527;

    // 0x1809cb3dd: shr r8, 0x20
    r8 = t177;

    // 0x1809cb3e1: shr r8, cl
    r8 = t178;

    // 0x1809cb3e4: xor r8, rsi
    r8 = t179;

    // 0x1809cb3e7: imul r8, rdx
    r8 = t180;

    // 0x1809cb3eb: xor r8, r12
    r8 = t181;

    // 0x1809cb3f8: xor rcx, r8
    rcx = t182;

    // 0x1809cb402: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2995;

    // 0x1809cb40d: add r15, r14
    r15 = v4363;

    // 0x1809cb41a: mov rdx, r10
    rdx = v4608;

    // 0x1809cb41d: sub rdx, r15
    rdx = t183;

    // 0x1809cb42f: or rcx, rax
    rcx = t184;

    // 0x1809cb432: sete al
    rax = t185;

    // 0x1809cb43f: mov r9, rbx
    r9 = v4396;

    // 0x1809cb442: xor r9, rsi
    r9 = t186;

    // 0x1809cb445: imul r9, rsi
    r9 = t187;

    // 0x1809cb449: mov rcx, r9
    rcx = v4657;

    // 0x1809cb44c: shr rcx, 0x3c
    rcx = t188;

    // 0x1809cb450: mov r8, r9
    r8 = v4657;

    // 0x1809cb453: shr r8, 0x20
    r8 = t189;

    // 0x1809cb457: shr r8, cl
    r8 = t190;

    // 0x1809cb45a: and al, dil
    rax = t191;

    // 0x1809cb45d: xor r8, r9
    r8 = t192;

    // 0x1809cb460: imul r8, rsi
    r8 = t193;

    // 0x1809cb464: xor r8, r12
    r8 = t194;

    // 0x1809cb47b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2931;

    // 0x1809cb47f: lea rcx, [rsi + rcx]
    rcx = v4721;

    // 0x1809cb483: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1809cb487: mov r8, qword ptr [r9]
    r8 = v2710;

    // 0x1809cb48a: mov rsi, qword ptr [r9 + 0x38]
    rsi = v2050;

    // 0x1809cb492: mov rsi, qword ptr [r9 + 0x50]
    rsi = v2234;

    // 0x1809cb49a: mov rsi, qword ptr [r9 + 0x78]
    rsi = v2048;

    // 0x1809cb4a5: mov rsi, qword ptr [r9 + 0x80]
    rsi = v2049;

    // 0x1809cb4b3: mov rsi, qword ptr [r9 + 0xc8]
    rsi = v2051;

    // 0x1809cb4c1: mov rsi, qword ptr [r9 + 0x138]
    rsi = v2053;

    // 0x1809cb4cf: mov r14, qword ptr [r9 + 0x198]
    r14 = v2729;

    // 0x1809cb4d6: mov rsi, qword ptr [rbp - 8]
    rsi = v3319;

    // 0x1809cb4e7: sete dil
    rdi = t195;

    // 0x1809cb501: mov r9, rbx
    r9 = v4396;

    // 0x1809cb504: xor r9, rsi
    r9 = t196;

    // 0x1809cb507: imul r9, rsi
    r9 = t197;

    // 0x1809cb50b: mov rcx, r9
    rcx = v4861;

    // 0x1809cb50e: shr rcx, 0x3c
    rcx = t198;

    // 0x1809cb512: mov rax, r9
    rax = v4861;

    // 0x1809cb515: shr rax, 0x20
    rax = t199;

    // 0x1809cb519: shr rax, cl
    rax = t200;

    // 0x1809cb51c: xor rax, r9
    rax = t201;

    // 0x1809cb51f: imul rax, rsi
    rax = t202;

    // 0x1809cb523: xor rax, r12
    rax = t203;

    // 0x1809cb52d: sub rax, qword ptr [rbp - 0x38]
    rax = t204;

    // 0x1809cb531: sub rax, r13
    rax = v4919;

    // 0x1809cb534: sub rax, r11
    rax = v4927;

    // 0x1809cb537: sub rax, rdx
    rax = v4935;

    // 0x1809cb544: add rcx, rax
    rcx = t205;

    // 0x1809cb547: add r15, r8
    r15 = t206;

    // 0x1809cb551: add r15, rdx
    r15 = v4961;

    // 0x1809cb55e: add rax, r15
    rax = t207;

    // 0x1809cb565: add rax, rcx
    rax = v4990;

    // 0x1809cb576: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2818;

    // 0x1809cb58b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4731;

    // 0x1809cb58f: imul rdx, rdi
    rdx = t208;

    // 0x1809cb5a0: add rdx, rcx
    rdx = v5047;

    // 0x1809cb5aa: add rcx, rdi
    rcx = v5045;

    // 0x1809cb5bb: mov rdx, rsi
    rdx = v5023;

    // 0x1809cb5dd: add rcx, rbx
    rcx = v4396;

    // 0x1809cb5e7: mov ecx, ebx
    rcx = t209;

    // 0x1809cb5f0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3334;

    // 0x1809cb5f4: lea rcx, [r8 + rdi]
    rcx = t210;

    // 0x1809cb5f8: sub rbx, rcx
    rbx = t211;

    // 0x1809cb5fb: add rax, rbx
    rax = t212;

    // 0x1809cb5fe: mov r9, qword ptr [rbp - 0x120]
    r9 = v3753;

    // 0x1809cb609: sub r14, rcx
    r14 = t213;

    // 0x1809cb60c: lea rsi, [rcx + rax]
    rsi = v5161;

    // 0x1809cb617: mov rcx, rdi
    rcx = v5159;

    // 0x1809cb61a: add rcx, rax
    rcx = v5206;

    // 0x1809cb61d: sub r14, rax
    r14 = v5185;

    // 0x1809cb62a: sub r11, rsi
    r11 = t214;

    // 0x1809cb62d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3845;

    // 0x1809cb638: add rcx, r11
    rcx = v5208;

    // 0x1809cb645: sub rax, rcx
    rax = t215;

    // 0x1809cb648: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4236;

    // 0x1809cb65a: sub r14, r11
    r14 = v5216;

    // 0x1809cb65d: sub r14, rax
    r14 = v5275;

    // 0x1809cb66a: add r15, r14
    r15 = t216;

    // 0x1809cb66d: mov rsi, r15
    rsi = v5293;

    // 0x1809cb670: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4264;

    // 0x1809cb67f: add rcx, rax
    rcx = v5240;

    // 0x1809cb682: add rcx, rsi
    rcx = v5320;

    // 0x1809cb68f: sub rsi, rcx
    rsi = t217;

    // 0x1809cb69c: mov rax, rdx
    rax = v5101;

    // 0x1809cb6b3: mov rax, qword ptr [rbp - 0x50]
    rax = v2837;

    // 0x1809cb6b7: or rax, r14
    rax = v5379;

    // 0x1809cb6ba: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4620;

    // 0x1809cb6c1: or rax, rdx
    rax = v5381;

    // 0x1809cb6da: mov rax, qword ptr [rbp - 0x68]
    rax = v3451;

    // 0x1809cb6de: mov rsi, rax
    rsi = v5425;

    // 0x1809cb6e1: imul rsi, rcx
    rsi = t218;

    // 0x1809cb6ec: imul r10, rax
    r10 = t219;

    // 0x1809cb6fa: add rbx, r10
    rbx = t220;

    // 0x1809cb6fd: mov rax, r9
    rax = v5179;

    // 0x1809cb708: sub r10, rbx
    r10 = v5441;

    // 0x1809cb715: add rbx, r10
    rbx = t221;

    // 0x1809cb718: mov r9, rdi
    r9 = v5234;

    // 0x1809cb726: sub r10, rbx
    r10 = v5472;

    // 0x1809cb733: add rbx, r10
    rbx = t222;

    // 0x1809cb736: mov rdi, r8
    rdi = v5258;

    // 0x1809cb741: sub r10, rbx
    r10 = v5507;

    // 0x1809cb74e: add rbx, r10
    rbx = t223;

    // 0x1809cb751: mov r8, r12
    r8 = v5303;

    // 0x1809cb75c: sub r10, rbx
    r10 = v5542;

    // 0x1809cb75f: add rcx, r10
    rcx = t224;

    // 0x1809cb766: mov rbx, rcx
    rbx = v5593;

    // 0x1809cb76d: or rdx, rax
    rdx = v5455;

    // 0x1809cb770: or rdx, rdi
    rdx = v5525;

    // 0x1809cb773: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2965;

    // 0x1809cb777: or rcx, r14
    rcx = v5624;

    // 0x1809cb77a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3874;

    // 0x1809cb77e: mov rax, qword ptr [rbp - 0x60]
    rax = v4744;

    // 0x1809cb782: sub rdi, rax
    rdi = t225;

    // 0x1809cb78f: add r14, rdi
    r14 = t226;

    // 0x1809cb796: mov r12, r9
    r12 = v5490;

    // 0x1809cb799: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4335;

    // 0x1809cb7a0: sub rdi, rax
    rdi = t227;

    // 0x1809cb7a3: sub rdi, r14
    rdi = v5663;

    // 0x1809cb7b0: add r9, rdi
    r9 = t228;

    // 0x1809cb7b7: mov rax, qword ptr [rbp - 0xe8]
    rax = v4901;

    // 0x1809cb7be: sub rax, r14
    rax = v5693;

    // 0x1809cb7c1: sub rax, r9
    rax = v5695;

    // 0x1809cb7ce: add r13, rax
    r13 = t229;

    // 0x1809cb7d1: sub r10, rbx
    r10 = v5577;

    // 0x1809cb7de: add rbx, r10
    rbx = t230;

    // 0x1809cb7e1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4832;

    // 0x1809cb7e8: or rcx, r10
    rcx = v5626;

    // 0x1809cb7ef: sub r15, qword ptr [rbp - 0x10]
    r15 = v5293;

    // 0x1809cb7f3: sub r15, qword ptr [rbp - 8]
    r15 = v5759;

    // 0x1809cb807: or r10, r8
    r10 = v5560;

    // 0x1809cb80a: or rdx, r12
    rdx = v5659;

    // 0x1809cb80d: mov rax, qword ptr [rbp - 0xd8]
    rax = v5061;

    // 0x1809cb814: mov r12, qword ptr [rbp - 0x68]
    r12 = v3451;

    // 0x1809cb818: imul rax, r12
    rax = t231;

    // 0x1809cb81c: mov r8, qword ptr [rbp - 0x30]
    r8 = v5080;

    // 0x1809cb820: sub r8, rax
    r8 = t232;

    // 0x1809cb823: add rax, qword ptr [rbp - 0x38]
    rax = t233;

    // 0x1809cb827: mov rcx, rax
    rcx = v5830;

    // 0x1809cb834: add rax, rcx
    rax = t234;

    // 0x1809cb837: or rdx, r10
    rdx = v5798;

    // 0x1809cb83e: add rax, r8
    rax = v5842;

    // 0x1809cb841: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x1809cb845: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5002;

    // 0x1809cb85a: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4770;

    // 0x1809cb861: imul rcx, r15
    rcx = t235;

    // 0x1809cb86f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5350;

    // 0x1809cb879: add rcx, rax
    rcx = t236;

    // 0x1809cb87c: add rax, r15
    rax = t237;

    // 0x1809cb87f: imul rcx, r12
    rcx = t238;

    // 0x1809cb883: sub rax, rcx
    rax = t239;

    // 0x1809cb88a: or rdx, r12
    rdx = v5814;

    // 0x1809cb88d: mov r12, qword ptr [rbp - 0x128]
    r12 = v3805;

    // 0x1809cb894: mov r15, qword ptr [rbp - 0x100]
    r15 = v4757;

    // 0x1809cb89b: sub r15, r12
    r15 = t240;

    // 0x1809cb89e: imul r15, rdx
    r15 = t241;

    // 0x1809cb8a2: add r15, r12
    r15 = t242;

    // 0x1809cb8a9: add rcx, rdi
    rcx = t243;

    // 0x1809cb8b6: add r12, rcx
    r12 = t244;

    // 0x1809cb8b9: add r12, rax
    r12 = v5999;

    // 0x1809cb8c3: mov rax, qword ptr [rbp - 0x108]
    rax = v4783;

    // 0x1809cb8ca: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5146;

    // 0x1809cb8d1: sub rax, rcx
    rax = t245;

    // 0x1809cb8d4: imul rax, rdx
    rax = t246;

    // 0x1809cb8d8: add rax, rcx
    rax = t247;

    // 0x1809cb8e2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5390;

    // 0x1809cb8e6: or rcx, r10
    rcx = v6061;

    // 0x1809cb8e9: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v5126;

    // 0x1809cb8fb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4813;

    // 0x1809cb903: add rcx, rax
    rcx = v6070;

    // 0x1809cb929: add rcx, qword ptr [rbp - 0x110]
    rcx = v4796;

    // 0x1809cb930: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5741;

    // 0x1809cb934: imul rdx, rcx
    rdx = v6113;

    // 0x1809cb938: add rdx, rax
    rdx = v6123;

    // 0x1809cb942: add r11, qword ptr [rbp - 0xa0]
    r11 = v5193;

    // 0x1809cb949: add r11, qword ptr [rbp - 0x98]
    r11 = v6146;

    // 0x1809cb950: add r11, qword ptr [rbp - 0x10]
    r11 = v6154;

    // 0x1809cb954: add r11, qword ptr [rbp - 8]
    r11 = v6162;

    // 0x1809cb962: add rax, r11
    rax = t248;

    // 0x1809cb965: add rax, qword ptr [rbp - 0x40]
    rax = v6180;

    // 0x1809cb970: mov rax, qword ptr [rbp - 0xc0]
    rax = v4729;

    // 0x1809cb977: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4744;

    // 0x1809cb97e: add rax, r14
    rax = v6211;

    // 0x1809cb981: add rax, r9
    rax = v6219;

    // 0x1809cb984: mov rcx, rax
    rcx = v6227;

    // 0x1809cb994: add rax, r13
    rax = v6239;

    // 0x1809cb99e: add rsi, rdx
    rsi = t249;

    // 0x1809cb9a1: add rsi, qword ptr [rbp - 0x28]
    rsi = v6266;

    // 0x1809cb9a5: add rsi, qword ptr [rbp - 0x88]
    rsi = v6274;

    // 0x1809cb9ac: add rsi, qword ptr [rbp - 0x80]
    rsi = v6282;

    // 0x1809cb9b0: add rsi, qword ptr [rbp - 0x78]
    rsi = v6290;

    // 0x1809cb9b4: add rsi, qword ptr [rbp - 0x70]
    rsi = v6298;

    // 0x1809cb9b8: add rsi, rbx
    rsi = v6306;

    // 0x1809cb9c5: add rax, rsi
    rax = t250;

    // 0x1809cb9c8: add rax, qword ptr [rbp - 0x20]
    rax = t251;

    // 0x1809cb9cc: mov r12, r8
    r12 = v5869;

    // 0x1809cb9d6: pop rbp
    rbp = v2057;

    // 0x1803ad584: mov rsp, r12
    rsp = v6340;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5861;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5970;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6007;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6042;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6082;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6127;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180097f90: mov ebp, r8d
    rbp = t252;

    // 0x180097f93: mov rbx, rcx
    rbx = v6382;

    // 0x180097fa0: mov r8, rdx
    r8 = v6384;

    // 0x180097fa3: imul r8, r10
    r8 = t253;

    // 0x180097fa7: mov rsi, r8
    rsi = v6559;

    // 0x180097faa: shr rsi, 0x20
    rsi = t254;

    // 0x180097fae: mov rcx, r8
    rcx = v6559;

    // 0x180097fb1: shr rcx, 0x3c
    rcx = t255;

    // 0x180097fb5: shr rsi, cl
    rsi = t256;

    // 0x180097fc2: xor rsi, r8
    rsi = t257;

    // 0x180097fc5: imul rsi, r10
    rsi = t258;

    // 0x180097fc9: xor rsi, rdx
    rsi = t259;

    // 0x180097fda: imul rcx, rsi
    rcx = t260;

    // 0x180097fe8: xor r14, rcx
    r14 = t261;

    // 0x180097ff5: imul r8, rsi
    r8 = t262;

    // 0x180098003: xor rcx, r8
    rcx = t263;

    // 0x180098010: imul r8, rsi
    r8 = t264;

    // 0x18009801e: xor rdi, r8
    rdi = t265;

    // 0x18009802b: imul r12, rsi
    r12 = t266;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t267;

    // 0x180098038: xor r14, r8
    r14 = t268;

    // 0x18009803b: imul r14, rcx
    r14 = t269;

    // 0x18009803f: add r10, rdi
    r10 = v6653;

    // 0x180098042: mov r8, r12
    r8 = v6662;

    // 0x180098045: xor r8, r10
    r8 = t270;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t271;

    // 0x180098038: xor r14, r8
    r14 = t272;

    // 0x18009803b: imul r14, rcx
    r14 = t273;

    // 0x18009803f: add r10, rdi
    r10 = t274;

    // 0x180098042: mov r8, r12
    r8 = v6662;

    // 0x180098045: xor r8, r10
    r8 = t275;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t276;

    // 0x180098038: xor r14, r8
    r14 = t277;

    // 0x18009803b: imul r14, rcx
    r14 = t278;

    // 0x18009803f: add r10, rdi
    r10 = t279;

    // 0x180098042: mov r8, r12
    r8 = v6662;

    // 0x180098045: xor r8, r10
    r8 = t280;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t281;

    // 0x180098038: xor r14, r8
    r14 = t282;

    // 0x18009803b: imul r14, rcx
    r14 = t283;

    // 0x18009803f: add r10, rdi
    r10 = t284;

    // 0x180098042: mov r8, r12
    r8 = v6662;

    // 0x180098045: xor r8, r10
    r8 = t285;

    // 0x180098054: xor r12, rax
    r12 = t286;

    // 0x180098057: mov ecx, r12d
    rcx = t287;

    // 0x18009805d: mov r13, qword ptr [rbx + 8]
    r13 = 0x0;

    // 0x1800980a8: imul rax, rsi
    rax = t288;

    // 0x1800980bb: xor rcx, rdx
    rcx = t289;

    // 0x1800980be: xor rcx, rax
    rcx = t290;

    // 0x1800980cb: imul rax, rsi
    rax = t291;

    // 0x1800980d9: xor rdx, rax
    rdx = t292;

    // 0x1800980e6: imul rax, rsi
    rax = t293;

    // 0x1800980f1: sub r8, rax
    r8 = t294;

    // 0x180185a9d: mov rsi, rdx
    rsi = v6933;

    // 0x180185aa0: mov rbx, rcx
    rbx = v6918;

    // 0x180185aad: mov rdx, rcx
    rdx = v6918;

    // 0x180185ab0: imul rdx, rax
    rdx = t295;

    // 0x180185ab4: mov r15, rdx
    r15 = v7056;

    // 0x180185ab7: shr r15, 0x20
    r15 = t296;

    // 0x180185abb: mov rcx, rdx
    rcx = v7056;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t297;

    // 0x180185ac2: shr r15, cl
    r15 = t298;

    // 0x180185ac5: xor r15, rdx
    r15 = t299;

    // 0x180185ac8: imul r15, rax
    r15 = t300;

    // 0x180185acc: xor r15, rbx
    r15 = t301;

    // 0x180185ad9: imul rax, r15
    rax = t302;

    // 0x180185ae4: neg rax
    rax = t303;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t304;

    // 0x180185b00: neg rax
    rax = t305;

    // 0x180185b11: imul rax, r15
    rax = t306;

    // 0x180185b1c: neg rax
    rax = t307;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t308;

    // 0x180185b38: neg rax
    rax = t309;

    // 0x180185b49: imul rax, r15
    rax = t310;

    // 0x180185b57: xor r8, rbx
    r8 = t311;

    // 0x180185b5a: xor r8, rax
    r8 = t312;

    // 0x180185b67: imul rax, r15
    rax = t313;

    // 0x180185b72: sub r9, rax
    r9 = t314;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feee0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7173;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7137;

    // 0x18000fb89: mov rdx, r8
    rdx = v7190;

    // 0x18000fb8c: imul rdx, rax
    rdx = t315;

    // 0x18000fb90: mov r10, rdx
    r10 = v7269;

    // 0x18000fb93: shr r10, 0x20
    r10 = t316;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7269;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t317;

    // 0x18000fb9e: shr r10, cl
    r10 = t318;

    // 0x18000fba1: xor r10, rdx
    r10 = t319;

    // 0x18000fba4: imul r10, rax
    r10 = t320;

    // 0x18000fba8: xor r10, r8
    r10 = t321;

    // 0x18000fbb5: imul rax, r10
    rax = t322;

    // 0x18000fbc3: xor rcx, rax
    rcx = t323;

    // 0x18000fbd0: imul rax, r10
    rax = t324;

    // 0x18000fbde: xor r8, rax
    r8 = t325;

    // 0x18000fbeb: imul rax, r10
    rax = t326;

    // 0x18000fbf9: xor rsi, rax
    rsi = t327;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7324;

    // 0x18000fc04: mov rax, r10
    rax = v7361;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t349;
    *(uint8_t*)0x7fff001feebe = t350;
    *(uint8_t*)0x7fff001feebd = t351;
    *(uint8_t*)0x7fff001feebc = t352;
    *(uint8_t*)0x7fff001feebb = t353;
    *(uint8_t*)0x7fff001feeba = t354;
    *(uint8_t*)0x7fff001feeb9 = t355;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t356;
    *(uint8_t*)0x7fff001feec6 = t357;
    *(uint8_t*)0x7fff001feec5 = t358;
    *(uint8_t*)0x7fff001feec4 = t359;
    *(uint8_t*)0x7fff001feec3 = t360;
    *(uint8_t*)0x7fff001feec2 = t361;
    *(uint8_t*)0x7fff001feec1 = t362;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t363;
    *(uint8_t*)0x7fff001feee6 = t364;
    *(uint8_t*)0x7fff001feee5 = t365;
    *(uint8_t*)0x7fff001feee4 = t366;
    *(uint8_t*)0x7fff001feee3 = t367;
    *(uint8_t*)0x7fff001feee2 = t368;
    *(uint8_t*)0x7fff001feee1 = t369;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fd752: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181134282: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181134290: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1811342a5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1809cae34: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809cae3f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1809cae5c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8ce91fd06cb3444f;

    // 0x1809cae62: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2837;

    // 0x1809cae73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ce91fd06cb34450;

    // 0x1809cae92: cmp rdx, 0x58
    *(bytes<0>*)<sym> = t412;

    // 0x1809cae96: adc ecx, 0
    *(bytes<0>*)<sym> = t413;

    // 0x1809caeb1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2931;

    // 0x1809caec1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e2eea4820ee40e9;

    // 0x1809caec7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2965;

    // 0x1809caed7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e2eea4820ee40ea;

    // 0x1809caedd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2995;

    // 0x1809caefb: cmp r11, rdx
    *(bytes<0>*)<sym> = t414;

    // 0x1809caefe: adc esi, 0
    *(bytes<0>*)<sym> = t415;

    // 0x1809cafe2: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3319;

    // 0x1809cafe9: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v3334;

    // 0x1809cb03b: cmp r9, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x1809cb046: and ecx, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x1809cb048: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t425;
    *(uint8_t*)0x7fff001fedce = t426;
    *(uint8_t*)0x7fff001fedcd = t427;
    *(uint8_t*)0x7fff001fedcc = t428;
    *(uint8_t*)0x7fff001fedcb = t429;
    *(uint8_t*)0x7fff001fedca = t430;
    *(uint8_t*)0x7fff001fedc9 = t431;
    *(uint64_t*)0x7fff001fedc8 = v3451;

    // 0x1809cb05c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xce9c3fc9047ddce0;

    // 0x1809cb14a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3753;

    // 0x1809cb199: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3845;

    // 0x1809cb1aa: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v3874;

    // 0x1809cb282: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t439;
    *(uint8_t*)0x7fff001fed0e = t440;
    *(uint8_t*)0x7fff001fed0d = t441;
    *(uint8_t*)0x7fff001fed0c = t442;
    *(uint8_t*)0x7fff001fed0b = t443;
    *(uint8_t*)0x7fff001fed0a = t444;
    *(uint8_t*)0x7fff001fed09 = t445;
    *(uint64_t*)0x7fff001fed08 = v3805;

    // 0x1809cb2bb: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1809cb2d6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4236;

    // 0x1809cb2f2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4264;

    // 0x1809cb328: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t446;
    *(uint8_t*)0x7fff001fed86 = t447;
    *(uint8_t*)0x7fff001fed85 = t448;
    *(uint8_t*)0x7fff001fed84 = t449;
    *(uint8_t*)0x7fff001fed83 = t450;
    *(uint8_t*)0x7fff001fed82 = t451;
    *(uint8_t*)0x7fff001fed81 = t452;
    *(uint64_t*)0x7fff001fed80 = v4335;

    // 0x1809cb338: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t453;
    *(uint8_t*)0x7fff001fedfe = t454;
    *(uint8_t*)0x7fff001fedfd = t455;
    *(uint8_t*)0x7fff001fedfc = t456;
    *(uint8_t*)0x7fff001fedfb = t457;
    *(uint8_t*)0x7fff001fedfa = t458;
    *(uint8_t*)0x7fff001fedf9 = t459;
    *(uint64_t*)0x7fff001fedf8 = v4226;

    // 0x1809cb424: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4620;

    // 0x1809cb471: cmp r8, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x1809cb48e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v4731;

    // 0x1809cb496: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v4744;

    // 0x1809cb49e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t468;
    *(uint8_t*)0x7fff001fed36 = t469;
    *(uint8_t*)0x7fff001fed35 = t470;
    *(uint8_t*)0x7fff001fed34 = t471;
    *(uint8_t*)0x7fff001fed33 = t472;
    *(uint8_t*)0x7fff001fed32 = t473;
    *(uint8_t*)0x7fff001fed31 = t474;
    *(uint64_t*)0x7fff001fed30 = v4757;

    // 0x1809cb4ac: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v4770;

    // 0x1809cb4ba: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t482;
    *(uint8_t*)0x7fff001fed2e = t483;
    *(uint8_t*)0x7fff001fed2d = t484;
    *(uint8_t*)0x7fff001fed2c = t485;
    *(uint8_t*)0x7fff001fed2b = t486;
    *(uint8_t*)0x7fff001fed2a = t487;
    *(uint8_t*)0x7fff001fed29 = t488;
    *(uint64_t*)0x7fff001fed28 = v4783;

    // 0x1809cb4c8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v4796;

    // 0x1809cb4de: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4813;

    // 0x1809cb4f0: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4832;

    // 0x1809cb526: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v4901;

    // 0x1809cb54a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5b;
    *(uint8_t*)0x7fff001fed76 = 0x2;
    *(uint8_t*)0x7fff001fed75 = 0x12;
    *(uint8_t*)0x7fff001fed74 = 0x27;
    *(uint8_t*)0x7fff001fed73 = 0x70;
    *(uint8_t*)0x7fff001fed72 = 0xb;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v4729;

    // 0x1809cb568: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t503;
    *(uint8_t*)0x7fff001fee16 = t504;
    *(uint8_t*)0x7fff001fee15 = t505;
    *(uint8_t*)0x7fff001fee14 = t506;
    *(uint8_t*)0x7fff001fee13 = t507;
    *(uint8_t*)0x7fff001fee12 = t508;
    *(uint8_t*)0x7fff001fee11 = t509;
    *(uint64_t*)0x7fff001fee10 = v5002;

    // 0x1809cb57d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xd8;
    *(uint8_t*)0x7fff001fedfe = 0xcf;
    *(uint8_t*)0x7fff001fedfd = 0xc4;
    *(uint8_t*)0x7fff001fedfc = 0xb4;
    *(uint8_t*)0x7fff001fedfb = 0x3b;
    *(uint8_t*)0x7fff001fedfa = 0x42;
    *(uint8_t*)0x7fff001fedf9 = 0x77;
    *(uint64_t*)0x7fff001fedf8 = v5025;

    // 0x1809cb5a3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v5061;

    // 0x1809cb5ad: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t517;
    *(uint8_t*)0x7fff001fee06 = t518;
    *(uint8_t*)0x7fff001fee05 = t519;
    *(uint8_t*)0x7fff001fee04 = t520;
    *(uint8_t*)0x7fff001fee03 = t521;
    *(uint8_t*)0x7fff001fee02 = t522;
    *(uint8_t*)0x7fff001fee01 = t523;
    *(uint64_t*)0x7fff001fee00 = v5080;

    // 0x1809cb5e0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v5126;

    // 0x1809cb5e7: mov ecx, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x1809cb5e9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t532;
    *(uint8_t*)0x7fff001fed8e = t533;
    *(uint8_t*)0x7fff001fed8d = t534;
    *(uint8_t*)0x7fff001fed8c = t535;
    *(uint8_t*)0x7fff001fed8b = t536;
    *(uint8_t*)0x7fff001fed8a = t537;
    *(uint8_t*)0x7fff001fed89 = t538;
    *(uint64_t*)0x7fff001fed88 = v5146;

    // 0x1809cb610: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t539;
    *(uint8_t*)0x7fff001fed96 = t540;
    *(uint8_t*)0x7fff001fed95 = t541;
    *(uint8_t*)0x7fff001fed94 = t542;
    *(uint8_t*)0x7fff001fed93 = t543;
    *(uint8_t*)0x7fff001fed92 = t544;
    *(uint8_t*)0x7fff001fed91 = t545;
    *(uint64_t*)0x7fff001fed90 = v5193;

    // 0x1809cb653: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5260;

    // 0x1809cb67b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5305;

    // 0x1809cb6a2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0xab;
    *(uint8_t*)0x7fff001feda4 = 0xc6;
    *(uint8_t*)0x7fff001feda3 = 0xe;
    *(uint8_t*)0x7fff001feda2 = 0x30;
    *(uint8_t*)0x7fff001feda1 = 0x69;
    *(uint64_t*)0x7fff001feda0 = v5350;

    // 0x1809cb6c4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5390;

    // 0x1809cb6cc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5408;

    // 0x1809cb704: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5457;

    // 0x1809cb71f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5492;

    // 0x1809cb73d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5527;

    // 0x1809cb758: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5562;

    // 0x1809cb769: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5593;

    // 0x1809cb7eb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5741;

    // 0x1809cb7fb: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5775;

    // 0x1809cb849: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v5871;

    // 0x1809cb84c: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t553;
    *(uint8_t*)0x7fff001fee7e = t554;
    *(uint8_t*)0x7fff001fee7d = t555;
    *(uint8_t*)0x7fff001fee7c = t556;
    *(uint8_t*)0x7fff001fee7b = t557;
    *(uint8_t*)0x7fff001fee7a = t558;
    *(uint8_t*)0x7fff001fee79 = t559;
    *(uint64_t*)0x7fff001fee78 = v5861;

    // 0x1809cb8a5: mov qword ptr [r8 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t560;
    *(uint8_t*)0x7fff001feebe = t561;
    *(uint8_t*)0x7fff001feebd = t562;
    *(uint8_t*)0x7fff001feebc = t563;
    *(uint8_t*)0x7fff001feebb = t564;
    *(uint8_t*)0x7fff001feeba = t565;
    *(uint8_t*)0x7fff001feeb9 = t566;
    *(uint64_t*)0x7fff001feeb8 = v5970;

    // 0x1809cb8bc: mov qword ptr [r8 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t567;
    *(uint8_t*)0x7fff001feec6 = t568;
    *(uint8_t*)0x7fff001feec5 = t569;
    *(uint8_t*)0x7fff001feec4 = t570;
    *(uint8_t*)0x7fff001feec3 = t571;
    *(uint8_t*)0x7fff001feec2 = t572;
    *(uint8_t*)0x7fff001feec1 = t573;
    *(uint64_t*)0x7fff001feec0 = v6007;

    // 0x1809cb8db: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t574;
    *(uint8_t*)0x7fff001fef0e = t575;
    *(uint8_t*)0x7fff001fef0d = t576;
    *(uint8_t*)0x7fff001fef0c = t577;
    *(uint8_t*)0x7fff001fef0b = t578;
    *(uint8_t*)0x7fff001fef0a = t579;
    *(uint8_t*)0x7fff001fef09 = t580;
    *(uint64_t*)0x7fff001fef08 = v6042;

    // 0x1809cb906: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t581;
    *(uint8_t*)0x7fff001fef36 = t582;
    *(uint8_t*)0x7fff001fef35 = t583;
    *(uint8_t*)0x7fff001fef34 = t584;
    *(uint8_t*)0x7fff001fef33 = t585;
    *(uint8_t*)0x7fff001fef32 = t586;
    *(uint8_t*)0x7fff001fef31 = t587;
    *(uint64_t*)0x7fff001fef30 = v6082;

    // 0x1809cb93b: mov qword ptr [r8 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t588;
    *(uint8_t*)0x7fff001fef7e = t589;
    *(uint8_t*)0x7fff001fef7d = t590;
    *(uint8_t*)0x7fff001fef7c = t591;
    *(uint8_t*)0x7fff001fef7b = t592;
    *(uint8_t*)0x7fff001fef7a = t593;
    *(uint8_t*)0x7fff001fef79 = t594;
    *(uint64_t*)0x7fff001fef78 = v6127;

    // 0x1809cb969: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t595;
    *(uint8_t*)0x7fff001fefde = t596;
    *(uint8_t*)0x7fff001fefdd = t597;
    *(uint8_t*)0x7fff001fefdc = t598;
    *(uint8_t*)0x7fff001fefdb = t599;
    *(uint8_t*)0x7fff001fefda = t600;
    *(uint8_t*)0x7fff001fefd9 = t601;
    *(uint64_t*)0x7fff001fefd8 = v6188;

    // 0x1809cb997: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6247;

    // 0x1803ad587: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad58c;

    // 0x1803ad594: call 0x180097f80
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad599;

    // 0x180097f80: push r15
    *(uint8_t*)0x7fff001feff7 = t602;
    *(uint8_t*)0x7fff001feff6 = t603;
    *(uint8_t*)0x7fff001feff5 = t604;
    *(uint8_t*)0x7fff001feff4 = t605;
    *(uint8_t*)0x7fff001feff3 = t606;
    *(uint8_t*)0x7fff001feff2 = t607;
    *(uint8_t*)0x7fff001feff1 = t608;
    *(uint64_t*)0x7fff001feff0 = v6390;

    // 0x180097f82: push r14
    *(uint8_t*)0x7fff001fefef = t609;
    *(uint8_t*)0x7fff001fefee = t610;
    *(uint8_t*)0x7fff001fefed = t611;
    *(uint8_t*)0x7fff001fefec = t612;
    *(uint8_t*)0x7fff001fefeb = t613;
    *(uint8_t*)0x7fff001fefea = t614;
    *(uint8_t*)0x7fff001fefe9 = t615;
    *(uint64_t*)0x7fff001fefe8 = v6394;

    // 0x180097f84: push r13
    *(uint8_t*)0x7fff001fefe7 = t616;
    *(uint8_t*)0x7fff001fefe6 = t617;
    *(uint8_t*)0x7fff001fefe5 = t618;
    *(uint8_t*)0x7fff001fefe4 = t619;
    *(uint8_t*)0x7fff001fefe3 = t620;
    *(uint8_t*)0x7fff001fefe2 = t621;
    *(uint8_t*)0x7fff001fefe1 = t622;
    *(uint64_t*)0x7fff001fefe0 = v6414;

    // 0x180097f86: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6404;

    // 0x180097f88: push rsi
    *(uint8_t*)0x7fff001fefd7 = t623;
    *(uint8_t*)0x7fff001fefd6 = t624;
    *(uint8_t*)0x7fff001fefd5 = t625;
    *(uint8_t*)0x7fff001fefd4 = t626;
    *(uint8_t*)0x7fff001fefd3 = t627;
    *(uint8_t*)0x7fff001fefd2 = t628;
    *(uint8_t*)0x7fff001fefd1 = t629;
    *(uint64_t*)0x7fff001fefd0 = v6410;

    // 0x180097f89: push rdi
    *(uint8_t*)0x7fff001fefcf = t630;
    *(uint8_t*)0x7fff001fefce = t631;
    *(uint8_t*)0x7fff001fefcd = t632;
    *(uint8_t*)0x7fff001fefcc = t633;
    *(uint8_t*)0x7fff001fefcb = t634;
    *(uint8_t*)0x7fff001fefca = t635;
    *(uint8_t*)0x7fff001fefc9 = t636;
    *(uint64_t*)0x7fff001fefc8 = v6368;

    // 0x180097f8a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t637;
    *(uint8_t*)0x7fff001fefc6 = t638;
    *(uint8_t*)0x7fff001fefc5 = t639;
    *(uint8_t*)0x7fff001fefc4 = t640;
    *(uint8_t*)0x7fff001fefc3 = t641;
    *(uint8_t*)0x7fff001fefc2 = t642;
    *(uint8_t*)0x7fff001fefc1 = t643;
    *(uint64_t*)0x7fff001fefc0 = v6424;

    // 0x180097f8b: push rbx
    *(uint8_t*)0x7fff001fefbf = t644;
    *(uint8_t*)0x7fff001fefbe = t645;
    *(uint8_t*)0x7fff001fefbd = t646;
    *(uint8_t*)0x7fff001fefbc = t647;
    *(uint8_t*)0x7fff001fefbb = t648;
    *(uint8_t*)0x7fff001fefba = t649;
    *(uint8_t*)0x7fff001fefb9 = t650;
    *(uint64_t*)0x7fff001fefb8 = v6402;

    // 0x180097f90: mov ebp, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x180097fcc: mov dword ptr [rsp + 0x2c], ebp
    *(uint8_t*)0x7fff001fef8f = t652;
    *(uint8_t*)0x7fff001fef8e = t653;
    *(uint8_t*)0x7fff001fef8d = t654;
    *(uint8_t*)0x7fff001fef8c = t655;
    *(uint32_t*)0x7fff001fef8c = v6550;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t656;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t657;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t658;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t659;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t660;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t661;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t662;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t663;

    // 0x180098057: mov ecx, r12d
    *(bytes<0>*)<sym> = t664;

    // 0x18009806a: cmp r15, r13
    *(bytes<0>*)<sym> = v6863;

    // 0x180098094: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef8b = t665;
    *(uint8_t*)0x7fff001fef8a = t666;
    *(uint8_t*)0x7fff001fef89 = t667;
    *(uint8_t*)0x7fff001fef88 = t668;
    *(uint32_t*)0x7fff001fef88 = t669;

    // 0x180098099: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6859;

    // 0x1800980b6: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v6384;

    // 0x1800980f4: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x9;
    *(uint8_t*)0x7fff001fef59 = 0x80;
    *(uint64_t*)0x7fff001fef58 = 0x1800980f7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v6863;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef4f = t677;
    *(uint8_t*)0x7fff001fef4e = t678;
    *(uint8_t*)0x7fff001fef4d = t679;
    *(uint8_t*)0x7fff001fef4c = t680;
    *(uint8_t*)0x7fff001fef4b = t681;
    *(uint8_t*)0x7fff001fef4a = t682;
    *(uint8_t*)0x7fff001fef49 = t683;
    *(uint64_t*)0x7fff001fef48 = v6803;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef47 = t684;
    *(uint8_t*)0x7fff001fef46 = t685;
    *(uint8_t*)0x7fff001fef45 = t686;
    *(uint8_t*)0x7fff001fef44 = t687;
    *(uint8_t*)0x7fff001fef43 = t688;
    *(uint8_t*)0x7fff001fef42 = t689;
    *(uint8_t*)0x7fff001fef41 = t690;
    *(uint64_t*)0x7fff001fef40 = v6842;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v6601;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef37 = t698;
    *(uint8_t*)0x7fff001fef36 = t699;
    *(uint8_t*)0x7fff001fef35 = t700;
    *(uint8_t*)0x7fff001fef34 = t701;
    *(uint8_t*)0x7fff001fef33 = t702;
    *(uint8_t*)0x7fff001fef32 = t703;
    *(uint8_t*)0x7fff001fef31 = t704;
    *(uint64_t*)0x7fff001fef30 = v6653;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef2f = t705;
    *(uint8_t*)0x7fff001fef2e = t706;
    *(uint8_t*)0x7fff001fef2d = t707;
    *(uint8_t*)0x7fff001fef2c = t708;
    *(uint8_t*)0x7fff001fef2b = t709;
    *(uint8_t*)0x7fff001fef2a = t710;
    *(uint8_t*)0x7fff001fef29 = t711;
    *(uint64_t*)0x7fff001fef28 = v6553;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x18;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feef7 = t712;
    *(uint8_t*)0x7fff001feef6 = t713;
    *(uint8_t*)0x7fff001feef5 = t714;
    *(uint8_t*)0x7fff001feef4 = t715;
    *(uint8_t*)0x7fff001feef3 = t716;
    *(uint8_t*)0x7fff001feef2 = t717;
    *(uint8_t*)0x7fff001feef1 = t718;
    *(uint64_t*)0x7fff001feef0 = v7048;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v7119;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feee7 = t719;
    *(uint8_t*)0x7fff001feee6 = t720;
    *(uint8_t*)0x7fff001feee5 = t721;
    *(uint8_t*)0x7fff001feee4 = t722;
    *(uint8_t*)0x7fff001feee3 = t723;
    *(uint8_t*)0x7fff001feee2 = t724;
    *(uint8_t*)0x7fff001feee1 = t725;
    *(uint64_t*)0x7fff001feee0 = v7050;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t726;
```
