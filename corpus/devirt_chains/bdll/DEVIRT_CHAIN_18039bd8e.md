# Devirtualized pseudocode — chain bdll_18039bd8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039bd8e` |
| seed | `0x25d31ac7a18c950d` |
| insns_emulated | `2782` |
| expected_insns | `638` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x805a0f4c38d13f65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 664 |
| raw mem_writes | 4923 |
| stmts after lifting | 1573 |
| constant-only writes before fold | 765 |
| constant-only writes after fold  | 765 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 322 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.54 |

## Final register state (meta.final_regs)

```
   rax = 0xafe9452ee0cd9a48
   rcx = 0x12a781ed766c8c7c
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x805a0f4c38d13f67
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2790)
    t2 = (v2795 ^ v2793)
    t3 = (v2797 * v2793)
    t4 = (v2808 >> 0x3c)
    t5 = (v2817 >> 0x20)
    t6 = (v2819 >> (zext<64>(extract<7:0>(v2810)) & 0x3f))
    t7 = (v2826 ^ v2804)
    t8 = (v2835 * v2793)
    t9 = (v2848 ^ v2846)
   t10 = (v2850 * v2846)
   t11 = (v2861 >> 0x3c)
   t12 = (v2870 >> 0x20)
   t13 = (v2872 >> (zext<64>(extract<7:0>(v2863)) & 0x3f))
   t14 = (v2879 ^ v2857)
   t15 = (v2886 * v2846)
   t16 = (v2893 ^ v2842)
   t17 = (v2908 ^ v2906)
   t18 = (v2910 * v2906)
   t19 = (v2921 >> 0x3c)
   t20 = (v2930 >> 0x20)
   t21 = (v2932 >> (zext<64>(extract<7:0>(v2923)) & 0x3f))
   t22 = (v2904 + v2897)
   t23 = (v2939 ^ v2917)
   t24 = (v2954 * v2906)
   t25 = (v2961 ^ v2842)
   t26 = (v2972 ^ v2965)
   t27 = concat(0x0, ((v2986 == 0) ? 0x1 : 0x0))
   t28 = (v3003 ^ v3001)
   t29 = (v3005 * v3001)
   t30 = (v3016 >> 0x3c)
   t31 = (v3025 >> 0x20)
   t32 = (v3027 >> (zext<64>(extract<7:0>(v3018)) & 0x3f))
   t33 = (v3034 ^ v3012)
   t34 = (v3041 * v3001)
   t35 = (v3048 ^ v2842)
   t36 = (v3059 ^ v3052)
   t37 = concat(0x0, ((v3073 == 0) ? 0x1 : 0x0))
   t38 = (v3090 ^ v3088)
   t39 = (v3092 * v3088)
   t40 = (v3103 >> 0x3c)
   t41 = (v3112 >> 0x20)
   t42 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t43 = (v3121 ^ v3099)
   t44 = (v3128 * v3088)
   t45 = (v3135 ^ v2842)
   t46 = concat(0x0, ((v3168 == 0) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v3168 == 1) ? 0x1 : 0x0))
   t48 = (v3187 ^ v3185)
   t49 = (v3189 * v3185)
   t50 = (v3200 >> 0x3c)
   t51 = (v3209 >> 0x20)
   t52 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t53 = (v3218 ^ v3196)
   t54 = (v3225 * v3185)
   t55 = (v3238 ^ v3236)
   t56 = (v3240 * v3236)
   t57 = (v3251 >> 0x3c)
   t58 = (v3260 >> 0x20)
   t59 = (v3262 >> (zext<64>(extract<7:0>(v3253)) & 0x3f))
   t60 = (v3269 ^ v3247)
   t61 = (v3276 * v3236)
   t62 = (v3283 ^ v3232)
   t63 = (v3294 ^ v3287)
   t64 = (v3305 ^ v3303)
   t65 = (v3320 * v3303)
   t66 = (v3331 >> 0x3c)
   t67 = (v3340 >> 0x20)
   t68 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t69 = (v3349 ^ v3327)
   t70 = (v3356 * v3303)
   t71 = (v3363 ^ v3232)
   t72 = (v3374 ^ v3367)
   t73 = concat(0x0, ((v3388 == 1) ? 0x1 : 0x0))
   t74 = (v3405 ^ v3403)
   t75 = (v3407 * v3403)
   t76 = (v3418 >> 0x3c)
   t77 = (v3427 >> 0x20)
   t78 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t79 = (v3436 ^ v3414)
   t80 = (v3443 * v3403)
   t81 = (v3450 ^ v3232)
   t82 = (v3461 ^ v3454)
   t83 = (v3463 | v3296)
   t84 = (v3383 | v3483)
   t85 = concat(extract<63:8>(v3420), ((v3508 == 0) ? 0x1 : 0x0))
   t86 = (v3068 | v2981)
   t87 = concat(extract<63:8>(v2981), ((v3517 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v2981), (((v3517 == 1) ? 0x1 : 0x0) & ((v3508 == 0) ? 0x1 : 0x0)))
   t89 = zext<?>(v3529)
   t90 = zext<?>(v3532)
   t91 = (v2946 * v3533)
   t92 = (v3576 ^ v3574)
   t93 = (v3578 * v3574)
   t94 = (v3589 >> 0x3c)
   t95 = (v3598 >> 0x20)
   t96 = (v3600 >> (zext<64>(extract<7:0>(v3591)) & 0x3f))
   t97 = (v3607 ^ v3585)
   t98 = (v3614 * v3574)
   t99 = (v3627 ^ v3625)
  t100 = (v3629 * v3625)
  t101 = (v3640 >> 0x3c)
  t102 = (v3649 >> 0x20)
  t103 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
  t104 = (v3658 ^ v3636)
  t105 = (v3665 * v3625)
  t106 = (v3672 ^ v3621)
  t107 = (v3683 ^ v3676)
  t108 = (v3694 ^ v3692)
  t109 = (v3698 * v3692)
  t110 = (v3709 >> 0x3c)
  t111 = (v3718 >> 0x20)
  t112 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
  t113 = (v3727 ^ v3705)
  t114 = (v3734 * v3692)
  t115 = (v3741 ^ v3621)
  t116 = (v3752 ^ v3745)
  t117 = (v3781 - v3551)
  t118 = (v3754 | v3685)
  t119 = concat(extract<63:8>(v3481), ((v3800 == 1) ? 0x1 : 0x0))
  t120 = (v3806 ^ v3804)
  t121 = (v3819 * v3804)
  t122 = (v3830 >> 0x3c)
  t123 = (v3839 >> 0x20)
  t124 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
  t125 = (v3848 ^ v3826)
  t126 = (v3855 * v3804)
  t127 = (v3862 ^ v3621)
  t128 = concat(0x0, ((v3888 == 1) ? 0x1 : 0x0))
  t129 = (v3918 ^ v3916)
  t130 = (v3920 * v3916)
  t131 = (v3931 >> 0x3c)
  t132 = (v3940 >> 0x20)
  t133 = (v3942 >> (zext<64>(extract<7:0>(v3933)) & 0x3f))
  t134 = (v3949 ^ v3927)
  t135 = (v3956 * v3916)
  t136 = (v3963 ^ v3621)
  t137 = (v3982 - v3974)
  t138 = (v3992 + v3984)
  t139 = -(v4161)
  t140 = (v4438 - v4038)
  t141 = (v4463 ^ v4461)
  t142 = (v4465 * v4461)
  t143 = (v4476 >> 0x3c)
  t144 = (v4485 >> 0x20)
  t145 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
  t146 = (v4501 + v4453)
  t147 = (v4494 ^ v4472)
  t148 = (v4511 * v4461)
  t149 = (v4524 ^ v4522)
  t150 = (v4526 * v4522)
  t151 = (v4537 >> 0x3c)
  t152 = (v4546 >> 0x20)
  t153 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
  t154 = (v4555 ^ v4533)
  t155 = (v4562 * v4522)
  t156 = (v4569 ^ v4518)
  t157 = concat(0x0, ((v4599 == 1) ? 0x1 : 0x0))
  t158 = (v4605 ^ v4603)
  t159 = (v4607 * v4603)
  t160 = (v4618 >> 0x3c)
  t161 = (v4627 >> 0x20)
  t162 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
  t163 = (v4636 ^ v4614)
  t164 = (v4650 * v4603)
  t165 = (v4657 ^ v4518)
  t166 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
  t167 = (v4689 ^ v4687)
  t168 = (v4691 * v4687)
  t169 = (v4702 >> 0x3c)
  t170 = (v4711 >> 0x20)
  t171 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t172 = (v4720 ^ v4698)
  t173 = (v4727 * v4687)
  t174 = (v4734 ^ v4518)
  t175 = concat(0x0, ((v4760 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v4764)
  t177 = (v4781 ^ v4779)
  t178 = (v4783 * v4779)
  t179 = (v4794 >> 0x3c)
  t180 = (v4803 >> 0x20)
  t181 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
  t182 = (v4812 ^ v4790)
  t183 = (v4819 * v4779)
  t184 = (v4826 ^ v4518)
  t185 = (v4830 - v4038)
  t186 = (v4861 + v4853)
  t187 = (v4038 + v4873)
  t188 = (v4912 ^ v4910)
  t189 = (v4914 * v4910)
  t190 = (v4925 >> 0x3c)
  t191 = (v4934 >> 0x20)
  t192 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
  t193 = (v4950 + v4902)
  t194 = (v2791 ^ v4960)
  t195 = (v4962 * v4960)
  t196 = (v4973 >> 0x3c)
  t197 = (v4982 >> 0x20)
  t198 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
  t199 = (v4943 ^ v4921)
  t200 = (v4998 * v4910)
  t201 = (v4991 ^ v4969)
  t202 = (v5009 * v4960)
  t203 = zext<?>(v5020)
  t204 = zext<?>(v5023)
  t205 = (v5016 ^ v5005)
  t206 = (v5038 ^ v5031)
  t207 = (v5047 + v5040)
  t208 = concat(extract<63:8>(v5024), (extract<7:0>(v5023) ^ 0x77))
  t209 = concat(extract<63:8>(v5024), ((extract<7:0>(v5023) ^ 0x77) + 0x6b))
  t210 = (v5049 ^ v5076)
  t211 = (v5089 >> (zext<64>(((extract<7:0>(v5023) ^ 0x77) + 0x6b)) & 0x3f))
  t212 = (v5111 - v5096)
  t213 = concat(0x0, ((v5134 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v5140)
  t215 = (v5150 | v3170)
  t216 = (v5157 | v2988)
  t217 = (v5164 | v5189)
  t218 = (v5203 * v5113)
  t219 = (v5210 + v5096)
  t220 = (v5237 - v5263)
  t221 = (v5273 + v5265)
  t222 = (v5283 ^ v5031)
  t223 = (v5275 + v5285)
  t224 = (v5292 * v5300)
  t225 = (v5235 - v5263)
  t226 = (v5306 - v5302)
  t227 = (v5263 + v5328)
  t228 = -(v5328)
  t229 = (v5435 ^ v5031)
  t230 = (v5444 + v5437)
  t231 = (v5454 ^ v5031)
  t232 = (v5463 + v5456)
  t233 = zext<?>(v5473)
  t234 = (v5465 ^ v5474)
  t235 = (v5476 & v5446)
  t236 = (v5483 - v5239)
  t237 = (v5490 * v5300)
  t238 = (v5502 - v5239)
  t239 = (v5504 - v5498)
  t240 = (v5239 + v5526)
  t241 = -(v5526)
  t242 = (v5663 + v3967)
  t243 = (v5718 * v5300)
  t244 = (v5724 * v5300)
  t245 = (v5730 + v5726)
  t246 = (v5771 + v5763)
  t247 = (v5720 + v5679)
  t248 = (v5817 + v5809)
  t249 = (v5819 + v5103)
  t250 = (v6007 << 0x6)
  t251 = (v6011 | v5877)
  t252 = (v6027 * v6025)
  t253 = (v6033 >> 0x20)
  t254 = (v6042 >> 0x3c)
  t255 = (v6035 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t256 = (v6051 ^ v6029)
  t257 = (v6058 * v6025)
  t258 = (v6065 ^ v6018)
  t259 = (0x8 + v6009)
  t260 = (v6078 * v6069)
  t261 = (v6084 ^ v6018)
  t262 = (v6086 ^ v6080)
  t263 = (v6100 * v6069)
  t264 = (v6106 - v6102)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = zext<?>(v2640)
  t350 = (v3139 - v3146)
  t351 = extract<63:56>(v2833)
  t352 = extract<55:48>(v2833)
  t353 = extract<47:40>(v2833)
  t354 = extract<39:32>(v2833)
  t355 = extract<31:24>(v2833)
  t356 = extract<23:16>(v2833)
  t357 = extract<15:8>(v2833)
  t358 = extract<63:56>(v3483)
  t359 = extract<55:48>(v3483)
  t360 = extract<47:40>(v3483)
  t361 = extract<39:32>(v3483)
  t362 = extract<31:24>(v3483)
  t363 = extract<23:16>(v3483)
  t364 = extract<15:8>(v3483)
  t365 = (((v3517 == 1) ? 0x1 : 0x0) & ((v3508 == 0) ? 0x1 : 0x0))
  t366 = zext<?>(v3528)
  t367 = (extract<31:0>(v3183) & v3529)
  t368 = extract<63:56>(v3533)
  t369 = extract<55:48>(v3533)
  t370 = extract<47:40>(v3533)
  t371 = extract<39:32>(v3533)
  t372 = extract<31:24>(v3532)
  t373 = extract<23:16>(v3532)
  t374 = extract<15:8>(v3532)
  t375 = extract<63:56>(v3696)
  t376 = extract<55:48>(v3696)
  t377 = extract<47:40>(v3696)
  t378 = extract<39:32>(v3696)
  t379 = extract<31:24>(v3696)
  t380 = extract<23:16>(v3696)
  t381 = extract<15:8>(v3696)
  t382 = (v3873 - v3880)
  t383 = (v4577 - v4584)
  t384 = (v4661 - v4668)
  t385 = (v4738 - v4745)
  t386 = (extract<31:0>(v4762) & extract<31:0>(v4685))
  t387 = extract<31:0>(v5005)
  t388 = (v5020 ^ extract<31:0>(v5016))
  t389 = extract<63:56>(v5076)
  t390 = extract<55:48>(v5076)
  t391 = extract<47:40>(v5076)
  t392 = extract<39:32>(v5076)
  t393 = extract<31:24>(v5076)
  t394 = extract<23:16>(v5076)
  t395 = extract<15:8>(v5076)
  t396 = (extract<31:0>(v5138) & extract<31:0>(v5136))
  t397 = extract<63:56>(v5103)
  t398 = extract<55:48>(v5103)
  t399 = extract<47:40>(v5103)
  t400 = extract<39:32>(v5103)
  t401 = extract<31:24>(v5103)
  t402 = extract<23:16>(v5103)
  t403 = extract<15:8>(v5103)
  t404 = extract<63:56>(v5214)
  t405 = extract<55:48>(v5214)
  t406 = extract<47:40>(v5214)
  t407 = extract<39:32>(v5214)
  t408 = extract<31:24>(v5214)
  t409 = extract<23:16>(v5214)
  t410 = extract<15:8>(v5214)
  t411 = extract<63:56>(v5416)
  t412 = extract<55:48>(v5416)
  t413 = extract<47:40>(v5416)
  t414 = extract<39:32>(v5416)
  t415 = extract<31:24>(v5416)
  t416 = extract<23:16>(v5416)
  t417 = extract<15:8>(v5416)
  t418 = extract<31:0>(v5076)
  t419 = extract<63:56>(v5614)
  t420 = extract<55:48>(v5614)
  t421 = extract<47:40>(v5614)
  t422 = extract<39:32>(v5614)
  t423 = extract<31:24>(v5614)
  t424 = extract<23:16>(v5614)
  t425 = extract<15:8>(v5614)
  t426 = extract<63:56>(v5883)
  t427 = extract<55:48>(v5883)
  t428 = extract<47:40>(v5883)
  t429 = extract<39:32>(v5883)
  t430 = extract<31:24>(v5883)
  t431 = extract<23:16>(v5883)
  t432 = extract<15:8>(v5883)
  t433 = extract<63:56>(v5887)
  t434 = extract<55:48>(v5887)
  t435 = extract<47:40>(v5887)
  t436 = extract<39:32>(v5887)
  t437 = extract<31:24>(v5887)
  t438 = extract<23:16>(v5887)
  t439 = extract<15:8>(v5887)
  t440 = extract<63:56>(v5903)
  t441 = extract<55:48>(v5903)
  t442 = extract<47:40>(v5903)
  t443 = extract<39:32>(v5903)
  t444 = extract<31:24>(v5903)
  t445 = extract<23:16>(v5903)
  t446 = extract<15:8>(v5903)
  t447 = extract<63:56>(v5861)
  t448 = extract<55:48>(v5861)
  t449 = extract<47:40>(v5861)
  t450 = extract<39:32>(v5861)
  t451 = extract<31:24>(v5861)
  t452 = extract<23:16>(v5861)
  t453 = extract<15:8>(v5861)
  t454 = extract<63:56>(v5895)
  t455 = extract<55:48>(v5895)
  t456 = extract<47:40>(v5895)
  t457 = extract<39:32>(v5895)
  t458 = extract<31:24>(v5895)
  t459 = extract<23:16>(v5895)
  t460 = extract<15:8>(v5895)
  t461 = extract<7:0>(v6102)
  t462 = (0x2 * extract<7:0>(v6102))
  t463 = (0x3 * extract<7:0>(v6102))
  t464 = (0x4 * extract<7:0>(v6102))
  t465 = (0x5 * extract<7:0>(v6102))
  t466 = (0x6 * extract<7:0>(v6102))
  t467 = (0x7 * extract<7:0>(v6102))
  t468 = (0x8 * extract<7:0>(v6102))
  t469 = (0x9 * extract<7:0>(v6102))
  t470 = (0xa * extract<7:0>(v6102))
  t471 = (0xb * extract<7:0>(v6102))
  t472 = (0xc * extract<7:0>(v6102))
  t473 = (0xd * extract<7:0>(v6102))
  t474 = (0xe * extract<7:0>(v6102))
  t475 = (0xf * extract<7:0>(v6102))
  t476 = (0x10 * extract<7:0>(v6102))
  t477 = (0x11 * extract<7:0>(v6102))
  t478 = (0x12 * extract<7:0>(v6102))
  t479 = (0x13 * extract<7:0>(v6102))
  t480 = (0x14 * extract<7:0>(v6102))
  t481 = (0x15 * extract<7:0>(v6102))
  t482 = (0x16 * extract<7:0>(v6102))
  t483 = (0x17 * extract<7:0>(v6102))
  t484 = (0x18 * extract<7:0>(v6102))
  t485 = (0x19 * extract<7:0>(v6102))
  t486 = (0x1a * extract<7:0>(v6102))
  t487 = (0x1b * extract<7:0>(v6102))
  t488 = (0x1c * extract<7:0>(v6102))
  t489 = (0x1d * extract<7:0>(v6102))
  t490 = (0x1e * extract<7:0>(v6102))
  t491 = (0x1f * extract<7:0>(v6102))
  t492 = (0x20 * extract<7:0>(v6102))
  t493 = (0x21 * extract<7:0>(v6102))
  t494 = (0x22 * extract<7:0>(v6102))
  t495 = (0x23 * extract<7:0>(v6102))
  t496 = (0x24 * extract<7:0>(v6102))
  t497 = (0x25 * extract<7:0>(v6102))
  t498 = (0x26 * extract<7:0>(v6102))
  t499 = (0x27 * extract<7:0>(v6102))
  t500 = (0x28 * extract<7:0>(v6102))
  t501 = (0x29 * extract<7:0>(v6102))
  t502 = (0x2a * extract<7:0>(v6102))
  t503 = (0x2b * extract<7:0>(v6102))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18132b912: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18142fbd5: movzx r14d, byte ptr [r12 + 0x178]
    r14 = t1;

    // 0x18142fbe8: mov rdx, r14
    rdx = v2791;

    // 0x18142fbeb: xor rdx, rax
    rdx = t2;

    // 0x18142fbee: imul rdx, rax
    rdx = t3;

    // 0x18142fbf2: mov rcx, rdx
    rcx = v2804;

    // 0x18142fbf5: shr rcx, 0x3c
    rcx = t4;

    // 0x18142fbf9: mov rdi, rdx
    rdi = v2804;

    // 0x18142fbfc: shr rdi, 0x20
    rdi = t5;

    // 0x18142fc00: shr rdi, cl
    rdi = t6;

    // 0x18142fc03: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x18142fc08: xor rdi, rdx
    rdi = t7;

    // 0x18142fc0b: imul rdi, rax
    rdi = t8;

    // 0x18142fc19: mov rdx, r14
    rdx = v2791;

    // 0x18142fc1c: xor rdx, rax
    rdx = t9;

    // 0x18142fc1f: imul rdx, rax
    rdx = t10;

    // 0x18142fc23: mov rcx, rdx
    rcx = v2857;

    // 0x18142fc26: shr rcx, 0x3c
    rcx = t11;

    // 0x18142fc2a: mov rsi, rdx
    rsi = v2857;

    // 0x18142fc2d: shr rsi, 0x20
    rsi = t12;

    // 0x18142fc31: shr rsi, cl
    rsi = t13;

    // 0x18142fc34: xor rsi, rdx
    rsi = t14;

    // 0x18142fc37: imul rsi, rax
    rsi = t15;

    // 0x18142fc3b: xor rsi, rdi
    rsi = t16;

    // 0x18142fc52: mov r8, r14
    r8 = v2791;

    // 0x18142fc55: xor r8, rdx
    r8 = t17;

    // 0x18142fc58: imul r8, rdx
    r8 = t18;

    // 0x18142fc5c: mov rcx, r8
    rcx = v2917;

    // 0x18142fc5f: shr rcx, 0x3c
    rcx = t19;

    // 0x18142fc63: mov r9, r8
    r9 = v2917;

    // 0x18142fc66: shr r9, 0x20
    r9 = t20;

    // 0x18142fc6a: shr r9, cl
    r9 = t21;

    // 0x18142fc6d: add rax, rsi
    rax = t22;

    // 0x18142fc70: xor r9, r8
    r9 = t23;

    // 0x18142fc73: imul r9, rdx
    r9 = t24;

    // 0x18142fc77: xor r9, rdi
    r9 = t25;

    // 0x18142fc86: xor rdx, r9
    rdx = t26;

    // 0x18142fc89: setne cl
    rcx = t27;

    // 0x18142fc9a: mov r8, r14
    r8 = v2791;

    // 0x18142fc9d: xor r8, rsi
    r8 = t28;

    // 0x18142fca0: imul r8, rsi
    r8 = t29;

    // 0x18142fca4: mov rcx, r8
    rcx = v3012;

    // 0x18142fca7: shr rcx, 0x3c
    rcx = t30;

    // 0x18142fcab: mov r9, r8
    r9 = v3012;

    // 0x18142fcae: shr r9, 0x20
    r9 = t31;

    // 0x18142fcb2: shr r9, cl
    r9 = t32;

    // 0x18142fcb5: xor r9, r8
    r9 = t33;

    // 0x18142fcb8: imul r9, rsi
    r9 = t34;

    // 0x18142fcbc: xor r9, rdi
    r9 = t35;

    // 0x18142fccb: xor rsi, r9
    rsi = t36;

    // 0x18142fcce: setne cl
    rcx = t37;

    // 0x18142fce0: mov r9, r14
    r9 = v2791;

    // 0x18142fce3: xor r9, r8
    r9 = t38;

    // 0x18142fce6: imul r9, r8
    r9 = t39;

    // 0x18142fcea: mov rcx, r9
    rcx = v3099;

    // 0x18142fced: shr rcx, 0x3c
    rcx = t40;

    // 0x18142fcf1: mov r10, r9
    r10 = v3099;

    // 0x18142fcf4: shr r10, 0x20
    r10 = t41;

    // 0x18142fcf8: shr r10, cl
    r10 = t42;

    // 0x18142fcfb: xor r10, r9
    r10 = t43;

    // 0x18142fcfe: imul r10, r8
    r10 = t44;

    // 0x18142fd02: xor r10, rdi
    r10 = t45;

    // 0x18142fd17: setne dil
    rdi = t46;

    // 0x18142fd20: sete r13b
    r13 = t47;

    // 0x18142fd2e: mov r9, r11
    r9 = v2833;

    // 0x18142fd31: xor r9, r8
    r9 = t48;

    // 0x18142fd34: imul r9, r8
    r9 = t49;

    // 0x18142fd38: mov rcx, r9
    rcx = v3196;

    // 0x18142fd3b: shr rcx, 0x3c
    rcx = t50;

    // 0x18142fd3f: mov rdi, r9
    rdi = v3196;

    // 0x18142fd42: shr rdi, 0x20
    rdi = t51;

    // 0x18142fd46: shr rdi, cl
    rdi = t52;

    // 0x18142fd49: xor rdi, r9
    rdi = t53;

    // 0x18142fd4c: imul rdi, r8
    rdi = t54;

    // 0x18142fd5a: mov r9, r11
    r9 = v2833;

    // 0x18142fd5d: xor r9, r8
    r9 = t55;

    // 0x18142fd60: imul r9, r8
    r9 = t56;

    // 0x18142fd64: mov rcx, r9
    rcx = v3247;

    // 0x18142fd67: shr rcx, 0x3c
    rcx = t57;

    // 0x18142fd6b: mov r10, r9
    r10 = v3247;

    // 0x18142fd6e: shr r10, 0x20
    r10 = t58;

    // 0x18142fd72: shr r10, cl
    r10 = t59;

    // 0x18142fd75: xor r10, r9
    r10 = t60;

    // 0x18142fd78: imul r10, r8
    r10 = t61;

    // 0x18142fd7c: xor r10, rdi
    r10 = t62;

    // 0x18142fd89: xor r8, r10
    r8 = t63;

    // 0x18142fd96: mov r10, r11
    r10 = v2833;

    // 0x18142fd99: mov rbx, r11
    rbx = v2833;

    // 0x18142fda1: xor r10, r9
    r10 = t64;

    // 0x18142fda4: imul r10, r9
    r10 = t65;

    // 0x18142fda8: mov rcx, r10
    rcx = v3327;

    // 0x18142fdab: shr rcx, 0x3c
    rcx = t66;

    // 0x18142fdaf: mov r11, r10
    r11 = v3327;

    // 0x18142fdb2: shr r11, 0x20
    r11 = t67;

    // 0x18142fdb6: shr r11, cl
    r11 = t68;

    // 0x18142fdb9: xor r11, r10
    r11 = t69;

    // 0x18142fdbc: imul r11, r9
    r11 = t70;

    // 0x18142fdc0: xor r11, rdi
    r11 = t71;

    // 0x18142fdcf: xor r9, r11
    r9 = t72;

    // 0x18142fdd2: sete cl
    rcx = t73;

    // 0x18142fde4: mov r11, rbx
    r11 = v3307;

    // 0x18142fde7: xor r11, r10
    r11 = t74;

    // 0x18142fdea: imul r11, r10
    r11 = t75;

    // 0x18142fdee: mov rcx, r11
    rcx = v3414;

    // 0x18142fdf1: shr rcx, 0x3c
    rcx = t76;

    // 0x18142fdf5: mov rbx, r11
    rbx = v3414;

    // 0x18142fdf8: shr rbx, 0x20
    rbx = t77;

    // 0x18142fdfc: shr rbx, cl
    rbx = t78;

    // 0x18142fdff: xor rbx, r11
    rbx = t79;

    // 0x18142fe02: imul rbx, r10
    rbx = t80;

    // 0x18142fe06: xor rbx, rdi
    rbx = t81;

    // 0x18142fe13: xor r10, rbx
    r10 = t82;

    // 0x18142fe1b: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x18142fe23: or r10, r8
    r10 = t83;

    // 0x18142fe2b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18142fe33: or r9, r10
    r9 = t84;

    // 0x18142fe36: setne cl
    rcx = t85;

    // 0x18142fe39: or rsi, rdx
    rsi = t86;

    // 0x18142fe3c: sete dl
    rdx = t87;

    // 0x18142fe3f: and dl, cl
    rdx = t88;

    // 0x18142fe41: movzx ecx, dl
    rcx = t89;

    // 0x18142fe44: and r13d, ecx
    r13 = t90;

    // 0x18142fe4c: imul rax, r13
    rax = t91;

    // 0x18142fe6d: mov r8, rbx
    r8 = v3481;

    // 0x18142fe70: xor r8, rdi
    r8 = t92;

    // 0x18142fe73: imul r8, rdi
    r8 = t93;

    // 0x18142fe77: mov rcx, r8
    rcx = v3585;

    // 0x18142fe7a: shr rcx, 0x3c
    rcx = t94;

    // 0x18142fe7e: mov rdx, r8
    rdx = v3585;

    // 0x18142fe81: shr rdx, 0x20
    rdx = t95;

    // 0x18142fe85: shr rdx, cl
    rdx = t96;

    // 0x18142fe88: xor rdx, r8
    rdx = t97;

    // 0x18142fe8b: imul rdx, rdi
    rdx = t98;

    // 0x18142fe99: mov r8, rbx
    r8 = v3481;

    // 0x18142fe9c: xor r8, rdi
    r8 = t99;

    // 0x18142fe9f: imul r8, rdi
    r8 = t100;

    // 0x18142fea3: mov rcx, r8
    rcx = v3636;

    // 0x18142fea6: shr rcx, 0x3c
    rcx = t101;

    // 0x18142feaa: mov r9, r8
    r9 = v3636;

    // 0x18142fead: shr r9, 0x20
    r9 = t102;

    // 0x18142feb1: shr r9, cl
    r9 = t103;

    // 0x18142feb4: xor r9, r8
    r9 = t104;

    // 0x18142feb7: imul r9, rdi
    r9 = t105;

    // 0x18142febb: xor r9, rdx
    r9 = t106;

    // 0x18142fec8: xor r8, r9
    r8 = t107;

    // 0x18142fed5: mov r9, rbx
    r9 = v3481;

    // 0x18142fed8: mov r15, rbx
    r15 = v3481;

    // 0x18142fedb: xor r9, rdi
    r9 = t108;

    // 0x18142fede: imul r9, rdi
    r9 = t109;

    // 0x18142fee2: mov rcx, r9
    rcx = v3705;

    // 0x18142fee5: shr rcx, 0x3c
    rcx = t110;

    // 0x18142fee9: mov r10, r9
    r10 = v3705;

    // 0x18142feec: shr r10, 0x20
    r10 = t111;

    // 0x18142fef0: shr r10, cl
    r10 = t112;

    // 0x18142fef3: xor r10, r9
    r10 = t113;

    // 0x18142fef6: imul r10, rdi
    r10 = t114;

    // 0x18142fefa: xor r10, rdx
    r10 = t115;

    // 0x18142ff07: xor rcx, r10
    rcx = t116;

    // 0x18142ff1f: sub rdi, rax
    rdi = t117;

    // 0x18142ff26: or rcx, r8
    rcx = t118;

    // 0x18142ff29: sete bl
    rbx = t119;

    // 0x18142ff36: mov r9, r15
    r9 = v3696;

    // 0x18142ff3e: xor r9, r8
    r9 = t120;

    // 0x18142ff41: imul r9, r8
    r9 = t121;

    // 0x18142ff45: mov rcx, r9
    rcx = v3826;

    // 0x18142ff48: shr rcx, 0x3c
    rcx = t122;

    // 0x18142ff4c: mov r10, r9
    r10 = v3826;

    // 0x18142ff4f: shr r10, 0x20
    r10 = t123;

    // 0x18142ff53: shr r10, cl
    r10 = t124;

    // 0x18142ff56: xor r10, r9
    r10 = t125;

    // 0x18142ff59: imul r10, r8
    r10 = t126;

    // 0x18142ff60: xor r10, rdx
    r10 = t127;

    // 0x18142ff76: sete r8b
    r8 = t128;

    // 0x18142ff81: mov r9, r8
    r9 = v3896;

    // 0x18142ff93: mov r8, r15
    r8 = v3696;

    // 0x18142ff96: xor r8, rsi
    r8 = t129;

    // 0x18142ff99: imul r8, rsi
    r8 = t130;

    // 0x18142ff9d: mov rcx, r8
    rcx = v3927;

    // 0x18142ffa0: shr rcx, 0x3c
    rcx = t131;

    // 0x18142ffa4: mov r13, r8
    r13 = v3927;

    // 0x18142ffa7: shr r13, 0x20
    r13 = t132;

    // 0x18142ffab: shr r13, cl
    r13 = t133;

    // 0x18142ffae: xor r13, r8
    r13 = t134;

    // 0x18142ffb1: imul r13, rsi
    r13 = t135;

    // 0x18142ffb5: xor r13, rdx
    r13 = t136;

    // 0x18142ffb8: add rdi, rax
    rdi = v3551;

    // 0x18142ffbb: mov rax, r13
    rax = v3967;

    // 0x18142ffbe: sub rax, rdi
    rax = t137;

    // 0x18142ffcb: add r8, rax
    r8 = t138;

    // 0x18142ffe2: mov rdx, r11
    rdx = v3501;

    // 0x18142ffee: add r8, rdi
    r8 = v3974;

    // 0x18142fff1: mov rax, qword ptr [rsp + 8]
    rax = v2673;

    // 0x18142fff6: mov rbp, qword ptr [rax + 0x170]
    rbp = v2411;

    // 0x181430007: mov r9, rbp
    r9 = v4048;

    // 0x18143000a: xor r9, rax
    r9 = v4050;

    // 0x181430011: mov rcx, r9
    rcx = v4061;

    // 0x181430018: mov rsi, r9
    rsi = v4061;

    // 0x18143002c: mov r11, rbp
    r11 = v4048;

    // 0x18143002f: xor r11, r10
    r11 = v4090;

    // 0x181430036: mov rcx, r11
    rcx = v4101;

    // 0x18143003d: mov rbx, r11
    rbx = v4101;

    // 0x18143005a: mov r9, r8
    r9 = v4038;

    // 0x18143005d: neg r9
    r9 = t139;

    // 0x18143008b: mov r10, rbp
    r10 = v4048;

    // 0x18143008e: xor r10, rsi
    r10 = v4214;

    // 0x181430095: mov rcx, r10
    rcx = v4225;

    // 0x18143009c: mov r11, r10
    r11 = v4225;

    // 0x1814300d1: mov rdi, rbp
    rdi = v4048;

    // 0x1814300d4: xor rdi, rsi
    rdi = v4298;

    // 0x1814300db: mov rcx, rdi
    rcx = v4309;

    // 0x1814300e2: mov r11, rdi
    r11 = v4309;

    // 0x18143011a: xor rbp, rdi
    rbp = v4389;

    // 0x181430121: mov rcx, rbp
    rcx = v4398;

    // 0x181430128: mov rax, rbp
    rax = v4398;

    // 0x18143013c: sub rax, r8
    rax = t140;

    // 0x18143013f: sub rax, r9
    rax = v4445;

    // 0x18143014c: mov r11, r14
    r11 = v2791;

    // 0x18143014f: xor r11, r10
    r11 = t141;

    // 0x181430152: imul r11, r10
    r11 = t142;

    // 0x181430156: mov rcx, r11
    rcx = v4472;

    // 0x181430159: shr rcx, 0x3c
    rcx = t143;

    // 0x18143015d: mov rbx, r11
    rbx = v4472;

    // 0x181430160: shr rbx, 0x20
    rbx = t144;

    // 0x181430164: shr rbx, cl
    rbx = t145;

    // 0x181430171: add rdi, rax
    rdi = t146;

    // 0x181430174: xor rbx, r11
    rbx = t147;

    // 0x181430177: imul rbx, r10
    rbx = t148;

    // 0x181430185: mov r10, r14
    r10 = v2791;

    // 0x181430188: xor r10, rax
    r10 = t149;

    // 0x18143018b: imul r10, rax
    r10 = t150;

    // 0x18143018f: mov rcx, r10
    rcx = v4533;

    // 0x181430192: shr rcx, 0x3c
    rcx = t151;

    // 0x181430196: mov r11, r10
    r11 = v4533;

    // 0x181430199: shr r11, 0x20
    r11 = t152;

    // 0x18143019d: shr r11, cl
    r11 = t153;

    // 0x1814301a0: xor r11, r10
    r11 = t154;

    // 0x1814301a3: imul r11, rax
    r11 = t155;

    // 0x1814301ab: xor r11, rbx
    r11 = t156;

    // 0x1814301bd: sete al
    rax = t157;

    // 0x1814301ca: mov r11, r14
    r11 = v2791;

    // 0x1814301cd: xor r11, r10
    r11 = t158;

    // 0x1814301d0: imul r11, r10
    r11 = t159;

    // 0x1814301d4: mov rcx, r11
    rcx = v4614;

    // 0x1814301d7: shr rcx, 0x3c
    rcx = t160;

    // 0x1814301db: mov rbp, r11
    rbp = v4614;

    // 0x1814301de: shr rbp, 0x20
    rbp = t161;

    // 0x1814301e2: shr rbp, cl
    rbp = t162;

    // 0x1814301e8: xor rbp, r11
    rbp = t163;

    // 0x1814301eb: imul rbp, r10
    rbp = t164;

    // 0x1814301ef: xor rbp, rbx
    rbp = t165;

    // 0x181430201: sete dl
    rdx = t166;

    // 0x18143020e: mov r11, r14
    r11 = v2791;

    // 0x181430211: xor r11, r10
    r11 = t167;

    // 0x181430214: imul r11, r10
    r11 = t168;

    // 0x181430218: mov rcx, r11
    rcx = v4698;

    // 0x18143021b: shr rcx, 0x3c
    rcx = t169;

    // 0x18143021f: mov rbp, r11
    rbp = v4698;

    // 0x181430222: shr rbp, 0x20
    rbp = t170;

    // 0x181430226: shr rbp, cl
    rbp = t171;

    // 0x181430229: xor rbp, r11
    rbp = t172;

    // 0x18143022c: imul rbp, r10
    rbp = t173;

    // 0x181430230: xor rbp, rbx
    rbp = t174;

    // 0x181430243: sete r10b
    r10 = t175;

    // 0x181430247: and r10d, edx
    r10 = t176;

    // 0x181430257: mov rdx, r14
    rdx = v2791;

    // 0x18143025a: xor rdx, rax
    rdx = t177;

    // 0x18143025d: imul rdx, rax
    rdx = t178;

    // 0x181430261: mov rcx, rdx
    rcx = v4790;

    // 0x181430264: shr rcx, 0x3c
    rcx = t179;

    // 0x181430268: mov r11, rdx
    r11 = v4790;

    // 0x18143026b: shr r11, 0x20
    r11 = t180;

    // 0x18143026f: shr r11, cl
    r11 = t181;

    // 0x181430272: xor r11, rdx
    r11 = t182;

    // 0x181430275: imul r11, rax
    r11 = t183;

    // 0x181430279: xor r11, rbx
    r11 = t184;

    // 0x18143027c: sub r11, r8
    r11 = t185;

    // 0x18143027f: sub r11, r9
    r11 = v4837;

    // 0x181430282: sub r11, rdi
    r11 = v4845;

    // 0x18143028f: add rdx, r11
    rdx = t186;

    // 0x181430292: mov r12, qword ptr [rsp + 8]
    r12 = v2673;

    // 0x181430297: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814302a0: add r8, rax
    r8 = t187;

    // 0x1814302a3: add r8, r9
    r8 = v4886;

    // 0x1814302a6: add r8, rdi
    r8 = v4894;

    // 0x1814302b3: mov r11, r14
    r11 = v2791;

    // 0x1814302b6: xor r11, r9
    r11 = t188;

    // 0x1814302b9: imul r11, r9
    r11 = t189;

    // 0x1814302bd: mov rcx, r11
    rcx = v4921;

    // 0x1814302c0: shr rcx, 0x3c
    rcx = t190;

    // 0x1814302c4: mov rax, r11
    rax = v4921;

    // 0x1814302c7: shr rax, 0x20
    rax = t191;

    // 0x1814302cb: shr rax, cl
    rax = t192;

    // 0x1814302d8: add rbx, r8
    rbx = t193;

    // 0x1814302e5: xor r14, r8
    r14 = t194;

    // 0x1814302e8: imul r14, r8
    r14 = t195;

    // 0x1814302ec: mov rcx, r14
    rcx = v4969;

    // 0x1814302ef: shr rcx, 0x3c
    rcx = t196;

    // 0x1814302f3: mov rdi, r14
    rdi = v4969;

    // 0x1814302f6: shr rdi, 0x20
    rdi = t197;

    // 0x1814302fa: shr rdi, cl
    rdi = t198;

    // 0x1814302fd: xor rax, r11
    rax = t199;

    // 0x181430300: imul rax, r9
    rax = t200;

    // 0x181430304: xor rdi, r14
    rdi = t201;

    // 0x181430307: imul rdi, r8
    rdi = t202;

    // 0x18143030b: mov ecx, eax
    rcx = t203;

    // 0x18143030d: xor ecx, edi
    rcx = t204;

    // 0x18143030f: xor rdi, rax
    rdi = t205;

    // 0x18143031c: xor rax, rdi
    rax = t206;

    // 0x181430329: add r11, rax
    r11 = t207;

    // 0x181430330: xor cl, 0x77
    rcx = t208;

    // 0x181430333: add cl, 0x6b
    rcx = t209;

    // 0x181430336: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181430343: xor r11, rax
    r11 = t210;

    // 0x181430346: shr r11, cl
    r11 = t211;

    // 0x181430349: add rbx, rdx
    rbx = v4952;

    // 0x18143034c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181430351: sub rax, r11
    rax = t212;

    // 0x18143035c: sete cl
    rcx = t213;

    // 0x18143035f: mov rdx, qword ptr [rsp + 0x58]
    rdx = v3390;

    // 0x181430364: and edx, ecx
    rdx = t214;

    // 0x181430366: mov r14, qword ptr [rsp + 0x50]
    r14 = v3075;

    // 0x18143036b: or r14, r15
    r14 = v5148;

    // 0x18143036e: or r14, qword ptr [rsp + 0x70]
    r14 = t215;

    // 0x181430373: or r14, qword ptr [rsp]
    r14 = t216;

    // 0x181430377: mov r8, qword ptr [rsp + 0x38]
    r8 = v3763;

    // 0x18143037c: or r8, qword ptr [rsp + 0x10]
    r8 = v3896;

    // 0x181430381: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4171;

    // 0x181430386: or rdx, rsi
    rdx = v5141;

    // 0x181430389: or rdx, r8
    rdx = v5182;

    // 0x18143038c: or r14, rdx
    r14 = t217;

    // 0x18143038f: or r14, r10
    r14 = v5196;

    // 0x181430392: imul r14, rax
    r14 = t218;

    // 0x181430396: add r14, r11
    r14 = t219;

    // 0x181430399: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1814303a2: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x1814303a7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1814303c0: mov r9, qword ptr [rsp + 0x68]
    r9 = v2833;

    // 0x1814303c5: sub rdx, r9
    rdx = t220;

    // 0x1814303d2: add r14, rdx
    r14 = t221;

    // 0x1814303df: xor rdx, rdi
    rdx = t222;

    // 0x1814303e2: add r14, rdx
    r14 = t223;

    // 0x1814303e5: mov rbp, qword ptr [rsp + 0x60]
    rbp = v3533;

    // 0x1814303ea: imul r14, rbp
    r14 = t224;

    // 0x1814303ee: sub r11, r9
    r11 = t225;

    // 0x1814303f1: sub r11, r14
    r11 = t226;

    // 0x1814303f4: mov rdx, r11
    rdx = v5314;

    // 0x1814303fb: add r14, rdx
    r14 = v5302;

    // 0x1814303fe: sub r11, rdx
    r11 = v5314;

    // 0x181430401: add r9, r14
    r9 = t227;

    // 0x181430404: neg r14
    r14 = t228;

    // 0x181430407: mov rdx, r14
    rdx = v5352;

    // 0x18143040e: mov rax, rsi
    rax = v5180;

    // 0x181430411: add r9, rdx
    r9 = v5344;

    // 0x181430414: sub r11, rdx
    r11 = v5336;

    // 0x181430417: sub r14, rdx
    r14 = v5352;

    // 0x18143041e: add r9, r11
    r9 = v5368;

    // 0x181430421: sub r14, r11
    r14 = v5384;

    // 0x181430428: add r14, r9
    r14 = v5396;

    // 0x18143043a: xor rdx, rdi
    rdx = t229;

    // 0x181430447: add r9, rdx
    r9 = t230;

    // 0x181430454: xor rdx, rdi
    rdx = t231;

    // 0x181430461: add rdi, rdx
    rdi = t232;

    // 0x181430464: mov edx, dword ptr [rsp + 0x18]
    rdx = t233;

    // 0x181430468: xor rdi, rdx
    rdi = t234;

    // 0x18143046b: and rdi, r9
    rdi = t235;

    // 0x18143046e: sub rdi, rcx
    rdi = t236;

    // 0x181430471: imul rdi, rbp
    rdi = t237;

    // 0x181430475: mov rsi, qword ptr [rsp + 0x30]
    rsi = v3696;

    // 0x18143047a: sub rsi, rcx
    rsi = t238;

    // 0x18143047d: sub rsi, rdi
    rsi = t239;

    // 0x181430480: mov rdx, rsi
    rdx = v5512;

    // 0x181430487: add rdi, rdx
    rdi = v5498;

    // 0x18143048a: sub rsi, rdx
    rsi = v5512;

    // 0x18143048d: add rcx, rdi
    rcx = t240;

    // 0x181430490: neg rdi
    rdi = t241;

    // 0x181430493: mov rdx, rdi
    rdx = v5550;

    // 0x181430496: mov r9, rax
    r9 = v5366;

    // 0x18143049d: add rcx, rdx
    rcx = v5542;

    // 0x1814304a0: sub rsi, rdx
    rsi = v5534;

    // 0x1814304a3: sub rdi, rdx
    rdi = v5550;

    // 0x1814304aa: add rcx, rsi
    rcx = v5566;

    // 0x1814304ad: sub rdi, rsi
    rdi = v5582;

    // 0x1814304b4: add rdi, rcx
    rdi = v5594;

    // 0x1814304ed: add rcx, r13
    rcx = t242;

    // 0x1814304f6: mov rax, qword ptr [rsp + 0x20]
    rax = v4873;

    // 0x1814304fb: mov rsi, qword ptr [rsp]
    rsi = v5222;

    // 0x18143050f: add rdx, rcx
    rdx = v5691;

    // 0x181430524: imul rcx, rbp
    rcx = t243;

    // 0x181430532: imul rdx, rbp
    rdx = t244;

    // 0x181430540: add rdi, rdx
    rdi = t245;

    // 0x181430547: or r15, r9
    r15 = v5560;

    // 0x18143054a: sub rdx, rdi
    rdx = v5726;

    // 0x181430551: sub rdx, r15
    rdx = v5751;

    // 0x18143055e: add r8, rdx
    r8 = t246;

    // 0x181430565: add rcx, rsi
    rcx = t247;

    // 0x181430568: add rcx, rdi
    rcx = v5785;

    // 0x18143056b: add rcx, r15
    rcx = v5793;

    // 0x18143056e: add rcx, r8
    rcx = v5801;

    // 0x18143057b: add rax, rcx
    rax = t248;

    // 0x18143057e: add rax, rbx
    rax = t249;

    // 0x181430585: pop rbp
    rbp = v2057;

    // 0x180401545: mov rsp, r12
    rsp = v4871;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5214;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5416;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5614;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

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

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a4313: mov rsi, r8
    rsi = v5867;

    // 0x1801a4316: mov rbx, rcx
    rbx = v5875;

    // 0x1801a4319: shl rsi, 6
    rsi = t250;

    // 0x1801a431d: or rsi, rdx
    rsi = t251;

    // 0x1801a432a: mov rdx, rsi
    rdx = v6018;

    // 0x1801a432d: imul rdx, rax
    rdx = t252;

    // 0x1801a4331: mov r15, rdx
    r15 = v6029;

    // 0x1801a4334: shr r15, 0x20
    r15 = t253;

    // 0x1801a4338: mov rcx, rdx
    rcx = v6029;

    // 0x1801a433b: shr rcx, 0x3c
    rcx = t254;

    // 0x1801a433f: shr r15, cl
    r15 = t255;

    // 0x1801a4342: xor r15, rdx
    r15 = t256;

    // 0x1801a4345: imul r15, rax
    r15 = t257;

    // 0x1801a4349: xor r15, rsi
    r15 = t258;

    // 0x1801a434c: lea rdi, [rbx + 8]
    rdi = t259;

    // 0x1801a435a: imul rax, r15
    rax = t260;

    // 0x1801a4368: xor rcx, rsi
    rcx = t261;

    // 0x1801a436b: xor rcx, rax
    rcx = t262;

    // 0x1801a4378: imul rax, r15
    rax = t263;

    // 0x1801a4383: sub r8, rax
    r8 = t264;

    // 0x1801a4386: mov rdx, rdi
    rdx = v6076;

    // 0x1801a4389: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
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
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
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
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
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
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039bda5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18132b923: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18132b934: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18142fbd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142fbd5: movzx r14d, byte ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t349;

    // 0x18142fc8c: mov qword ptr [rsp], rcx
    *(uint64_t*)0x7fff001fedb8 = v2988;

    // 0x18142fcd1: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3075;

    // 0x18142fd14: cmp r10, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x18142fd1b: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3170;

    // 0x18142fd9c: mov qword ptr [rsp + 0x68], r11
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x18142fdd5: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3390;

    // 0x18142fe16: mov qword ptr [rsp + 8], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x18142fe26: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x18142fe41: movzx ecx, dl
    *(bytes<0>*)<sym> = t365;
    *(bytes<0>*)<sym> = t366;

    // 0x18142fe44: and r13d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x18142fe47: mov qword ptr [rsp + 0x60], r13
    *(uint8_t*)0x7fff001fee1f = t368;
    *(uint8_t*)0x7fff001fee1e = t369;
    *(uint8_t*)0x7fff001fee1d = t370;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint8_t*)0x7fff001fee1b = t372;
    *(uint8_t*)0x7fff001fee1a = t373;
    *(uint8_t*)0x7fff001fee19 = t374;
    *(uint64_t*)0x7fff001fee18 = v3533;

    // 0x18142fe5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4a214c2f7f1ef72;

    // 0x18142ff10: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3763;

    // 0x18142ff39: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v3696;

    // 0x18142ff6d: cmp r10, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x18142ff84: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3896;

    // 0x18142ffdf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8b4047fef552eea8;

    // 0x18142ffe5: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fedff = 0x65;
    *(uint8_t*)0x7fff001fedfe = 0x1c;
    *(uint8_t*)0x7fff001fedfd = 0x3a;
    *(uint8_t*)0x7fff001fedfc = 0xb2;
    *(uint8_t*)0x7fff001fedfb = 0xae;
    *(uint8_t*)0x7fff001fedfa = 0xf;
    *(uint8_t*)0x7fff001fedf9 = 0x3e;
    *(uint64_t*)0x7fff001fedf8 = v3501;

    // 0x181430063: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4171;

    // 0x18143007b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbeb4522c1bfa5818;

    // 0x1814300c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1dcefdb9b62c291f;

    // 0x181430103: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d61fc68507fc28c;

    // 0x1814301ba: cmp r11, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1814301fe: cmp rbp, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x181430240: cmp rbp, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x181430247: and r10d, edx
    *(bytes<0>*)<sym> = t386;

    // 0x18143029b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001feddf = 0x13;
    *(uint8_t*)0x7fff001fedde = 0xc7;
    *(uint8_t*)0x7fff001feddd = 0x5e;
    *(uint8_t*)0x7fff001feddc = 0xc5;
    *(uint8_t*)0x7fff001feddb = 0xc9;
    *(uint8_t*)0x7fff001fedda = 0x9b;
    *(uint8_t*)0x7fff001fedd9 = 0x40;
    *(uint64_t*)0x7fff001fedd8 = v4873;

    // 0x18143030b: mov ecx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x18143030d: xor ecx, edi
    *(bytes<0>*)<sym> = t388;

    // 0x18143033e: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fedd7 = t389;
    *(uint8_t*)0x7fff001fedd6 = t390;
    *(uint8_t*)0x7fff001fedd5 = t391;
    *(uint8_t*)0x7fff001fedd4 = t392;
    *(uint8_t*)0x7fff001fedd3 = t393;
    *(uint8_t*)0x7fff001fedd2 = t394;
    *(uint8_t*)0x7fff001fedd1 = t395;
    *(uint64_t*)0x7fff001fedd0 = v5076;

    // 0x181430356: cmp qword ptr [rsp + 0x48], 0
    *(bytes<0>*)<sym> = v3483;

    // 0x181430364: and edx, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x18143039e: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v5222;

    // 0x1814303b7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v5103;

    // 0x1814303bb: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v5214;

    // 0x18143042b: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v5416;

    // 0x181430464: mov edx, dword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t418;

    // 0x1814304b7: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t419;
    *(uint8_t*)0x7fff001feec6 = t420;
    *(uint8_t*)0x7fff001feec5 = t421;
    *(uint8_t*)0x7fff001feec4 = t422;
    *(uint8_t*)0x7fff001feec3 = t423;
    *(uint8_t*)0x7fff001feec2 = t424;
    *(uint8_t*)0x7fff001feec1 = t425;
    *(uint64_t*)0x7fff001feec0 = v5614;

    // 0x1814304db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5644;

    // 0x181430512: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5699;

    // 0x180401548: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x18040154d;

    // 0x180401555: call 0x1801a4308
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x18040155a;

    // 0x1801a4308: push r15
    *(uint8_t*)0x7fff001feff7 = t426;
    *(uint8_t*)0x7fff001feff6 = t427;
    *(uint8_t*)0x7fff001feff5 = t428;
    *(uint8_t*)0x7fff001feff4 = t429;
    *(uint8_t*)0x7fff001feff3 = t430;
    *(uint8_t*)0x7fff001feff2 = t431;
    *(uint8_t*)0x7fff001feff1 = t432;
    *(uint64_t*)0x7fff001feff0 = v5883;

    // 0x1801a430a: push r14
    *(uint8_t*)0x7fff001fefef = t433;
    *(uint8_t*)0x7fff001fefee = t434;
    *(uint8_t*)0x7fff001fefed = t435;
    *(uint8_t*)0x7fff001fefec = t436;
    *(uint8_t*)0x7fff001fefeb = t437;
    *(uint8_t*)0x7fff001fefea = t438;
    *(uint8_t*)0x7fff001fefe9 = t439;
    *(uint64_t*)0x7fff001fefe8 = v5887;

    // 0x1801a430c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v5903;

    // 0x1801a430d: push rdi
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v5861;

    // 0x1801a430e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t454;
    *(uint8_t*)0x7fff001fefd6 = t455;
    *(uint8_t*)0x7fff001fefd5 = t456;
    *(uint8_t*)0x7fff001fefd4 = t457;
    *(uint8_t*)0x7fff001fefd3 = t458;
    *(uint8_t*)0x7fff001fefd2 = t459;
    *(uint8_t*)0x7fff001fefd1 = t460;
    *(uint64_t*)0x7fff001fefd0 = v5895;

    // 0x1801a4389: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x1a;
    *(uint8_t*)0x7fff001fef99 = 0x43;
    *(uint64_t*)0x7fff001fef98 = 0x1801a438c;

    // 0x805a0f4c38d12f63: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t461;
    *(uint8_t*)0xafe9452ee0cd9a48 = t461;

    // 0x805a0f4c38d12f65: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t462;
    *(uint8_t*)0xafe9452ee0cd9a48 = t462;

    // 0x805a0f4c38d12f67: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t463;
    *(uint8_t*)0xafe9452ee0cd9a48 = t463;

    // 0x805a0f4c38d12f69: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t464;
    *(uint8_t*)0xafe9452ee0cd9a48 = t464;

    // 0x805a0f4c38d12f6b: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t465;
    *(uint8_t*)0xafe9452ee0cd9a48 = t465;

    // 0x805a0f4c38d12f6d: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t466;
    *(uint8_t*)0xafe9452ee0cd9a48 = t466;

    // 0x805a0f4c38d12f6f: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t467;
    *(uint8_t*)0xafe9452ee0cd9a48 = t467;

    // 0x805a0f4c38d12f71: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t468;
    *(uint8_t*)0xafe9452ee0cd9a48 = t468;

    // 0x805a0f4c38d12f73: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t469;
    *(uint8_t*)0xafe9452ee0cd9a48 = t469;

    // 0x805a0f4c38d12f75: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t470;
    *(uint8_t*)0xafe9452ee0cd9a48 = t470;

    // 0x805a0f4c38d12f77: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t471;
    *(uint8_t*)0xafe9452ee0cd9a48 = t471;

    // 0x805a0f4c38d12f79: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t472;
    *(uint8_t*)0xafe9452ee0cd9a48 = t472;

    // 0x805a0f4c38d12f7b: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t473;
    *(uint8_t*)0xafe9452ee0cd9a48 = t473;

    // 0x805a0f4c38d12f7d: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t474;
    *(uint8_t*)0xafe9452ee0cd9a48 = t474;

    // 0x805a0f4c38d12f7f: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t475;
    *(uint8_t*)0xafe9452ee0cd9a48 = t475;

    // 0x805a0f4c38d12f81: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t476;
    *(uint8_t*)0xafe9452ee0cd9a48 = t476;

    // 0x805a0f4c38d12f83: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t477;
    *(uint8_t*)0xafe9452ee0cd9a48 = t477;

    // 0x805a0f4c38d12f85: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t478;
    *(uint8_t*)0xafe9452ee0cd9a48 = t478;

    // 0x805a0f4c38d12f87: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t479;
    *(uint8_t*)0xafe9452ee0cd9a48 = t479;

    // 0x805a0f4c38d12f89: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t480;
    *(uint8_t*)0xafe9452ee0cd9a48 = t480;

    // 0x805a0f4c38d12f8b: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t481;
    *(uint8_t*)0xafe9452ee0cd9a48 = t481;

    // 0x805a0f4c38d12f8d: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t482;
    *(uint8_t*)0xafe9452ee0cd9a48 = t482;

    // 0x805a0f4c38d12f8f: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t483;
    *(uint8_t*)0xafe9452ee0cd9a48 = t483;

    // 0x805a0f4c38d12f91: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t484;
    *(uint8_t*)0xafe9452ee0cd9a48 = t484;

    // 0x805a0f4c38d12f93: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t485;
    *(uint8_t*)0xafe9452ee0cd9a48 = t485;

    // 0x805a0f4c38d12f95: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t486;
    *(uint8_t*)0xafe9452ee0cd9a48 = t486;

    // 0x805a0f4c38d12f97: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t487;
    *(uint8_t*)0xafe9452ee0cd9a48 = t487;

    // 0x805a0f4c38d12f99: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t488;
    *(uint8_t*)0xafe9452ee0cd9a48 = t488;

    // 0x805a0f4c38d12f9b: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t489;
    *(uint8_t*)0xafe9452ee0cd9a48 = t489;

    // 0x805a0f4c38d12f9d: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t490;
    *(uint8_t*)0xafe9452ee0cd9a48 = t490;

    // 0x805a0f4c38d12f9f: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t491;
    *(uint8_t*)0xafe9452ee0cd9a48 = t491;

    // 0x805a0f4c38d12fa1: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t492;
    *(uint8_t*)0xafe9452ee0cd9a48 = t492;

    // 0x805a0f4c38d12fa3: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t493;
    *(uint8_t*)0xafe9452ee0cd9a48 = t493;

    // 0x805a0f4c38d12fa5: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t494;
    *(uint8_t*)0xafe9452ee0cd9a48 = t494;

    // 0x805a0f4c38d12fa7: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t495;
    *(uint8_t*)0xafe9452ee0cd9a48 = t495;

    // 0x805a0f4c38d12fa9: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t496;
    *(uint8_t*)0xafe9452ee0cd9a48 = t496;

    // 0x805a0f4c38d12fab: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t497;
    *(uint8_t*)0xafe9452ee0cd9a48 = t497;

    // 0x805a0f4c38d12fad: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t498;
    *(uint8_t*)0xafe9452ee0cd9a48 = t498;

    // 0x805a0f4c38d12faf: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t499;
    *(uint8_t*)0xafe9452ee0cd9a48 = t499;

    // 0x805a0f4c38d12fb1: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t500;
    *(uint8_t*)0xafe9452ee0cd9a48 = t500;

    // 0x805a0f4c38d12fb3: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t501;
    *(uint8_t*)0xafe9452ee0cd9a48 = t501;

    // 0x805a0f4c38d12fb5: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t502;
    *(uint8_t*)0xafe9452ee0cd9a48 = t502;

    // 0x805a0f4c38d12fb7: add byte ptr [rax], al
    *(uint8_t*)0xafe9452ee0cd9a48 = t503;
    *(uint8_t*)0xafe9452ee0cd9a48 = t503;
```
