# Devirtualized pseudocode — chain driver_140496135

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496135` |
| seed | `0xa7d1c76a4fea8843` |
| insns_emulated | `3796` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1622` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 6827 |
| stmts after lifting | 2091 |
| constant-only writes before fold | 967 |
| constant-only writes after fold  | 967 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x7fff001ff070
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1624
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2055)
    t2 = (v2813 - v2805)
    t3 = (v2823 + v2815)
    t4 = (v2944 + v2805)
    t5 = (v2988 ^ v2986)
    t6 = (v2990 * v2986)
    t7 = (v3001 >> 0x3c)
    t8 = (v3010 >> 0x20)
    t9 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t10 = (v3019 ^ v2997)
   t11 = (v3026 * v2986)
   t12 = (v3039 ^ v3037)
   t13 = (v3041 * v3037)
   t14 = (v3052 >> 0x3c)
   t15 = (v3061 >> 0x20)
   t16 = (v3063 >> (zext<64>(extract<7:0>(v3054)) & 0x3f))
   t17 = (v3070 ^ v3048)
   t18 = (v3077 * v3037)
   t19 = (v3084 ^ v3033)
   t20 = (v3095 + v3088)
   t21 = (v3107 ^ v3105)
   t22 = (v3109 * v3105)
   t23 = (v3120 >> 0x3c)
   t24 = (v3129 >> 0x20)
   t25 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t26 = (v3138 ^ v3116)
   t27 = (v3145 * v3105)
   t28 = (v3152 ^ v3033)
   t29 = (v3165 ^ v3163)
   t30 = (v3180 * v3163)
   t31 = (v3191 >> 0x3c)
   t32 = (v3200 >> 0x20)
   t33 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t34 = (v3216 ^ v3156)
   t35 = (v3209 ^ v3187)
   t36 = (v3225 * v3163)
   t37 = (v3232 ^ v3033)
   t38 = (v3243 ^ v3236)
   t39 = (v3245 | v3218)
   t40 = concat(0x0, ((v3295 == 1) ? 0x1 : 0x0))
   t41 = (v3301 ^ v3299)
   t42 = (v3303 * v3299)
   t43 = (v3314 >> 0x3c)
   t44 = (v3323 >> 0x20)
   t45 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t46 = (v3332 ^ v3310)
   t47 = (v3339 * v3299)
   t48 = (v3346 ^ v3033)
   t49 = concat(0x0, ((v3365 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3371)
   t51 = (v3372 * v3097)
   t52 = (v3400 ^ v3398)
   t53 = (v3404 * v3398)
   t54 = (v3415 >> 0x3c)
   t55 = (v3424 >> 0x20)
   t56 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t57 = (v3433 ^ v3411)
   t58 = (v3449 ^ v3447)
   t59 = (v3451 * v3447)
   t60 = (v3462 >> 0x3c)
   t61 = (v3471 >> 0x20)
   t62 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t63 = (v3440 * v3398)
   t64 = (v3480 ^ v3458)
   t65 = (v3491 * v3447)
   t66 = (v3487 ^ v3498)
   t67 = (v3522 ^ v3509)
   t68 = (v3524 * v3509)
   t69 = (v3535 >> 0x3c)
   t70 = (v3544 >> 0x20)
   t71 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t72 = (v3560 ^ v3502)
   t73 = (v3553 ^ v3531)
   t74 = (v3580 * v3509)
   t75 = (v3587 ^ v3498)
   t76 = (v3609 ^ v3602)
   t77 = (v3631 ^ v3629)
   t78 = (v3633 * v3629)
   t79 = (v3644 >> 0x3c)
   t80 = (v3653 >> 0x20)
   t81 = (v3655 >> (zext<64>(extract<7:0>(v3646)) & 0x3f))
   t82 = (v3662 ^ v3640)
   t83 = (v3669 * v3629)
   t84 = (v3680 + v3383)
   t85 = (v3676 ^ v3498)
   t86 = (v3708 ^ v3701)
   t87 = concat(0x0, ((v3722 == 1) ? 0x1 : 0x0))
   t88 = (v3750 * v3737)
   t89 = (v3758 ^ v3756)
   t90 = (v3762 * v3756)
   t91 = (v3773 >> 0x3c)
   t92 = (v3782 >> 0x20)
   t93 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t94 = (v3791 ^ v3769)
   t95 = (v3809 ^ v3805)
   t96 = (v3811 * v3805)
   t97 = (v3822 >> 0x3c)
   t98 = (v3831 >> 0x20)
   t99 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
  t100 = (v3798 * v3756)
  t101 = (v3840 ^ v3818)
  t102 = (v3851 * v3805)
  t103 = (v3847 ^ v3858)
  t104 = (v3871 ^ v3869)
  t105 = (v3886 * v3869)
  t106 = (v3897 >> 0x3c)
  t107 = (v3906 >> 0x20)
  t108 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
  t109 = (v3922 ^ v3862)
  t110 = (v3915 ^ v3893)
  t111 = (v3944 * v3869)
  t112 = (v3951 ^ v3858)
  t113 = (v3975 ^ v3955)
  t114 = (v3999 ^ v3997)
  t115 = (v4001 * v3997)
  t116 = (v4012 >> 0x3c)
  t117 = (v4021 >> 0x20)
  t118 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
  t119 = (v4030 ^ v4008)
  t120 = (v4037 * v3997)
  t121 = (v4044 ^ v3962)
  t122 = (v4055 ^ v4048)
  t123 = (v4097 | v3931)
  t124 = (v4099 | v4057)
  t125 = concat(0x0, ((v4111 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v4117)
  t127 = concat(extract<63:8>(v3769), 0x0)
  t128 = (v3717 | v3611)
  t129 = (v4224 | v3562)
  t130 = concat(0x0, ((v4236 == 0) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v4236 == 0) ? 0x1 : 0x0) & 0x94))
  t132 = zext<?>(v4277)
  t133 = (v4269 | v4278)
  t134 = (v4280 | v4125)
  t135 = (v4294 * v4287)
  t136 = (v4300 + v4296)
  t137 = (v4302 * v2403)
  t138 = (v4645 | v3562)
  t139 = concat(0x0, ((v4652 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (0x1 & ((v4652 == 1) ? 0x1 : 0x0)))
  t141 = zext<?>(v4724)
  t142 = zext<?>(v4729)
  t143 = (v4899 * v3737)
  t144 = (v4983 ^ v4981)
  t145 = (v4985 * v4981)
  t146 = (v4996 >> 0x3c)
  t147 = (v5005 >> 0x20)
  t148 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
  t149 = (v5014 ^ v4992)
  t150 = (v5021 * v4981)
  t151 = (v5028 ^ v3498)
  t152 = (v5039 + v5032)
  t153 = (v5051 ^ v5049)
  t154 = (v5053 * v5049)
  t155 = (v5064 >> 0x3c)
  t156 = (v5073 >> 0x20)
  t157 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t158 = (v5082 ^ v5060)
  t159 = (v5089 * v5049)
  t160 = (v5096 ^ v3858)
  t161 = -(v5111)
  t162 = (v5132 - v5109)
  t163 = (v5134 + 0xb49b5)
  t164 = (v5167 - v5150)
  t165 = (v5041 + v5169)
  t166 = (v5177 * v5185)
  t167 = (v5169 - v5187)
  t168 = (v5199 + v5191)
  t169 = (v5100 + v5191)
  t170 = (v5215 - v5211)
  t171 = (v5231 + v5223)
  t172 = (v5150 + v3682)
  t173 = (v5241 + v5187)
  t174 = (v5191 - v5211)
  t175 = (v5249 + v5211)
  t176 = (v5233 * v5273)
  t177 = (v5257 - v5275)
  t178 = (v5265 + v5275)
  t179 = (v5295 + v5279)
  t180 = (v5279 - v5307)
  t181 = (v5287 + v5307)
  t182 = (v5327 + v5319)
  t183 = (v5362 | v5154)
  t184 = (v5373 * v4654)
  t185 = (v5379 * v4654)
  t186 = (v5387 * v5385)
  t187 = (v5389 + v5375)
  t188 = (v5381 * v5371)
  t189 = (v5405 * v4654)
  t190 = (v5447 & 0xffffffffffffff00)
  t191 = (v5449 + v5407)
  t192 = (v5456 + v5481)
  t193 = (v5491 * v4654)
  t194 = (v4654 * v5385)
  t195 = (v5439 + v5401)
  t196 = (v5401 - v5511)
  t197 = (v5493 + v5515)
  t198 = (v5483 + v5515)
  t199 = (v5497 + v5515)
  t200 = (v5511 + v5393)
  t201 = (v5523 * v5273)
  t202 = (v5531 - v5557)
  t203 = (v5539 - v5557)
  t204 = (v5547 + v5557)
  t205 = (v5569 - v5585)
  t206 = (v5577 + v5585)
  t207 = (v5623 * v5625)
  t208 = (v5364 * v5625)
  t209 = (v5637 * v5639)
  t210 = (v5641 + v5627)
  t211 = (v5633 * v5621)
  t212 = (v4905 + v5653)
  t213 = (v5645 + v5665)
  t214 = (v5653 - v5665)
  t215 = (v5685 * v5625)
  t216 = (v5687 * v5639)
  t217 = (v5689 + v5677)
  t218 = (v5693 + v5677)
  t219 = (v5697 * v5555)
  t220 = (v5669 + v5713)
  t221 = (v5705 - v5713)
  t222 = (v5737 + v5719)
  t223 = (v5760 | v3977)
  t224 = (v5631 * v5769)
  t225 = (v5788 * v5769)
  t226 = (v5771 * v5799)
  t227 = (v5795 + v5801)
  t228 = (v5854 * v5856)
  t229 = (v5762 | v3924)
  t230 = concat(extract<63:8>(v5882), ((v5887 == 0) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v5882), (((v5887 == 0) ? 0x1 : 0x0) & 0x94))
  t232 = concat(0x0, (0x1 | (((v5887 == 0) ? 0x1 : 0x0) & 0x94)))
  t233 = zext<?>(v5915)
  t234 = (v5916 * v5856)
  t235 = (v5924 * v5918)
  t236 = (v5926 + v5858)
  t237 = (v5922 * v5856)
  t238 = (v5856 & 0xffffffffffff0000)
  t239 = (v5966 | v5959)
  t240 = (v5975 * v5968)
  t241 = (v5977 + v5938)
  t242 = (v5918 * v5852)
  t243 = (v5989 + v5981)
  t244 = (v6127 | v5717)
  t245 = (v6144 * v6136)
  t246 = (v6524 * v6532)
  t247 = (v6534 + v6510)
  t248 = -(v6538)
  t249 = (v6557 + v6565)
  t250 = (v6583 * v6590)
  t251 = (v6590 * v6626)
  t252 = (v6632 - v6611)
  t253 = (v6634 + v6628)
  t254 = (v6661 - v3379)
  t255 = (v6689 * v6532)
  t256 = (v6683 - v6697)
  t257 = (v6713 + v6705)
  t258 = (v6642 * v6727)
  t259 = (v6705 - v6723)
  t260 = (v6752 + v6733)
  t261 = (v6754 * v6727)
  t262 = (v6727 | v6766)
  t263 = (v6790 - v6701)
  t264 = (v6798 * v6768)
  t265 = (v6820 + v6701)
  t266 = (v6828 - v6701)
  t267 = (v6836 + v6810)
  t268 = (v6844 - v6810)
  t269 = (v6912 - v6919)
  t270 = (v6929 + v6921)
  t271 = (v6962 * v6964)
  t272 = (v6966 + v6592)
  t273 = (v6989 + v5816)
  t274 = (v6997 - v7005)
  t275 = (v7007 - v6729)
  t276 = (v7023 + v7015)
  t277 = (v7005 + v6978)
  t278 = (v7041 - v6729)
  t279 = (v7033 + v6729)
  t280 = (v7043 - v7059)
  t281 = (v7051 + v7059)
  t282 = (v7102 - v6671)
  t283 = (v7112 + v7104)
  t284 = (v6671 + v3682)
  t285 = (v7130 + v7122)
  t286 = (v7163 - v6762)
  t287 = (v7173 + v7165)
  t288 = (v7165 - v7183)
  t289 = (v7199 + v6697)
  t290 = (v7207 + v6723)
  t291 = (v7215 + v6762)
  t292 = (v7223 + v7183)
  t293 = (v7247 + v7239)
  t294 = (v7249 + v5343)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2948)
  t380 = extract<55:48>(v2948)
  t381 = extract<47:40>(v2948)
  t382 = extract<39:32>(v2948)
  t383 = extract<31:24>(v2948)
  t384 = extract<23:16>(v2948)
  t385 = extract<15:8>(v2948)
  t386 = extract<63:56>(v2792)
  t387 = extract<55:48>(v2792)
  t388 = extract<47:40>(v2792)
  t389 = extract<39:32>(v2792)
  t390 = extract<31:24>(v2792)
  t391 = extract<23:16>(v2792)
  t392 = extract<15:8>(v2792)
  t393 = (v3350 - v3357)
  t394 = (extract<31:0>(v3369) & extract<31:0>(v3297))
  t395 = extract<63:56>(v3379)
  t396 = extract<55:48>(v3379)
  t397 = extract<47:40>(v3379)
  t398 = extract<39:32>(v3379)
  t399 = extract<31:24>(v3379)
  t400 = extract<23:16>(v3379)
  t401 = extract<15:8>(v3379)
  t402 = extract<63:56>(v3402)
  t403 = extract<55:48>(v3402)
  t404 = extract<47:40>(v3402)
  t405 = extract<39:32>(v3402)
  t406 = extract<31:24>(v3402)
  t407 = extract<23:16>(v3402)
  t408 = extract<15:8>(v3402)
  t409 = extract<63:56>(v3562)
  t410 = extract<55:48>(v3562)
  t411 = extract<47:40>(v3562)
  t412 = extract<39:32>(v3562)
  t413 = extract<31:24>(v3562)
  t414 = extract<23:16>(v3562)
  t415 = extract<15:8>(v3562)
  t416 = extract<63:56>(v3498)
  t417 = extract<55:48>(v3498)
  t418 = extract<47:40>(v3498)
  t419 = extract<39:32>(v3498)
  t420 = extract<31:24>(v3498)
  t421 = extract<23:16>(v3498)
  t422 = extract<15:8>(v3498)
  t423 = extract<63:56>(v3611)
  t424 = extract<55:48>(v3611)
  t425 = extract<47:40>(v3611)
  t426 = extract<39:32>(v3611)
  t427 = extract<31:24>(v3611)
  t428 = extract<23:16>(v3611)
  t429 = extract<15:8>(v3611)
  t430 = extract<63:56>(v3682)
  t431 = extract<55:48>(v3682)
  t432 = extract<47:40>(v3682)
  t433 = extract<39:32>(v3682)
  t434 = extract<31:24>(v3682)
  t435 = extract<23:16>(v3682)
  t436 = extract<15:8>(v3682)
  t437 = extract<63:56>(v3737)
  t438 = extract<55:48>(v3737)
  t439 = extract<47:40>(v3737)
  t440 = extract<39:32>(v3737)
  t441 = extract<31:24>(v3737)
  t442 = extract<23:16>(v3737)
  t443 = extract<15:8>(v3737)
  t444 = extract<63:56>(v3760)
  t445 = extract<55:48>(v3760)
  t446 = extract<47:40>(v3760)
  t447 = extract<39:32>(v3760)
  t448 = extract<31:24>(v3760)
  t449 = extract<23:16>(v3760)
  t450 = extract<15:8>(v3760)
  t451 = extract<63:56>(v3924)
  t452 = extract<55:48>(v3924)
  t453 = extract<47:40>(v3924)
  t454 = extract<39:32>(v3924)
  t455 = extract<31:24>(v3924)
  t456 = extract<23:16>(v3924)
  t457 = extract<15:8>(v3924)
  t458 = extract<63:56>(v3858)
  t459 = extract<55:48>(v3858)
  t460 = extract<47:40>(v3858)
  t461 = extract<39:32>(v3858)
  t462 = extract<31:24>(v3858)
  t463 = extract<23:16>(v3858)
  t464 = extract<15:8>(v3858)
  t465 = extract<63:56>(v3977)
  t466 = extract<55:48>(v3977)
  t467 = extract<47:40>(v3977)
  t468 = extract<39:32>(v3977)
  t469 = extract<31:24>(v3977)
  t470 = extract<23:16>(v3977)
  t471 = extract<15:8>(v3977)
  t472 = extract<63:56>(v4057)
  t473 = extract<55:48>(v4057)
  t474 = extract<47:40>(v4057)
  t475 = extract<39:32>(v4057)
  t476 = extract<31:24>(v4057)
  t477 = extract<23:16>(v4057)
  t478 = extract<15:8>(v4057)
  t479 = (extract<31:0>(v4115) & 0x1)
  t480 = extract<63:56>(v4118)
  t481 = extract<55:48>(v4118)
  t482 = extract<47:40>(v4118)
  t483 = extract<39:32>(v4118)
  t484 = extract<31:24>(v4117)
  t485 = extract<23:16>(v4117)
  t486 = extract<15:8>(v4117)
  t487 = (((v4236 == 0) ? 0x1 : 0x0) & 0x94)
  t488 = zext<?>(v4276)
  t489 = extract<63:56>(v4605)
  t490 = extract<55:48>(v4605)
  t491 = extract<47:40>(v4605)
  t492 = extract<39:32>(v4605)
  t493 = extract<31:24>(v4605)
  t494 = extract<23:16>(v4605)
  t495 = extract<15:8>(v4605)
  t496 = extract<63:56>(v4656)
  t497 = extract<55:48>(v4656)
  t498 = extract<47:40>(v4656)
  t499 = extract<39:32>(v4656)
  t500 = extract<31:24>(v4656)
  t501 = extract<23:16>(v4656)
  t502 = extract<15:8>(v4656)
  t503 = extract<63:56>(v4669)
  t504 = extract<55:48>(v4669)
  t505 = extract<47:40>(v4669)
  t506 = extract<39:32>(v4669)
  t507 = extract<31:24>(v4669)
  t508 = extract<23:16>(v4669)
  t509 = extract<15:8>(v4669)
  t510 = (0x1 & ((v4652 == 1) ? 0x1 : 0x0))
  t511 = zext<?>(v4723)
  t512 = (extract<31:0>(v4727) & v4724)
  t513 = extract<63:56>(v4730)
  t514 = extract<55:48>(v4730)
  t515 = extract<47:40>(v4730)
  t516 = extract<39:32>(v4730)
  t517 = extract<31:24>(v4729)
  t518 = extract<23:16>(v4729)
  t519 = extract<15:8>(v4729)
  t520 = extract<63:56>(v5113)
  t521 = extract<55:48>(v5113)
  t522 = extract<47:40>(v5113)
  t523 = extract<39:32>(v5113)
  t524 = extract<31:24>(v5113)
  t525 = extract<23:16>(v5113)
  t526 = extract<15:8>(v5113)
  t527 = extract<63:56>(v5343)
  t528 = extract<55:48>(v5343)
  t529 = extract<47:40>(v5343)
  t530 = extract<39:32>(v5343)
  t531 = extract<31:24>(v5343)
  t532 = extract<23:16>(v5343)
  t533 = extract<15:8>(v5343)
  t534 = extract<63:56>(v5741)
  t535 = extract<55:48>(v5741)
  t536 = extract<47:40>(v5741)
  t537 = extract<39:32>(v5741)
  t538 = extract<31:24>(v5741)
  t539 = extract<23:16>(v5741)
  t540 = extract<15:8>(v5741)
  t541 = extract<63:56>(v5771)
  t542 = extract<55:48>(v5771)
  t543 = extract<47:40>(v5771)
  t544 = extract<39:32>(v5771)
  t545 = extract<31:24>(v5771)
  t546 = extract<23:16>(v5771)
  t547 = extract<15:8>(v5771)
  t548 = extract<63:56>(v5801)
  t549 = extract<55:48>(v5801)
  t550 = extract<47:40>(v5801)
  t551 = extract<39:32>(v5801)
  t552 = extract<31:24>(v5801)
  t553 = extract<23:16>(v5801)
  t554 = extract<15:8>(v5801)
  t555 = extract<63:56>(v5816)
  t556 = extract<55:48>(v5816)
  t557 = extract<47:40>(v5816)
  t558 = extract<39:32>(v5816)
  t559 = extract<31:24>(v5816)
  t560 = extract<23:16>(v5816)
  t561 = extract<15:8>(v5816)
  t562 = (0x1 | (((v5887 == 0) ? 0x1 : 0x0) & 0x94))
  t563 = zext<?>(v5914)
  t564 = extract<63:56>(v6393)
  t565 = extract<55:48>(v6393)
  t566 = extract<47:40>(v6393)
  t567 = extract<39:32>(v6393)
  t568 = extract<31:24>(v6393)
  t569 = extract<23:16>(v6393)
  t570 = extract<15:8>(v6393)
  t571 = extract<63:56>(v5613)
  t572 = extract<55:48>(v5613)
  t573 = extract<47:40>(v5613)
  t574 = extract<39:32>(v5613)
  t575 = extract<31:24>(v5613)
  t576 = extract<23:16>(v5613)
  t577 = extract<15:8>(v5613)
  t578 = extract<63:56>(v6417)
  t579 = extract<55:48>(v6417)
  t580 = extract<47:40>(v6417)
  t581 = extract<39:32>(v6417)
  t582 = extract<31:24>(v6417)
  t583 = extract<23:16>(v6417)
  t584 = extract<15:8>(v6417)
  t585 = extract<63:56>(v6005)
  t586 = extract<55:48>(v6005)
  t587 = extract<47:40>(v6005)
  t588 = extract<39:32>(v6005)
  t589 = extract<31:24>(v6005)
  t590 = extract<23:16>(v6005)
  t591 = extract<15:8>(v6005)
  t592 = extract<63:56>(v6155)
  t593 = extract<55:48>(v6155)
  t594 = extract<47:40>(v6155)
  t595 = extract<39:32>(v6155)
  t596 = extract<31:24>(v6155)
  t597 = extract<23:16>(v6155)
  t598 = extract<15:8>(v6155)
  t599 = extract<63:56>(v6592)
  t600 = extract<55:48>(v6592)
  t601 = extract<47:40>(v6592)
  t602 = extract<39:32>(v6592)
  t603 = extract<31:24>(v6592)
  t604 = extract<23:16>(v6592)
  t605 = extract<15:8>(v6592)
  t606 = extract<63:56>(v6611)
  t607 = extract<55:48>(v6611)
  t608 = extract<47:40>(v6611)
  t609 = extract<39:32>(v6611)
  t610 = extract<31:24>(v6611)
  t611 = extract<23:16>(v6611)
  t612 = extract<15:8>(v6611)
  t613 = extract<63:56>(v6642)
  t614 = extract<55:48>(v6642)
  t615 = extract<47:40>(v6642)
  t616 = extract<39:32>(v6642)
  t617 = extract<31:24>(v6642)
  t618 = extract<23:16>(v6642)
  t619 = extract<15:8>(v6642)
  t620 = extract<63:56>(v6733)
  t621 = extract<55:48>(v6733)
  t622 = extract<47:40>(v6733)
  t623 = extract<39:32>(v6733)
  t624 = extract<31:24>(v6733)
  t625 = extract<23:16>(v6733)
  t626 = extract<15:8>(v6733)
  t627 = extract<63:56>(v6874)
  t628 = extract<55:48>(v6874)
  t629 = extract<47:40>(v6874)
  t630 = extract<39:32>(v6874)
  t631 = extract<31:24>(v6874)
  t632 = extract<23:16>(v6874)
  t633 = extract<15:8>(v6874)
  t634 = extract<63:56>(v6895)
  t635 = extract<55:48>(v6895)
  t636 = extract<47:40>(v6895)
  t637 = extract<39:32>(v6895)
  t638 = extract<31:24>(v6895)
  t639 = extract<23:16>(v6895)
  t640 = extract<15:8>(v6895)
  t641 = extract<63:56>(v6943)
  t642 = extract<55:48>(v6943)
  t643 = extract<47:40>(v6943)
  t644 = extract<39:32>(v6943)
  t645 = extract<31:24>(v6943)
  t646 = extract<23:16>(v6943)
  t647 = extract<15:8>(v6943)
  t648 = extract<63:56>(v7083)
  t649 = extract<55:48>(v7083)
  t650 = extract<47:40>(v7083)
  t651 = extract<39:32>(v7083)
  t652 = extract<31:24>(v7083)
  t653 = extract<23:16>(v7083)
  t654 = extract<15:8>(v7083)
  t655 = extract<63:56>(v7144)
  t656 = extract<55:48>(v7144)
  t657 = extract<47:40>(v7144)
  t658 = extract<39:32>(v7144)
  t659 = extract<31:24>(v7144)
  t660 = extract<23:16>(v7144)
  t661 = extract<15:8>(v7144)
  t662 = extract<7:0>(v7325)
  t663 = (0x2 * extract<7:0>(v7325))
  t664 = (0x3 * extract<7:0>(v7325))
  t665 = (0x4 * extract<7:0>(v7325))
  t666 = (0x5 * extract<7:0>(v7325))
  t667 = (0x6 * extract<7:0>(v7325))
  t668 = (0x7 * extract<7:0>(v7325))
  t669 = (0x8 * extract<7:0>(v7325))
  t670 = (0x9 * extract<7:0>(v7325))
  t671 = (0xa * extract<7:0>(v7325))
  t672 = (0xb * extract<7:0>(v7325))
  t673 = (0xc * extract<7:0>(v7325))
  t674 = (0xd * extract<7:0>(v7325))
  t675 = (0xe * extract<7:0>(v7325))
  t676 = (0xf * extract<7:0>(v7325))
  t677 = (0x10 * extract<7:0>(v7325))
  t678 = (0x11 * extract<7:0>(v7325))
  t679 = (0x12 * extract<7:0>(v7325))
  t680 = (0x13 * extract<7:0>(v7325))
  t681 = (0x14 * extract<7:0>(v7325))
  t682 = (0x15 * extract<7:0>(v7325))
  t683 = (0x16 * extract<7:0>(v7325))
  t684 = (0x17 * extract<7:0>(v7325))
  t685 = (0x18 * extract<7:0>(v7325))
  t686 = (0x19 * extract<7:0>(v7325))
  t687 = (0x1a * extract<7:0>(v7325))
  t688 = (0x1b * extract<7:0>(v7325))
  t689 = (0x1c * extract<7:0>(v7325))
  t690 = (0x1d * extract<7:0>(v7325))
  t691 = (0x1e * extract<7:0>(v7325))
  t692 = (0x1f * extract<7:0>(v7325))
  t693 = (0x20 * extract<7:0>(v7325))
  t694 = (0x21 * extract<7:0>(v7325))
  t695 = (0x22 * extract<7:0>(v7325))
  t696 = (0x23 * extract<7:0>(v7325))
  t697 = (0x24 * extract<7:0>(v7325))
  t698 = (0x25 * extract<7:0>(v7325))
  t699 = (0x26 * extract<7:0>(v7325))
  t700 = (0x27 * extract<7:0>(v7325))
  t701 = (0x28 * extract<7:0>(v7325))
  t702 = (0x29 * extract<7:0>(v7325))
  t703 = (0x2a * extract<7:0>(v7325))
  t704 = (0x2b * extract<7:0>(v7325))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419c2ca8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f6668b: mov rbp, rsp
    rbp = v2770;

    // 0x141f66695: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141f6669d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141f666b2: add rax, qword ptr [r12 + 0x100]
    rax = t1;

    // 0x141f666c1: sub rcx, rax
    rcx = t2;

    // 0x141f666ce: add rdx, rcx
    rdx = t3;

    // 0x141f6672f: imul rcx, rdx
    rcx = v2825;

    // 0x141f66733: add rcx, rax
    rcx = t4;

    // 0x141f66758: mov rsi, r9
    rsi = v2792;

    // 0x141f6675b: xor rsi, rdx
    rsi = t5;

    // 0x141f6675e: imul rsi, rdx
    rsi = t6;

    // 0x141f66762: mov rcx, rsi
    rcx = v2997;

    // 0x141f66765: shr rcx, 0x3c
    rcx = t7;

    // 0x141f66769: mov rax, rsi
    rax = v2997;

    // 0x141f6676c: shr rax, 0x20
    rax = t8;

    // 0x141f66770: shr rax, cl
    rax = t9;

    // 0x141f66773: xor rax, rsi
    rax = t10;

    // 0x141f66776: imul rax, rdx
    rax = t11;

    // 0x141f66784: mov rsi, r9
    rsi = v2792;

    // 0x141f66787: xor rsi, rdx
    rsi = t12;

    // 0x141f6678a: imul rsi, rdx
    rsi = t13;

    // 0x141f6678e: mov rcx, rsi
    rcx = v3048;

    // 0x141f66791: shr rcx, 0x3c
    rcx = t14;

    // 0x141f66795: mov rdi, rsi
    rdi = v3048;

    // 0x141f66798: shr rdi, 0x20
    rdi = t15;

    // 0x141f6679c: shr rdi, cl
    rdi = t16;

    // 0x141f6679f: xor rdi, rsi
    rdi = t17;

    // 0x141f667a2: imul rdi, rdx
    rdi = t18;

    // 0x141f667a6: xor rdi, rax
    rdi = t19;

    // 0x141f667b3: add rdx, rdi
    rdx = t20;

    // 0x141f667c0: mov r8, r9
    r8 = v2792;

    // 0x141f667c3: xor r8, rdi
    r8 = t21;

    // 0x141f667c6: imul r8, rdi
    r8 = t22;

    // 0x141f667ca: mov rcx, r8
    rcx = v3116;

    // 0x141f667cd: shr rcx, 0x3c
    rcx = t23;

    // 0x141f667d1: mov rsi, r8
    rsi = v3116;

    // 0x141f667d4: shr rsi, 0x20
    rsi = t24;

    // 0x141f667d8: shr rsi, cl
    rsi = t25;

    // 0x141f667db: xor rsi, r8
    rsi = t26;

    // 0x141f667de: imul rsi, rdi
    rsi = t27;

    // 0x141f667e2: xor rsi, rax
    rsi = t28;

    // 0x141f667ef: mov r8, r9
    r8 = v2792;

    // 0x141f667f2: mov r10, r9
    r10 = v2792;

    // 0x141f667fc: xor r8, rdi
    r8 = t29;

    // 0x141f667ff: imul r8, rdi
    r8 = t30;

    // 0x141f66803: mov rcx, r8
    rcx = v3187;

    // 0x141f66806: shr rcx, 0x3c
    rcx = t31;

    // 0x141f6680a: mov r9, r8
    r9 = v3187;

    // 0x141f6680d: shr r9, 0x20
    r9 = t32;

    // 0x141f66811: shr r9, cl
    r9 = t33;

    // 0x141f6681e: xor rcx, rsi
    rcx = t34;

    // 0x141f66821: xor r9, r8
    r9 = t35;

    // 0x141f66824: imul r9, rdi
    r9 = t36;

    // 0x141f66828: xor r9, rax
    r9 = t37;

    // 0x141f66835: xor rdi, r9
    rdi = t38;

    // 0x141f66838: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141f66850: or rdi, rcx
    rdi = t39;

    // 0x141f66853: sete sil
    rsi = t40;

    // 0x141f66861: mov r8, r10
    r8 = v3167;

    // 0x141f66864: xor r8, rdi
    r8 = t41;

    // 0x141f66867: imul r8, rdi
    r8 = t42;

    // 0x141f6686b: mov rcx, r8
    rcx = v3310;

    // 0x141f6686e: shr rcx, 0x3c
    rcx = t43;

    // 0x141f66872: mov r9, r8
    r9 = v3310;

    // 0x141f66875: shr r9, 0x20
    r9 = t44;

    // 0x141f66879: shr r9, cl
    r9 = t45;

    // 0x141f6687c: xor r9, r8
    r9 = t46;

    // 0x141f6687f: imul r9, rdi
    r9 = t47;

    // 0x141f66883: xor r9, rax
    r9 = t48;

    // 0x141f66898: sete al
    rax = t49;

    // 0x141f6689b: and eax, esi
    rax = t50;

    // 0x141f6689d: imul rax, rdx
    rax = t51;

    // 0x141f668a1: mov r9, rax
    r9 = v3379;

    // 0x141f668ab: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141f668bd: mov rsi, rax
    rsi = v3396;

    // 0x141f668c0: mov r8, rax
    r8 = v3396;

    // 0x141f668c3: xor rsi, rdx
    rsi = t52;

    // 0x141f668c6: imul rsi, rdx
    rsi = t53;

    // 0x141f668ca: mov rcx, rsi
    rcx = v3411;

    // 0x141f668cd: shr rcx, 0x3c
    rcx = t54;

    // 0x141f668d1: mov rax, rsi
    rax = v3411;

    // 0x141f668d4: shr rax, 0x20
    rax = t55;

    // 0x141f668d8: shr rax, cl
    rax = t56;

    // 0x141f668db: xor rax, rsi
    rax = t57;

    // 0x141f668e8: mov rdi, r8
    rdi = v3402;

    // 0x141f668eb: xor rdi, rsi
    rdi = t58;

    // 0x141f668ee: imul rdi, rsi
    rdi = t59;

    // 0x141f668f2: mov rcx, rdi
    rcx = v3458;

    // 0x141f668f5: shr rcx, 0x3c
    rcx = t60;

    // 0x141f668f9: mov r10, rdi
    r10 = v3458;

    // 0x141f668fc: shr r10, 0x20
    r10 = t61;

    // 0x141f66900: shr r10, cl
    r10 = t62;

    // 0x141f66903: imul rax, rdx
    rax = t63;

    // 0x141f66907: xor r10, rdi
    r10 = t64;

    // 0x141f6690a: imul r10, rsi
    r10 = t65;

    // 0x141f6690e: xor rax, r10
    rax = t66;

    // 0x141f66922: mov rsi, r8
    rsi = v3402;

    // 0x141f66925: xor rsi, rdx
    rsi = t67;

    // 0x141f66928: imul rsi, rdx
    rsi = t68;

    // 0x141f6692c: mov rcx, rsi
    rcx = v3531;

    // 0x141f6692f: shr rcx, 0x3c
    rcx = t69;

    // 0x141f66933: mov r11, rsi
    r11 = v3531;

    // 0x141f66936: shr r11, 0x20
    r11 = t70;

    // 0x141f6693a: shr r11, cl
    r11 = t71;

    // 0x141f66947: xor rcx, rax
    rcx = t72;

    // 0x141f6694e: xor r11, rsi
    r11 = t73;

    // 0x141f66951: imul r11, rdx
    r11 = t74;

    // 0x141f66959: xor r11, r10
    r11 = t75;

    // 0x141f66966: xor rax, r11
    rax = t76;

    // 0x141f66977: mov rdx, r8
    rdx = v3402;

    // 0x141f6697a: xor rdx, rax
    rdx = t77;

    // 0x141f6697d: imul rdx, rax
    rdx = t78;

    // 0x141f66981: mov rcx, rdx
    rcx = v3640;

    // 0x141f66984: shr rcx, 0x3c
    rcx = t79;

    // 0x141f66988: mov r11, rdx
    r11 = v3640;

    // 0x141f6698b: shr r11, 0x20
    r11 = t80;

    // 0x141f6698f: shr r11, cl
    r11 = t81;

    // 0x141f66992: xor r11, rdx
    r11 = t82;

    // 0x141f66995: imul r11, rax
    r11 = t83;

    // 0x141f66999: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f6699d: add rax, r9
    rax = t84;

    // 0x141f669a7: xor r11, r10
    r11 = t85;

    // 0x141f669b6: xor rsi, r11
    rsi = t86;

    // 0x141f669b9: sete al
    rax = t87;

    // 0x141f669c0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f669d3: imul rcx, rax
    rcx = t88;

    // 0x141f669e1: mov rbx, rcx
    rbx = v3752;

    // 0x141f669e4: mov rdi, rcx
    rdi = v3752;

    // 0x141f669e7: xor rbx, rdx
    rbx = t89;

    // 0x141f669ea: imul rbx, rdx
    rbx = t90;

    // 0x141f669ee: mov rcx, rbx
    rcx = v3769;

    // 0x141f669f1: shr rcx, 0x3c
    rcx = t91;

    // 0x141f669f5: mov rax, rbx
    rax = v3769;

    // 0x141f669f8: shr rax, 0x20
    rax = t92;

    // 0x141f669fc: shr rax, cl
    rax = t93;

    // 0x141f669ff: xor rax, rbx
    rax = t94;

    // 0x141f66a0c: mov r11, r12
    r11 = v2673;

    // 0x141f66a0f: mov r12, rdi
    r12 = v3760;

    // 0x141f66a12: xor r12, r14
    r12 = t95;

    // 0x141f66a15: imul r12, r14
    r12 = t96;

    // 0x141f66a19: mov rcx, r12
    rcx = v3818;

    // 0x141f66a1c: shr rcx, 0x3c
    rcx = t97;

    // 0x141f66a20: mov r8, r12
    r8 = v3818;

    // 0x141f66a23: shr r8, 0x20
    r8 = t98;

    // 0x141f66a27: shr r8, cl
    r8 = t99;

    // 0x141f66a2a: imul rax, rdx
    rax = t100;

    // 0x141f66a2e: xor r8, r12
    r8 = t101;

    // 0x141f66a31: imul r8, r14
    r8 = t102;

    // 0x141f66a35: xor rax, r8
    rax = t103;

    // 0x141f66a42: mov r14, rdi
    r14 = v3760;

    // 0x141f66a45: mov r9, rdi
    r9 = v3760;

    // 0x141f66a4c: xor r14, rdx
    r14 = t104;

    // 0x141f66a4f: imul r14, rdx
    r14 = t105;

    // 0x141f66a53: mov rcx, r14
    rcx = v3893;

    // 0x141f66a56: shr rcx, 0x3c
    rcx = t106;

    // 0x141f66a5a: mov r12, r14
    r12 = v3893;

    // 0x141f66a5d: shr r12, 0x20
    r12 = t107;

    // 0x141f66a61: shr r12, cl
    r12 = t108;

    // 0x141f66a6e: xor rcx, rax
    rcx = t109;

    // 0x141f66a71: mov rdi, rcx
    rdi = v3924;

    // 0x141f66a7b: xor r12, r14
    r12 = t110;

    // 0x141f66a7e: imul r12, rdx
    r12 = t111;

    // 0x141f66a82: xor r12, r8
    r12 = t112;

    // 0x141f66a85: mov r10, r8
    r10 = v3858;

    // 0x141f66a99: xor rax, r12
    rax = t113;

    // 0x141f66a9c: mov r8, rax
    r8 = v3977;

    // 0x141f66ab0: mov rdx, r9
    rdx = v3873;

    // 0x141f66ab3: xor rdx, rax
    rdx = t114;

    // 0x141f66ab6: imul rdx, rax
    rdx = t115;

    // 0x141f66aba: mov rcx, rdx
    rcx = v4008;

    // 0x141f66abd: shr rcx, 0x3c
    rcx = t116;

    // 0x141f66ac1: mov r14, rdx
    r14 = v4008;

    // 0x141f66ac4: shr r14, 0x20
    r14 = t117;

    // 0x141f66ac8: shr r14, cl
    r14 = t118;

    // 0x141f66acb: xor r14, rdx
    r14 = t119;

    // 0x141f66ace: imul r14, rax
    r14 = t120;

    // 0x141f66ad2: xor r14, r10
    r14 = t121;

    // 0x141f66adf: xor rdx, r14
    rdx = t122;

    // 0x141f66af0: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x141f66af7: mov rcx, r8
    rcx = v3984;

    // 0x141f66afa: or rcx, rdi
    rcx = t123;

    // 0x141f66afd: or rcx, rdx
    rcx = t124;

    // 0x141f66b05: sete cl
    rcx = t125;

    // 0x141f66b08: and ecx, r13d
    rcx = t126;

    // 0x141f66b0b: mov r8, rcx
    r8 = v4118;

    // 0x141f66b1b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3265;

    // 0x141f66b36: mov rdi, rdx
    rdi = v4169;

    // 0x141f66b39: or rdi, rcx
    rdi = v4156;

    // 0x141f66b4c: mov bl, byte ptr [rbp - 0x50]
    rbx = t127;

    // 0x141f66b51: or rsi, qword ptr [rbp - 0x20]
    rsi = t128;

    // 0x141f66b55: or rsi, qword ptr [rbp - 0x18]
    rsi = t129;

    // 0x141f66b59: setne dl
    rdx = t130;

    // 0x141f66b5c: or dl, bl
    rdx = t130;

    // 0x141f66b5e: and dl, cl
    rdx = t131;

    // 0x141f66b6a: mov rax, rdi
    rax = v4184;

    // 0x141f66b70: movzx ecx, dl
    rcx = t132;

    // 0x141f66b73: or rax, rcx
    rax = t133;

    // 0x141f66b76: or rax, r8
    rax = t134;

    // 0x141f66b83: imul rcx, rax
    rcx = t135;

    // 0x141f66b91: add r8, rcx
    r8 = t136;

    // 0x141f66ba1: mov r10, r11
    r10 = v3807;

    // 0x141f66ba4: mov rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x141f66bb2: mov rax, rbx
    rax = v4323;

    // 0x141f66bb8: mov rdx, rax
    rdx = v4327;

    // 0x141f66bcb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2850;

    // 0x141f66bcf: or rdx, r15
    rdx = v2984;

    // 0x141f66bd6: imul rsi, rdx
    rsi = v4347;

    // 0x141f66c01: imul rsi, rdx
    rsi = v4425;

    // 0x141f66c0b: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x141f66c12: mov r9, rax
    r9 = v4453;

    // 0x141f66c15: mov rdx, rax
    rdx = v4453;

    // 0x141f66c2c: mov r11, r12
    r11 = v4088;

    // 0x141f66c59: mov rdx, rdi
    rdx = v4518;

    // 0x141f66c6c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3265;

    // 0x141f66c77: add r12, rax
    r12 = v4552;

    // 0x141f66c7a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2880;

    // 0x141f66c7e: imul r13, rbx
    r13 = v4499;

    // 0x141f66c92: mov rdx, r10
    rdx = v4319;

    // 0x141f66c9c: imul r8, qword ptr [r10 + 0x150]
    r8 = t137;

    // 0x141f66cb5: imul rax, r15
    rax = v4584;

    // 0x141f66cc2: mov r8, qword ptr [rbp - 0x20]
    r8 = v3611;

    // 0x141f66cc6: or r8, qword ptr [rbp - 0x18]
    r8 = t138;

    // 0x141f66cca: mov r12, qword ptr [rdx + 8]
    r12 = v2048;

    // 0x141f66cce: mov r8, qword ptr [rdx + 0xe8]
    r8 = v2051;

    // 0x141f66cdc: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x141f66cf4: mov r8, qword ptr [rbp - 0x48]
    r8 = v2948;

    // 0x141f66d13: sete cl
    rcx = t139;

    // 0x141f66d16: and sil, cl
    rsi = t140;

    // 0x141f66d19: movzx ecx, sil
    rcx = t141;

    // 0x141f66d1d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3724;

    // 0x141f66d21: and edx, ecx
    rdx = t142;

    // 0x141f66d5a: imul rdx, rbx
    rdx = v4784;

    // 0x141f66d83: add rax, r8
    rax = v4827;

    // 0x141f66dbc: imul rsi, qword ptr [rbp - 0x28]
    rsi = t143;

    // 0x141f66dc1: add rsi, rcx
    rsi = v4901;

    // 0x141f66dd4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2984;

    // 0x141f66dd8: imul rdx, rcx
    rdx = v4872;

    // 0x141f66de0: imul rax, rcx
    rax = v4923;

    // 0x141f66e02: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3402;

    // 0x141f66e09: xor rdx, rax
    rdx = t144;

    // 0x141f66e0c: imul rdx, rax
    rdx = t145;

    // 0x141f66e10: mov rcx, rdx
    rcx = v4992;

    // 0x141f66e13: shr rcx, 0x3c
    rcx = t146;

    // 0x141f66e17: mov rdi, rdx
    rdi = v4992;

    // 0x141f66e1a: shr rdi, 0x20
    rdi = t147;

    // 0x141f66e1e: shr rdi, cl
    rdi = t148;

    // 0x141f66e21: xor rdi, rdx
    rdi = t149;

    // 0x141f66e24: imul rdi, rax
    rdi = t150;

    // 0x141f66e28: xor rdi, qword ptr [rbp - 0x40]
    rdi = t151;

    // 0x141f66e36: add rax, rdi
    rax = t152;

    // 0x141f66e43: mov r8, qword ptr [rbp - 0x78]
    r8 = v3760;

    // 0x141f66e47: xor r8, rdx
    r8 = t153;

    // 0x141f66e4a: imul r8, rdx
    r8 = t154;

    // 0x141f66e4e: mov rcx, r8
    rcx = v5060;

    // 0x141f66e51: shr rcx, 0x3c
    rcx = t155;

    // 0x141f66e55: mov rdi, r8
    rdi = v5060;

    // 0x141f66e58: shr rdi, 0x20
    rdi = t156;

    // 0x141f66e5c: shr rdi, cl
    rdi = t157;

    // 0x141f66e5f: xor rdi, r8
    rdi = t158;

    // 0x141f66e62: imul rdi, rdx
    rdi = t159;

    // 0x141f66e66: xor rdi, qword ptr [rbp - 0xf0]
    rdi = t160;

    // 0x141f66e71: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3379;

    // 0x141f66e78: mov r8, rdx
    r8 = v5109;

    // 0x141f66e7b: neg r8
    r8 = t161;

    // 0x141f66e8c: sub rcx, rdx
    rcx = t162;

    // 0x141f66e8f: add rcx, 0xb49b5
    rcx = t163;

    // 0x141f66e96: imul rcx, r9
    rcx = v5142;

    // 0x141f66e9a: mov r15, r9
    r15 = v5107;

    // 0x141f66ea1: mov rdx, r8
    rdx = v5113;

    // 0x141f66ea4: sub rdx, rcx
    rdx = t164;

    // 0x141f66ea7: add rax, rdx
    rax = t165;

    // 0x141f66eaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v4730;

    // 0x141f66eae: imul rax, r10
    rax = t166;

    // 0x141f66eb2: sub rdx, rax
    rdx = t167;

    // 0x141f66ebf: add r8, rdx
    r8 = t168;

    // 0x141f66ec2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4254;

    // 0x141f66ec9: imul r8, r13
    r8 = v5201;

    // 0x141f66ecd: add rdi, rdx
    rdi = t169;

    // 0x141f66ed0: sub rdi, r8
    rdi = t170;

    // 0x141f66edd: add r9, rdi
    r9 = t171;

    // 0x141f66ee0: add rcx, qword ptr [rbp - 0xe0]
    rcx = t172;

    // 0x141f66ee7: add rcx, rax
    rcx = t173;

    // 0x141f66eea: sub rdx, r8
    rdx = t174;

    // 0x141f66eed: add rcx, r8
    rcx = t175;

    // 0x141f66ef0: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4118;

    // 0x141f66ef7: imul r9, r14
    r9 = t176;

    // 0x141f66efb: sub rdx, r9
    rdx = t177;

    // 0x141f66efe: add rcx, r9
    rcx = t178;

    // 0x141f66f0b: add rax, rdx
    rax = t179;

    // 0x141f66f0e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4156;

    // 0x141f66f15: imul rax, r11
    rax = v5297;

    // 0x141f66f19: sub rdx, rax
    rdx = t180;

    // 0x141f66f1c: add rcx, rax
    rcx = t181;

    // 0x141f66f29: add rax, rcx
    rax = t182;

    // 0x141f66f2c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4169;

    // 0x141f66f37: add rax, rdx
    rax = v5329;

    // 0x141f66f3e: mov rax, r10
    rax = v5185;

    // 0x141f66f41: or rax, r15
    rax = t183;

    // 0x141f66f52: imul rdi, r12
    rdi = t184;

    // 0x141f66f56: mov rdx, rax
    rdx = v5364;

    // 0x141f66f59: imul rdx, r12
    rdx = t185;

    // 0x141f66f67: mov r8, rdx
    r8 = v5381;

    // 0x141f66f6a: imul r8, r9
    r8 = t186;

    // 0x141f66f6e: add r8, rdi
    r8 = t187;

    // 0x141f66f71: imul rdx, rcx
    rdx = t188;

    // 0x141f66f79: imul rdi, r12
    rdi = t189;

    // 0x141f66f7d: mov r10, qword ptr [rbp - 0x30]
    r10 = v2794;

    // 0x141f66f8a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4701;

    // 0x141f66f91: add r15, rdi
    r15 = v5407;

    // 0x141f66f94: mov rcx, r12
    rcx = v4654;

    // 0x141f66f97: and rcx, 0xffffffffffffff00
    rcx = t190;

    // 0x141f66f9e: add rcx, rdi
    rcx = t191;

    // 0x141f66fb0: add rcx, rdi
    rcx = t192;

    // 0x141f66fbd: imul rdi, r12
    rdi = t193;

    // 0x141f66fc1: imul r12, r9
    r12 = t194;

    // 0x141f66fc5: add r15, rdx
    r15 = t195;

    // 0x141f66fc8: mov r9, r13
    r9 = v5209;

    // 0x141f66fcb: imul r15, r13
    r15 = v5501;

    // 0x141f66fcf: sub rdx, r15
    rdx = t196;

    // 0x141f66fd2: add rdi, rdx
    rdi = t197;

    // 0x141f66fd5: add rcx, rdx
    rcx = t198;

    // 0x141f66fd8: add r12, rdx
    r12 = t199;

    // 0x141f66fdb: add r15, r8
    r15 = t200;

    // 0x141f66fde: mov r8, r14
    r8 = v5273;

    // 0x141f66fe1: imul rdi, r14
    rdi = t201;

    // 0x141f66fe5: sub rcx, rdi
    rcx = t202;

    // 0x141f66fe8: sub r12, rdi
    r12 = t203;

    // 0x141f66feb: add r15, rdi
    r15 = t204;

    // 0x141f66fee: imul rcx, r11
    rcx = v5561;

    // 0x141f66ff2: mov r13, r11
    r13 = v5305;

    // 0x141f66ff5: sub r12, rcx
    r12 = t205;

    // 0x141f66ff8: add r15, rcx
    r15 = t206;

    // 0x141f66fff: mov r14, rbx
    r14 = v5337;

    // 0x141f67002: add r15, r12
    r15 = v5599;

    // 0x141f67013: mov r10, qword ptr [rbp - 0x28]
    r10 = v3737;

    // 0x141f67017: imul rdi, r10
    rdi = t207;

    // 0x141f6701b: mov r11, rax
    r11 = v5364;

    // 0x141f6701e: imul rax, r10
    rax = t208;

    // 0x141f67022: mov rcx, rax
    rcx = v5633;

    // 0x141f6702f: imul rcx, rbx
    rcx = t209;

    // 0x141f67033: add rcx, rdi
    rcx = t210;

    // 0x141f67036: imul rax, rdx
    rax = t211;

    // 0x141f6703a: add rsi, rax
    rsi = t212;

    // 0x141f6703d: imul rsi, r9
    rsi = v5657;

    // 0x141f67041: add rcx, rsi
    rcx = t213;

    // 0x141f67044: sub rax, rsi
    rax = t214;

    // 0x141f67051: mov rsi, r10
    rsi = v5625;

    // 0x141f67054: imul rdx, r10
    rdx = t215;

    // 0x141f67058: imul rsi, rbx
    rsi = t216;

    // 0x141f6705c: add rdx, rax
    rdx = t217;

    // 0x141f6705f: add rsi, rax
    rsi = t218;

    // 0x141f67062: imul rdx, r8
    rdx = t219;

    // 0x141f67066: mov r12, r8
    r12 = v5555;

    // 0x141f67069: add rcx, rdx
    rcx = t220;

    // 0x141f6706c: sub rsi, rdx
    rsi = t221;

    // 0x141f6706f: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4184;

    // 0x141f67076: imul rsi, rbx
    rsi = v5727;

    // 0x141f6707a: add rsi, rcx
    rsi = t222;

    // 0x141f67081: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4057;

    // 0x141f67088: or rdi, qword ptr [rbp - 0x90]
    rdi = t223;

    // 0x141f6708f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4669;

    // 0x141f67096: imul r11, rax
    r11 = t224;

    // 0x141f670ae: imul rcx, rax
    rcx = t225;

    // 0x141f670bc: imul r11, rax
    r11 = t226;

    // 0x141f670c4: add rcx, r11
    rcx = t227;

    // 0x141f670e0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x141f670e7: imul rdx, rsi
    rdx = t228;

    // 0x141f670f6: mov r8, qword ptr [rbp - 0x58]
    r8 = v2850;

    // 0x141f670fd: or rdi, qword ptr [rbp - 0x108]
    rdi = t229;

    // 0x141f67104: setne dil
    rdi = t230;

    // 0x141f67108: or dil, r8b
    rdi = t230;

    // 0x141f6710b: and dil, cl
    rdi = t231;

    // 0x141f67111: or cl, dil
    rcx = t232;

    // 0x141f67114: movzx r11d, cl
    r11 = t233;

    // 0x141f67118: imul r11, rsi
    r11 = t234;

    // 0x141f6712a: imul rcx, r11
    rcx = t235;

    // 0x141f6712e: add rcx, rdx
    rcx = t236;

    // 0x141f67131: imul rdi, rsi
    rdi = t237;

    // 0x141f67135: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2794;

    // 0x141f67145: and rsi, 0xffffffffffff0000
    rsi = t238;

    // 0x141f6714f: or rdx, rsi
    rdx = t239;

    // 0x141f6715c: imul r9, rdx
    r9 = t240;

    // 0x141f67160: add r9, rdi
    r9 = t241;

    // 0x141f67163: imul r11, rax
    r11 = t242;

    // 0x141f67167: add r11, r9
    r11 = t243;

    // 0x141f6716e: add r11, rcx
    r11 = v5930;

    // 0x141f67171: mov rax, qword ptr [rbp - 0x38]
    rax = v4701;

    // 0x141f67175: mov rcx, rax
    rcx = v6013;

    // 0x141f67189: mov r14, rax
    r14 = v6013;

    // 0x141f67196: and r9, rsi
    r9 = v6039;

    // 0x141f671a3: mov rcx, r14
    rcx = v6037;

    // 0x141f671b4: or rax, rcx
    rax = v6075;

    // 0x141f671b7: or r10, r8
    r10 = v5873;

    // 0x141f671ba: or r10, rbx
    r10 = v5735;

    // 0x141f671bd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4656;

    // 0x141f671c4: sub rcx, rax
    rcx = v6134;

    // 0x141f671c7: or r10, r12
    r10 = t244;

    // 0x141f671ca: imul r10, rcx
    r10 = t245;

    // 0x141f671ce: add r10, rax
    r10 = v6151;

    // 0x141f671d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v4686;

    // 0x141f671ff: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3252;

    // 0x141f6724b: mov r12, qword ptr [rbp - 0x80]
    r12 = v4843;

    // 0x141f6724f: mov r14, qword ptr [rbp - 0x70]
    r14 = v4933;

    // 0x141f67253: mov r9, qword ptr [rbp - 0x68]
    r9 = v4962;

    // 0x141f67271: mov r14, qword ptr [rbp - 0x110]
    r14 = v4319;

    // 0x141f67278: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5343;

    // 0x141f67283: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5741;

    // 0x141f672b0: or rax, rcx
    rax = v6485;

    // 0x141f672c1: add rcx, r8
    rcx = v6496;

    // 0x141f672c4: mov r10, qword ptr [rbp - 0x10]
    r10 = v5107;

    // 0x141f672c8: imul rcx, r10
    rcx = v6500;

    // 0x141f672cc: mov r13, r8
    r13 = v6234;

    // 0x141f672d5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4730;

    // 0x141f672d9: imul r13, rsi
    r13 = t246;

    // 0x141f672dd: add r13, rcx
    r13 = t247;

    // 0x141f672fb: sub r8, r13
    r8 = t248;

    // 0x141f672fe: add rdx, r8
    rdx = t249;

    // 0x141f6730e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4669;

    // 0x141f67315: imul rax, rcx
    rax = t250;

    // 0x141f6731d: mov r8, qword ptr [rbp - 0x18]
    r8 = v5816;

    // 0x141f67321: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4254;

    // 0x141f67328: imul r8, rdi
    r8 = v6607;

    // 0x141f6733a: imul rcx, rax
    rcx = t251;

    // 0x141f6733e: mov r9, qword ptr [rbp - 0x20]
    r9 = v5801;

    // 0x141f67342: sub r9, r8
    r9 = t252;

    // 0x141f67345: add r9, rcx
    r9 = t253;

    // 0x141f67356: sub rbx, qword ptr [rbp - 0xc8]
    rbx = t254;

    // 0x141f6735d: imul rbx, r10
    rbx = v6663;

    // 0x141f6736b: imul rcx, r10
    rcx = v6675;

    // 0x141f67379: imul r10, rax
    r10 = v6681;

    // 0x141f6738a: imul r15, rsi
    r15 = t255;

    // 0x141f6738e: imul rdx, rdi
    rdx = v6573;

    // 0x141f67392: sub r10, r15
    r10 = t256;

    // 0x141f6739f: add r12, r10
    r12 = t257;

    // 0x141f673a2: imul r12, rdi
    r12 = v6715;

    // 0x141f673a6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4118;

    // 0x141f673ad: imul r9, rsi
    r9 = t258;

    // 0x141f673b1: sub r10, r12
    r10 = t259;

    // 0x141f673c2: add rdi, r10
    rdi = t260;

    // 0x141f673c5: imul rdi, rsi
    rdi = t261;

    // 0x141f673c9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4156;

    // 0x141f673d0: or rsi, r10
    rsi = t262;

    // 0x141f673e0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3252;

    // 0x141f673eb: sub r8, r13
    r8 = t248;

    // 0x141f673ee: sub r8, rdx
    r8 = t263;

    // 0x141f673f1: imul r8, rsi
    r8 = t264;

    // 0x141f673f5: mov r11, r8
    r11 = v6806;

    // 0x141f67406: mov r8, qword ptr [rbp - 0x58]
    r8 = v6217;

    // 0x141f6740a: add r8, r13
    r8 = v6538;

    // 0x141f6740d: sub rsi, r13
    rsi = t248;

    // 0x141f67410: add r8, rdx
    r8 = t265;

    // 0x141f67413: sub rsi, rdx
    rsi = t266;

    // 0x141f67416: add r8, r11
    r8 = t267;

    // 0x141f67419: sub rsi, r11
    rsi = t268;

    // 0x141f6741c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4169;

    // 0x141f67427: add rsi, r8
    rsi = v6852;

    // 0x141f6742a: mov r13, r14
    r13 = v6391;

    // 0x141f67434: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4605;

    // 0x141f6744c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x141f67453: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3402;

    // 0x141f6745a: sub rdx, r8
    rdx = t269;

    // 0x141f67467: add rsi, rdx
    rsi = t270;

    // 0x141f6746e: add rsi, r8
    rsi = v6919;

    // 0x141f67478: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5771;

    // 0x141f67489: imul rdx, rsi
    rdx = t271;

    // 0x141f6748d: add rdx, qword ptr [rbp - 0x28]
    rdx = t272;

    // 0x141f67491: mov r8, rdx
    r8 = v6970;

    // 0x141f674a8: add rdx, qword ptr [rbp - 0x90]
    rdx = t273;

    // 0x141f674af: mov r14, qword ptr [rbp - 0x18]
    r14 = v6611;

    // 0x141f674b3: sub rdx, r14
    rdx = t274;

    // 0x141f674b6: sub rdx, r9
    rdx = t275;

    // 0x141f674c3: add rsi, rdx
    rsi = t276;

    // 0x141f674c6: add r14, r8
    r14 = t277;

    // 0x141f674c9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6642;

    // 0x141f674cd: sub rdx, r9
    rdx = t278;

    // 0x141f674d0: add r14, r9
    r14 = t279;

    // 0x141f674d3: imul rsi, r10
    rsi = v7025;

    // 0x141f674d7: sub rdx, rsi
    rdx = t280;

    // 0x141f674da: add r14, rsi
    r14 = t281;

    // 0x141f674e1: add r14, rdx
    r14 = v7071;

    // 0x141f674eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5113;

    // 0x141f674ef: sub rsi, rbx
    rsi = t282;

    // 0x141f674fc: add rdx, rsi
    rdx = t283;

    // 0x141f674ff: add rbx, qword ptr [rbp - 0xe0]
    rbx = t284;

    // 0x141f67510: add rsi, rbx
    rsi = t285;

    // 0x141f67517: add rsi, rdx
    rsi = v7132;

    // 0x141f67521: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6733;

    // 0x141f67525: sub rsi, rdi
    rsi = t286;

    // 0x141f67532: add rdx, rsi
    rdx = t287;

    // 0x141f67535: imul rdx, r10
    rdx = v7175;

    // 0x141f67539: sub rsi, rdx
    rsi = t288;

    // 0x141f67544: add rcx, r15
    rcx = t289;

    // 0x141f67547: add rcx, r12
    rcx = t290;

    // 0x141f6754a: add rcx, rdi
    rcx = t291;

    // 0x141f6754d: add rcx, rdx
    rcx = t292;

    // 0x141f67550: add rcx, rsi
    rcx = v7231;

    // 0x141f6755d: add rax, rcx
    rax = t293;

    // 0x141f67560: add rax, qword ptr [rbp - 0x40]
    rax = t294;

    // 0x141f67564: mov r12, r13
    r12 = v6882;

    // 0x141f6756e: pop rbp
    rbp = v2057;

    // 0x1403e9a7a: mov rsp, r12
    rsp = v7265;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5613;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6417;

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
    rsi = v6005;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6155;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6874;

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
    rbx = v6895;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6943;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7083;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e9a8a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x14049614c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419c2cb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419c2cca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f6668a: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f666dd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4cbab40d2db9a7a9;

    // 0x141f666e4: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2850;

    // 0x141f666f5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4cbab40d2db9a7aa;

    // 0x141f66708: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7a40221ae9505432;

    // 0x141f6670f: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x141f6671c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7a40221ae9505431;

    // 0x141f6671f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xd2;
    *(uint8_t*)0x7fff001fee06 = 0xfe;
    *(uint8_t*)0x7fff001fee05 = 0x8d;
    *(uint8_t*)0x7fff001fee04 = 0xfa;
    *(uint8_t*)0x7fff001fee03 = 0x3e;
    *(uint8_t*)0x7fff001fee02 = 0x98;
    *(uint8_t*)0x7fff001fee01 = 0xd7;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x141f66736: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v2948;

    // 0x141f66747: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb41d221f3822910;

    // 0x141f667f5: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t386;
    *(uint8_t*)0x7fff001fed9e = t387;
    *(uint8_t*)0x7fff001fed9d = t388;
    *(uint8_t*)0x7fff001fed9c = t389;
    *(uint8_t*)0x7fff001fed9b = t390;
    *(uint8_t*)0x7fff001fed9a = t391;
    *(uint8_t*)0x7fff001fed99 = t392;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141f66840: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3252;

    // 0x141f6684a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x141f66890: cmp r9, rax
    *(bytes<0>*)<sym> = t393;

    // 0x141f6689b: and eax, esi
    *(bytes<0>*)<sym> = t394;

    // 0x141f668a4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v3379;

    // 0x141f6691b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t402;
    *(uint8_t*)0x7fff001fed5e = t403;
    *(uint8_t*)0x7fff001fed5d = t404;
    *(uint8_t*)0x7fff001fed5c = t405;
    *(uint8_t*)0x7fff001fed5b = t406;
    *(uint8_t*)0x7fff001fed5a = t407;
    *(uint8_t*)0x7fff001fed59 = t408;
    *(uint64_t*)0x7fff001fed58 = v3402;

    // 0x141f6694a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t409;
    *(uint8_t*)0x7fff001fee1e = t410;
    *(uint8_t*)0x7fff001fee1d = t411;
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint8_t*)0x7fff001fee1b = t413;
    *(uint8_t*)0x7fff001fee1a = t414;
    *(uint8_t*)0x7fff001fee19 = t415;
    *(uint64_t*)0x7fff001fee18 = v3562;

    // 0x141f66955: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t416;
    *(uint8_t*)0x7fff001fedf6 = t417;
    *(uint8_t*)0x7fff001fedf5 = t418;
    *(uint8_t*)0x7fff001fedf4 = t419;
    *(uint8_t*)0x7fff001fedf3 = t420;
    *(uint8_t*)0x7fff001fedf2 = t421;
    *(uint8_t*)0x7fff001fedf1 = t422;
    *(uint64_t*)0x7fff001fedf0 = v3498;

    // 0x141f66969: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v3611;

    // 0x141f669a0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t430;
    *(uint8_t*)0x7fff001fed56 = t431;
    *(uint8_t*)0x7fff001fed55 = t432;
    *(uint8_t*)0x7fff001fed54 = t433;
    *(uint8_t*)0x7fff001fed53 = t434;
    *(uint8_t*)0x7fff001fed52 = t435;
    *(uint8_t*)0x7fff001fed51 = t436;
    *(uint64_t*)0x7fff001fed50 = v3682;

    // 0x141f669bc: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3724;

    // 0x141f669c5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v3737;

    // 0x141f66a48: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v3760;

    // 0x141f66a74: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t451;
    *(uint8_t*)0x7fff001fed2e = t452;
    *(uint8_t*)0x7fff001fed2d = t453;
    *(uint8_t*)0x7fff001fed2c = t454;
    *(uint8_t*)0x7fff001fed2b = t455;
    *(uint8_t*)0x7fff001fed2a = t456;
    *(uint8_t*)0x7fff001fed29 = t457;
    *(uint64_t*)0x7fff001fed28 = v3924;

    // 0x141f66a88: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t458;
    *(uint8_t*)0x7fff001fed46 = t459;
    *(uint8_t*)0x7fff001fed45 = t460;
    *(uint8_t*)0x7fff001fed44 = t461;
    *(uint8_t*)0x7fff001fed43 = t462;
    *(uint8_t*)0x7fff001fed42 = t463;
    *(uint8_t*)0x7fff001fed41 = t464;
    *(uint64_t*)0x7fff001fed40 = v3858;

    // 0x141f66a9f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t465;
    *(uint8_t*)0x7fff001feda6 = t466;
    *(uint8_t*)0x7fff001feda5 = t467;
    *(uint8_t*)0x7fff001feda4 = t468;
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint64_t*)0x7fff001feda0 = v3977;

    // 0x141f66ae2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t472;
    *(uint8_t*)0x7fff001fedae = t473;
    *(uint8_t*)0x7fff001fedad = t474;
    *(uint8_t*)0x7fff001fedac = t475;
    *(uint8_t*)0x7fff001fedab = t476;
    *(uint8_t*)0x7fff001fedaa = t477;
    *(uint8_t*)0x7fff001feda9 = t478;
    *(uint64_t*)0x7fff001feda8 = v4057;

    // 0x141f66ae9: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2880;

    // 0x141f66b08: and ecx, r13d
    *(bytes<0>*)<sym> = t479;

    // 0x141f66b0e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t480;
    *(uint8_t*)0x7fff001fed8e = t481;
    *(uint8_t*)0x7fff001fed8d = t482;
    *(uint8_t*)0x7fff001fed8c = t483;
    *(uint8_t*)0x7fff001fed8b = t484;
    *(uint8_t*)0x7fff001fed8a = t485;
    *(uint8_t*)0x7fff001fed89 = t486;
    *(uint64_t*)0x7fff001fed88 = v4118;

    // 0x141f66b25: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4156;

    // 0x141f66b2f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4169;

    // 0x141f66b3c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4184;

    // 0x141f66b49: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x94;

    // 0x141f66b63: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4254;

    // 0x141f66b70: movzx ecx, dl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x141f66bd2: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x141f66bdd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4321;

    // 0x141f66c18: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4453;

    // 0x141f66c95: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v4319;

    // 0x141f66ca4: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v4605;

    // 0x141f66cd5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t496;
    *(uint8_t*)0x7fff001fed36 = t497;
    *(uint8_t*)0x7fff001fed35 = t498;
    *(uint8_t*)0x7fff001fed34 = t499;
    *(uint8_t*)0x7fff001fed33 = t500;
    *(uint8_t*)0x7fff001fed32 = t501;
    *(uint8_t*)0x7fff001fed31 = t502;
    *(uint64_t*)0x7fff001fed30 = v4656;

    // 0x141f66ce3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t503;
    *(uint8_t*)0x7fff001fed86 = t504;
    *(uint8_t*)0x7fff001fed85 = t505;
    *(uint8_t*)0x7fff001fed84 = t506;
    *(uint8_t*)0x7fff001fed83 = t507;
    *(uint8_t*)0x7fff001fed82 = t508;
    *(uint8_t*)0x7fff001fed81 = t509;
    *(uint64_t*)0x7fff001fed80 = v4669;

    // 0x141f66cfd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4686;

    // 0x141f66d0f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4701;

    // 0x141f66d19: movzx ecx, sil
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x141f66d21: and edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x141f66d23: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v4730;

    // 0x141f66d35: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4750;

    // 0x141f66d89: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x43;
    *(uint8_t*)0x7fff001fedb6 = 0x65;
    *(uint8_t*)0x7fff001fedb5 = 0x5d;
    *(uint8_t*)0x7fff001fedb4 = 0xca;
    *(uint8_t*)0x7fff001fedb3 = 0x82;
    *(uint8_t*)0x7fff001fedb2 = 0xd8;
    *(uint8_t*)0x7fff001fedb1 = 0xd1;
    *(uint64_t*)0x7fff001fedb0 = v4843;

    // 0x141f66ddc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xbc;
    *(uint8_t*)0x7fff001fedc6 = 0x9b;
    *(uint8_t*)0x7fff001fedc5 = 0x22;
    *(uint8_t*)0x7fff001fedc4 = 0x34;
    *(uint8_t*)0x7fff001fedc3 = 0x7d;
    *(uint8_t*)0x7fff001fedc2 = 0x47;
    *(uint8_t*)0x7fff001fedc1 = 0x1e;
    *(uint64_t*)0x7fff001fedc0 = v4933;

    // 0x141f66df4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4962;

    // 0x141f66e7e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t520;
    *(uint8_t*)0x7fff001fedbe = t521;
    *(uint8_t*)0x7fff001fedbd = t522;
    *(uint8_t*)0x7fff001fedbc = t523;
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint64_t*)0x7fff001fedb8 = v5113;

    // 0x141f66e9d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5107;

    // 0x141f66f3a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t527;
    *(uint8_t*)0x7fff001fedf6 = t528;
    *(uint8_t*)0x7fff001fedf5 = t529;
    *(uint8_t*)0x7fff001fedf4 = t530;
    *(uint8_t*)0x7fff001fedf3 = t531;
    *(uint8_t*)0x7fff001fedf2 = t532;
    *(uint8_t*)0x7fff001fedf1 = t533;
    *(uint64_t*)0x7fff001fedf0 = v5343;

    // 0x141f6707d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v5741;

    // 0x141f6709a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v5771;

    // 0x141f670c0: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v5801;

    // 0x141f670c7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v5816;

    // 0x141f670ce: add qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t555;
    *(uint8_t*)0x7fff001fee1e = t556;
    *(uint8_t*)0x7fff001fee1d = t557;
    *(uint8_t*)0x7fff001fee1c = t558;
    *(uint8_t*)0x7fff001fee1b = t559;
    *(uint8_t*)0x7fff001fee1a = t560;
    *(uint8_t*)0x7fff001fee19 = t561;
    *(uint64_t*)0x7fff001fee18 = v5816;

    // 0x141f67114: movzx r11d, cl
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x141f6719b: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f671a9: cmp r9, rcx
    *(bytes<0>*)<sym> = v6041;

    // 0x141f671dd: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141f6720a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6217;

    // 0x141f67224: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141f67237: cmp bl, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f67246: cmp sil, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x141f67257: mov qword ptr [r14 + r12], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6323;

    // 0x141f6725b: cmp sil, bl
    *(bytes<0>*)<sym> = 0xf7;

    // 0x141f6726d: cmp dword ptr [rbp - 0x48], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f6727c: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v6393;

    // 0x141f6727f: mov qword ptr [r14 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v5613;

    // 0x141f67287: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v6417;

    // 0x141f6728b: mov qword ptr [r14 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t585;
    *(uint8_t*)0x7fff001feece = t586;
    *(uint8_t*)0x7fff001feecd = t587;
    *(uint8_t*)0x7fff001feecc = t588;
    *(uint8_t*)0x7fff001feecb = t589;
    *(uint8_t*)0x7fff001feeca = t590;
    *(uint8_t*)0x7fff001feec9 = t591;
    *(uint64_t*)0x7fff001feec8 = v6005;

    // 0x141f67295: mov qword ptr [r14 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v6155;

    // 0x141f6729c: cmp dword ptr [rbp - 0x38], 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141f67319: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t599;
    *(uint8_t*)0x7fff001fee0e = t600;
    *(uint8_t*)0x7fff001fee0d = t601;
    *(uint8_t*)0x7fff001fee0c = t602;
    *(uint8_t*)0x7fff001fee0b = t603;
    *(uint8_t*)0x7fff001fee0a = t604;
    *(uint8_t*)0x7fff001fee09 = t605;
    *(uint64_t*)0x7fff001fee08 = v6592;

    // 0x141f6732c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint8_t*)0x7fff001fee1b = t610;
    *(uint8_t*)0x7fff001fee1a = t611;
    *(uint8_t*)0x7fff001fee19 = t612;
    *(uint64_t*)0x7fff001fee18 = v6611;

    // 0x141f67348: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v6642;

    // 0x141f673b4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t620;
    *(uint8_t*)0x7fff001fee26 = t621;
    *(uint8_t*)0x7fff001fee25 = t622;
    *(uint8_t*)0x7fff001fee24 = t623;
    *(uint8_t*)0x7fff001fee23 = t624;
    *(uint8_t*)0x7fff001fee22 = t625;
    *(uint8_t*)0x7fff001fee21 = t626;
    *(uint64_t*)0x7fff001fee20 = v6733;

    // 0x141f6742d: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t627;
    *(uint8_t*)0x7fff001fef36 = t628;
    *(uint8_t*)0x7fff001fef35 = t629;
    *(uint8_t*)0x7fff001fef34 = t630;
    *(uint8_t*)0x7fff001fef33 = t631;
    *(uint8_t*)0x7fff001fef32 = t632;
    *(uint8_t*)0x7fff001fef31 = t633;
    *(uint64_t*)0x7fff001fef30 = v6874;

    // 0x141f6743b: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t634;
    *(uint8_t*)0x7fff001fef96 = t635;
    *(uint8_t*)0x7fff001fef95 = t636;
    *(uint8_t*)0x7fff001fef94 = t637;
    *(uint8_t*)0x7fff001fef93 = t638;
    *(uint8_t*)0x7fff001fef92 = t639;
    *(uint8_t*)0x7fff001fef91 = t640;
    *(uint64_t*)0x7fff001fef90 = v6895;

    // 0x141f67471: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t641;
    *(uint8_t*)0x7fff001fef9e = t642;
    *(uint8_t*)0x7fff001fef9d = t643;
    *(uint8_t*)0x7fff001fef9c = t644;
    *(uint8_t*)0x7fff001fef9b = t645;
    *(uint8_t*)0x7fff001fef9a = t646;
    *(uint8_t*)0x7fff001fef99 = t647;
    *(uint64_t*)0x7fff001fef98 = v6943;

    // 0x141f674e4: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v7083;

    // 0x141f6751a: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v7144;

    // 0x1403e9a7d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9a82;

    // 0x1403e9a8a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9a8e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;
```
