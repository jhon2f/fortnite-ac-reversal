# Devirtualized pseudocode — chain driver_140458306

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140458306` |
| seed | `0xcdcf07a4fd8f2665` |
| insns_emulated | `3299` |
| expected_insns | `631` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42872164ab55a451` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 614 |
| raw mem_writes | 6102 |
| stmts after lifting | 1588 |
| constant-only writes before fold | 839 |
| constant-only writes after fold  | 839 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 336 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x42872164ab558ff5
   rcx = 0x600000000400
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42872164ab55a453
```

## CSE common sub-expressions

```
    t1 = (v3158 ^ v3156)
    t2 = (v3160 * v3156)
    t3 = (v3171 >> 0x3c)
    t4 = (v3180 >> 0x20)
    t5 = (v3182 >> (zext<64>(extract<7:0>(v3173)) & 0x3f))
    t6 = (v3189 ^ v3167)
    t7 = (v3216 * v3156)
    t8 = (v3229 ^ v3227)
    t9 = (v3231 * v3227)
   t10 = (v3242 >> 0x3c)
   t11 = (v3251 >> 0x20)
   t12 = (v3253 >> (zext<64>(extract<7:0>(v3244)) & 0x3f))
   t13 = (v3260 ^ v3238)
   t14 = (v3267 * v3227)
   t15 = (v3223 ^ v3274)
   t16 = (v3285 + v3278)
   t17 = (v3297 ^ v3295)
   t18 = (v3299 * v3295)
   t19 = (v3310 >> 0x3c)
   t20 = (v3319 >> 0x20)
   t21 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t22 = (v3328 ^ v3306)
   t23 = (v3335 * v3295)
   t24 = (v3342 ^ v3274)
   t25 = (v3355 ^ v3353)
   t26 = (v3357 * v3353)
   t27 = (v3368 >> 0x3c)
   t28 = (v3377 >> 0x20)
   t29 = (v3379 >> (zext<64>(extract<7:0>(v3370)) & 0x3f))
   t30 = (v3393 ^ v3346)
   t31 = (v3386 ^ v3364)
   t32 = (v3402 * v3353)
   t33 = (v3409 ^ v3274)
   t34 = (v3420 ^ v3413)
   t35 = (v3422 | v3395)
   t36 = concat(0x0, ((v3441 == 1) ? 0x1 : 0x0))
   t37 = (v3131 ^ v3445)
   t38 = (v3447 * v3445)
   t39 = (v3458 >> 0x3c)
   t40 = (v3467 >> 0x20)
   t41 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t42 = (v3476 ^ v3454)
   t43 = (v3483 * v3445)
   t44 = (v3490 ^ v3274)
   t45 = concat(0x0, ((v3516 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3522)
   t47 = (v3523 * v3287)
   t48 = (v3555 ^ v3553)
   t49 = (v3557 * v3553)
   t50 = (v3568 >> 0x3c)
   t51 = (v3577 >> 0x20)
   t52 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t53 = (v3586 ^ v3564)
   t54 = (v3593 * v3553)
   t55 = (v3606 ^ v3604)
   t56 = (v3610 * v3604)
   t57 = (v3621 >> 0x3c)
   t58 = (v3630 >> 0x20)
   t59 = (v3632 >> (zext<64>(extract<7:0>(v3623)) & 0x3f))
   t60 = (v3639 ^ v3617)
   t61 = (v3646 * v3604)
   t62 = (v3653 ^ v3600)
   t63 = (v3664 ^ v3657)
   t64 = (v3675 ^ v3673)
   t65 = (v3677 * v3673)
   t66 = (v3688 >> 0x3c)
   t67 = (v3697 >> 0x20)
   t68 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t69 = (v3706 ^ v3684)
   t70 = (v3713 * v3673)
   t71 = (v3720 ^ v3600)
   t72 = (v3733 ^ v3731)
   t73 = (v3746 * v3731)
   t74 = (v3757 >> 0x3c)
   t75 = (v3766 >> 0x20)
   t76 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t77 = (v3782 ^ v3724)
   t78 = (v3784 | v3666)
   t79 = (v3775 ^ v3753)
   t80 = (v3798 * v3731)
   t81 = (v3805 ^ v3600)
   t82 = (v3816 ^ v3809)
   t83 = (v3858 - v3530)
   t84 = (v3818 | v3791)
   t85 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t86 = (v3608 ^ v3890)
   t87 = (v3892 * v3890)
   t88 = (v3903 >> 0x3c)
   t89 = (v3912 >> 0x20)
   t90 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t91 = zext<?>(v3928)
   t92 = (v3921 ^ v3899)
   t93 = (v3947 * v3890)
   t94 = (v3954 ^ v3600)
   t95 = (v3868 + v3530)
   t96 = (v3984 - v3976)
   t97 = (v3994 + v3986)
   t98 = (v3996 * v3929)
   t99 = (v4004 + v3976)
  t100 = (v4242 - v4027)
  t101 = (v4558 - v4027)
  t102 = (v4560 - v4256)
  t103 = (v4587 + v4568)
  t104 = (v4599 ^ v4597)
  t105 = (v4601 * v4597)
  t106 = (v4612 >> 0x3c)
  t107 = (v4621 >> 0x20)
  t108 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
  t109 = (v4630 ^ v4608)
  t110 = (v4646 ^ v4644)
  t111 = (v4648 * v4644)
  t112 = (v4659 >> 0x3c)
  t113 = (v4668 >> 0x20)
  t114 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
  t115 = (v4637 * v4597)
  t116 = (v4677 ^ v4655)
  t117 = (v4688 * v4644)
  t118 = (v4695 ^ v4684)
  t119 = (v4708 ^ v4706)
  t120 = (v4710 * v4706)
  t121 = (v4721 >> 0x3c)
  t122 = (v4730 >> 0x20)
  t123 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t124 = (v4746 ^ v4699)
  t125 = (v4739 ^ v4717)
  t126 = (v4755 * v4706)
  t127 = (v4762 ^ v4684)
  t128 = (v4773 ^ v4766)
  t129 = (v4775 | v4748)
  t130 = (v4791 ^ v4789)
  t131 = (v4793 * v4789)
  t132 = (v4804 >> 0x3c)
  t133 = (v4813 >> 0x20)
  t134 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
  t135 = (v4822 ^ v4800)
  t136 = (v4829 * v4789)
  t137 = (v4836 ^ v4684)
  t138 = (v4847 ^ v4840)
  t139 = (v4871 + v4027)
  t140 = (v4887 - v4879)
  t141 = (v4849 | v4782)
  t142 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
  t143 = (v4359 ^ v4932)
  t144 = (v4934 * v4932)
  t145 = (v4945 >> 0x3c)
  t146 = (v4954 >> 0x20)
  t147 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
  t148 = zext<?>(v4970)
  t149 = (v4963 ^ v4941)
  t150 = (v4980 * v4932)
  t151 = (v4987 ^ v4684)
  t152 = (v5048 + v4991)
  t153 = (v4991 - v4027)
  t154 = (v5085 - v4256)
  t155 = (v5101 - v4910)
  t156 = (v5117 + v5109)
  t157 = (v4879 + v5020)
  t158 = (v5127 + v4910)
  t159 = (v5143 + v5135)
  t160 = (v5119 * v4978)
  t161 = (v5145 + v5166)
  t162 = (v5233 - v5235)
  t163 = (v5237 * v5254)
  t164 = (v5261 + v5235)
  t165 = (v5297 - v5195)
  t166 = (v5307 + v5299)
  t167 = (v5309 * v5254)
  t168 = (v5319 + v5327)
  t169 = (v5354 * v5254)
  t170 = (v5362 + v5352)
  t171 = (v5385 | v3929)
  t172 = (v5396 * v5387)
  t173 = (v5408 + v5404)
  t174 = (v5404 - v5420)
  t175 = (v5424 + v5432)
  t176 = (v5450 + v5442)
  t177 = (v5473 - v5475)
  t178 = (v5466 | v5485)
  t179 = (v5487 | v5387)
  t180 = (v5501 * v5477)
  t181 = (v5508 + v5475)
  t182 = (v5531 - v5533)
  t183 = (v5543 + v5535)
  t184 = (v5545 * v5254)
  t185 = (v5559 + v5553)
  t186 = (v5610 + v5600)
  t187 = (v5612 * v5485)
  t188 = (v5638 + v5646)
  t189 = (v5669 + v3958)
  t190 = (v5671 * v3929)
  t191 = (v5697 + v5679)
  t192 = (v5724 * v5387)
  t193 = (v5442 - v5462)
  t194 = (v5730 + v5738)
  t195 = (v5740 * v5485)
  t196 = (v5726 + v5683)
  t197 = (v5752 + v5420)
  t198 = (v5768 + v5462)
  t199 = (v5776 + v5748)
  t200 = (v5792 + v5784)
  t201 = (v5794 + v5170)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = (v3494 - v3501)
  t287 = (extract<31:0>(v3520) & extract<31:0>(v3443))
  t288 = extract<63:56>(v3608)
  t289 = extract<55:48>(v3608)
  t290 = extract<47:40>(v3608)
  t291 = extract<39:32>(v3608)
  t292 = extract<31:24>(v3608)
  t293 = extract<23:16>(v3608)
  t294 = extract<15:8>(v3608)
  t295 = (extract<31:0>(v3888) & 0x1)
  t296 = extract<63:56>(v3929)
  t297 = extract<55:48>(v3929)
  t298 = extract<47:40>(v3929)
  t299 = extract<39:32>(v3929)
  t300 = extract<31:24>(v3928)
  t301 = extract<23:16>(v3928)
  t302 = extract<15:8>(v3928)
  t303 = extract<63:56>(v3958)
  t304 = extract<55:48>(v3958)
  t305 = extract<47:40>(v3958)
  t306 = extract<39:32>(v3958)
  t307 = extract<31:24>(v3958)
  t308 = extract<23:16>(v3958)
  t309 = extract<15:8>(v3958)
  t310 = extract<63:56>(v4333)
  t311 = extract<55:48>(v4333)
  t312 = extract<47:40>(v4333)
  t313 = extract<39:32>(v4333)
  t314 = extract<31:24>(v4333)
  t315 = extract<23:16>(v4333)
  t316 = extract<15:8>(v4333)
  t317 = extract<63:56>(v4374)
  t318 = extract<55:48>(v4374)
  t319 = extract<47:40>(v4374)
  t320 = extract<39:32>(v4374)
  t321 = extract<31:24>(v4374)
  t322 = extract<23:16>(v4374)
  t323 = extract<15:8>(v4374)
  t324 = extract<63:56>(v4387)
  t325 = extract<55:48>(v4387)
  t326 = extract<47:40>(v4387)
  t327 = extract<39:32>(v4387)
  t328 = extract<31:24>(v4387)
  t329 = extract<23:16>(v4387)
  t330 = extract<15:8>(v4387)
  t331 = extract<63:56>(v4256)
  t332 = extract<55:48>(v4256)
  t333 = extract<47:40>(v4256)
  t334 = extract<39:32>(v4256)
  t335 = extract<31:24>(v4256)
  t336 = extract<23:16>(v4256)
  t337 = extract<15:8>(v4256)
  t338 = (extract<31:0>(v4930) & 0x1)
  t339 = extract<63:56>(v4978)
  t340 = extract<55:48>(v4978)
  t341 = extract<47:40>(v4978)
  t342 = extract<39:32>(v4978)
  t343 = extract<31:24>(v4970)
  t344 = extract<23:16>(v4970)
  t345 = extract<15:8>(v4970)
  t346 = extract<63:56>(v5170)
  t347 = extract<55:48>(v5170)
  t348 = extract<47:40>(v5170)
  t349 = extract<39:32>(v5170)
  t350 = extract<31:24>(v5170)
  t351 = extract<23:16>(v5170)
  t352 = extract<15:8>(v5170)
  t353 = extract<63:56>(v5178)
  t354 = extract<55:48>(v5178)
  t355 = extract<47:40>(v5178)
  t356 = extract<39:32>(v5178)
  t357 = extract<31:24>(v5178)
  t358 = extract<23:16>(v5178)
  t359 = extract<15:8>(v5178)
  t360 = extract<63:56>(v5265)
  t361 = extract<55:48>(v5265)
  t362 = extract<47:40>(v5265)
  t363 = extract<39:32>(v5265)
  t364 = extract<31:24>(v5265)
  t365 = extract<23:16>(v5265)
  t366 = extract<15:8>(v5265)
  t367 = extract<63:56>(v5331)
  t368 = extract<55:48>(v5331)
  t369 = extract<47:40>(v5331)
  t370 = extract<39:32>(v5331)
  t371 = extract<31:24>(v5331)
  t372 = extract<23:16>(v5331)
  t373 = extract<15:8>(v5331)
  t374 = extract<63:56>(v5366)
  t375 = extract<55:48>(v5366)
  t376 = extract<47:40>(v5366)
  t377 = extract<39:32>(v5366)
  t378 = extract<31:24>(v5366)
  t379 = extract<23:16>(v5366)
  t380 = extract<15:8>(v5366)
  t381 = extract<63:56>(v5512)
  t382 = extract<55:48>(v5512)
  t383 = extract<47:40>(v5512)
  t384 = extract<39:32>(v5512)
  t385 = extract<31:24>(v5512)
  t386 = extract<23:16>(v5512)
  t387 = extract<15:8>(v5512)
  t388 = extract<63:56>(v5567)
  t389 = extract<55:48>(v5567)
  t390 = extract<47:40>(v5567)
  t391 = extract<39:32>(v5567)
  t392 = extract<31:24>(v5567)
  t393 = extract<23:16>(v5567)
  t394 = extract<15:8>(v5567)
  t395 = extract<63:56>(v5650)
  t396 = extract<55:48>(v5650)
  t397 = extract<47:40>(v5650)
  t398 = extract<39:32>(v5650)
  t399 = extract<31:24>(v5650)
  t400 = extract<23:16>(v5650)
  t401 = extract<15:8>(v5650)
  t402 = extract<63:56>(v5705)
  t403 = extract<55:48>(v5705)
  t404 = extract<47:40>(v5705)
  t405 = extract<39:32>(v5705)
  t406 = extract<31:24>(v5705)
  t407 = extract<23:16>(v5705)
  t408 = extract<15:8>(v5705)
  t409 = extract<7:0>(v5868)
  t410 = (0x2 * extract<7:0>(v5868))
  t411 = (0x3 * extract<7:0>(v5868))
  t412 = (0x4 * extract<7:0>(v5868))
  t413 = (0x5 * extract<7:0>(v5868))
  t414 = (0x6 * extract<7:0>(v5868))
  t415 = (0x7 * extract<7:0>(v5868))
  t416 = (0x8 * extract<7:0>(v5868))
  t417 = (0x9 * extract<7:0>(v5868))
  t418 = (0xa * extract<7:0>(v5868))
  t419 = (0xb * extract<7:0>(v5868))
  t420 = (0xc * extract<7:0>(v5868))
  t421 = (0xd * extract<7:0>(v5868))
  t422 = (0xe * extract<7:0>(v5868))
  t423 = (0xf * extract<7:0>(v5868))
  t424 = (0x10 * extract<7:0>(v5868))
  t425 = (0x11 * extract<7:0>(v5868))
  t426 = (0x12 * extract<7:0>(v5868))
  t427 = (0x13 * extract<7:0>(v5868))
  t428 = (0x14 * extract<7:0>(v5868))
  t429 = (0x15 * extract<7:0>(v5868))
  t430 = (0x16 * extract<7:0>(v5868))
  t431 = (0x17 * extract<7:0>(v5868))
  t432 = (0x18 * extract<7:0>(v5868))
  t433 = (0x19 * extract<7:0>(v5868))
  t434 = (0x1a * extract<7:0>(v5868))
  t435 = (0x1b * extract<7:0>(v5868))
  t436 = (0x1c * extract<7:0>(v5868))
  t437 = (0x1d * extract<7:0>(v5868))
  t438 = (0x1e * extract<7:0>(v5868))
  t439 = (0x1f * extract<7:0>(v5868))
  t440 = (0x20 * extract<7:0>(v5868))
  t441 = (0x21 * extract<7:0>(v5868))
  t442 = (0x22 * extract<7:0>(v5868))
  t443 = (0x23 * extract<7:0>(v5868))
  t444 = (0x24 * extract<7:0>(v5868))
  t445 = (0x25 * extract<7:0>(v5868))
  t446 = (0x26 * extract<7:0>(v5868))
  t447 = (0x27 * extract<7:0>(v5868))
  t448 = (0x28 * extract<7:0>(v5868))
  t449 = (0x29 * extract<7:0>(v5868))
  t450 = (0x2a * extract<7:0>(v5868))
  t451 = (0x2b * extract<7:0>(v5868))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a6fd3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140eb627d: mov rbp, rsp
    rbp = v2783;

    // 0x140eb6287: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140eb628f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140eb6297: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140eb62ee: imul rcx, rdi
    rcx = v2884;

    // 0x140eb6303: mov rdi, rdx
    rdi = v2807;

    // 0x140eb6306: mov r15, rdx
    r15 = v2807;

    // 0x140eb6317: mov rax, rdi
    rax = v2920;

    // 0x140eb631d: mov rcx, rax
    rcx = v2931;

    // 0x140eb6338: mov rax, rsi
    rax = v2909;

    // 0x140eb6343: add rax, rcx
    rax = v2936;

    // 0x140eb6352: lea rsi, [rax + rcx]
    rsi = v2992;

    // 0x140eb6363: add rcx, rcx
    rcx = v3006;

    // 0x140eb6366: mov r9, rsi
    r9 = v3002;

    // 0x140eb6369: sub rsi, rcx
    rsi = v3002;

    // 0x140eb636f: mov r8, rax
    r8 = v2984;

    // 0x140eb6379: mov rcx, rax
    rcx = v2984;

    // 0x140eb639f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140eb63bf: mov r9, rax
    r9 = v3131;

    // 0x140eb63c2: xor r9, rdx
    r9 = t1;

    // 0x140eb63c5: imul r9, rdx
    r9 = t2;

    // 0x140eb63c9: mov rcx, r9
    rcx = v3167;

    // 0x140eb63cc: shr rcx, 0x3c
    rcx = t3;

    // 0x140eb63d0: mov rdi, r9
    rdi = v3167;

    // 0x140eb63d3: shr rdi, 0x20
    rdi = t4;

    // 0x140eb63d7: shr rdi, cl
    rdi = t5;

    // 0x140eb63dd: mov r13, r8
    r13 = v3196;

    // 0x140eb63e7: xor rdi, r9
    rdi = t6;

    // 0x140eb63ea: imul rdi, rdx
    rdi = t7;

    // 0x140eb63f8: mov r9, rax
    r9 = v3131;

    // 0x140eb63fb: xor r9, rdx
    r9 = t8;

    // 0x140eb63fe: imul r9, rdx
    r9 = t9;

    // 0x140eb6402: mov rcx, r9
    rcx = v3238;

    // 0x140eb6405: shr rcx, 0x3c
    rcx = t10;

    // 0x140eb6409: mov rsi, r9
    rsi = v3238;

    // 0x140eb640c: shr rsi, 0x20
    rsi = t11;

    // 0x140eb6410: shr rsi, cl
    rsi = t12;

    // 0x140eb6413: xor rsi, r9
    rsi = t13;

    // 0x140eb6416: imul rsi, rdx
    rsi = t14;

    // 0x140eb641a: xor rdi, rsi
    rdi = t15;

    // 0x140eb6427: add rdx, rdi
    rdx = t16;

    // 0x140eb6434: mov r10, rax
    r10 = v3131;

    // 0x140eb6437: xor r10, r9
    r10 = t17;

    // 0x140eb643a: imul r10, r9
    r10 = t18;

    // 0x140eb643e: mov rcx, r10
    rcx = v3306;

    // 0x140eb6441: shr rcx, 0x3c
    rcx = t19;

    // 0x140eb6445: mov rdi, r10
    rdi = v3306;

    // 0x140eb6448: shr rdi, 0x20
    rdi = t20;

    // 0x140eb644c: shr rdi, cl
    rdi = t21;

    // 0x140eb644f: xor rdi, r10
    rdi = t22;

    // 0x140eb6452: imul rdi, r9
    rdi = t23;

    // 0x140eb6456: xor rdi, rsi
    rdi = t24;

    // 0x140eb6463: mov r10, rax
    r10 = v3131;

    // 0x140eb6466: xor r10, r9
    r10 = t25;

    // 0x140eb6469: imul r10, r9
    r10 = t26;

    // 0x140eb646d: mov rcx, r10
    rcx = v3364;

    // 0x140eb6470: shr rcx, 0x3c
    rcx = t27;

    // 0x140eb6474: mov r11, r10
    r11 = v3364;

    // 0x140eb6477: shr r11, 0x20
    r11 = t28;

    // 0x140eb647b: shr r11, cl
    r11 = t29;

    // 0x140eb6488: xor rcx, rdi
    rcx = t30;

    // 0x140eb648b: xor r11, r10
    r11 = t31;

    // 0x140eb648e: imul r11, r9
    r11 = t32;

    // 0x140eb6492: xor r11, rsi
    r11 = t33;

    // 0x140eb649f: xor r9, r11
    r9 = t34;

    // 0x140eb64a4: or r9, rcx
    r9 = t35;

    // 0x140eb64a7: sete dil
    rdi = t36;

    // 0x140eb64b5: xor rax, r9
    rax = t37;

    // 0x140eb64b8: imul rax, r9
    rax = t38;

    // 0x140eb64bc: mov rcx, rax
    rcx = v3454;

    // 0x140eb64bf: shr rcx, 0x3c
    rcx = t39;

    // 0x140eb64c3: mov r10, rax
    r10 = v3454;

    // 0x140eb64c6: shr r10, 0x20
    r10 = t40;

    // 0x140eb64ca: shr r10, cl
    r10 = t41;

    // 0x140eb64cd: xor r10, rax
    r10 = t42;

    // 0x140eb64d0: imul r10, r9
    r10 = t43;

    // 0x140eb64d4: xor r10, rsi
    r10 = t44;

    // 0x140eb64e6: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140eb64eb: sete al
    rax = t45;

    // 0x140eb64ee: and eax, edi
    rax = t46;

    // 0x140eb64f0: imul rax, rdx
    rax = t47;

    // 0x140eb6512: mov r9, r10
    r9 = v3518;

    // 0x140eb6515: xor r9, rdi
    r9 = t48;

    // 0x140eb6518: imul r9, rdi
    r9 = t49;

    // 0x140eb651c: mov rcx, r9
    rcx = v3564;

    // 0x140eb651f: shr rcx, 0x3c
    rcx = t50;

    // 0x140eb6523: mov rsi, r9
    rsi = v3564;

    // 0x140eb6526: shr rsi, 0x20
    rsi = t51;

    // 0x140eb652a: shr rsi, cl
    rsi = t52;

    // 0x140eb652d: xor rsi, r9
    rsi = t53;

    // 0x140eb6530: imul rsi, rdi
    rsi = t54;

    // 0x140eb653e: mov r9, r10
    r9 = v3518;

    // 0x140eb6541: mov rdx, r10
    rdx = v3518;

    // 0x140eb6544: xor r9, rdi
    r9 = t55;

    // 0x140eb6547: imul r9, rdi
    r9 = t56;

    // 0x140eb654b: mov rcx, r9
    rcx = v3617;

    // 0x140eb654e: shr rcx, 0x3c
    rcx = t57;

    // 0x140eb6552: mov r10, r9
    r10 = v3617;

    // 0x140eb6555: shr r10, 0x20
    r10 = t58;

    // 0x140eb6559: shr r10, cl
    r10 = t59;

    // 0x140eb655c: xor r10, r9
    r10 = t60;

    // 0x140eb655f: imul r10, rdi
    r10 = t61;

    // 0x140eb6563: xor r10, rsi
    r10 = t62;

    // 0x140eb6570: xor rdi, r10
    rdi = t63;

    // 0x140eb657d: mov r11, rdx
    r11 = v3608;

    // 0x140eb6580: xor r11, r10
    r11 = t64;

    // 0x140eb6583: imul r11, r10
    r11 = t65;

    // 0x140eb6587: mov rcx, r11
    rcx = v3684;

    // 0x140eb658a: shr rcx, 0x3c
    rcx = t66;

    // 0x140eb658e: mov r9, r11
    r9 = v3684;

    // 0x140eb6591: shr r9, 0x20
    r9 = t67;

    // 0x140eb6595: shr r9, cl
    r9 = t68;

    // 0x140eb6598: xor r9, r11
    r9 = t69;

    // 0x140eb659b: imul r9, r10
    r9 = t70;

    // 0x140eb659f: xor r9, rsi
    r9 = t71;

    // 0x140eb65ac: mov r11, rdx
    r11 = v3608;

    // 0x140eb65b6: xor r11, r10
    r11 = t72;

    // 0x140eb65b9: imul r11, r10
    r11 = t73;

    // 0x140eb65bd: mov rcx, r11
    rcx = v3753;

    // 0x140eb65c0: shr rcx, 0x3c
    rcx = t74;

    // 0x140eb65c4: mov rbx, r11
    rbx = v3753;

    // 0x140eb65c7: shr rbx, 0x20
    rbx = t75;

    // 0x140eb65cb: shr rbx, cl
    rbx = t76;

    // 0x140eb65d8: xor rcx, r9
    rcx = t77;

    // 0x140eb65db: or rcx, rdi
    rcx = t78;

    // 0x140eb65de: xor rbx, r11
    rbx = t79;

    // 0x140eb65e1: imul rbx, r10
    rbx = t80;

    // 0x140eb65e5: xor rbx, rsi
    rbx = t81;

    // 0x140eb65f2: xor r9, rbx
    r9 = t82;

    // 0x140eb65f5: mov r11, r14
    r11 = v2809;

    // 0x140eb6613: sub rdi, rax
    rdi = t83;

    // 0x140eb6616: imul rdi, r10
    rdi = v3860;

    // 0x140eb661d: or r9, rcx
    r9 = t84;

    // 0x140eb6620: sete r10b
    r10 = t85;

    // 0x140eb6624: mov rbx, r10
    rbx = v3886;

    // 0x140eb6631: xor rdx, r9
    rdx = t86;

    // 0x140eb6634: imul rdx, r9
    rdx = t87;

    // 0x140eb6638: mov rcx, rdx
    rcx = v3899;

    // 0x140eb663b: shr rcx, 0x3c
    rcx = t88;

    // 0x140eb663f: mov r14, rdx
    r14 = v3899;

    // 0x140eb6642: shr r14, 0x20
    r14 = t89;

    // 0x140eb6646: shr r14, cl
    r14 = t90;

    // 0x140eb6649: and ebx, r8d
    rbx = t91;

    // 0x140eb6650: xor r14, rdx
    r14 = t92;

    // 0x140eb6653: imul r14, r9
    r14 = t93;

    // 0x140eb6657: xor r14, rsi
    r14 = t94;

    // 0x140eb6661: add rdi, rax
    rdi = t95;

    // 0x140eb6664: mov rax, r14
    rax = v3958;

    // 0x140eb6667: sub rax, rdi
    rax = t96;

    // 0x140eb6674: add r14, rax
    r14 = t97;

    // 0x140eb6677: imul r14, rbx
    r14 = t98;

    // 0x140eb668d: add r14, rdi
    r14 = t99;

    // 0x140eb669a: mov r9, r15
    r9 = v2918;

    // 0x140eb669d: xor r9, rdi
    r9 = v4035;

    // 0x140eb66a4: mov rcx, r9
    rcx = v4046;

    // 0x140eb66ab: mov rsi, r9
    rsi = v4046;

    // 0x140eb66bf: mov rbx, r15
    rbx = v2918;

    // 0x140eb66c2: xor rbx, r10
    rbx = v4075;

    // 0x140eb66c9: mov rcx, rbx
    rcx = v4086;

    // 0x140eb66d0: mov rdx, rbx
    rdx = v4086;

    // 0x140eb6702: mov r9, r15
    r9 = v2918;

    // 0x140eb6705: xor r9, rsi
    r9 = v4153;

    // 0x140eb670c: mov rcx, r9
    rcx = v4164;

    // 0x140eb6713: mov r10, r9
    r10 = v4164;

    // 0x140eb674b: sub r8, r14
    r8 = t100;

    // 0x140eb674e: imul r8, rsi
    r8 = v4244;

    // 0x140eb6752: mov r12, r8
    r12 = v4252;

    // 0x140eb6765: mov rdi, r15
    rdi = v2918;

    // 0x140eb676c: xor rdi, rsi
    rdi = v4267;

    // 0x140eb6773: mov rcx, rdi
    rcx = v4289;

    // 0x140eb677a: mov r9, rdi
    r9 = v4289;

    // 0x140eb6784: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x140eb6788: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x140eb678f: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x140eb679f: mov r10, qword ptr [rcx + 0x88]
    r10 = v2058;

    // 0x140eb67a6: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x140eb67b4: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x140eb67c2: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x140eb67d0: mov r8, qword ptr [rcx + 0x198]
    r8 = v2729;

    // 0x140eb67e5: mov r8, qword ptr [rbp - 0x18]
    r8 = v2892;

    // 0x140eb6813: mov r9, rcx
    r9 = v4469;

    // 0x140eb6824: mov rsi, r15
    rsi = v2918;

    // 0x140eb6827: xor rsi, rax
    rsi = v4489;

    // 0x140eb682e: mov rcx, rsi
    rcx = v4500;

    // 0x140eb6835: mov rdi, rsi
    rdi = v4500;

    // 0x140eb684d: mov rax, rdi
    rax = v4540;

    // 0x140eb6850: sub rax, r14
    rax = t101;

    // 0x140eb6853: sub rax, r12
    rax = t102;

    // 0x140eb6864: add r15, rax
    r15 = t103;

    // 0x140eb6871: mov rsi, r10
    rsi = v4359;

    // 0x140eb6874: xor rsi, rax
    rsi = t104;

    // 0x140eb6877: imul rsi, rax
    rsi = t105;

    // 0x140eb687b: mov rcx, rsi
    rcx = v4608;

    // 0x140eb687e: shr rcx, 0x3c
    rcx = t106;

    // 0x140eb6882: mov rdx, rsi
    rdx = v4608;

    // 0x140eb6885: shr rdx, 0x20
    rdx = t107;

    // 0x140eb6889: shr rdx, cl
    rdx = t108;

    // 0x140eb688c: xor rdx, rsi
    rdx = t109;

    // 0x140eb6899: mov r8, r10
    r8 = v4359;

    // 0x140eb689c: xor r8, rdi
    r8 = t110;

    // 0x140eb689f: imul r8, rdi
    r8 = t111;

    // 0x140eb68a3: mov rcx, r8
    rcx = v4655;

    // 0x140eb68a6: shr rcx, 0x3c
    rcx = t112;

    // 0x140eb68aa: mov rsi, r8
    rsi = v4655;

    // 0x140eb68ad: shr rsi, 0x20
    rsi = t113;

    // 0x140eb68b1: shr rsi, cl
    rsi = t114;

    // 0x140eb68b4: imul rdx, rax
    rdx = t115;

    // 0x140eb68b8: xor rsi, r8
    rsi = t116;

    // 0x140eb68bb: imul rsi, rdi
    rsi = t117;

    // 0x140eb68bf: xor rsi, rdx
    rsi = t118;

    // 0x140eb68cc: mov rdi, r10
    rdi = v4359;

    // 0x140eb68cf: xor rdi, rax
    rdi = t119;

    // 0x140eb68d2: imul rdi, rax
    rdi = t120;

    // 0x140eb68d6: mov rcx, rdi
    rcx = v4717;

    // 0x140eb68d9: shr rcx, 0x3c
    rcx = t121;

    // 0x140eb68dd: mov r8, rdi
    r8 = v4717;

    // 0x140eb68e0: shr r8, 0x20
    r8 = t122;

    // 0x140eb68e4: shr r8, cl
    r8 = t123;

    // 0x140eb68f1: xor rcx, rsi
    rcx = t124;

    // 0x140eb68f4: xor r8, rdi
    r8 = t125;

    // 0x140eb68f7: imul r8, rax
    r8 = t126;

    // 0x140eb68fb: xor r8, rdx
    r8 = t127;

    // 0x140eb6908: xor rax, r8
    rax = t128;

    // 0x140eb690b: or rax, rcx
    rax = t129;

    // 0x140eb6918: mov rdi, r10
    rdi = v4359;

    // 0x140eb691b: xor rdi, rsi
    rdi = t130;

    // 0x140eb691e: imul rdi, rsi
    rdi = t131;

    // 0x140eb6922: mov rcx, rdi
    rcx = v4800;

    // 0x140eb6925: shr rcx, 0x3c
    rcx = t132;

    // 0x140eb6929: mov r8, rdi
    r8 = v4800;

    // 0x140eb692c: shr r8, 0x20
    r8 = t133;

    // 0x140eb6930: shr r8, cl
    r8 = t134;

    // 0x140eb6933: xor r8, rdi
    r8 = t135;

    // 0x140eb6936: imul r8, rsi
    r8 = t136;

    // 0x140eb693a: xor r8, rdx
    r8 = t137;

    // 0x140eb6947: xor rcx, r8
    rcx = t138;

    // 0x140eb694e: mov r9, qword ptr [rbp - 0x20]
    r9 = v2842;

    // 0x140eb6958: add r12, r15
    r12 = v4256;

    // 0x140eb695b: add r12, r14
    r12 = t139;

    // 0x140eb6968: sub r8, r12
    r8 = t140;

    // 0x140eb6973: imul r8, rsi
    r8 = v4889;

    // 0x140eb6979: or rcx, rax
    rcx = t141;

    // 0x140eb697c: sete sil
    rsi = t142;

    // 0x140eb6980: mov rdi, rsi
    rdi = v4928;

    // 0x140eb698d: xor r10, rsi
    r10 = t143;

    // 0x140eb6990: imul r10, rsi
    r10 = t144;

    // 0x140eb6994: mov rcx, r10
    rcx = v4941;

    // 0x140eb6997: shr rcx, 0x3c
    rcx = t145;

    // 0x140eb699b: mov rax, r10
    rax = v4941;

    // 0x140eb699e: shr rax, 0x20
    rax = t146;

    // 0x140eb69a2: shr rax, cl
    rax = t147;

    // 0x140eb69a5: and edi, r9d
    rdi = t148;

    // 0x140eb69a8: mov rcx, rdi
    rcx = v4971;

    // 0x140eb69ab: xor rax, r10
    rax = t149;

    // 0x140eb69ae: imul rax, rsi
    rax = t150;

    // 0x140eb69b2: xor rax, rdx
    rax = t151;

    // 0x140eb69bf: mov rsi, r11
    rsi = v3825;

    // 0x140eb69c9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4320;

    // 0x140eb69cd: mov rdi, rdx
    rdi = v5020;

    // 0x140eb69e0: mov r13, qword ptr [rbp - 0x68]
    r13 = v4229;

    // 0x140eb69e4: imul r11, r13
    r11 = v5034;

    // 0x140eb69fc: add rdi, rax
    rdi = t152;

    // 0x140eb69ff: sub rax, r14
    rax = t153;

    // 0x140eb6a02: sub rax, qword ptr [rbp - 0x10]
    rax = t154;

    // 0x140eb6a06: sub rax, r15
    rax = v5093;

    // 0x140eb6a09: sub rax, r8
    rax = t155;

    // 0x140eb6a16: add r14, rax
    r14 = t156;

    // 0x140eb6a19: add r12, rdx
    r12 = t157;

    // 0x140eb6a1c: add r12, r8
    r12 = t158;

    // 0x140eb6a29: add rax, r12
    rax = t159;

    // 0x140eb6a2c: mov rdx, rcx
    rdx = v4978;

    // 0x140eb6a33: imul r14, rcx
    r14 = t160;

    // 0x140eb6a37: add rax, r14
    rax = t161;

    // 0x140eb6a3a: mov r9, rax
    r9 = v5170;

    // 0x140eb6a4b: mov rax, rsi
    rax = v5000;

    // 0x140eb6a6c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3608;

    // 0x140eb6a73: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4346;

    // 0x140eb6a77: sub rax, rcx
    rax = t162;

    // 0x140eb6a82: or r8, rdx
    r8 = v5153;

    // 0x140eb6a85: imul rax, r8
    rax = t163;

    // 0x140eb6a89: add rax, rcx
    rax = t164;

    // 0x140eb6a8c: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140eb6a99: mov rax, qword ptr [rbp - 0x80]
    rax = v4333;

    // 0x140eb6a9d: sub rax, r14
    rax = t165;

    // 0x140eb6aaa: add r15, rax
    r15 = t166;

    // 0x140eb6aba: imul r15, r8
    r15 = t167;

    // 0x140eb6abe: add rax, r15
    rax = t168;

    // 0x140eb6ac6: mov rax, qword ptr [rbp - 0x70]
    rax = v2918;

    // 0x140eb6aca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3196;

    // 0x140eb6ad4: imul rax, r8
    rax = t169;

    // 0x140eb6ad8: add rax, rdx
    rax = t170;

    // 0x140eb6ae3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3829;

    // 0x140eb6aea: or rbx, qword ptr [rbp - 0x38]
    rbx = t171;

    // 0x140eb6aff: imul r9, rbx
    r9 = t172;

    // 0x140eb6b0d: add r14, r9
    r14 = t173;

    // 0x140eb6b10: mov rsi, r13
    rsi = v5042;

    // 0x140eb6b13: imul r14, r13
    r14 = v5410;

    // 0x140eb6b17: sub r9, r14
    r9 = t174;

    // 0x140eb6b24: lea r15, [r9 + rax]
    r15 = t175;

    // 0x140eb6b28: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4469;

    // 0x140eb6b30: sub r9, r15
    r9 = v5424;

    // 0x140eb6b3d: add r13, r9
    r13 = t176;

    // 0x140eb6b40: mov rax, qword ptr [rbp - 0x58]
    rax = v4897;

    // 0x140eb6b44: imul r13, rax
    r13 = v5452;

    // 0x140eb6b4b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4374;

    // 0x140eb6b52: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4400;

    // 0x140eb6b59: sub rsi, rdx
    rsi = t177;

    // 0x140eb6b5c: mov r10, qword ptr [rbp - 0x48]
    r10 = v4978;

    // 0x140eb6b60: or rax, r10
    rax = t178;

    // 0x140eb6b63: or rax, rbx
    rax = t179;

    // 0x140eb6b66: or rax, rcx
    rax = v5494;

    // 0x140eb6b69: imul rax, rsi
    rax = t180;

    // 0x140eb6b6d: add rax, rdx
    rax = t181;

    // 0x140eb6b78: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4387;

    // 0x140eb6b7f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5204;

    // 0x140eb6b83: sub rsi, rdx
    rsi = t182;

    // 0x140eb6b90: add rax, rsi
    rax = t183;

    // 0x140eb6b93: imul rax, r8
    rax = t184;

    // 0x140eb6ba4: add r8, rax
    r8 = t185;

    // 0x140eb6baf: mov rax, qword ptr [rbp - 0x40]
    rax = v5058;

    // 0x140eb6bbb: sub rdi, rax
    rdi = v5077;

    // 0x140eb6bbe: mov rcx, rax
    rcx = v5596;

    // 0x140eb6bcb: add rax, rdi
    rax = t186;

    // 0x140eb6bd2: add r11, rcx
    r11 = v5620;

    // 0x140eb6be2: imul rax, r10
    rax = t187;

    // 0x140eb6be6: add rcx, rax
    rcx = t188;

    // 0x140eb6bfb: add rax, qword ptr [rbp - 0xc0]
    rax = t189;

    // 0x140eb6c02: imul rax, qword ptr [rbp - 0x38]
    rax = t190;

    // 0x140eb6c07: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4361;

    // 0x140eb6c0e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4320;

    // 0x140eb6c22: add rcx, rax
    rcx = t191;

    // 0x140eb6c37: imul rax, rbx
    rax = t192;

    // 0x140eb6c3b: sub r9, r13
    r9 = t193;

    // 0x140eb6c48: add r9, rcx
    r9 = t194;

    // 0x140eb6c4b: imul r9, r10
    r9 = t195;

    // 0x140eb6c4f: add rax, rsi
    rax = t196;

    // 0x140eb6c52: add rax, r14
    rax = t197;

    // 0x140eb6c55: add rax, r15
    rax = v5760;

    // 0x140eb6c58: add rax, r13
    rax = t198;

    // 0x140eb6c5b: add rax, r9
    rax = t199;

    // 0x140eb6c68: add rcx, rax
    rcx = t200;

    // 0x140eb6c6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t201;

    // 0x140eb6c76: pop rbp
    rbp = v2057;

    // 0x1403e9a34: mov rsp, r12
    rsp = v5273;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5265;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5331;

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
    rax = v5366;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5512;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5567;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e9a44: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x14045831d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a6fe4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a6ff2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400a7007: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140eb627c: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140eb62a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f3d1ea181dd4bd;

    // 0x140eb62ac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140eb62bc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f3d1ea181dd4be;

    // 0x140eb62c3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x140eb62f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x140eb6390: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb6398: cmp r9, rcx
    *(bytes<0>*)<sym> = v3063;

    // 0x140eb63e0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x42;
    *(uint8_t*)0x7fff001fedae = 0x87;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0x64;
    *(uint8_t*)0x7fff001fedab = 0xab;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x8f;
    *(uint64_t*)0x7fff001feda8 = v3196;

    // 0x140eb64e3: cmp r10, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x140eb64ee: and eax, edi
    *(bytes<0>*)<sym> = t287;

    // 0x140eb6501: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x43530d643078e42e;

    // 0x140eb65af: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v3608;

    // 0x140eb65fe: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x140eb6605: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140eb6649: and ebx, r8d
    *(bytes<0>*)<sym> = t295;

    // 0x140eb664c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t296;
    *(uint8_t*)0x7fff001fedfe = t297;
    *(uint8_t*)0x7fff001fedfd = t298;
    *(uint8_t*)0x7fff001fedfc = t299;
    *(uint8_t*)0x7fff001fedfb = t300;
    *(uint8_t*)0x7fff001fedfa = t301;
    *(uint8_t*)0x7fff001fedf9 = t302;
    *(uint64_t*)0x7fff001fedf8 = v3929;

    // 0x140eb665a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t303;
    *(uint8_t*)0x7fff001fed76 = t304;
    *(uint8_t*)0x7fff001fed75 = t305;
    *(uint8_t*)0x7fff001fed74 = t306;
    *(uint8_t*)0x7fff001fed73 = t307;
    *(uint8_t*)0x7fff001fed72 = t308;
    *(uint8_t*)0x7fff001fed71 = t309;
    *(uint64_t*)0x7fff001fed70 = v3958;

    // 0x140eb6687: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27c41b2fe02297b6;

    // 0x140eb673d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4229;

    // 0x140eb6768: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x140eb678b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xa3;
    *(uint8_t*)0x7fff001fee0e = 0x31;
    *(uint8_t*)0x7fff001fee0d = 0x73;
    *(uint8_t*)0x7fff001fee0c = 0x69;
    *(uint8_t*)0x7fff001fee0b = 0xbf;
    *(uint8_t*)0x7fff001fee0a = 0x5a;
    *(uint8_t*)0x7fff001fee09 = 0x59;
    *(uint64_t*)0x7fff001fee08 = v4320;

    // 0x140eb6793: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t310;
    *(uint8_t*)0x7fff001fedb6 = t311;
    *(uint8_t*)0x7fff001fedb5 = t312;
    *(uint8_t*)0x7fff001fedb4 = t313;
    *(uint8_t*)0x7fff001fedb3 = t314;
    *(uint8_t*)0x7fff001fedb2 = t315;
    *(uint8_t*)0x7fff001fedb1 = t316;
    *(uint64_t*)0x7fff001fedb0 = v4333;

    // 0x140eb679b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v4346;

    // 0x140eb67ad: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4361;

    // 0x140eb67bb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t317;
    *(uint8_t*)0x7fff001fed9e = t318;
    *(uint8_t*)0x7fff001fed9d = t319;
    *(uint8_t*)0x7fff001fed9c = t320;
    *(uint8_t*)0x7fff001fed9b = t321;
    *(uint8_t*)0x7fff001fed9a = t322;
    *(uint8_t*)0x7fff001fed99 = t323;
    *(uint64_t*)0x7fff001fed98 = v4374;

    // 0x140eb67c9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t324;
    *(uint8_t*)0x7fff001fed96 = t325;
    *(uint8_t*)0x7fff001fed95 = t326;
    *(uint8_t*)0x7fff001fed94 = t327;
    *(uint8_t*)0x7fff001fed93 = t328;
    *(uint8_t*)0x7fff001fed92 = t329;
    *(uint8_t*)0x7fff001fed91 = t330;
    *(uint64_t*)0x7fff001fed90 = v4387;

    // 0x140eb67d7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x69;
    *(uint8_t*)0x7fff001feda6 = 0x31;
    *(uint8_t*)0x7fff001feda5 = 0x27;
    *(uint8_t*)0x7fff001feda4 = 0x69;
    *(uint8_t*)0x7fff001feda3 = 0x62;
    *(uint8_t*)0x7fff001feda2 = 0x4b;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v4400;

    // 0x140eb67e9: mov qword ptr [r8 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x87;
    *(uint8_t*)0x7fff001ff00d = 0x21;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0x55;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v3203;

    // 0x140eb6803: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe6e7762aff7d2429;

    // 0x140eb6816: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4469;

    // 0x140eb6849: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xba;
    *(uint8_t*)0x7fff001fee1e = 0x97;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0xb;
    *(uint8_t*)0x7fff001fee1b = 0x5b;
    *(uint8_t*)0x7fff001fee1a = 0x2f;
    *(uint8_t*)0x7fff001fee19 = 0x84;
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x140eb6856: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v4256;

    // 0x140eb696f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4897;

    // 0x140eb69a5: and edi, r9d
    *(bytes<0>*)<sym> = t338;

    // 0x140eb69c5: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xb9;
    *(uint8_t*)0x7fff001fee16 = 0x13;
    *(uint8_t*)0x7fff001fee15 = 0x9b;
    *(uint8_t*)0x7fff001fee14 = 0xf;
    *(uint8_t*)0x7fff001fee13 = 0x3e;
    *(uint8_t*)0x7fff001fee12 = 0x32;
    *(uint8_t*)0x7fff001fee11 = 0x67;
    *(uint64_t*)0x7fff001fee10 = v5002;

    // 0x140eb69f8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xba;
    *(uint8_t*)0x7fff001fedf6 = 0x22;
    *(uint8_t*)0x7fff001fedf5 = 0x43;
    *(uint8_t*)0x7fff001fedf4 = 0x23;
    *(uint8_t*)0x7fff001fedf3 = 0x73;
    *(uint8_t*)0x7fff001fedf2 = 0x65;
    *(uint8_t*)0x7fff001fedf1 = 0x63;
    *(uint64_t*)0x7fff001fedf0 = v5058;

    // 0x140eb6a2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t339;
    *(uint8_t*)0x7fff001fedee = t340;
    *(uint8_t*)0x7fff001feded = t341;
    *(uint8_t*)0x7fff001fedec = t342;
    *(uint8_t*)0x7fff001fedeb = t343;
    *(uint8_t*)0x7fff001fedea = t344;
    *(uint8_t*)0x7fff001fede9 = t345;
    *(uint64_t*)0x7fff001fede8 = v4978;

    // 0x140eb6a3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v5170;

    // 0x140eb6a5e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x6c;
    *(uint8_t*)0x7fff001fede5 = 0xf4;
    *(uint8_t*)0x7fff001fede4 = 0xe1;
    *(uint8_t*)0x7fff001fede3 = 0x49;
    *(uint8_t*)0x7fff001fede2 = 0x28;
    *(uint8_t*)0x7fff001fede1 = 0x2c;
    *(uint64_t*)0x7fff001fede0 = v5204;

    // 0x140eb6a90: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t353;
    *(uint8_t*)0x7fff001fee46 = t354;
    *(uint8_t*)0x7fff001fee45 = t355;
    *(uint8_t*)0x7fff001fee44 = t356;
    *(uint8_t*)0x7fff001fee43 = t357;
    *(uint8_t*)0x7fff001fee42 = t358;
    *(uint8_t*)0x7fff001fee41 = t359;
    *(uint64_t*)0x7fff001fee40 = v5178;

    // 0x140eb6a94: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
    *(uint64_t*)0x7fff001fee48 = v5265;

    // 0x140eb6ac1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t367;
    *(uint8_t*)0x7fff001fee76 = t368;
    *(uint8_t*)0x7fff001fee75 = t369;
    *(uint8_t*)0x7fff001fee74 = t370;
    *(uint8_t*)0x7fff001fee73 = t371;
    *(uint8_t*)0x7fff001fee72 = t372;
    *(uint8_t*)0x7fff001fee71 = t373;
    *(uint64_t*)0x7fff001fee70 = v5331;

    // 0x140eb6adb: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t374;
    *(uint8_t*)0x7fff001fef36 = t375;
    *(uint8_t*)0x7fff001fef35 = t376;
    *(uint8_t*)0x7fff001fef34 = t377;
    *(uint8_t*)0x7fff001fef33 = t378;
    *(uint8_t*)0x7fff001fef32 = t379;
    *(uint8_t*)0x7fff001fef31 = t380;
    *(uint64_t*)0x7fff001fef30 = v5366;

    // 0x140eb6b70: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t381;
    *(uint8_t*)0x7fff001fef46 = t382;
    *(uint8_t*)0x7fff001fef45 = t383;
    *(uint8_t*)0x7fff001fef44 = t384;
    *(uint8_t*)0x7fff001fef43 = t385;
    *(uint8_t*)0x7fff001fef42 = t386;
    *(uint8_t*)0x7fff001fef41 = t387;
    *(uint64_t*)0x7fff001fef40 = v5512;

    // 0x140eb6ba7: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v5567;

    // 0x140eb6be9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t395;
    *(uint8_t*)0x7fff001fefde = t396;
    *(uint8_t*)0x7fff001fefdd = t397;
    *(uint8_t*)0x7fff001fefdc = t398;
    *(uint8_t*)0x7fff001fefdb = t399;
    *(uint8_t*)0x7fff001fefda = t400;
    *(uint8_t*)0x7fff001fefd9 = t401;
    *(uint64_t*)0x7fff001fefd8 = v5650;

    // 0x140eb6c25: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t402;
    *(uint8_t*)0x7fff001fefe6 = t403;
    *(uint8_t*)0x7fff001fefe5 = t404;
    *(uint8_t*)0x7fff001fefe4 = t405;
    *(uint8_t*)0x7fff001fefe3 = t406;
    *(uint8_t*)0x7fff001fefe2 = t407;
    *(uint8_t*)0x7fff001fefe1 = t408;
    *(uint64_t*)0x7fff001fefe0 = v5705;

    // 0x1403e9a37: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9a3c;

    // 0x1403e9a44: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9a48;

    // 0x42872164ab558ff5: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t409;
    *(uint8_t*)0x42872164ab558ff5 = t409;

    // 0x42872164ab558ff7: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t410;
    *(uint8_t*)0x42872164ab558ff5 = t410;

    // 0x42872164ab558ff9: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t411;
    *(uint8_t*)0x42872164ab558ff5 = t411;

    // 0x42872164ab558ffb: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t412;
    *(uint8_t*)0x42872164ab558ff5 = t412;

    // 0x42872164ab558ffd: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t413;
    *(uint8_t*)0x42872164ab558ff5 = t413;

    // 0x42872164ab558fff: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t414;
    *(uint8_t*)0x42872164ab558ff5 = t414;

    // 0x42872164ab559001: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t415;
    *(uint8_t*)0x42872164ab558ff5 = t415;

    // 0x42872164ab559003: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t416;
    *(uint8_t*)0x42872164ab558ff5 = t416;

    // 0x42872164ab559005: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t417;
    *(uint8_t*)0x42872164ab558ff5 = t417;

    // 0x42872164ab559007: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t418;
    *(uint8_t*)0x42872164ab558ff5 = t418;

    // 0x42872164ab559009: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t419;
    *(uint8_t*)0x42872164ab558ff5 = t419;

    // 0x42872164ab55900b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t420;
    *(uint8_t*)0x42872164ab558ff5 = t420;

    // 0x42872164ab55900d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t421;
    *(uint8_t*)0x42872164ab558ff5 = t421;

    // 0x42872164ab55900f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t422;
    *(uint8_t*)0x42872164ab558ff5 = t422;

    // 0x42872164ab559011: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t423;
    *(uint8_t*)0x42872164ab558ff5 = t423;

    // 0x42872164ab559013: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t424;
    *(uint8_t*)0x42872164ab558ff5 = t424;

    // 0x42872164ab559015: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t425;
    *(uint8_t*)0x42872164ab558ff5 = t425;

    // 0x42872164ab559017: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t426;
    *(uint8_t*)0x42872164ab558ff5 = t426;

    // 0x42872164ab559019: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t427;
    *(uint8_t*)0x42872164ab558ff5 = t427;

    // 0x42872164ab55901b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t428;
    *(uint8_t*)0x42872164ab558ff5 = t428;

    // 0x42872164ab55901d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t429;
    *(uint8_t*)0x42872164ab558ff5 = t429;

    // 0x42872164ab55901f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t430;
    *(uint8_t*)0x42872164ab558ff5 = t430;

    // 0x42872164ab559021: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t431;
    *(uint8_t*)0x42872164ab558ff5 = t431;

    // 0x42872164ab559023: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t432;
    *(uint8_t*)0x42872164ab558ff5 = t432;

    // 0x42872164ab559025: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t433;
    *(uint8_t*)0x42872164ab558ff5 = t433;

    // 0x42872164ab559027: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t434;
    *(uint8_t*)0x42872164ab558ff5 = t434;

    // 0x42872164ab559029: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t435;
    *(uint8_t*)0x42872164ab558ff5 = t435;

    // 0x42872164ab55902b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t436;
    *(uint8_t*)0x42872164ab558ff5 = t436;

    // 0x42872164ab55902d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t437;
    *(uint8_t*)0x42872164ab558ff5 = t437;

    // 0x42872164ab55902f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t438;
    *(uint8_t*)0x42872164ab558ff5 = t438;

    // 0x42872164ab559031: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t439;
    *(uint8_t*)0x42872164ab558ff5 = t439;

    // 0x42872164ab559033: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t440;
    *(uint8_t*)0x42872164ab558ff5 = t440;

    // 0x42872164ab559035: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t441;
    *(uint8_t*)0x42872164ab558ff5 = t441;

    // 0x42872164ab559037: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t442;
    *(uint8_t*)0x42872164ab558ff5 = t442;

    // 0x42872164ab559039: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t443;
    *(uint8_t*)0x42872164ab558ff5 = t443;

    // 0x42872164ab55903b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t444;
    *(uint8_t*)0x42872164ab558ff5 = t444;

    // 0x42872164ab55903d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t445;
    *(uint8_t*)0x42872164ab558ff5 = t445;

    // 0x42872164ab55903f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t446;
    *(uint8_t*)0x42872164ab558ff5 = t446;

    // 0x42872164ab559041: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t447;
    *(uint8_t*)0x42872164ab558ff5 = t447;

    // 0x42872164ab559043: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t448;
    *(uint8_t*)0x42872164ab558ff5 = t448;

    // 0x42872164ab559045: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t449;
    *(uint8_t*)0x42872164ab558ff5 = t449;

    // 0x42872164ab559047: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t450;
    *(uint8_t*)0x42872164ab558ff5 = t450;

    // 0x42872164ab559049: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t451;
    *(uint8_t*)0x42872164ab558ff5 = t451;
```
