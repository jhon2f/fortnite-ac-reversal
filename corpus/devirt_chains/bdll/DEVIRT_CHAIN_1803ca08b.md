# Devirtualized pseudocode — chain bdll_1803ca08b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca08b` |
| seed | `0xc38f64fe001781bb` |
| insns_emulated | `3286` |
| expected_insns | `586` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf745ba03f6a159ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 619 |
| raw mem_writes | 6065 |
| stmts after lifting | 1580 |
| constant-only writes before fold | 790 |
| constant-only writes after fold  | 790 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 327 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x941fcf64ebd08efd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf745ba03f6a159ae
```

## CSE common sub-expressions

```
    t1 = (v2796 ^ v2794)
    t2 = (v2800 * v2794)
    t3 = (v2811 >> 0x3c)
    t4 = (v2820 >> 0x20)
    t5 = (v2822 >> (zext<64>(extract<7:0>(v2813)) & 0x3f))
    t6 = (v2838 ^ v2836)
    t7 = (v2840 * v2836)
    t8 = (v2851 >> 0x3c)
    t9 = (v2860 >> 0x20)
   t10 = (v2862 >> (zext<64>(extract<7:0>(v2853)) & 0x3f))
   t11 = (v2829 ^ v2807)
   t12 = (v2876 * v2794)
   t13 = (v2869 ^ v2847)
   t14 = (v2887 * v2836)
   t15 = (v2883 ^ v2894)
   t16 = (v2905 + v2898)
   t17 = (v2917 ^ v2915)
   t18 = (v2919 * v2915)
   t19 = (v2930 >> 0x3c)
   t20 = (v2939 >> 0x20)
   t21 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
   t22 = (v2948 ^ v2926)
   t23 = (v2955 * v2915)
   t24 = (v2962 ^ v2894)
   t25 = (v2973 ^ v2966)
   t26 = (v2984 ^ v2982)
   t27 = (v2986 * v2982)
   t28 = (v2997 >> 0x3c)
   t29 = (v3006 >> 0x20)
   t30 = (v3008 >> (zext<64>(extract<7:0>(v2999)) & 0x3f))
   t31 = (v3015 ^ v2993)
   t32 = (v3022 * v2982)
   t33 = (v3029 ^ v2894)
   t34 = (v3040 ^ v3033)
   t35 = (v3042 | v2975)
   t36 = concat(0x0, ((v3061 == 1) ? 0x1 : 0x0))
   t37 = (v3067 ^ v3065)
   t38 = (v3069 * v3065)
   t39 = (v3080 >> 0x3c)
   t40 = (v3089 >> 0x20)
   t41 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t42 = (v3098 ^ v3076)
   t43 = (v3107 * v3065)
   t44 = (v3114 ^ v2894)
   t45 = concat(0x0, ((v3133 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3139)
   t47 = (v2907 * v3140)
   t48 = (v3215 ^ v3213)
   t49 = (v3217 * v3213)
   t50 = (v3228 >> 0x3c)
   t51 = (v3237 >> 0x20)
   t52 = (v3239 >> (zext<64>(extract<7:0>(v3230)) & 0x3f))
   t53 = (v3246 ^ v3224)
   t54 = (v3273 * v3213)
   t55 = (v3286 ^ v3284)
   t56 = (v3288 * v3284)
   t57 = (v3299 >> 0x3c)
   t58 = (v3308 >> 0x20)
   t59 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
   t60 = (v3317 ^ v3295)
   t61 = (v3324 * v3284)
   t62 = (v3280 ^ v3331)
   t63 = (v3342 ^ v3335)
   t64 = (v3353 ^ v3351)
   t65 = (v3355 * v3351)
   t66 = (v3366 >> 0x3c)
   t67 = (v3375 >> 0x20)
   t68 = (v3377 >> (zext<64>(extract<7:0>(v3368)) & 0x3f))
   t69 = (v3391 - v3158)
   t70 = (v3384 ^ v3362)
   t71 = (v3401 * v3351)
   t72 = (v3408 ^ v3331)
   t73 = (v3419 ^ v3412)
   t74 = (v3421 | v3344)
   t75 = (v3437 ^ v3435)
   t76 = (v3439 * v3435)
   t77 = (v3450 >> 0x3c)
   t78 = (v3459 >> 0x20)
   t79 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t80 = (v3468 ^ v3446)
   t81 = (v3479 * v3435)
   t82 = (v3486 ^ v3331)
   t83 = (v3497 ^ v3490)
   t84 = (v3499 | v3428)
   t85 = concat(0x0, ((v3518 == 1) ? 0x1 : 0x0))
   t86 = (v2790 ^ v3524)
   t87 = (v3526 * v3524)
   t88 = (v3537 >> 0x3c)
   t89 = (v3546 >> 0x20)
   t90 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
   t91 = (v3555 ^ v3533)
   t92 = (v3582 * v3524)
   t93 = (v3589 ^ v3331)
   t94 = (v3619 - v3611)
   t95 = (v3629 + v3621)
   t96 = concat(extract<63:8>(v3158), 0x0)
   t97 = (v3667 ^ v3663)
   t98 = (v3669 * v3663)
   t99 = (v3680 >> 0x3c)
  t100 = (v3689 >> 0x20)
  t101 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
  t102 = (v3707 ^ v3705)
  t103 = (v3711 * v3705)
  t104 = (v3722 >> 0x3c)
  t105 = (v3731 >> 0x20)
  t106 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
  t107 = (v3698 ^ v3676)
  t108 = (v3747 * v3663)
  t109 = (v3740 ^ v3718)
  t110 = (v3758 * v3705)
  t111 = (v3765 ^ v3754)
  t112 = (v3776 ^ v3769)
  t113 = (v3787 ^ v3785)
  t114 = (v3789 * v3785)
  t115 = (v3800 >> 0x3c)
  t116 = (v3809 >> 0x20)
  t117 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
  t118 = (v3818 ^ v3796)
  t119 = (v3825 * v3785)
  t120 = (v3841 ^ v3754)
  t121 = (v3852 ^ v3845)
  t122 = (v3861 - v3655)
  t123 = (v3854 | v3778)
  t124 = concat(extract<63:8>(v3490), ((v3884 == 1) ? 0x1 : 0x0))
  t125 = (v3901 ^ v3888)
  t126 = (v3903 * v3888)
  t127 = (v3914 >> 0x3c)
  t128 = (v3923 >> 0x20)
  t129 = (v3925 >> (zext<64>(extract<7:0>(v3916)) & 0x3f))
  t130 = (v3932 ^ v3910)
  t131 = (v3939 * v3888)
  t132 = concat(extract<63:8>(v3490), 0x0)
  t133 = (v3946 ^ v3754)
  t134 = concat(0x0, ((v3972 == 1) ? 0x1 : 0x0))
  t135 = (v3991 ^ v3989)
  t136 = (v3993 * v3989)
  t137 = (v4004 >> 0x3c)
  t138 = (v4024 >> 0x20)
  t139 = (v4026 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
  t140 = (v4033 ^ v4000)
  t141 = (v4040 * v3989)
  t142 = (v4047 ^ v3754)
  t143 = (v4069 - v3655)
  t144 = (v4098 + v4079)
  t145 = (v4182 ^ v4180)
  t146 = (v4184 * v4180)
  t147 = (v4195 >> 0x3c)
  t148 = (v4204 >> 0x20)
  t149 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
  t150 = (v4213 ^ v4191)
  t151 = (v4220 * v4180)
  t152 = (v4233 ^ v4231)
  t153 = (v4235 * v4231)
  t154 = (v4246 >> 0x3c)
  t155 = (v4255 >> 0x20)
  t156 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
  t157 = (v4264 ^ v4242)
  t158 = (v4271 * v4231)
  t159 = (v4227 ^ v4278)
  t160 = (v4289 ^ v4282)
  t161 = (v4300 ^ v4298)
  t162 = (v4313 * v4298)
  t163 = (v4324 >> 0x3c)
  t164 = (v4333 >> 0x20)
  t165 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
  t166 = (v4342 ^ v4320)
  t167 = (v4349 * v4298)
  t168 = (v4356 ^ v4278)
  t169 = (v4367 ^ v4360)
  t170 = (v4395 - v4387)
  t171 = (v4369 | v4291)
  t172 = concat(extract<63:8>(v4291), ((v4429 == 1) ? 0x1 : 0x0))
  t173 = (v4435 ^ v4433)
  t174 = (v4437 * v4433)
  t175 = (v4448 >> 0x3c)
  t176 = (v4457 >> 0x20)
  t177 = (v4459 >> (zext<64>(extract<7:0>(v4450)) & 0x3f))
  t178 = (v4466 ^ v4444)
  t179 = (v4473 * v4433)
  t180 = concat(extract<63:8>(v4291), 0x0)
  t181 = (v4480 ^ v4278)
  t182 = concat(0x0, ((v4506 == 1) ? 0x1 : 0x0))
  t183 = (v4664 ^ v4681)
  t184 = (v4683 * v4681)
  t185 = (v4694 >> 0x3c)
  t186 = (v4703 >> 0x20)
  t187 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
  t188 = (v4712 ^ v4690)
  t189 = (v4728 * v4681)
  t190 = (v4735 ^ v4278)
  t191 = (v4746 - v3655)
  t192 = (v4780 + v4772)
  t193 = (v4387 + v4792)
  t194 = (v4834 * v4836)
  t195 = (v4842 + v4838)
  t196 = (v4881 * v4836)
  t197 = (v4901 + v4816)
  t198 = (v4903 + 0x215b7)
  t199 = (v4826 ^ v2058)
  t200 = (v4934 - v4947)
  t201 = (v4954 * v4894)
  t202 = (v4962 + v4947)
  t203 = (v4995 - v4987)
  t204 = (v5007 + v4997)
  t205 = (v5009 * v4894)
  t206 = (v5023 + v5017)
  t207 = (v5178 + v3593)
  t208 = (v5264 + v5256)
  t209 = (v5323 + v4051)
  t210 = (v5374 + v5382)
  t211 = (v5398 + v5390)
  t212 = (v5382 + v5412)
  t213 = (v5432 + v5440)
  t214 = (v4883 + v4932)
  t215 = (v5502 + v5494)
  t216 = (v5504 + v4911)
  t217 = (v5696 * v5694)
  t218 = (v5702 >> 0x20)
  t219 = (v5711 >> 0x3c)
  t220 = (v5704 >> (zext<64>(extract<7:0>(v5713)) & 0x3f))
  t221 = (v5720 ^ v5698)
  t222 = (v5729 * v5694)
  t223 = (v5736 ^ v5692)
  t224 = (v5747 * v5740)
  t225 = -(v5749)
  t226 = (v5765 * v5740)
  t227 = -(v5767)
  t228 = (v5783 * v5740)
  t229 = -(v5785)
  t230 = (v5801 * v5740)
  t231 = (v5807 ^ v5692)
  t232 = (v5809 ^ v5803)
  t233 = (v5823 * v5740)
  t234 = (v5829 - v5825)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2247)
  t292 = extract<55:48>(v2247)
  t293 = extract<47:40>(v2247)
  t294 = extract<39:32>(v2247)
  t295 = extract<31:24>(v2247)
  t296 = extract<23:16>(v2247)
  t297 = extract<15:8>(v2247)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = (v3118 - v3125)
  t320 = (extract<31:0>(v3137) & extract<31:0>(v3063))
  t321 = extract<63:56>(v3140)
  t322 = extract<55:48>(v3140)
  t323 = extract<47:40>(v3140)
  t324 = extract<39:32>(v3140)
  t325 = extract<31:24>(v3139)
  t326 = extract<23:16>(v3139)
  t327 = extract<15:8>(v3139)
  t328 = extract<63:56>(v3593)
  t329 = extract<55:48>(v3593)
  t330 = extract<47:40>(v3593)
  t331 = extract<39:32>(v3593)
  t332 = extract<31:24>(v3593)
  t333 = extract<23:16>(v3593)
  t334 = extract<15:8>(v3593)
  t335 = extract<63:56>(v3709)
  t336 = extract<55:48>(v3709)
  t337 = extract<47:40>(v3709)
  t338 = extract<39:32>(v3709)
  t339 = extract<31:24>(v3709)
  t340 = extract<23:16>(v3709)
  t341 = extract<15:8>(v3709)
  t342 = (v3957 - v3964)
  t343 = extract<63:56>(v4051)
  t344 = extract<55:48>(v4051)
  t345 = extract<47:40>(v4051)
  t346 = extract<39:32>(v4051)
  t347 = extract<31:24>(v4051)
  t348 = extract<23:16>(v4051)
  t349 = extract<15:8>(v4051)
  t350 = extract<63:56>(v2798)
  t351 = extract<55:48>(v2798)
  t352 = extract<47:40>(v2798)
  t353 = extract<39:32>(v2798)
  t354 = extract<31:24>(v2798)
  t355 = extract<23:16>(v2798)
  t356 = extract<15:8>(v2798)
  t357 = (v4491 - v4498)
  t358 = extract<63:56>(v4666)
  t359 = extract<55:48>(v4666)
  t360 = extract<47:40>(v4666)
  t361 = extract<39:32>(v4666)
  t362 = extract<31:24>(v4666)
  t363 = extract<23:16>(v4666)
  t364 = extract<15:8>(v4666)
  t365 = extract<63:56>(v4911)
  t366 = extract<55:48>(v4911)
  t367 = extract<47:40>(v4911)
  t368 = extract<39:32>(v4911)
  t369 = extract<31:24>(v4911)
  t370 = extract<23:16>(v4911)
  t371 = extract<15:8>(v4911)
  t372 = extract<63:56>(v4966)
  t373 = extract<55:48>(v4966)
  t374 = extract<47:40>(v4966)
  t375 = extract<39:32>(v4966)
  t376 = extract<31:24>(v4966)
  t377 = extract<23:16>(v4966)
  t378 = extract<15:8>(v4966)
  t379 = extract<63:56>(v5031)
  t380 = extract<55:48>(v5031)
  t381 = extract<47:40>(v5031)
  t382 = extract<39:32>(v5031)
  t383 = extract<31:24>(v5031)
  t384 = extract<23:16>(v5031)
  t385 = extract<15:8>(v5031)
  t386 = extract<63:56>(v5050)
  t387 = extract<55:48>(v5050)
  t388 = extract<47:40>(v5050)
  t389 = extract<39:32>(v5050)
  t390 = extract<31:24>(v5050)
  t391 = extract<23:16>(v5050)
  t392 = extract<15:8>(v5050)
  t393 = extract<63:56>(v5081)
  t394 = extract<55:48>(v5081)
  t395 = extract<47:40>(v5081)
  t396 = extract<39:32>(v5081)
  t397 = extract<31:24>(v5081)
  t398 = extract<23:16>(v5081)
  t399 = extract<15:8>(v5081)
  t400 = extract<63:56>(v5568)
  t401 = extract<55:48>(v5568)
  t402 = extract<47:40>(v5568)
  t403 = extract<39:32>(v5568)
  t404 = extract<31:24>(v5568)
  t405 = extract<23:16>(v5568)
  t406 = extract<15:8>(v5568)
  t407 = extract<63:56>(v5572)
  t408 = extract<55:48>(v5572)
  t409 = extract<47:40>(v5572)
  t410 = extract<39:32>(v5572)
  t411 = extract<31:24>(v5572)
  t412 = extract<23:16>(v5572)
  t413 = extract<15:8>(v5572)
  t414 = extract<63:56>(v5588)
  t415 = extract<55:48>(v5588)
  t416 = extract<47:40>(v5588)
  t417 = extract<39:32>(v5588)
  t418 = extract<31:24>(v5588)
  t419 = extract<23:16>(v5588)
  t420 = extract<15:8>(v5588)
  t421 = extract<63:56>(v5546)
  t422 = extract<55:48>(v5546)
  t423 = extract<47:40>(v5546)
  t424 = extract<39:32>(v5546)
  t425 = extract<31:24>(v5546)
  t426 = extract<23:16>(v5546)
  t427 = extract<15:8>(v5546)
  t428 = extract<63:56>(v5580)
  t429 = extract<55:48>(v5580)
  t430 = extract<47:40>(v5580)
  t431 = extract<39:32>(v5580)
  t432 = extract<31:24>(v5580)
  t433 = extract<23:16>(v5580)
  t434 = extract<15:8>(v5580)
  t435 = extract<7:0>(v5825)
  t436 = (0x2 * extract<7:0>(v5825))
  t437 = (0x3 * extract<7:0>(v5825))
  t438 = (0x4 * extract<7:0>(v5825))
  t439 = (0x5 * extract<7:0>(v5825))
  t440 = (0x6 * extract<7:0>(v5825))
  t441 = (0x7 * extract<7:0>(v5825))
  t442 = (0x8 * extract<7:0>(v5825))
  t443 = (0x9 * extract<7:0>(v5825))
  t444 = (0xa * extract<7:0>(v5825))
  t445 = (0xb * extract<7:0>(v5825))
  t446 = (0xc * extract<7:0>(v5825))
  t447 = (0xd * extract<7:0>(v5825))
  t448 = (0xe * extract<7:0>(v5825))
  t449 = (0xf * extract<7:0>(v5825))
  t450 = (0x10 * extract<7:0>(v5825))
  t451 = (0x11 * extract<7:0>(v5825))
  t452 = (0x12 * extract<7:0>(v5825))
  t453 = (0x13 * extract<7:0>(v5825))
  t454 = (0x14 * extract<7:0>(v5825))
  t455 = (0x15 * extract<7:0>(v5825))
  t456 = (0x16 * extract<7:0>(v5825))
  t457 = (0x17 * extract<7:0>(v5825))
  t458 = (0x18 * extract<7:0>(v5825))
  t459 = (0x19 * extract<7:0>(v5825))
  t460 = (0x1a * extract<7:0>(v5825))
  t461 = (0x1b * extract<7:0>(v5825))
  t462 = (0x1c * extract<7:0>(v5825))
  t463 = (0x1d * extract<7:0>(v5825))
  t464 = (0x1e * extract<7:0>(v5825))
  t465 = (0x1f * extract<7:0>(v5825))
  t466 = (0x20 * extract<7:0>(v5825))
  t467 = (0x21 * extract<7:0>(v5825))
  t468 = (0x22 * extract<7:0>(v5825))
  t469 = (0x23 * extract<7:0>(v5825))
  t470 = (0x24 * extract<7:0>(v5825))
  t471 = (0x25 * extract<7:0>(v5825))
  t472 = (0x26 * extract<7:0>(v5825))
  t473 = (0x27 * extract<7:0>(v5825))
  t474 = (0x28 * extract<7:0>(v5825))
  t475 = (0x29 * extract<7:0>(v5825))
  t476 = (0x2a * extract<7:0>(v5825))
  t477 = (0x2b * extract<7:0>(v5825))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018993d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810ecb77: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810ecb7c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1810ecb8e: mov r8, rcx
    r8 = v2792;

    // 0x1810ecb91: mov r15, rcx
    r15 = v2792;

    // 0x1810ecb94: xor r8, rdx
    r8 = t1;

    // 0x1810ecb97: imul r8, rdx
    r8 = t2;

    // 0x1810ecb9b: mov rcx, r8
    rcx = v2807;

    // 0x1810ecb9e: shr rcx, 0x3c
    rcx = t3;

    // 0x1810ecba2: mov rdi, r8
    rdi = v2807;

    // 0x1810ecba5: shr rdi, 0x20
    rdi = t4;

    // 0x1810ecba9: shr rdi, cl
    rdi = t5;

    // 0x1810ecbb6: mov r10, r15
    r10 = v2798;

    // 0x1810ecbb9: xor r10, r9
    r10 = t6;

    // 0x1810ecbbc: imul r10, r9
    r10 = t7;

    // 0x1810ecbc0: mov rcx, r10
    rcx = v2847;

    // 0x1810ecbc3: shr rcx, 0x3c
    rcx = t8;

    // 0x1810ecbc7: mov rsi, r10
    rsi = v2847;

    // 0x1810ecbca: shr rsi, 0x20
    rsi = t9;

    // 0x1810ecbce: shr rsi, cl
    rsi = t10;

    // 0x1810ecbd1: xor rdi, r8
    rdi = t11;

    // 0x1810ecbd4: imul rdi, rdx
    rdi = t12;

    // 0x1810ecbd8: xor rsi, r10
    rsi = t13;

    // 0x1810ecbdb: imul rsi, r9
    rsi = t14;

    // 0x1810ecbdf: xor rdi, rsi
    rdi = t15;

    // 0x1810ecbec: add rdx, rdi
    rdx = t16;

    // 0x1810ecbf9: mov r8, r15
    r8 = v2798;

    // 0x1810ecbfc: xor r8, rdi
    r8 = t17;

    // 0x1810ecbff: imul r8, rdi
    r8 = t18;

    // 0x1810ecc03: mov rcx, r8
    rcx = v2926;

    // 0x1810ecc06: shr rcx, 0x3c
    rcx = t19;

    // 0x1810ecc0a: mov r9, r8
    r9 = v2926;

    // 0x1810ecc0d: shr r9, 0x20
    r9 = t20;

    // 0x1810ecc11: shr r9, cl
    r9 = t21;

    // 0x1810ecc14: xor r9, r8
    r9 = t22;

    // 0x1810ecc17: imul r9, rdi
    r9 = t23;

    // 0x1810ecc1b: xor r9, rsi
    r9 = t24;

    // 0x1810ecc28: xor r8, r9
    r8 = t25;

    // 0x1810ecc35: mov r9, r15
    r9 = v2798;

    // 0x1810ecc38: xor r9, rdi
    r9 = t26;

    // 0x1810ecc3b: imul r9, rdi
    r9 = t27;

    // 0x1810ecc3f: mov rcx, r9
    rcx = v2993;

    // 0x1810ecc42: shr rcx, 0x3c
    rcx = t28;

    // 0x1810ecc46: mov r10, r9
    r10 = v2993;

    // 0x1810ecc49: shr r10, 0x20
    r10 = t29;

    // 0x1810ecc4d: shr r10, cl
    r10 = t30;

    // 0x1810ecc50: xor r10, r9
    r10 = t31;

    // 0x1810ecc53: imul r10, rdi
    r10 = t32;

    // 0x1810ecc57: xor r10, rsi
    r10 = t33;

    // 0x1810ecc64: xor rcx, r10
    rcx = t34;

    // 0x1810ecc69: or rcx, r8
    rcx = t35;

    // 0x1810ecc6c: sete dil
    rdi = t36;

    // 0x1810ecc7a: mov r9, r15
    r9 = v2798;

    // 0x1810ecc7d: xor r9, r8
    r9 = t37;

    // 0x1810ecc80: imul r9, r8
    r9 = t38;

    // 0x1810ecc84: mov rcx, r9
    rcx = v3076;

    // 0x1810ecc87: shr rcx, 0x3c
    rcx = t39;

    // 0x1810ecc8b: mov r10, r9
    r10 = v3076;

    // 0x1810ecc8e: shr r10, 0x20
    r10 = t40;

    // 0x1810ecc92: shr r10, cl
    r10 = t41;

    // 0x1810ecc95: mov rbp, qword ptr [r12 + 0x198]
    rbp = v2731;

    // 0x1810ecc9d: xor r10, r9
    r10 = t42;

    // 0x1810ecca0: imul r10, r8
    r10 = t43;

    // 0x1810ecca4: xor r10, rsi
    r10 = t44;

    // 0x1810eccb9: sete cl
    rcx = t45;

    // 0x1810eccbc: and ecx, edi
    rcx = t46;

    // 0x1810eccc2: imul rdx, rcx
    rdx = t47;

    // 0x1810eccfe: mov r9, rax
    r9 = v2790;

    // 0x1810ecd01: xor r9, rdi
    r9 = t48;

    // 0x1810ecd04: imul r9, rdi
    r9 = t49;

    // 0x1810ecd08: mov rcx, r9
    rcx = v3224;

    // 0x1810ecd0b: shr rcx, 0x3c
    rcx = t50;

    // 0x1810ecd0f: mov r8, r9
    r8 = v3224;

    // 0x1810ecd12: shr r8, 0x20
    r8 = t51;

    // 0x1810ecd16: shr r8, cl
    r8 = t52;

    // 0x1810ecd1c: mov r13, r10
    r13 = v3253;

    // 0x1810ecd27: xor r8, r9
    r8 = t53;

    // 0x1810ecd2a: imul r8, rdi
    r8 = t54;

    // 0x1810ecd38: mov r10, rax
    r10 = v2790;

    // 0x1810ecd3b: xor r10, r9
    r10 = t55;

    // 0x1810ecd3e: imul r10, r9
    r10 = t56;

    // 0x1810ecd42: mov rcx, r10
    rcx = v3295;

    // 0x1810ecd45: shr rcx, 0x3c
    rcx = t57;

    // 0x1810ecd49: mov rdi, r10
    rdi = v3295;

    // 0x1810ecd4c: shr rdi, 0x20
    rdi = t58;

    // 0x1810ecd50: shr rdi, cl
    rdi = t59;

    // 0x1810ecd53: xor rdi, r10
    rdi = t60;

    // 0x1810ecd56: imul rdi, r9
    rdi = t61;

    // 0x1810ecd5a: xor r8, rdi
    r8 = t62;

    // 0x1810ecd67: xor r9, r8
    r9 = t63;

    // 0x1810ecd74: mov r11, rax
    r11 = v2790;

    // 0x1810ecd77: xor r11, r10
    r11 = t64;

    // 0x1810ecd7a: imul r11, r10
    r11 = t65;

    // 0x1810ecd7e: mov rcx, r11
    rcx = v3362;

    // 0x1810ecd81: shr rcx, 0x3c
    rcx = t66;

    // 0x1810ecd85: mov rbx, r11
    rbx = v3362;

    // 0x1810ecd88: shr rbx, 0x20
    rbx = t67;

    // 0x1810ecd8c: shr rbx, cl
    rbx = t68;

    // 0x1810ecd99: sub r8, rdx
    r8 = t69;

    // 0x1810ecd9c: xor rbx, r11
    rbx = t70;

    // 0x1810ecd9f: imul rbx, r10
    rbx = t71;

    // 0x1810ecda3: xor rbx, rdi
    rbx = t72;

    // 0x1810ecdb0: xor r10, rbx
    r10 = t73;

    // 0x1810ecdb3: or r10, r9
    r10 = t74;

    // 0x1810ecdc0: mov r11, rax
    r11 = v2790;

    // 0x1810ecdc3: xor r11, r9
    r11 = t75;

    // 0x1810ecdc6: imul r11, r9
    r11 = t76;

    // 0x1810ecdca: mov rcx, r11
    rcx = v3446;

    // 0x1810ecdcd: shr rcx, 0x3c
    rcx = t77;

    // 0x1810ecdd1: mov rbx, r11
    rbx = v3446;

    // 0x1810ecdd4: shr rbx, 0x20
    rbx = t78;

    // 0x1810ecdd8: shr rbx, cl
    rbx = t79;

    // 0x1810ecddf: xor rbx, r11
    rbx = t80;

    // 0x1810ecde2: imul rbx, r9
    rbx = t81;

    // 0x1810ecde6: xor rbx, rdi
    rbx = t82;

    // 0x1810ecdf3: xor rcx, rbx
    rcx = t83;

    // 0x1810ecdf9: or rcx, r10
    rcx = t84;

    // 0x1810ecdfc: sete r9b
    r9 = t85;

    // 0x1810ece00: mov r10, r9
    r10 = v3520;

    // 0x1810ece0d: xor rax, r9
    rax = t86;

    // 0x1810ece10: imul rax, r9
    rax = t87;

    // 0x1810ece14: mov rcx, rax
    rcx = v3533;

    // 0x1810ece17: shr rcx, 0x3c
    rcx = t88;

    // 0x1810ece1b: mov r11, rax
    r11 = v3533;

    // 0x1810ece1e: shr r11, 0x20
    r11 = t89;

    // 0x1810ece22: shr r11, cl
    r11 = t90;

    // 0x1810ece25: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1810ece35: xor r11, rax
    r11 = t91;

    // 0x1810ece38: imul r11, r9
    r11 = t92;

    // 0x1810ece3c: xor r11, rdi
    r11 = t93;

    // 0x1810ece47: add r8, rdx
    r8 = v3158;

    // 0x1810ece4a: mov rax, r11
    rax = v3593;

    // 0x1810ece4d: sub rax, r8
    rax = t94;

    // 0x1810ece5a: add r13, rax
    r13 = t95;

    // 0x1810ece6e: seta dl
    rdx = t96;

    // 0x1810ece71: add r13, r8
    r13 = v3611;

    // 0x1810ece7e: mov r10, rcx
    r10 = v3562;

    // 0x1810ece81: mov rdi, rcx
    rdi = v3562;

    // 0x1810ece84: xor rdi, rsi
    rdi = t97;

    // 0x1810ece87: imul rdi, rsi
    rdi = t98;

    // 0x1810ece8b: mov rcx, rdi
    rcx = v3676;

    // 0x1810ece8e: shr rcx, 0x3c
    rcx = t99;

    // 0x1810ece92: mov rax, rdi
    rax = v3676;

    // 0x1810ece95: shr rax, 0x20
    rax = t100;

    // 0x1810ece99: shr rax, cl
    rax = t101;

    // 0x1810ecea6: mov r9, r10
    r9 = v3665;

    // 0x1810ecea9: mov r11, r10
    r11 = v3665;

    // 0x1810eceac: xor r9, r8
    r9 = t102;

    // 0x1810eceaf: imul r9, r8
    r9 = t103;

    // 0x1810eceb3: mov rcx, r9
    rcx = v3718;

    // 0x1810eceb6: shr rcx, 0x3c
    rcx = t104;

    // 0x1810eceba: mov r10, r9
    r10 = v3718;

    // 0x1810ecebd: shr r10, 0x20
    r10 = t105;

    // 0x1810ecec1: shr r10, cl
    r10 = t106;

    // 0x1810ecec4: xor rax, rdi
    rax = t107;

    // 0x1810ecec7: imul rax, rsi
    rax = t108;

    // 0x1810ececb: xor r10, r9
    r10 = t109;

    // 0x1810ecece: imul r10, r8
    r10 = t110;

    // 0x1810eced2: xor r10, rax
    r10 = t111;

    // 0x1810ecedf: xor rsi, r10
    rsi = t112;

    // 0x1810eceec: mov r8, r11
    r8 = v3709;

    // 0x1810eceef: xor r8, rdi
    r8 = t113;

    // 0x1810ecef2: imul r8, rdi
    r8 = t114;

    // 0x1810ecef6: mov rcx, r8
    rcx = v3796;

    // 0x1810ecef9: shr rcx, 0x3c
    rcx = t115;

    // 0x1810ecefd: mov r9, r8
    r9 = v3796;

    // 0x1810ecf00: shr r9, 0x20
    r9 = t116;

    // 0x1810ecf04: shr r9, cl
    r9 = t117;

    // 0x1810ecf07: xor r9, r8
    r9 = t118;

    // 0x1810ecf0e: imul r9, rdi
    r9 = t119;

    // 0x1810ecf12: xor r9, rax
    r9 = t120;

    // 0x1810ecf1f: xor rdi, r9
    rdi = t121;

    // 0x1810ecf2c: sub r8, r13
    r8 = t122;

    // 0x1810ecf37: mov r9, r8
    r9 = v3873;

    // 0x1810ecf3a: or rdi, rsi
    rdi = t123;

    // 0x1810ecf3d: sete bl
    rbx = t124;

    // 0x1810ecf4f: mov rdi, r11
    rdi = v3709;

    // 0x1810ecf52: xor rdi, rsi
    rdi = t125;

    // 0x1810ecf55: imul rdi, rsi
    rdi = t126;

    // 0x1810ecf59: mov rcx, rdi
    rcx = v3910;

    // 0x1810ecf5c: shr rcx, 0x3c
    rcx = t127;

    // 0x1810ecf60: mov r8, rdi
    r8 = v3910;

    // 0x1810ecf63: shr r8, 0x20
    r8 = t128;

    // 0x1810ecf67: shr r8, cl
    r8 = t129;

    // 0x1810ecf6a: xor r8, rdi
    r8 = t130;

    // 0x1810ecf6d: imul r8, rsi
    r8 = t131;

    // 0x1810ecf71: and bl, dl
    rbx = t132;

    // 0x1810ecf73: xor r8, rax
    r8 = t133;

    // 0x1810ecf88: sete dl
    rdx = t134;

    // 0x1810ecf90: mov rdi, rdx
    rdi = v3980;

    // 0x1810ecf9d: mov rsi, r11
    rsi = v3709;

    // 0x1810ecfa0: xor rsi, rdx
    rsi = t135;

    // 0x1810ecfa3: imul rsi, rdx
    rsi = t136;

    // 0x1810ecfa7: mov rcx, rsi
    rcx = v4000;

    // 0x1810ecfaa: shr rcx, 0x3c
    rcx = t137;

    // 0x1810ecfb3: mov r8, rsi
    r8 = v4000;

    // 0x1810ecfb6: shr r8, 0x20
    r8 = t138;

    // 0x1810ecfba: shr r8, cl
    r8 = t139;

    // 0x1810ecfbd: xor r8, rsi
    r8 = t140;

    // 0x1810ecfc0: imul r8, rdx
    r8 = t141;

    // 0x1810ecfc4: xor r8, rax
    r8 = t142;

    // 0x1810ecfcc: mov rax, r8
    rax = v4051;

    // 0x1810ecfcf: sub rax, r13
    rax = t143;

    // 0x1810ecfd2: sub rax, r9
    rax = v4071;

    // 0x1810ecfe4: add rcx, rax
    rcx = t144;

    // 0x1810ecfeb: mov r10, rcx
    r10 = v4108;

    // 0x1810ecff3: mov r11, rdi
    r11 = v3987;

    // 0x1810ed02c: mov rdi, r15
    rdi = v2798;

    // 0x1810ed02f: xor rdi, rdx
    rdi = t145;

    // 0x1810ed032: imul rdi, rdx
    rdi = t146;

    // 0x1810ed036: mov rcx, rdi
    rcx = v4191;

    // 0x1810ed039: shr rcx, 0x3c
    rcx = t147;

    // 0x1810ed03d: mov rsi, rdi
    rsi = v4191;

    // 0x1810ed040: shr rsi, 0x20
    rsi = t148;

    // 0x1810ed044: shr rsi, cl
    rsi = t149;

    // 0x1810ed047: xor rsi, rdi
    rsi = t150;

    // 0x1810ed04a: imul rsi, rdx
    rsi = t151;

    // 0x1810ed058: mov rdi, r15
    rdi = v2798;

    // 0x1810ed05b: xor rdi, rdx
    rdi = t152;

    // 0x1810ed05e: imul rdi, rdx
    rdi = t153;

    // 0x1810ed062: mov rcx, rdi
    rcx = v4242;

    // 0x1810ed065: shr rcx, 0x3c
    rcx = t154;

    // 0x1810ed069: mov rbx, rdi
    rbx = v4242;

    // 0x1810ed06c: shr rbx, 0x20
    rbx = t155;

    // 0x1810ed070: shr rbx, cl
    rbx = t156;

    // 0x1810ed073: xor rbx, rdi
    rbx = t157;

    // 0x1810ed076: imul rbx, rdx
    rbx = t158;

    // 0x1810ed07a: xor rsi, rbx
    rsi = t159;

    // 0x1810ed087: xor rdx, rsi
    rdx = t160;

    // 0x1810ed094: mov rdi, r15
    rdi = v2798;

    // 0x1810ed09c: xor rdi, rsi
    rdi = t161;

    // 0x1810ed09f: imul rdi, rsi
    rdi = t162;

    // 0x1810ed0a3: mov rcx, rdi
    rcx = v4320;

    // 0x1810ed0a6: shr rcx, 0x3c
    rcx = t163;

    // 0x1810ed0aa: mov r8, rdi
    r8 = v4320;

    // 0x1810ed0ad: shr r8, 0x20
    r8 = t164;

    // 0x1810ed0b1: shr r8, cl
    r8 = t165;

    // 0x1810ed0b4: xor r8, rdi
    r8 = t166;

    // 0x1810ed0b7: imul r8, rsi
    r8 = t167;

    // 0x1810ed0bb: xor r8, rbx
    r8 = t168;

    // 0x1810ed0c8: xor rcx, r8
    rcx = t169;

    // 0x1810ed0d4: add r12, r13
    r12 = v3655;

    // 0x1810ed0e1: sub r10, r12
    r10 = t170;

    // 0x1810ed0ec: mov r8, rsi
    r8 = v4405;

    // 0x1810ed0f4: or rcx, rdx
    rcx = t171;

    // 0x1810ed0f7: sete dl
    rdx = t172;

    // 0x1810ed104: mov rdi, r15
    rdi = v2798;

    // 0x1810ed107: xor rdi, rsi
    rdi = t173;

    // 0x1810ed10a: imul rdi, rsi
    rdi = t174;

    // 0x1810ed10e: mov rcx, rdi
    rcx = v4444;

    // 0x1810ed111: shr rcx, 0x3c
    rcx = t175;

    // 0x1810ed115: mov r9, rdi
    r9 = v4444;

    // 0x1810ed118: shr r9, 0x20
    r9 = t176;

    // 0x1810ed11c: shr r9, cl
    r9 = t177;

    // 0x1810ed11f: xor r9, rdi
    r9 = t178;

    // 0x1810ed122: imul r9, rsi
    r9 = t179;

    // 0x1810ed126: and dl, al
    rdx = t180;

    // 0x1810ed128: xor r9, rbx
    r9 = t181;

    // 0x1810ed13d: sete cl
    rcx = t182;

    // 0x1810ed145: mov r9, rcx
    r9 = v4514;

    // 0x1810ed14a: mov rdi, rbp
    rdi = v3105;

    // 0x1810ed14f: or r14, r11
    r14 = v4125;

    // 0x1810ed162: mov rdx, qword ptr [rsp + 8]
    rdx = v3179;

    // 0x1810ed167: or rdx, rax
    rdx = v4567;

    // 0x1810ed16a: or rdx, r8
    rdx = v4569;

    // 0x1810ed16d: mov r8, qword ptr [rsp + 0x60]
    r8 = v3564;

    // 0x1810ed172: or rdx, r8
    rdx = v4576;

    // 0x1810ed175: or rdx, r14
    rdx = v4585;

    // 0x1810ed178: or rdx, rcx
    rdx = v4592;

    // 0x1810ed18a: imul rax, rdx
    rax = v4617;

    // 0x1810ed1ba: mov rsi, rdi
    rsi = v4525;

    // 0x1810ed1bd: mov rax, qword ptr [rsp + 0x20]
    rax = v2798;

    // 0x1810ed1c2: imul rcx, rax
    rcx = v4664;

    // 0x1810ed1d5: xor rax, r14
    rax = t183;

    // 0x1810ed1d8: imul rax, r14
    rax = t184;

    // 0x1810ed1dc: mov rcx, rax
    rcx = v4690;

    // 0x1810ed1df: shr rcx, 0x3c
    rcx = t185;

    // 0x1810ed1e3: mov rdx, rax
    rdx = v4690;

    // 0x1810ed1e6: shr rdx, 0x20
    rdx = t186;

    // 0x1810ed1ea: shr rdx, cl
    rdx = t187;

    // 0x1810ed1fa: xor rdx, rax
    rdx = t188;

    // 0x1810ed1fd: imul rdx, r14
    rdx = t189;

    // 0x1810ed201: xor rdx, rbx
    rdx = t190;

    // 0x1810ed204: mov rax, rdx
    rax = v4739;

    // 0x1810ed207: sub rax, r13
    rax = t191;

    // 0x1810ed20a: sub rax, qword ptr [rsp + 0x48]
    rax = v4748;

    // 0x1810ed20f: sub rax, qword ptr [rsp + 0x50]
    rax = v4756;

    // 0x1810ed214: sub rax, r10
    rax = v4764;

    // 0x1810ed221: add rcx, rax
    rcx = t192;

    // 0x1810ed224: mov rax, qword ptr [rsp + 0x40]
    rax = v2673;

    // 0x1810ed229: mov r15, qword ptr [rax]
    r15 = v2710;

    // 0x1810ed22c: add r12, r15
    r12 = t193;

    // 0x1810ed22f: add r12, r10
    r12 = v4794;

    // 0x1810ed232: mov r11, r9
    r11 = v4521;

    // 0x1810ed239: add r12, rcx
    r12 = v4802;

    // 0x1810ed253: mov r14, qword ptr [rsp]
    r14 = v3140;

    // 0x1810ed257: imul r10, r14
    r10 = t194;

    // 0x1810ed265: add rbp, r10
    rbp = t195;

    // 0x1810ed268: mov rbx, qword ptr [rsp + 0x80]
    rbx = v3253;

    // 0x1810ed274: or rbx, qword ptr [rsp + 0x10]
    rbx = v4405;

    // 0x1810ed279: or rbx, r8
    rbx = v4583;

    // 0x1810ed27c: mov r9, qword ptr [rsp + 0x28]
    r9 = v4529;

    // 0x1810ed281: or rbx, r9
    rbx = v4872;

    // 0x1810ed28e: imul r13, r14
    r13 = t196;

    // 0x1810ed292: or r14, r11
    r14 = v4836;

    // 0x1810ed295: or r14, rbx
    r14 = v4887;

    // 0x1810ed2a2: add rcx, r12
    rcx = t197;

    // 0x1810ed2a5: add rcx, 0x215b7
    rcx = t198;

    // 0x1810ed2b0: mov r12, rax
    r12 = v4790;

    // 0x1810ed2b3: mov rbx, qword ptr [rax + 0x50]
    rbx = v2234;

    // 0x1810ed2b7: mov rax, qword ptr [rax + 0x78]
    rax = v2048;

    // 0x1810ed2bf: xor rsi, qword ptr [r12 + 0x120]
    rsi = t199;

    // 0x1810ed2c7: sub rax, rsi
    rax = t200;

    // 0x1810ed2ca: imul rax, r14
    rax = t201;

    // 0x1810ed2ce: add rax, rsi
    rax = t202;

    // 0x1810ed2d6: mov rax, qword ptr [rsp + 0x18]
    rax = v4644;

    // 0x1810ed2de: mov rcx, qword ptr [rsp + 0x70]
    rcx = v3709;

    // 0x1810ed2e3: sub rcx, rax
    rcx = t203;

    // 0x1810ed2e6: mov rsi, rax
    rsi = v4987;

    // 0x1810ed2f3: add rax, rcx
    rax = t204;

    // 0x1810ed2f6: imul rax, r14
    rax = t205;

    // 0x1810ed307: add rcx, rax
    rcx = t206;

    // 0x1810ed312: mov rax, qword ptr [rsp + 0x30]
    rax = v4666;

    // 0x1810ed329: mov r14, qword ptr [rsp + 8]
    r14 = v4599;

    // 0x1810ed32e: imul rax, r14
    rax = v5063;

    // 0x1810ed33f: imul rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1810ed35a: imul rax, r14
    rax = v5096;

    // 0x1810ed37c: mov rax, qword ptr [rsp + 0x68]
    rax = v4155;

    // 0x1810ed381: or rax, qword ptr [rsp + 0x38]
    rax = v5127;

    // 0x1810ed386: mov r14, r11
    r14 = v4810;

    // 0x1810ed389: or rax, r11
    rax = v5129;

    // 0x1810ed38c: mov rcx, rax
    rcx = v5138;

    // 0x1810ed399: imul rax, rcx
    rax = v5147;

    // 0x1810ed3c5: add rax, qword ptr [rsp + 0x88]
    rax = t207;

    // 0x1810ed3d4: sub rdi, rax
    rdi = v5192;

    // 0x1810ed3e4: mov r11, r9
    r11 = v4872;

    // 0x1810ed3eb: add rcx, rax
    rcx = v5188;

    // 0x1810ed3f8: sub rax, rcx
    rax = v5232;

    // 0x1810ed3fb: mov r9, qword ptr [rsp + 0x10]
    r9 = v4405;

    // 0x1810ed404: sub rdx, rcx
    rdx = v4739;

    // 0x1810ed407: sub rdx, rax
    rdx = v5248;

    // 0x1810ed414: add rsi, rdx
    rsi = t208;

    // 0x1810ed417: add rcx, r15
    rcx = v4792;

    // 0x1810ed41a: add rcx, rax
    rcx = v5274;

    // 0x1810ed42e: add rax, rsi
    rax = v5292;

    // 0x1810ed443: add rax, qword ptr [rsp + 0x78]
    rax = t209;

    // 0x1810ed45e: add rcx, rax
    rcx = v5347;

    // 0x1810ed469: sub r10, rbp
    r10 = v4838;

    // 0x1810ed476: lea rcx, [r10 + rax]
    rcx = t210;

    // 0x1810ed47e: sub r10, rcx
    r10 = v5374;

    // 0x1810ed48b: add rdx, r10
    rdx = t211;

    // 0x1810ed492: sub r10, rdx
    r10 = v5390;

    // 0x1810ed495: add rax, r10
    rax = t212;

    // 0x1810ed49c: sub r10, rax
    r10 = v5412;

    // 0x1810ed4a9: add r10, rsi
    r10 = t213;

    // 0x1810ed4b0: add r13, rbx
    r13 = t214;

    // 0x1810ed4b3: add r13, rbp
    r13 = v5454;

    // 0x1810ed4b6: add r13, rcx
    r13 = v5462;

    // 0x1810ed4b9: add r13, rdx
    r13 = v5470;

    // 0x1810ed4bc: add r13, rax
    r13 = v5478;

    // 0x1810ed4bf: add r13, r10
    r13 = v5486;

    // 0x1810ed4cc: add rax, r13
    rax = t215;

    // 0x1810ed4cf: add rax, qword ptr [rsp]
    rax = t216;

    // 0x1810ed4da: pop rbp
    rbp = v2057;

    // 0x180404701: mov rsp, r12
    rsp = v4930;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4966;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5031;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5050;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5081;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5112;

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
    rax = v5163;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e62b9: mov rdi, rcx
    rdi = v5560;

    // 0x1800e62c6: mov r8, rcx
    r8 = v5560;

    // 0x1800e62c9: imul r8, rax
    r8 = t217;

    // 0x1800e62cd: mov r14, r8
    r14 = v5698;

    // 0x1800e62d0: shr r14, 0x20
    r14 = t218;

    // 0x1800e62d4: mov rcx, r8
    rcx = v5698;

    // 0x1800e62d7: shr rcx, 0x3c
    rcx = t219;

    // 0x1800e62db: shr r14, cl
    r14 = t220;

    // 0x1800e62de: mov rsi, rdx
    rsi = v5562;

    // 0x1800e62e1: xor r14, r8
    r14 = t221;

    // 0x1800e62e4: imul r14, rax
    r14 = t222;

    // 0x1800e62e8: xor r14, rdi
    r14 = t223;

    // 0x1800e62f5: imul rax, r14
    rax = t224;

    // 0x1800e6300: neg rax
    rax = t225;

    // 0x1800e6303: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e6311: imul rax, r14
    rax = t226;

    // 0x1800e631c: neg rax
    rax = t227;

    // 0x1800e631f: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e632d: imul rax, r14
    rax = t228;

    // 0x1800e6338: neg rax
    rax = t229;

    // 0x1800e633b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e6349: imul rax, r14
    rax = t230;

    // 0x1800e6357: xor r8, rdi
    r8 = t231;

    // 0x1800e635a: xor r8, rax
    r8 = t232;

    // 0x1800e6367: imul rax, r14
    rax = t233;

    // 0x1800e6372: sub r9, rax
    r9 = t234;

    // 0x1800e6375: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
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
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001feebf = t256;
    *(uint8_t*)0x7fff001feebe = t257;
    *(uint8_t*)0x7fff001feebd = t258;
    *(uint8_t*)0x7fff001feebc = t259;
    *(uint8_t*)0x7fff001feebb = t260;
    *(uint8_t*)0x7fff001feeba = t261;
    *(uint8_t*)0x7fff001feeb9 = t262;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t263;
    *(uint8_t*)0x7fff001feec6 = t264;
    *(uint8_t*)0x7fff001feec5 = t265;
    *(uint8_t*)0x7fff001feec4 = t266;
    *(uint8_t*)0x7fff001feec3 = t267;
    *(uint8_t*)0x7fff001feec2 = t268;
    *(uint8_t*)0x7fff001feec1 = t269;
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
    *(uint8_t*)0x7fff001feee7 = t270;
    *(uint8_t*)0x7fff001feee6 = t271;
    *(uint8_t*)0x7fff001feee5 = t272;
    *(uint8_t*)0x7fff001feee4 = t273;
    *(uint8_t*)0x7fff001feee3 = t274;
    *(uint8_t*)0x7fff001feee2 = t275;
    *(uint8_t*)0x7fff001feee1 = t276;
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
    *(uint8_t*)0x7fff001feeff = t277;
    *(uint8_t*)0x7fff001feefe = t278;
    *(uint8_t*)0x7fff001feefd = t279;
    *(uint8_t*)0x7fff001feefc = t280;
    *(uint8_t*)0x7fff001feefb = t281;
    *(uint8_t*)0x7fff001feefa = t282;
    *(uint8_t*)0x7fff001feef9 = t283;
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
    *(uint8_t*)0x7fff001fef0f = t284;
    *(uint8_t*)0x7fff001fef0e = t285;
    *(uint8_t*)0x7fff001fef0d = t286;
    *(uint8_t*)0x7fff001fef0c = t287;
    *(uint8_t*)0x7fff001fef0b = t288;
    *(uint8_t*)0x7fff001fef0a = t289;
    *(uint8_t*)0x7fff001fef09 = t290;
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
    *(uint8_t*)0x7fff001fef37 = t291;
    *(uint8_t*)0x7fff001fef36 = t292;
    *(uint8_t*)0x7fff001fef35 = t293;
    *(uint8_t*)0x7fff001fef34 = t294;
    *(uint8_t*)0x7fff001fef33 = t295;
    *(uint8_t*)0x7fff001fef32 = t296;
    *(uint8_t*)0x7fff001fef31 = t297;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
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
    *(uint8_t*)0x7fff001fef7f = t305;
    *(uint8_t*)0x7fff001fef7e = t306;
    *(uint8_t*)0x7fff001fef7d = t307;
    *(uint8_t*)0x7fff001fef7c = t308;
    *(uint8_t*)0x7fff001fef7b = t309;
    *(uint8_t*)0x7fff001fef7a = t310;
    *(uint8_t*)0x7fff001fef79 = t311;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t312;
    *(uint8_t*)0x7fff001fefbe = t313;
    *(uint8_t*)0x7fff001fefbd = t314;
    *(uint8_t*)0x7fff001fefbc = t315;
    *(uint8_t*)0x7fff001fefbb = t316;
    *(uint8_t*)0x7fff001fefba = t317;
    *(uint8_t*)0x7fff001fefb9 = t318;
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

    // 0x1803ca0a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018994e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018995f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810ecb6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810eccb1: cmp r10, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x1810eccbc: and ecx, edi
    *(bytes<0>*)<sym> = t320;

    // 0x1810eccbe: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001feda7 = t321;
    *(uint8_t*)0x7fff001feda6 = t322;
    *(uint8_t*)0x7fff001feda5 = t323;
    *(uint8_t*)0x7fff001feda4 = t324;
    *(uint8_t*)0x7fff001feda3 = t325;
    *(uint8_t*)0x7fff001feda2 = t326;
    *(uint8_t*)0x7fff001feda1 = t327;
    *(uint64_t*)0x7fff001feda0 = v3140;

    // 0x1810eccd2: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xfdf5e005684cf4f1;

    // 0x1810eccd9: mov qword ptr [rsp + 8], rsi
    *(uint64_t*)0x7fff001feda8 = v3179;

    // 0x1810eccea: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xfdf5e005684cf4f2;

    // 0x1810ecd1f: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3253;

    // 0x1810ece30: mov qword ptr [rsp + 0x60], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3564;

    // 0x1810ece3f: mov qword ptr [rsp + 0x88], r11
    *(uint8_t*)0x7fff001fee2f = t328;
    *(uint8_t*)0x7fff001fee2e = t329;
    *(uint8_t*)0x7fff001fee2d = t330;
    *(uint8_t*)0x7fff001fee2c = t331;
    *(uint8_t*)0x7fff001fee2b = t332;
    *(uint8_t*)0x7fff001fee2a = t333;
    *(uint8_t*)0x7fff001fee29 = t334;
    *(uint64_t*)0x7fff001fee28 = v3593;

    // 0x1810ece6b: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xb41e37338c3f93a2;

    // 0x1810ecf4a: mov qword ptr [rsp + 0x70], r11
    *(uint8_t*)0x7fff001fee17 = t335;
    *(uint8_t*)0x7fff001fee16 = t336;
    *(uint8_t*)0x7fff001fee15 = t337;
    *(uint8_t*)0x7fff001fee14 = t338;
    *(uint8_t*)0x7fff001fee13 = t339;
    *(uint8_t*)0x7fff001fee12 = t340;
    *(uint8_t*)0x7fff001fee11 = t341;
    *(uint64_t*)0x7fff001fee10 = v3709;

    // 0x1810ecf80: cmp r8, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x1810ecfae: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1810ecfc7: mov qword ptr [rsp + 0x78], r8
    *(uint8_t*)0x7fff001fee1f = t343;
    *(uint8_t*)0x7fff001fee1e = t344;
    *(uint8_t*)0x7fff001fee1d = t345;
    *(uint8_t*)0x7fff001fee1c = t346;
    *(uint8_t*)0x7fff001fee1b = t347;
    *(uint8_t*)0x7fff001fee1a = t348;
    *(uint8_t*)0x7fff001fee19 = t349;
    *(uint64_t*)0x7fff001fee18 = v4051;

    // 0x1810ecfd5: mov qword ptr [rsp + 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3877;

    // 0x1810ecfee: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4108;

    // 0x1810ecff6: mov qword ptr [rsp + 0x58], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3987;

    // 0x1810ed007: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x70ed362f96345ddb;

    // 0x1810ed00d: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4155;

    // 0x1810ed01c: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x70ed362f96345ddc;

    // 0x1810ed097: mov qword ptr [rsp + 0x20], r15
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v2798;

    // 0x1810ed0ef: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4405;

    // 0x1810ed135: cmp r9, rax
    *(bytes<0>*)<sym> = t357;

    // 0x1810ed152: mov qword ptr [rsp + 0x28], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4529;

    // 0x1810ed15d: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4549;

    // 0x1810ed17b: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4599;

    // 0x1810ed1b5: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fedbf = 0x9c;
    *(uint8_t*)0x7fff001fedbe = 0x66;
    *(uint8_t*)0x7fff001fedbd = 0xe;
    *(uint8_t*)0x7fff001fedbc = 0x5;
    *(uint8_t*)0x7fff001fedbb = 0xfb;
    *(uint8_t*)0x7fff001fedba = 0x5e;
    *(uint8_t*)0x7fff001fedb9 = 0x26;
    *(uint64_t*)0x7fff001fedb8 = v4644;

    // 0x1810ed1c6: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fedd7 = t358;
    *(uint8_t*)0x7fff001fedd6 = t359;
    *(uint8_t*)0x7fff001fedd5 = t360;
    *(uint8_t*)0x7fff001fedd4 = t361;
    *(uint8_t*)0x7fff001fedd3 = t362;
    *(uint8_t*)0x7fff001fedd2 = t363;
    *(uint8_t*)0x7fff001fedd1 = t364;
    *(uint64_t*)0x7fff001fedd0 = v4666;

    // 0x1810ed2ac: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v4911;

    // 0x1810ed2bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v4911;

    // 0x1810ed2d1: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t372;
    *(uint8_t*)0x7fff001feebe = t373;
    *(uint8_t*)0x7fff001feebd = t374;
    *(uint8_t*)0x7fff001feebc = t375;
    *(uint8_t*)0x7fff001feebb = t376;
    *(uint8_t*)0x7fff001feeba = t377;
    *(uint8_t*)0x7fff001feeb9 = t378;
    *(uint64_t*)0x7fff001feeb8 = v4966;

    // 0x1810ed30a: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t379;
    *(uint8_t*)0x7fff001feec6 = t380;
    *(uint8_t*)0x7fff001feec5 = t381;
    *(uint8_t*)0x7fff001feec4 = t382;
    *(uint8_t*)0x7fff001feec3 = t383;
    *(uint8_t*)0x7fff001feec2 = t384;
    *(uint8_t*)0x7fff001feec1 = t385;
    *(uint64_t*)0x7fff001feec0 = v5031;

    // 0x1810ed317: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t386;
    *(uint8_t*)0x7fff001feefe = t387;
    *(uint8_t*)0x7fff001feefd = t388;
    *(uint8_t*)0x7fff001feefc = t389;
    *(uint8_t*)0x7fff001feefb = t390;
    *(uint8_t*)0x7fff001feefa = t391;
    *(uint8_t*)0x7fff001feef9 = t392;
    *(uint64_t*)0x7fff001feef8 = v5050;

    // 0x1810ed348: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
    *(uint64_t*)0x7fff001fef30 = v5081;

    // 0x1810ed374: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5112;

    // 0x1810ed3b3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5163;

    // 0x1810ed431: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5304;

    // 0x1810ed461: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5355;

    // 0x180404704: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x180404709;

    // 0x180404711: call 0x1800e62ae
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x180404716;

    // 0x1800e62ae: push r15
    *(uint8_t*)0x7fff001feff7 = t400;
    *(uint8_t*)0x7fff001feff6 = t401;
    *(uint8_t*)0x7fff001feff5 = t402;
    *(uint8_t*)0x7fff001feff4 = t403;
    *(uint8_t*)0x7fff001feff3 = t404;
    *(uint8_t*)0x7fff001feff2 = t405;
    *(uint8_t*)0x7fff001feff1 = t406;
    *(uint64_t*)0x7fff001feff0 = v5568;

    // 0x1800e62b0: push r14
    *(uint8_t*)0x7fff001fefef = t407;
    *(uint8_t*)0x7fff001fefee = t408;
    *(uint8_t*)0x7fff001fefed = t409;
    *(uint8_t*)0x7fff001fefec = t410;
    *(uint8_t*)0x7fff001fefeb = t411;
    *(uint8_t*)0x7fff001fefea = t412;
    *(uint8_t*)0x7fff001fefe9 = t413;
    *(uint64_t*)0x7fff001fefe8 = v5572;

    // 0x1800e62b2: push rsi
    *(uint8_t*)0x7fff001fefe7 = t414;
    *(uint8_t*)0x7fff001fefe6 = t415;
    *(uint8_t*)0x7fff001fefe5 = t416;
    *(uint8_t*)0x7fff001fefe4 = t417;
    *(uint8_t*)0x7fff001fefe3 = t418;
    *(uint8_t*)0x7fff001fefe2 = t419;
    *(uint8_t*)0x7fff001fefe1 = t420;
    *(uint64_t*)0x7fff001fefe0 = v5588;

    // 0x1800e62b3: push rdi
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v5546;

    // 0x1800e62b4: push rbx
    *(uint8_t*)0x7fff001fefd7 = t428;
    *(uint8_t*)0x7fff001fefd6 = t429;
    *(uint8_t*)0x7fff001fefd5 = t430;
    *(uint8_t*)0x7fff001fefd4 = t431;
    *(uint8_t*)0x7fff001fefd3 = t432;
    *(uint8_t*)0x7fff001fefd2 = t433;
    *(uint8_t*)0x7fff001fefd1 = t434;
    *(uint64_t*)0x7fff001fefd0 = v5580;

    // 0x1800e6375: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x63;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e6378;

    // 0xf745ba03f6a14568: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t435;
    *(uint8_t*)0x941fcf64ebd08efd = t435;

    // 0xf745ba03f6a1456a: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t436;
    *(uint8_t*)0x941fcf64ebd08efd = t436;

    // 0xf745ba03f6a1456c: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t437;
    *(uint8_t*)0x941fcf64ebd08efd = t437;

    // 0xf745ba03f6a1456e: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t438;
    *(uint8_t*)0x941fcf64ebd08efd = t438;

    // 0xf745ba03f6a14570: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t439;
    *(uint8_t*)0x941fcf64ebd08efd = t439;

    // 0xf745ba03f6a14572: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t440;
    *(uint8_t*)0x941fcf64ebd08efd = t440;

    // 0xf745ba03f6a14574: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t441;
    *(uint8_t*)0x941fcf64ebd08efd = t441;

    // 0xf745ba03f6a14576: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t442;
    *(uint8_t*)0x941fcf64ebd08efd = t442;

    // 0xf745ba03f6a14578: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t443;
    *(uint8_t*)0x941fcf64ebd08efd = t443;

    // 0xf745ba03f6a1457a: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t444;
    *(uint8_t*)0x941fcf64ebd08efd = t444;

    // 0xf745ba03f6a1457c: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t445;
    *(uint8_t*)0x941fcf64ebd08efd = t445;

    // 0xf745ba03f6a1457e: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t446;
    *(uint8_t*)0x941fcf64ebd08efd = t446;

    // 0xf745ba03f6a14580: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t447;
    *(uint8_t*)0x941fcf64ebd08efd = t447;

    // 0xf745ba03f6a14582: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t448;
    *(uint8_t*)0x941fcf64ebd08efd = t448;

    // 0xf745ba03f6a14584: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t449;
    *(uint8_t*)0x941fcf64ebd08efd = t449;

    // 0xf745ba03f6a14586: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t450;
    *(uint8_t*)0x941fcf64ebd08efd = t450;

    // 0xf745ba03f6a14588: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t451;
    *(uint8_t*)0x941fcf64ebd08efd = t451;

    // 0xf745ba03f6a1458a: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t452;
    *(uint8_t*)0x941fcf64ebd08efd = t452;

    // 0xf745ba03f6a1458c: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t453;
    *(uint8_t*)0x941fcf64ebd08efd = t453;

    // 0xf745ba03f6a1458e: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t454;
    *(uint8_t*)0x941fcf64ebd08efd = t454;

    // 0xf745ba03f6a14590: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t455;
    *(uint8_t*)0x941fcf64ebd08efd = t455;

    // 0xf745ba03f6a14592: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t456;
    *(uint8_t*)0x941fcf64ebd08efd = t456;

    // 0xf745ba03f6a14594: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t457;
    *(uint8_t*)0x941fcf64ebd08efd = t457;

    // 0xf745ba03f6a14596: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t458;
    *(uint8_t*)0x941fcf64ebd08efd = t458;

    // 0xf745ba03f6a14598: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t459;
    *(uint8_t*)0x941fcf64ebd08efd = t459;

    // 0xf745ba03f6a1459a: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t460;
    *(uint8_t*)0x941fcf64ebd08efd = t460;

    // 0xf745ba03f6a1459c: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t461;
    *(uint8_t*)0x941fcf64ebd08efd = t461;

    // 0xf745ba03f6a1459e: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t462;
    *(uint8_t*)0x941fcf64ebd08efd = t462;

    // 0xf745ba03f6a145a0: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t463;
    *(uint8_t*)0x941fcf64ebd08efd = t463;

    // 0xf745ba03f6a145a2: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t464;
    *(uint8_t*)0x941fcf64ebd08efd = t464;

    // 0xf745ba03f6a145a4: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t465;
    *(uint8_t*)0x941fcf64ebd08efd = t465;

    // 0xf745ba03f6a145a6: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t466;
    *(uint8_t*)0x941fcf64ebd08efd = t466;

    // 0xf745ba03f6a145a8: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t467;
    *(uint8_t*)0x941fcf64ebd08efd = t467;

    // 0xf745ba03f6a145aa: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t468;
    *(uint8_t*)0x941fcf64ebd08efd = t468;

    // 0xf745ba03f6a145ac: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t469;
    *(uint8_t*)0x941fcf64ebd08efd = t469;

    // 0xf745ba03f6a145ae: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t470;
    *(uint8_t*)0x941fcf64ebd08efd = t470;

    // 0xf745ba03f6a145b0: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t471;
    *(uint8_t*)0x941fcf64ebd08efd = t471;

    // 0xf745ba03f6a145b2: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t472;
    *(uint8_t*)0x941fcf64ebd08efd = t472;

    // 0xf745ba03f6a145b4: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t473;
    *(uint8_t*)0x941fcf64ebd08efd = t473;

    // 0xf745ba03f6a145b6: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t474;
    *(uint8_t*)0x941fcf64ebd08efd = t474;

    // 0xf745ba03f6a145b8: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t475;
    *(uint8_t*)0x941fcf64ebd08efd = t475;

    // 0xf745ba03f6a145ba: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t476;
    *(uint8_t*)0x941fcf64ebd08efd = t476;

    // 0xf745ba03f6a145bc: add byte ptr [rax], al
    *(uint8_t*)0x941fcf64ebd08efd = t477;
    *(uint8_t*)0x941fcf64ebd08efd = t477;
```
