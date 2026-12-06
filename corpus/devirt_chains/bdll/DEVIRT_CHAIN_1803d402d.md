# Devirtualized pseudocode — chain bdll_1803d402d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d402d` |
| seed | `0xd9c996aad2b0fbb2` |
| insns_emulated | `3179` |
| expected_insns | `552` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcaf505683d13303c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 588 |
| raw mem_writes | 5875 |
| stmts after lifting | 1505 |
| constant-only writes before fold | 765 |
| constant-only writes after fold  | 765 |
| byte-stores coalesced | 77 |
| stmts killed by DCE | 337 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x88afea8a9047f19c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcaf505683d13303e
```

## CSE common sub-expressions

```
    t1 = (v2811 ^ v2809)
    t2 = (v2815 * v2809)
    t3 = (v2826 >> 0x3c)
    t4 = (v2835 >> 0x20)
    t5 = (v2837 >> (zext<64>(extract<7:0>(v2828)) & 0x3f))
    t6 = (v2844 ^ v2822)
    t7 = (v2860 ^ v2858)
    t8 = (v2864 * v2858)
    t9 = (v2875 >> 0x3c)
   t10 = (v2884 >> 0x20)
   t11 = (v2886 >> (zext<64>(extract<7:0>(v2877)) & 0x3f))
   t12 = (v2851 * v2809)
   t13 = (v2893 ^ v2871)
   t14 = (v2904 * v2858)
   t15 = (v2911 ^ v2900)
   t16 = (v2924 ^ v2922)
   t17 = (v2928 * v2922)
   t18 = (v2939 >> 0x3c)
   t19 = (v2948 >> 0x20)
   t20 = (v2950 >> (zext<64>(extract<7:0>(v2941)) & 0x3f))
   t21 = (v2964 + v2915)
   t22 = (v2957 ^ v2935)
   t23 = (v2974 * v2922)
   t24 = (v2981 ^ v2900)
   t25 = (v2992 ^ v2985)
   t26 = (v3003 ^ v3001)
   t27 = (v3016 * v3001)
   t28 = (v3027 >> 0x3c)
   t29 = (v3036 >> 0x20)
   t30 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t31 = (v3045 ^ v3023)
   t32 = (v3052 * v3001)
   t33 = (v3059 ^ v2900)
   t34 = (v3070 ^ v3063)
   t35 = (v3072 | v2994)
   t36 = concat(0x0, ((v3091 == 1) ? 0x1 : 0x0))
   t37 = (v3097 ^ v3095)
   t38 = (v3099 * v3095)
   t39 = (v3110 >> 0x3c)
   t40 = (v3119 >> 0x20)
   t41 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t42 = (v3128 ^ v3106)
   t43 = (v3135 * v3095)
   t44 = (v3142 ^ v2900)
   t45 = concat(0x0, ((v3161 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3167)
   t47 = (v2966 * v3168)
   t48 = (v3244 ^ v3242)
   t49 = (v3246 * v3242)
   t50 = (v3257 >> 0x3c)
   t51 = (v3266 >> 0x20)
   t52 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t53 = (v3275 ^ v3253)
   t54 = (v3302 * v3242)
   t55 = (v3315 ^ v3313)
   t56 = (v3317 * v3313)
   t57 = (v3328 >> 0x3c)
   t58 = (v3337 >> 0x20)
   t59 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t60 = (v3346 ^ v3324)
   t61 = (v3353 * v3313)
   t62 = (v3360 ^ v3309)
   t63 = (v3371 ^ v3364)
   t64 = (v3382 ^ v3380)
   t65 = (v3384 * v3380)
   t66 = (v3395 >> 0x3c)
   t67 = (v3404 >> 0x20)
   t68 = (v3406 >> (zext<64>(extract<7:0>(v3397)) & 0x3f))
   t69 = (v3420 - v3186)
   t70 = (v3413 ^ v3391)
   t71 = (v3430 * v3380)
   t72 = (v3437 ^ v3309)
   t73 = (v3448 ^ v3441)
   t74 = (v3450 | v3373)
   t75 = (v3466 ^ v3464)
   t76 = (v3468 * v3464)
   t77 = (v3479 >> 0x3c)
   t78 = (v3488 >> 0x20)
   t79 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t80 = (v3497 ^ v3475)
   t81 = (v3508 * v3464)
   t82 = (v3515 ^ v3309)
   t83 = (v3526 ^ v3519)
   t84 = (v3528 | v3457)
   t85 = concat(0x0, ((v3540 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3550)
   t87 = (v3223 ^ v3571)
   t88 = (v3573 * v3571)
   t89 = (v3584 >> 0x3c)
   t90 = (v3593 >> 0x20)
   t91 = (v3595 >> (zext<64>(extract<7:0>(v3586)) & 0x3f))
   t92 = (v3604 ^ v3580)
   t93 = (v3611 * v3571)
   t94 = (v3618 ^ v3309)
   t95 = (v3504 + v3186)
   t96 = (v3648 - v3640)
   t97 = (v3658 + v3650)
   t98 = (v3660 * v3558)
   t99 = (v3668 + v3640)
  t100 = (v3902 - v3698)
  t101 = concat(extract<63:8>(v3519), 0x0)
  t102 = (v4109 - v3698)
  t103 = (v4132 + v4124)
  t104 = (v4175 ^ v4173)
  t105 = (v4177 * v4173)
  t106 = (v4188 >> 0x3c)
  t107 = (v4197 >> 0x20)
  t108 = (v4199 >> (zext<64>(extract<7:0>(v4190)) & 0x3f))
  t109 = (v4206 ^ v4184)
  t110 = (v4213 * v4173)
  t111 = (v4226 ^ v4224)
  t112 = (v4228 * v4224)
  t113 = (v4239 >> 0x3c)
  t114 = (v4248 >> 0x20)
  t115 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
  t116 = (v4257 ^ v4235)
  t117 = (v4264 * v4224)
  t118 = (v4271 ^ v4220)
  t119 = (v4284 ^ v4282)
  t120 = (v4286 * v4282)
  t121 = (v4297 >> 0x3c)
  t122 = (v4306 >> 0x20)
  t123 = (v4308 >> (zext<64>(extract<7:0>(v4299)) & 0x3f))
  t124 = (v4322 ^ v4275)
  t125 = (v4315 ^ v4293)
  t126 = (v4331 * v4282)
  t127 = (v4338 ^ v4220)
  t128 = (v4349 ^ v4342)
  t129 = (v4377 - v4369)
  t130 = (v4351 | v4324)
  t131 = concat(extract<63:8>(v4393), ((v4398 == 1) ? 0x1 : 0x0))
  t132 = (v4404 ^ v4402)
  t133 = (v4406 * v4402)
  t134 = (v4417 >> 0x3c)
  t135 = (v4426 >> 0x20)
  t136 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
  t137 = (v4435 ^ v4413)
  t138 = (v4442 * v4402)
  t139 = concat(extract<63:8>(v4393), 0x0)
  t140 = (v4449 ^ v4220)
  t141 = concat(0x0, ((v4482 == 1) ? 0x1 : 0x0))
  t142 = (v4171 ^ v4486)
  t143 = (v4488 * v4486)
  t144 = (v4499 >> 0x3c)
  t145 = (v4508 >> 0x20)
  t146 = (v4510 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
  t147 = (v4517 ^ v4495)
  t148 = (v4533 * v4486)
  t149 = (v4540 ^ v4220)
  t150 = (v4551 - v3698)
  t151 = (v4585 + v4577)
  t152 = (v4369 + v4595)
  t153 = (v4624 + v4616)
  t154 = (v4655 * v4653)
  t155 = concat(extract<63:8>(v4653), ((v3540 == 0) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v4653), (((v3540 == 0) ? 0x1 : 0x0) & 0x72))
  t157 = (v4727 ^ v2058)
  t158 = (v4791 * v4673)
  t159 = (v4673 - v4784)
  t160 = zext<?>(v4806)
  t161 = (v4797 * v4809)
  t162 = (v4793 - v4784)
  t163 = (v4784 + v4816)
  t164 = (v4820 - v4816)
  t165 = (v4856 * v4858)
  t166 = (v4858 - v4690)
  t167 = (v4864 * v4809)
  t168 = (v4860 - v4690)
  t169 = (v4690 + v4872)
  t170 = (v4876 - v4872)
  t171 = (v4675 - v4692)
  t172 = concat(extract<63:8>(v4848), 0x1)
  t173 = (v4987 + v4692)
  t174 = (v5010 * v5012)
  t175 = (v5041 + v3622)
  t176 = (v5043 * v5051)
  t177 = (v5053 + v5057)
  t178 = (v5067 - v5059)
  t179 = (v5077 + v5059)
  t180 = (v5123 + v4544)
  t181 = (v5166 * v5168)
  t182 = (v5174 * v5168)
  t183 = (v5180 + v5176)
  t184 = (v5176 - v5190)
  t185 = (v5202 + v5194)
  t186 = (v5204 * v5051)
  t187 = (v5194 - v5212)
  t188 = (v5224 + v5216)
  t189 = (v5246 + v5238)
  t190 = (v5170 + v2234)
  t191 = (v5260 + v5190)
  t192 = (v5268 + v5212)
  t193 = (v5300 + v5292)
  t194 = (v5302 + v4638)
  t195 = (v5496 * v5494)
  t196 = (v5502 >> 0x20)
  t197 = (v5511 >> 0x3c)
  t198 = (v5504 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
  t199 = (v5520 ^ v5498)
  t200 = (v5529 * v5494)
  t201 = (v5536 ^ v5492)
  t202 = (v5547 * v5540)
  t203 = -(v5549)
  t204 = (v5565 * v5540)
  t205 = -(v5567)
  t206 = (v5583 * v5540)
  t207 = -(v5585)
  t208 = (v5601 * v5540)
  t209 = (v5607 ^ v5492)
  t210 = (v5609 ^ v5603)
  t211 = (v5623 * v5540)
  t212 = (v5629 - v5625)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2926)
  t298 = extract<55:48>(v2926)
  t299 = extract<47:40>(v2926)
  t300 = extract<39:32>(v2926)
  t301 = extract<31:24>(v2926)
  t302 = extract<23:16>(v2926)
  t303 = extract<15:8>(v2926)
  t304 = (v3146 - v3153)
  t305 = (extract<31:0>(v3165) & extract<31:0>(v3093))
  t306 = extract<63:56>(v3168)
  t307 = extract<55:48>(v3168)
  t308 = extract<47:40>(v3168)
  t309 = extract<39:32>(v3168)
  t310 = extract<31:24>(v3167)
  t311 = extract<23:16>(v3167)
  t312 = extract<15:8>(v3167)
  t313 = ((v3540 == 0) ? 0x1 : 0x0)
  t314 = (extract<31:0>(v3544) & 0x1)
  t315 = extract<63:56>(v3551)
  t316 = extract<55:48>(v3551)
  t317 = extract<47:40>(v3551)
  t318 = extract<39:32>(v3551)
  t319 = extract<31:24>(v3550)
  t320 = extract<23:16>(v3550)
  t321 = extract<15:8>(v3550)
  t322 = extract<63:56>(v3622)
  t323 = extract<55:48>(v3622)
  t324 = extract<47:40>(v3622)
  t325 = extract<39:32>(v3622)
  t326 = extract<31:24>(v3622)
  t327 = extract<23:16>(v3622)
  t328 = extract<15:8>(v3622)
  t329 = (v4460 - v4467)
  t330 = extract<63:56>(v4677)
  t331 = extract<55:48>(v4677)
  t332 = extract<47:40>(v4677)
  t333 = extract<39:32>(v4677)
  t334 = extract<31:24>(v4677)
  t335 = extract<23:16>(v4677)
  t336 = extract<15:8>(v4677)
  t337 = extract<63:56>(v4638)
  t338 = extract<55:48>(v4638)
  t339 = extract<47:40>(v4638)
  t340 = extract<39:32>(v4638)
  t341 = extract<31:24>(v4638)
  t342 = extract<23:16>(v4638)
  t343 = extract<15:8>(v4638)
  t344 = extract<63:56>(v4665)
  t345 = extract<55:48>(v4665)
  t346 = extract<47:40>(v4665)
  t347 = extract<39:32>(v4665)
  t348 = extract<31:24>(v4665)
  t349 = extract<23:16>(v4665)
  t350 = extract<15:8>(v4665)
  t351 = (((v3540 == 0) ? 0x1 : 0x0) & 0x72)
  t352 = zext<?>(v4805)
  t353 = extract<63:56>(v4848)
  t354 = extract<55:48>(v4848)
  t355 = extract<47:40>(v4848)
  t356 = extract<39:32>(v4848)
  t357 = extract<31:24>(v4848)
  t358 = extract<23:16>(v4848)
  t359 = extract<15:8>(v4848)
  t360 = extract<63:56>(v4904)
  t361 = extract<55:48>(v4904)
  t362 = extract<47:40>(v4904)
  t363 = extract<39:32>(v4904)
  t364 = extract<31:24>(v4904)
  t365 = extract<23:16>(v4904)
  t366 = extract<15:8>(v4904)
  t367 = extract<63:56>(v4991)
  t368 = extract<55:48>(v4991)
  t369 = extract<47:40>(v4991)
  t370 = extract<39:32>(v4991)
  t371 = extract<31:24>(v4991)
  t372 = extract<23:16>(v4991)
  t373 = extract<15:8>(v4991)
  t374 = extract<63:56>(v5022)
  t375 = extract<55:48>(v5022)
  t376 = extract<47:40>(v5022)
  t377 = extract<39:32>(v5022)
  t378 = extract<31:24>(v5022)
  t379 = extract<23:16>(v5022)
  t380 = extract<15:8>(v5022)
  t381 = extract<63:56>(v5091)
  t382 = extract<55:48>(v5091)
  t383 = extract<47:40>(v5091)
  t384 = extract<39:32>(v5091)
  t385 = extract<31:24>(v5091)
  t386 = extract<23:16>(v5091)
  t387 = extract<15:8>(v5091)
  t388 = extract<63:56>(v5368)
  t389 = extract<55:48>(v5368)
  t390 = extract<47:40>(v5368)
  t391 = extract<39:32>(v5368)
  t392 = extract<31:24>(v5368)
  t393 = extract<23:16>(v5368)
  t394 = extract<15:8>(v5368)
  t395 = extract<63:56>(v5372)
  t396 = extract<55:48>(v5372)
  t397 = extract<47:40>(v5372)
  t398 = extract<39:32>(v5372)
  t399 = extract<31:24>(v5372)
  t400 = extract<23:16>(v5372)
  t401 = extract<15:8>(v5372)
  t402 = extract<63:56>(v5388)
  t403 = extract<55:48>(v5388)
  t404 = extract<47:40>(v5388)
  t405 = extract<39:32>(v5388)
  t406 = extract<31:24>(v5388)
  t407 = extract<23:16>(v5388)
  t408 = extract<15:8>(v5388)
  t409 = extract<63:56>(v5346)
  t410 = extract<55:48>(v5346)
  t411 = extract<47:40>(v5346)
  t412 = extract<39:32>(v5346)
  t413 = extract<31:24>(v5346)
  t414 = extract<23:16>(v5346)
  t415 = extract<15:8>(v5346)
  t416 = extract<63:56>(v5380)
  t417 = extract<55:48>(v5380)
  t418 = extract<47:40>(v5380)
  t419 = extract<39:32>(v5380)
  t420 = extract<31:24>(v5380)
  t421 = extract<23:16>(v5380)
  t422 = extract<15:8>(v5380)
  t423 = extract<7:0>(v5625)
  t424 = (0x2 * extract<7:0>(v5625))
  t425 = (0x3 * extract<7:0>(v5625))
  t426 = (0x4 * extract<7:0>(v5625))
  t427 = (0x5 * extract<7:0>(v5625))
  t428 = (0x6 * extract<7:0>(v5625))
  t429 = (0x7 * extract<7:0>(v5625))
  t430 = (0x8 * extract<7:0>(v5625))
  t431 = (0x9 * extract<7:0>(v5625))
  t432 = (0xa * extract<7:0>(v5625))
  t433 = (0xb * extract<7:0>(v5625))
  t434 = (0xc * extract<7:0>(v5625))
  t435 = (0xd * extract<7:0>(v5625))
  t436 = (0xe * extract<7:0>(v5625))
  t437 = (0xf * extract<7:0>(v5625))
  t438 = (0x10 * extract<7:0>(v5625))
  t439 = (0x11 * extract<7:0>(v5625))
  t440 = (0x12 * extract<7:0>(v5625))
  t441 = (0x13 * extract<7:0>(v5625))
  t442 = (0x14 * extract<7:0>(v5625))
  t443 = (0x15 * extract<7:0>(v5625))
  t444 = (0x16 * extract<7:0>(v5625))
  t445 = (0x17 * extract<7:0>(v5625))
  t446 = (0x18 * extract<7:0>(v5625))
  t447 = (0x19 * extract<7:0>(v5625))
  t448 = (0x1a * extract<7:0>(v5625))
  t449 = (0x1b * extract<7:0>(v5625))
  t450 = (0x1c * extract<7:0>(v5625))
  t451 = (0x1d * extract<7:0>(v5625))
  t452 = (0x1e * extract<7:0>(v5625))
  t453 = (0x1f * extract<7:0>(v5625))
  t454 = (0x20 * extract<7:0>(v5625))
  t455 = (0x21 * extract<7:0>(v5625))
  t456 = (0x22 * extract<7:0>(v5625))
  t457 = (0x23 * extract<7:0>(v5625))
  t458 = (0x24 * extract<7:0>(v5625))
  t459 = (0x25 * extract<7:0>(v5625))
  t460 = (0x26 * extract<7:0>(v5625))
  t461 = (0x27 * extract<7:0>(v5625))
  t462 = (0x28 * extract<7:0>(v5625))
  t463 = (0x29 * extract<7:0>(v5625))
  t464 = (0x2a * extract<7:0>(v5625))
  t465 = (0x2b * extract<7:0>(v5625))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801df232: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aa95e4: mov r13, r12
    r13 = v2673;

    // 0x180aa95e7: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180aa95ef: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x180aa9601: mov rsi, rcx
    rsi = v2805;

    // 0x180aa9604: mov r8, rcx
    r8 = v2805;

    // 0x180aa9607: xor rsi, rax
    rsi = t1;

    // 0x180aa960a: imul rsi, rax
    rsi = t2;

    // 0x180aa960e: mov rcx, rsi
    rcx = v2822;

    // 0x180aa9611: shr rcx, 0x3c
    rcx = t3;

    // 0x180aa9615: mov rdx, rsi
    rdx = v2822;

    // 0x180aa9618: shr rdx, 0x20
    rdx = t4;

    // 0x180aa961c: shr rdx, cl
    rdx = t5;

    // 0x180aa961f: xor rdx, rsi
    rdx = t6;

    // 0x180aa962c: mov rdi, r8
    rdi = v2813;

    // 0x180aa962f: mov r9, r8
    r9 = v2813;

    // 0x180aa9632: xor rdi, rsi
    rdi = t7;

    // 0x180aa9635: imul rdi, rsi
    rdi = t8;

    // 0x180aa9639: mov rcx, rdi
    rcx = v2871;

    // 0x180aa963c: shr rcx, 0x3c
    rcx = t9;

    // 0x180aa9640: mov r8, rdi
    r8 = v2871;

    // 0x180aa9643: shr r8, 0x20
    r8 = t10;

    // 0x180aa9647: shr r8, cl
    r8 = t11;

    // 0x180aa964a: imul rdx, rax
    rdx = t12;

    // 0x180aa964e: xor r8, rdi
    r8 = t13;

    // 0x180aa9651: imul r8, rsi
    r8 = t14;

    // 0x180aa9655: xor r8, rdx
    r8 = t15;

    // 0x180aa9662: mov rdi, r9
    rdi = v2862;

    // 0x180aa9665: mov r10, r9
    r10 = v2862;

    // 0x180aa9668: xor rdi, rsi
    rdi = t16;

    // 0x180aa966b: imul rdi, rsi
    rdi = t17;

    // 0x180aa966f: mov rcx, rdi
    rcx = v2935;

    // 0x180aa9672: shr rcx, 0x3c
    rcx = t18;

    // 0x180aa9676: mov r9, rdi
    r9 = v2935;

    // 0x180aa9679: shr r9, 0x20
    r9 = t19;

    // 0x180aa967d: shr r9, cl
    r9 = t20;

    // 0x180aa968a: add rax, r8
    rax = t21;

    // 0x180aa968d: xor r9, rdi
    r9 = t22;

    // 0x180aa9690: imul r9, rsi
    r9 = t23;

    // 0x180aa9694: xor r9, rdx
    r9 = t24;

    // 0x180aa96a1: xor rdi, r9
    rdi = t25;

    // 0x180aa96ae: mov r8, r10
    r8 = v2926;

    // 0x180aa96b6: xor r8, rsi
    r8 = t26;

    // 0x180aa96b9: imul r8, rsi
    r8 = t27;

    // 0x180aa96bd: mov rcx, r8
    rcx = v3023;

    // 0x180aa96c0: shr rcx, 0x3c
    rcx = t28;

    // 0x180aa96c4: mov r9, r8
    r9 = v3023;

    // 0x180aa96c7: shr r9, 0x20
    r9 = t29;

    // 0x180aa96cb: shr r9, cl
    r9 = t30;

    // 0x180aa96ce: xor r9, r8
    r9 = t31;

    // 0x180aa96d1: imul r9, rsi
    r9 = t32;

    // 0x180aa96d5: xor r9, rdx
    r9 = t33;

    // 0x180aa96e2: xor rcx, r9
    rcx = t34;

    // 0x180aa96e7: or rcx, rdi
    rcx = t35;

    // 0x180aa96ea: sete sil
    rsi = t36;

    // 0x180aa96f8: mov r8, r10
    r8 = v2926;

    // 0x180aa96fb: xor r8, rdi
    r8 = t37;

    // 0x180aa96fe: imul r8, rdi
    r8 = t38;

    // 0x180aa9702: mov rcx, r8
    rcx = v3106;

    // 0x180aa9705: shr rcx, 0x3c
    rcx = t39;

    // 0x180aa9709: mov r9, r8
    r9 = v3106;

    // 0x180aa970c: shr r9, 0x20
    r9 = t40;

    // 0x180aa9710: shr r9, cl
    r9 = t41;

    // 0x180aa9713: xor r9, r8
    r9 = t42;

    // 0x180aa9716: imul r9, rdi
    r9 = t43;

    // 0x180aa971a: xor r9, rdx
    r9 = t44;

    // 0x180aa972f: sete cl
    rcx = t45;

    // 0x180aa9732: and ecx, esi
    rcx = t46;

    // 0x180aa9739: imul rax, rcx
    rax = t47;

    // 0x180aa9761: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180aa9773: mov r15, r11
    r15 = v2807;

    // 0x180aa9780: mov r9, rsi
    r9 = v3223;

    // 0x180aa9783: xor r9, r8
    r9 = t48;

    // 0x180aa9786: imul r9, r8
    r9 = t49;

    // 0x180aa978a: mov rcx, r9
    rcx = v3253;

    // 0x180aa978d: shr rcx, 0x3c
    rcx = t50;

    // 0x180aa9791: mov rdi, r9
    rdi = v3253;

    // 0x180aa9794: shr rdi, 0x20
    rdi = t51;

    // 0x180aa9798: shr rdi, cl
    rdi = t52;

    // 0x180aa979e: mov r14, r10
    r14 = v3282;

    // 0x180aa97a6: xor rdi, r9
    rdi = t53;

    // 0x180aa97a9: imul rdi, r8
    rdi = t54;

    // 0x180aa97b7: mov r9, rsi
    r9 = v3223;

    // 0x180aa97ba: xor r9, r8
    r9 = t55;

    // 0x180aa97bd: imul r9, r8
    r9 = t56;

    // 0x180aa97c1: mov rcx, r9
    rcx = v3324;

    // 0x180aa97c4: shr rcx, 0x3c
    rcx = t57;

    // 0x180aa97c8: mov r10, r9
    r10 = v3324;

    // 0x180aa97cb: shr r10, 0x20
    r10 = t58;

    // 0x180aa97cf: shr r10, cl
    r10 = t59;

    // 0x180aa97d2: xor r10, r9
    r10 = t60;

    // 0x180aa97d5: imul r10, r8
    r10 = t61;

    // 0x180aa97d9: xor r10, rdi
    r10 = t62;

    // 0x180aa97e6: xor r9, r10
    r9 = t63;

    // 0x180aa97f3: mov r11, rsi
    r11 = v3223;

    // 0x180aa97f6: xor r11, r10
    r11 = t64;

    // 0x180aa97f9: imul r11, r10
    r11 = t65;

    // 0x180aa97fd: mov rcx, r11
    rcx = v3391;

    // 0x180aa9800: shr rcx, 0x3c
    rcx = t66;

    // 0x180aa9804: mov rbx, r11
    rbx = v3391;

    // 0x180aa9807: shr rbx, 0x20
    rbx = t67;

    // 0x180aa980b: shr rbx, cl
    rbx = t68;

    // 0x180aa9818: sub r8, rax
    r8 = t69;

    // 0x180aa981b: xor rbx, r11
    rbx = t70;

    // 0x180aa981e: imul rbx, r10
    rbx = t71;

    // 0x180aa9822: xor rbx, rdi
    rbx = t72;

    // 0x180aa982f: xor r10, rbx
    r10 = t73;

    // 0x180aa9832: or r10, r9
    r10 = t74;

    // 0x180aa983f: mov r11, rsi
    r11 = v3223;

    // 0x180aa9842: xor r11, r9
    r11 = t75;

    // 0x180aa9845: imul r11, r9
    r11 = t76;

    // 0x180aa9849: mov rcx, r11
    rcx = v3475;

    // 0x180aa984c: shr rcx, 0x3c
    rcx = t77;

    // 0x180aa9850: mov rbx, r11
    rbx = v3475;

    // 0x180aa9853: shr rbx, 0x20
    rbx = t78;

    // 0x180aa9857: shr rbx, cl
    rbx = t79;

    // 0x180aa985a: imul r8, r14
    r8 = v3422;

    // 0x180aa985e: xor rbx, r11
    rbx = t80;

    // 0x180aa9861: imul rbx, r9
    rbx = t81;

    // 0x180aa9865: xor rbx, rdi
    rbx = t82;

    // 0x180aa9872: xor rcx, rbx
    rcx = t83;

    // 0x180aa9875: or rcx, r10
    rcx = t84;

    // 0x180aa987d: sete cl
    rcx = t85;

    // 0x180aa9885: and ecx, edx
    rcx = t86;

    // 0x180aa9887: mov r10, rcx
    r10 = v3551;

    // 0x180aa9899: xor rsi, r9
    rsi = t87;

    // 0x180aa989c: imul rsi, r9
    rsi = t88;

    // 0x180aa98a0: mov rcx, rsi
    rcx = v3580;

    // 0x180aa98a3: shr rcx, 0x3c
    rcx = t89;

    // 0x180aa98a7: mov r11, rsi
    r11 = v3580;

    // 0x180aa98aa: shr r11, 0x20
    r11 = t90;

    // 0x180aa98ae: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180aa98b6: shr r11, cl
    r11 = t91;

    // 0x180aa98b9: xor r11, rsi
    r11 = t92;

    // 0x180aa98bc: imul r11, r9
    r11 = t93;

    // 0x180aa98c0: xor r11, rdi
    r11 = t94;

    // 0x180aa98c8: add r8, rax
    r8 = t95;

    // 0x180aa98cb: mov rax, r11
    rax = v3622;

    // 0x180aa98ce: sub rax, r8
    rax = t96;

    // 0x180aa98db: add rbp, rax
    rbp = t97;

    // 0x180aa98de: imul rbp, r10
    rbp = t98;

    // 0x180aa9904: add rbp, r8
    rbp = t99;

    // 0x180aa9911: mov r9, rdx
    r9 = v3602;

    // 0x180aa9914: xor r9, r8
    r9 = v3706;

    // 0x180aa991b: mov rcx, r9
    rcx = v3717;

    // 0x180aa9922: mov rdi, r9
    rdi = v3717;

    // 0x180aa9936: mov r11, rdx
    r11 = v3602;

    // 0x180aa9939: xor r11, r10
    r11 = v3746;

    // 0x180aa9940: mov rcx, r11
    rcx = v3757;

    // 0x180aa9947: mov rsi, r11
    rsi = v3757;

    // 0x180aa9979: mov r9, rdx
    r9 = v3602;

    // 0x180aa997c: xor r9, rdi
    r9 = v3824;

    // 0x180aa9983: mov rcx, r9
    rcx = v3835;

    // 0x180aa998a: mov r10, r9
    r10 = v3835;

    // 0x180aa99ab: mov r10, r15
    r10 = v3240;

    // 0x180aa99bd: sub r15, rbp
    r15 = t100;

    // 0x180aa99d4: sete bl
    rbx = t101;

    // 0x180aa99e1: mov r8, rdx
    r8 = v3602;

    // 0x180aa99e4: xor r8, rdi
    r8 = v3949;

    // 0x180aa99eb: mov rcx, r8
    rcx = v3960;

    // 0x180aa99f2: mov r9, r8
    r9 = v3960;

    // 0x180aa9a03: and bl, al
    rbx = t101;

    // 0x180aa9a27: mov r8, rcx
    r8 = v4040;

    // 0x180aa9a39: xor rdx, rax
    rdx = v4060;

    // 0x180aa9a40: mov rcx, rdx
    rcx = v4069;

    // 0x180aa9a47: mov rdi, rdx
    rdi = v4069;

    // 0x180aa9a5b: sub rdi, rbp
    rdi = t102;

    // 0x180aa9a5e: sub rdi, r15
    rdi = v4116;

    // 0x180aa9a6b: add r14, rdi
    r14 = t103;

    // 0x180aa9a7f: mov rsi, r10
    rsi = v3891;

    // 0x180aa9a8b: mov r9, qword ptr [r13 + 0xb8]
    r9 = v2054;

    // 0x180aa9a9c: mov rdi, r9
    rdi = v4171;

    // 0x180aa9a9f: xor rdi, rdx
    rdi = t104;

    // 0x180aa9aa2: imul rdi, rdx
    rdi = t105;

    // 0x180aa9aa6: mov rcx, rdi
    rcx = v4184;

    // 0x180aa9aa9: shr rcx, 0x3c
    rcx = t106;

    // 0x180aa9aad: mov rax, rdi
    rax = v4184;

    // 0x180aa9ab0: shr rax, 0x20
    rax = t107;

    // 0x180aa9ab4: shr rax, cl
    rax = t108;

    // 0x180aa9ab7: xor rax, rdi
    rax = t109;

    // 0x180aa9aba: imul rax, rdx
    rax = t110;

    // 0x180aa9ac8: mov rdi, r9
    rdi = v4171;

    // 0x180aa9acb: xor rdi, rdx
    rdi = t111;

    // 0x180aa9ace: imul rdi, rdx
    rdi = t112;

    // 0x180aa9ad2: mov rcx, rdi
    rcx = v4235;

    // 0x180aa9ad5: shr rcx, 0x3c
    rcx = t113;

    // 0x180aa9ad9: mov r10, rdi
    r10 = v4235;

    // 0x180aa9adc: shr r10, 0x20
    r10 = t114;

    // 0x180aa9ae0: shr r10, cl
    r10 = t115;

    // 0x180aa9ae3: xor r10, rdi
    r10 = t116;

    // 0x180aa9ae6: imul r10, rdx
    r10 = t117;

    // 0x180aa9aea: xor r10, rax
    r10 = t118;

    // 0x180aa9af7: mov rdi, r9
    rdi = v4171;

    // 0x180aa9afa: xor rdi, rdx
    rdi = t119;

    // 0x180aa9afd: imul rdi, rdx
    rdi = t120;

    // 0x180aa9b01: mov rcx, rdi
    rcx = v4293;

    // 0x180aa9b04: shr rcx, 0x3c
    rcx = t121;

    // 0x180aa9b08: mov r11, rdi
    r11 = v4293;

    // 0x180aa9b0b: shr r11, 0x20
    r11 = t122;

    // 0x180aa9b0f: shr r11, cl
    r11 = t123;

    // 0x180aa9b1c: xor rcx, r10
    rcx = t124;

    // 0x180aa9b1f: xor r11, rdi
    r11 = t125;

    // 0x180aa9b22: imul r11, rdx
    r11 = t126;

    // 0x180aa9b26: xor r11, rax
    r11 = t127;

    // 0x180aa9b33: xor rbx, r11
    rbx = t128;

    // 0x180aa9b40: add rdx, rbp
    rdx = v3698;

    // 0x180aa9b4d: sub rdi, rdx
    rdi = t129;

    // 0x180aa9b58: or rbx, rcx
    rbx = t130;

    // 0x180aa9b5b: sete bl
    rbx = t131;

    // 0x180aa9b68: mov r8, r9
    r8 = v4171;

    // 0x180aa9b6b: xor r8, r11
    r8 = t132;

    // 0x180aa9b6e: imul r8, r11
    r8 = t133;

    // 0x180aa9b72: mov rcx, r8
    rcx = v4413;

    // 0x180aa9b75: shr rcx, 0x3c
    rcx = t134;

    // 0x180aa9b79: mov rsi, r8
    rsi = v4413;

    // 0x180aa9b7c: shr rsi, 0x20
    rsi = t135;

    // 0x180aa9b80: shr rsi, cl
    rsi = t136;

    // 0x180aa9b83: xor rsi, r8
    rsi = t137;

    // 0x180aa9b86: imul rsi, r11
    rsi = t138;

    // 0x180aa9b8a: and bl, r12b
    rbx = t139;

    // 0x180aa9b8d: xor rsi, rax
    rsi = t140;

    // 0x180aa9ba0: sete r11b
    r11 = t141;

    // 0x180aa9bae: xor r9, r8
    r9 = t142;

    // 0x180aa9bb1: imul r9, r8
    r9 = t143;

    // 0x180aa9bb5: mov rcx, r9
    rcx = v4495;

    // 0x180aa9bb8: shr rcx, 0x3c
    rcx = t144;

    // 0x180aa9bbc: mov rsi, r9
    rsi = v4495;

    // 0x180aa9bbf: shr rsi, 0x20
    rsi = t145;

    // 0x180aa9bc3: shr rsi, cl
    rsi = t146;

    // 0x180aa9bcc: xor rsi, r9
    rsi = t147;

    // 0x180aa9bcf: imul rsi, r8
    rsi = t148;

    // 0x180aa9bd3: xor rsi, rax
    rsi = t149;

    // 0x180aa9bd6: mov rax, rsi
    rax = v4544;

    // 0x180aa9bd9: sub rax, rbp
    rax = t150;

    // 0x180aa9bdc: sub rax, r15
    rax = v4553;

    // 0x180aa9bdf: sub rax, r14
    rax = v4561;

    // 0x180aa9be2: sub rax, rdi
    rax = v4569;

    // 0x180aa9bef: add r8, rax
    r8 = t151;

    // 0x180aa9bf2: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180aa9bfb: add rdx, rax
    rdx = t152;

    // 0x180aa9bfe: add rdx, rdi
    rdx = v4608;

    // 0x180aa9c0b: add r12, rdx
    r12 = t153;

    // 0x180aa9c12: add r12, r8
    r12 = v4626;

    // 0x180aa9c15: or r10, r11
    r10 = v4526;

    // 0x180aa9c18: mov rdx, qword ptr [r13 + 0x38]
    rdx = v2050;

    // 0x180aa9c26: imul rbx, rdx
    rbx = t154;

    // 0x180aa9c2e: add rbx, rdx
    rbx = v4653;

    // 0x180aa9c31: mov r14, qword ptr [r13 + 0x78]
    r14 = v2048;

    // 0x180aa9c35: mov r8, qword ptr [r13 + 0xa0]
    r8 = v2055;

    // 0x180aa9c3c: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180aa9c48: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x180aa9c4f: mov rdi, qword ptr [r13 + 0x198]
    rdi = v2729;

    // 0x180aa9c7a: mov rax, qword ptr [rsp + 8]
    rax = v4040;

    // 0x180aa9c7f: or rax, qword ptr [rsp + 0x28]
    rax = v3912;

    // 0x180aa9c97: mov dl, byte ptr [rsp + 4]
    rdx = t155;

    // 0x180aa9c9b: or dl, r15b
    rdx = t155;

    // 0x180aa9c9e: and dl, bl
    rdx = t156;

    // 0x180aa9ca0: xor rbp, qword ptr [r13 + 0x120]
    rbp = t157;

    // 0x180aa9cb1: imul rbx, r14
    rbx = t158;

    // 0x180aa9cb5: sub r14, rbp
    r14 = t159;

    // 0x180aa9cb8: movzx r15d, dl
    r15 = t160;

    // 0x180aa9cbc: or r15, rax
    r15 = v4807;

    // 0x180aa9cbf: imul r14, r15
    r14 = t161;

    // 0x180aa9cc3: sub rbx, rbp
    rbx = t162;

    // 0x180aa9cc6: add rbp, r14
    rbp = t163;

    // 0x180aa9cc9: sub rbx, r14
    rbx = t164;

    // 0x180aa9cd0: add rbx, rbp
    rbx = v4828;

    // 0x180aa9cdd: mov rbp, qword ptr [rsp + 0x58]
    rbp = v2926;

    // 0x180aa9ce2: imul r14, rbp
    r14 = t165;

    // 0x180aa9ce6: sub rbp, r9
    rbp = t166;

    // 0x180aa9ce9: imul rbp, r15
    rbp = t167;

    // 0x180aa9ced: sub r14, r9
    r14 = t168;

    // 0x180aa9cf0: add r9, rbp
    r9 = t169;

    // 0x180aa9cf3: sub r14, rbp
    r14 = t170;

    // 0x180aa9cfa: add r14, r9
    r14 = v4884;

    // 0x180aa9cfd: sub r8, rdi
    r8 = t171;

    // 0x180aa9d0a: mov rcx, qword ptr [rsp + 0x30]
    rcx = v4016;

    // 0x180aa9d1f: setne bl
    rbx = t172;

    // 0x180aa9d22: or bl, al
    rbx = t172;

    // 0x180aa9d24: and bl, r9b
    rbx = t172;

    // 0x180aa9d2b: or r9, r10
    r9 = v4978;

    // 0x180aa9d2e: imul r9, r8
    r9 = v4912;

    // 0x180aa9d32: add r9, rdi
    r9 = t173;

    // 0x180aa9d46: mov rax, qword ptr [rsp + 0x10]
    rax = v4677;

    // 0x180aa9d4b: imul rdi, rax
    rdi = t174;

    // 0x180aa9d53: add rdi, rax
    rdi = v5012;

    // 0x180aa9d67: add rdx, qword ptr [rsp + 0x40]
    rdx = t175;

    // 0x180aa9d6c: mov r9, qword ptr [rsp + 0x48]
    r9 = v3551;

    // 0x180aa9d71: imul rdx, r9
    rdx = t176;

    // 0x180aa9d75: mov rax, qword ptr [rsp + 0x20]
    rax = v4595;

    // 0x180aa9d7a: add rdx, rax
    rdx = t177;

    // 0x180aa9d87: sub rdi, rdx
    rdi = t178;

    // 0x180aa9d94: add r8, rdx
    r8 = t179;

    // 0x180aa9d9b: add r8, rdi
    r8 = v5079;

    // 0x180aa9dc0: add rdx, rsi
    rdx = t180;

    // 0x180aa9dd4: add rsi, rdx
    rsi = v5139;

    // 0x180aa9de8: mov rsi, qword ptr [rsp + 0x60]
    rsi = v3168;

    // 0x180aa9ded: imul rax, rsi
    rax = t181;

    // 0x180aa9dfb: imul rdx, rsi
    rdx = t182;

    // 0x180aa9e09: add rsi, rdx
    rsi = t183;

    // 0x180aa9e0c: imul rsi, qword ptr [rsp + 0x50]
    rsi = v5182;

    // 0x180aa9e12: sub rdx, rsi
    rdx = t184;

    // 0x180aa9e1f: add rdi, rdx
    rdi = t185;

    // 0x180aa9e22: imul rdi, r9
    rdi = t186;

    // 0x180aa9e26: sub rdx, rdi
    rdx = t187;

    // 0x180aa9e33: add r8, rdx
    r8 = t188;

    // 0x180aa9e3c: sub rdx, r8
    rdx = v5216;

    // 0x180aa9e49: add r9, rdx
    r9 = t189;

    // 0x180aa9e50: add rax, qword ptr [r13 + 0x50]
    rax = t190;

    // 0x180aa9e54: add rax, rsi
    rax = t191;

    // 0x180aa9e57: add rax, rdi
    rax = t192;

    // 0x180aa9e5a: add rax, r8
    rax = v5276;

    // 0x180aa9e5d: add rax, r9
    rax = v5284;

    // 0x180aa9e6a: add rdx, rax
    rdx = t193;

    // 0x180aa9e6d: add rdx, r12
    rdx = t194;

    // 0x180aa9e70: mov r12, r13
    r12 = v2803;

    // 0x180aa9e77: pop rbp
    rbp = v2057;

    // 0x1803f33f4: mov rsp, r12
    rsp = v5318;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4665;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4848;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4904;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v4991;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5022;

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

    // 0x180198963: mov rdi, rcx
    rdi = v5360;

    // 0x180198970: mov r8, rcx
    r8 = v5360;

    // 0x180198973: imul r8, rax
    r8 = t195;

    // 0x180198977: mov r14, r8
    r14 = v5498;

    // 0x18019897a: shr r14, 0x20
    r14 = t196;

    // 0x18019897e: mov rcx, r8
    rcx = v5498;

    // 0x180198981: shr rcx, 0x3c
    rcx = t197;

    // 0x180198985: shr r14, cl
    r14 = t198;

    // 0x180198988: mov rsi, rdx
    rsi = v5362;

    // 0x18019898b: xor r14, r8
    r14 = t199;

    // 0x18019898e: imul r14, rax
    r14 = t200;

    // 0x180198992: xor r14, rdi
    r14 = t201;

    // 0x18019899f: imul rax, r14
    rax = t202;

    // 0x1801989aa: neg rax
    rax = t203;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t204;

    // 0x1801989c6: neg rax
    rax = t205;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t206;

    // 0x1801989e2: neg rax
    rax = t207;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t208;

    // 0x180198a01: xor r8, rdi
    r8 = t209;

    // 0x180198a04: xor r8, rax
    r8 = t210;

    // 0x180198a11: imul rax, r14
    rax = t211;

    // 0x180198a1c: sub r9, rax
    r9 = t212;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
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
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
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
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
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
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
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
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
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
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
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

    // 0x1803d4044: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801df243: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801df251: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801df266: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180aa95df: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aa96b1: mov qword ptr [rsp + 0x58], r10
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x180aa9727: cmp r9, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x180aa9732: and ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x180aa9734: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fee2f = t306;
    *(uint8_t*)0x7fff001fee2e = t307;
    *(uint8_t*)0x7fff001fee2d = t308;
    *(uint8_t*)0x7fff001fee2c = t309;
    *(uint8_t*)0x7fff001fee2b = t310;
    *(uint8_t*)0x7fff001fee2a = t311;
    *(uint8_t*)0x7fff001fee29 = t312;
    *(uint64_t*)0x7fff001fee28 = v3168;

    // 0x180aa9747: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x14dfc4c015707161;

    // 0x180aa974a: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fedcf = 0x0;

    // 0x180aa975b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x14dfc4c015707162;

    // 0x180aa976c: mov byte ptr [rsp + 6], cl
    *(uint8_t*)0x7fff001fedce = 0x72;

    // 0x180aa97a1: mov qword ptr [rsp + 0x50], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3282;

    // 0x180aa9880: setne byte ptr [rsp + 4]
    *(uint8_t*)0x7fff001fedcc = t313;
    *(uint8_t*)0x7fff001fedcc = t313;

    // 0x180aa9885: and ecx, edx
    *(bytes<0>*)<sym> = t314;

    // 0x180aa988a: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fee17 = t315;
    *(uint8_t*)0x7fff001fee16 = t316;
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee14 = t318;
    *(uint8_t*)0x7fff001fee13 = t319;
    *(uint8_t*)0x7fff001fee12 = t320;
    *(uint8_t*)0x7fff001fee11 = t321;
    *(uint64_t*)0x7fff001fee10 = v3551;

    // 0x180aa98c3: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v3622;

    // 0x180aa98ec: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa83e08cc3af5ee2b;

    // 0x180aa98ef: setb byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fedcd = 0x1;

    // 0x180aa98fe: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa83e08cc3af5ee2c;

    // 0x180aa99c3: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3912;

    // 0x180aa99cf: mov qword ptr [rsp + 0x38], rdi
    *(uint8_t*)0x7fff001fee07 = 0x4f;
    *(uint8_t*)0x7fff001fee06 = 0xbf;
    *(uint8_t*)0x7fff001fee05 = 0xfa;
    *(uint8_t*)0x7fff001fee04 = 0xeb;
    *(uint8_t*)0x7fff001fee03 = 0x9e;
    *(uint8_t*)0x7fff001fee02 = 0x9f;
    *(uint8_t*)0x7fff001fee01 = 0x3e;
    *(uint64_t*)0x7fff001fee00 = v3929;

    // 0x180aa9a15: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fedff = 0x4d;
    *(uint8_t*)0x7fff001fedfe = 0x2;
    *(uint8_t*)0x7fff001fedfd = 0xc3;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x9b;
    *(uint8_t*)0x7fff001fedfa = 0x24;
    *(uint8_t*)0x7fff001fedf9 = 0x28;
    *(uint64_t*)0x7fff001fedf8 = v4016;

    // 0x180aa9a2a: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedd0 = v4040;

    // 0x180aa9a7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9a3897b0b5747a70;

    // 0x180aa9a82: mov qword ptr [rsp + 0x18], r10
    *(uint8_t*)0x7fff001fede7 = 0x6b;
    *(uint8_t*)0x7fff001fede6 = 0xd7;
    *(uint8_t*)0x7fff001fede5 = 0x63;
    *(uint8_t*)0x7fff001fede4 = 0x2b;
    *(uint8_t*)0x7fff001fede3 = 0xef;
    *(uint8_t*)0x7fff001fede2 = 0x1e;
    *(uint8_t*)0x7fff001fede1 = 0x23;
    *(uint64_t*)0x7fff001fede0 = v3891;

    // 0x180aa9b9d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x180aa9bf6: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fedef = 0x44;
    *(uint8_t*)0x7fff001fedee = 0xe8;
    *(uint8_t*)0x7fff001feded = 0xb1;
    *(uint8_t*)0x7fff001fedec = 0xdc;
    *(uint8_t*)0x7fff001fedeb = 0x17;
    *(uint8_t*)0x7fff001fedea = 0xee;
    *(uint8_t*)0x7fff001fede9 = 0x14;
    *(uint64_t*)0x7fff001fede8 = v4595;

    // 0x180aa9c43: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001feddf = t330;
    *(uint8_t*)0x7fff001fedde = t331;
    *(uint8_t*)0x7fff001feddd = t332;
    *(uint8_t*)0x7fff001feddc = t333;
    *(uint8_t*)0x7fff001feddb = t334;
    *(uint8_t*)0x7fff001fedda = t335;
    *(uint8_t*)0x7fff001fedd9 = t336;
    *(uint64_t*)0x7fff001fedd8 = v4677;

    // 0x180aa9c56: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v4638;

    // 0x180aa9c5a: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
    *(uint64_t*)0x7fff001fee78 = v4665;

    // 0x180aa9c84: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4737;

    // 0x180aa9cb8: movzx r15d, dl
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x180aa9d14: mov qword ptr [r13 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t353;
    *(uint8_t*)0x7fff001feebe = t354;
    *(uint8_t*)0x7fff001feebd = t355;
    *(uint8_t*)0x7fff001feebc = t356;
    *(uint8_t*)0x7fff001feebb = t357;
    *(uint8_t*)0x7fff001feeba = t358;
    *(uint8_t*)0x7fff001feeb9 = t359;
    *(uint64_t*)0x7fff001feeb8 = v4848;

    // 0x180aa9d18: mov qword ptr [r13 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t360;
    *(uint8_t*)0x7fff001feec6 = t361;
    *(uint8_t*)0x7fff001feec5 = t362;
    *(uint8_t*)0x7fff001feec4 = t363;
    *(uint8_t*)0x7fff001feec3 = t364;
    *(uint8_t*)0x7fff001feec2 = t365;
    *(uint8_t*)0x7fff001feec1 = t366;
    *(uint64_t*)0x7fff001feec0 = v4904;

    // 0x180aa9d35: mov qword ptr [r13 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t367;
    *(uint8_t*)0x7fff001feee6 = t368;
    *(uint8_t*)0x7fff001feee5 = t369;
    *(uint8_t*)0x7fff001feee4 = t370;
    *(uint8_t*)0x7fff001feee3 = t371;
    *(uint8_t*)0x7fff001feee2 = t372;
    *(uint8_t*)0x7fff001feee1 = t373;
    *(uint64_t*)0x7fff001feee0 = v4991;

    // 0x180aa9d56: mov qword ptr [r13 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t374;
    *(uint8_t*)0x7fff001fef0e = t375;
    *(uint8_t*)0x7fff001fef0d = t376;
    *(uint8_t*)0x7fff001fef0c = t377;
    *(uint8_t*)0x7fff001fef0b = t378;
    *(uint8_t*)0x7fff001fef0a = t379;
    *(uint8_t*)0x7fff001fef09 = t380;
    *(uint64_t*)0x7fff001fef08 = v5022;

    // 0x180aa9d9e: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t381;
    *(uint8_t*)0x7fff001fefde = t382;
    *(uint8_t*)0x7fff001fefdd = t383;
    *(uint8_t*)0x7fff001fefdc = t384;
    *(uint8_t*)0x7fff001fefdb = t385;
    *(uint8_t*)0x7fff001fefda = t386;
    *(uint8_t*)0x7fff001fefd9 = t387;
    *(uint64_t*)0x7fff001fefd8 = v5091;

    // 0x180aa9daf: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5110;

    // 0x180aa9dd7: mov qword ptr [r13 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v5147;

    // 0x1803f33f7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803f33fc;

    // 0x1803f3404: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3409;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t388;
    *(uint8_t*)0x7fff001feff6 = t389;
    *(uint8_t*)0x7fff001feff5 = t390;
    *(uint8_t*)0x7fff001feff4 = t391;
    *(uint8_t*)0x7fff001feff3 = t392;
    *(uint8_t*)0x7fff001feff2 = t393;
    *(uint8_t*)0x7fff001feff1 = t394;
    *(uint64_t*)0x7fff001feff0 = v5368;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t395;
    *(uint8_t*)0x7fff001fefee = t396;
    *(uint8_t*)0x7fff001fefed = t397;
    *(uint8_t*)0x7fff001fefec = t398;
    *(uint8_t*)0x7fff001fefeb = t399;
    *(uint8_t*)0x7fff001fefea = t400;
    *(uint8_t*)0x7fff001fefe9 = t401;
    *(uint64_t*)0x7fff001fefe8 = v5372;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t402;
    *(uint8_t*)0x7fff001fefe6 = t403;
    *(uint8_t*)0x7fff001fefe5 = t404;
    *(uint8_t*)0x7fff001fefe4 = t405;
    *(uint8_t*)0x7fff001fefe3 = t406;
    *(uint8_t*)0x7fff001fefe2 = t407;
    *(uint8_t*)0x7fff001fefe1 = t408;
    *(uint64_t*)0x7fff001fefe0 = v5388;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t409;
    *(uint8_t*)0x7fff001fefde = t410;
    *(uint8_t*)0x7fff001fefdd = t411;
    *(uint8_t*)0x7fff001fefdc = t412;
    *(uint8_t*)0x7fff001fefdb = t413;
    *(uint8_t*)0x7fff001fefda = t414;
    *(uint8_t*)0x7fff001fefd9 = t415;
    *(uint64_t*)0x7fff001fefd8 = v5346;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t416;
    *(uint8_t*)0x7fff001fefd6 = t417;
    *(uint8_t*)0x7fff001fefd5 = t418;
    *(uint8_t*)0x7fff001fefd4 = t419;
    *(uint8_t*)0x7fff001fefd3 = t420;
    *(uint8_t*)0x7fff001fefd2 = t421;
    *(uint8_t*)0x7fff001fefd1 = t422;
    *(uint64_t*)0x7fff001fefd0 = v5380;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xcaf505683d131c8a: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t423;
    *(uint8_t*)0x88afea8a9047f19c = t423;

    // 0xcaf505683d131c8c: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t424;
    *(uint8_t*)0x88afea8a9047f19c = t424;

    // 0xcaf505683d131c8e: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t425;
    *(uint8_t*)0x88afea8a9047f19c = t425;

    // 0xcaf505683d131c90: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t426;
    *(uint8_t*)0x88afea8a9047f19c = t426;

    // 0xcaf505683d131c92: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t427;
    *(uint8_t*)0x88afea8a9047f19c = t427;

    // 0xcaf505683d131c94: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t428;
    *(uint8_t*)0x88afea8a9047f19c = t428;

    // 0xcaf505683d131c96: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t429;
    *(uint8_t*)0x88afea8a9047f19c = t429;

    // 0xcaf505683d131c98: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t430;
    *(uint8_t*)0x88afea8a9047f19c = t430;

    // 0xcaf505683d131c9a: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t431;
    *(uint8_t*)0x88afea8a9047f19c = t431;

    // 0xcaf505683d131c9c: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t432;
    *(uint8_t*)0x88afea8a9047f19c = t432;

    // 0xcaf505683d131c9e: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t433;
    *(uint8_t*)0x88afea8a9047f19c = t433;

    // 0xcaf505683d131ca0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t434;
    *(uint8_t*)0x88afea8a9047f19c = t434;

    // 0xcaf505683d131ca2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t435;
    *(uint8_t*)0x88afea8a9047f19c = t435;

    // 0xcaf505683d131ca4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t436;
    *(uint8_t*)0x88afea8a9047f19c = t436;

    // 0xcaf505683d131ca6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t437;
    *(uint8_t*)0x88afea8a9047f19c = t437;

    // 0xcaf505683d131ca8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t438;
    *(uint8_t*)0x88afea8a9047f19c = t438;

    // 0xcaf505683d131caa: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t439;
    *(uint8_t*)0x88afea8a9047f19c = t439;

    // 0xcaf505683d131cac: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t440;
    *(uint8_t*)0x88afea8a9047f19c = t440;

    // 0xcaf505683d131cae: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t441;
    *(uint8_t*)0x88afea8a9047f19c = t441;

    // 0xcaf505683d131cb0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t442;
    *(uint8_t*)0x88afea8a9047f19c = t442;

    // 0xcaf505683d131cb2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t443;
    *(uint8_t*)0x88afea8a9047f19c = t443;

    // 0xcaf505683d131cb4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t444;
    *(uint8_t*)0x88afea8a9047f19c = t444;

    // 0xcaf505683d131cb6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t445;
    *(uint8_t*)0x88afea8a9047f19c = t445;

    // 0xcaf505683d131cb8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t446;
    *(uint8_t*)0x88afea8a9047f19c = t446;

    // 0xcaf505683d131cba: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t447;
    *(uint8_t*)0x88afea8a9047f19c = t447;

    // 0xcaf505683d131cbc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t448;
    *(uint8_t*)0x88afea8a9047f19c = t448;

    // 0xcaf505683d131cbe: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t449;
    *(uint8_t*)0x88afea8a9047f19c = t449;

    // 0xcaf505683d131cc0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t450;
    *(uint8_t*)0x88afea8a9047f19c = t450;

    // 0xcaf505683d131cc2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t451;
    *(uint8_t*)0x88afea8a9047f19c = t451;

    // 0xcaf505683d131cc4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t452;
    *(uint8_t*)0x88afea8a9047f19c = t452;

    // 0xcaf505683d131cc6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t453;
    *(uint8_t*)0x88afea8a9047f19c = t453;

    // 0xcaf505683d131cc8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t454;
    *(uint8_t*)0x88afea8a9047f19c = t454;

    // 0xcaf505683d131cca: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t455;
    *(uint8_t*)0x88afea8a9047f19c = t455;

    // 0xcaf505683d131ccc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t456;
    *(uint8_t*)0x88afea8a9047f19c = t456;

    // 0xcaf505683d131cce: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t457;
    *(uint8_t*)0x88afea8a9047f19c = t457;

    // 0xcaf505683d131cd0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t458;
    *(uint8_t*)0x88afea8a9047f19c = t458;

    // 0xcaf505683d131cd2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t459;
    *(uint8_t*)0x88afea8a9047f19c = t459;

    // 0xcaf505683d131cd4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t460;
    *(uint8_t*)0x88afea8a9047f19c = t460;

    // 0xcaf505683d131cd6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t461;
    *(uint8_t*)0x88afea8a9047f19c = t461;

    // 0xcaf505683d131cd8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t462;
    *(uint8_t*)0x88afea8a9047f19c = t462;

    // 0xcaf505683d131cda: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t463;
    *(uint8_t*)0x88afea8a9047f19c = t463;

    // 0xcaf505683d131cdc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t464;
    *(uint8_t*)0x88afea8a9047f19c = t464;

    // 0xcaf505683d131cde: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t465;
    *(uint8_t*)0x88afea8a9047f19c = t465;
```
