# Devirtualized pseudocode — chain bdll_1803eb9a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb9a6` |
| seed | `0x9ab2f1c8c62f4b0` |
| insns_emulated | `3340` |
| expected_insns | `638` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b3919` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 675 |
| raw mem_writes | 6022 |
| stmts after lifting | 1589 |
| constant-only writes before fold | 739 |
| constant-only writes after fold  | 739 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 301 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b391b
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
  t127 = concat(0x0, (0x1 & ((v3800 == 1) ? 0x1 : 0x0)))
  t128 = (v3862 ^ v3621)
  t129 = concat(0x0, ((v3888 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v3895)
  t131 = zext<?>(v3898)
  t132 = (v3921 ^ v3919)
  t133 = (v3923 * v3919)
  t134 = (v3934 >> 0x3c)
  t135 = (v3943 >> 0x20)
  t136 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
  t137 = (v3952 ^ v3930)
  t138 = (v3959 * v3919)
  t139 = (v3966 ^ v3621)
  t140 = (v3791 + v3551)
  t141 = (v3985 - v3977)
  t142 = (v3995 + v3987)
  t143 = (v3997 * v3906)
  t144 = (v4005 + v3977)
  t145 = -(v4164)
  t146 = (v4441 - v4041)
  t147 = (v4448 - v4187)
  t148 = (v4466 ^ v4464)
  t149 = (v4468 * v4464)
  t150 = (v4479 >> 0x3c)
  t151 = (v4488 >> 0x20)
  t152 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
  t153 = (v4504 + v4456)
  t154 = (v4497 ^ v4475)
  t155 = (v4514 * v4464)
  t156 = (v4527 ^ v4525)
  t157 = (v4529 * v4525)
  t158 = (v4540 >> 0x3c)
  t159 = (v4549 >> 0x20)
  t160 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
  t161 = (v4558 ^ v4536)
  t162 = (v4565 * v4525)
  t163 = (v4572 ^ v4521)
  t164 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
  t165 = (v4608 ^ v4606)
  t166 = (v4610 * v4606)
  t167 = (v4621 >> 0x3c)
  t168 = (v4630 >> 0x20)
  t169 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
  t170 = zext<?>(v4646)
  t171 = (v4639 ^ v4617)
  t172 = (v4654 * v4606)
  t173 = (v4661 ^ v4521)
  t174 = concat(0x0, ((v4687 == 1) ? 0x1 : 0x0))
  t175 = (v4693 ^ v4691)
  t176 = (v4695 * v4691)
  t177 = (v4706 >> 0x3c)
  t178 = (v4715 >> 0x20)
  t179 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
  t180 = (v4724 ^ v4702)
  t181 = (v4731 * v4691)
  t182 = (v4738 ^ v4521)
  t183 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v4768)
  t185 = zext<?>(v4776)
  t186 = (v4786 ^ v4784)
  t187 = (v4788 * v4784)
  t188 = (v4799 >> 0x3c)
  t189 = (v4808 >> 0x20)
  t190 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
  t191 = (v4817 ^ v4795)
  t192 = (v4824 * v4784)
  t193 = (v4831 ^ v4521)
  t194 = (v4835 - v4041)
  t195 = (v4842 - v4187)
  t196 = (v4866 + v4858)
  t197 = (v4041 + v4878)
  t198 = (v4891 + v4187)
  t199 = (v4917 ^ v4915)
  t200 = (v4919 * v4915)
  t201 = (v4930 >> 0x3c)
  t202 = (v4939 >> 0x20)
  t203 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t204 = (v4955 + v4907)
  t205 = (v2791 ^ v4965)
  t206 = (v4967 * v4965)
  t207 = (v4978 >> 0x3c)
  t208 = (v4987 >> 0x20)
  t209 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
  t210 = (v4948 ^ v4926)
  t211 = (v5003 * v4915)
  t212 = (v4996 ^ v4974)
  t213 = (v5014 * v4965)
  t214 = zext<?>(v5025)
  t215 = zext<?>(v5028)
  t216 = (v5021 ^ v5010)
  t217 = (v5043 ^ v5036)
  t218 = (v5052 + v5045)
  t219 = (v4868 * v4777)
  t220 = concat(extract<63:8>(v5029), (extract<7:0>(v5028) ^ 0x77))
  t221 = concat(extract<63:8>(v5029), ((extract<7:0>(v5028) ^ 0x77) + 0x6b))
  t222 = (v5054 ^ v5081)
  t223 = (v5094 >> (zext<64>(((extract<7:0>(v5028) ^ 0x77) + 0x6b)) & 0x3f))
  t224 = (v4957 + v5062)
  t225 = (v5116 - v5101)
  t226 = concat(0x0, ((v5139 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v5145)
  t228 = (v5155 | v3170)
  t229 = (v5162 | v2988)
  t230 = (v5176 | v3899)
  t231 = (v5146 | v5185)
  t232 = (v5187 | v5178)
  t233 = (v5169 | v5194)
  t234 = (v5201 | v4777)
  t235 = (v5208 * v5118)
  t236 = (v5215 + v5101)
  t237 = (v5242 - v5268)
  t238 = (v5278 + v5270)
  t239 = (v5288 ^ v5036)
  t240 = (v5280 + v5290)
  t241 = (v5297 * v5305)
  t242 = (v5240 - v5268)
  t243 = (v5311 - v5307)
  t244 = (v5327 * v5178)
  t245 = (v5307 + v5329)
  t246 = (v5319 - v5329)
  t247 = (v5268 + v5333)
  t248 = -(v5333)
  t249 = (v5349 + v5367)
  t250 = (v5341 - v5367)
  t251 = (v5357 - v5367)
  t252 = (v5409 * v4777)
  t253 = (v5417 + v5401)
  t254 = (v5440 ^ v5036)
  t255 = (v5449 + v5442)
  t256 = (v5459 ^ v5036)
  t257 = (v5468 + v5461)
  t258 = zext<?>(v5478)
  t259 = (v5470 ^ v5479)
  t260 = (v5481 & v5451)
  t261 = (v5488 - v5244)
  t262 = (v5495 * v5305)
  t263 = (v5507 - v5244)
  t264 = (v5509 - v5503)
  t265 = (v5525 * v5178)
  t266 = (v5503 + v5527)
  t267 = (v5517 - v5527)
  t268 = (v5244 + v5531)
  t269 = -(v5531)
  t270 = (v5547 + v5567)
  t271 = (v5539 - v5567)
  t272 = (v5555 - v5567)
  t273 = (v5607 * v4777)
  t274 = (v5615 + v5599)
  t275 = (v5668 + v3970)
  t276 = (v5670 * v3899)
  t277 = (v5696 + v5678)
  t278 = (v5723 * v5305)
  t279 = (v5729 * v5305)
  t280 = (v5735 + v5731)
  t281 = (v5737 * v5178)
  t282 = (v5731 - v5745)
  t283 = (v5756 - v5764)
  t284 = (v5776 + v5768)
  t285 = (v5778 * v4777)
  t286 = (v5725 + v5684)
  t287 = (v5790 + v5745)
  t288 = (v5798 + v5764)
  t289 = (v5806 + v5786)
  t290 = (v5822 + v5814)
  t291 = (v5824 + v5108)
  t292 = (v6016 * v6014)
  t293 = (v6022 >> 0x20)
  t294 = (v6031 >> 0x3c)
  t295 = (v6024 >> (zext<64>(extract<7:0>(v6033)) & 0x3f))
  t296 = (v6040 ^ v6018)
  t297 = (v6049 * v6014)
  t298 = (v6056 ^ v6012)
  t299 = (v6067 * v6060)
  t300 = -(v6069)
  t301 = (v6085 * v6060)
  t302 = -(v6087)
  t303 = (v6103 * v6060)
  t304 = -(v6105)
  t305 = (v6121 * v6060)
  t306 = (v6127 ^ v6012)
  t307 = (v6129 ^ v6123)
  t308 = (v6143 * v6060)
  t309 = (v6149 - v6145)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2050)
  t318 = extract<55:48>(v2050)
  t319 = extract<47:40>(v2050)
  t320 = extract<39:32>(v2050)
  t321 = extract<31:24>(v2050)
  t322 = extract<23:16>(v2050)
  t323 = extract<15:8>(v2050)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2048)
  t332 = extract<55:48>(v2048)
  t333 = extract<47:40>(v2048)
  t334 = extract<39:32>(v2048)
  t335 = extract<31:24>(v2048)
  t336 = extract<23:16>(v2048)
  t337 = extract<15:8>(v2048)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2051)
  t360 = extract<55:48>(v2051)
  t361 = extract<47:40>(v2051)
  t362 = extract<39:32>(v2051)
  t363 = extract<31:24>(v2051)
  t364 = extract<23:16>(v2051)
  t365 = extract<15:8>(v2051)
  t366 = extract<63:56>(v2247)
  t367 = extract<55:48>(v2247)
  t368 = extract<47:40>(v2247)
  t369 = extract<39:32>(v2247)
  t370 = extract<31:24>(v2247)
  t371 = extract<23:16>(v2247)
  t372 = extract<15:8>(v2247)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2057)
  t388 = extract<55:48>(v2057)
  t389 = extract<47:40>(v2057)
  t390 = extract<39:32>(v2057)
  t391 = extract<31:24>(v2057)
  t392 = extract<23:16>(v2057)
  t393 = extract<15:8>(v2057)
  t394 = zext<?>(v2640)
  t395 = (v3139 - v3146)
  t396 = extract<63:56>(v2833)
  t397 = extract<55:48>(v2833)
  t398 = extract<47:40>(v2833)
  t399 = extract<39:32>(v2833)
  t400 = extract<31:24>(v2833)
  t401 = extract<23:16>(v2833)
  t402 = extract<15:8>(v2833)
  t403 = extract<63:56>(v3483)
  t404 = extract<55:48>(v3483)
  t405 = extract<47:40>(v3483)
  t406 = extract<39:32>(v3483)
  t407 = extract<31:24>(v3483)
  t408 = extract<23:16>(v3483)
  t409 = extract<15:8>(v3483)
  t410 = (((v3517 == 1) ? 0x1 : 0x0) & ((v3508 == 0) ? 0x1 : 0x0))
  t411 = zext<?>(v3528)
  t412 = (extract<31:0>(v3183) & v3529)
  t413 = extract<63:56>(v3533)
  t414 = extract<55:48>(v3533)
  t415 = extract<47:40>(v3533)
  t416 = extract<39:32>(v3533)
  t417 = extract<31:24>(v3532)
  t418 = extract<23:16>(v3532)
  t419 = extract<15:8>(v3532)
  t420 = extract<63:56>(v3696)
  t421 = extract<55:48>(v3696)
  t422 = extract<47:40>(v3696)
  t423 = extract<39:32>(v3696)
  t424 = extract<31:24>(v3696)
  t425 = extract<23:16>(v3696)
  t426 = extract<15:8>(v3696)
  t427 = (v3873 - v3880)
  t428 = (0x1 & ((v3800 == 1) ? 0x1 : 0x0))
  t429 = zext<?>(v3894)
  t430 = (extract<31:0>(v3892) & v3895)
  t431 = extract<63:56>(v3899)
  t432 = extract<55:48>(v3899)
  t433 = extract<47:40>(v3899)
  t434 = extract<39:32>(v3899)
  t435 = extract<31:24>(v3898)
  t436 = extract<23:16>(v3898)
  t437 = extract<15:8>(v3898)
  t438 = (v4580 - v4587)
  t439 = (extract<31:0>(v4604) & 0x1)
  t440 = (v4665 - v4672)
  t441 = (v4742 - v4749)
  t442 = (extract<31:0>(v4766) & extract<31:0>(v4689))
  t443 = (v4768 & v4646)
  t444 = extract<31:0>(v5010)
  t445 = (v5025 ^ extract<31:0>(v5021))
  t446 = extract<63:56>(v5081)
  t447 = extract<55:48>(v5081)
  t448 = extract<47:40>(v5081)
  t449 = extract<39:32>(v5081)
  t450 = extract<31:24>(v5081)
  t451 = extract<23:16>(v5081)
  t452 = extract<15:8>(v5081)
  t453 = (extract<31:0>(v5143) & extract<31:0>(v5141))
  t454 = extract<63:56>(v5108)
  t455 = extract<55:48>(v5108)
  t456 = extract<47:40>(v5108)
  t457 = extract<39:32>(v5108)
  t458 = extract<31:24>(v5108)
  t459 = extract<23:16>(v5108)
  t460 = extract<15:8>(v5108)
  t461 = extract<63:56>(v5219)
  t462 = extract<55:48>(v5219)
  t463 = extract<47:40>(v5219)
  t464 = extract<39:32>(v5219)
  t465 = extract<31:24>(v5219)
  t466 = extract<23:16>(v5219)
  t467 = extract<15:8>(v5219)
  t468 = extract<63:56>(v5421)
  t469 = extract<55:48>(v5421)
  t470 = extract<47:40>(v5421)
  t471 = extract<39:32>(v5421)
  t472 = extract<31:24>(v5421)
  t473 = extract<23:16>(v5421)
  t474 = extract<15:8>(v5421)
  t475 = extract<31:0>(v5081)
  t476 = extract<63:56>(v5619)
  t477 = extract<55:48>(v5619)
  t478 = extract<47:40>(v5619)
  t479 = extract<39:32>(v5619)
  t480 = extract<31:24>(v5619)
  t481 = extract<23:16>(v5619)
  t482 = extract<15:8>(v5619)
  t483 = extract<63:56>(v5704)
  t484 = extract<55:48>(v5704)
  t485 = extract<47:40>(v5704)
  t486 = extract<39:32>(v5704)
  t487 = extract<31:24>(v5704)
  t488 = extract<23:16>(v5704)
  t489 = extract<15:8>(v5704)
  t490 = extract<63:56>(v5888)
  t491 = extract<55:48>(v5888)
  t492 = extract<47:40>(v5888)
  t493 = extract<39:32>(v5888)
  t494 = extract<31:24>(v5888)
  t495 = extract<23:16>(v5888)
  t496 = extract<15:8>(v5888)
  t497 = extract<63:56>(v5892)
  t498 = extract<55:48>(v5892)
  t499 = extract<47:40>(v5892)
  t500 = extract<39:32>(v5892)
  t501 = extract<31:24>(v5892)
  t502 = extract<23:16>(v5892)
  t503 = extract<15:8>(v5892)
  t504 = extract<63:56>(v5908)
  t505 = extract<55:48>(v5908)
  t506 = extract<47:40>(v5908)
  t507 = extract<39:32>(v5908)
  t508 = extract<31:24>(v5908)
  t509 = extract<23:16>(v5908)
  t510 = extract<15:8>(v5908)
  t511 = extract<63:56>(v5866)
  t512 = extract<55:48>(v5866)
  t513 = extract<47:40>(v5866)
  t514 = extract<39:32>(v5866)
  t515 = extract<31:24>(v5866)
  t516 = extract<23:16>(v5866)
  t517 = extract<15:8>(v5866)
  t518 = extract<63:56>(v5900)
  t519 = extract<55:48>(v5900)
  t520 = extract<47:40>(v5900)
  t521 = extract<39:32>(v5900)
  t522 = extract<31:24>(v5900)
  t523 = extract<23:16>(v5900)
  t524 = extract<15:8>(v5900)
  t525 = extract<7:0>(v6145)
  t526 = (0x2 * extract<7:0>(v6145))
  t527 = (0x3 * extract<7:0>(v6145))
  t528 = (0x4 * extract<7:0>(v6145))
  t529 = (0x5 * extract<7:0>(v6145))
  t530 = (0x6 * extract<7:0>(v6145))
  t531 = (0x7 * extract<7:0>(v6145))
  t532 = (0x8 * extract<7:0>(v6145))
  t533 = (0x9 * extract<7:0>(v6145))
  t534 = (0xa * extract<7:0>(v6145))
  t535 = (0xb * extract<7:0>(v6145))
  t536 = (0xc * extract<7:0>(v6145))
  t537 = (0xd * extract<7:0>(v6145))
  t538 = (0xe * extract<7:0>(v6145))
  t539 = (0xf * extract<7:0>(v6145))
  t540 = (0x10 * extract<7:0>(v6145))
  t541 = (0x11 * extract<7:0>(v6145))
  t542 = (0x12 * extract<7:0>(v6145))
  t543 = (0x13 * extract<7:0>(v6145))
  t544 = (0x14 * extract<7:0>(v6145))
  t545 = (0x15 * extract<7:0>(v6145))
  t546 = (0x16 * extract<7:0>(v6145))
  t547 = (0x17 * extract<7:0>(v6145))
  t548 = (0x18 * extract<7:0>(v6145))
  t549 = (0x19 * extract<7:0>(v6145))
  t550 = (0x1a * extract<7:0>(v6145))
  t551 = (0x1b * extract<7:0>(v6145))
  t552 = (0x1c * extract<7:0>(v6145))
  t553 = (0x1d * extract<7:0>(v6145))
  t554 = (0x1e * extract<7:0>(v6145))
  t555 = (0x1f * extract<7:0>(v6145))
  t556 = (0x20 * extract<7:0>(v6145))
  t557 = (0x21 * extract<7:0>(v6145))
  t558 = (0x22 * extract<7:0>(v6145))
  t559 = (0x23 * extract<7:0>(v6145))
  t560 = (0x24 * extract<7:0>(v6145))
  t561 = (0x25 * extract<7:0>(v6145))
  t562 = (0x26 * extract<7:0>(v6145))
  t563 = (0x27 * extract<7:0>(v6145))
  t564 = (0x28 * extract<7:0>(v6145))
  t565 = (0x29 * extract<7:0>(v6145))
  t566 = (0x2a * extract<7:0>(v6145))
  t567 = (0x2b * extract<7:0>(v6145))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18137b23f: mov rax, qword ptr [r12]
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

    // 0x18142ff22: imul rdi, r9
    rdi = v3783;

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

    // 0x18142ff5d: and sil, bl
    rsi = t127;

    // 0x18142ff60: xor r10, rdx
    r10 = t128;

    // 0x18142ff76: sete r8b
    r8 = t129;

    // 0x18142ff7a: movzx ecx, sil
    rcx = t130;

    // 0x18142ff7e: and r8d, ecx
    r8 = t131;

    // 0x18142ff81: mov r9, r8
    r9 = v3899;

    // 0x18142ff93: mov r8, r15
    r8 = v3696;

    // 0x18142ff96: xor r8, rsi
    r8 = t132;

    // 0x18142ff99: imul r8, rsi
    r8 = t133;

    // 0x18142ff9d: mov rcx, r8
    rcx = v3930;

    // 0x18142ffa0: shr rcx, 0x3c
    rcx = t134;

    // 0x18142ffa4: mov r13, r8
    r13 = v3930;

    // 0x18142ffa7: shr r13, 0x20
    r13 = t135;

    // 0x18142ffab: shr r13, cl
    r13 = t136;

    // 0x18142ffae: xor r13, r8
    r13 = t137;

    // 0x18142ffb1: imul r13, rsi
    r13 = t138;

    // 0x18142ffb5: xor r13, rdx
    r13 = t139;

    // 0x18142ffb8: add rdi, rax
    rdi = t140;

    // 0x18142ffbb: mov rax, r13
    rax = v3970;

    // 0x18142ffbe: sub rax, rdi
    rax = t141;

    // 0x18142ffcb: add r8, rax
    r8 = t142;

    // 0x18142ffce: imul r8, r9
    r8 = t143;

    // 0x18142ffe2: mov rdx, r11
    rdx = v3501;

    // 0x18142ffee: add r8, rdi
    r8 = t144;

    // 0x18142fff1: mov rax, qword ptr [rsp + 8]
    rax = v2673;

    // 0x18142fff6: mov rbp, qword ptr [rax + 0x170]
    rbp = v2411;

    // 0x181430007: mov r9, rbp
    r9 = v4051;

    // 0x18143000a: xor r9, rax
    r9 = v4053;

    // 0x181430011: mov rcx, r9
    rcx = v4064;

    // 0x181430018: mov rsi, r9
    rsi = v4064;

    // 0x18143002c: mov r11, rbp
    r11 = v4051;

    // 0x18143002f: xor r11, r10
    r11 = v4093;

    // 0x181430036: mov rcx, r11
    rcx = v4104;

    // 0x18143003d: mov rbx, r11
    rbx = v4104;

    // 0x18143005a: mov r9, r8
    r9 = v4041;

    // 0x18143005d: neg r9
    r9 = t145;

    // 0x181430068: imul r9, rax
    r9 = v4166;

    // 0x18143008b: mov r10, rbp
    r10 = v4051;

    // 0x18143008e: xor r10, rsi
    r10 = v4217;

    // 0x181430095: mov rcx, r10
    rcx = v4228;

    // 0x18143009c: mov r11, r10
    r11 = v4228;

    // 0x1814300d1: mov rdi, rbp
    rdi = v4051;

    // 0x1814300d4: xor rdi, rsi
    rdi = v4301;

    // 0x1814300db: mov rcx, rdi
    rcx = v4312;

    // 0x1814300e2: mov r11, rdi
    r11 = v4312;

    // 0x18143011a: xor rbp, rdi
    rbp = v4392;

    // 0x181430121: mov rcx, rbp
    rcx = v4401;

    // 0x181430128: mov rax, rbp
    rax = v4401;

    // 0x18143013c: sub rax, r8
    rax = t146;

    // 0x18143013f: sub rax, r9
    rax = t147;

    // 0x18143014c: mov r11, r14
    r11 = v2791;

    // 0x18143014f: xor r11, r10
    r11 = t148;

    // 0x181430152: imul r11, r10
    r11 = t149;

    // 0x181430156: mov rcx, r11
    rcx = v4475;

    // 0x181430159: shr rcx, 0x3c
    rcx = t150;

    // 0x18143015d: mov rbx, r11
    rbx = v4475;

    // 0x181430160: shr rbx, 0x20
    rbx = t151;

    // 0x181430164: shr rbx, cl
    rbx = t152;

    // 0x181430171: add rdi, rax
    rdi = t153;

    // 0x181430174: xor rbx, r11
    rbx = t154;

    // 0x181430177: imul rbx, r10
    rbx = t155;

    // 0x181430185: mov r10, r14
    r10 = v2791;

    // 0x181430188: xor r10, rax
    r10 = t156;

    // 0x18143018b: imul r10, rax
    r10 = t157;

    // 0x18143018f: mov rcx, r10
    rcx = v4536;

    // 0x181430192: shr rcx, 0x3c
    rcx = t158;

    // 0x181430196: mov r11, r10
    r11 = v4536;

    // 0x181430199: shr r11, 0x20
    r11 = t159;

    // 0x18143019d: shr r11, cl
    r11 = t160;

    // 0x1814301a0: xor r11, r10
    r11 = t161;

    // 0x1814301a3: imul r11, rax
    r11 = t162;

    // 0x1814301ab: xor r11, rbx
    r11 = t163;

    // 0x1814301bd: sete al
    rax = t164;

    // 0x1814301ca: mov r11, r14
    r11 = v2791;

    // 0x1814301cd: xor r11, r10
    r11 = t165;

    // 0x1814301d0: imul r11, r10
    r11 = t166;

    // 0x1814301d4: mov rcx, r11
    rcx = v4617;

    // 0x1814301d7: shr rcx, 0x3c
    rcx = t167;

    // 0x1814301db: mov rbp, r11
    rbp = v4617;

    // 0x1814301de: shr rbp, 0x20
    rbp = t168;

    // 0x1814301e2: shr rbp, cl
    rbp = t169;

    // 0x1814301e5: and eax, r12d
    rax = t170;

    // 0x1814301e8: xor rbp, r11
    rbp = t171;

    // 0x1814301eb: imul rbp, r10
    rbp = t172;

    // 0x1814301ef: xor rbp, rbx
    rbp = t173;

    // 0x181430201: sete dl
    rdx = t174;

    // 0x18143020e: mov r11, r14
    r11 = v2791;

    // 0x181430211: xor r11, r10
    r11 = t175;

    // 0x181430214: imul r11, r10
    r11 = t176;

    // 0x181430218: mov rcx, r11
    rcx = v4702;

    // 0x18143021b: shr rcx, 0x3c
    rcx = t177;

    // 0x18143021f: mov rbp, r11
    rbp = v4702;

    // 0x181430222: shr rbp, 0x20
    rbp = t178;

    // 0x181430226: shr rbp, cl
    rbp = t179;

    // 0x181430229: xor rbp, r11
    rbp = t180;

    // 0x18143022c: imul rbp, r10
    rbp = t181;

    // 0x181430230: xor rbp, rbx
    rbp = t182;

    // 0x181430243: sete r10b
    r10 = t183;

    // 0x181430247: and r10d, edx
    r10 = t184;

    // 0x18143024a: and r10d, eax
    r10 = t185;

    // 0x181430257: mov rdx, r14
    rdx = v2791;

    // 0x18143025a: xor rdx, rax
    rdx = t186;

    // 0x18143025d: imul rdx, rax
    rdx = t187;

    // 0x181430261: mov rcx, rdx
    rcx = v4795;

    // 0x181430264: shr rcx, 0x3c
    rcx = t188;

    // 0x181430268: mov r11, rdx
    r11 = v4795;

    // 0x18143026b: shr r11, 0x20
    r11 = t189;

    // 0x18143026f: shr r11, cl
    r11 = t190;

    // 0x181430272: xor r11, rdx
    r11 = t191;

    // 0x181430275: imul r11, rax
    r11 = t192;

    // 0x181430279: xor r11, rbx
    r11 = t193;

    // 0x18143027c: sub r11, r8
    r11 = t194;

    // 0x18143027f: sub r11, r9
    r11 = t195;

    // 0x181430282: sub r11, rdi
    r11 = v4850;

    // 0x18143028f: add rdx, r11
    rdx = t196;

    // 0x181430292: mov r12, qword ptr [rsp + 8]
    r12 = v2673;

    // 0x181430297: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814302a0: add r8, rax
    r8 = t197;

    // 0x1814302a3: add r8, r9
    r8 = t198;

    // 0x1814302a6: add r8, rdi
    r8 = v4899;

    // 0x1814302b3: mov r11, r14
    r11 = v2791;

    // 0x1814302b6: xor r11, r9
    r11 = t199;

    // 0x1814302b9: imul r11, r9
    r11 = t200;

    // 0x1814302bd: mov rcx, r11
    rcx = v4926;

    // 0x1814302c0: shr rcx, 0x3c
    rcx = t201;

    // 0x1814302c4: mov rax, r11
    rax = v4926;

    // 0x1814302c7: shr rax, 0x20
    rax = t202;

    // 0x1814302cb: shr rax, cl
    rax = t203;

    // 0x1814302d8: add rbx, r8
    rbx = t204;

    // 0x1814302e5: xor r14, r8
    r14 = t205;

    // 0x1814302e8: imul r14, r8
    r14 = t206;

    // 0x1814302ec: mov rcx, r14
    rcx = v4974;

    // 0x1814302ef: shr rcx, 0x3c
    rcx = t207;

    // 0x1814302f3: mov rdi, r14
    rdi = v4974;

    // 0x1814302f6: shr rdi, 0x20
    rdi = t208;

    // 0x1814302fa: shr rdi, cl
    rdi = t209;

    // 0x1814302fd: xor rax, r11
    rax = t210;

    // 0x181430300: imul rax, r9
    rax = t211;

    // 0x181430304: xor rdi, r14
    rdi = t212;

    // 0x181430307: imul rdi, r8
    rdi = t213;

    // 0x18143030b: mov ecx, eax
    rcx = t214;

    // 0x18143030d: xor ecx, edi
    rcx = t215;

    // 0x18143030f: xor rdi, rax
    rdi = t216;

    // 0x18143031c: xor rax, rdi
    rax = t217;

    // 0x181430329: add r11, rax
    r11 = t218;

    // 0x18143032c: imul rdx, r10
    rdx = t219;

    // 0x181430330: xor cl, 0x77
    rcx = t220;

    // 0x181430333: add cl, 0x6b
    rcx = t221;

    // 0x181430336: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181430343: xor r11, rax
    r11 = t222;

    // 0x181430346: shr r11, cl
    r11 = t223;

    // 0x181430349: add rbx, rdx
    rbx = t224;

    // 0x18143034c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181430351: sub rax, r11
    rax = t225;

    // 0x18143035c: sete cl
    rcx = t226;

    // 0x18143035f: mov rdx, qword ptr [rsp + 0x58]
    rdx = v3390;

    // 0x181430364: and edx, ecx
    rdx = t227;

    // 0x181430366: mov r14, qword ptr [rsp + 0x50]
    r14 = v3075;

    // 0x18143036b: or r14, r15
    r14 = v5153;

    // 0x18143036e: or r14, qword ptr [rsp + 0x70]
    r14 = t228;

    // 0x181430373: or r14, qword ptr [rsp]
    r14 = t229;

    // 0x181430377: mov r8, qword ptr [rsp + 0x38]
    r8 = v3763;

    // 0x18143037c: or r8, qword ptr [rsp + 0x10]
    r8 = t230;

    // 0x181430381: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4174;

    // 0x181430386: or rdx, rsi
    rdx = t231;

    // 0x181430389: or rdx, r8
    rdx = t232;

    // 0x18143038c: or r14, rdx
    r14 = t233;

    // 0x18143038f: or r14, r10
    r14 = t234;

    // 0x181430392: imul r14, rax
    r14 = t235;

    // 0x181430396: add r14, r11
    r14 = t236;

    // 0x181430399: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1814303a2: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x1814303a7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1814303c0: mov r9, qword ptr [rsp + 0x68]
    r9 = v2833;

    // 0x1814303c5: sub rdx, r9
    rdx = t237;

    // 0x1814303d2: add r14, rdx
    r14 = t238;

    // 0x1814303df: xor rdx, rdi
    rdx = t239;

    // 0x1814303e2: add r14, rdx
    r14 = t240;

    // 0x1814303e5: mov rbp, qword ptr [rsp + 0x60]
    rbp = v3533;

    // 0x1814303ea: imul r14, rbp
    r14 = t241;

    // 0x1814303ee: sub r11, r9
    r11 = t242;

    // 0x1814303f1: sub r11, r14
    r11 = t243;

    // 0x1814303f4: mov rdx, r11
    rdx = v5319;

    // 0x1814303f7: imul rdx, r8
    rdx = t244;

    // 0x1814303fb: add r14, rdx
    r14 = t245;

    // 0x1814303fe: sub r11, rdx
    r11 = t246;

    // 0x181430401: add r9, r14
    r9 = t247;

    // 0x181430404: neg r14
    r14 = t248;

    // 0x181430407: mov rdx, r14
    rdx = v5357;

    // 0x18143040a: imul rdx, rsi
    rdx = v5365;

    // 0x18143040e: mov rax, rsi
    rax = v5185;

    // 0x181430411: add r9, rdx
    r9 = t249;

    // 0x181430414: sub r11, rdx
    r11 = t250;

    // 0x181430417: sub r14, rdx
    r14 = t251;

    // 0x18143041e: add r9, r11
    r9 = v5373;

    // 0x181430421: sub r14, r11
    r14 = v5389;

    // 0x181430424: imul r14, r10
    r14 = t252;

    // 0x181430428: add r14, r9
    r14 = t253;

    // 0x18143043a: xor rdx, rdi
    rdx = t254;

    // 0x181430447: add r9, rdx
    r9 = t255;

    // 0x181430454: xor rdx, rdi
    rdx = t256;

    // 0x181430461: add rdi, rdx
    rdi = t257;

    // 0x181430464: mov edx, dword ptr [rsp + 0x18]
    rdx = t258;

    // 0x181430468: xor rdi, rdx
    rdi = t259;

    // 0x18143046b: and rdi, r9
    rdi = t260;

    // 0x18143046e: sub rdi, rcx
    rdi = t261;

    // 0x181430471: imul rdi, rbp
    rdi = t262;

    // 0x181430475: mov rsi, qword ptr [rsp + 0x30]
    rsi = v3696;

    // 0x18143047a: sub rsi, rcx
    rsi = t263;

    // 0x18143047d: sub rsi, rdi
    rsi = t264;

    // 0x181430480: mov rdx, rsi
    rdx = v5517;

    // 0x181430483: imul rdx, r8
    rdx = t265;

    // 0x181430487: add rdi, rdx
    rdi = t266;

    // 0x18143048a: sub rsi, rdx
    rsi = t267;

    // 0x18143048d: add rcx, rdi
    rcx = t268;

    // 0x181430490: neg rdi
    rdi = t269;

    // 0x181430493: mov rdx, rdi
    rdx = v5555;

    // 0x181430496: mov r9, rax
    r9 = v5371;

    // 0x181430499: imul rdx, rax
    rdx = v5563;

    // 0x18143049d: add rcx, rdx
    rcx = t270;

    // 0x1814304a0: sub rsi, rdx
    rsi = t271;

    // 0x1814304a3: sub rdi, rdx
    rdi = t272;

    // 0x1814304aa: add rcx, rsi
    rcx = v5571;

    // 0x1814304ad: sub rdi, rsi
    rdi = v5587;

    // 0x1814304b0: imul rdi, r10
    rdi = t273;

    // 0x1814304b4: add rdi, rcx
    rdi = t274;

    // 0x1814304ed: add rcx, r13
    rcx = t275;

    // 0x1814304f0: imul rcx, qword ptr [rsp + 0x10]
    rcx = t276;

    // 0x1814304f6: mov rax, qword ptr [rsp + 0x20]
    rax = v4878;

    // 0x1814304fb: mov rsi, qword ptr [rsp]
    rsi = v5227;

    // 0x18143050f: add rdx, rcx
    rdx = t277;

    // 0x181430524: imul rcx, rbp
    rcx = t278;

    // 0x181430532: imul rdx, rbp
    rdx = t279;

    // 0x181430540: add rdi, rdx
    rdi = t280;

    // 0x181430543: imul rdi, r8
    rdi = t281;

    // 0x181430547: or r15, r9
    r15 = v5565;

    // 0x18143054a: sub rdx, rdi
    rdx = t282;

    // 0x18143054d: imul r15, rdx
    r15 = v5756;

    // 0x181430551: sub rdx, r15
    rdx = t283;

    // 0x18143055e: add r8, rdx
    r8 = t284;

    // 0x181430561: imul r8, r10
    r8 = t285;

    // 0x181430565: add rcx, rsi
    rcx = t286;

    // 0x181430568: add rcx, rdi
    rcx = t287;

    // 0x18143056b: add rcx, r15
    rcx = t288;

    // 0x18143056e: add rcx, r8
    rcx = t289;

    // 0x18143057b: add rax, rcx
    rax = t290;

    // 0x18143057e: add rax, rbx
    rax = t291;

    // 0x181430585: pop rbp
    rbp = v2057;

    // 0x1803d3c1c: mov rsp, r12
    rsp = v4876;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5219;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5421;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5619;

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

    // 0x1801987f6: mov rdi, rcx
    rdi = v5880;

    // 0x180198803: mov r8, rcx
    r8 = v5880;

    // 0x180198806: imul r8, rax
    r8 = t292;

    // 0x18019880a: mov r14, r8
    r14 = v6018;

    // 0x18019880d: shr r14, 0x20
    r14 = t293;

    // 0x180198811: mov rcx, r8
    rcx = v6018;

    // 0x180198814: shr rcx, 0x3c
    rcx = t294;

    // 0x180198818: shr r14, cl
    r14 = t295;

    // 0x18019881b: mov rsi, rdx
    rsi = v5882;

    // 0x18019881e: xor r14, r8
    r14 = t296;

    // 0x180198821: imul r14, rax
    r14 = t297;

    // 0x180198825: xor r14, rdi
    r14 = t298;

    // 0x180198832: imul rax, r14
    rax = t299;

    // 0x18019883d: neg rax
    rax = t300;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t301;

    // 0x180198859: neg rax
    rax = t302;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t303;

    // 0x180198875: neg rax
    rax = t304;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t305;

    // 0x180198894: xor r8, rdi
    r8 = t306;

    // 0x180198897: xor r8, rax
    r8 = t307;

    // 0x1801988a4: imul rax, r14
    rax = t308;

    // 0x1801988af: sub r9, rax
    r9 = t309;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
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
    *(uint8_t*)0x7fff001fee7f = t317;
    *(uint8_t*)0x7fff001fee7e = t318;
    *(uint8_t*)0x7fff001fee7d = t319;
    *(uint8_t*)0x7fff001fee7c = t320;
    *(uint8_t*)0x7fff001fee7b = t321;
    *(uint8_t*)0x7fff001fee7a = t322;
    *(uint8_t*)0x7fff001fee79 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001feebf = t331;
    *(uint8_t*)0x7fff001feebe = t332;
    *(uint8_t*)0x7fff001feebd = t333;
    *(uint8_t*)0x7fff001feebc = t334;
    *(uint8_t*)0x7fff001feebb = t335;
    *(uint8_t*)0x7fff001feeba = t336;
    *(uint8_t*)0x7fff001feeb9 = t337;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t338;
    *(uint8_t*)0x7fff001feec6 = t339;
    *(uint8_t*)0x7fff001feec5 = t340;
    *(uint8_t*)0x7fff001feec4 = t341;
    *(uint8_t*)0x7fff001feec3 = t342;
    *(uint8_t*)0x7fff001feec2 = t343;
    *(uint8_t*)0x7fff001feec1 = t344;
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
    *(uint8_t*)0x7fff001feee7 = t345;
    *(uint8_t*)0x7fff001feee6 = t346;
    *(uint8_t*)0x7fff001feee5 = t347;
    *(uint8_t*)0x7fff001feee4 = t348;
    *(uint8_t*)0x7fff001feee3 = t349;
    *(uint8_t*)0x7fff001feee2 = t350;
    *(uint8_t*)0x7fff001feee1 = t351;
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
    *(uint8_t*)0x7fff001feeff = t352;
    *(uint8_t*)0x7fff001feefe = t353;
    *(uint8_t*)0x7fff001feefd = t354;
    *(uint8_t*)0x7fff001feefc = t355;
    *(uint8_t*)0x7fff001feefb = t356;
    *(uint8_t*)0x7fff001feefa = t357;
    *(uint8_t*)0x7fff001feef9 = t358;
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
    *(uint8_t*)0x7fff001fef0f = t359;
    *(uint8_t*)0x7fff001fef0e = t360;
    *(uint8_t*)0x7fff001fef0d = t361;
    *(uint8_t*)0x7fff001fef0c = t362;
    *(uint8_t*)0x7fff001fef0b = t363;
    *(uint8_t*)0x7fff001fef0a = t364;
    *(uint8_t*)0x7fff001fef09 = t365;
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
    *(uint8_t*)0x7fff001fef37 = t366;
    *(uint8_t*)0x7fff001fef36 = t367;
    *(uint8_t*)0x7fff001fef35 = t368;
    *(uint8_t*)0x7fff001fef34 = t369;
    *(uint8_t*)0x7fff001fef33 = t370;
    *(uint8_t*)0x7fff001fef32 = t371;
    *(uint8_t*)0x7fff001fef31 = t372;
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
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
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
    *(uint8_t*)0x7fff001fef7f = t380;
    *(uint8_t*)0x7fff001fef7e = t381;
    *(uint8_t*)0x7fff001fef7d = t382;
    *(uint8_t*)0x7fff001fef7c = t383;
    *(uint8_t*)0x7fff001fef7b = t384;
    *(uint8_t*)0x7fff001fef7a = t385;
    *(uint8_t*)0x7fff001fef79 = t386;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t387;
    *(uint8_t*)0x7fff001fefbe = t388;
    *(uint8_t*)0x7fff001fefbd = t389;
    *(uint8_t*)0x7fff001fefbc = t390;
    *(uint8_t*)0x7fff001fefbb = t391;
    *(uint8_t*)0x7fff001fefba = t392;
    *(uint8_t*)0x7fff001fefb9 = t393;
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

    // 0x1803eb9bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18137b250: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18137b261: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18142fbd0: push rbp
    *(uint8_t*)0x7fff001fee37 = t387;
    *(uint8_t*)0x7fff001fee36 = t388;
    *(uint8_t*)0x7fff001fee35 = t389;
    *(uint8_t*)0x7fff001fee34 = t390;
    *(uint8_t*)0x7fff001fee33 = t391;
    *(uint8_t*)0x7fff001fee32 = t392;
    *(uint8_t*)0x7fff001fee31 = t393;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142fbd5: movzx r14d, byte ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t394;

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
    *(bytes<0>*)<sym> = t395;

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
    *(uint8_t*)0x7fff001fee27 = t396;
    *(uint8_t*)0x7fff001fee26 = t397;
    *(uint8_t*)0x7fff001fee25 = t398;
    *(uint8_t*)0x7fff001fee24 = t399;
    *(uint8_t*)0x7fff001fee23 = t400;
    *(uint8_t*)0x7fff001fee22 = t401;
    *(uint8_t*)0x7fff001fee21 = t402;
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
    *(uint8_t*)0x7fff001fee07 = t403;
    *(uint8_t*)0x7fff001fee06 = t404;
    *(uint8_t*)0x7fff001fee05 = t405;
    *(uint8_t*)0x7fff001fee04 = t406;
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x18142fe41: movzx ecx, dl
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x18142fe44: and r13d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x18142fe47: mov qword ptr [rsp + 0x60], r13
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v3533;

    // 0x18142fe5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x83895d59f61749ce;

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
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v3696;

    // 0x18142ff6d: cmp r10, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x18142ff7a: movzx ecx, sil
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x18142ff7e: and r8d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x18142ff84: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fedcf = t431;
    *(uint8_t*)0x7fff001fedce = t432;
    *(uint8_t*)0x7fff001fedcd = t433;
    *(uint8_t*)0x7fff001fedcc = t434;
    *(uint8_t*)0x7fff001fedcb = t435;
    *(uint8_t*)0x7fff001fedca = t436;
    *(uint8_t*)0x7fff001fedc9 = t437;
    *(uint64_t*)0x7fff001fedc8 = v3899;

    // 0x18142ffdf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1a279095f3784904;

    // 0x18142ffe5: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fedff = 0xf4;
    *(uint8_t*)0x7fff001fedfe = 0x3;
    *(uint8_t*)0x7fff001fedfd = 0x83;
    *(uint8_t*)0x7fff001fedfc = 0x49;
    *(uint8_t*)0x7fff001fedfb = 0xac;
    *(uint8_t*)0x7fff001fedfa = 0x34;
    *(uint8_t*)0x7fff001fedf9 = 0x98;
    *(uint64_t*)0x7fff001fedf8 = v3501;

    // 0x181430063: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4174;

    // 0x18143007b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbeb4522c1bfa5818;

    // 0x1814300c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1dcefdb9b62c291f;

    // 0x181430103: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d61fc68507fc28c;

    // 0x1814301ba: cmp r11, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x1814301e5: and eax, r12d
    *(bytes<0>*)<sym> = t439;

    // 0x1814301fe: cmp rbp, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x181430240: cmp rbp, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x181430247: and r10d, edx
    *(bytes<0>*)<sym> = t442;

    // 0x18143024a: and r10d, eax
    *(bytes<0>*)<sym> = t443;

    // 0x18143029b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001feddf = 0x13;
    *(uint8_t*)0x7fff001fedde = 0xc7;
    *(uint8_t*)0x7fff001feddd = 0x5e;
    *(uint8_t*)0x7fff001feddc = 0xc5;
    *(uint8_t*)0x7fff001feddb = 0xc9;
    *(uint8_t*)0x7fff001fedda = 0x9b;
    *(uint8_t*)0x7fff001fedd9 = 0x40;
    *(uint64_t*)0x7fff001fedd8 = v4878;

    // 0x18143030b: mov ecx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x18143030d: xor ecx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x18143033e: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fedd7 = t446;
    *(uint8_t*)0x7fff001fedd6 = t447;
    *(uint8_t*)0x7fff001fedd5 = t448;
    *(uint8_t*)0x7fff001fedd4 = t449;
    *(uint8_t*)0x7fff001fedd3 = t450;
    *(uint8_t*)0x7fff001fedd2 = t451;
    *(uint8_t*)0x7fff001fedd1 = t452;
    *(uint64_t*)0x7fff001fedd0 = v5081;

    // 0x181430356: cmp qword ptr [rsp + 0x48], 0
    *(bytes<0>*)<sym> = v3483;

    // 0x181430364: and edx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x18143039e: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v5227;

    // 0x1814303b7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v5108;

    // 0x1814303bb: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t461;
    *(uint8_t*)0x7fff001fee7e = t462;
    *(uint8_t*)0x7fff001fee7d = t463;
    *(uint8_t*)0x7fff001fee7c = t464;
    *(uint8_t*)0x7fff001fee7b = t465;
    *(uint8_t*)0x7fff001fee7a = t466;
    *(uint8_t*)0x7fff001fee79 = t467;
    *(uint64_t*)0x7fff001fee78 = v5219;

    // 0x18143042b: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v5421;

    // 0x181430464: mov edx, dword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t475;

    // 0x1814304b7: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v5619;

    // 0x1814304db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5649;

    // 0x181430512: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t483;
    *(uint8_t*)0x7fff001fefe6 = t484;
    *(uint8_t*)0x7fff001fefe5 = t485;
    *(uint8_t*)0x7fff001fefe4 = t486;
    *(uint8_t*)0x7fff001fefe3 = t487;
    *(uint8_t*)0x7fff001fefe2 = t488;
    *(uint8_t*)0x7fff001fefe1 = t489;
    *(uint64_t*)0x7fff001fefe0 = v5704;

    // 0x1803d3c1f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1803d3c24;

    // 0x1803d3c2c: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x1803d3c31;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v5888;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefec = t500;
    *(uint8_t*)0x7fff001fefeb = t501;
    *(uint8_t*)0x7fff001fefea = t502;
    *(uint8_t*)0x7fff001fefe9 = t503;
    *(uint64_t*)0x7fff001fefe8 = v5892;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t504;
    *(uint8_t*)0x7fff001fefe6 = t505;
    *(uint8_t*)0x7fff001fefe5 = t506;
    *(uint8_t*)0x7fff001fefe4 = t507;
    *(uint8_t*)0x7fff001fefe3 = t508;
    *(uint8_t*)0x7fff001fefe2 = t509;
    *(uint8_t*)0x7fff001fefe1 = t510;
    *(uint64_t*)0x7fff001fefe0 = v5908;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v5866;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t518;
    *(uint8_t*)0x7fff001fefd6 = t519;
    *(uint8_t*)0x7fff001fefd5 = t520;
    *(uint8_t*)0x7fff001fefd4 = t521;
    *(uint8_t*)0x7fff001fefd3 = t522;
    *(uint8_t*)0x7fff001fefd2 = t523;
    *(uint8_t*)0x7fff001fefd1 = t524;
    *(uint64_t*)0x7fff001fefd0 = v5900;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8d302f593a2b2523: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8d302f593a2b2525: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;
```
