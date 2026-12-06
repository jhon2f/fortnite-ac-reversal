# Devirtualized pseudocode — chain driver_1403b99e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b99e1` |
| seed | `0x8acd5e8c7c5d99c6` |
| insns_emulated | `3007` |
| expected_insns | `783` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cb77` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 752 |
| raw mem_writes | 5305 |
| stmts after lifting | 1817 |
| constant-only writes before fold | 816 |
| constant-only writes after fold  | 816 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 348 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cb79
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
   t83 = concat(extract<63:8>(v3623), (((v3628 == 1) ? 0x1 : 0x0) & 0x1))
   t84 = (v3675 ^ v3565)
   t85 = concat(0x0, ((v3701 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3708)
   t87 = zext<?>(v3711)
   t88 = (v3734 ^ v3732)
   t89 = (v3736 * v3732)
   t90 = (v3747 >> 0x3c)
   t91 = (v3756 >> 0x20)
   t92 = (v3758 >> (zext<64>(extract<7:0>(v3749)) & 0x3f))
   t93 = (v3765 ^ v3743)
   t94 = (v3783 ^ v3781)
   t95 = (v3785 * v3781)
   t96 = (v3796 >> 0x3c)
   t97 = (v3805 >> 0x20)
   t98 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t99 = (v3779 * v3732)
  t100 = (v3814 ^ v3792)
  t101 = (v3825 * v3781)
  t102 = (v3832 ^ v3821)
  t103 = (v3845 ^ v3843)
  t104 = (v3858 * v3843)
  t105 = (v3869 >> 0x3c)
  t106 = (v3878 >> 0x20)
  t107 = (v3880 >> (zext<64>(extract<7:0>(v3871)) & 0x3f))
  t108 = (v3894 ^ v3836)
  t109 = (v3887 ^ v3865)
  t110 = (v3903 * v3843)
  t111 = (v3910 ^ v3821)
  t112 = (v3932 ^ v3914)
  t113 = (v3934 | v3896)
  t114 = concat(extract<63:8>(v3952), ((v3957 == 1) ? 0x1 : 0x0))
  t115 = (v2879 ^ v3961)
  t116 = (v3963 * v3961)
  t117 = (v3974 >> 0x3c)
  t118 = (v3983 >> 0x20)
  t119 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
  t120 = (v3992 ^ v3970)
  t121 = (v3999 * v3961)
  t122 = concat(extract<63:8>(v3952), (((v3957 == 1) ? 0x1 : 0x0) & 0x1))
  t123 = (v4006 ^ v3821)
  t124 = concat(0x0, ((v4034 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4041)
  t126 = zext<?>(v4044)
  t127 = (v4045 | v4063)
  t128 = (v4123 | v4076)
  t129 = (v4137 * v4130)
  t130 = (v4143 + v4139)
  t131 = (v4145 * v2059)
  t132 = (v4198 + v4551)
  t133 = (v4834 ^ v4830)
  t134 = (v4836 * v4830)
  t135 = (v4847 >> 0x3c)
  t136 = (v4856 >> 0x20)
  t137 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
  t138 = (v4865 ^ v4843)
  t139 = (v4881 ^ v4879)
  t140 = (v4883 * v4879)
  t141 = (v4894 >> 0x3c)
  t142 = (v4903 >> 0x20)
  t143 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
  t144 = (v4872 * v4830)
  t145 = (v4912 ^ v4890)
  t146 = (v4923 * v4879)
  t147 = (v4930 ^ v4919)
  t148 = (v4943 ^ v4941)
  t149 = (v4945 * v4941)
  t150 = (v4956 >> 0x3c)
  t151 = (v4965 >> 0x20)
  t152 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t153 = (v4981 ^ v4934)
  t154 = (v4974 ^ v4952)
  t155 = (v5003 * v4941)
  t156 = (v5010 ^ v4919)
  t157 = (v5021 ^ v5014)
  t158 = -(v5067)
  t159 = (v5088 - v5065)
  t160 = (v5090 + 0xe7ffa)
  t161 = (v5112 | v5030)
  t162 = concat(0x0, ((v5119 == 1) ? 0x1 : 0x0))
  t163 = (v5125 ^ v5123)
  t164 = (v5127 * v5123)
  t165 = (v5138 >> 0x3c)
  t166 = (v5147 >> 0x20)
  t167 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
  t168 = (v5156 ^ v5134)
  t169 = (v5176 * v5123)
  t170 = concat(0x0, (0x1 & ((v5119 == 1) ? 0x1 : 0x0)))
  t171 = (v5183 ^ v4919)
  t172 = (v5203 ^ v5196)
  t173 = concat(0x0, ((v5210 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5228)
  t175 = zext<?>(v5231)
  t176 = (v5243 ^ v5241)
  t177 = (v5245 * v5241)
  t178 = (v5256 >> 0x3c)
  t179 = (v5265 >> 0x20)
  t180 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t181 = (v5274 ^ v5252)
  t182 = (v5281 * v5241)
  t183 = (v5288 ^ v4919)
  t184 = (v5292 - v5098)
  t185 = (v5307 - v5108)
  t186 = (v5317 + v5309)
  t187 = (v5338 ^ v5336)
  t188 = (v5340 * v5336)
  t189 = (v5351 >> 0x3c)
  t190 = (v5360 >> 0x20)
  t191 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t192 = (v5319 * v5239)
  t193 = (v5376 + v5108)
  t194 = (v5369 ^ v5347)
  t195 = (v5390 * v5336)
  t196 = (v5403 ^ v5401)
  t197 = (v5405 * v5401)
  t198 = (v5416 >> 0x3c)
  t199 = (v5425 >> 0x20)
  t200 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t201 = (v5397 ^ v3476)
  t202 = (v5441 - v5098)
  t203 = (v5434 ^ v5412)
  t204 = (v5467 * v5401)
  t205 = (v5474 ^ v3821)
  t206 = (v5498 - v5382)
  t207 = (v5508 + v5500)
  t208 = (v5522 - v5382)
  t209 = (v5524 - v5518)
  t210 = (v5532 + v5540)
  t211 = (v5542 * v5550)
  t212 = (v5478 + v5500)
  t213 = (v5518 + v5552)
  t214 = (v5500 - v5564)
  t215 = (v5574 + v5566)
  t216 = (v5556 - v5518)
  t217 = (v5584 - v5552)
  t218 = (v5592 - v5602)
  t219 = (v5614 + v5606)
  t220 = (v5382 + v3589)
  t221 = (v5624 + v5564)
  t222 = (v5632 + v5602)
  t223 = (v5648 + v5640)
  t224 = (v5616 * v4045)
  t225 = (v5650 + v5658)
  t226 = (v5681 & v4832)
  t227 = (v5683 + v5683)
  t228 = (v5698 + v4832)
  t229 = (v5700 - v5690)
  t230 = (v5720 & v5718)
  t231 = (v5708 & v5718)
  t232 = (v5736 >> 0x2a)
  t233 = (v4832 >> 0x29)
  t234 = zext<?>(v5752)
  t235 = zext<?>(v5768)
  t236 = (v5710 & v5718)
  t237 = zext<?>(v5792)
  t238 = zext<?>(v5801)
  t239 = (v5802 << 0x2a)
  t240 = (v5810 | v5777)
  t241 = concat(extract<63:8>(v5722), 0x0)
  t242 = concat(extract<63:8>(v5777), 0xbe)
  t243 = (v5868 | v5550)
  t244 = (v5872 | v5859)
  t245 = (v5886 - v5817)
  t246 = (v5879 * v5888)
  t247 = (v5900 - v5817)
  t248 = (v5910 | v5846)
  t249 = (v5917 | v4076)
  t250 = (v5924 | v5870)
  t251 = (v5940 * v5931)
  t252 = (v5931 * v5902)
  t253 = (v5946 - v5896)
  t254 = (v5888 - v5896)
  t255 = (v5817 + v5896)
  t256 = (v5968 + v5970)
  t257 = (v5982 - v5970)
  t258 = (v5984 * v5992)
  t259 = (v5994 + v5974)
  t260 = (v5948 + v5817)
  t261 = (v6046 | v4983)
  t262 = (v6055 + v6018)
  t263 = (v6048 | v5023)
  t264 = concat(extract<63:8>(v6057), ((v6070 == 0) ? 0x1 : 0x0))
  t265 = zext<?>(v6132)
  t266 = zext<?>(v6135)
  t267 = zext<?>(v6143)
  t268 = (v6207 * v5992)
  t269 = (v6215 + v6199)
  t270 = (v6251 * v6253)
  t271 = (v6259 + v6253)
  t272 = (v6255 + v6259)
  t273 = (v6271 + v5299)
  t274 = (v6273 * v6281)
  t275 = (v6287 - v6283)
  t276 = (v6297 + v6289)
  t277 = (v6313 - v6283)
  t278 = (v6315 - v6309)
  t279 = (v6323 + v6331)
  t280 = (v6357 * v6281)
  t281 = (v5859 * v6261)
  t282 = (v6263 - v6369)
  t283 = (v6351 - v6365)
  t284 = (v6395 + v6387)
  t285 = (v6333 * v6409)
  t286 = (v6387 - v6405)
  t287 = (v6423 * v6409)
  t288 = (v6409 | v6431)
  t289 = (v6261 - v6369)
  t290 = (v6440 - v6383)
  t291 = (v6448 * v6433)
  t292 = (v6369 + v6010)
  t293 = (v6460 + v6383)
  t294 = (v6468 + v6456)
  t295 = (v6283 + v3589)
  t296 = (v6495 + v6309)
  t297 = (v6511 + v6503)
  t298 = (v6513 + v6411)
  t299 = (v6425 - v6427)
  t300 = (v6548 + v6540)
  t301 = (v6550 * v6431)
  t302 = (v6562 + v6365)
  t303 = (v6570 + v6405)
  t304 = (v6578 + v6427)
  t305 = (v6586 + v6558)
  t306 = (v6602 + v6594)
  t307 = (v6604 + v5662)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = (v3330 - v3337)
  t393 = (extract<31:0>(v3349) & extract<31:0>(v3277))
  t394 = extract<63:56>(v3361)
  t395 = extract<55:48>(v3361)
  t396 = extract<47:40>(v3361)
  t397 = extract<39:32>(v3361)
  t398 = extract<31:24>(v3361)
  t399 = extract<23:16>(v3361)
  t400 = extract<15:8>(v3361)
  t401 = extract<63:56>(v3359)
  t402 = extract<55:48>(v3359)
  t403 = extract<47:40>(v3359)
  t404 = extract<39:32>(v3359)
  t405 = extract<31:24>(v3359)
  t406 = extract<23:16>(v3359)
  t407 = extract<15:8>(v3359)
  t408 = extract<63:56>(v3476)
  t409 = extract<55:48>(v3476)
  t410 = extract<47:40>(v3476)
  t411 = extract<39:32>(v3476)
  t412 = extract<31:24>(v3476)
  t413 = extract<23:16>(v3476)
  t414 = extract<15:8>(v3476)
  t415 = extract<63:56>(v3589)
  t416 = extract<55:48>(v3589)
  t417 = extract<47:40>(v3589)
  t418 = extract<39:32>(v3589)
  t419 = extract<31:24>(v3589)
  t420 = extract<23:16>(v3589)
  t421 = extract<15:8>(v3589)
  t422 = (v3686 - v3693)
  t423 = (((v3628 == 1) ? 0x1 : 0x0) & 0x1)
  t424 = zext<?>(v3707)
  t425 = (extract<31:0>(v3705) & v3708)
  t426 = extract<63:56>(v3712)
  t427 = extract<55:48>(v3712)
  t428 = extract<47:40>(v3712)
  t429 = extract<39:32>(v3712)
  t430 = extract<31:24>(v3711)
  t431 = extract<23:16>(v3711)
  t432 = extract<15:8>(v3711)
  t433 = extract<63:56>(v2879)
  t434 = extract<55:48>(v2879)
  t435 = extract<47:40>(v2879)
  t436 = extract<39:32>(v2879)
  t437 = extract<31:24>(v2879)
  t438 = extract<23:16>(v2879)
  t439 = extract<15:8>(v2879)
  t440 = extract<63:56>(v3821)
  t441 = extract<55:48>(v3821)
  t442 = extract<47:40>(v3821)
  t443 = extract<39:32>(v3821)
  t444 = extract<31:24>(v3821)
  t445 = extract<23:16>(v3821)
  t446 = extract<15:8>(v3821)
  t447 = (v4019 - v4026)
  t448 = (((v3957 == 1) ? 0x1 : 0x0) & 0x1)
  t449 = zext<?>(v4040)
  t450 = (extract<31:0>(v4038) & v4041)
  t451 = extract<63:56>(v4045)
  t452 = extract<55:48>(v4045)
  t453 = extract<47:40>(v4045)
  t454 = extract<39:32>(v4045)
  t455 = extract<31:24>(v4044)
  t456 = extract<23:16>(v4044)
  t457 = extract<15:8>(v4044)
  t458 = extract<63:56>(v4076)
  t459 = extract<55:48>(v4076)
  t460 = extract<47:40>(v4076)
  t461 = extract<39:32>(v4076)
  t462 = extract<31:24>(v4076)
  t463 = extract<23:16>(v4076)
  t464 = extract<15:8>(v4076)
  t465 = extract<63:56>(v4153)
  t466 = extract<55:48>(v4153)
  t467 = extract<47:40>(v4153)
  t468 = extract<39:32>(v4153)
  t469 = extract<31:24>(v4153)
  t470 = extract<23:16>(v4153)
  t471 = extract<15:8>(v4153)
  t472 = extract<63:56>(v4168)
  t473 = extract<55:48>(v4168)
  t474 = extract<47:40>(v4168)
  t475 = extract<39:32>(v4168)
  t476 = extract<31:24>(v4168)
  t477 = extract<23:16>(v4168)
  t478 = extract<15:8>(v4168)
  t479 = extract<63:56>(v4185)
  t480 = extract<55:48>(v4185)
  t481 = extract<47:40>(v4185)
  t482 = extract<39:32>(v4185)
  t483 = extract<31:24>(v4185)
  t484 = extract<23:16>(v4185)
  t485 = extract<15:8>(v4185)
  t486 = extract<63:56>(v4570)
  t487 = extract<55:48>(v4570)
  t488 = extract<47:40>(v4570)
  t489 = extract<39:32>(v4570)
  t490 = extract<31:24>(v4570)
  t491 = extract<23:16>(v4570)
  t492 = extract<15:8>(v4570)
  t493 = extract<63:56>(v4983)
  t494 = extract<55:48>(v4983)
  t495 = extract<47:40>(v4983)
  t496 = extract<39:32>(v4983)
  t497 = extract<31:24>(v4983)
  t498 = extract<23:16>(v4983)
  t499 = extract<15:8>(v4983)
  t500 = extract<63:56>(v5023)
  t501 = extract<55:48>(v5023)
  t502 = extract<47:40>(v5023)
  t503 = extract<39:32>(v5023)
  t504 = extract<31:24>(v5023)
  t505 = extract<23:16>(v5023)
  t506 = extract<15:8>(v5023)
  t507 = extract<63:56>(v5069)
  t508 = extract<55:48>(v5069)
  t509 = extract<47:40>(v5069)
  t510 = extract<39:32>(v5069)
  t511 = extract<31:24>(v5069)
  t512 = extract<23:16>(v5069)
  t513 = extract<15:8>(v5069)
  t514 = extract<63:56>(v5205)
  t515 = extract<55:48>(v5205)
  t516 = extract<47:40>(v5205)
  t517 = extract<39:32>(v5205)
  t518 = extract<31:24>(v5205)
  t519 = extract<23:16>(v5205)
  t520 = extract<15:8>(v5205)
  t521 = (0x1 & ((v5119 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v5227)
  t523 = (extract<31:0>(v5225) & v5228)
  t524 = extract<63:56>(v5448)
  t525 = extract<55:48>(v5448)
  t526 = extract<47:40>(v5448)
  t527 = extract<39:32>(v5448)
  t528 = extract<31:24>(v5448)
  t529 = extract<23:16>(v5448)
  t530 = extract<15:8>(v5448)
  t531 = extract<63:56>(v5662)
  t532 = extract<55:48>(v5662)
  t533 = extract<47:40>(v5662)
  t534 = extract<39:32>(v5662)
  t535 = extract<31:24>(v5662)
  t536 = extract<23:16>(v5662)
  t537 = extract<15:8>(v5662)
  t538 = (extract<31:0>(v5745) & 0x1fdc71)
  t539 = (v5729 - v5722)
  t540 = (extract<31:0>(v5738) + zext<?>(v5762))
  t541 = (v5729 - v5777)
  t542 = (v5768 - (v5752 + zext<?>(v5786)))
  t543 = (v5792 + 0xfee38)
  t544 = extract<63:56>(v5380)
  t545 = extract<55:48>(v5380)
  t546 = extract<47:40>(v5380)
  t547 = extract<39:32>(v5380)
  t548 = extract<31:24>(v5231)
  t549 = extract<23:16>(v5231)
  t550 = extract<15:8>(v5231)
  t551 = extract<63:56>(v6074)
  t552 = extract<55:48>(v6074)
  t553 = extract<47:40>(v6074)
  t554 = extract<39:32>(v6074)
  t555 = extract<31:24>(v6074)
  t556 = extract<23:16>(v6074)
  t557 = extract<15:8>(v6074)
  t558 = extract<63:56>(v6006)
  t559 = extract<55:48>(v6006)
  t560 = extract<47:40>(v6006)
  t561 = extract<39:32>(v6006)
  t562 = extract<31:24>(v6006)
  t563 = extract<23:16>(v6006)
  t564 = extract<15:8>(v6006)
  t565 = extract<63:56>(v6057)
  t566 = extract<55:48>(v6057)
  t567 = extract<47:40>(v6057)
  t568 = extract<39:32>(v6057)
  t569 = extract<31:24>(v6057)
  t570 = extract<23:16>(v6057)
  t571 = extract<15:8>(v6057)
  t572 = extract<63:56>(v6031)
  t573 = extract<55:48>(v6031)
  t574 = extract<47:40>(v6031)
  t575 = extract<39:32>(v6031)
  t576 = extract<31:24>(v6031)
  t577 = extract<23:16>(v6031)
  t578 = extract<15:8>(v6031)
  t579 = ((v6070 == 0) ? 0x1 : 0x0)
  t580 = zext<?>(v6131)
  t581 = (v6132 & 0xbe)
  t582 = (v6135 | v3711)
  t583 = extract<63:56>(v6219)
  t584 = extract<55:48>(v6219)
  t585 = extract<47:40>(v6219)
  t586 = extract<39:32>(v6219)
  t587 = extract<31:24>(v6219)
  t588 = extract<23:16>(v6219)
  t589 = extract<15:8>(v6219)
  t590 = extract<63:56>(v6238)
  t591 = extract<55:48>(v6238)
  t592 = extract<47:40>(v6238)
  t593 = extract<39:32>(v6238)
  t594 = extract<31:24>(v6238)
  t595 = extract<23:16>(v6238)
  t596 = extract<15:8>(v6238)
  t597 = extract<63:56>(v6476)
  t598 = extract<55:48>(v6476)
  t599 = extract<47:40>(v6476)
  t600 = extract<39:32>(v6476)
  t601 = extract<31:24>(v6476)
  t602 = extract<23:16>(v6476)
  t603 = extract<15:8>(v6476)
  t604 = extract<63:56>(v6521)
  t605 = extract<55:48>(v6521)
  t606 = extract<47:40>(v6521)
  t607 = extract<39:32>(v6521)
  t608 = extract<31:24>(v6521)
  t609 = extract<23:16>(v6521)
  t610 = extract<15:8>(v6521)
  t611 = extract<7:0>(v6680)
  t612 = (0x2 * extract<7:0>(v6680))
  t613 = (0x3 * extract<7:0>(v6680))
  t614 = (0x4 * extract<7:0>(v6680))
  t615 = (0x5 * extract<7:0>(v6680))
  t616 = (0x6 * extract<7:0>(v6680))
  t617 = (0x7 * extract<7:0>(v6680))
  t618 = (0x8 * extract<7:0>(v6680))
  t619 = (0x9 * extract<7:0>(v6680))
  t620 = (0xa * extract<7:0>(v6680))
  t621 = (0xb * extract<7:0>(v6680))
  t622 = (0xc * extract<7:0>(v6680))
  t623 = (0xd * extract<7:0>(v6680))
  t624 = (0xe * extract<7:0>(v6680))
  t625 = (0xf * extract<7:0>(v6680))
  t626 = (0x10 * extract<7:0>(v6680))
  t627 = (0x11 * extract<7:0>(v6680))
  t628 = (0x12 * extract<7:0>(v6680))
  t629 = (0x13 * extract<7:0>(v6680))
  t630 = (0x14 * extract<7:0>(v6680))
  t631 = (0x15 * extract<7:0>(v6680))
  t632 = (0x16 * extract<7:0>(v6680))
  t633 = (0x17 * extract<7:0>(v6680))
  t634 = (0x18 * extract<7:0>(v6680))
  t635 = (0x19 * extract<7:0>(v6680))
  t636 = (0x1a * extract<7:0>(v6680))
  t637 = (0x1b * extract<7:0>(v6680))
  t638 = (0x1c * extract<7:0>(v6680))
  t639 = (0x1d * extract<7:0>(v6680))
  t640 = (0x1e * extract<7:0>(v6680))
  t641 = (0x1f * extract<7:0>(v6680))
  t642 = (0x20 * extract<7:0>(v6680))
  t643 = (0x21 * extract<7:0>(v6680))
  t644 = (0x22 * extract<7:0>(v6680))
  t645 = (0x23 * extract<7:0>(v6680))
  t646 = (0x24 * extract<7:0>(v6680))
  t647 = (0x25 * extract<7:0>(v6680))
  t648 = (0x26 * extract<7:0>(v6680))
  t649 = (0x27 * extract<7:0>(v6680))
  t650 = (0x28 * extract<7:0>(v6680))
  t651 = (0x29 * extract<7:0>(v6680))
  t652 = (0x2a * extract<7:0>(v6680))
  t653 = (0x2b * extract<7:0>(v6680))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14263b141: mov rax, qword ptr [r12]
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

    // 0x1427a39a5: imul rcx, rsi
    rcx = v2836;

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

    // 0x1427a3c1a: movzx ecx, dil
    rcx = t86;

    // 0x1427a3c1e: and esi, ecx
    rsi = t87;

    // 0x1427a3c20: mov r9, rsi
    r9 = v3712;

    // 0x1427a3c31: mov rdi, r13
    rdi = v2879;

    // 0x1427a3c34: xor rdi, rsi
    rdi = t88;

    // 0x1427a3c37: imul rdi, rsi
    rdi = t89;

    // 0x1427a3c3b: mov rcx, rdi
    rcx = v3743;

    // 0x1427a3c3e: shr rcx, 0x3c
    rcx = t90;

    // 0x1427a3c42: mov r8, rdi
    r8 = v3743;

    // 0x1427a3c45: shr r8, 0x20
    r8 = t91;

    // 0x1427a3c49: shr r8, cl
    r8 = t92;

    // 0x1427a3c4c: xor r8, rdi
    r8 = t93;

    // 0x1427a3c4f: mov rbx, r8
    rbx = v3772;

    // 0x1427a3c5c: mov r11, r13
    r11 = v2879;

    // 0x1427a3c5f: xor r11, r8
    r11 = t94;

    // 0x1427a3c62: imul r11, r8
    r11 = t95;

    // 0x1427a3c66: mov rcx, r11
    rcx = v3792;

    // 0x1427a3c69: shr rcx, 0x3c
    rcx = t96;

    // 0x1427a3c6d: mov rdi, r11
    rdi = v3792;

    // 0x1427a3c70: shr rdi, 0x20
    rdi = t97;

    // 0x1427a3c74: shr rdi, cl
    rdi = t98;

    // 0x1427a3c77: imul rbx, rsi
    rbx = t99;

    // 0x1427a3c7b: xor rdi, r11
    rdi = t100;

    // 0x1427a3c7e: imul rdi, r8
    rdi = t101;

    // 0x1427a3c82: xor rdi, rbx
    rdi = t102;

    // 0x1427a3c8f: mov r8, r13
    r8 = v2879;

    // 0x1427a3c96: xor r8, rsi
    r8 = t103;

    // 0x1427a3c99: imul r8, rsi
    r8 = t104;

    // 0x1427a3c9d: mov rcx, r8
    rcx = v3865;

    // 0x1427a3ca0: shr rcx, 0x3c
    rcx = t105;

    // 0x1427a3ca4: mov r11, r8
    r11 = v3865;

    // 0x1427a3ca7: shr r11, 0x20
    r11 = t106;

    // 0x1427a3cab: shr r11, cl
    r11 = t107;

    // 0x1427a3cb8: xor rcx, rdi
    rcx = t108;

    // 0x1427a3cbb: xor r11, r8
    r11 = t109;

    // 0x1427a3cbe: imul r11, rsi
    r11 = t110;

    // 0x1427a3cc2: xor r11, rbx
    r11 = t111;

    // 0x1427a3cd6: xor rdi, r11
    rdi = t112;

    // 0x1427a3cdc: mov rax, qword ptr [rbp - 0x30]
    rax = v2997;

    // 0x1427a3ce3: or rdi, rcx
    rdi = t113;

    // 0x1427a3ce6: sete dil
    rdi = t114;

    // 0x1427a3cf4: xor r13, r8
    r13 = t115;

    // 0x1427a3cf7: imul r13, r8
    r13 = t116;

    // 0x1427a3cfb: mov rcx, r13
    rcx = v3970;

    // 0x1427a3cfe: shr rcx, 0x3c
    rcx = t117;

    // 0x1427a3d02: mov r15, r13
    r15 = v3970;

    // 0x1427a3d05: shr r15, 0x20
    r15 = t118;

    // 0x1427a3d09: shr r15, cl
    r15 = t119;

    // 0x1427a3d0c: xor r15, r13
    r15 = t120;

    // 0x1427a3d0f: imul r15, r8
    r15 = t121;

    // 0x1427a3d13: and dil, al
    rdi = t122;

    // 0x1427a3d16: mov r13, rax
    r13 = v3943;

    // 0x1427a3d19: xor r15, rbx
    r15 = t123;

    // 0x1427a3d2e: sete al
    rax = t124;

    // 0x1427a3d31: movzx ecx, dil
    rcx = t125;

    // 0x1427a3d35: and eax, ecx
    rax = t126;

    // 0x1427a3d46: or rax, rcx
    rax = t127;

    // 0x1427a3d60: or rcx, r9
    rcx = v3719;

    // 0x1427a3d63: or rcx, rax
    rcx = t128;

    // 0x1427a3d70: imul rdx, rcx
    rdx = t129;

    // 0x1427a3d7e: add rax, rdx
    rax = t130;

    // 0x1427a3d81: imul rax, qword ptr [r12 + 0x158]
    rax = t131;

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
    r9 = v4183;

    // 0x1427a3def: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x1427a3e09: mov r10, qword ptr [rbp - 0x38]
    r10 = v2898;

    // 0x1427a3e0d: imul rsi, r10
    rsi = v4259;

    // 0x1427a3e48: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2875;

    // 0x1427a3e4c: imul r8, rdi
    r8 = v4294;

    // 0x1427a3e66: imul rax, r13
    rax = v4351;

    // 0x1427a3e9a: imul r8, r10
    r8 = v4423;

    // 0x1427a3ebf: mov rsi, r9
    rsi = v4211;

    // 0x1427a3ed0: mov rax, rsi
    rax = v4484;

    // 0x1427a3ed6: mov rcx, rax
    rcx = v4495;

    // 0x1427a3f14: add rbx, rax
    rbx = t132;

    // 0x1427a3f1e: imul r15, rdi
    r15 = v4504;

    // 0x1427a3f3c: mov r9, rdx
    r9 = v4605;

    // 0x1427a3f3f: add rax, rcx
    rax = v4500;

    // 0x1427a3f57: add rcx, rax
    rcx = v4636;

    // 0x1427a3f5a: add rsi, rsi
    rsi = v4629;

    // 0x1427a3f5d: mov r12, rcx
    r12 = v4638;

    // 0x1427a3f60: sub rcx, rsi
    rcx = v4638;

    // 0x1427a3f63: mov rsi, rax
    rsi = v4611;

    // 0x1427a3f7b: mov rdx, rax
    rdx = v4611;

    // 0x1427a3fae: mov rax, r9
    rax = v4773;

    // 0x1427a3fc1: imul rcx, r13
    rcx = v4800;

    // 0x1427a3fdf: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3359;

    // 0x1427a3fe6: mov rdx, rbx
    rdx = v4832;

    // 0x1427a3fe9: xor rdx, rsi
    rdx = t133;

    // 0x1427a3fec: imul rdx, rsi
    rdx = t134;

    // 0x1427a3ff0: mov rcx, rdx
    rcx = v4843;

    // 0x1427a3ff3: shr rcx, 0x3c
    rcx = t135;

    // 0x1427a3ff7: mov rax, rdx
    rax = v4843;

    // 0x1427a3ffa: shr rax, 0x20
    rax = t136;

    // 0x1427a3ffe: shr rax, cl
    rax = t137;

    // 0x1427a4001: xor rax, rdx
    rax = t138;

    // 0x1427a400e: mov r12, rbx
    r12 = v4832;

    // 0x1427a4011: xor r12, rdx
    r12 = t139;

    // 0x1427a4014: imul r12, rdx
    r12 = t140;

    // 0x1427a4018: mov rcx, r12
    rcx = v4890;

    // 0x1427a401b: shr rcx, 0x3c
    rcx = t141;

    // 0x1427a401f: mov r15, r12
    r15 = v4890;

    // 0x1427a4022: shr r15, 0x20
    r15 = t142;

    // 0x1427a4026: shr r15, cl
    r15 = t143;

    // 0x1427a4029: imul rax, rsi
    rax = t144;

    // 0x1427a402d: xor r15, r12
    r15 = t145;

    // 0x1427a4030: imul r15, rdx
    r15 = t146;

    // 0x1427a4034: xor r15, rax
    r15 = t147;

    // 0x1427a4041: mov rsi, rbx
    rsi = v4832;

    // 0x1427a4044: xor rsi, rdx
    rsi = t148;

    // 0x1427a4047: imul rsi, rdx
    rsi = t149;

    // 0x1427a404b: mov rcx, rsi
    rcx = v4952;

    // 0x1427a404e: shr rcx, 0x3c
    rcx = t150;

    // 0x1427a4052: mov r12, rsi
    r12 = v4952;

    // 0x1427a4055: shr r12, 0x20
    r12 = t151;

    // 0x1427a4059: shr r12, cl
    r12 = t152;

    // 0x1427a4066: xor rcx, r15
    rcx = t153;

    // 0x1427a4069: mov r13, rcx
    r13 = v4983;

    // 0x1427a4070: xor r12, rsi
    r12 = t154;

    // 0x1427a4073: imul r12, rdx
    r12 = t155;

    // 0x1427a4077: xor r12, rax
    r12 = t156;

    // 0x1427a4084: xor rcx, r12
    rcx = t157;

    // 0x1427a4087: mov r12, rcx
    r12 = v5023;

    // 0x1427a4094: mov rsi, r10
    rsi = v4267;

    // 0x1427a409d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3361;

    // 0x1427a40a1: mov rdi, rcx
    rdi = v5065;

    // 0x1427a40a4: neg rdi
    rdi = t158;

    // 0x1427a40b5: sub r15, rcx
    r15 = t159;

    // 0x1427a40b8: mov rdi, rcx
    rdi = v5065;

    // 0x1427a40bb: add r15, 0xe7ffa
    r15 = t160;

    // 0x1427a40c2: imul r15, rdx
    r15 = v5100;

    // 0x1427a40c6: mov rcx, r13
    rcx = v4990;

    // 0x1427a40c9: or rcx, r12
    rcx = t161;

    // 0x1427a40cc: sete dl
    rdx = t162;

    // 0x1427a40d9: mov r10, rbx
    r10 = v4832;

    // 0x1427a40dc: xor r10, r12
    r10 = t163;

    // 0x1427a40df: imul r10, r12
    r10 = t164;

    // 0x1427a40e3: mov rcx, r10
    rcx = v5134;

    // 0x1427a40e6: shr rcx, 0x3c
    rcx = t165;

    // 0x1427a40ea: mov r13, r10
    r13 = v5134;

    // 0x1427a40ed: shr r13, 0x20
    r13 = t166;

    // 0x1427a40f1: shr r13, cl
    r13 = t167;

    // 0x1427a4102: xor r13, r10
    r13 = t168;

    // 0x1427a4105: imul r13, r12
    r13 = t169;

    // 0x1427a4109: mov rcx, rsi
    rcx = v5045;

    // 0x1427a410c: and cl, dl
    rcx = t170;

    // 0x1427a410e: xor r13, rax
    r13 = t171;

    // 0x1427a411b: xor rdx, r13
    rdx = t172;

    // 0x1427a4127: sete dl
    rdx = t173;

    // 0x1427a412a: movzx ecx, cl
    rcx = t174;

    // 0x1427a412d: and edx, ecx
    rdx = t175;

    // 0x1427a412f: mov r11, rdx
    r11 = v5232;

    // 0x1427a413c: mov r10, rbx
    r10 = v4832;

    // 0x1427a413f: xor r10, rdx
    r10 = t176;

    // 0x1427a4142: imul r10, rdx
    r10 = t177;

    // 0x1427a4146: mov rcx, r10
    rcx = v5252;

    // 0x1427a4149: shr rcx, 0x3c
    rcx = t178;

    // 0x1427a414d: mov r12, r10
    r12 = v5252;

    // 0x1427a4150: shr r12, 0x20
    r12 = t179;

    // 0x1427a4154: shr r12, cl
    r12 = t180;

    // 0x1427a4157: xor r12, r10
    r12 = t181;

    // 0x1427a415a: imul r12, rdx
    r12 = t182;

    // 0x1427a415e: xor r12, rax
    r12 = t183;

    // 0x1427a4161: sub r12, rdi
    r12 = t184;

    // 0x1427a4164: mov rcx, r12
    rcx = v5299;

    // 0x1427a4167: sub rcx, r15
    rcx = t185;

    // 0x1427a4174: add rsi, rcx
    rsi = t186;

    // 0x1427a4177: mov rax, qword ptr [rbp - 0x10]
    rax = v2875;

    // 0x1427a4188: mov r10, rbx
    r10 = v4832;

    // 0x1427a418b: xor r10, rdx
    r10 = t187;

    // 0x1427a418e: imul r10, rdx
    r10 = t188;

    // 0x1427a4192: mov rcx, r10
    rcx = v5347;

    // 0x1427a4195: shr rcx, 0x3c
    rcx = t189;

    // 0x1427a4199: mov r8, r10
    r8 = v5347;

    // 0x1427a419c: shr r8, 0x20
    r8 = t190;

    // 0x1427a41a0: shr r8, cl
    r8 = t191;

    // 0x1427a41a3: imul rsi, r11
    rsi = t192;

    // 0x1427a41a7: mov r14, r11
    r14 = v5239;

    // 0x1427a41aa: add rsi, r15
    rsi = t193;

    // 0x1427a41ad: xor r8, r10
    r8 = t194;

    // 0x1427a41b0: imul r8, rdx
    r8 = t195;

    // 0x1427a41be: mov r10, qword ptr [rbp - 0x28]
    r10 = v2879;

    // 0x1427a41c2: xor r10, rdx
    r10 = t196;

    // 0x1427a41c5: imul r10, rdx
    r10 = t197;

    // 0x1427a41c9: mov rcx, r10
    rcx = v5412;

    // 0x1427a41cc: shr rcx, 0x3c
    rcx = t198;

    // 0x1427a41d0: mov r15, r10
    r15 = v5412;

    // 0x1427a41d3: shr r15, 0x20
    r15 = t199;

    // 0x1427a41d7: shr r15, cl
    r15 = t200;

    // 0x1427a41da: xor r8, qword ptr [rbp - 0x18]
    r8 = t201;

    // 0x1427a41de: sub r8, rdi
    r8 = t202;

    // 0x1427a41e5: xor r15, r10
    r15 = t203;

    // 0x1427a41e8: imul r15, rdx
    r15 = t204;

    // 0x1427a41ec: xor r15, qword ptr [rbp - 0xa8]
    r15 = t205;

    // 0x1427a41fa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5069;

    // 0x1427a41fe: sub rcx, rsi
    rcx = t206;

    // 0x1427a420b: add rdx, rcx
    rdx = t207;

    // 0x1427a420e: imul rdx, rax
    rdx = v5510;

    // 0x1427a4212: mov r10, r8
    r10 = v5448;

    // 0x1427a4215: sub r10, rsi
    r10 = t208;

    // 0x1427a4218: sub r10, rdx
    r10 = t209;

    // 0x1427a4225: add r10, rax
    r10 = t210;

    // 0x1427a4228: mov r8, qword ptr [rbp - 0x50]
    r8 = v3712;

    // 0x1427a422c: imul r10, r8
    r10 = t211;

    // 0x1427a4230: add r15, rcx
    r15 = t212;

    // 0x1427a4233: lea r13, [rdx + r10]
    r13 = t213;

    // 0x1427a4237: sub rcx, r13
    rcx = t214;

    // 0x1427a4244: add rax, rcx
    rax = t215;

    // 0x1427a4247: sub r15, rdx
    r15 = t216;

    // 0x1427a424a: sub r15, r10
    r15 = t217;

    // 0x1427a424d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4063;

    // 0x1427a4254: imul rax, r11
    rax = v5576;

    // 0x1427a4258: sub r15, rax
    r15 = t218;

    // 0x1427a4265: add rcx, r15
    rcx = t219;

    // 0x1427a4268: add rsi, qword ptr [rbp - 0x70]
    rsi = t220;

    // 0x1427a426c: add rsi, r13
    rsi = t221;

    // 0x1427a426f: add rsi, rax
    rsi = t222;

    // 0x1427a427c: add rax, rsi
    rax = t223;

    // 0x1427a427f: imul rcx, qword ptr [rbp - 0x58]
    rcx = t224;

    // 0x1427a4284: add rax, rcx
    rax = t225;

    // 0x1427a4295: and rax, rbx
    rax = t226;

    // 0x1427a4298: add rax, rax
    rax = t227;

    // 0x1427a42a5: add rcx, rbx
    rcx = t228;

    // 0x1427a42a8: mov rdx, rcx
    rdx = v5700;

    // 0x1427a42ab: sub rcx, rax
    rcx = t229;

    // 0x1427a42b8: mov r10, rbx
    r10 = v4832;

    // 0x1427a42bb: and r10, rsi
    r10 = t230;

    // 0x1427a42be: and rdx, rsi
    rdx = t231;

    // 0x1427a42c1: mov rax, rbx
    rax = v4832;

    // 0x1427a42c4: shr rax, 0x2a
    rax = t232;

    // 0x1427a42c8: shr rbx, 0x29
    rbx = t233;

    // 0x1427a42cc: and ebx, 0x1fdc71
    rbx = t234;

    // 0x1427a42d5: adc eax, 0
    rax = t235;

    // 0x1427a42d8: and rcx, rsi
    rcx = t236;

    // 0x1427a42de: sbb eax, ebx
    rax = t237;

    // 0x1427a42e0: add eax, 0xfee38
    rax = t238;

    // 0x1427a42e5: shl rax, 0x2a
    rax = t239;

    // 0x1427a42e9: or rax, rcx
    rax = t240;

    // 0x1427a42ec: mov r10b, byte ptr [rbp - 2]
    r10 = t241;

    // 0x1427a42f0: mov cl, byte ptr [rbp - 1]
    rcx = t242;

    // 0x1427a42f3: or cl, r10b
    rcx = t242;

    // 0x1427a4300: mov rbx, r14
    rbx = v5380;

    // 0x1427a4307: or r14, r15
    r14 = v5380;

    // 0x1427a430a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5485;

    // 0x1427a430e: mov r13, rcx
    r13 = v5866;

    // 0x1427a4311: mov rdx, r8
    rdx = v5550;

    // 0x1427a4314: or r13, r8
    r13 = t243;

    // 0x1427a4317: or r13, r14
    r13 = t244;

    // 0x1427a431a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4168;

    // 0x1427a4321: sub r8, rax
    r8 = t245;

    // 0x1427a4324: imul r13, r8
    r13 = t246;

    // 0x1427a4328: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2879;

    // 0x1427a432c: sub rsi, rax
    rsi = t247;

    // 0x1427a432f: or r15, rcx
    r15 = v5866;

    // 0x1427a4332: or r15, rbx
    r15 = t248;

    // 0x1427a4335: or r15, qword ptr [rbp - 0x68]
    r15 = t249;

    // 0x1427a4339: or r15, rdx
    r15 = t250;

    // 0x1427a433c: mov rbx, rdx
    rbx = v5870;

    // 0x1427a433f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4570;

    // 0x1427a4346: imul rcx, r15
    rcx = t251;

    // 0x1427a434a: mov rdx, rsi
    rdx = v5902;

    // 0x1427a434d: imul r15, rsi
    r15 = t252;

    // 0x1427a4351: sub rdx, r13
    rdx = t253;

    // 0x1427a4354: sub r8, r13
    r8 = t254;

    // 0x1427a4357: lea rsi, [rax + r13]
    rsi = t255;

    // 0x1427a435b: imul rdx, r11
    rdx = v5952;

    // 0x1427a435f: add rsi, rdx
    rsi = t256;

    // 0x1427a4362: mov r13, r8
    r13 = v5960;

    // 0x1427a4365: sub r13, rdx
    r13 = t257;

    // 0x1427a4368: mov r8, qword ptr [rbp - 0x58]
    r8 = v4045;

    // 0x1427a436c: imul r13, r8
    r13 = t258;

    // 0x1427a4370: add r13, rsi
    r13 = t259;

    // 0x1427a4373: mov rdx, r13
    rdx = v5998;

    // 0x1427a4387: mov r13, rsi
    r13 = v6010;

    // 0x1427a438e: add r15, rax
    r15 = t260;

    // 0x1427a4398: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5205;

    // 0x1427a439c: or rsi, qword ptr [rbp - 0x80]
    rsi = t261;

    // 0x1427a43a0: mov rax, rcx
    rax = v5942;

    // 0x1427a43a3: add rax, r13
    rax = t262;

    // 0x1427a43a6: or rsi, qword ptr [rbp - 0x88]
    rsi = t263;

    // 0x1427a43ad: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x1427a43b4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5662;

    // 0x1427a43c8: setne al
    rax = t264;

    // 0x1427a43cb: or al, r10b
    rax = t264;

    // 0x1427a43d2: movzx eax, al
    rax = t265;

    // 0x1427a43d5: and eax, ecx
    rax = t266;

    // 0x1427a43d7: or eax, ebx
    rax = t267;

    // 0x1427a43d9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4211;

    // 0x1427a4400: add rcx, rsi
    rcx = v6151;

    // 0x1427a4403: mov rax, rdx
    rax = v6165;

    // 0x1427a4406: sub rax, rsi
    rax = v6177;

    // 0x1427a4409: add rax, r9
    rax = v4773;

    // 0x1427a440c: imul rax, r11
    rax = v6187;

    // 0x1427a4410: add rcx, rax
    rcx = v6195;

    // 0x1427a4416: imul rdx, r8
    rdx = t268;

    // 0x1427a441a: add rdx, rcx
    rdx = t269;

    // 0x1427a4424: mov rax, qword ptr [rbp - 0xd8]
    rax = v4153;

    // 0x1427a443c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4185;

    // 0x1427a4443: imul rax, rcx
    rax = t270;

    // 0x1427a4447: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4551;

    // 0x1427a444b: lea rdx, [rsi + rcx]
    rdx = t271;

    // 0x1427a444f: add rax, rsi
    rax = t272;

    // 0x1427a445c: add rcx, r12
    rcx = t273;

    // 0x1427a445f: mov r9, qword ptr [rbp - 0x78]
    r9 = v5380;

    // 0x1427a4463: imul rcx, r9
    rcx = t274;

    // 0x1427a4467: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5069;

    // 0x1427a446b: sub rsi, rcx
    rsi = t275;

    // 0x1427a4478: add r11, rsi
    r11 = t276;

    // 0x1427a447b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5485;

    // 0x1427a447f: imul r11, rdi
    r11 = v6299;

    // 0x1427a4483: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5448;

    // 0x1427a4487: sub rbx, rcx
    rbx = t277;

    // 0x1427a448a: sub rbx, r11
    rbx = t278;

    // 0x1427a4497: add rbx, rsi
    rbx = t279;

    // 0x1427a44a4: mov r10, qword ptr [rbp - 0x30]
    r10 = v5047;

    // 0x1427a44a8: imul r8, r10
    r8 = v6341;

    // 0x1427a44b6: imul r10, rsi
    r10 = v6349;

    // 0x1427a44c7: imul r15, r9
    r15 = t280;

    // 0x1427a44cb: imul r14, rdx
    r14 = t281;

    // 0x1427a44cf: sub rax, r14
    rax = t282;

    // 0x1427a44d2: mov rsi, rdi
    rsi = v6307;

    // 0x1427a44d5: imul rax, rdi
    rax = v6373;

    // 0x1427a44d9: sub r10, r15
    r10 = t283;

    // 0x1427a44e6: add rdi, r10
    rdi = t284;

    // 0x1427a44e9: imul rdi, rsi
    rdi = v6397;

    // 0x1427a44ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3712;

    // 0x1427a44f1: imul rbx, rsi
    rbx = t285;

    // 0x1427a44f5: sub r10, rdi
    r10 = t286;

    // 0x1427a44f8: mov r9, r10
    r9 = v6415;

    // 0x1427a44fb: mov r12, r10
    r12 = v6415;

    // 0x1427a44fe: imul r9, rsi
    r9 = t287;

    // 0x1427a4502: mov r10, qword ptr [rbp - 0x68]
    r10 = v4076;

    // 0x1427a4506: or rsi, r10
    rsi = t288;

    // 0x1427a4509: sub rdx, r14
    rdx = t289;

    // 0x1427a450c: sub rdx, rax
    rdx = t290;

    // 0x1427a450f: imul rdx, rsi
    rdx = t291;

    // 0x1427a4513: add r14, qword ptr [rbp - 0x28]
    r14 = t292;

    // 0x1427a4517: add r14, rax
    r14 = t293;

    // 0x1427a451a: add r14, rdx
    r14 = t294;

    // 0x1427a4524: add rcx, qword ptr [rbp - 0x70]
    rcx = t295;

    // 0x1427a4528: add rcx, r11
    rcx = t296;

    // 0x1427a4535: add rax, rcx
    rax = t297;

    // 0x1427a4538: add rax, rbx
    rax = t298;

    // 0x1427a4542: sub r12, r9
    r12 = t299;

    // 0x1427a454f: add rax, r12
    rax = t300;

    // 0x1427a4552: imul rax, r10
    rax = t301;

    // 0x1427a455a: add r8, r15
    r8 = t302;

    // 0x1427a455d: add r8, rdi
    r8 = t303;

    // 0x1427a4560: add r8, r9
    r8 = t304;

    // 0x1427a4563: add r8, rax
    r8 = t305;

    // 0x1427a4570: add rax, r8
    rax = t306;

    // 0x1427a4573: add rax, qword ptr [rbp - 0x10]
    rax = t307;

    // 0x1427a4577: mov r12, r13
    r12 = v6072;

    // 0x1427a4581: pop rbp
    rbp = v2057;

    // 0x14040b274: mov rsp, r12
    rsp = v6620;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6006;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6057;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6031;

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
    rax = v6219;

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
    rdi = v6238;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6476;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040b284: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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

    // 0x1403b99f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14263b152: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14263b163: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427a38fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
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
    *(bytes<0>*)<sym> = 0x4d02ae5af29df639;

    // 0x1427a3961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4d02ae5af29df63a;

    // 0x1427a397b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbc5875c26a85067c;

    // 0x1427a3981: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2898;

    // 0x1427a398f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbc5875c26a85067b;

    // 0x1427a3995: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427a399e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x1427a39af: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2961;

    // 0x1427a39bf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1f45879a120be2;

    // 0x1427a39c5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2997;

    // 0x1427a3aec: cmp r15, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x1427a3af7: and ecx, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x1427a3b09: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v3361;

    // 0x1427a3b75: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v3359;

    // 0x1427a3bae: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t408;
    *(uint8_t*)0x7fff001fee1e = t409;
    *(uint8_t*)0x7fff001fee1d = t410;
    *(uint8_t*)0x7fff001fee1c = t411;
    *(uint8_t*)0x7fff001fee1b = t412;
    *(uint8_t*)0x7fff001fee1a = t413;
    *(uint8_t*)0x7fff001fee19 = t414;
    *(uint64_t*)0x7fff001fee18 = v3476;

    // 0x1427a3bc6: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v3589;

    // 0x1427a3bd4: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xbe;

    // 0x1427a3c0e: cmp r9, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1427a3c1a: movzx ecx, dil
    *(bytes<0>*)<sym> = t423;
    *(bytes<0>*)<sym> = t424;

    // 0x1427a3c1e: and esi, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1427a3c23: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t426;
    *(uint8_t*)0x7fff001fede6 = t427;
    *(uint8_t*)0x7fff001fede5 = t428;
    *(uint8_t*)0x7fff001fede4 = t429;
    *(uint8_t*)0x7fff001fede3 = t430;
    *(uint8_t*)0x7fff001fede2 = t431;
    *(uint8_t*)0x7fff001fede1 = t432;
    *(uint64_t*)0x7fff001fede0 = v3712;

    // 0x1427a3c92: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t433;
    *(uint8_t*)0x7fff001fee0e = t434;
    *(uint8_t*)0x7fff001fee0d = t435;
    *(uint8_t*)0x7fff001fee0c = t436;
    *(uint8_t*)0x7fff001fee0b = t437;
    *(uint8_t*)0x7fff001fee0a = t438;
    *(uint8_t*)0x7fff001fee09 = t439;
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x1427a3cc5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t440;
    *(uint8_t*)0x7fff001fed8e = t441;
    *(uint8_t*)0x7fff001fed8d = t442;
    *(uint8_t*)0x7fff001fed8c = t443;
    *(uint8_t*)0x7fff001fed8b = t444;
    *(uint8_t*)0x7fff001fed8a = t445;
    *(uint8_t*)0x7fff001fed89 = t446;
    *(uint64_t*)0x7fff001fed88 = v3821;

    // 0x1427a3d26: cmp r15, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x1427a3d31: movzx ecx, dil
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1427a3d35: and eax, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1427a3d37: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint64_t*)0x7fff001fedd8 = v4045;

    // 0x1427a3d3f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4063;

    // 0x1427a3d49: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t458;
    *(uint8_t*)0x7fff001fedce = t459;
    *(uint8_t*)0x7fff001fedcd = t460;
    *(uint8_t*)0x7fff001fedcc = t461;
    *(uint8_t*)0x7fff001fedcb = t462;
    *(uint8_t*)0x7fff001fedca = t463;
    *(uint8_t*)0x7fff001fedc9 = t464;
    *(uint64_t*)0x7fff001fedc8 = v4076;

    // 0x1427a3d56: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4103;

    // 0x1427a3d8a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t465;
    *(uint8_t*)0x7fff001fed5e = t466;
    *(uint8_t*)0x7fff001fed5d = t467;
    *(uint8_t*)0x7fff001fed5c = t468;
    *(uint8_t*)0x7fff001fed5b = t469;
    *(uint8_t*)0x7fff001fed5a = t470;
    *(uint8_t*)0x7fff001fed59 = t471;
    *(uint64_t*)0x7fff001fed58 = v4153;

    // 0x1427a3d96: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t472;
    *(uint8_t*)0x7fff001fed6e = t473;
    *(uint8_t*)0x7fff001fed6d = t474;
    *(uint8_t*)0x7fff001fed6c = t475;
    *(uint8_t*)0x7fff001fed6b = t476;
    *(uint8_t*)0x7fff001fed6a = t477;
    *(uint8_t*)0x7fff001fed69 = t478;
    *(uint64_t*)0x7fff001fed68 = v4168;

    // 0x1427a3db5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t479;
    *(uint8_t*)0x7fff001fed56 = t480;
    *(uint8_t*)0x7fff001fed55 = t481;
    *(uint8_t*)0x7fff001fed54 = t482;
    *(uint8_t*)0x7fff001fed53 = t483;
    *(uint8_t*)0x7fff001fed52 = t484;
    *(uint8_t*)0x7fff001fed51 = t485;
    *(uint64_t*)0x7fff001fed50 = v4185;

    // 0x1427a3dcf: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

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
    *(uint64_t*)0x7fff001fed78 = v4211;

    // 0x1427a3efc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x39;
    *(uint8_t*)0x7fff001fed96 = 0xad;
    *(uint8_t*)0x7fff001fed95 = 0xe4;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0x3;
    *(uint8_t*)0x7fff001fed91 = 0x99;
    *(uint64_t*)0x7fff001fed90 = v4531;

    // 0x1427a3f10: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x59;
    *(uint8_t*)0x7fff001fedee = 0x7;
    *(uint8_t*)0x7fff001feded = 0xeb;
    *(uint8_t*)0x7fff001fedec = 0x63;
    *(uint8_t*)0x7fff001fedeb = 0x93;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint64_t*)0x7fff001fede8 = v4551;

    // 0x1427a3f17: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t486;
    *(uint8_t*)0x7fff001fed9e = t487;
    *(uint8_t*)0x7fff001fed9d = t488;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint8_t*)0x7fff001fed9b = t490;
    *(uint8_t*)0x7fff001fed9a = t491;
    *(uint8_t*)0x7fff001fed99 = t492;
    *(uint64_t*)0x7fff001fed98 = v4570;

    // 0x1427a3f8d: cmp r12, rdx
    *(bytes<0>*)<sym> = v4698;

    // 0x1427a3f97: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a406c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t493;
    *(uint8_t*)0x7fff001fedb6 = t494;
    *(uint8_t*)0x7fff001fedb5 = t495;
    *(uint8_t*)0x7fff001fedb4 = t496;
    *(uint8_t*)0x7fff001fedb3 = t497;
    *(uint8_t*)0x7fff001fedb2 = t498;
    *(uint8_t*)0x7fff001fedb1 = t499;
    *(uint64_t*)0x7fff001fedb0 = v4983;

    // 0x1427a408a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t504;
    *(uint8_t*)0x7fff001fedaa = t505;
    *(uint8_t*)0x7fff001feda9 = t506;
    *(uint64_t*)0x7fff001feda8 = v5023;

    // 0x1427a4099: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5047;

    // 0x1427a40a7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v5069;

    // 0x1427a40fe: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4822;

    // 0x1427a411e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t514;
    *(uint8_t*)0x7fff001fedfe = t515;
    *(uint8_t*)0x7fff001fedfd = t516;
    *(uint8_t*)0x7fff001fedfc = t517;
    *(uint8_t*)0x7fff001fedfb = t518;
    *(uint8_t*)0x7fff001fedfa = t519;
    *(uint8_t*)0x7fff001fedf9 = t520;
    *(uint64_t*)0x7fff001fedf8 = v5205;

    // 0x1427a412a: movzx ecx, cl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x1427a412d: and edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1427a41e1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t524;
    *(uint8_t*)0x7fff001fedf6 = t525;
    *(uint8_t*)0x7fff001fedf5 = t526;
    *(uint8_t*)0x7fff001fedf4 = t527;
    *(uint8_t*)0x7fff001fedf3 = t528;
    *(uint8_t*)0x7fff001fedf2 = t529;
    *(uint8_t*)0x7fff001fedf1 = t530;
    *(uint64_t*)0x7fff001fedf0 = v5448;

    // 0x1427a41f6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5485;

    // 0x1427a4287: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v5662;

    // 0x1427a42cc: and ebx, 0x1fdc71
    *(bytes<0>*)<sym> = t538;

    // 0x1427a42d2: cmp rdx, r10
    *(bytes<0>*)<sym> = t539;

    // 0x1427a42d5: adc eax, 0
    *(bytes<0>*)<sym> = t540;

    // 0x1427a42db: cmp rdx, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x1427a42de: sbb eax, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1427a42e0: add eax, 0xfee38
    *(bytes<0>*)<sym> = t543;

    // 0x1427a4303: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t544;
    *(uint8_t*)0x7fff001fedbe = t545;
    *(uint8_t*)0x7fff001fedbd = t546;
    *(uint8_t*)0x7fff001fedbc = t547;
    *(uint8_t*)0x7fff001fedbb = t548;
    *(uint8_t*)0x7fff001fedba = t549;
    *(uint8_t*)0x7fff001fedb9 = t550;
    *(uint64_t*)0x7fff001fedb8 = v5380;

    // 0x1427a438a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xa6;
    *(uint8_t*)0x7fff001fee0e = 0xf8;
    *(uint8_t*)0x7fff001fee0d = 0x14;
    *(uint8_t*)0x7fff001fee0c = 0x9c;
    *(uint8_t*)0x7fff001fee0b = 0x6c;
    *(uint8_t*)0x7fff001fee0a = 0xed;
    *(uint8_t*)0x7fff001fee09 = 0x3;
    *(uint64_t*)0x7fff001fee08 = v6010;

    // 0x1427a43b8: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v6074;

    // 0x1427a43bc: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v6006;

    // 0x1427a43c0: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t565;
    *(uint8_t*)0x7fff001fee76 = t566;
    *(uint8_t*)0x7fff001fee75 = t567;
    *(uint8_t*)0x7fff001fee74 = t568;
    *(uint8_t*)0x7fff001fee73 = t569;
    *(uint8_t*)0x7fff001fee72 = t570;
    *(uint8_t*)0x7fff001fee71 = t571;
    *(uint64_t*)0x7fff001fee70 = v6057;

    // 0x1427a43c4: mov qword ptr [r13 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t572;
    *(uint8_t*)0x7fff001fee96 = t573;
    *(uint8_t*)0x7fff001fee95 = t574;
    *(uint8_t*)0x7fff001fee94 = t575;
    *(uint8_t*)0x7fff001fee93 = t576;
    *(uint8_t*)0x7fff001fee92 = t577;
    *(uint8_t*)0x7fff001fee91 = t578;
    *(uint64_t*)0x7fff001fee90 = v6031;

    // 0x1427a43d2: movzx eax, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x1427a43d5: and eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1427a43d7: or eax, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x1427a441d: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v6219;

    // 0x1427a442b: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t590;
    *(uint8_t*)0x7fff001fef9e = t591;
    *(uint8_t*)0x7fff001fef9d = t592;
    *(uint8_t*)0x7fff001fef9c = t593;
    *(uint8_t*)0x7fff001fef9b = t594;
    *(uint8_t*)0x7fff001fef9a = t595;
    *(uint8_t*)0x7fff001fef99 = t596;
    *(uint64_t*)0x7fff001fef98 = v6238;

    // 0x1427a451d: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
    *(uint64_t*)0x7fff001fefb0 = v6476;

    // 0x1427a453b: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v6521;

    // 0x14040b277: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14040b27c;

    // 0x14040b284: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14040b288;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;
```
