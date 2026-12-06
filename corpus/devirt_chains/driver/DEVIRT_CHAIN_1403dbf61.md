# Devirtualized pseudocode — chain driver_1403dbf61

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dbf61` |
| seed | `0xd777adcbd0da6faa` |
| insns_emulated | `3567` |
| expected_insns | `998` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 928 |
| raw mem_writes | 6314 |
| stmts after lifting | 2312 |
| constant-only writes before fold | 1040 |
| constant-only writes after fold  | 1040 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 507 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xb473ee7ac7c8ba93
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce2b
```

## CSE common sub-expressions

```
    t1 = (v3027 ^ v3025)
    t2 = (v3031 * v3025)
    t3 = (v3042 >> 0x3c)
    t4 = (v3051 >> 0x20)
    t5 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
    t6 = (v3060 ^ v3038)
    t7 = (v3067 * v3025)
    t8 = (v3082 ^ v3080)
    t9 = (v3084 * v3080)
   t10 = (v3095 >> 0x3c)
   t11 = (v3104 >> 0x20)
   t12 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t13 = (v3113 ^ v3091)
   t14 = (v3120 * v3080)
   t15 = (v3127 ^ v3078)
   t16 = (v3142 ^ v3140)
   t17 = (v3157 * v3140)
   t18 = (v3168 >> 0x3c)
   t19 = (v3177 >> 0x20)
   t20 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t21 = (v3193 ^ v3131)
   t22 = (v3186 ^ v3164)
   t23 = (v3202 * v3140)
   t24 = (v3209 ^ v3138)
   t25 = (v3231 ^ v3213)
   t26 = (v3233 | v3195)
   t27 = (v3249 ^ v3247)
   t28 = (v3251 * v3247)
   t29 = (v3262 >> 0x3c)
   t30 = (v3271 >> 0x20)
   t31 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t32 = (v3280 ^ v3258)
   t33 = (v3287 * v3247)
   t34 = (v3294 ^ v3138)
   t35 = (v3305 ^ v3298)
   t36 = (v3307 | v3240)
   t37 = concat(0x0, ((v3339 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3345)
   t39 = (v3368 ^ v3366)
   t40 = (v3372 * v3366)
   t41 = (v3383 >> 0x3c)
   t42 = (v3392 >> 0x20)
   t43 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t44 = (v3401 ^ v3379)
   t45 = (v3417 ^ v3415)
   t46 = (v3419 * v3415)
   t47 = (v3430 >> 0x3c)
   t48 = (v3439 >> 0x20)
   t49 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t50 = (v3408 * v3366)
   t51 = (v3448 ^ v3426)
   t52 = (v3459 * v3415)
   t53 = (v3455 ^ v3466)
   t54 = (v3477 ^ v3470)
   t55 = concat(0x0, ((v3491 == 0) ? 0x1 : 0x0))
   t56 = (v3508 ^ v3506)
   t57 = (v3521 * v3506)
   t58 = (v3532 >> 0x3c)
   t59 = (v3541 >> 0x20)
   t60 = (v3543 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t61 = (v3550 ^ v3528)
   t62 = (v3557 * v3506)
   t63 = (v3564 ^ v3466)
   t64 = (v3586 ^ v3568)
   t65 = concat(0x0, ((v3600 == 0) ? 0x1 : 0x0))
   t66 = (v3617 ^ v3615)
   t67 = (v3619 * v3615)
   t68 = (v3630 >> 0x3c)
   t69 = (v3639 >> 0x20)
   t70 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t71 = (v3648 ^ v3626)
   t72 = (v3655 * v3615)
   t73 = (v3662 ^ v3466)
   t74 = (v3673 ^ v3666)
   t75 = concat(0x0, ((v3687 == 0) ? 0x1 : 0x0))
   t76 = (v3706 ^ v3704)
   t77 = (v3708 * v3704)
   t78 = (v3719 >> 0x3c)
   t79 = (v3728 >> 0x20)
   t80 = (v3730 >> (zext<64>(extract<7:0>(v3721)) & 0x3f))
   t81 = (v3746 ^ v3744)
   t82 = (v3748 * v3744)
   t83 = (v3759 >> 0x3c)
   t84 = (v3768 >> 0x20)
   t85 = (v3770 >> (zext<64>(extract<7:0>(v3761)) & 0x3f))
   t86 = (v3737 ^ v3715)
   t87 = (v3784 * v3704)
   t88 = (v3777 ^ v3755)
   t89 = (v3795 * v3744)
   t90 = (v3791 ^ v3802)
   t91 = (v3813 ^ v3806)
   t92 = (v3824 ^ v3822)
   t93 = (v3837 * v3822)
   t94 = (v3848 >> 0x3c)
   t95 = (v3857 >> 0x20)
   t96 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t97 = (v3866 ^ v3844)
   t98 = (v3873 * v3822)
   t99 = (v3880 ^ v3802)
  t100 = (v3904 ^ v3884)
  t101 = (v3702 ^ v3913)
  t102 = (v3915 * v3913)
  t103 = (v3926 >> 0x3c)
  t104 = (v3935 >> 0x20)
  t105 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
  t106 = (v3906 | v3815)
  t107 = (v3944 ^ v3922)
  t108 = (v3958 * v3913)
  t109 = (v3965 ^ v3891)
  t110 = (v3976 ^ v3969)
  t111 = (v3978 | v3951)
  t112 = concat(0x0, ((v4010 == 1) ? 0x1 : 0x0))
  t113 = (v3613 | v3700)
  t114 = (v3504 | v4014)
  t115 = zext<?>(v4028)
  t116 = (v4062 | v4049)
  t117 = (v4082 | v4064)
  t118 = (v4096 * v4089)
  t119 = (v4102 + v4098)
  t120 = (v4487 & v4452)
  t121 = (v4474 >> 0x18)
  t122 = (v4496 & v4452)
  t123 = (v4524 | v3316)
  t124 = (v4546 * v4544)
  t125 = (v4576 * v4544)
  t126 = (v4584 * v4582)
  t127 = (v4578 + v4586)
  t128 = (v4620 + v4601)
  t129 = (v4112 * v2057)
  t130 = (v5118 >> 0x30)
  t131 = (v5485 ^ v5481)
  t132 = (v5487 * v5481)
  t133 = (v5498 >> 0x3c)
  t134 = (v5507 >> 0x20)
  t135 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
  t136 = (v5525 ^ v5523)
  t137 = (v5527 * v5523)
  t138 = (v5538 >> 0x3c)
  t139 = (v5547 >> 0x20)
  t140 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
  t141 = (v5516 ^ v5494)
  t142 = (v5563 * v5481)
  t143 = (v5556 ^ v5534)
  t144 = (v5574 * v5523)
  t145 = (v5581 ^ v5570)
  t146 = (v5592 + v5585)
  t147 = (v5604 ^ v5602)
  t148 = (v5606 * v5602)
  t149 = (v5617 >> 0x3c)
  t150 = (v5626 >> 0x20)
  t151 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
  t152 = (v5635 ^ v5613)
  t153 = (v5642 * v5602)
  t154 = (v5649 ^ v5570)
  t155 = (v5660 ^ v5653)
  t156 = (v5671 ^ v5669)
  t157 = (v5673 * v5669)
  t158 = (v5684 >> 0x3c)
  t159 = (v5693 >> 0x20)
  t160 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
  t161 = (v5702 ^ v5680)
  t162 = (v5709 * v5669)
  t163 = (v5716 ^ v5570)
  t164 = (v5727 ^ v5720)
  t165 = (v5729 | v5662)
  t166 = concat(0x0, ((v5748 == 1) ? 0x1 : 0x0))
  t167 = (v5754 ^ v5752)
  t168 = (v5756 * v5752)
  t169 = (v5767 >> 0x3c)
  t170 = (v5776 >> 0x20)
  t171 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t172 = (v5785 ^ v5763)
  t173 = (v5807 * v5752)
  t174 = (v5814 ^ v5570)
  t175 = concat(0x0, ((v5840 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5844)
  t177 = (v5845 * v5594)
  t178 = (v5858 ^ v5856)
  t179 = (v5860 * v5856)
  t180 = (v5871 >> 0x3c)
  t181 = (v5880 >> 0x20)
  t182 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t183 = (v5889 ^ v5867)
  t184 = (v5896 * v5856)
  t185 = (v5903 ^ v3138)
  t186 = (v5925 - v5852)
  t187 = (v5852 + v5935)
  t188 = (v5941 - v5939)
  t189 = (v5951 + v5943)
  t190 = (v5961 | v3486)
  t191 = (v5953 * v3346)
  t192 = (v5939 + v5970)
  t193 = (v5993 - v5985)
  t194 = (v5963 | v3682)
  t195 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6031)
  t197 = (v6056 ^ v6052)
  t198 = (v6058 * v6052)
  t199 = (v6069 >> 0x3c)
  t200 = (v6078 >> 0x20)
  t201 = (v6080 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
  t202 = (v6087 ^ v6065)
  t203 = (v6094 * v6052)
  t204 = (v6101 ^ v3466)
  t205 = (v5970 + v5935)
  t206 = (v6105 - v5852)
  t207 = (v6139 - v6112)
  t208 = (v6141 - v6016)
  t209 = (v6159 ^ v6157)
  t210 = (v6161 * v6157)
  t211 = (v6172 >> 0x3c)
  t212 = (v6181 >> 0x20)
  t213 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
  t214 = (v6197 + v6149)
  t215 = (v6199 * v6039)
  t216 = (v6016 + v6207)
  t217 = (v6213 - v5985)
  t218 = (v6215 - v6211)
  t219 = (v6190 ^ v6168)
  t220 = (v6231 * v6157)
  t221 = (v6238 ^ v3802)
  t222 = (v6242 - v5985)
  t223 = (v6249 - v6016)
  t224 = (v6257 - v6207)
  t225 = (v6265 - v6273)
  t226 = (v6285 + v6277)
  t227 = (v6295 + v5852)
  t228 = (v6112 + v6297)
  t229 = (v6316 + v6211)
  t230 = (v6324 + v6273)
  t231 = (v6340 + v6332)
  t232 = (v6287 * v6350)
  t233 = (v6342 + v6352)
  t234 = (v6377 * v4544)
  t235 = (v6390 * v6392)
  t236 = (v6394 + v6388)
  t237 = zext<?>(v6408)
  t238 = zext<?>(v6411)
  t239 = zext<?>(v6419)
  t240 = zext<?>(v6428)
  t241 = zext<?>(v6433)
  t242 = zext<?>(v6441)
  t243 = zext<?>(v6450)
  t244 = zext<?>(v6459)
  t245 = zext<?>(v6468)
  t246 = (v6476 >> 0x19)
  t247 = (v6485 >> 0x18)
  t248 = zext<?>(v6494)
  t249 = concat(0x0, ((v6511 == 1) ? 0x1 : 0x0))
  t250 = concat(0x0, (((~(v6528) & ~(v6532)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6536)
  t252 = zext<?>(v6547)
  t253 = zext<?>(v6552)
  t254 = zext<?>(v6560)
  t255 = zext<?>(v6569)
  t256 = zext<?>(v6578)
  t257 = (v6570 << 0x19)
  t258 = (v6469 | v6586)
  t259 = (v6600 >> 0x32)
  t260 = (v6054 >> 0x31)
  t261 = zext<?>(v6616)
  t262 = concat(0x0, ((v6636 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v6640)
  t264 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v6665)
  t266 = concat(0x0, (((~(v6682) & ~(v6686)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6707)
  t268 = zext<?>(v6715)
  t269 = concat(0x0, ((v6736 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v6740)
  t271 = zext<?>(v6748)
  t272 = zext<?>(v6756)
  t273 = zext<?>(v6764)
  t274 = zext<?>(v6773)
  t275 = (v6782 & v6593)
  t276 = zext<?>(v6791)
  t277 = (v6792 << 0x32)
  t278 = (v6784 | v6800)
  t279 = (v6825 * v6827)
  t280 = (v6833 + v6807)
  t281 = (v6847 - v6843)
  t282 = (v6849 + v6829)
  t283 = (v6865 * v6032)
  t284 = (v6871 - v6867)
  t285 = (v6873 - v6843)
  t286 = (v6843 + v6398)
  t287 = (v6857 - v6867)
  t288 = (v6889 + v6867)
  t289 = (v6897 - v6915)
  t290 = (v6905 + v6915)
  t291 = (v6919 * v6350)
  t292 = (v6927 + v6935)
  t293 = (v6973 + v3029)
  t294 = (v7007 * v7009)
  t295 = (v7015 + v7011)
  t296 = (v7031 + v7023)
  t297 = (v7050 - v5852)
  t298 = (v7066 + v7058)
  t299 = (v7068 * v7076)
  t300 = (v7082 * v7076)
  t301 = (v7090 * v7076)
  t302 = (v7076 * v7009)
  t303 = (v7113 * v7117)
  t304 = (v7125 * v7009)
  t305 = (v7033 + v7121)
  t306 = (v7009 * v7005)
  t307 = (v7139 + v7121)
  t308 = (v7184 | v7186)
  t309 = (v7199 | v7217)
  t310 = (v7219 | v7188)
  t311 = (v7143 - v7233)
  t312 = (v7248 * v7188)
  t313 = (v7267 * v7260)
  t314 = (v7269 + v7273)
  t315 = (v7296 * v7260)
  t316 = (v7298 + v7273)
  t317 = (v7321 * v7226)
  t318 = (v7327 + v7323)
  t319 = (v7329 * v2792)
  t320 = (v7119 * v7352)
  t321 = (v7354 + v7127)
  t322 = (v7358 + v7233)
  t323 = (v7256 + v7366)
  t324 = (v7403 | v7186)
  t325 = (v7405 | v7217)
  t326 = (v7491 * v7499)
  t327 = (v7501 + v7483)
  t328 = (v7533 - v7535)
  t329 = (v7526 * v7537)
  t330 = (v7155 - v7535)
  t331 = (v7549 - v7545)
  t332 = (v7565 + v7557)
  t333 = (v7535 + v7545)
  t334 = (v7537 - v7545)
  t335 = (v7575 + v7591)
  t336 = (v7583 - v7591)
  t337 = (v7603 * v7499)
  t338 = (v7611 + v7595)
  t339 = (v7649 * v7260)
  t340 = (v7682 - v7078)
  t341 = (v7692 + v7684)
  t342 = (v7078 + v6297)
  t343 = (v7710 + v7702)
  t344 = (v7694 * v7186)
  t345 = (v7712 + v7720)
  t346 = (v7743 + v5907)
  t347 = (v7745 * v7217)
  t348 = (v7771 + v7753)
  t349 = (v7798 + v7800)
  t350 = (v7800 - v7810)
  t351 = (v7822 + v7814)
  t352 = (v7824 * v7186)
  t353 = (v7814 - v7832)
  t354 = (v7844 + v7836)
  t355 = (v7836 - v7854)
  t356 = (v7866 + v7858)
  t357 = (v7868 * v7499)
  t358 = (v7084 + v7757)
  t359 = (v7880 + v7810)
  t360 = (v7888 + v7832)
  t361 = (v7896 + v7854)
  t362 = (v7904 + v7876)
  t363 = (v7920 + v7912)
  t364 = (v7922 + v6356)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v3029)
  t450 = extract<55:48>(v3029)
  t451 = extract<47:40>(v3029)
  t452 = extract<39:32>(v3029)
  t453 = extract<31:24>(v3029)
  t454 = extract<23:16>(v3029)
  t455 = extract<15:8>(v3029)
  t456 = extract<63:56>(v3138)
  t457 = extract<55:48>(v3138)
  t458 = extract<47:40>(v3138)
  t459 = extract<39:32>(v3138)
  t460 = extract<31:24>(v3138)
  t461 = extract<23:16>(v3138)
  t462 = extract<15:8>(v3138)
  t463 = (extract<31:0>(v3343) & 0x1)
  t464 = extract<63:56>(v3346)
  t465 = extract<55:48>(v3346)
  t466 = extract<47:40>(v3346)
  t467 = extract<39:32>(v3346)
  t468 = extract<31:24>(v3345)
  t469 = extract<23:16>(v3345)
  t470 = extract<15:8>(v3345)
  t471 = extract<63:56>(v3486)
  t472 = extract<55:48>(v3486)
  t473 = extract<47:40>(v3486)
  t474 = extract<39:32>(v3486)
  t475 = extract<31:24>(v3486)
  t476 = extract<23:16>(v3486)
  t477 = extract<15:8>(v3486)
  t478 = extract<63:56>(v3370)
  t479 = extract<55:48>(v3370)
  t480 = extract<47:40>(v3370)
  t481 = extract<39:32>(v3370)
  t482 = extract<31:24>(v3370)
  t483 = extract<23:16>(v3370)
  t484 = extract<15:8>(v3370)
  t485 = extract<63:56>(v3466)
  t486 = extract<55:48>(v3466)
  t487 = extract<47:40>(v3466)
  t488 = extract<39:32>(v3466)
  t489 = extract<31:24>(v3466)
  t490 = extract<23:16>(v3466)
  t491 = extract<15:8>(v3466)
  t492 = extract<63:56>(v3595)
  t493 = extract<55:48>(v3595)
  t494 = extract<47:40>(v3595)
  t495 = extract<39:32>(v3595)
  t496 = extract<31:24>(v3595)
  t497 = extract<23:16>(v3595)
  t498 = extract<15:8>(v3595)
  t499 = extract<63:56>(v3682)
  t500 = extract<55:48>(v3682)
  t501 = extract<47:40>(v3682)
  t502 = extract<39:32>(v3682)
  t503 = extract<31:24>(v3682)
  t504 = extract<23:16>(v3682)
  t505 = extract<15:8>(v3682)
  t506 = extract<63:56>(v3702)
  t507 = extract<55:48>(v3702)
  t508 = extract<47:40>(v3702)
  t509 = extract<39:32>(v3702)
  t510 = extract<31:24>(v3702)
  t511 = extract<23:16>(v3702)
  t512 = extract<15:8>(v3702)
  t513 = extract<63:56>(v3802)
  t514 = extract<55:48>(v3802)
  t515 = extract<47:40>(v3802)
  t516 = extract<39:32>(v3802)
  t517 = extract<31:24>(v3802)
  t518 = extract<23:16>(v3802)
  t519 = extract<15:8>(v3802)
  t520 = (extract<31:0>(v4012) & 0x1)
  t521 = extract<63:56>(v4029)
  t522 = extract<55:48>(v4029)
  t523 = extract<47:40>(v4029)
  t524 = extract<39:32>(v4029)
  t525 = extract<31:24>(v4028)
  t526 = extract<23:16>(v4028)
  t527 = extract<15:8>(v4028)
  t528 = extract<63:56>(v4064)
  t529 = extract<55:48>(v4064)
  t530 = extract<47:40>(v4064)
  t531 = extract<39:32>(v4064)
  t532 = extract<31:24>(v4064)
  t533 = extract<23:16>(v4064)
  t534 = extract<15:8>(v4064)
  t535 = extract<63:56>(v4474)
  t536 = extract<55:48>(v4474)
  t537 = extract<47:40>(v4474)
  t538 = extract<39:32>(v4474)
  t539 = extract<31:24>(v4474)
  t540 = extract<23:16>(v4474)
  t541 = extract<15:8>(v4474)
  t542 = extract<63:56>(v4526)
  t543 = extract<55:48>(v4526)
  t544 = extract<47:40>(v4526)
  t545 = extract<39:32>(v4526)
  t546 = extract<31:24>(v4526)
  t547 = extract<23:16>(v4526)
  t548 = extract<15:8>(v4526)
  t549 = extract<63:56>(v4544)
  t550 = extract<55:48>(v4544)
  t551 = extract<47:40>(v4544)
  t552 = extract<39:32>(v4544)
  t553 = extract<31:24>(v4544)
  t554 = extract<23:16>(v4544)
  t555 = extract<15:8>(v4544)
  t556 = extract<63:56>(v4559)
  t557 = extract<55:48>(v4559)
  t558 = extract<47:40>(v4559)
  t559 = extract<39:32>(v4559)
  t560 = extract<31:24>(v4559)
  t561 = extract<23:16>(v4559)
  t562 = extract<15:8>(v4559)
  t563 = extract<63:56>(v4586)
  t564 = extract<55:48>(v4586)
  t565 = extract<47:40>(v4586)
  t566 = extract<39:32>(v4586)
  t567 = extract<31:24>(v4586)
  t568 = extract<23:16>(v4586)
  t569 = extract<15:8>(v4586)
  t570 = extract<63:56>(v4601)
  t571 = extract<55:48>(v4601)
  t572 = extract<47:40>(v4601)
  t573 = extract<39:32>(v4601)
  t574 = extract<31:24>(v4601)
  t575 = extract<23:16>(v4601)
  t576 = extract<15:8>(v4601)
  t577 = extract<63:56>(v4622)
  t578 = extract<55:48>(v4622)
  t579 = extract<47:40>(v4622)
  t580 = extract<39:32>(v4622)
  t581 = extract<31:24>(v4622)
  t582 = extract<23:16>(v4622)
  t583 = extract<15:8>(v4622)
  t584 = extract<63:56>(v4662)
  t585 = extract<55:48>(v4662)
  t586 = extract<47:40>(v4662)
  t587 = extract<39:32>(v4662)
  t588 = extract<31:24>(v4662)
  t589 = extract<23:16>(v4662)
  t590 = extract<15:8>(v4662)
  t591 = extract<63:56>(v4489)
  t592 = extract<55:48>(v4489)
  t593 = extract<47:40>(v4489)
  t594 = extract<39:32>(v4489)
  t595 = extract<31:24>(v4489)
  t596 = extract<23:16>(v4489)
  t597 = extract<15:8>(v4489)
  t598 = extract<63:56>(v4998)
  t599 = extract<55:48>(v4998)
  t600 = extract<47:40>(v4998)
  t601 = extract<39:32>(v4998)
  t602 = extract<31:24>(v4998)
  t603 = extract<23:16>(v4998)
  t604 = extract<15:8>(v4998)
  t605 = extract<63:56>(v5011)
  t606 = extract<55:48>(v5011)
  t607 = extract<47:40>(v5011)
  t608 = extract<39:32>(v5011)
  t609 = extract<31:24>(v5011)
  t610 = extract<23:16>(v5011)
  t611 = extract<15:8>(v5011)
  t612 = (v5818 - v5825)
  t613 = (extract<31:0>(v5842) & extract<31:0>(v5750))
  t614 = extract<63:56>(v5907)
  t615 = extract<55:48>(v5907)
  t616 = extract<47:40>(v5907)
  t617 = extract<39:32>(v5907)
  t618 = extract<31:24>(v5907)
  t619 = extract<23:16>(v5907)
  t620 = extract<15:8>(v5907)
  t621 = (extract<31:0>(v6029) & 0x1)
  t622 = extract<63:56>(v6032)
  t623 = extract<55:48>(v6032)
  t624 = extract<47:40>(v6032)
  t625 = extract<39:32>(v6032)
  t626 = extract<31:24>(v6031)
  t627 = extract<23:16>(v6031)
  t628 = extract<15:8>(v6031)
  t629 = extract<63:56>(v6120)
  t630 = extract<55:48>(v6120)
  t631 = extract<47:40>(v6120)
  t632 = extract<39:32>(v6120)
  t633 = extract<31:24>(v6120)
  t634 = extract<23:16>(v6120)
  t635 = extract<15:8>(v6120)
  t636 = extract<63:56>(v6297)
  t637 = extract<55:48>(v6297)
  t638 = extract<47:40>(v6297)
  t639 = extract<39:32>(v6297)
  t640 = extract<31:24>(v6297)
  t641 = extract<23:16>(v6297)
  t642 = extract<15:8>(v6297)
  t643 = extract<63:56>(v6356)
  t644 = extract<55:48>(v6356)
  t645 = extract<47:40>(v6356)
  t646 = extract<39:32>(v6356)
  t647 = extract<31:24>(v6356)
  t648 = extract<23:16>(v6356)
  t649 = extract<15:8>(v6356)
  t650 = extract<31:0>(v6054)
  t651 = (v6408 & 0xab7d57)
  t652 = (v6411 + v6411)
  t653 = extract<31:0>((v6054 + v6406))
  t654 = (v6428 & 0x1ffffff)
  t655 = -(v6419)
  t656 = (v6441 + extract<31:0>(v6054))
  t657 = (v6450 + 0xab7d57)
  t658 = (v6459 & 0x1ffffff)
  t659 = (extract<31:0>(v6487) & 0x8282f8)
  t660 = (v6433 - 0xab7d57)
  t661 = (v6468 - v6433)
  t662 = (extract<31:0>(v6478) + extract<31:0>(v6517))
  t663 = extract<31:0>((v6537 + v6545))
  t664 = (v6547 & 0x1ffffff)
  t665 = (v6547 - v6494)
  t666 = (v6560 - extract<31:0>(v6534))
  t667 = (0x1ffffff & v6569)
  t668 = (extract<31:0>(v6609) & 0x2c38)
  t669 = (v6536 & 0x1ffffff)
  t670 = (extract<31:0>(v6638) & extract<31:0>(v6517))
  t671 = (v6552 - 0x41417c)
  t672 = (extract<31:0>(v6663) | v6640)
  t673 = (v6578 - v6552)
  t674 = (v6494 | extract<31:0>(v6534))
  t675 = -(v6707)
  t676 = (v6715 & 0x1ffffff)
  t677 = (extract<31:0>(v6738) & extract<31:0>(v6534))
  t678 = (v6740 | extract<31:0>(v6688))
  t679 = (v6748 | v6616)
  t680 = (v6665 + extract<31:0>(v6602))
  t681 = (v6764 - v6756)
  t682 = (v6773 + 0x161c)
  t683 = extract<63:56>(v6807)
  t684 = extract<55:48>(v6807)
  t685 = extract<47:40>(v6807)
  t686 = extract<39:32>(v6807)
  t687 = extract<31:24>(v6807)
  t688 = extract<23:16>(v6807)
  t689 = extract<15:8>(v6807)
  t690 = extract<63:56>(v6949)
  t691 = extract<55:48>(v6949)
  t692 = extract<47:40>(v6949)
  t693 = extract<39:32>(v6949)
  t694 = extract<31:24>(v6949)
  t695 = extract<23:16>(v6949)
  t696 = extract<15:8>(v6949)
  t697 = extract<63:56>(v6939)
  t698 = extract<55:48>(v6939)
  t699 = extract<47:40>(v6939)
  t700 = extract<39:32>(v6939)
  t701 = extract<31:24>(v6939)
  t702 = extract<23:16>(v6939)
  t703 = extract<15:8>(v6939)
  t704 = extract<63:56>(v6975)
  t705 = extract<55:48>(v6975)
  t706 = extract<47:40>(v6975)
  t707 = extract<39:32>(v6975)
  t708 = extract<31:24>(v6975)
  t709 = extract<23:16>(v6975)
  t710 = extract<15:8>(v6975)
  t711 = extract<63:56>(v7098)
  t712 = extract<55:48>(v7098)
  t713 = extract<47:40>(v7098)
  t714 = extract<39:32>(v7098)
  t715 = extract<31:24>(v7098)
  t716 = extract<23:16>(v7098)
  t717 = extract<15:8>(v7098)
  t718 = extract<63:56>(v7233)
  t719 = extract<55:48>(v7233)
  t720 = extract<47:40>(v7233)
  t721 = extract<39:32>(v7233)
  t722 = extract<31:24>(v7233)
  t723 = extract<23:16>(v7233)
  t724 = extract<15:8>(v7233)
  t725 = extract<63:56>(v7275)
  t726 = extract<55:48>(v7275)
  t727 = extract<47:40>(v7275)
  t728 = extract<39:32>(v7275)
  t729 = extract<31:24>(v7275)
  t730 = extract<23:16>(v7275)
  t731 = extract<15:8>(v7275)
  t732 = extract<63:56>(v7302)
  t733 = extract<55:48>(v7302)
  t734 = extract<47:40>(v7302)
  t735 = extract<39:32>(v7302)
  t736 = extract<31:24>(v7302)
  t737 = extract<23:16>(v7302)
  t738 = extract<15:8>(v7302)
  t739 = extract<63:56>(v7337)
  t740 = extract<55:48>(v7337)
  t741 = extract<47:40>(v7337)
  t742 = extract<39:32>(v7337)
  t743 = extract<31:24>(v7337)
  t744 = extract<23:16>(v7337)
  t745 = extract<15:8>(v7337)
  t746 = extract<63:56>(v7374)
  t747 = extract<55:48>(v7374)
  t748 = extract<47:40>(v7374)
  t749 = extract<39:32>(v7374)
  t750 = extract<31:24>(v7374)
  t751 = extract<23:16>(v7374)
  t752 = extract<15:8>(v7374)
  t753 = extract<63:56>(v7505)
  t754 = extract<55:48>(v7505)
  t755 = extract<47:40>(v7505)
  t756 = extract<39:32>(v7505)
  t757 = extract<31:24>(v7505)
  t758 = extract<23:16>(v7505)
  t759 = extract<15:8>(v7505)
  t760 = extract<63:56>(v7615)
  t761 = extract<55:48>(v7615)
  t762 = extract<47:40>(v7615)
  t763 = extract<39:32>(v7615)
  t764 = extract<31:24>(v7615)
  t765 = extract<23:16>(v7615)
  t766 = extract<15:8>(v7615)
  t767 = extract<63:56>(v7634)
  t768 = extract<55:48>(v7634)
  t769 = extract<47:40>(v7634)
  t770 = extract<39:32>(v7634)
  t771 = extract<31:24>(v7634)
  t772 = extract<23:16>(v7634)
  t773 = extract<15:8>(v7634)
  t774 = extract<63:56>(v7661)
  t775 = extract<55:48>(v7661)
  t776 = extract<47:40>(v7661)
  t777 = extract<39:32>(v7661)
  t778 = extract<31:24>(v7661)
  t779 = extract<23:16>(v7661)
  t780 = extract<15:8>(v7661)
  t781 = extract<63:56>(v7724)
  t782 = extract<55:48>(v7724)
  t783 = extract<47:40>(v7724)
  t784 = extract<39:32>(v7724)
  t785 = extract<31:24>(v7724)
  t786 = extract<23:16>(v7724)
  t787 = extract<15:8>(v7724)
  t788 = extract<63:56>(v7779)
  t789 = extract<55:48>(v7779)
  t790 = extract<47:40>(v7779)
  t791 = extract<39:32>(v7779)
  t792 = extract<31:24>(v7779)
  t793 = extract<23:16>(v7779)
  t794 = extract<15:8>(v7779)
  t795 = extract<7:0>(v7996)
  t796 = (0x2 * extract<7:0>(v7996))
  t797 = (0x3 * extract<7:0>(v7996))
  t798 = (0x4 * extract<7:0>(v7996))
  t799 = (0x5 * extract<7:0>(v7996))
  t800 = (0x6 * extract<7:0>(v7996))
  t801 = (0x7 * extract<7:0>(v7996))
  t802 = (0x8 * extract<7:0>(v7996))
  t803 = (0x9 * extract<7:0>(v7996))
  t804 = (0xa * extract<7:0>(v7996))
  t805 = (0xb * extract<7:0>(v7996))
  t806 = (0xc * extract<7:0>(v7996))
  t807 = (0xd * extract<7:0>(v7996))
  t808 = (0xe * extract<7:0>(v7996))
  t809 = (0xf * extract<7:0>(v7996))
  t810 = (0x10 * extract<7:0>(v7996))
  t811 = (0x11 * extract<7:0>(v7996))
  t812 = (0x12 * extract<7:0>(v7996))
  t813 = (0x13 * extract<7:0>(v7996))
  t814 = (0x14 * extract<7:0>(v7996))
  t815 = (0x15 * extract<7:0>(v7996))
  t816 = (0x16 * extract<7:0>(v7996))
  t817 = (0x17 * extract<7:0>(v7996))
  t818 = (0x18 * extract<7:0>(v7996))
  t819 = (0x19 * extract<7:0>(v7996))
  t820 = (0x1a * extract<7:0>(v7996))
  t821 = (0x1b * extract<7:0>(v7996))
  t822 = (0x1c * extract<7:0>(v7996))
  t823 = (0x1d * extract<7:0>(v7996))
  t824 = (0x1e * extract<7:0>(v7996))
  t825 = (0x1f * extract<7:0>(v7996))
  t826 = (0x20 * extract<7:0>(v7996))
  t827 = (0x21 * extract<7:0>(v7996))
  t828 = (0x22 * extract<7:0>(v7996))
  t829 = (0x23 * extract<7:0>(v7996))
  t830 = (0x24 * extract<7:0>(v7996))
  t831 = (0x25 * extract<7:0>(v7996))
  t832 = (0x26 * extract<7:0>(v7996))
  t833 = (0x27 * extract<7:0>(v7996))
  t834 = (0x28 * extract<7:0>(v7996))
  t835 = (0x29 * extract<7:0>(v7996))
  t836 = (0x2a * extract<7:0>(v7996))
  t837 = (0x2b * extract<7:0>(v7996))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423d44b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d24e89: mov rbp, rsp
    rbp = v2770;

    // 0x141d24e93: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141d24e9b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141d24ec2: mov rdi, rdx
    rdi = v2822;

    // 0x141d24efd: or r13, rdi
    r13 = v2824;

    // 0x141d24f0e: mov rcx, r9
    rcx = v2912;

    // 0x141d24f21: imul rdx, r13
    rdx = v2932;

    // 0x141d24f4f: mov rax, rsi
    rax = v2794;

    // 0x141d24f56: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141d24f68: mov rdi, rcx
    rdi = v3021;

    // 0x141d24f6b: mov r11, rcx
    r11 = v3021;

    // 0x141d24f6e: xor rdi, rsi
    rdi = t1;

    // 0x141d24f71: imul rdi, rsi
    rdi = t2;

    // 0x141d24f75: mov rcx, rdi
    rcx = v3038;

    // 0x141d24f78: shr rcx, 0x3c
    rcx = t3;

    // 0x141d24f7c: mov r10, rdi
    r10 = v3038;

    // 0x141d24f7f: shr r10, 0x20
    r10 = t4;

    // 0x141d24f83: shr r10, cl
    r10 = t5;

    // 0x141d24f86: xor r10, rdi
    r10 = t6;

    // 0x141d24f89: imul r10, rsi
    r10 = t7;

    // 0x141d24f8d: mov rbx, r10
    rbx = v3074;

    // 0x141d24f9a: mov r10, r11
    r10 = v3029;

    // 0x141d24f9d: xor r10, rdi
    r10 = t8;

    // 0x141d24fa0: imul r10, rdi
    r10 = t9;

    // 0x141d24fa4: mov rcx, r10
    rcx = v3091;

    // 0x141d24fa7: shr rcx, 0x3c
    rcx = t10;

    // 0x141d24fab: mov rsi, r10
    rsi = v3091;

    // 0x141d24fae: shr rsi, 0x20
    rsi = t11;

    // 0x141d24fb2: shr rsi, cl
    rsi = t12;

    // 0x141d24fb5: xor rsi, r10
    rsi = t13;

    // 0x141d24fb8: imul rsi, rdi
    rsi = t14;

    // 0x141d24fbc: xor rsi, rbx
    rsi = t15;

    // 0x141d24fbf: mov r14, rbx
    r14 = v3078;

    // 0x141d24fcc: mov r10, r11
    r10 = v3029;

    // 0x141d24fcf: mov rbx, r11
    rbx = v3029;

    // 0x141d24fd6: xor r10, rdi
    r10 = t16;

    // 0x141d24fd9: imul r10, rdi
    r10 = t17;

    // 0x141d24fdd: mov rcx, r10
    rcx = v3164;

    // 0x141d24fe0: shr rcx, 0x3c
    rcx = t18;

    // 0x141d24fe4: mov r11, r10
    r11 = v3164;

    // 0x141d24fe7: shr r11, 0x20
    r11 = t19;

    // 0x141d24feb: shr r11, cl
    r11 = t20;

    // 0x141d24ff8: xor rcx, rsi
    rcx = t21;

    // 0x141d24ffb: xor r11, r10
    r11 = t22;

    // 0x141d24ffe: imul r11, rdi
    r11 = t23;

    // 0x141d25002: xor r11, r14
    r11 = t24;

    // 0x141d25013: xor rsi, r11
    rsi = t25;

    // 0x141d25016: or rsi, rcx
    rsi = t26;

    // 0x141d25023: mov r10, rbx
    r10 = v3144;

    // 0x141d25026: xor r10, rdi
    r10 = t27;

    // 0x141d25029: imul r10, rdi
    r10 = t28;

    // 0x141d2502d: mov rcx, r10
    rcx = v3258;

    // 0x141d25030: shr rcx, 0x3c
    rcx = t29;

    // 0x141d25034: mov r11, r10
    r11 = v3258;

    // 0x141d25037: shr r11, 0x20
    r11 = t30;

    // 0x141d2503b: shr r11, cl
    r11 = t31;

    // 0x141d2503e: xor r11, r10
    r11 = t32;

    // 0x141d25041: imul r11, rdi
    r11 = t33;

    // 0x141d25045: xor r11, r14
    r11 = t34;

    // 0x141d25052: xor rcx, r11
    rcx = t35;

    // 0x141d2505d: or rcx, rsi
    rcx = t36;

    // 0x141d25065: sete cl
    rcx = t37;

    // 0x141d25068: and ecx, edx
    rcx = t38;

    // 0x141d25071: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d25083: mov rdi, rcx
    rdi = v3364;

    // 0x141d25086: mov r11, rcx
    r11 = v3364;

    // 0x141d25089: xor rdi, rsi
    rdi = t39;

    // 0x141d2508c: imul rdi, rsi
    rdi = t40;

    // 0x141d25090: mov rcx, rdi
    rcx = v3379;

    // 0x141d25093: shr rcx, 0x3c
    rcx = t41;

    // 0x141d25097: mov rdx, rdi
    rdx = v3379;

    // 0x141d2509a: shr rdx, 0x20
    rdx = t42;

    // 0x141d2509e: shr rdx, cl
    rdx = t43;

    // 0x141d250a1: xor rdx, rdi
    rdx = t44;

    // 0x141d250ae: mov r10, r11
    r10 = v3370;

    // 0x141d250b1: xor r10, rdi
    r10 = t45;

    // 0x141d250b4: imul r10, rdi
    r10 = t46;

    // 0x141d250b8: mov rcx, r10
    rcx = v3426;

    // 0x141d250bb: shr rcx, 0x3c
    rcx = t47;

    // 0x141d250bf: mov rbx, r10
    rbx = v3426;

    // 0x141d250c2: shr rbx, 0x20
    rbx = t48;

    // 0x141d250c6: shr rbx, cl
    rbx = t49;

    // 0x141d250c9: imul rdx, rsi
    rdx = t50;

    // 0x141d250cd: xor rbx, r10
    rbx = t51;

    // 0x141d250d0: imul rbx, rdi
    rbx = t52;

    // 0x141d250d4: xor rdx, rbx
    rdx = t53;

    // 0x141d250e3: xor rax, rdx
    rax = t54;

    // 0x141d250ea: setne dil
    rdi = t55;

    // 0x141d250f8: mov rsi, r11
    rsi = v3370;

    // 0x141d250ff: xor rsi, rdx
    rsi = t56;

    // 0x141d25102: imul rsi, rdx
    rsi = t57;

    // 0x141d25106: mov rcx, rsi
    rcx = v3528;

    // 0x141d25109: shr rcx, 0x3c
    rcx = t58;

    // 0x141d2510d: mov r10, rsi
    r10 = v3528;

    // 0x141d25110: shr r10, 0x20
    r10 = t59;

    // 0x141d25114: shr r10, cl
    r10 = t60;

    // 0x141d25117: xor r10, rsi
    r10 = t61;

    // 0x141d2511a: imul r10, rdx
    r10 = t62;

    // 0x141d2511e: xor r10, rbx
    r10 = t63;

    // 0x141d25132: xor rax, r10
    rax = t64;

    // 0x141d2513c: setne r8b
    r8 = t65;

    // 0x141d2514a: mov r10, r11
    r10 = v3370;

    // 0x141d2514d: xor r10, rsi
    r10 = t66;

    // 0x141d25150: imul r10, rsi
    r10 = t67;

    // 0x141d25154: mov rcx, r10
    rcx = v3626;

    // 0x141d25157: shr rcx, 0x3c
    rcx = t68;

    // 0x141d2515b: mov r11, r10
    r11 = v3626;

    // 0x141d2515e: shr r11, 0x20
    r11 = t69;

    // 0x141d25162: shr r11, cl
    r11 = t70;

    // 0x141d25165: xor r11, r10
    r11 = t71;

    // 0x141d25168: imul r11, rsi
    r11 = t72;

    // 0x141d2516c: xor r11, rbx
    r11 = t73;

    // 0x141d2517b: xor rax, r11
    rax = t74;

    // 0x141d25185: setne sil
    rsi = t75;

    // 0x141d25189: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141d25198: mov rbx, rdx
    rbx = v3702;

    // 0x141d2519b: xor rbx, r10
    rbx = t76;

    // 0x141d2519e: imul rbx, r10
    rbx = t77;

    // 0x141d251a2: mov rcx, rbx
    rcx = v3715;

    // 0x141d251a5: shr rcx, 0x3c
    rcx = t78;

    // 0x141d251a9: mov r11, rbx
    r11 = v3715;

    // 0x141d251ac: shr r11, 0x20
    r11 = t79;

    // 0x141d251b0: shr r11, cl
    r11 = t80;

    // 0x141d251bd: mov rax, rdx
    rax = v3702;

    // 0x141d251c0: xor rax, r14
    rax = t81;

    // 0x141d251c3: imul rax, r14
    rax = t82;

    // 0x141d251c7: mov rcx, rax
    rcx = v3755;

    // 0x141d251ca: shr rcx, 0x3c
    rcx = t83;

    // 0x141d251ce: mov r15, rax
    r15 = v3755;

    // 0x141d251d1: shr r15, 0x20
    r15 = t84;

    // 0x141d251d5: shr r15, cl
    r15 = t85;

    // 0x141d251d8: xor r11, rbx
    r11 = t86;

    // 0x141d251db: imul r11, r10
    r11 = t87;

    // 0x141d251df: xor r15, rax
    r15 = t88;

    // 0x141d251e2: imul r15, r14
    r15 = t89;

    // 0x141d251e6: xor r11, r15
    r11 = t90;

    // 0x141d251f3: xor r10, r11
    r10 = t91;

    // 0x141d25200: mov rbx, rdx
    rbx = v3702;

    // 0x141d2520a: xor rbx, r11
    rbx = t92;

    // 0x141d2520d: imul rbx, r11
    rbx = t93;

    // 0x141d25211: mov rcx, rbx
    rcx = v3844;

    // 0x141d25214: shr rcx, 0x3c
    rcx = t94;

    // 0x141d25218: mov r14, rbx
    r14 = v3844;

    // 0x141d2521b: shr r14, 0x20
    r14 = t95;

    // 0x141d2521f: shr r14, cl
    r14 = t96;

    // 0x141d25222: xor r14, rbx
    r14 = t97;

    // 0x141d25225: imul r14, r11
    r14 = t98;

    // 0x141d25229: xor r14, r15
    r14 = t99;

    // 0x141d2522c: mov rax, r15
    rax = v3802;

    // 0x141d25240: xor r11, r14
    r11 = t100;

    // 0x141d2524d: xor rdx, rbx
    rdx = t101;

    // 0x141d25250: imul rdx, rbx
    rdx = t102;

    // 0x141d25254: mov rcx, rdx
    rcx = v3922;

    // 0x141d25257: shr rcx, 0x3c
    rcx = t103;

    // 0x141d2525b: mov r15, rdx
    r15 = v3922;

    // 0x141d2525e: shr r15, 0x20
    r15 = t104;

    // 0x141d25262: shr r15, cl
    r15 = t105;

    // 0x141d25265: or r11, r10
    r11 = t106;

    // 0x141d25268: xor r15, rdx
    r15 = t107;

    // 0x141d2526b: imul r15, rbx
    r15 = t108;

    // 0x141d2526f: xor r15, rax
    r15 = t109;

    // 0x141d2527c: xor r10, r15
    r10 = t110;

    // 0x141d2527f: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141d25285: mov r14, qword ptr [rbp - 0x18]
    r14 = v2794;

    // 0x141d2528e: or r10, r11
    r10 = t111;

    // 0x141d25291: sete bl
    rbx = t112;

    // 0x141d25294: or r8, rsi
    r8 = t113;

    // 0x141d25297: or rdi, r8
    rdi = t114;

    // 0x141d2529a: and ebx, eax
    rbx = t115;

    // 0x141d252a3: mov r15, rax
    r15 = v3985;

    // 0x141d252b0: mov rdx, rbx
    rdx = v4029;

    // 0x141d252b3: or rdx, rcx
    rdx = t116;

    // 0x141d252bd: or rdi, qword ptr [rbp - 0xd0]
    rdi = v4021;

    // 0x141d252c4: or rdi, rdx
    rdi = t117;

    // 0x141d252d1: imul rcx, rdi
    rcx = t118;

    // 0x141d252df: add rdx, rcx
    rdx = t119;

    // 0x141d252e2: mov r10, rdx
    r10 = v4104;

    // 0x141d252f2: mov rcx, r9
    rcx = v2912;

    // 0x141d25305: imul rdx, r13
    rdx = v4135;

    // 0x141d25309: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x141d25324: mov rdx, r9
    rdx = v2912;

    // 0x141d25337: mov r8, rdi
    r8 = v4197;

    // 0x141d25358: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2973;

    // 0x141d2535f: mov r11, rcx
    r11 = v4232;

    // 0x141d25397: imul r8, r13
    r8 = v4205;

    // 0x141d253a2: imul rcx, r13
    rcx = v4293;

    // 0x141d253a6: mov r13, rax
    r13 = v4147;

    // 0x141d253c0: mov rcx, r13
    rcx = v4320;

    // 0x141d253ea: mov r8, r14
    r8 = v3989;

    // 0x141d253f0: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4380;

    // 0x141d2540f: mov r9, rcx
    r9 = v4440;

    // 0x141d25412: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141d2541f: mov r14, rdi
    r14 = v4450;

    // 0x141d2542c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141d2543b: mov r13, rdx
    r13 = v4474;

    // 0x141d2543e: and r13, rax
    r13 = t120;

    // 0x141d25441: shr rdx, 0x18
    rdx = t121;

    // 0x141d25445: and rdx, rax
    rdx = t122;

    // 0x141d2544f: mov rax, qword ptr [rbp - 0x90]
    rax = v3346;

    // 0x141d25456: or rax, qword ptr [rbp - 0x28]
    rax = t123;

    // 0x141d25461: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d25466: mov rbx, rax
    rbx = v4526;

    // 0x141d25470: imul rbx, rcx
    rbx = t124;

    // 0x141d25489: imul rsi, rcx
    rsi = t125;

    // 0x141d25497: mov rax, rbx
    rax = v4559;

    // 0x141d2549a: imul rax, rcx
    rax = t126;

    // 0x141d254a5: add rsi, rax
    rsi = t127;

    // 0x141d254af: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141d254b7: add rax, rsi
    rax = t128;

    // 0x141d254d0: imul r10, qword ptr [r12 + 0x120]
    r10 = t129;

    // 0x141d254e0: imul r9, r15
    r9 = v4448;

    // 0x141d254ff: mov r15, r13
    r15 = v4489;

    // 0x141d25509: mov rax, r13
    rax = v4489;

    // 0x141d2551e: mov rcx, rdx
    rcx = v4503;

    // 0x141d25525: mov r11, rcx
    r11 = v4755;

    // 0x141d2552c: add r11, rax
    r11 = v4738;

    // 0x141d25533: mov rsi, r15
    rsi = v4776;

    // 0x141d2553a: add rsi, r11
    rsi = v4768;

    // 0x141d2557c: mov r13, r8
    r13 = v4806;

    // 0x141d255af: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d255b7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141d255c6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141d255d5: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141d255ee: mov r14, qword ptr [rbp - 0x70]
    r14 = v2952;

    // 0x141d25610: mov rax, qword ptr [rbp - 0xb8]
    rax = v4450;

    // 0x141d2562a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4474;

    // 0x141d25631: shr rax, 0x30
    rax = t130;

    // 0x141d25646: mov rcx, r8
    rcx = v4806;

    // 0x141d25699: mov r10, qword ptr [rbp - 0x48]
    r10 = v4157;

    // 0x141d256b2: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x141d256b6: mov r10, qword ptr [rbp - 0x100]
    r10 = v4209;

    // 0x141d256c0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4255;

    // 0x141d256c7: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4301;

    // 0x141d256f2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4694;

    // 0x141d25703: mov rdx, rcx
    rdx = v5420;

    // 0x141d25713: imul rcx, qword ptr [rbp - 8]
    rcx = v5440;

    // 0x141d25736: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3702;

    // 0x141d2573d: mov rsi, rbx
    rsi = v5483;

    // 0x141d25740: xor rsi, rdx
    rsi = t131;

    // 0x141d25743: imul rsi, rdx
    rsi = t132;

    // 0x141d25747: mov rcx, rsi
    rcx = v5494;

    // 0x141d2574a: shr rcx, 0x3c
    rcx = t133;

    // 0x141d2574e: mov rax, rsi
    rax = v5494;

    // 0x141d25751: shr rax, 0x20
    rax = t134;

    // 0x141d25755: shr rax, cl
    rax = t135;

    // 0x141d25762: mov r8, rbx
    r8 = v5483;

    // 0x141d25765: xor r8, rdi
    r8 = t136;

    // 0x141d25768: imul r8, rdi
    r8 = t137;

    // 0x141d2576c: mov rcx, r8
    rcx = v5534;

    // 0x141d2576f: shr rcx, 0x3c
    rcx = t138;

    // 0x141d25773: mov r9, r8
    r9 = v5534;

    // 0x141d25776: shr r9, 0x20
    r9 = t139;

    // 0x141d2577a: shr r9, cl
    r9 = t140;

    // 0x141d2577d: xor rax, rsi
    rax = t141;

    // 0x141d25780: imul rax, rdx
    rax = t142;

    // 0x141d25784: xor r9, r8
    r9 = t143;

    // 0x141d25787: imul r9, rdi
    r9 = t144;

    // 0x141d2578b: xor r9, rax
    r9 = t145;

    // 0x141d25798: add rdx, r9
    rdx = t146;

    // 0x141d257a5: mov rdi, rbx
    rdi = v5483;

    // 0x141d257a8: xor rdi, rsi
    rdi = t147;

    // 0x141d257ab: imul rdi, rsi
    rdi = t148;

    // 0x141d257af: mov rcx, rdi
    rcx = v5613;

    // 0x141d257b2: shr rcx, 0x3c
    rcx = t149;

    // 0x141d257b6: mov r8, rdi
    r8 = v5613;

    // 0x141d257b9: shr r8, 0x20
    r8 = t150;

    // 0x141d257bd: shr r8, cl
    r8 = t151;

    // 0x141d257c0: xor r8, rdi
    r8 = t152;

    // 0x141d257c3: imul r8, rsi
    r8 = t153;

    // 0x141d257c7: xor r8, rax
    r8 = t154;

    // 0x141d257d4: xor rdi, r8
    rdi = t155;

    // 0x141d257e1: mov r8, rbx
    r8 = v5483;

    // 0x141d257e4: xor r8, rsi
    r8 = t156;

    // 0x141d257e7: imul r8, rsi
    r8 = t157;

    // 0x141d257eb: mov rcx, r8
    rcx = v5680;

    // 0x141d257ee: shr rcx, 0x3c
    rcx = t158;

    // 0x141d257f2: mov r9, r8
    r9 = v5680;

    // 0x141d257f5: shr r9, 0x20
    r9 = t159;

    // 0x141d257f9: shr r9, cl
    r9 = t160;

    // 0x141d257fc: xor r9, r8
    r9 = t161;

    // 0x141d257ff: imul r9, rsi
    r9 = t162;

    // 0x141d25803: xor r9, rax
    r9 = t163;

    // 0x141d25810: xor rcx, r9
    rcx = t164;

    // 0x141d25815: or rcx, rdi
    rcx = t165;

    // 0x141d25818: sete sil
    rsi = t166;

    // 0x141d25826: mov r8, rbx
    r8 = v5483;

    // 0x141d25829: xor r8, rdi
    r8 = t167;

    // 0x141d2582c: imul r8, rdi
    r8 = t168;

    // 0x141d25830: mov rcx, r8
    rcx = v5763;

    // 0x141d25833: shr rcx, 0x3c
    rcx = t169;

    // 0x141d25837: mov r9, r8
    r9 = v5763;

    // 0x141d2583a: shr r9, 0x20
    r9 = t170;

    // 0x141d2583e: shr r9, cl
    r9 = t171;

    // 0x141d2584b: mov r11, qword ptr [rbp - 0x50]
    r11 = v4330;

    // 0x141d25853: xor r9, r8
    r9 = t172;

    // 0x141d25856: imul r9, rdi
    r9 = t173;

    // 0x141d2585a: xor r9, rax
    r9 = t174;

    // 0x141d2586d: sete r8b
    r8 = t175;

    // 0x141d25871: and r8d, esi
    r8 = t176;

    // 0x141d25874: imul r8, rdx
    r8 = t177;

    // 0x141d25882: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3029;

    // 0x141d25886: xor rdx, rax
    rdx = t178;

    // 0x141d25889: imul rdx, rax
    rdx = t179;

    // 0x141d2588d: mov rcx, rdx
    rcx = v5867;

    // 0x141d25890: shr rcx, 0x3c
    rcx = t180;

    // 0x141d25894: mov rsi, rdx
    rsi = v5867;

    // 0x141d25897: shr rsi, 0x20
    rsi = t181;

    // 0x141d2589b: shr rsi, cl
    rsi = t182;

    // 0x141d2589e: xor rsi, rdx
    rsi = t183;

    // 0x141d258a1: imul rsi, rax
    rsi = t184;

    // 0x141d258a5: xor rsi, qword ptr [rbp - 0x30]
    rsi = t185;

    // 0x141d258b7: sub r10, r8
    r10 = t186;

    // 0x141d258ba: imul r10, qword ptr [rbp - 0x28]
    r10 = v5927;

    // 0x141d258bf: lea rdi, [r8 + r10]
    rdi = t187;

    // 0x141d258c3: mov rax, rsi
    rax = v5907;

    // 0x141d258c6: sub rax, rdi
    rax = t188;

    // 0x141d258d3: add rsi, rax
    rsi = t189;

    // 0x141d258d6: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3595;

    // 0x141d258dd: or rdx, qword ptr [rbp - 0x68]
    rdx = t190;

    // 0x141d258e1: imul rsi, qword ptr [rbp - 0x90]
    rsi = t191;

    // 0x141d258e9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2854;

    // 0x141d258f2: add rdi, rsi
    rdi = t192;

    // 0x141d258ff: sub r9, rdi
    r9 = t193;

    // 0x141d25909: imul r9, rax
    r9 = v5995;

    // 0x141d2590d: or rdx, qword ptr [rbp - 0x150]
    rdx = t194;

    // 0x141d25919: sete al
    rax = t195;

    // 0x141d2591c: and eax, ecx
    rax = t196;

    // 0x141d2591e: mov r15, rax
    r15 = v6032;

    // 0x141d2592f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3370;

    // 0x141d25933: mov r14, r11
    r14 = v6054;

    // 0x141d25936: xor r14, rax
    r14 = t197;

    // 0x141d25939: imul r14, rax
    r14 = t198;

    // 0x141d2593d: mov rcx, r14
    rcx = v6065;

    // 0x141d25940: shr rcx, 0x3c
    rcx = t199;

    // 0x141d25944: mov rdx, r14
    rdx = v6065;

    // 0x141d25947: shr rdx, 0x20
    rdx = t200;

    // 0x141d2594b: shr rdx, cl
    rdx = t201;

    // 0x141d2594e: xor rdx, r14
    rdx = t202;

    // 0x141d25951: imul rdx, rax
    rdx = t203;

    // 0x141d25955: xor rdx, qword ptr [rbp - 0x60]
    rdx = t204;

    // 0x141d25959: add rsi, r10
    rsi = t205;

    // 0x141d2595c: sub rdx, r8
    rdx = t206;

    // 0x141d25963: mov rax, rdx
    rax = v6120;

    // 0x141d25966: sub rax, rsi
    rax = t207;

    // 0x141d25969: sub rax, r9
    rax = t208;

    // 0x141d25976: mov rdx, rbx
    rdx = v5483;

    // 0x141d25979: xor rdx, r14
    rdx = t209;

    // 0x141d2597c: imul rdx, r14
    rdx = t210;

    // 0x141d25980: mov rcx, rdx
    rcx = v6168;

    // 0x141d25983: shr rcx, 0x3c
    rcx = t211;

    // 0x141d25987: mov r10, rdx
    r10 = v6168;

    // 0x141d2598a: shr r10, 0x20
    r10 = t212;

    // 0x141d2598e: shr r10, cl
    r10 = t213;

    // 0x141d2599b: add rcx, rax
    rcx = t214;

    // 0x141d2599e: imul rcx, r15
    rcx = t215;

    // 0x141d259a2: lea rax, [r9 + rcx]
    rax = t216;

    // 0x141d259b0: sub r12, rdi
    r12 = t217;

    // 0x141d259b3: sub r12, rax
    r12 = t218;

    // 0x141d259b6: xor r10, rdx
    r10 = t219;

    // 0x141d259b9: imul r10, r14
    r10 = t220;

    // 0x141d259bd: xor r10, qword ptr [rbp - 0x148]
    r10 = t221;

    // 0x141d259c4: sub r10, rdi
    r10 = t222;

    // 0x141d259c7: sub r10, r9
    r10 = t223;

    // 0x141d259ca: sub r10, rcx
    r10 = t224;

    // 0x141d259cd: imul r12, qword ptr [rbp - 0x88]
    r12 = v6223;

    // 0x141d259d5: sub r10, r12
    r10 = t225;

    // 0x141d259e2: add rdi, r10
    rdi = t226;

    // 0x141d259e5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4972;

    // 0x141d259e9: add rcx, r8
    rcx = t227;

    // 0x141d259f0: add rsi, rcx
    rsi = t228;

    // 0x141d259f3: add rsi, rax
    rsi = t229;

    // 0x141d259f6: add rsi, r12
    rsi = t230;

    // 0x141d25a03: add rax, rsi
    rax = t231;

    // 0x141d25a06: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4029;

    // 0x141d25a0d: imul rdi, rdx
    rdi = t232;

    // 0x141d25a11: add rax, rdi
    rax = t233;

    // 0x141d25a25: imul rax, qword ptr [rbp - 0xa0]
    rax = t234;

    // 0x141d25a2d: mov rcx, rax
    rcx = v6384;

    // 0x141d25a30: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4559;

    // 0x141d25a41: imul rbx, rax
    rbx = t235;

    // 0x141d25a45: add rbx, rcx
    rbx = t236;

    // 0x141d25a4d: mov esi, r11d
    rsi = t237;

    // 0x141d25a50: and esi, eax
    rsi = t238;

    // 0x141d25a52: add esi, esi
    rsi = t239;

    // 0x141d25a54: lea r12d, [r11 + rax]
    r12 = t240;

    // 0x141d25a5d: and r12d, edi
    r12 = t241;

    // 0x141d25a60: neg esi
    rsi = t242;

    // 0x141d25a62: add esi, r11d
    rsi = t243;

    // 0x141d25a65: add esi, 0xab7d57
    rsi = t244;

    // 0x141d25a6b: and esi, edi
    rsi = t245;

    // 0x141d25a6d: mov r14, r11
    r14 = v6054;

    // 0x141d25a70: shr r14, 0x19
    r14 = t246;

    // 0x141d25a74: mov r9, r11
    r9 = v6054;

    // 0x141d25a77: shr r9, 0x18
    r9 = t247;

    // 0x141d25a7b: and r9d, 0x8282f8
    r9 = t248;

    // 0x141d25a88: setb r15b
    r15 = t249;

    // 0x141d25a92: seta r10b
    r10 = t250;

    // 0x141d25a96: add r14d, r15d
    r14 = t251;

    // 0x141d25a9e: lea r12d, [r14 + rcx]
    r12 = t252;

    // 0x141d25aa2: mov r13d, r12d
    r13 = t252;

    // 0x141d25aa5: and r13d, edi
    r13 = t253;

    // 0x141d25aa8: sub r12d, r9d
    r12 = t254;

    // 0x141d25aab: sub r12d, r10d
    r12 = t255;

    // 0x141d25aae: and edi, r12d
    rdi = t256;

    // 0x141d25ab1: shl r12, 0x19
    r12 = t257;

    // 0x141d25ab5: or rsi, r12
    rsi = t258;

    // 0x141d25ab8: mov r12, r11
    r12 = v6054;

    // 0x141d25abb: shr r12, 0x32
    r12 = t259;

    // 0x141d25abf: shr r11, 0x31
    r11 = t260;

    // 0x141d25ac3: and r11d, 0x2c38
    r11 = t261;

    // 0x141d25ad3: sete al
    rax = t262;

    // 0x141d25ad6: and eax, r15d
    rax = t263;

    // 0x141d25adf: setb r14b
    r14 = t264;

    // 0x141d25ae3: or r14d, eax
    r14 = t265;

    // 0x141d25aeb: seta al
    rax = t266;

    // 0x141d25aee: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4411;

    // 0x141d25af5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4677;

    // 0x141d25afc: mov r15, qword ptr [rbp - 0x48]
    r15 = v5462;

    // 0x141d25b04: or r9d, r10d
    r9 = t267;

    // 0x141d25b07: neg r9d
    r9 = t268;

    // 0x141d25b13: sete cl
    rcx = t269;

    // 0x141d25b16: and ecx, r10d
    rcx = t270;

    // 0x141d25b19: or ecx, eax
    rcx = t271;

    // 0x141d25b1b: or ecx, r11d
    rcx = t272;

    // 0x141d25b1e: add r14d, r12d
    r14 = t273;

    // 0x141d25b21: sub r14d, ecx
    r14 = t274;

    // 0x141d25b2e: and rdi, rsi
    rdi = t275;

    // 0x141d25b31: add r14d, 0x161c
    r14 = t276;

    // 0x141d25b38: shl r14, 0x32
    r14 = t277;

    // 0x141d25b3c: or rdi, r14
    rdi = t278;

    // 0x141d25b43: mov rax, qword ptr [rbp - 0xa0]
    rax = v4544;

    // 0x141d25b54: imul rax, rcx
    rax = t279;

    // 0x141d25b58: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4601;

    // 0x141d25b5f: add rcx, rdi
    rcx = t280;

    // 0x141d25b62: imul rcx, qword ptr [rbp - 8]
    rcx = v6835;

    // 0x141d25b67: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4586;

    // 0x141d25b6e: sub rsi, rcx
    rsi = t281;

    // 0x141d25b71: add rsi, rax
    rsi = t282;

    // 0x141d25b74: mov rax, rsi
    rax = v6857;

    // 0x141d25b77: imul rax, qword ptr [rbp - 0x30]
    rax = t283;

    // 0x141d25b7c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4622;

    // 0x141d25b83: sub rdi, rax
    rdi = t284;

    // 0x141d25b86: sub rdi, rcx
    rdi = t285;

    // 0x141d25b89: add rcx, rbx
    rcx = t286;

    // 0x141d25b8c: sub rsi, rax
    rsi = t287;

    // 0x141d25b8f: add rcx, rax
    rcx = t288;

    // 0x141d25b92: mov rax, rdi
    rax = v6881;

    // 0x141d25b95: imul rax, qword ptr [rbp - 0x88]
    rax = v6913;

    // 0x141d25b9d: sub rsi, rax
    rsi = t289;

    // 0x141d25ba0: add rcx, rax
    rcx = t290;

    // 0x141d25ba3: imul rsi, rdx
    rsi = t291;

    // 0x141d25ba7: add rcx, rsi
    rcx = t292;

    // 0x141d25baa: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x141d25bae: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6356;

    // 0x141d25bb9: mov rax, qword ptr [rbp - 0x80]
    rax = v4232;

    // 0x141d25bbd: add rax, qword ptr [rbp - 0x38]
    rax = t293;

    // 0x141d25bcf: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x141d25be4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4998;

    // 0x141d25beb: imul rcx, rdx
    rcx = t294;

    // 0x141d25bf3: add rax, rcx
    rax = t295;

    // 0x141d25c00: add rdi, rax
    rdi = t296;

    // 0x141d25c14: sub rax, r8
    rax = t297;

    // 0x141d25c21: add r11, rax
    r11 = t298;

    // 0x141d25c24: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4526;

    // 0x141d25c2b: imul r11, rcx
    r11 = t299;

    // 0x141d25c39: imul r8, rcx
    r8 = t300;

    // 0x141d25c4d: imul rax, rcx
    rax = t301;

    // 0x141d25c55: imul rcx, rdx
    rcx = t302;

    // 0x141d25c63: mov r13, rcx
    r13 = v7113;

    // 0x141d25c66: imul rcx, rax
    rcx = t303;

    // 0x141d25c6e: imul r10, rdx
    r10 = t304;

    // 0x141d25c72: add rdi, rcx
    rdi = t305;

    // 0x141d25c75: imul rdx, rsi
    rdx = t306;

    // 0x141d25c79: add rdx, rcx
    rdx = t307;

    // 0x141d25c86: mov rax, r9
    rax = v6996;

    // 0x141d25c90: mov rax, qword ptr [rbp - 0xd0]
    rax = v2879;

    // 0x141d25ca1: mov r12, qword ptr [rbp - 0x180]
    r12 = v4064;

    // 0x141d25ca8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6032;

    // 0x141d25cac: or r12, rbx
    r12 = t308;

    // 0x141d25caf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3316;

    // 0x141d25cb3: mov rsi, qword ptr [rbp - 8]
    rsi = v6003;

    // 0x141d25cb7: or rcx, rsi
    rcx = v7195;

    // 0x141d25cbe: mov r9, qword ptr [rbp - 0x90]
    r9 = v3346;

    // 0x141d25cc5: or rcx, r9
    rcx = t309;

    // 0x141d25cc8: or rcx, r12
    rcx = t310;

    // 0x141d25ccb: imul rdi, rsi
    rdi = v7131;

    // 0x141d25cd3: sub rdx, rdi
    rdx = t311;

    // 0x141d25cd6: imul rdx, r12
    rdx = t312;

    // 0x141d25cda: or r12, r15
    r12 = v7188;

    // 0x141d25cdd: mov rax, qword ptr [rbp - 0x80]
    rax = v6975;

    // 0x141d25ce1: imul rax, r12
    rax = t313;

    // 0x141d25ce5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4255;

    // 0x141d25cec: add rax, rdi
    rax = t314;

    // 0x141d25cef: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x141d25cf7: mov rax, qword ptr [rbp - 0x170]
    rax = v4643;

    // 0x141d25cfe: imul rax, r12
    rax = t315;

    // 0x141d25d02: add rax, rdi
    rax = t316;

    // 0x141d25d13: imul rax, rcx
    rax = t317;

    // 0x141d25d21: add rcx, rax
    rcx = t318;

    // 0x141d25d24: imul rcx, qword ptr [rbp - 0x40]
    rcx = t319;

    // 0x141d25d3a: imul r13, rax
    r13 = t320;

    // 0x141d25d3e: add r13, r10
    r13 = t321;

    // 0x141d25d41: add r13, qword ptr [rbp - 0x18]
    r13 = t322;

    // 0x141d25d45: add rdx, r13
    rdx = t323;

    // 0x141d25d5d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4450;

    // 0x141d25d68: mov r13, qword ptr [rbp - 0x28]
    r13 = v7199;

    // 0x141d25d6c: or r13, rbx
    r13 = t324;

    // 0x141d25d6f: or r13, r9
    r13 = t325;

    // 0x141d25d80: mov rsi, r13
    rsi = v7419;

    // 0x141d25d87: add rsi, rcx
    rsi = v7399;

    // 0x141d25d96: add rax, r13
    rax = v7439;

    // 0x141d25d99: add rax, qword ptr [rbp - 0x70]
    rax = v5400;

    // 0x141d25da1: add rdx, r13
    rdx = v7439;

    // 0x141d25da4: mov r13, qword ptr [rbp - 0x88]
    r13 = v4049;

    // 0x141d25dab: imul rax, r13
    rax = v7457;

    // 0x141d25daf: add rsi, rax
    rsi = v7479;

    // 0x141d25db5: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4029;

    // 0x141d25dbc: imul rdx, r10
    rdx = t326;

    // 0x141d25dc0: add rdx, rsi
    rdx = t327;

    // 0x141d25dc3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x141d25dce: or r15, rbx
    r15 = v7186;

    // 0x141d25dd1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4474;

    // 0x141d25dd8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6807;

    // 0x141d25ddc: sub rdx, rcx
    rdx = t328;

    // 0x141d25ddf: imul r15, rdx
    r15 = t329;

    // 0x141d25de3: sub r14, rcx
    r14 = t330;

    // 0x141d25de6: sub r14, r15
    r14 = t331;

    // 0x141d25df3: add rax, r14
    rax = t332;

    // 0x141d25df6: add rcx, r15
    rcx = t333;

    // 0x141d25df9: sub rdx, r15
    rdx = t334;

    // 0x141d25dfc: imul rax, r13
    rax = v7567;

    // 0x141d25e00: add rcx, rax
    rcx = t335;

    // 0x141d25e03: sub rdx, rax
    rdx = t336;

    // 0x141d25e06: imul rdx, r10
    rdx = t337;

    // 0x141d25e0a: add rdx, rcx
    rdx = t338;

    // 0x141d25e14: mov rax, qword ptr [rbp - 0x178]
    rax = v4662;

    // 0x141d25e22: mov rax, qword ptr [rbp - 0x168]
    rax = v5011;

    // 0x141d25e29: sub rax, rdi
    rax = v7647;

    // 0x141d25e2c: imul rax, r12
    rax = t339;

    // 0x141d25e30: add rax, rdi
    rax = v7657;

    // 0x141d25e3a: mov r12, rsi
    r12 = v7513;

    // 0x141d25e3d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6120;

    // 0x141d25e41: sub rcx, r11
    rcx = t340;

    // 0x141d25e4e: add rax, rcx
    rax = t341;

    // 0x141d25e51: add r11, qword ptr [rbp - 0x60]
    r11 = t342;

    // 0x141d25e5f: add rcx, r11
    rcx = t343;

    // 0x141d25e62: imul rax, rbx
    rax = t344;

    // 0x141d25e66: add rcx, rax
    rcx = t345;

    // 0x141d25e7a: add rax, qword ptr [rbp - 0x50]
    rax = t346;

    // 0x141d25e7e: imul rax, r9
    rax = t347;

    // 0x141d25e82: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4985;

    // 0x141d25e89: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4972;

    // 0x141d25e9d: add rcx, rax
    rcx = t348;

    // 0x141d25eb1: mov r9, qword ptr [rbp - 0x38]
    r9 = v7098;

    // 0x141d25eb5: add rax, r9
    rax = t349;

    // 0x141d25eb8: imul rax, qword ptr [rbp - 8]
    rax = v7802;

    // 0x141d25ebd: sub r9, rax
    r9 = t350;

    // 0x141d25eca: add rcx, r9
    rcx = t351;

    // 0x141d25ecd: imul rcx, rbx
    rcx = t352;

    // 0x141d25ed1: sub r9, rcx
    r9 = t353;

    // 0x141d25ede: add rdx, r9
    rdx = t354;

    // 0x141d25ee1: imul rdx, r13
    rdx = v7846;

    // 0x141d25ee5: sub r9, rdx
    r9 = t355;

    // 0x141d25ef2: add rsi, r9
    rsi = t356;

    // 0x141d25ef5: imul rsi, r10
    rsi = t357;

    // 0x141d25ef9: add r8, rdi
    r8 = t358;

    // 0x141d25efc: add r8, rax
    r8 = t359;

    // 0x141d25eff: add r8, rcx
    r8 = t360;

    // 0x141d25f02: add r8, rdx
    r8 = t361;

    // 0x141d25f05: add r8, rsi
    r8 = t362;

    // 0x141d25f12: add rax, r8
    rax = t363;

    // 0x141d25f15: add rax, qword ptr [rbp - 0x10]
    rax = t364;

    // 0x141d25f20: pop rbp
    rbp = v2057;

    // 0x1403924d6: mov rsp, r12
    rsp = v7680;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6939;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7275;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7302;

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
    r9 = v7374;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7505;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7615;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7634;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7661;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403924e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x1403dbf78: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423d44c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423d44d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d24e88: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d24ebc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3a8eb864f6b83ee4;

    // 0x141d24ec5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141d24ed5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4547677cc3548f5e;

    // 0x141d24edb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x141d24ee9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4547677cc3548f5d;

    // 0x141d24ef6: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2879;

    // 0x141d24f07: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x141d24f2b: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2952;

    // 0x141d24f3c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x141d24f4c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7a39a5cfd4997522;

    // 0x141d24f52: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141d24fd2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t449;
    *(uint8_t*)0x7fff001fedfe = t450;
    *(uint8_t*)0x7fff001fedfd = t451;
    *(uint8_t*)0x7fff001fedfc = t452;
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint64_t*)0x7fff001fedf8 = v3029;

    // 0x141d25005: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v3138;

    // 0x141d25059: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3316;

    // 0x141d25068: and ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x141d2506a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t464;
    *(uint8_t*)0x7fff001feda6 = t465;
    *(uint8_t*)0x7fff001feda5 = t466;
    *(uint8_t*)0x7fff001feda4 = t467;
    *(uint8_t*)0x7fff001feda3 = t468;
    *(uint8_t*)0x7fff001feda2 = t469;
    *(uint8_t*)0x7fff001feda1 = t470;
    *(uint64_t*)0x7fff001feda0 = v3346;

    // 0x141d250e6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t471;
    *(uint8_t*)0x7fff001fedce = t472;
    *(uint8_t*)0x7fff001fedcd = t473;
    *(uint8_t*)0x7fff001fedcc = t474;
    *(uint8_t*)0x7fff001fedcb = t475;
    *(uint8_t*)0x7fff001fedca = t476;
    *(uint8_t*)0x7fff001fedc9 = t477;
    *(uint64_t*)0x7fff001fedc8 = v3486;

    // 0x141d250fb: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t478;
    *(uint8_t*)0x7fff001fedde = t479;
    *(uint8_t*)0x7fff001feddd = t480;
    *(uint8_t*)0x7fff001feddc = t481;
    *(uint8_t*)0x7fff001feddb = t482;
    *(uint8_t*)0x7fff001fedda = t483;
    *(uint8_t*)0x7fff001fedd9 = t484;
    *(uint64_t*)0x7fff001fedd8 = v3370;

    // 0x141d25121: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t485;
    *(uint8_t*)0x7fff001fedd6 = t486;
    *(uint8_t*)0x7fff001fedd5 = t487;
    *(uint8_t*)0x7fff001fedd4 = t488;
    *(uint8_t*)0x7fff001fedd3 = t489;
    *(uint8_t*)0x7fff001fedd2 = t490;
    *(uint8_t*)0x7fff001fedd1 = t491;
    *(uint64_t*)0x7fff001fedd0 = v3466;

    // 0x141d25135: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t492;
    *(uint8_t*)0x7fff001fecde = t493;
    *(uint8_t*)0x7fff001fecdd = t494;
    *(uint8_t*)0x7fff001fecdc = t495;
    *(uint8_t*)0x7fff001fecdb = t496;
    *(uint8_t*)0x7fff001fecda = t497;
    *(uint8_t*)0x7fff001fecd9 = t498;
    *(uint64_t*)0x7fff001fecd8 = v3595;

    // 0x141d2517e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t499;
    *(uint8_t*)0x7fff001fece6 = t500;
    *(uint8_t*)0x7fff001fece5 = t501;
    *(uint8_t*)0x7fff001fece4 = t502;
    *(uint8_t*)0x7fff001fece3 = t503;
    *(uint8_t*)0x7fff001fece2 = t504;
    *(uint8_t*)0x7fff001fece1 = t505;
    *(uint64_t*)0x7fff001fece0 = v3682;

    // 0x141d25203: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t506;
    *(uint8_t*)0x7fff001fed2e = t507;
    *(uint8_t*)0x7fff001fed2d = t508;
    *(uint8_t*)0x7fff001fed2c = t509;
    *(uint8_t*)0x7fff001fed2b = t510;
    *(uint8_t*)0x7fff001fed2a = t511;
    *(uint8_t*)0x7fff001fed29 = t512;
    *(uint64_t*)0x7fff001fed28 = v3702;

    // 0x141d2522f: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v3802;

    // 0x141d2529a: and ebx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x141d2529c: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t521;
    *(uint8_t*)0x7fff001fed8e = t522;
    *(uint8_t*)0x7fff001fed8d = t523;
    *(uint8_t*)0x7fff001fed8c = t524;
    *(uint8_t*)0x7fff001fed8b = t525;
    *(uint8_t*)0x7fff001fed8a = t526;
    *(uint8_t*)0x7fff001fed89 = t527;
    *(uint64_t*)0x7fff001fed88 = v4029;

    // 0x141d252a9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4049;

    // 0x141d252b6: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t528;
    *(uint8_t*)0x7fff001fecb6 = t529;
    *(uint8_t*)0x7fff001fecb5 = t530;
    *(uint8_t*)0x7fff001fecb4 = t531;
    *(uint8_t*)0x7fff001fecb3 = t532;
    *(uint8_t*)0x7fff001fecb2 = t533;
    *(uint8_t*)0x7fff001fecb1 = t534;
    *(uint64_t*)0x7fff001fecb0 = v4064;

    // 0x141d25313: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4157;

    // 0x141d25347: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x40;
    *(uint8_t*)0x7fff001fed36 = 0x11;
    *(uint8_t*)0x7fff001fed35 = 0x8c;
    *(uint8_t*)0x7fff001fed34 = 0x7f;
    *(uint8_t*)0x7fff001fed33 = 0x5d;
    *(uint8_t*)0x7fff001fed32 = 0x88;
    *(uint8_t*)0x7fff001fed31 = 0xac;
    *(uint64_t*)0x7fff001fed30 = v4209;

    // 0x141d25362: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4232;

    // 0x141d25373: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x3f;
    *(uint8_t*)0x7fff001fed6e = 0xc5;
    *(uint8_t*)0x7fff001fed6d = 0x84;
    *(uint8_t*)0x7fff001fed6c = 0x7f;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0x72;
    *(uint8_t*)0x7fff001fed69 = 0xad;
    *(uint64_t*)0x7fff001fed68 = v4255;

    // 0x141d2539b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xbf;
    *(uint8_t*)0x7fff001fed3e = 0xee;
    *(uint8_t*)0x7fff001fed3d = 0x73;
    *(uint8_t*)0x7fff001fed3c = 0x80;
    *(uint8_t*)0x7fff001fed3b = 0xa2;
    *(uint8_t*)0x7fff001fed3a = 0x77;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
    *(uint64_t*)0x7fff001fed38 = v4301;

    // 0x141d253af: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4330;

    // 0x141d253f8: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xc0;
    *(uint8_t*)0x7fff001fecfe = 0x16;
    *(uint8_t*)0x7fff001fecfd = 0x44;
    *(uint8_t*)0x7fff001fecfc = 0x7e;
    *(uint8_t*)0x7fff001fecfb = 0xe2;
    *(uint8_t*)0x7fff001fecfa = 0x36;
    *(uint8_t*)0x7fff001fecf9 = 0x9b;
    *(uint64_t*)0x7fff001fecf8 = v4411;

    // 0x141d25422: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4450;

    // 0x141d25434: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t535;
    *(uint8_t*)0x7fff001fed76 = t536;
    *(uint8_t*)0x7fff001fed75 = t537;
    *(uint8_t*)0x7fff001fed74 = t538;
    *(uint8_t*)0x7fff001fed73 = t539;
    *(uint8_t*)0x7fff001fed72 = t540;
    *(uint8_t*)0x7fff001fed71 = t541;
    *(uint64_t*)0x7fff001fed70 = v4474;

    // 0x141d2545a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t542;
    *(uint8_t*)0x7fff001fecd6 = t543;
    *(uint8_t*)0x7fff001fecd5 = t544;
    *(uint8_t*)0x7fff001fecd4 = t545;
    *(uint8_t*)0x7fff001fecd3 = t546;
    *(uint8_t*)0x7fff001fecd2 = t547;
    *(uint8_t*)0x7fff001fecd1 = t548;
    *(uint64_t*)0x7fff001fecd0 = v4526;

    // 0x141d25469: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t549;
    *(uint8_t*)0x7fff001fed96 = t550;
    *(uint8_t*)0x7fff001fed95 = t551;
    *(uint8_t*)0x7fff001fed94 = t552;
    *(uint8_t*)0x7fff001fed93 = t553;
    *(uint8_t*)0x7fff001fed92 = t554;
    *(uint8_t*)0x7fff001fed91 = t555;
    *(uint64_t*)0x7fff001fed90 = v4544;

    // 0x141d25474: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t556;
    *(uint8_t*)0x7fff001fed26 = t557;
    *(uint8_t*)0x7fff001fed25 = t558;
    *(uint8_t*)0x7fff001fed24 = t559;
    *(uint8_t*)0x7fff001fed23 = t560;
    *(uint8_t*)0x7fff001fed22 = t561;
    *(uint8_t*)0x7fff001fed21 = t562;
    *(uint64_t*)0x7fff001fed20 = v4559;

    // 0x141d2549e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t563;
    *(uint8_t*)0x7fff001fed0e = t564;
    *(uint8_t*)0x7fff001fed0d = t565;
    *(uint8_t*)0x7fff001fed0c = t566;
    *(uint8_t*)0x7fff001fed0b = t567;
    *(uint8_t*)0x7fff001fed0a = t568;
    *(uint8_t*)0x7fff001fed09 = t569;
    *(uint64_t*)0x7fff001fed08 = v4586;

    // 0x141d254a8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t570;
    *(uint8_t*)0x7fff001fed16 = t571;
    *(uint8_t*)0x7fff001fed15 = t572;
    *(uint8_t*)0x7fff001fed14 = t573;
    *(uint8_t*)0x7fff001fed13 = t574;
    *(uint8_t*)0x7fff001fed12 = t575;
    *(uint8_t*)0x7fff001fed11 = t576;
    *(uint64_t*)0x7fff001fed10 = v4601;

    // 0x141d254ba: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t577;
    *(uint8_t*)0x7fff001fed06 = t578;
    *(uint8_t*)0x7fff001fed05 = t579;
    *(uint8_t*)0x7fff001fed04 = t580;
    *(uint8_t*)0x7fff001fed03 = t581;
    *(uint8_t*)0x7fff001fed02 = t582;
    *(uint8_t*)0x7fff001fed01 = t583;
    *(uint64_t*)0x7fff001fed00 = v4622;

    // 0x141d254c9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xc0;
    *(uint8_t*)0x7fff001fecc6 = 0x3a;
    *(uint8_t*)0x7fff001fecc5 = 0xdb;
    *(uint8_t*)0x7fff001fecc4 = 0x80;
    *(uint8_t*)0x7fff001fecc3 = 0x61;
    *(uint8_t*)0x7fff001fecc2 = 0x8d;
    *(uint8_t*)0x7fff001fecc1 = 0x56;
    *(uint64_t*)0x7fff001fecc0 = v4643;

    // 0x141d254d9: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t584;
    *(uint8_t*)0x7fff001fecbe = t585;
    *(uint8_t*)0x7fff001fecbd = t586;
    *(uint8_t*)0x7fff001fecbc = t587;
    *(uint8_t*)0x7fff001fecbb = t588;
    *(uint8_t*)0x7fff001fecba = t589;
    *(uint8_t*)0x7fff001fecb9 = t590;
    *(uint64_t*)0x7fff001fecb8 = v4662;

    // 0x141d254e4: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x3f;
    *(uint8_t*)0x7fff001fed1e = 0xea;
    *(uint8_t*)0x7fff001fed1d = 0x3b;
    *(uint8_t*)0x7fff001fed1c = 0x80;
    *(uint8_t*)0x7fff001fed1b = 0x1d;
    *(uint8_t*)0x7fff001fed1a = 0xe9;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v4677;

    // 0x141d254f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2c;
    *(uint8_t*)0x7fff001fed46 = 0xd5;
    *(uint8_t*)0x7fff001fed45 = 0x15;
    *(uint8_t*)0x7fff001fed44 = 0xf9;
    *(uint8_t*)0x7fff001fed43 = 0x3c;
    *(uint8_t*)0x7fff001fed42 = 0x91;
    *(uint8_t*)0x7fff001fed41 = 0xa5;
    *(uint64_t*)0x7fff001fed40 = v4694;

    // 0x141d25502: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v4489;

    // 0x141d2550c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4467;

    // 0x141d25517: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4738;

    // 0x141d25589: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141d2559b: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d255a1: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x141d255ab: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141d255b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x83;
    *(uint8_t*)0x7fff001fee16 = 0xfe;
    *(uint8_t*)0x7fff001fee15 = 0x13;
    *(uint8_t*)0x7fff001fee14 = 0x30;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0x80;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v4972;

    // 0x141d255bf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4985;

    // 0x141d255ce: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t598;
    *(uint8_t*)0x7fff001fecf6 = t599;
    *(uint8_t*)0x7fff001fecf5 = t600;
    *(uint8_t*)0x7fff001fecf4 = t601;
    *(uint8_t*)0x7fff001fecf3 = t602;
    *(uint8_t*)0x7fff001fecf2 = t603;
    *(uint8_t*)0x7fff001fecf1 = t604;
    *(uint64_t*)0x7fff001fecf0 = v4998;

    // 0x141d255dd: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t605;
    *(uint8_t*)0x7fff001fecce = t606;
    *(uint8_t*)0x7fff001feccd = t607;
    *(uint8_t*)0x7fff001feccc = t608;
    *(uint8_t*)0x7fff001feccb = t609;
    *(uint8_t*)0x7fff001fecca = t610;
    *(uint8_t*)0x7fff001fecc9 = t611;
    *(uint64_t*)0x7fff001fecc8 = v5011;

    // 0x141d2564f: cmp qword ptr [rbp - 0xe8], r11
    *(bytes<0>*)<sym> = v4738;

    // 0x141d25659: cmp r8, r11
    *(bytes<0>*)<sym> = v4806;

    // 0x141d2567b: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d25688: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2569d: mov qword ptr [rdi + r10], r12
    *(uint64_t*)0x7fff001feca8 = v5028;

    // 0x141d256a8: cmp r13d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = 0x39eb1f;

    // 0x141d256ce: mov qword ptr [rdi + rax], rdx
    *(uint64_t*)0x7fff001feca8 = v5353;

    // 0x141d256ee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0xc7;
    *(uint8_t*)0x7fff001fedc2 = 0xc8;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v5400;

    // 0x141d25728: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xb4;
    *(uint8_t*)0x7fff001fedee = 0x73;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0xc7;
    *(uint8_t*)0x7fff001fedea = 0xc8;
    *(uint8_t*)0x7fff001fede9 = 0xba;
    *(uint64_t*)0x7fff001fede8 = v5462;

    // 0x141d2584f: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fecaf = 0x40;
    *(uint8_t*)0x7fff001fecae = 0x11;
    *(uint8_t*)0x7fff001fecad = 0x8c;
    *(uint8_t*)0x7fff001fecac = 0x7f;
    *(uint8_t*)0x7fff001fecab = 0x5d;
    *(uint8_t*)0x7fff001fecaa = 0x88;
    *(uint8_t*)0x7fff001feca9 = 0xac;
    *(uint64_t*)0x7fff001feca8 = v5343;

    // 0x141d2586a: cmp r9, rax
    *(bytes<0>*)<sym> = t612;

    // 0x141d25871: and r8d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x141d258a9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t614;
    *(uint8_t*)0x7fff001fede6 = t615;
    *(uint8_t*)0x7fff001fede5 = t616;
    *(uint8_t*)0x7fff001fede4 = t617;
    *(uint8_t*)0x7fff001fede3 = t618;
    *(uint8_t*)0x7fff001fede2 = t619;
    *(uint8_t*)0x7fff001fede1 = t620;
    *(uint64_t*)0x7fff001fede0 = v5907;

    // 0x141d25905: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6003;

    // 0x141d2591c: and eax, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x141d25921: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v6032;

    // 0x141d2595f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t629;
    *(uint8_t*)0x7fff001fedce = t630;
    *(uint8_t*)0x7fff001fedcd = t631;
    *(uint8_t*)0x7fff001fedcc = t632;
    *(uint8_t*)0x7fff001fedcb = t633;
    *(uint8_t*)0x7fff001fedca = t634;
    *(uint8_t*)0x7fff001fedc9 = t635;
    *(uint64_t*)0x7fff001fedc8 = v6120;

    // 0x141d259ec: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t636;
    *(uint8_t*)0x7fff001fedd6 = t637;
    *(uint8_t*)0x7fff001fedd5 = t638;
    *(uint8_t*)0x7fff001fedd4 = t639;
    *(uint8_t*)0x7fff001fedd3 = t640;
    *(uint8_t*)0x7fff001fedd2 = t641;
    *(uint8_t*)0x7fff001fedd1 = t642;
    *(uint64_t*)0x7fff001fedd0 = v6297;

    // 0x141d25a14: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v6356;

    // 0x141d25a4d: mov esi, r11d
    *(bytes<0>*)<sym> = t650;

    // 0x141d25a50: and esi, eax
    *(bytes<0>*)<sym> = t651;

    // 0x141d25a52: add esi, esi
    *(bytes<0>*)<sym> = t652;

    // 0x141d25a54: lea r12d, [r11 + rax]
    *(bytes<0>*)<sym> = t653;

    // 0x141d25a5d: and r12d, edi
    *(bytes<0>*)<sym> = t654;

    // 0x141d25a60: neg esi
    *(bytes<0>*)<sym> = t655;

    // 0x141d25a62: add esi, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x141d25a65: add esi, 0xab7d57
    *(bytes<0>*)<sym> = t657;

    // 0x141d25a6b: and esi, edi
    *(bytes<0>*)<sym> = t658;

    // 0x141d25a7b: and r9d, 0x8282f8
    *(bytes<0>*)<sym> = t659;

    // 0x141d25a85: cmp r12d, eax
    *(bytes<0>*)<sym> = t660;

    // 0x141d25a8f: cmp esi, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x141d25a96: add r14d, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x141d25a9e: lea r12d, [r14 + rcx]
    *(bytes<0>*)<sym> = t663;

    // 0x141d25aa5: and r13d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x141d25aa8: sub r12d, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x141d25aab: sub r12d, r10d
    *(bytes<0>*)<sym> = t666;

    // 0x141d25aae: and edi, r12d
    *(bytes<0>*)<sym> = t667;

    // 0x141d25ac3: and r11d, 0x2c38
    *(bytes<0>*)<sym> = t668;

    // 0x141d25acc: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t669;

    // 0x141d25ad6: and eax, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x141d25adc: cmp r13d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x141d25ae3: or r14d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x141d25ae8: cmp edi, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x141d25b00: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6694;

    // 0x141d25b04: or r9d, r10d
    *(bytes<0>*)<sym> = t674;

    // 0x141d25b07: neg r9d
    *(bytes<0>*)<sym> = t675;

    // 0x141d25b0c: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t676;

    // 0x141d25b16: and ecx, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x141d25b19: or ecx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x141d25b1b: or ecx, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x141d25b1e: add r14d, r12d
    *(bytes<0>*)<sym> = t680;

    // 0x141d25b21: sub r14d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x141d25b31: add r14d, 0x161c
    *(bytes<0>*)<sym> = t682;

    // 0x141d25b3f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t683;
    *(uint8_t*)0x7fff001fedde = t684;
    *(uint8_t*)0x7fff001feddd = t685;
    *(uint8_t*)0x7fff001feddc = t686;
    *(uint8_t*)0x7fff001feddb = t687;
    *(uint8_t*)0x7fff001fedda = t688;
    *(uint8_t*)0x7fff001fedd9 = t689;
    *(uint64_t*)0x7fff001fedd8 = v6807;

    // 0x141d25bb2: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v6949;

    // 0x141d25bb5: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v6939;

    // 0x141d25bc1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t704;
    *(uint8_t*)0x7fff001fedb6 = t705;
    *(uint8_t*)0x7fff001fedb5 = t706;
    *(uint8_t*)0x7fff001fedb4 = t707;
    *(uint8_t*)0x7fff001fedb3 = t708;
    *(uint8_t*)0x7fff001fedb2 = t709;
    *(uint8_t*)0x7fff001fedb1 = t710;
    *(uint64_t*)0x7fff001fedb0 = v6975;

    // 0x141d25c51: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t711;
    *(uint8_t*)0x7fff001fedfe = t712;
    *(uint8_t*)0x7fff001fedfd = t713;
    *(uint8_t*)0x7fff001fedfc = t714;
    *(uint8_t*)0x7fff001fedfb = t715;
    *(uint8_t*)0x7fff001fedfa = t716;
    *(uint8_t*)0x7fff001fedf9 = t717;
    *(uint64_t*)0x7fff001fedf8 = v7098;

    // 0x141d25cba: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7199;

    // 0x141d25ccf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t718;
    *(uint8_t*)0x7fff001fee1e = t719;
    *(uint8_t*)0x7fff001fee1d = t720;
    *(uint8_t*)0x7fff001fee1c = t721;
    *(uint8_t*)0x7fff001fee1b = t722;
    *(uint8_t*)0x7fff001fee1a = t723;
    *(uint8_t*)0x7fff001fee19 = t724;
    *(uint64_t*)0x7fff001fee18 = v7233;

    // 0x141d25cf3: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t725;
    *(uint8_t*)0x7fff001fee76 = t726;
    *(uint8_t*)0x7fff001fee75 = t727;
    *(uint8_t*)0x7fff001fee74 = t728;
    *(uint8_t*)0x7fff001fee73 = t729;
    *(uint8_t*)0x7fff001fee72 = t730;
    *(uint8_t*)0x7fff001fee71 = t731;
    *(uint64_t*)0x7fff001fee70 = v7275;

    // 0x141d25d05: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t732;
    *(uint8_t*)0x7fff001fee8e = t733;
    *(uint8_t*)0x7fff001fee8d = t734;
    *(uint8_t*)0x7fff001fee8c = t735;
    *(uint8_t*)0x7fff001fee8b = t736;
    *(uint8_t*)0x7fff001fee8a = t737;
    *(uint8_t*)0x7fff001fee89 = t738;
    *(uint64_t*)0x7fff001fee88 = v7302;

    // 0x141d25d29: mov qword ptr [rsi + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t739;
    *(uint8_t*)0x7fff001feeee = t740;
    *(uint8_t*)0x7fff001feeed = t741;
    *(uint8_t*)0x7fff001feeec = t742;
    *(uint8_t*)0x7fff001feeeb = t743;
    *(uint8_t*)0x7fff001feeea = t744;
    *(uint8_t*)0x7fff001feee9 = t745;
    *(uint64_t*)0x7fff001feee8 = v7337;

    // 0x141d25d48: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t746;
    *(uint8_t*)0x7fff001fef2e = t747;
    *(uint8_t*)0x7fff001fef2d = t748;
    *(uint8_t*)0x7fff001fef2c = t749;
    *(uint8_t*)0x7fff001fef2b = t750;
    *(uint8_t*)0x7fff001fef2a = t751;
    *(uint8_t*)0x7fff001fef29 = t752;
    *(uint64_t*)0x7fff001fef28 = v7374;

    // 0x141d25dc7: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t753;
    *(uint8_t*)0x7fff001fef36 = t754;
    *(uint8_t*)0x7fff001fef35 = t755;
    *(uint8_t*)0x7fff001fef34 = t756;
    *(uint8_t*)0x7fff001fef33 = t757;
    *(uint8_t*)0x7fff001fef32 = t758;
    *(uint8_t*)0x7fff001fef31 = t759;
    *(uint64_t*)0x7fff001fef30 = v7505;

    // 0x141d25e0d: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t760;
    *(uint8_t*)0x7fff001fef3e = t761;
    *(uint8_t*)0x7fff001fef3d = t762;
    *(uint8_t*)0x7fff001fef3c = t763;
    *(uint8_t*)0x7fff001fef3b = t764;
    *(uint8_t*)0x7fff001fef3a = t765;
    *(uint8_t*)0x7fff001fef39 = t766;
    *(uint64_t*)0x7fff001fef38 = v7615;

    // 0x141d25e1b: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t767;
    *(uint8_t*)0x7fff001fef66 = t768;
    *(uint8_t*)0x7fff001fef65 = t769;
    *(uint8_t*)0x7fff001fef64 = t770;
    *(uint8_t*)0x7fff001fef63 = t771;
    *(uint8_t*)0x7fff001fef62 = t772;
    *(uint8_t*)0x7fff001fef61 = t773;
    *(uint64_t*)0x7fff001fef60 = v7634;

    // 0x141d25e33: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t774;
    *(uint8_t*)0x7fff001fefb6 = t775;
    *(uint8_t*)0x7fff001fefb5 = t776;
    *(uint8_t*)0x7fff001fefb4 = t777;
    *(uint8_t*)0x7fff001fefb3 = t778;
    *(uint8_t*)0x7fff001fefb2 = t779;
    *(uint8_t*)0x7fff001fefb1 = t780;
    *(uint64_t*)0x7fff001fefb0 = v7661;

    // 0x141d25e69: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t781;
    *(uint8_t*)0x7fff001fefde = t782;
    *(uint8_t*)0x7fff001fefdd = t783;
    *(uint8_t*)0x7fff001fefdc = t784;
    *(uint8_t*)0x7fff001fefdb = t785;
    *(uint8_t*)0x7fff001fefda = t786;
    *(uint8_t*)0x7fff001fefd9 = t787;
    *(uint64_t*)0x7fff001fefd8 = v7724;

    // 0x141d25ea0: mov qword ptr [rsi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t788;
    *(uint8_t*)0x7fff001fefe6 = t789;
    *(uint8_t*)0x7fff001fefe5 = t790;
    *(uint8_t*)0x7fff001fefe4 = t791;
    *(uint8_t*)0x7fff001fefe3 = t792;
    *(uint8_t*)0x7fff001fefe2 = t793;
    *(uint8_t*)0x7fff001fefe1 = t794;
    *(uint64_t*)0x7fff001fefe0 = v7779;

    // 0x1403924d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1403924de;

    // 0x1403924e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1403924ea;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t795;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t795;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t796;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t796;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t797;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t797;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t798;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t798;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t799;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t799;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t800;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t800;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t801;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t801;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t802;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t802;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t803;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t803;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t804;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t804;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t805;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t805;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t806;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t806;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t807;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t807;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t808;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t808;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t809;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t809;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t810;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t810;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t811;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t811;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t812;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t812;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t813;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t813;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t814;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t814;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t815;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t815;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t816;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t816;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t817;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t817;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t818;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t818;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t819;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t819;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t820;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t820;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t821;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t821;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t822;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t822;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t823;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t823;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t824;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t824;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t825;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t825;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t826;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t826;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t827;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t827;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t828;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t828;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;
```
