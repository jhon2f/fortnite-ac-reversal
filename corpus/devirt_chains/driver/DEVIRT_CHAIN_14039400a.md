# Devirtualized pseudocode — chain driver_14039400a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039400a` |
| seed | `0xe8ff3b469cec5167` |
| insns_emulated | `3281` |
| expected_insns | `783` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf79bb3e8d022c4f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 789 |
| raw mem_writes | 5846 |
| stmts after lifting | 1921 |
| constant-only writes before fold | 900 |
| constant-only writes after fold  | 900 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 408 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0xf79bb3e8d022b23a
   rcx = 0x4a757b55bcf62732
   rdx = 0x515894a7ba7b0f4e
   r12 = 0x8ce5246656cb2682
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf79bb3e8d022c4fa
```

## CSE common sub-expressions

```
    t1 = (v3012 ^ v3010)
    t2 = (v3014 * v3010)
    t3 = (v3025 >> 0x3c)
    t4 = (v3034 >> 0x20)
    t5 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
    t6 = (v3052 ^ v3050)
    t7 = (v3054 * v3050)
    t8 = (v3065 >> 0x3c)
    t9 = (v3074 >> 0x20)
   t10 = (v3076 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
   t11 = (v3043 ^ v3021)
   t12 = (v3083 ^ v3061)
   t13 = (v3090 * v3010)
   t14 = (v3097 * v3050)
   t15 = (v3104 ^ v3108)
   t16 = (v3119 + v3112)
   t17 = (v3131 ^ v3129)
   t18 = (v3133 * v3129)
   t19 = (v3144 >> 0x3c)
   t20 = (v3153 >> 0x20)
   t21 = (v3155 >> (zext<64>(extract<7:0>(v3146)) & 0x3f))
   t22 = (v3162 ^ v3140)
   t23 = (v3169 * v3129)
   t24 = (v3176 ^ v3108)
   t25 = (v3187 ^ v3180)
   t26 = (v3198 ^ v3196)
   t27 = (v3200 * v3196)
   t28 = (v3211 >> 0x3c)
   t29 = (v3220 >> 0x20)
   t30 = (v3222 >> (zext<64>(extract<7:0>(v3213)) & 0x3f))
   t31 = (v3229 ^ v3207)
   t32 = (v3236 * v3196)
   t33 = (v3243 ^ v3108)
   t34 = (v3254 ^ v3247)
   t35 = (v3256 | v3189)
   t36 = concat(0x0, ((v3275 == 1) ? 0x1 : 0x0))
   t37 = (v3281 ^ v3279)
   t38 = (v3283 * v3279)
   t39 = (v3294 >> 0x3c)
   t40 = (v3303 >> 0x20)
   t41 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t42 = (v3312 ^ v3290)
   t43 = (v3319 * v3279)
   t44 = (v3326 ^ v3108)
   t45 = concat(0x0, ((v3345 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3351)
   t47 = (v3352 * v3121)
   t48 = (v3380 ^ v3378)
   t49 = (v3382 * v3378)
   t50 = (v3393 >> 0x3c)
   t51 = (v3402 >> 0x20)
   t52 = (v3404 >> (zext<64>(extract<7:0>(v3395)) & 0x3f))
   t53 = (v3411 ^ v3389)
   t54 = (v3427 ^ v3425)
   t55 = (v3429 * v3425)
   t56 = (v3440 >> 0x3c)
   t57 = (v3449 >> 0x20)
   t58 = (v3451 >> (zext<64>(extract<7:0>(v3442)) & 0x3f))
   t59 = (v3418 * v3378)
   t60 = (v3458 ^ v3436)
   t61 = (v3469 * v3425)
   t62 = (v3465 ^ v3476)
   t63 = (v3489 ^ v3487)
   t64 = (v3502 * v3487)
   t65 = (v3513 >> 0x3c)
   t66 = (v3522 >> 0x20)
   t67 = (v3524 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t68 = (v3538 ^ v3480)
   t69 = (v3531 ^ v3509)
   t70 = (v3547 * v3487)
   t71 = (v3554 ^ v3476)
   t72 = (v3578 ^ v3558)
   t73 = (v3587 + v3365)
   t74 = (v3580 | v3540)
   t75 = concat(extract<63:8>(v3623), ((v3628 == 1) ? 0x1 : 0x0))
   t76 = (v3359 ^ v3010)
   t77 = (v3632 * v3010)
   t78 = (v3643 >> 0x3c)
   t79 = (v3652 >> 0x20)
   t80 = (v3654 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t81 = (v3661 ^ v3639)
   t82 = (v3668 * v3010)
   t83 = concat(extract<63:8>(v3623), 0x0)
   t84 = (v3675 ^ v3565)
   t85 = concat(0x0, ((v3701 == 1) ? 0x1 : 0x0))
   t86 = (v3731 ^ v3729)
   t87 = (v3733 * v3729)
   t88 = (v3744 >> 0x3c)
   t89 = (v3753 >> 0x20)
   t90 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t91 = (v3762 ^ v3740)
   t92 = (v3780 ^ v3778)
   t93 = (v3782 * v3778)
   t94 = (v3793 >> 0x3c)
   t95 = (v3802 >> 0x20)
   t96 = (v3804 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t97 = (v3776 * v3729)
   t98 = (v3811 ^ v3789)
   t99 = (v3822 * v3778)
  t100 = (v3829 ^ v3818)
  t101 = (v3842 ^ v3840)
  t102 = (v3855 * v3840)
  t103 = (v3866 >> 0x3c)
  t104 = (v3875 >> 0x20)
  t105 = (v3877 >> (zext<64>(extract<7:0>(v3868)) & 0x3f))
  t106 = (v3891 ^ v3833)
  t107 = (v3884 ^ v3862)
  t108 = (v3900 * v3840)
  t109 = (v3907 ^ v3818)
  t110 = (v3929 ^ v3911)
  t111 = (v3931 | v3893)
  t112 = concat(extract<63:8>(v3949), ((v3954 == 1) ? 0x1 : 0x0))
  t113 = (v2879 ^ v3958)
  t114 = (v3960 * v3958)
  t115 = (v3971 >> 0x3c)
  t116 = (v3980 >> 0x20)
  t117 = (v3982 >> (zext<64>(extract<7:0>(v3973)) & 0x3f))
  t118 = (v3989 ^ v3967)
  t119 = (v3996 * v3958)
  t120 = concat(extract<63:8>(v3949), 0x0)
  t121 = (v4003 ^ v3818)
  t122 = concat(0x0, ((v4031 == 1) ? 0x1 : 0x0))
  t123 = (v4828 ^ v4824)
  t124 = (v4830 * v4824)
  t125 = (v4841 >> 0x3c)
  t126 = (v4850 >> 0x20)
  t127 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
  t128 = (v4859 ^ v4837)
  t129 = (v4875 ^ v4873)
  t130 = (v4877 * v4873)
  t131 = (v4888 >> 0x3c)
  t132 = (v4897 >> 0x20)
  t133 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
  t134 = (v4866 * v4824)
  t135 = (v4906 ^ v4884)
  t136 = (v4917 * v4873)
  t137 = (v4924 ^ v4913)
  t138 = (v4937 ^ v4935)
  t139 = (v4939 * v4935)
  t140 = (v4950 >> 0x3c)
  t141 = (v4959 >> 0x20)
  t142 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
  t143 = (v4975 ^ v4928)
  t144 = (v4968 ^ v4946)
  t145 = (v4997 * v4935)
  t146 = (v5004 ^ v4913)
  t147 = (v5015 ^ v5008)
  t148 = -(v5061)
  t149 = (v5082 - v5059)
  t150 = (v5084 + 0xe7ffa)
  t151 = (v5106 | v5024)
  t152 = concat(0x0, ((v5113 == 1) ? 0x1 : 0x0))
  t153 = (v5119 ^ v5117)
  t154 = (v5121 * v5117)
  t155 = (v5132 >> 0x3c)
  t156 = (v5141 >> 0x20)
  t157 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
  t158 = (v5150 ^ v5128)
  t159 = (v5170 * v5117)
  t160 = concat(0x0, (0x1 & ((v5113 == 1) ? 0x1 : 0x0)))
  t161 = (v5177 ^ v4913)
  t162 = (v5197 ^ v5190)
  t163 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5222)
  t165 = zext<?>(v5225)
  t166 = (v5237 ^ v5235)
  t167 = (v5239 * v5235)
  t168 = (v5250 >> 0x3c)
  t169 = (v5259 >> 0x20)
  t170 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
  t171 = (v5268 ^ v5246)
  t172 = (v5275 * v5235)
  t173 = (v5282 ^ v4913)
  t174 = (v5286 - v5092)
  t175 = (v5301 - v5102)
  t176 = (v5311 + v5303)
  t177 = (v5332 ^ v5330)
  t178 = (v5334 * v5330)
  t179 = (v5345 >> 0x3c)
  t180 = (v5354 >> 0x20)
  t181 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t182 = (v5313 * v5233)
  t183 = (v5370 + v5102)
  t184 = (v5363 ^ v5341)
  t185 = (v5384 * v5330)
  t186 = (v5397 ^ v5395)
  t187 = (v5399 * v5395)
  t188 = (v5410 >> 0x3c)
  t189 = (v5419 >> 0x20)
  t190 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t191 = (v5391 ^ v3476)
  t192 = (v5435 - v5092)
  t193 = (v5428 ^ v5406)
  t194 = (v5461 * v5395)
  t195 = (v5468 ^ v3818)
  t196 = (v5492 - v5376)
  t197 = (v5502 + v5494)
  t198 = (v5516 - v5376)
  t199 = (v5526 + v5534)
  t200 = (v5472 + v5494)
  t201 = (v5568 + v5560)
  t202 = (v5608 + v5600)
  t203 = (v5376 + v3589)
  t204 = (v5642 + v5634)
  t205 = (v5675 & v4826)
  t206 = (v5677 + v5677)
  t207 = (v5692 + v4826)
  t208 = (v5694 - v5684)
  t209 = (v5714 & v5712)
  t210 = (v5702 & v5712)
  t211 = (v5730 >> 0x2a)
  t212 = (v4826 >> 0x29)
  t213 = zext<?>(v5746)
  t214 = zext<?>(v5762)
  t215 = (v5704 & v5712)
  t216 = zext<?>(v5786)
  t217 = zext<?>(v5795)
  t218 = (v5796 << 0x2a)
  t219 = (v5804 | v5771)
  t220 = concat(extract<63:8>(v5716), 0x0)
  t221 = concat(extract<63:8>(v5771), 0xb8)
  t222 = (v5880 - v5811)
  t223 = (v5873 * v5882)
  t224 = (v5894 - v5811)
  t225 = (v5934 * v5925)
  t226 = (v5925 * v5896)
  t227 = (v5940 - v5890)
  t228 = (v5882 - v5890)
  t229 = (v5811 + v5890)
  t230 = (v5942 + v5811)
  t231 = (v6040 | v4977)
  t232 = (v6042 | v5017)
  t233 = concat(extract<63:8>(v6051), ((v6064 == 0) ? 0x1 : 0x0))
  t234 = zext<?>(v6126)
  t235 = zext<?>(v6129)
  t236 = (v6244 * v6246)
  t237 = (v6264 + v5293)
  t238 = (v6266 * v6274)
  t239 = (v6280 - v6276)
  t240 = (v6290 + v6282)
  t241 = (v6306 - v6276)
  t242 = (v6316 + v6324)
  t243 = (v6350 * v6274)
  t244 = (v5853 * v6254)
  t245 = (v6256 - v6362)
  t246 = (v6344 - v6358)
  t247 = (v6388 + v6380)
  t248 = (v6254 - v6362)
  t249 = (v6276 + v3589)
  t250 = (v6504 + v6496)
  t251 = (v6541 + v6533)
  t252 = (v6555 + v6358)
  t253 = (v6595 + v6587)
  t254 = (v6597 + v5656)
  t255 = zext<?>(v6811)
  t256 = zext<?>(v6814)
  t257 = (v6821 * v6819)
  t258 = (v6827 >> 0x20)
  t259 = (v6836 >> 0x3c)
  t260 = (v6829 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t261 = (v6845 ^ v6823)
  t262 = (v6854 * v6819)
  t263 = (v6861 ^ v6817)
  t264 = (v6872 * v6865)
  t265 = (v6878 ^ v6817)
  t266 = (v6880 ^ v6874)
  t267 = (v6894 * v6865)
  t268 = (v6900 ^ v6896)
  t269 = (v6852 * v6865)
  t270 = (v6913 - v6909)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2403)
  t335 = extract<55:48>(v2403)
  t336 = extract<47:40>(v2403)
  t337 = extract<39:32>(v2403)
  t338 = extract<31:24>(v2403)
  t339 = extract<23:16>(v2403)
  t340 = extract<15:8>(v2403)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = (v3330 - v3337)
  t356 = (extract<31:0>(v3349) & extract<31:0>(v3277))
  t357 = extract<63:56>(v3361)
  t358 = extract<55:48>(v3361)
  t359 = extract<47:40>(v3361)
  t360 = extract<39:32>(v3361)
  t361 = extract<31:24>(v3361)
  t362 = extract<23:16>(v3361)
  t363 = extract<15:8>(v3361)
  t364 = extract<63:56>(v3359)
  t365 = extract<55:48>(v3359)
  t366 = extract<47:40>(v3359)
  t367 = extract<39:32>(v3359)
  t368 = extract<31:24>(v3359)
  t369 = extract<23:16>(v3359)
  t370 = extract<15:8>(v3359)
  t371 = extract<63:56>(v3476)
  t372 = extract<55:48>(v3476)
  t373 = extract<47:40>(v3476)
  t374 = extract<39:32>(v3476)
  t375 = extract<31:24>(v3476)
  t376 = extract<23:16>(v3476)
  t377 = extract<15:8>(v3476)
  t378 = extract<63:56>(v3589)
  t379 = extract<55:48>(v3589)
  t380 = extract<47:40>(v3589)
  t381 = extract<39:32>(v3589)
  t382 = extract<31:24>(v3589)
  t383 = extract<23:16>(v3589)
  t384 = extract<15:8>(v3589)
  t385 = (v3686 - v3693)
  t386 = extract<63:56>(v2879)
  t387 = extract<55:48>(v2879)
  t388 = extract<47:40>(v2879)
  t389 = extract<39:32>(v2879)
  t390 = extract<31:24>(v2879)
  t391 = extract<23:16>(v2879)
  t392 = extract<15:8>(v2879)
  t393 = extract<63:56>(v3818)
  t394 = extract<55:48>(v3818)
  t395 = extract<47:40>(v3818)
  t396 = extract<39:32>(v3818)
  t397 = extract<31:24>(v3818)
  t398 = extract<23:16>(v3818)
  t399 = extract<15:8>(v3818)
  t400 = (v4016 - v4023)
  t401 = extract<63:56>(v4147)
  t402 = extract<55:48>(v4147)
  t403 = extract<47:40>(v4147)
  t404 = extract<39:32>(v4147)
  t405 = extract<31:24>(v4147)
  t406 = extract<23:16>(v4147)
  t407 = extract<15:8>(v4147)
  t408 = extract<63:56>(v4162)
  t409 = extract<55:48>(v4162)
  t410 = extract<47:40>(v4162)
  t411 = extract<39:32>(v4162)
  t412 = extract<31:24>(v4162)
  t413 = extract<23:16>(v4162)
  t414 = extract<15:8>(v4162)
  t415 = extract<63:56>(v4179)
  t416 = extract<55:48>(v4179)
  t417 = extract<47:40>(v4179)
  t418 = extract<39:32>(v4179)
  t419 = extract<31:24>(v4179)
  t420 = extract<23:16>(v4179)
  t421 = extract<15:8>(v4179)
  t422 = extract<63:56>(v4564)
  t423 = extract<55:48>(v4564)
  t424 = extract<47:40>(v4564)
  t425 = extract<39:32>(v4564)
  t426 = extract<31:24>(v4564)
  t427 = extract<23:16>(v4564)
  t428 = extract<15:8>(v4564)
  t429 = extract<63:56>(v4977)
  t430 = extract<55:48>(v4977)
  t431 = extract<47:40>(v4977)
  t432 = extract<39:32>(v4977)
  t433 = extract<31:24>(v4977)
  t434 = extract<23:16>(v4977)
  t435 = extract<15:8>(v4977)
  t436 = extract<63:56>(v5017)
  t437 = extract<55:48>(v5017)
  t438 = extract<47:40>(v5017)
  t439 = extract<39:32>(v5017)
  t440 = extract<31:24>(v5017)
  t441 = extract<23:16>(v5017)
  t442 = extract<15:8>(v5017)
  t443 = extract<63:56>(v5063)
  t444 = extract<55:48>(v5063)
  t445 = extract<47:40>(v5063)
  t446 = extract<39:32>(v5063)
  t447 = extract<31:24>(v5063)
  t448 = extract<23:16>(v5063)
  t449 = extract<15:8>(v5063)
  t450 = extract<63:56>(v5199)
  t451 = extract<55:48>(v5199)
  t452 = extract<47:40>(v5199)
  t453 = extract<39:32>(v5199)
  t454 = extract<31:24>(v5199)
  t455 = extract<23:16>(v5199)
  t456 = extract<15:8>(v5199)
  t457 = (0x1 & ((v5113 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v5221)
  t459 = (extract<31:0>(v5219) & v5222)
  t460 = extract<63:56>(v5442)
  t461 = extract<55:48>(v5442)
  t462 = extract<47:40>(v5442)
  t463 = extract<39:32>(v5442)
  t464 = extract<31:24>(v5442)
  t465 = extract<23:16>(v5442)
  t466 = extract<15:8>(v5442)
  t467 = extract<63:56>(v5656)
  t468 = extract<55:48>(v5656)
  t469 = extract<47:40>(v5656)
  t470 = extract<39:32>(v5656)
  t471 = extract<31:24>(v5656)
  t472 = extract<23:16>(v5656)
  t473 = extract<15:8>(v5656)
  t474 = (extract<31:0>(v5739) & 0x1fdc71)
  t475 = (v5723 - v5716)
  t476 = (extract<31:0>(v5732) + zext<?>(v5756))
  t477 = (v5723 - v5771)
  t478 = (v5762 - (v5746 + zext<?>(v5780)))
  t479 = (v5786 + 0xfee38)
  t480 = extract<63:56>(v5374)
  t481 = extract<55:48>(v5374)
  t482 = extract<47:40>(v5374)
  t483 = extract<39:32>(v5374)
  t484 = extract<31:24>(v5225)
  t485 = extract<23:16>(v5225)
  t486 = extract<15:8>(v5225)
  t487 = extract<63:56>(v6068)
  t488 = extract<55:48>(v6068)
  t489 = extract<47:40>(v6068)
  t490 = extract<39:32>(v6068)
  t491 = extract<31:24>(v6068)
  t492 = extract<23:16>(v6068)
  t493 = extract<15:8>(v6068)
  t494 = extract<63:56>(v6000)
  t495 = extract<55:48>(v6000)
  t496 = extract<47:40>(v6000)
  t497 = extract<39:32>(v6000)
  t498 = extract<31:24>(v6000)
  t499 = extract<23:16>(v6000)
  t500 = extract<15:8>(v6000)
  t501 = extract<63:56>(v6051)
  t502 = extract<55:48>(v6051)
  t503 = extract<47:40>(v6051)
  t504 = extract<39:32>(v6051)
  t505 = extract<31:24>(v6051)
  t506 = extract<23:16>(v6051)
  t507 = extract<15:8>(v6051)
  t508 = extract<63:56>(v6025)
  t509 = extract<55:48>(v6025)
  t510 = extract<47:40>(v6025)
  t511 = extract<39:32>(v6025)
  t512 = extract<31:24>(v6025)
  t513 = extract<23:16>(v6025)
  t514 = extract<15:8>(v6025)
  t515 = ((v6064 == 0) ? 0x1 : 0x0)
  t516 = zext<?>(v6125)
  t517 = (v6126 & 0xb8)
  t518 = extract<63:56>(v6231)
  t519 = extract<55:48>(v6231)
  t520 = extract<47:40>(v6231)
  t521 = extract<39:32>(v6231)
  t522 = extract<31:24>(v6231)
  t523 = extract<23:16>(v6231)
  t524 = extract<15:8>(v6231)
  t525 = extract<63:56>(v6469)
  t526 = extract<55:48>(v6469)
  t527 = extract<47:40>(v6469)
  t528 = extract<39:32>(v6469)
  t529 = extract<31:24>(v6469)
  t530 = extract<23:16>(v6469)
  t531 = extract<15:8>(v6469)
  t532 = extract<63:56>(v6514)
  t533 = extract<55:48>(v6514)
  t534 = extract<47:40>(v6514)
  t535 = extract<39:32>(v6514)
  t536 = extract<31:24>(v6514)
  t537 = extract<23:16>(v6514)
  t538 = extract<15:8>(v6514)
  t539 = extract<63:56>(v6677)
  t540 = extract<55:48>(v6677)
  t541 = extract<47:40>(v6677)
  t542 = extract<39:32>(v6677)
  t543 = extract<31:24>(v6677)
  t544 = extract<23:16>(v6677)
  t545 = extract<15:8>(v6677)
  t546 = extract<63:56>(v6653)
  t547 = extract<55:48>(v6653)
  t548 = extract<47:40>(v6653)
  t549 = extract<39:32>(v6653)
  t550 = extract<31:24>(v6653)
  t551 = extract<23:16>(v6653)
  t552 = extract<15:8>(v6653)
  t553 = extract<63:56>(v6661)
  t554 = extract<55:48>(v6661)
  t555 = extract<47:40>(v6661)
  t556 = extract<39:32>(v6661)
  t557 = extract<31:24>(v6661)
  t558 = extract<23:16>(v6661)
  t559 = extract<15:8>(v6661)
  t560 = extract<63:56>(v6693)
  t561 = extract<55:48>(v6693)
  t562 = extract<47:40>(v6693)
  t563 = extract<39:32>(v6693)
  t564 = extract<31:24>(v6693)
  t565 = extract<23:16>(v6693)
  t566 = extract<15:8>(v6693)
  t567 = extract<63:56>(v6683)
  t568 = extract<55:48>(v6683)
  t569 = extract<47:40>(v6683)
  t570 = extract<39:32>(v6683)
  t571 = extract<31:24>(v6683)
  t572 = extract<23:16>(v6683)
  t573 = extract<15:8>(v6683)
  t574 = extract<63:56>(v6691)
  t575 = extract<55:48>(v6691)
  t576 = extract<47:40>(v6691)
  t577 = extract<39:32>(v6691)
  t578 = extract<31:24>(v6691)
  t579 = extract<23:16>(v6691)
  t580 = extract<15:8>(v6691)
  t581 = extract<31:0>(v6697)
  t582 = extract<31:0>(v6647)
  t583 = extract<7:0>(v6915)
  t584 = (0x2 * extract<7:0>(v6915))
  t585 = (0x3 * extract<7:0>(v6915))
  t586 = (0x4 * extract<7:0>(v6915))
  t587 = (0x5 * extract<7:0>(v6915))
  t588 = (0x6 * extract<7:0>(v6915))
  t589 = (0x7 * extract<7:0>(v6915))
  t590 = (0x8 * extract<7:0>(v6915))
  t591 = (0x9 * extract<7:0>(v6915))
  t592 = (0xa * extract<7:0>(v6915))
  t593 = (0xb * extract<7:0>(v6915))
  t594 = (0xc * extract<7:0>(v6915))
  t595 = (0xd * extract<7:0>(v6915))
  t596 = (0xe * extract<7:0>(v6915))
  t597 = (0xf * extract<7:0>(v6915))
  t598 = (0x10 * extract<7:0>(v6915))
  t599 = (0x11 * extract<7:0>(v6915))
  t600 = (0x12 * extract<7:0>(v6915))
  t601 = (0x13 * extract<7:0>(v6915))
  t602 = (0x14 * extract<7:0>(v6915))
  t603 = (0x15 * extract<7:0>(v6915))
  t604 = (0x16 * extract<7:0>(v6915))
  t605 = (0x17 * extract<7:0>(v6915))
  t606 = (0x18 * extract<7:0>(v6915))
  t607 = (0x19 * extract<7:0>(v6915))
  t608 = (0x1a * extract<7:0>(v6915))
  t609 = (0x1b * extract<7:0>(v6915))
  t610 = (0x1c * extract<7:0>(v6915))
  t611 = (0x1d * extract<7:0>(v6915))
  t612 = (0x1e * extract<7:0>(v6915))
  t613 = (0x1f * extract<7:0>(v6915))
  t614 = (0x20 * extract<7:0>(v6915))
  t615 = (0x21 * extract<7:0>(v6915))
  t616 = (0x22 * extract<7:0>(v6915))
  t617 = (0x23 * extract<7:0>(v6915))
  t618 = (0x24 * extract<7:0>(v6915))
  t619 = (0x25 * extract<7:0>(v6915))
  t620 = (0x26 * extract<7:0>(v6915))
  t621 = (0x27 * extract<7:0>(v6915))
  t622 = (0x28 * extract<7:0>(v6915))
  t623 = (0x29 * extract<7:0>(v6915))
  t624 = (0x2a * extract<7:0>(v6915))
  t625 = (0x2b * extract<7:0>(v6915))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f53b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427a38ff: mov rbp, rsp
    rbp = v2770;

    // 0x1427a3909: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1427a3911: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1427a3967: mov rdi, rax
    rdi = v2875;

    // 0x1427a396a: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1427a399b: mov rdx, rax
    rdx = v2875;

    // 0x1427a39ac: add r8, rcx
    r8 = v2953;

    // 0x1427a39d3: mov r8, r13
    r8 = v2879;

    // 0x1427a39d6: xor r8, rsi
    r8 = t1;

    // 0x1427a39d9: imul r8, rsi
    r8 = t2;

    // 0x1427a39dd: mov rcx, r8
    rcx = v3021;

    // 0x1427a39e0: shr rcx, 0x3c
    rcx = t3;

    // 0x1427a39e4: mov r9, r8
    r9 = v3021;

    // 0x1427a39e7: shr r9, 0x20
    r9 = t4;

    // 0x1427a39eb: shr r9, cl
    r9 = t5;

    // 0x1427a39f8: mov r11, r13
    r11 = v2879;

    // 0x1427a39fb: xor r11, r10
    r11 = t6;

    // 0x1427a39fe: imul r11, r10
    r11 = t7;

    // 0x1427a3a02: mov rcx, r11
    rcx = v3061;

    // 0x1427a3a05: shr rcx, 0x3c
    rcx = t8;

    // 0x1427a3a09: mov rdi, r11
    rdi = v3061;

    // 0x1427a3a0c: shr rdi, 0x20
    rdi = t9;

    // 0x1427a3a10: shr rdi, cl
    rdi = t10;

    // 0x1427a3a13: xor r9, r8
    r9 = t11;

    // 0x1427a3a16: xor rdi, r11
    rdi = t12;

    // 0x1427a3a19: imul r9, rsi
    r9 = t13;

    // 0x1427a3a1d: imul rdi, r10
    rdi = t14;

    // 0x1427a3a21: xor r9, rdi
    r9 = t15;

    // 0x1427a3a2e: add r8, r9
    r8 = t16;

    // 0x1427a3a3b: mov r10, r13
    r10 = v2879;

    // 0x1427a3a3e: xor r10, r9
    r10 = t17;

    // 0x1427a3a41: imul r10, r9
    r10 = t18;

    // 0x1427a3a45: mov rcx, r10
    rcx = v3140;

    // 0x1427a3a48: shr rcx, 0x3c
    rcx = t19;

    // 0x1427a3a4c: mov r11, r10
    r11 = v3140;

    // 0x1427a3a4f: shr r11, 0x20
    r11 = t20;

    // 0x1427a3a53: shr r11, cl
    r11 = t21;

    // 0x1427a3a56: xor r11, r10
    r11 = t22;

    // 0x1427a3a59: imul r11, r9
    r11 = t23;

    // 0x1427a3a5d: xor r11, rdi
    r11 = t24;

    // 0x1427a3a6a: xor r10, r11
    r10 = t25;

    // 0x1427a3a77: mov r11, r13
    r11 = v2879;

    // 0x1427a3a7a: xor r11, r9
    r11 = t26;

    // 0x1427a3a7d: imul r11, r9
    r11 = t27;

    // 0x1427a3a81: mov rcx, r11
    rcx = v3207;

    // 0x1427a3a84: shr rcx, 0x3c
    rcx = t28;

    // 0x1427a3a88: mov rbx, r11
    rbx = v3207;

    // 0x1427a3a8b: shr rbx, 0x20
    rbx = t29;

    // 0x1427a3a8f: shr rbx, cl
    rbx = t30;

    // 0x1427a3a92: xor rbx, r11
    rbx = t31;

    // 0x1427a3a95: imul rbx, r9
    rbx = t32;

    // 0x1427a3a99: xor rbx, rdi
    rbx = t33;

    // 0x1427a3aa6: xor rcx, rbx
    rcx = t34;

    // 0x1427a3aac: or rcx, r10
    rcx = t35;

    // 0x1427a3aaf: sete r9b
    r9 = t36;

    // 0x1427a3abd: mov r11, r13
    r11 = v2879;

    // 0x1427a3ac0: xor r11, r10
    r11 = t37;

    // 0x1427a3ac3: imul r11, r10
    r11 = t38;

    // 0x1427a3ac7: mov rcx, r11
    rcx = v3290;

    // 0x1427a3aca: shr rcx, 0x3c
    rcx = t39;

    // 0x1427a3ace: mov r15, r11
    r15 = v3290;

    // 0x1427a3ad1: shr r15, 0x20
    r15 = t40;

    // 0x1427a3ad5: shr r15, cl
    r15 = t41;

    // 0x1427a3ad8: xor r15, r11
    r15 = t42;

    // 0x1427a3adb: imul r15, r10
    r15 = t43;

    // 0x1427a3adf: xor r15, rdi
    r15 = t44;

    // 0x1427a3af4: sete cl
    rcx = t45;

    // 0x1427a3af7: and ecx, r9d
    rcx = t46;

    // 0x1427a3afa: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1427a3b02: imul rcx, r8
    rcx = t47;

    // 0x1427a3b06: mov rbx, rcx
    rbx = v3361;

    // 0x1427a3b17: mov r9, rax
    r9 = v3359;

    // 0x1427a3b1a: xor r9, r8
    r9 = t48;

    // 0x1427a3b1d: imul r9, r8
    r9 = t49;

    // 0x1427a3b21: mov rcx, r9
    rcx = v3389;

    // 0x1427a3b24: shr rcx, 0x3c
    rcx = t50;

    // 0x1427a3b28: mov rdi, r9
    rdi = v3389;

    // 0x1427a3b2b: shr rdi, 0x20
    rdi = t51;

    // 0x1427a3b2f: shr rdi, cl
    rdi = t52;

    // 0x1427a3b32: xor rdi, r9
    rdi = t53;

    // 0x1427a3b3f: mov r11, rax
    r11 = v3359;

    // 0x1427a3b42: xor r11, r9
    r11 = t54;

    // 0x1427a3b45: imul r11, r9
    r11 = t55;

    // 0x1427a3b49: mov rcx, r11
    rcx = v3436;

    // 0x1427a3b4c: shr rcx, 0x3c
    rcx = t56;

    // 0x1427a3b50: mov r10, r11
    r10 = v3436;

    // 0x1427a3b53: shr r10, 0x20
    r10 = t57;

    // 0x1427a3b57: shr r10, cl
    r10 = t58;

    // 0x1427a3b5a: imul rdi, r8
    rdi = t59;

    // 0x1427a3b5e: xor r10, r11
    r10 = t60;

    // 0x1427a3b61: imul r10, r9
    r10 = t61;

    // 0x1427a3b65: xor rdi, r10
    rdi = t62;

    // 0x1427a3b72: mov r9, rax
    r9 = v3359;

    // 0x1427a3b7c: xor r9, r8
    r9 = t63;

    // 0x1427a3b7f: imul r9, r8
    r9 = t64;

    // 0x1427a3b83: mov rcx, r9
    rcx = v3509;

    // 0x1427a3b86: shr rcx, 0x3c
    rcx = t65;

    // 0x1427a3b8a: mov r11, r9
    r11 = v3509;

    // 0x1427a3b8d: shr r11, 0x20
    r11 = t66;

    // 0x1427a3b91: shr r11, cl
    r11 = t67;

    // 0x1427a3b9e: xor rcx, rdi
    rcx = t68;

    // 0x1427a3ba1: xor r11, r9
    r11 = t69;

    // 0x1427a3ba4: imul r11, r8
    r11 = t70;

    // 0x1427a3ba8: xor r11, r10
    r11 = t71;

    // 0x1427a3bab: mov r15, r10
    r15 = v3476;

    // 0x1427a3bbc: xor rdi, r11
    rdi = t72;

    // 0x1427a3bbf: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1427a3bc3: add r8, rbx
    r8 = t73;

    // 0x1427a3bd8: or rdi, rcx
    rdi = t74;

    // 0x1427a3bdb: sete dil
    rdi = t75;

    // 0x1427a3bdf: xor rax, rsi
    rax = t76;

    // 0x1427a3be2: imul rax, rsi
    rax = t77;

    // 0x1427a3be6: mov rcx, rax
    rcx = v3639;

    // 0x1427a3be9: shr rcx, 0x3c
    rcx = t78;

    // 0x1427a3bed: mov r9, rax
    r9 = v3639;

    // 0x1427a3bf0: shr r9, 0x20
    r9 = t79;

    // 0x1427a3bf4: shr r9, cl
    r9 = t80;

    // 0x1427a3bf7: xor r9, rax
    r9 = t81;

    // 0x1427a3bfa: imul r9, rsi
    r9 = t82;

    // 0x1427a3bfe: and dil, dl
    rdi = t83;

    // 0x1427a3c01: xor r9, r15
    r9 = t84;

    // 0x1427a3c16: sete sil
    rsi = t85;

    // 0x1427a3c20: mov r9, rsi
    r9 = v3709;

    // 0x1427a3c31: mov rdi, r13
    rdi = v2879;

    // 0x1427a3c34: xor rdi, rsi
    rdi = t86;

    // 0x1427a3c37: imul rdi, rsi
    rdi = t87;

    // 0x1427a3c3b: mov rcx, rdi
    rcx = v3740;

    // 0x1427a3c3e: shr rcx, 0x3c
    rcx = t88;

    // 0x1427a3c42: mov r8, rdi
    r8 = v3740;

    // 0x1427a3c45: shr r8, 0x20
    r8 = t89;

    // 0x1427a3c49: shr r8, cl
    r8 = t90;

    // 0x1427a3c4c: xor r8, rdi
    r8 = t91;

    // 0x1427a3c4f: mov rbx, r8
    rbx = v3769;

    // 0x1427a3c5c: mov r11, r13
    r11 = v2879;

    // 0x1427a3c5f: xor r11, r8
    r11 = t92;

    // 0x1427a3c62: imul r11, r8
    r11 = t93;

    // 0x1427a3c66: mov rcx, r11
    rcx = v3789;

    // 0x1427a3c69: shr rcx, 0x3c
    rcx = t94;

    // 0x1427a3c6d: mov rdi, r11
    rdi = v3789;

    // 0x1427a3c70: shr rdi, 0x20
    rdi = t95;

    // 0x1427a3c74: shr rdi, cl
    rdi = t96;

    // 0x1427a3c77: imul rbx, rsi
    rbx = t97;

    // 0x1427a3c7b: xor rdi, r11
    rdi = t98;

    // 0x1427a3c7e: imul rdi, r8
    rdi = t99;

    // 0x1427a3c82: xor rdi, rbx
    rdi = t100;

    // 0x1427a3c8f: mov r8, r13
    r8 = v2879;

    // 0x1427a3c96: xor r8, rsi
    r8 = t101;

    // 0x1427a3c99: imul r8, rsi
    r8 = t102;

    // 0x1427a3c9d: mov rcx, r8
    rcx = v3862;

    // 0x1427a3ca0: shr rcx, 0x3c
    rcx = t103;

    // 0x1427a3ca4: mov r11, r8
    r11 = v3862;

    // 0x1427a3ca7: shr r11, 0x20
    r11 = t104;

    // 0x1427a3cab: shr r11, cl
    r11 = t105;

    // 0x1427a3cb8: xor rcx, rdi
    rcx = t106;

    // 0x1427a3cbb: xor r11, r8
    r11 = t107;

    // 0x1427a3cbe: imul r11, rsi
    r11 = t108;

    // 0x1427a3cc2: xor r11, rbx
    r11 = t109;

    // 0x1427a3cd6: xor rdi, r11
    rdi = t110;

    // 0x1427a3cdc: mov rax, qword ptr [rbp - 0x30]
    rax = v2997;

    // 0x1427a3ce3: or rdi, rcx
    rdi = t111;

    // 0x1427a3ce6: sete dil
    rdi = t112;

    // 0x1427a3cf4: xor r13, r8
    r13 = t113;

    // 0x1427a3cf7: imul r13, r8
    r13 = t114;

    // 0x1427a3cfb: mov rcx, r13
    rcx = v3967;

    // 0x1427a3cfe: shr rcx, 0x3c
    rcx = t115;

    // 0x1427a3d02: mov r15, r13
    r15 = v3967;

    // 0x1427a3d05: shr r15, 0x20
    r15 = t116;

    // 0x1427a3d09: shr r15, cl
    r15 = t117;

    // 0x1427a3d0c: xor r15, r13
    r15 = t118;

    // 0x1427a3d0f: imul r15, r8
    r15 = t119;

    // 0x1427a3d13: and dil, al
    rdi = t120;

    // 0x1427a3d16: mov r13, rax
    r13 = v3940;

    // 0x1427a3d19: xor r15, rbx
    r15 = t121;

    // 0x1427a3d2e: sete al
    rax = t122;

    // 0x1427a3d46: or rax, rcx
    rax = v4057;

    // 0x1427a3d60: or rcx, r9
    rcx = v4110;

    // 0x1427a3d63: or rcx, rax
    rcx = v4117;

    // 0x1427a3d70: imul rdx, rcx
    rdx = v4131;

    // 0x1427a3d81: imul rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1427a3d91: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427a3d9d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1427a3da5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1427a3dad: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1427a3dbc: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1427a3dcb: mov rax, qword ptr [rbp - 0x48]
    rax = v2961;

    // 0x1427a3dd2: mov r9, rsi
    r9 = v4177;

    // 0x1427a3def: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x1427a3e09: mov r10, qword ptr [rbp - 0x38]
    r10 = v2898;

    // 0x1427a3e0d: imul rsi, r10
    rsi = v4253;

    // 0x1427a3e48: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2875;

    // 0x1427a3e50: sub rdx, r8
    rdx = v4321;

    // 0x1427a3e63: add r11, r8
    r11 = v4353;

    // 0x1427a3e6a: add r11, rax
    r11 = v4361;

    // 0x1427a3e9a: imul r8, r10
    r8 = v4417;

    // 0x1427a3ebf: mov rsi, r9
    rsi = v4205;

    // 0x1427a3ed0: mov rax, rsi
    rax = v4478;

    // 0x1427a3ed6: mov rcx, rax
    rcx = v4489;

    // 0x1427a3f14: add rbx, rax
    rbx = v4192;

    // 0x1427a3f3c: mov r9, rdx
    r9 = v4599;

    // 0x1427a3f3f: add rax, rcx
    rax = v4494;

    // 0x1427a3f57: add rcx, rax
    rcx = v4630;

    // 0x1427a3f5a: add rsi, rsi
    rsi = v4623;

    // 0x1427a3f5d: mov r12, rcx
    r12 = v4632;

    // 0x1427a3f60: sub rcx, rsi
    rcx = v4632;

    // 0x1427a3f63: mov rsi, rax
    rsi = v4605;

    // 0x1427a3f7b: mov rdx, rax
    rdx = v4605;

    // 0x1427a3fab: add r15, r8
    r15 = v4429;

    // 0x1427a3fae: mov rax, r9
    rax = v4767;

    // 0x1427a3fd2: add r8, rcx
    r8 = v4808;

    // 0x1427a3fdf: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3359;

    // 0x1427a3fe6: mov rdx, rbx
    rdx = v4826;

    // 0x1427a3fe9: xor rdx, rsi
    rdx = t123;

    // 0x1427a3fec: imul rdx, rsi
    rdx = t124;

    // 0x1427a3ff0: mov rcx, rdx
    rcx = v4837;

    // 0x1427a3ff3: shr rcx, 0x3c
    rcx = t125;

    // 0x1427a3ff7: mov rax, rdx
    rax = v4837;

    // 0x1427a3ffa: shr rax, 0x20
    rax = t126;

    // 0x1427a3ffe: shr rax, cl
    rax = t127;

    // 0x1427a4001: xor rax, rdx
    rax = t128;

    // 0x1427a400e: mov r12, rbx
    r12 = v4826;

    // 0x1427a4011: xor r12, rdx
    r12 = t129;

    // 0x1427a4014: imul r12, rdx
    r12 = t130;

    // 0x1427a4018: mov rcx, r12
    rcx = v4884;

    // 0x1427a401b: shr rcx, 0x3c
    rcx = t131;

    // 0x1427a401f: mov r15, r12
    r15 = v4884;

    // 0x1427a4022: shr r15, 0x20
    r15 = t132;

    // 0x1427a4026: shr r15, cl
    r15 = t133;

    // 0x1427a4029: imul rax, rsi
    rax = t134;

    // 0x1427a402d: xor r15, r12
    r15 = t135;

    // 0x1427a4030: imul r15, rdx
    r15 = t136;

    // 0x1427a4034: xor r15, rax
    r15 = t137;

    // 0x1427a4041: mov rsi, rbx
    rsi = v4826;

    // 0x1427a4044: xor rsi, rdx
    rsi = t138;

    // 0x1427a4047: imul rsi, rdx
    rsi = t139;

    // 0x1427a404b: mov rcx, rsi
    rcx = v4946;

    // 0x1427a404e: shr rcx, 0x3c
    rcx = t140;

    // 0x1427a4052: mov r12, rsi
    r12 = v4946;

    // 0x1427a4055: shr r12, 0x20
    r12 = t141;

    // 0x1427a4059: shr r12, cl
    r12 = t142;

    // 0x1427a4066: xor rcx, r15
    rcx = t143;

    // 0x1427a4069: mov r13, rcx
    r13 = v4977;

    // 0x1427a4070: xor r12, rsi
    r12 = t144;

    // 0x1427a4073: imul r12, rdx
    r12 = t145;

    // 0x1427a4077: xor r12, rax
    r12 = t146;

    // 0x1427a4084: xor rcx, r12
    rcx = t147;

    // 0x1427a4087: mov r12, rcx
    r12 = v5017;

    // 0x1427a4094: mov rsi, r10
    rsi = v4261;

    // 0x1427a409d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3361;

    // 0x1427a40a1: mov rdi, rcx
    rdi = v5059;

    // 0x1427a40a4: neg rdi
    rdi = t148;

    // 0x1427a40b5: sub r15, rcx
    r15 = t149;

    // 0x1427a40b8: mov rdi, rcx
    rdi = v5059;

    // 0x1427a40bb: add r15, 0xe7ffa
    r15 = t150;

    // 0x1427a40c2: imul r15, rdx
    r15 = v5094;

    // 0x1427a40c6: mov rcx, r13
    rcx = v4984;

    // 0x1427a40c9: or rcx, r12
    rcx = t151;

    // 0x1427a40cc: sete dl
    rdx = t152;

    // 0x1427a40d9: mov r10, rbx
    r10 = v4826;

    // 0x1427a40dc: xor r10, r12
    r10 = t153;

    // 0x1427a40df: imul r10, r12
    r10 = t154;

    // 0x1427a40e3: mov rcx, r10
    rcx = v5128;

    // 0x1427a40e6: shr rcx, 0x3c
    rcx = t155;

    // 0x1427a40ea: mov r13, r10
    r13 = v5128;

    // 0x1427a40ed: shr r13, 0x20
    r13 = t156;

    // 0x1427a40f1: shr r13, cl
    r13 = t157;

    // 0x1427a4102: xor r13, r10
    r13 = t158;

    // 0x1427a4105: imul r13, r12
    r13 = t159;

    // 0x1427a4109: mov rcx, rsi
    rcx = v5039;

    // 0x1427a410c: and cl, dl
    rcx = t160;

    // 0x1427a410e: xor r13, rax
    r13 = t161;

    // 0x1427a411b: xor rdx, r13
    rdx = t162;

    // 0x1427a4127: sete dl
    rdx = t163;

    // 0x1427a412a: movzx ecx, cl
    rcx = t164;

    // 0x1427a412d: and edx, ecx
    rdx = t165;

    // 0x1427a412f: mov r11, rdx
    r11 = v5226;

    // 0x1427a413c: mov r10, rbx
    r10 = v4826;

    // 0x1427a413f: xor r10, rdx
    r10 = t166;

    // 0x1427a4142: imul r10, rdx
    r10 = t167;

    // 0x1427a4146: mov rcx, r10
    rcx = v5246;

    // 0x1427a4149: shr rcx, 0x3c
    rcx = t168;

    // 0x1427a414d: mov r12, r10
    r12 = v5246;

    // 0x1427a4150: shr r12, 0x20
    r12 = t169;

    // 0x1427a4154: shr r12, cl
    r12 = t170;

    // 0x1427a4157: xor r12, r10
    r12 = t171;

    // 0x1427a415a: imul r12, rdx
    r12 = t172;

    // 0x1427a415e: xor r12, rax
    r12 = t173;

    // 0x1427a4161: sub r12, rdi
    r12 = t174;

    // 0x1427a4164: mov rcx, r12
    rcx = v5293;

    // 0x1427a4167: sub rcx, r15
    rcx = t175;

    // 0x1427a4174: add rsi, rcx
    rsi = t176;

    // 0x1427a4177: mov rax, qword ptr [rbp - 0x10]
    rax = v2875;

    // 0x1427a4188: mov r10, rbx
    r10 = v4826;

    // 0x1427a418b: xor r10, rdx
    r10 = t177;

    // 0x1427a418e: imul r10, rdx
    r10 = t178;

    // 0x1427a4192: mov rcx, r10
    rcx = v5341;

    // 0x1427a4195: shr rcx, 0x3c
    rcx = t179;

    // 0x1427a4199: mov r8, r10
    r8 = v5341;

    // 0x1427a419c: shr r8, 0x20
    r8 = t180;

    // 0x1427a41a0: shr r8, cl
    r8 = t181;

    // 0x1427a41a3: imul rsi, r11
    rsi = t182;

    // 0x1427a41a7: mov r14, r11
    r14 = v5233;

    // 0x1427a41aa: add rsi, r15
    rsi = t183;

    // 0x1427a41ad: xor r8, r10
    r8 = t184;

    // 0x1427a41b0: imul r8, rdx
    r8 = t185;

    // 0x1427a41be: mov r10, qword ptr [rbp - 0x28]
    r10 = v2879;

    // 0x1427a41c2: xor r10, rdx
    r10 = t186;

    // 0x1427a41c5: imul r10, rdx
    r10 = t187;

    // 0x1427a41c9: mov rcx, r10
    rcx = v5406;

    // 0x1427a41cc: shr rcx, 0x3c
    rcx = t188;

    // 0x1427a41d0: mov r15, r10
    r15 = v5406;

    // 0x1427a41d3: shr r15, 0x20
    r15 = t189;

    // 0x1427a41d7: shr r15, cl
    r15 = t190;

    // 0x1427a41da: xor r8, qword ptr [rbp - 0x18]
    r8 = t191;

    // 0x1427a41de: sub r8, rdi
    r8 = t192;

    // 0x1427a41e5: xor r15, r10
    r15 = t193;

    // 0x1427a41e8: imul r15, rdx
    r15 = t194;

    // 0x1427a41ec: xor r15, qword ptr [rbp - 0xa8]
    r15 = t195;

    // 0x1427a41fa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5063;

    // 0x1427a41fe: sub rcx, rsi
    rcx = t196;

    // 0x1427a420b: add rdx, rcx
    rdx = t197;

    // 0x1427a4212: mov r10, r8
    r10 = v5442;

    // 0x1427a4215: sub r10, rsi
    r10 = t198;

    // 0x1427a4218: sub r10, rdx
    r10 = v5518;

    // 0x1427a4225: add r10, rax
    r10 = t199;

    // 0x1427a4228: mov r8, qword ptr [rbp - 0x50]
    r8 = v3709;

    // 0x1427a4230: add r15, rcx
    r15 = t200;

    // 0x1427a4237: sub rcx, r13
    rcx = v5494;

    // 0x1427a4244: add rax, rcx
    rax = t201;

    // 0x1427a4247: sub r15, rdx
    r15 = v5550;

    // 0x1427a424a: sub r15, r10
    r15 = v5578;

    // 0x1427a424d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4057;

    // 0x1427a4258: sub r15, rax
    r15 = v5586;

    // 0x1427a4265: add rcx, r15
    rcx = t202;

    // 0x1427a4268: add rsi, qword ptr [rbp - 0x70]
    rsi = t203;

    // 0x1427a426c: add rsi, r13
    rsi = v5618;

    // 0x1427a426f: add rsi, rax
    rsi = v5626;

    // 0x1427a427c: add rax, rsi
    rax = t204;

    // 0x1427a4284: add rax, rcx
    rax = v5644;

    // 0x1427a4295: and rax, rbx
    rax = t205;

    // 0x1427a4298: add rax, rax
    rax = t206;

    // 0x1427a42a5: add rcx, rbx
    rcx = t207;

    // 0x1427a42a8: mov rdx, rcx
    rdx = v5694;

    // 0x1427a42ab: sub rcx, rax
    rcx = t208;

    // 0x1427a42b8: mov r10, rbx
    r10 = v4826;

    // 0x1427a42bb: and r10, rsi
    r10 = t209;

    // 0x1427a42be: and rdx, rsi
    rdx = t210;

    // 0x1427a42c1: mov rax, rbx
    rax = v4826;

    // 0x1427a42c4: shr rax, 0x2a
    rax = t211;

    // 0x1427a42c8: shr rbx, 0x29
    rbx = t212;

    // 0x1427a42cc: and ebx, 0x1fdc71
    rbx = t213;

    // 0x1427a42d5: adc eax, 0
    rax = t214;

    // 0x1427a42d8: and rcx, rsi
    rcx = t215;

    // 0x1427a42de: sbb eax, ebx
    rax = t216;

    // 0x1427a42e0: add eax, 0xfee38
    rax = t217;

    // 0x1427a42e5: shl rax, 0x2a
    rax = t218;

    // 0x1427a42e9: or rax, rcx
    rax = t219;

    // 0x1427a42ec: mov r10b, byte ptr [rbp - 2]
    r10 = t220;

    // 0x1427a42f0: mov cl, byte ptr [rbp - 1]
    rcx = t221;

    // 0x1427a42f3: or cl, r10b
    rcx = t221;

    // 0x1427a4300: mov rbx, r14
    rbx = v5374;

    // 0x1427a4307: or r14, r15
    r14 = v5374;

    // 0x1427a430a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5479;

    // 0x1427a430e: mov r13, rcx
    r13 = v5860;

    // 0x1427a4311: mov rdx, r8
    rdx = v5544;

    // 0x1427a4314: or r13, r8
    r13 = v5544;

    // 0x1427a4317: or r13, r14
    r13 = v5853;

    // 0x1427a431a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4162;

    // 0x1427a4321: sub r8, rax
    r8 = t222;

    // 0x1427a4324: imul r13, r8
    r13 = t223;

    // 0x1427a4328: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2879;

    // 0x1427a432c: sub rsi, rax
    rsi = t224;

    // 0x1427a432f: or r15, rcx
    r15 = v5860;

    // 0x1427a4332: or r15, rbx
    r15 = v5840;

    // 0x1427a4335: or r15, qword ptr [rbp - 0x68]
    r15 = v5911;

    // 0x1427a4339: or r15, rdx
    r15 = v5918;

    // 0x1427a433c: mov rbx, rdx
    rbx = v5864;

    // 0x1427a433f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4564;

    // 0x1427a4346: imul rcx, r15
    rcx = t225;

    // 0x1427a434a: mov rdx, rsi
    rdx = v5896;

    // 0x1427a434d: imul r15, rsi
    r15 = t226;

    // 0x1427a4351: sub rdx, r13
    rdx = t227;

    // 0x1427a4354: sub r8, r13
    r8 = t228;

    // 0x1427a4357: lea rsi, [rax + r13]
    rsi = t229;

    // 0x1427a435f: add rsi, rdx
    rsi = v5962;

    // 0x1427a4362: mov r13, r8
    r13 = v5954;

    // 0x1427a4365: sub r13, rdx
    r13 = v5976;

    // 0x1427a4368: mov r8, qword ptr [rbp - 0x58]
    r8 = v4039;

    // 0x1427a4370: add r13, rsi
    r13 = v5968;

    // 0x1427a4373: mov rdx, r13
    rdx = v5992;

    // 0x1427a4387: mov r13, rsi
    r13 = v6004;

    // 0x1427a438e: add r15, rax
    r15 = t230;

    // 0x1427a4398: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5199;

    // 0x1427a439c: or rsi, qword ptr [rbp - 0x80]
    rsi = t231;

    // 0x1427a43a0: mov rax, rcx
    rax = v5936;

    // 0x1427a43a3: add rax, r13
    rax = v6049;

    // 0x1427a43a6: or rsi, qword ptr [rbp - 0x88]
    rsi = t232;

    // 0x1427a43ad: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x1427a43b4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5656;

    // 0x1427a43c8: setne al
    rax = t233;

    // 0x1427a43cb: or al, r10b
    rax = t233;

    // 0x1427a43d2: movzx eax, al
    rax = t234;

    // 0x1427a43d5: and eax, ecx
    rax = t235;

    // 0x1427a43d7: or eax, ebx
    rax = t235;

    // 0x1427a43d9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4205;

    // 0x1427a4400: add rcx, rsi
    rcx = v6144;

    // 0x1427a4403: mov rax, rdx
    rax = v6158;

    // 0x1427a4406: sub rax, rsi
    rax = v6170;

    // 0x1427a4409: add rax, r9
    rax = v4767;

    // 0x1427a4410: add rcx, rax
    rcx = v6188;

    // 0x1427a4413: sub rdx, rax
    rdx = v6158;

    // 0x1427a441a: add rdx, rcx
    rdx = v6192;

    // 0x1427a4424: mov rax, qword ptr [rbp - 0xd8]
    rax = v4147;

    // 0x1427a443c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4179;

    // 0x1427a4443: imul rax, rcx
    rax = t236;

    // 0x1427a4447: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4545;

    // 0x1427a444b: lea rdx, [rsi + rcx]
    rdx = v6246;

    // 0x1427a444f: add rax, rsi
    rax = v6248;

    // 0x1427a445c: add rcx, r12
    rcx = t237;

    // 0x1427a445f: mov r9, qword ptr [rbp - 0x78]
    r9 = v5374;

    // 0x1427a4463: imul rcx, r9
    rcx = t238;

    // 0x1427a4467: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5063;

    // 0x1427a446b: sub rsi, rcx
    rsi = t239;

    // 0x1427a4478: add r11, rsi
    r11 = t240;

    // 0x1427a447b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5479;

    // 0x1427a4483: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5442;

    // 0x1427a4487: sub rbx, rcx
    rbx = t241;

    // 0x1427a448a: sub rbx, r11
    rbx = v6308;

    // 0x1427a4497: add rbx, rsi
    rbx = t242;

    // 0x1427a44a4: mov r10, qword ptr [rbp - 0x30]
    r10 = v5041;

    // 0x1427a44a8: imul r8, r10
    r8 = v6334;

    // 0x1427a44b6: imul r10, rsi
    r10 = v6342;

    // 0x1427a44c7: imul r15, r9
    r15 = t243;

    // 0x1427a44cb: imul r14, rdx
    r14 = t244;

    // 0x1427a44cf: sub rax, r14
    rax = t245;

    // 0x1427a44d2: mov rsi, rdi
    rsi = v6300;

    // 0x1427a44d9: sub r10, r15
    r10 = t246;

    // 0x1427a44e6: add rdi, r10
    rdi = t247;

    // 0x1427a44ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3709;

    // 0x1427a44f5: sub r10, rdi
    r10 = v6380;

    // 0x1427a44f8: mov r9, r10
    r9 = v6408;

    // 0x1427a44fb: mov r12, r10
    r12 = v6408;

    // 0x1427a4502: mov r10, qword ptr [rbp - 0x68]
    r10 = v4070;

    // 0x1427a4506: or rsi, r10
    rsi = v6424;

    // 0x1427a4509: sub rdx, r14
    rdx = t248;

    // 0x1427a450c: sub rdx, rax
    rdx = v6433;

    // 0x1427a4513: add r14, qword ptr [rbp - 0x28]
    r14 = v6362;

    // 0x1427a4517: add r14, rax
    r14 = v6453;

    // 0x1427a451a: add r14, rdx
    r14 = v6461;

    // 0x1427a4524: add rcx, qword ptr [rbp - 0x70]
    rcx = t249;

    // 0x1427a4528: add rcx, r11
    rcx = v6488;

    // 0x1427a4535: add rax, rcx
    rax = t250;

    // 0x1427a4538: add rax, rbx
    rax = v6506;

    // 0x1427a4542: sub r12, r9
    r12 = v6418;

    // 0x1427a454f: add rax, r12
    rax = t251;

    // 0x1427a455a: add r8, r15
    r8 = t252;

    // 0x1427a455d: add r8, rdi
    r8 = v6563;

    // 0x1427a4560: add r8, r9
    r8 = v6571;

    // 0x1427a4563: add r8, rax
    r8 = v6579;

    // 0x1427a4570: add rax, r8
    rax = t253;

    // 0x1427a4573: add rax, qword ptr [rbp - 0x10]
    rax = t254;

    // 0x1427a4577: mov r12, r13
    r12 = v6066;

    // 0x1427a4581: pop rbp
    rbp = v2057;

    // 0x14047aed8: mov rsp, r12
    rsp = v6613;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6000;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6051;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6025;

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
    rax = v6212;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v6231;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6469;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t255;

    // 0x14023c561: mov ebx, r8d
    rbx = t256;

    // 0x14023c564: mov rsi, rcx
    rsi = v6641;

    // 0x14023c571: mov rdx, rcx
    rdx = v6641;

    // 0x14023c574: imul rdx, rax
    rdx = t257;

    // 0x14023c578: mov r15, rdx
    r15 = v6823;

    // 0x14023c57b: shr r15, 0x20
    r15 = t258;

    // 0x14023c57f: mov rcx, rdx
    rcx = v6823;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t259;

    // 0x14023c586: shr r15, cl
    r15 = t260;

    // 0x14023c593: xor r15, rdx
    r15 = t261;

    // 0x14023c596: imul r15, rax
    r15 = t262;

    // 0x14023c59a: xor r15, rsi
    r15 = t263;

    // 0x14023c5a7: imul rax, r15
    rax = t264;

    // 0x14023c5b5: xor r14, rsi
    r14 = t265;

    // 0x14023c5b8: xor r14, rax
    r14 = t266;

    // 0x14023c5c5: imul rax, r15
    rax = t267;

    // 0x14023c5d3: xor rdx, rax
    rdx = t268;

    // 0x14023c5d6: imul r12, r15
    r12 = t269;

    // 0x14023c5e1: sub rax, r12
    rax = t270;

    // 0x14023c5e4: mov rcx, r14
    rcx = v6887;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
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
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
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
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t320;
    *(uint8_t*)0x7fff001fef46 = t321;
    *(uint8_t*)0x7fff001fef45 = t322;
    *(uint8_t*)0x7fff001fef44 = t323;
    *(uint8_t*)0x7fff001fef43 = t324;
    *(uint8_t*)0x7fff001fef42 = t325;
    *(uint8_t*)0x7fff001fef41 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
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
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t341;
    *(uint8_t*)0x7fff001fef9e = t342;
    *(uint8_t*)0x7fff001fef9d = t343;
    *(uint8_t*)0x7fff001fef9c = t344;
    *(uint8_t*)0x7fff001fef9b = t345;
    *(uint8_t*)0x7fff001fef9a = t346;
    *(uint8_t*)0x7fff001fef99 = t347;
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
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140394021: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f53c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f53d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427a38fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427a3930: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1427a394e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb20a89be7f910233;

    // 0x1427a3961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb20a89be7f910234;

    // 0x1427a397b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x21605125f7781276;

    // 0x1427a3981: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2898;

    // 0x1427a398f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x21605125f7781275;

    // 0x1427a3995: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427a399e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x1427a39af: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2961;

    // 0x1427a39bf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x732720eb270517dc;

    // 0x1427a39c5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2997;

    // 0x1427a3aec: cmp r15, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x1427a3af7: and ecx, r9d
    *(bytes<0>*)<sym> = t356;

    // 0x1427a3b09: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v3361;

    // 0x1427a3b75: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t364;
    *(uint8_t*)0x7fff001feda6 = t365;
    *(uint8_t*)0x7fff001feda5 = t366;
    *(uint8_t*)0x7fff001feda4 = t367;
    *(uint8_t*)0x7fff001feda3 = t368;
    *(uint8_t*)0x7fff001feda2 = t369;
    *(uint8_t*)0x7fff001feda1 = t370;
    *(uint64_t*)0x7fff001feda0 = v3359;

    // 0x1427a3bae: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t371;
    *(uint8_t*)0x7fff001fee1e = t372;
    *(uint8_t*)0x7fff001fee1d = t373;
    *(uint8_t*)0x7fff001fee1c = t374;
    *(uint8_t*)0x7fff001fee1b = t375;
    *(uint8_t*)0x7fff001fee1a = t376;
    *(uint8_t*)0x7fff001fee19 = t377;
    *(uint64_t*)0x7fff001fee18 = v3476;

    // 0x1427a3bc6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t378;
    *(uint8_t*)0x7fff001fedc6 = t379;
    *(uint8_t*)0x7fff001fedc5 = t380;
    *(uint8_t*)0x7fff001fedc4 = t381;
    *(uint8_t*)0x7fff001fedc3 = t382;
    *(uint8_t*)0x7fff001fedc2 = t383;
    *(uint8_t*)0x7fff001fedc1 = t384;
    *(uint64_t*)0x7fff001fedc0 = v3589;

    // 0x1427a3bd4: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x1427a3c0e: cmp r9, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x1427a3c23: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3709;

    // 0x1427a3c92: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x1427a3cc5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t393;
    *(uint8_t*)0x7fff001fed8e = t394;
    *(uint8_t*)0x7fff001fed8d = t395;
    *(uint8_t*)0x7fff001fed8c = t396;
    *(uint8_t*)0x7fff001fed8b = t397;
    *(uint8_t*)0x7fff001fed8a = t398;
    *(uint8_t*)0x7fff001fed89 = t399;
    *(uint64_t*)0x7fff001fed88 = v3818;

    // 0x1427a3d26: cmp r15, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x1427a3d37: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4039;

    // 0x1427a3d3f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4057;

    // 0x1427a3d49: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4070;

    // 0x1427a3d56: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4097;

    // 0x1427a3d8a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t401;
    *(uint8_t*)0x7fff001fed5e = t402;
    *(uint8_t*)0x7fff001fed5d = t403;
    *(uint8_t*)0x7fff001fed5c = t404;
    *(uint8_t*)0x7fff001fed5b = t405;
    *(uint8_t*)0x7fff001fed5a = t406;
    *(uint8_t*)0x7fff001fed59 = t407;
    *(uint64_t*)0x7fff001fed58 = v4147;

    // 0x1427a3d96: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t408;
    *(uint8_t*)0x7fff001fed6e = t409;
    *(uint8_t*)0x7fff001fed6d = t410;
    *(uint8_t*)0x7fff001fed6c = t411;
    *(uint8_t*)0x7fff001fed6b = t412;
    *(uint8_t*)0x7fff001fed6a = t413;
    *(uint8_t*)0x7fff001fed69 = t414;
    *(uint64_t*)0x7fff001fed68 = v4162;

    // 0x1427a3db5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t415;
    *(uint8_t*)0x7fff001fed56 = t416;
    *(uint8_t*)0x7fff001fed55 = t417;
    *(uint8_t*)0x7fff001fed54 = t418;
    *(uint8_t*)0x7fff001fed53 = t419;
    *(uint8_t*)0x7fff001fed52 = t420;
    *(uint8_t*)0x7fff001fed51 = t421;
    *(uint64_t*)0x7fff001fed50 = v4179;

    // 0x1427a3dcf: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x14032bedb = 0x0;
    *(uint8_t*)0x14032beda = 0x0;
    *(uint8_t*)0x14032bed9 = 0x0;
    *(uint8_t*)0x14032bed8 = 0x0;
    *(uint32_t*)0x14032bed8 = 0x0;

    // 0x1427a3ea1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1427a3eb8: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4205;

    // 0x1427a3efc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x92;
    *(uint8_t*)0x7fff001fed96 = 0xb5;
    *(uint8_t*)0x7fff001fed95 = 0xcf;
    *(uint8_t*)0x7fff001fed94 = 0x95;
    *(uint8_t*)0x7fff001fed93 = 0x55;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0x95;
    *(uint64_t*)0x7fff001fed90 = v4525;

    // 0x1427a3f10: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4545;

    // 0x1427a3f17: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t422;
    *(uint8_t*)0x7fff001fed9e = t423;
    *(uint8_t*)0x7fff001fed9d = t424;
    *(uint8_t*)0x7fff001fed9c = t425;
    *(uint8_t*)0x7fff001fed9b = t426;
    *(uint8_t*)0x7fff001fed9a = t427;
    *(uint8_t*)0x7fff001fed99 = t428;
    *(uint64_t*)0x7fff001fed98 = v4564;

    // 0x1427a3f8d: cmp r12, rdx
    *(bytes<0>*)<sym> = v4692;

    // 0x1427a3f97: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a406c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t429;
    *(uint8_t*)0x7fff001fedb6 = t430;
    *(uint8_t*)0x7fff001fedb5 = t431;
    *(uint8_t*)0x7fff001fedb4 = t432;
    *(uint8_t*)0x7fff001fedb3 = t433;
    *(uint8_t*)0x7fff001fedb2 = t434;
    *(uint8_t*)0x7fff001fedb1 = t435;
    *(uint64_t*)0x7fff001fedb0 = v4977;

    // 0x1427a408a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v5017;

    // 0x1427a4099: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5041;

    // 0x1427a40a7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v5063;

    // 0x1427a40fe: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v4816;

    // 0x1427a411e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v5199;

    // 0x1427a412a: movzx ecx, cl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x1427a412d: and edx, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1427a41e1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t460;
    *(uint8_t*)0x7fff001fedf6 = t461;
    *(uint8_t*)0x7fff001fedf5 = t462;
    *(uint8_t*)0x7fff001fedf4 = t463;
    *(uint8_t*)0x7fff001fedf3 = t464;
    *(uint8_t*)0x7fff001fedf2 = t465;
    *(uint8_t*)0x7fff001fedf1 = t466;
    *(uint64_t*)0x7fff001fedf0 = v5442;

    // 0x1427a41f6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5479;

    // 0x1427a4287: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v5656;

    // 0x1427a42cc: and ebx, 0x1fdc71
    *(bytes<0>*)<sym> = t474;

    // 0x1427a42d2: cmp rdx, r10
    *(bytes<0>*)<sym> = t475;

    // 0x1427a42d5: adc eax, 0
    *(bytes<0>*)<sym> = t476;

    // 0x1427a42db: cmp rdx, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1427a42de: sbb eax, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1427a42e0: add eax, 0xfee38
    *(bytes<0>*)<sym> = t479;

    // 0x1427a4303: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t480;
    *(uint8_t*)0x7fff001fedbe = t481;
    *(uint8_t*)0x7fff001fedbd = t482;
    *(uint8_t*)0x7fff001fedbc = t483;
    *(uint8_t*)0x7fff001fedbb = t484;
    *(uint8_t*)0x7fff001fedba = t485;
    *(uint8_t*)0x7fff001fedb9 = t486;
    *(uint64_t*)0x7fff001fedb8 = v5374;

    // 0x1427a438a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6004;

    // 0x1427a43b8: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v6068;

    // 0x1427a43bc: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v6000;

    // 0x1427a43c0: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v6051;

    // 0x1427a43c4: mov qword ptr [r13 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t508;
    *(uint8_t*)0x7fff001fee96 = t509;
    *(uint8_t*)0x7fff001fee95 = t510;
    *(uint8_t*)0x7fff001fee94 = t511;
    *(uint8_t*)0x7fff001fee93 = t512;
    *(uint8_t*)0x7fff001fee92 = t513;
    *(uint8_t*)0x7fff001fee91 = t514;
    *(uint64_t*)0x7fff001fee90 = v6025;

    // 0x1427a43d2: movzx eax, al
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1427a43d5: and eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1427a441d: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6212;

    // 0x1427a442b: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v6231;

    // 0x1427a451d: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v6469;

    // 0x1427a453b: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v6514;

    // 0x14047aedb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14047aee0;

    // 0x14047aee8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x14047aeec;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t539;
    *(uint8_t*)0x7fff001feff6 = t540;
    *(uint8_t*)0x7fff001feff5 = t541;
    *(uint8_t*)0x7fff001feff4 = t542;
    *(uint8_t*)0x7fff001feff3 = t543;
    *(uint8_t*)0x7fff001feff2 = t544;
    *(uint8_t*)0x7fff001feff1 = t545;
    *(uint64_t*)0x7fff001feff0 = v6677;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t546;
    *(uint8_t*)0x7fff001fefee = t547;
    *(uint8_t*)0x7fff001fefed = t548;
    *(uint8_t*)0x7fff001fefec = t549;
    *(uint8_t*)0x7fff001fefeb = t550;
    *(uint8_t*)0x7fff001fefea = t551;
    *(uint8_t*)0x7fff001fefe9 = t552;
    *(uint64_t*)0x7fff001fefe8 = v6653;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6651;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v6661;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t560;
    *(uint8_t*)0x7fff001fefd6 = t561;
    *(uint8_t*)0x7fff001fefd5 = t562;
    *(uint8_t*)0x7fff001fefd4 = t563;
    *(uint8_t*)0x7fff001fefd3 = t564;
    *(uint8_t*)0x7fff001fefd2 = t565;
    *(uint8_t*)0x7fff001fefd1 = t566;
    *(uint64_t*)0x7fff001fefd0 = v6693;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t567;
    *(uint8_t*)0x7fff001fefce = t568;
    *(uint8_t*)0x7fff001fefcd = t569;
    *(uint8_t*)0x7fff001fefcc = t570;
    *(uint8_t*)0x7fff001fefcb = t571;
    *(uint8_t*)0x7fff001fefca = t572;
    *(uint8_t*)0x7fff001fefc9 = t573;
    *(uint64_t*)0x7fff001fefc8 = v6683;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t574;
    *(uint8_t*)0x7fff001fefc6 = t575;
    *(uint8_t*)0x7fff001fefc5 = t576;
    *(uint8_t*)0x7fff001fefc4 = t577;
    *(uint8_t*)0x7fff001fefc3 = t578;
    *(uint8_t*)0x7fff001fefc2 = t579;
    *(uint8_t*)0x7fff001fefc1 = t580;
    *(uint64_t*)0x7fff001fefc0 = v6691;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t581;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0xf79bb3e8d022b23a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t583;
    *(uint8_t*)0xf79bb3e8d022b23a = t583;

    // 0xf79bb3e8d022b23c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t584;
    *(uint8_t*)0xf79bb3e8d022b23a = t584;

    // 0xf79bb3e8d022b23e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t585;
    *(uint8_t*)0xf79bb3e8d022b23a = t585;

    // 0xf79bb3e8d022b240: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t586;
    *(uint8_t*)0xf79bb3e8d022b23a = t586;

    // 0xf79bb3e8d022b242: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t587;
    *(uint8_t*)0xf79bb3e8d022b23a = t587;

    // 0xf79bb3e8d022b244: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t588;
    *(uint8_t*)0xf79bb3e8d022b23a = t588;

    // 0xf79bb3e8d022b246: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t589;
    *(uint8_t*)0xf79bb3e8d022b23a = t589;

    // 0xf79bb3e8d022b248: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t590;
    *(uint8_t*)0xf79bb3e8d022b23a = t590;

    // 0xf79bb3e8d022b24a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t591;
    *(uint8_t*)0xf79bb3e8d022b23a = t591;

    // 0xf79bb3e8d022b24c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t592;
    *(uint8_t*)0xf79bb3e8d022b23a = t592;

    // 0xf79bb3e8d022b24e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t593;
    *(uint8_t*)0xf79bb3e8d022b23a = t593;

    // 0xf79bb3e8d022b250: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t594;
    *(uint8_t*)0xf79bb3e8d022b23a = t594;

    // 0xf79bb3e8d022b252: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t595;
    *(uint8_t*)0xf79bb3e8d022b23a = t595;

    // 0xf79bb3e8d022b254: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t596;
    *(uint8_t*)0xf79bb3e8d022b23a = t596;

    // 0xf79bb3e8d022b256: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t597;
    *(uint8_t*)0xf79bb3e8d022b23a = t597;

    // 0xf79bb3e8d022b258: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t598;
    *(uint8_t*)0xf79bb3e8d022b23a = t598;

    // 0xf79bb3e8d022b25a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t599;
    *(uint8_t*)0xf79bb3e8d022b23a = t599;

    // 0xf79bb3e8d022b25c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t600;
    *(uint8_t*)0xf79bb3e8d022b23a = t600;

    // 0xf79bb3e8d022b25e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t601;
    *(uint8_t*)0xf79bb3e8d022b23a = t601;

    // 0xf79bb3e8d022b260: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t602;
    *(uint8_t*)0xf79bb3e8d022b23a = t602;

    // 0xf79bb3e8d022b262: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t603;
    *(uint8_t*)0xf79bb3e8d022b23a = t603;

    // 0xf79bb3e8d022b264: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t604;
    *(uint8_t*)0xf79bb3e8d022b23a = t604;

    // 0xf79bb3e8d022b266: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t605;
    *(uint8_t*)0xf79bb3e8d022b23a = t605;

    // 0xf79bb3e8d022b268: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t606;
    *(uint8_t*)0xf79bb3e8d022b23a = t606;

    // 0xf79bb3e8d022b26a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t607;
    *(uint8_t*)0xf79bb3e8d022b23a = t607;

    // 0xf79bb3e8d022b26c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t608;
    *(uint8_t*)0xf79bb3e8d022b23a = t608;

    // 0xf79bb3e8d022b26e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t609;
    *(uint8_t*)0xf79bb3e8d022b23a = t609;

    // 0xf79bb3e8d022b270: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t610;
    *(uint8_t*)0xf79bb3e8d022b23a = t610;

    // 0xf79bb3e8d022b272: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t611;
    *(uint8_t*)0xf79bb3e8d022b23a = t611;

    // 0xf79bb3e8d022b274: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t612;
    *(uint8_t*)0xf79bb3e8d022b23a = t612;

    // 0xf79bb3e8d022b276: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t613;
    *(uint8_t*)0xf79bb3e8d022b23a = t613;

    // 0xf79bb3e8d022b278: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t614;
    *(uint8_t*)0xf79bb3e8d022b23a = t614;

    // 0xf79bb3e8d022b27a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t615;
    *(uint8_t*)0xf79bb3e8d022b23a = t615;

    // 0xf79bb3e8d022b27c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t616;
    *(uint8_t*)0xf79bb3e8d022b23a = t616;

    // 0xf79bb3e8d022b27e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t617;
    *(uint8_t*)0xf79bb3e8d022b23a = t617;

    // 0xf79bb3e8d022b280: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t618;
    *(uint8_t*)0xf79bb3e8d022b23a = t618;

    // 0xf79bb3e8d022b282: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t619;
    *(uint8_t*)0xf79bb3e8d022b23a = t619;

    // 0xf79bb3e8d022b284: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t620;
    *(uint8_t*)0xf79bb3e8d022b23a = t620;

    // 0xf79bb3e8d022b286: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t621;
    *(uint8_t*)0xf79bb3e8d022b23a = t621;

    // 0xf79bb3e8d022b288: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t622;
    *(uint8_t*)0xf79bb3e8d022b23a = t622;

    // 0xf79bb3e8d022b28a: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t623;
    *(uint8_t*)0xf79bb3e8d022b23a = t623;

    // 0xf79bb3e8d022b28c: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t624;
    *(uint8_t*)0xf79bb3e8d022b23a = t624;

    // 0xf79bb3e8d022b28e: add byte ptr [rax], al
    *(uint8_t*)0xf79bb3e8d022b23a = t625;
    *(uint8_t*)0xf79bb3e8d022b23a = t625;
```
