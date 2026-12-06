# Devirtualized pseudocode — chain driver_14049b2b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b2b6` |
| seed | `0x7b9fca722fb9cbd1` |
| insns_emulated | `3825` |
| expected_insns | `927` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7019ba1e41440c4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 6861 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1042 |
| constant-only writes after fold  | 1042 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1f568a3a64c8e4cc
   rcx = 0xad7ca17146398391
   rdx = 0x0
   r12 = 0xc677df3962ef9f6b
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x7019ba1e41440c50
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2805)
    t2 = zext<?>(v2965)
    t3 = zext<?>(v2968)
    t4 = zext<?>(v2993)
    t5 = zext<?>(v2998)
    t6 = zext<?>(v3019)
    t7 = zext<?>(v3022)
    t8 = zext<?>(v3031)
    t9 = zext<?>(v3034)
   t10 = zext<?>(v3043)
   t11 = zext<?>(v3051)
   t12 = zext<?>(v3065)
   t13 = concat(0x0, (((~(v3127) & ~(v3131)) == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((~(v3144) & ~(v3148)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3160)
   t16 = zext<?>(v3187)
   t17 = zext<?>(v3196)
   t18 = zext<?>(v3205)
   t19 = zext<?>(v3214)
   t20 = zext<?>(v3222)
   t21 = (v3272 ^ v3270)
   t22 = (v3276 * v3270)
   t23 = (v3287 >> 0x3c)
   t24 = (v3296 >> 0x20)
   t25 = (v3298 >> (zext<64>(extract<7:0>(v3289)) & 0x3f))
   t26 = (v3305 ^ v3283)
   t27 = (v3312 * v3270)
   t28 = (v3325 ^ v3323)
   t29 = (v3327 * v3323)
   t30 = (v3338 >> 0x3c)
   t31 = (v3347 >> 0x20)
   t32 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t33 = (v3356 ^ v3334)
   t34 = (v3363 * v3323)
   t35 = (v3319 ^ v3370)
   t36 = (v3383 ^ v3381)
   t37 = (v3396 * v3381)
   t38 = (v3407 >> 0x3c)
   t39 = (v3416 >> 0x20)
   t40 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t41 = (v3432 ^ v3374)
   t42 = (v3425 ^ v3403)
   t43 = (v3441 * v3381)
   t44 = (v3448 ^ v3370)
   t45 = (v3470 ^ v3463)
   t46 = (v3472 | v3434)
   t47 = concat(extract<63:8>(v3479), ((v3484 == 1) ? 0x1 : 0x0))
   t48 = (v3490 ^ v3488)
   t49 = (v3492 * v3488)
   t50 = (v3503 >> 0x3c)
   t51 = (v3512 >> 0x20)
   t52 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t53 = (v3521 ^ v3499)
   t54 = (v3528 * v3488)
   t55 = concat(extract<63:8>(v3479), 0x0)
   t56 = (v3535 ^ v3370)
   t57 = concat(0x0, ((v3561 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3983)
   t59 = (v3999 - v3984)
   t60 = (v3975 + v4001)
   t61 = (v4023 - v3984)
   t62 = (v4030 - v4017)
   t63 = (v4046 + v4038)
   t64 = (v4017 + v3984)
   t65 = (v4121 ^ v4119)
   t66 = (v4123 * v4119)
   t67 = (v4134 >> 0x3c)
   t68 = (v4143 >> 0x20)
   t69 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t70 = (v4152 ^ v4130)
   t71 = (v4169 * v4119)
   t72 = (v4182 ^ v4180)
   t73 = (v4184 * v4180)
   t74 = (v4195 >> 0x3c)
   t75 = (v4204 >> 0x20)
   t76 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t77 = (v4213 ^ v4191)
   t78 = (v4220 * v4180)
   t79 = (v4227 ^ v4176)
   t80 = (v4238 + v4231)
   t81 = (v4250 ^ v4248)
   t82 = (v4252 * v4248)
   t83 = (v4263 >> 0x3c)
   t84 = (v4272 >> 0x20)
   t85 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t86 = (v4281 ^ v4259)
   t87 = (v4288 * v4248)
   t88 = (v4295 ^ v4176)
   t89 = (v4308 ^ v4306)
   t90 = (v4310 * v4306)
   t91 = (v4321 >> 0x3c)
   t92 = (v4330 >> 0x20)
   t93 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t94 = (v4346 ^ v4299)
   t95 = (v4339 ^ v4317)
   t96 = (v4355 * v4306)
   t97 = (v4362 ^ v4176)
   t98 = (v4373 ^ v4366)
   t99 = (v4375 | v4348)
  t100 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
  t101 = (v3773 ^ v4419)
  t102 = (v4421 * v4419)
  t103 = (v4432 >> 0x3c)
  t104 = (v4441 >> 0x20)
  t105 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
  t106 = (v4450 ^ v4428)
  t107 = (v4466 * v4419)
  t108 = (v4473 ^ v4176)
  t109 = concat(0x0, ((v4499 == 1) ? 0x1 : 0x0))
  t110 = (v4507 ^ v4503)
  t111 = (v4509 * v4503)
  t112 = (v4520 >> 0x3c)
  t113 = (v4529 >> 0x20)
  t114 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
  t115 = zext<?>(v4545)
  t116 = (v4546 * v4240)
  t117 = (v4538 ^ v4516)
  t118 = (v4557 * v4503)
  t119 = (v4570 ^ v4568)
  t120 = (v4572 * v4568)
  t121 = (v4583 >> 0x3c)
  t122 = (v4592 >> 0x20)
  t123 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
  t124 = (v4601 ^ v4579)
  t125 = (v4608 * v4568)
  t126 = (v4564 ^ v4615)
  t127 = (v4628 ^ v4626)
  t128 = (v4630 * v4626)
  t129 = (v4641 >> 0x3c)
  t130 = (v4650 >> 0x20)
  t131 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
  t132 = (v4666 ^ v4619)
  t133 = (v4659 ^ v4637)
  t134 = (v4675 * v4626)
  t135 = (v4682 ^ v4615)
  t136 = (v4693 ^ v4686)
  t137 = (v4695 | v4668)
  t138 = (v4711 ^ v4709)
  t139 = (v4715 * v4709)
  t140 = (v4726 >> 0x3c)
  t141 = (v4735 >> 0x20)
  t142 = (v4737 >> (zext<64>(extract<7:0>(v4728)) & 0x3f))
  t143 = (v4744 ^ v4722)
  t144 = (v4751 * v4709)
  t145 = (v4758 ^ v4615)
  t146 = (v4769 ^ v4762)
  t147 = (v4789 - v4553)
  t148 = (v4791 + 0x50200)
  t149 = (v4771 | v4702)
  t150 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
  t151 = (v4713 ^ v4833)
  t152 = (v4835 * v4833)
  t153 = (v4846 >> 0x3c)
  t154 = (v4855 >> 0x20)
  t155 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t156 = zext<?>(v4871)
  t157 = (v4864 ^ v4842)
  t158 = (v4879 * v4833)
  t159 = (v4886 ^ v4615)
  t160 = (v4809 + v4553)
  t161 = (v4905 - v4897)
  t162 = (v4915 + v4907)
  t163 = (v4917 * v4872)
  t164 = (v4925 + v4897)
  t165 = (v5209 - v4931)
  t166 = (v5336 - v4931)
  t167 = (v5338 - v5232)
  t168 = (v5354 + v5346)
  t169 = (v5386 ^ v5394)
  t170 = (v5394 ^ v5414)
  t171 = (v5416 * v5414)
  t172 = (v5427 >> 0x3c)
  t173 = (v5436 >> 0x20)
  t174 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t175 = (v5445 ^ v5423)
  t176 = (v5452 * v5414)
  t177 = (v5459 ^ v3370)
  t178 = (v5474 + v4931)
  t179 = (v5463 - v4931)
  t180 = (v5484 - v5232)
  t181 = (v5530 - v5476)
  t182 = (v5552 + v5544)
  t183 = (v5476 + v3667)
  t184 = (v5578 + v5570)
  t185 = (v5611 * v5613)
  t186 = (v5619 * v5613)
  t187 = (v5625 + v4890)
  t188 = (v4929 | v4807)
  t189 = (v5706 * v5708)
  t190 = (v5751 * v5734)
  t191 = (v5757 * v5736)
  t192 = (v5753 + v5759)
  t193 = (v5763 * v5660)
  t194 = (v5803 * v5786)
  t195 = (v5809 * v5788)
  t196 = (v5805 + v5811)
  t197 = (v5826 * v5660)
  t198 = (v5696 - v5645)
  t199 = (v5851 * v5660)
  t200 = (v5635 * v5660)
  t201 = (v5891 * v5660)
  t202 = (v5908 * v5708)
  t203 = (v5921 * v5915)
  t204 = (v5923 + v5710)
  t205 = (v5915 * v5935)
  t206 = (v5919 * v5708)
  t207 = (v5941 + v5396)
  t208 = (v5945 + v5937)
  t209 = (v5927 + v5963)
  t210 = (v5937 - v5963)
  t211 = (v5983 * v5708)
  t212 = (v5989 * v5708)
  t213 = (v5985 + v5975)
  t214 = (v5991 + v5975)
  t215 = (v6033 * v6035)
  t216 = (v6037 - v6041)
  t217 = (v5662 * v6043)
  t218 = (v6051 + v6041)
  t219 = (v5692 - v5893)
  t220 = (v6071 + v6063)
  t221 = (v6063 - v6083)
  t222 = (v5889 + v6098)
  t223 = (v6137 + v6129)
  t224 = (v6172 + v6164)
  t225 = -(v6055)
  t226 = (v6211 * v6035)
  t227 = (v6215 - v6055)
  t228 = (v6219 - v6207)
  t229 = (v6239 * v6035)
  t230 = (v6241 - v6055)
  t231 = (v6245 - v6207)
  t232 = (v6213 - v6055)
  t233 = (v6273 - v6207)
  t234 = (v6393 * v5736)
  t235 = (v6395 + v3693)
  t236 = (v6399 + v6407)
  t237 = (v5759 - v6407)
  t238 = (v6425 + v5645)
  t239 = concat(0x0, ((v4825 == 0) ? 0x1 : 0x0))
  t240 = zext<?>(v6445)
  t241 = (v6459 - v2996)
  t242 = (v6474 + v6466)
  t243 = (v6492 - v5836)
  t244 = -(v6427)
  t245 = (v6592 + v6409)
  t246 = (v6626 - v6628)
  t247 = (v6675 * v5788)
  t248 = (v6677 + v6681)
  t249 = (v6683 + v5836)
  t250 = (v6699 * v6681)
  t251 = (v6691 + v6515)
  t252 = (v6701 + v6713)
  t253 = (v6715 - v6515)
  t254 = (v6490 + v6537)
  t255 = (v6519 - v6537)
  t256 = (v6527 - v6537)
  t257 = (v6207 + v6055)
  t258 = (v7130 * v7132)
  t259 = (v7132 - v7123)
  t260 = (v7138 + v7146)
  t261 = (v7134 - v7158)
  t262 = (v7162 - v7123)
  t263 = (v7170 + v7146)
  t264 = (v7158 + v7123)
  t265 = (v7222 + v7214)
  t266 = (v7255 * v7257)
  t267 = (v7259 - v7263)
  t268 = (v7257 + v7277)
  t269 = -(v7277)
  t270 = (v7324 - v7326)
  t271 = (v7336 + v7328)
  t272 = (v7358 - v7350)
  t273 = (v7350 + v3667)
  t274 = (v7380 + v7372)
  t275 = (v7411 + v5893)
  t276 = (v7419 + v6083)
  t277 = (v7461 + v7459)
  t278 = (v7463 + v5592)
  t279 = (v7633 * v7631)
  t280 = (v7639 >> 0x20)
  t281 = (v7648 >> 0x3c)
  t282 = (v7641 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t283 = (v7657 ^ v7635)
  t284 = (v7664 * v7631)
  t285 = (v7671 ^ v7629)
  t286 = (v7682 * v7675)
  t287 = (v7688 ^ v7629)
  t288 = (v7690 ^ v7684)
  t289 = (v7704 * v7675)
  t290 = (v7710 ^ v7706)
  t291 = (v7719 * v7675)
  t292 = (v7725 - v7721)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2403)
  t357 = extract<55:48>(v2403)
  t358 = extract<47:40>(v2403)
  t359 = extract<39:32>(v2403)
  t360 = extract<31:24>(v2403)
  t361 = extract<23:16>(v2403)
  t362 = extract<15:8>(v2403)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2049)
  t371 = extract<55:48>(v2049)
  t372 = extract<47:40>(v2049)
  t373 = extract<39:32>(v2049)
  t374 = extract<31:24>(v2049)
  t375 = extract<23:16>(v2049)
  t376 = extract<15:8>(v2049)
  t377 = extract<63:56>(v2805)
  t378 = extract<55:48>(v2805)
  t379 = extract<47:40>(v2805)
  t380 = extract<39:32>(v2805)
  t381 = extract<31:24>(v2805)
  t382 = extract<23:16>(v2805)
  t383 = extract<15:8>(v2805)
  t384 = extract<31:0>(v2820)
  t385 = (v2965 & 0x7f)
  t386 = extract<31:0>((v2820 + v2820))
  t387 = (v2993 & 0x3f00)
  t388 = extract<31:0>((v2969 * 0x2))
  t389 = (v3019 + v2998)
  t390 = extract<31:0>((v2999 + (v2969 * 0x2)))
  t391 = (v2968 + v2968)
  t392 = (v3022 & 0x3ffe)
  t393 = extract<31:0>(v2996)
  t394 = extract<63:56>(v2996)
  t395 = extract<55:48>(v2996)
  t396 = extract<47:40>(v2996)
  t397 = extract<39:32>(v2996)
  t398 = extract<31:24>(v2996)
  t399 = extract<23:16>(v2996)
  t400 = extract<15:8>(v2996)
  t401 = (v3051 >> 0xe)
  t402 = (extract<15:0>(v3034) - extract<15:0>((v2999 + (v2969 * 0x2))))
  t403 = -(extract<15:0>(v3043))
  t404 = (v3065 + v3065)
  t405 = (v3160 + zext<?>(v3185))
  t406 = (v3187 + extract<31:0>(v3133))
  t407 = (v3196 + extract<31:0>(v3150))
  t408 = (v3205 << 0xe)
  t409 = (v3214 | v3043)
  t410 = extract<63:56>(v3274)
  t411 = extract<55:48>(v3274)
  t412 = extract<47:40>(v3274)
  t413 = extract<39:32>(v3274)
  t414 = extract<31:24>(v3274)
  t415 = extract<23:16>(v3274)
  t416 = extract<15:8>(v3274)
  t417 = extract<63:56>(v3370)
  t418 = extract<55:48>(v3370)
  t419 = extract<47:40>(v3370)
  t420 = extract<39:32>(v3370)
  t421 = extract<31:24>(v3370)
  t422 = extract<23:16>(v3370)
  t423 = extract<15:8>(v3370)
  t424 = (v3546 - v3553)
  t425 = extract<63:56>(v3652)
  t426 = extract<55:48>(v3652)
  t427 = extract<47:40>(v3652)
  t428 = extract<39:32>(v3652)
  t429 = extract<31:24>(v3652)
  t430 = extract<23:16>(v3652)
  t431 = extract<15:8>(v3652)
  t432 = extract<63:56>(v3680)
  t433 = extract<55:48>(v3680)
  t434 = extract<47:40>(v3680)
  t435 = extract<39:32>(v3680)
  t436 = extract<31:24>(v3680)
  t437 = extract<23:16>(v3680)
  t438 = extract<15:8>(v3680)
  t439 = extract<63:56>(v3693)
  t440 = extract<55:48>(v3693)
  t441 = extract<47:40>(v3693)
  t442 = extract<39:32>(v3693)
  t443 = extract<31:24>(v3693)
  t444 = extract<23:16>(v3693)
  t445 = extract<15:8>(v3693)
  t446 = extract<63:56>(v3734)
  t447 = extract<55:48>(v3734)
  t448 = extract<47:40>(v3734)
  t449 = extract<39:32>(v3734)
  t450 = extract<31:24>(v3734)
  t451 = extract<23:16>(v3734)
  t452 = extract<15:8>(v3734)
  t453 = extract<63:56>(v3747)
  t454 = extract<55:48>(v3747)
  t455 = extract<47:40>(v3747)
  t456 = extract<39:32>(v3747)
  t457 = extract<31:24>(v3747)
  t458 = extract<23:16>(v3747)
  t459 = extract<15:8>(v3747)
  t460 = extract<63:56>(v3788)
  t461 = extract<55:48>(v3788)
  t462 = extract<47:40>(v3788)
  t463 = extract<39:32>(v3788)
  t464 = extract<31:24>(v3788)
  t465 = extract<23:16>(v3788)
  t466 = extract<15:8>(v3788)
  t467 = extract<15:8>(v3222)
  t468 = extract<7:0>(v3222)
  t469 = extract<15:0>(v3222)
  t470 = (extract<31:0>(v3693) * 0xa1182a77)
  t471 = extract<63:56>(v3984)
  t472 = extract<55:48>(v3984)
  t473 = extract<47:40>(v3984)
  t474 = extract<39:32>(v3984)
  t475 = extract<31:24>(v3983)
  t476 = extract<23:16>(v3983)
  t477 = extract<15:8>(v3983)
  t478 = extract<63:56>(v4068)
  t479 = extract<55:48>(v4068)
  t480 = extract<47:40>(v4068)
  t481 = extract<39:32>(v4068)
  t482 = extract<31:24>(v4068)
  t483 = extract<23:16>(v4068)
  t484 = extract<15:8>(v4068)
  t485 = (v4477 - v4484)
  t486 = (extract<31:0>(v4501) & extract<31:0>(v4417))
  t487 = ((v4825 == 0) ? 0x1 : 0x0)
  t488 = (extract<31:0>(v4827) & 0x1)
  t489 = extract<63:56>(v5396)
  t490 = extract<55:48>(v5396)
  t491 = extract<47:40>(v5396)
  t492 = extract<39:32>(v5396)
  t493 = extract<31:24>(v5396)
  t494 = extract<23:16>(v5396)
  t495 = extract<15:8>(v5396)
  t496 = extract<63:56>(v5592)
  t497 = extract<55:48>(v5592)
  t498 = extract<47:40>(v5592)
  t499 = extract<39:32>(v5592)
  t500 = extract<31:24>(v5592)
  t501 = extract<23:16>(v5592)
  t502 = extract<15:8>(v5592)
  t503 = extract<63:56>(v5645)
  t504 = extract<55:48>(v5645)
  t505 = extract<47:40>(v5645)
  t506 = extract<39:32>(v5645)
  t507 = extract<31:24>(v5645)
  t508 = extract<23:16>(v5645)
  t509 = extract<15:8>(v5645)
  t510 = extract<63:56>(v5736)
  t511 = extract<55:48>(v5736)
  t512 = extract<47:40>(v5736)
  t513 = extract<39:32>(v5736)
  t514 = extract<31:24>(v5736)
  t515 = extract<23:16>(v5736)
  t516 = extract<15:8>(v5736)
  t517 = extract<63:56>(v5771)
  t518 = extract<55:48>(v5771)
  t519 = extract<47:40>(v5771)
  t520 = extract<39:32>(v5771)
  t521 = extract<31:24>(v5771)
  t522 = extract<23:16>(v5771)
  t523 = extract<15:8>(v5771)
  t524 = extract<63:56>(v5788)
  t525 = extract<55:48>(v5788)
  t526 = extract<47:40>(v5788)
  t527 = extract<39:32>(v5788)
  t528 = extract<31:24>(v5788)
  t529 = extract<23:16>(v5788)
  t530 = extract<15:8>(v5788)
  t531 = extract<63:56>(v5811)
  t532 = extract<55:48>(v5811)
  t533 = extract<47:40>(v5811)
  t534 = extract<39:32>(v5811)
  t535 = extract<31:24>(v5811)
  t536 = extract<23:16>(v5811)
  t537 = extract<15:8>(v5811)
  t538 = extract<63:56>(v5836)
  t539 = extract<55:48>(v5836)
  t540 = extract<47:40>(v5836)
  t541 = extract<39:32>(v5836)
  t542 = extract<31:24>(v5836)
  t543 = extract<23:16>(v5836)
  t544 = extract<15:8>(v5836)
  t545 = extract<63:56>(v5859)
  t546 = extract<55:48>(v5859)
  t547 = extract<47:40>(v5859)
  t548 = extract<39:32>(v5859)
  t549 = extract<31:24>(v5859)
  t550 = extract<23:16>(v5859)
  t551 = extract<15:8>(v5859)
  t552 = extract<63:56>(v5874)
  t553 = extract<55:48>(v5874)
  t554 = extract<47:40>(v5874)
  t555 = extract<39:32>(v5874)
  t556 = extract<31:24>(v5874)
  t557 = extract<23:16>(v5874)
  t558 = extract<15:8>(v5874)
  t559 = extract<63:56>(v5893)
  t560 = extract<55:48>(v5893)
  t561 = extract<47:40>(v5893)
  t562 = extract<39:32>(v5893)
  t563 = extract<31:24>(v5893)
  t564 = extract<23:16>(v5893)
  t565 = extract<15:8>(v5893)
  t566 = extract<63:56>(v6083)
  t567 = extract<55:48>(v6083)
  t568 = extract<47:40>(v6083)
  t569 = extract<39:32>(v6083)
  t570 = extract<31:24>(v6083)
  t571 = extract<23:16>(v6083)
  t572 = extract<15:8>(v6083)
  t573 = extract<63:56>(v6055)
  t574 = extract<55:48>(v6055)
  t575 = extract<47:40>(v6055)
  t576 = extract<39:32>(v6055)
  t577 = extract<31:24>(v6055)
  t578 = extract<23:16>(v6055)
  t579 = extract<15:8>(v6055)
  t580 = extract<63:56>(v6369)
  t581 = extract<55:48>(v6369)
  t582 = extract<47:40>(v6369)
  t583 = extract<39:32>(v6369)
  t584 = extract<31:24>(v6369)
  t585 = extract<23:16>(v6369)
  t586 = extract<15:8>(v6369)
  t587 = extract<63:56>(v6359)
  t588 = extract<55:48>(v6359)
  t589 = extract<47:40>(v6359)
  t590 = extract<39:32>(v6359)
  t591 = extract<31:24>(v6359)
  t592 = extract<23:16>(v6359)
  t593 = extract<15:8>(v6359)
  t594 = zext<?>(v6444)
  t595 = extract<63:56>(v6494)
  t596 = extract<55:48>(v6494)
  t597 = extract<47:40>(v6494)
  t598 = extract<39:32>(v6494)
  t599 = extract<31:24>(v6494)
  t600 = extract<23:16>(v6494)
  t601 = extract<15:8>(v6494)
  t602 = extract<63:56>(v6559)
  t603 = extract<55:48>(v6559)
  t604 = extract<47:40>(v6559)
  t605 = extract<39:32>(v6559)
  t606 = extract<31:24>(v6559)
  t607 = extract<23:16>(v6559)
  t608 = extract<15:8>(v6559)
  t609 = extract<63:56>(v6596)
  t610 = extract<55:48>(v6596)
  t611 = extract<47:40>(v6596)
  t612 = extract<39:32>(v6596)
  t613 = extract<31:24>(v6596)
  t614 = extract<23:16>(v6596)
  t615 = extract<15:8>(v6596)
  t616 = extract<63:56>(v6656)
  t617 = extract<55:48>(v6656)
  t618 = extract<47:40>(v6656)
  t619 = extract<39:32>(v6656)
  t620 = extract<31:24>(v6656)
  t621 = extract<23:16>(v6656)
  t622 = extract<15:8>(v6656)
  t623 = extract<63:56>(v6763)
  t624 = extract<55:48>(v6763)
  t625 = extract<47:40>(v6763)
  t626 = extract<39:32>(v6763)
  t627 = extract<31:24>(v6763)
  t628 = extract<23:16>(v6763)
  t629 = extract<15:8>(v6763)
  t630 = extract<63:56>(v6832)
  t631 = extract<55:48>(v6832)
  t632 = extract<47:40>(v6832)
  t633 = extract<39:32>(v6832)
  t634 = extract<31:24>(v6832)
  t635 = extract<23:16>(v6832)
  t636 = extract<15:8>(v6832)
  t637 = extract<63:56>(v6851)
  t638 = extract<55:48>(v6851)
  t639 = extract<47:40>(v6851)
  t640 = extract<39:32>(v6851)
  t641 = extract<31:24>(v6851)
  t642 = extract<23:16>(v6851)
  t643 = extract<15:8>(v6851)
  t644 = extract<63:56>(v6888)
  t645 = extract<55:48>(v6888)
  t646 = extract<47:40>(v6888)
  t647 = extract<39:32>(v6888)
  t648 = extract<31:24>(v6888)
  t649 = extract<23:16>(v6888)
  t650 = extract<15:8>(v6888)
  t651 = extract<63:56>(v7236)
  t652 = extract<55:48>(v7236)
  t653 = extract<47:40>(v7236)
  t654 = extract<39:32>(v7236)
  t655 = extract<31:24>(v7236)
  t656 = extract<23:16>(v7236)
  t657 = extract<15:8>(v7236)
  t658 = extract<63:56>(v7305)
  t659 = extract<55:48>(v7305)
  t660 = extract<47:40>(v7305)
  t661 = extract<39:32>(v7305)
  t662 = extract<31:24>(v7305)
  t663 = extract<23:16>(v7305)
  t664 = extract<15:8>(v7305)
  t665 = extract<63:56>(v7390)
  t666 = extract<55:48>(v7390)
  t667 = extract<47:40>(v7390)
  t668 = extract<39:32>(v7390)
  t669 = extract<31:24>(v7390)
  t670 = extract<23:16>(v7390)
  t671 = extract<15:8>(v7390)
  t672 = extract<63:56>(v7525)
  t673 = extract<55:48>(v7525)
  t674 = extract<47:40>(v7525)
  t675 = extract<39:32>(v7525)
  t676 = extract<31:24>(v7525)
  t677 = extract<23:16>(v7525)
  t678 = extract<15:8>(v7525)
  t679 = extract<63:56>(v7557)
  t680 = extract<55:48>(v7557)
  t681 = extract<47:40>(v7557)
  t682 = extract<39:32>(v7557)
  t683 = extract<31:24>(v7557)
  t684 = extract<23:16>(v7557)
  t685 = extract<15:8>(v7557)
  t686 = extract<63:56>(v7555)
  t687 = extract<55:48>(v7555)
  t688 = extract<47:40>(v7555)
  t689 = extract<39:32>(v7555)
  t690 = extract<31:24>(v7555)
  t691 = extract<23:16>(v7555)
  t692 = extract<15:8>(v7555)
  t693 = extract<7:0>(v7721)
  t694 = (0x2 * extract<7:0>(v7721))
  t695 = (0x3 * extract<7:0>(v7721))
  t696 = (0x4 * extract<7:0>(v7721))
  t697 = (0x5 * extract<7:0>(v7721))
  t698 = (0x6 * extract<7:0>(v7721))
  t699 = (0x7 * extract<7:0>(v7721))
  t700 = (0x8 * extract<7:0>(v7721))
  t701 = (0x9 * extract<7:0>(v7721))
  t702 = (0xa * extract<7:0>(v7721))
  t703 = (0xb * extract<7:0>(v7721))
  t704 = (0xc * extract<7:0>(v7721))
  t705 = (0xd * extract<7:0>(v7721))
  t706 = (0xe * extract<7:0>(v7721))
  t707 = (0xf * extract<7:0>(v7721))
  t708 = (0x10 * extract<7:0>(v7721))
  t709 = (0x11 * extract<7:0>(v7721))
  t710 = (0x12 * extract<7:0>(v7721))
  t711 = (0x13 * extract<7:0>(v7721))
  t712 = (0x14 * extract<7:0>(v7721))
  t713 = (0x15 * extract<7:0>(v7721))
  t714 = (0x16 * extract<7:0>(v7721))
  t715 = (0x17 * extract<7:0>(v7721))
  t716 = (0x18 * extract<7:0>(v7721))
  t717 = (0x19 * extract<7:0>(v7721))
  t718 = (0x1a * extract<7:0>(v7721))
  t719 = (0x1b * extract<7:0>(v7721))
  t720 = (0x1c * extract<7:0>(v7721))
  t721 = (0x1d * extract<7:0>(v7721))
  t722 = (0x1e * extract<7:0>(v7721))
  t723 = (0x1f * extract<7:0>(v7721))
  t724 = (0x20 * extract<7:0>(v7721))
  t725 = (0x21 * extract<7:0>(v7721))
  t726 = (0x22 * extract<7:0>(v7721))
  t727 = (0x23 * extract<7:0>(v7721))
  t728 = (0x24 * extract<7:0>(v7721))
  t729 = (0x25 * extract<7:0>(v7721))
  t730 = (0x26 * extract<7:0>(v7721))
  t731 = (0x27 * extract<7:0>(v7721))
  t732 = (0x28 * extract<7:0>(v7721))
  t733 = (0x29 * extract<7:0>(v7721))
  t734 = (0x2a * extract<7:0>(v7721))
  t735 = (0x2b * extract<7:0>(v7721))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d20b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413e5fe8: mov rbp, rsp
    rbp = v2783;

    // 0x1413e5ff2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1413e5ffe: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1413e6006: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1413e600e: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1413e601d: sub rax, rcx
    rax = t1;

    // 0x1413e6081: or r8, rsi
    r8 = v2881;

    // 0x1413e6084: imul r8, rax
    r8 = v2826;

    // 0x1413e6088: mov r11d, r9d
    r11 = t2;

    // 0x1413e608b: and r11d, 0x7f
    r11 = t3;

    // 0x1413e6096: lea ebx, [r9 + r9]
    rbx = t4;

    // 0x1413e609a: mov rsi, r9
    rsi = v2820;

    // 0x1413e609d: and ebx, 0x3f00
    rbx = t5;

    // 0x1413e60a5: mov r13, rdi
    r13 = v2818;

    // 0x1413e60b2: lea ecx, [r9 + r11*2]
    rcx = t6;

    // 0x1413e60b6: add ecx, ebx
    rcx = t7;

    // 0x1413e60b8: lea r14d, [rbx + r11*2]
    r14 = t8;

    // 0x1413e60bc: add r11d, r11d
    r11 = t9;

    // 0x1413e60bf: and ecx, 0x3ffe
    rcx = t10;

    // 0x1413e60c5: mov r15d, esi
    r15 = t11;

    // 0x1413e60cf: shr r15d, 0xe
    r15 = t12;

    // 0x1413e60d3: mov rdi, r12
    rdi = v2673;

    // 0x1413e60f8: seta r13b
    r13 = t13;

    // 0x1413e6103: seta r11b
    r11 = t14;

    // 0x1413e6107: add r12d, r15d
    r12 = t12;

    // 0x1413e610a: add r12d, r12d
    r12 = t15;

    // 0x1413e6119: adc ebx, r12d
    rbx = t16;

    // 0x1413e611c: add ebx, r13d
    rbx = t17;

    // 0x1413e611f: add ebx, r11d
    rbx = t18;

    // 0x1413e6122: shl ebx, 0xe
    rbx = t19;

    // 0x1413e6125: or ebx, ecx
    rbx = t20;

    // 0x1413e614e: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x1413e615f: mov r15, rax
    r15 = v3268;

    // 0x1413e6162: mov r14, rax
    r14 = v3268;

    // 0x1413e6165: xor r15, r11
    r15 = t21;

    // 0x1413e6168: imul r15, r11
    r15 = t22;

    // 0x1413e616c: mov rcx, r15
    rcx = v3283;

    // 0x1413e616f: shr rcx, 0x3c
    rcx = t23;

    // 0x1413e6173: mov rax, r15
    rax = v3283;

    // 0x1413e6176: shr rax, 0x20
    rax = t24;

    // 0x1413e617a: shr rax, cl
    rax = t25;

    // 0x1413e617d: xor rax, r15
    rax = t26;

    // 0x1413e6180: imul rax, r11
    rax = t27;

    // 0x1413e618e: mov r12, r14
    r12 = v3274;

    // 0x1413e6191: xor r12, r11
    r12 = t28;

    // 0x1413e6194: imul r12, r11
    r12 = t29;

    // 0x1413e6198: mov rcx, r12
    rcx = v3334;

    // 0x1413e619b: shr rcx, 0x3c
    rcx = t30;

    // 0x1413e619f: mov r15, r12
    r15 = v3334;

    // 0x1413e61a2: shr r15, 0x20
    r15 = t31;

    // 0x1413e61a6: shr r15, cl
    r15 = t32;

    // 0x1413e61a9: xor r15, r12
    r15 = t33;

    // 0x1413e61ac: imul r15, r11
    r15 = t34;

    // 0x1413e61b0: xor rax, r15
    rax = t35;

    // 0x1413e61bd: mov r12, r14
    r12 = v3274;

    // 0x1413e61c4: xor r12, r11
    r12 = t36;

    // 0x1413e61c7: imul r12, r11
    r12 = t37;

    // 0x1413e61cb: mov rcx, r12
    rcx = v3403;

    // 0x1413e61ce: shr rcx, 0x3c
    rcx = t38;

    // 0x1413e61d2: mov r13, r12
    r13 = v3403;

    // 0x1413e61d5: shr r13, 0x20
    r13 = t39;

    // 0x1413e61d9: shr r13, cl
    r13 = t40;

    // 0x1413e61e6: xor rcx, rax
    rcx = t41;

    // 0x1413e61e9: xor r13, r12
    r13 = t42;

    // 0x1413e61ec: imul r13, r11
    r13 = t43;

    // 0x1413e61f4: xor r13, r15
    r13 = t44;

    // 0x1413e6201: xor rax, r13
    rax = t45;

    // 0x1413e6204: or rax, rcx
    rax = t46;

    // 0x1413e6207: sete al
    rax = t47;

    // 0x1413e6214: mov r12, r14
    r12 = v3274;

    // 0x1413e6217: xor r12, r11
    r12 = t48;

    // 0x1413e621a: imul r12, r11
    r12 = t49;

    // 0x1413e621e: mov rcx, r12
    rcx = v3499;

    // 0x1413e6221: shr rcx, 0x3c
    rcx = t50;

    // 0x1413e6225: mov r13, r12
    r13 = v3499;

    // 0x1413e6228: shr r13, 0x20
    r13 = t51;

    // 0x1413e622c: shr r13, cl
    r13 = t52;

    // 0x1413e622f: xor r13, r12
    r13 = t53;

    // 0x1413e6232: imul r13, r11
    r13 = t54;

    // 0x1413e6236: and al, sil
    rax = t55;

    // 0x1413e6239: xor r13, r15
    r13 = t56;

    // 0x1413e624e: sete cl
    rcx = t57;

    // 0x1413e626b: or r9, rax
    r9 = v3247;

    // 0x1413e626e: or r9, rcx
    r9 = v3611;

    // 0x1413e627b: imul rax, r9
    rax = v3625;

    // 0x1413e6290: imul rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x1413e629f: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1413e62a9: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x1413e62b1: mov r15, qword ptr [rdi + 0x30]
    r15 = v2050;

    // 0x1413e62c7: mov rcx, qword ptr [rdi + 0xa8]
    rcx = v2315;

    // 0x1413e62ce: mov r12, qword ptr [rdi + 0xc0]
    r12 = v2390;

    // 0x1413e62dc: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x1413e62ea: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x1413e6303: mov r9, qword ptr [rdi + 0x120]
    r9 = v2057;

    // 0x1413e6318: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x1413e6326: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x1413e6331: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x1413e6344: mov r14, rdx
    r14 = v2822;

    // 0x1413e6364: imul rax, r10
    rax = v3852;

    // 0x1413e639e: mov r10, qword ptr [rbp - 0x28]
    r10 = v2881;

    // 0x1413e63a2: imul r8, r10
    r8 = v3891;

    // 0x1413e63d3: imul edx, r15d, 0xa1182a77
    rdx = t58;

    // 0x1413e63de: mov r8, r12
    r8 = v3721;

    // 0x1413e63e1: sub r8, rdx
    r8 = t59;

    // 0x1413e63e4: add r11, r8
    r11 = t60;

    // 0x1413e63e7: imul r11, r10
    r11 = v4009;

    // 0x1413e63f8: sub r8, rdx
    r8 = t61;

    // 0x1413e63fb: sub r8, r11
    r8 = t62;

    // 0x1413e6408: add rbx, r8
    rbx = t63;

    // 0x1413e640b: add r11, rdx
    r11 = t64;

    // 0x1413e6412: add rbx, r11
    rbx = v4056;

    // 0x1413e643b: mov rbx, r9
    rbx = v3773;

    // 0x1413e643e: xor rbx, rdi
    rbx = t65;

    // 0x1413e6441: imul rbx, rdi
    rbx = t66;

    // 0x1413e6445: mov rcx, rbx
    rcx = v4130;

    // 0x1413e6448: shr rcx, 0x3c
    rcx = t67;

    // 0x1413e644c: mov r8, rbx
    r8 = v4130;

    // 0x1413e644f: shr r8, 0x20
    r8 = t68;

    // 0x1413e6453: shr r8, cl
    r8 = t69;

    // 0x1413e6463: xor r8, rbx
    r8 = t70;

    // 0x1413e6466: imul r8, rdi
    r8 = t71;

    // 0x1413e6474: mov rdi, r9
    rdi = v3773;

    // 0x1413e6477: xor rdi, rax
    rdi = t72;

    // 0x1413e647a: imul rdi, rax
    rdi = t73;

    // 0x1413e647e: mov rcx, rdi
    rcx = v4191;

    // 0x1413e6481: shr rcx, 0x3c
    rcx = t74;

    // 0x1413e6485: mov rbx, rdi
    rbx = v4191;

    // 0x1413e6488: shr rbx, 0x20
    rbx = t75;

    // 0x1413e648c: shr rbx, cl
    rbx = t76;

    // 0x1413e648f: xor rbx, rdi
    rbx = t77;

    // 0x1413e6492: imul rbx, rax
    rbx = t78;

    // 0x1413e6496: xor rbx, r8
    rbx = t79;

    // 0x1413e64a3: add rdi, rbx
    rdi = t80;

    // 0x1413e64b0: mov r12, r9
    r12 = v3773;

    // 0x1413e64b3: xor r12, rbx
    r12 = t81;

    // 0x1413e64b6: imul r12, rbx
    r12 = t82;

    // 0x1413e64ba: mov rcx, r12
    rcx = v4259;

    // 0x1413e64bd: shr rcx, 0x3c
    rcx = t83;

    // 0x1413e64c1: mov rax, r12
    rax = v4259;

    // 0x1413e64c4: shr rax, 0x20
    rax = t84;

    // 0x1413e64c8: shr rax, cl
    rax = t85;

    // 0x1413e64cb: xor rax, r12
    rax = t86;

    // 0x1413e64ce: imul rax, rbx
    rax = t87;

    // 0x1413e64d2: xor rax, r8
    rax = t88;

    // 0x1413e64df: mov r12, r9
    r12 = v3773;

    // 0x1413e64e2: xor r12, rbx
    r12 = t89;

    // 0x1413e64e5: imul r12, rbx
    r12 = t90;

    // 0x1413e64e9: mov rcx, r12
    rcx = v4317;

    // 0x1413e64ec: shr rcx, 0x3c
    rcx = t91;

    // 0x1413e64f0: mov r13, r12
    r13 = v4317;

    // 0x1413e64f3: shr r13, 0x20
    r13 = t92;

    // 0x1413e64f7: shr r13, cl
    r13 = t93;

    // 0x1413e6504: xor rcx, rax
    rcx = t94;

    // 0x1413e6507: xor r13, r12
    r13 = t95;

    // 0x1413e650a: imul r13, rbx
    r13 = t96;

    // 0x1413e650e: xor r13, r8
    r13 = t97;

    // 0x1413e651b: xor rbx, r13
    rbx = t98;

    // 0x1413e6535: or rbx, rcx
    rbx = t99;

    // 0x1413e6538: sete al
    rax = t100;

    // 0x1413e6545: xor r9, rbx
    r9 = t101;

    // 0x1413e6548: imul r9, rbx
    r9 = t102;

    // 0x1413e654c: mov rcx, r9
    rcx = v4428;

    // 0x1413e654f: shr rcx, 0x3c
    rcx = t103;

    // 0x1413e6553: mov r13, r9
    r13 = v4428;

    // 0x1413e6556: shr r13, 0x20
    r13 = t104;

    // 0x1413e655a: shr r13, cl
    r13 = t105;

    // 0x1413e6568: xor r13, r9
    r13 = t106;

    // 0x1413e656b: imul r13, rbx
    r13 = t107;

    // 0x1413e656f: xor r13, r8
    r13 = t108;

    // 0x1413e6581: sete dl
    rdx = t109;

    // 0x1413e658e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3680;

    // 0x1413e6592: mov r11, rsi
    r11 = v4505;

    // 0x1413e6595: xor r11, r8
    r11 = t110;

    // 0x1413e6598: imul r11, r8
    r11 = t111;

    // 0x1413e659c: mov rcx, r11
    rcx = v4516;

    // 0x1413e659f: shr rcx, 0x3c
    rcx = t112;

    // 0x1413e65a3: mov r9, r11
    r9 = v4516;

    // 0x1413e65a6: shr r9, 0x20
    r9 = t113;

    // 0x1413e65aa: shr r9, cl
    r9 = t114;

    // 0x1413e65ad: and edx, eax
    rdx = t115;

    // 0x1413e65af: imul rdx, rdi
    rdx = t116;

    // 0x1413e65b3: xor r9, r11
    r9 = t117;

    // 0x1413e65b6: imul r9, r8
    r9 = t118;

    // 0x1413e65c4: mov rdi, rsi
    rdi = v4505;

    // 0x1413e65c7: xor rdi, rax
    rdi = t119;

    // 0x1413e65ca: imul rdi, rax
    rdi = t120;

    // 0x1413e65ce: mov rcx, rdi
    rcx = v4579;

    // 0x1413e65d1: shr rcx, 0x3c
    rcx = t121;

    // 0x1413e65d5: mov r8, rdi
    r8 = v4579;

    // 0x1413e65d8: shr r8, 0x20
    r8 = t122;

    // 0x1413e65dc: shr r8, cl
    r8 = t123;

    // 0x1413e65df: xor r8, rdi
    r8 = t124;

    // 0x1413e65e2: imul r8, rax
    r8 = t125;

    // 0x1413e65e6: xor r9, r8
    r9 = t126;

    // 0x1413e65f3: mov rdi, rsi
    rdi = v4505;

    // 0x1413e65f6: xor rdi, rax
    rdi = t127;

    // 0x1413e65f9: imul rdi, rax
    rdi = t128;

    // 0x1413e65fd: mov rcx, rdi
    rcx = v4637;

    // 0x1413e6600: shr rcx, 0x3c
    rcx = t129;

    // 0x1413e6604: mov r11, rdi
    r11 = v4637;

    // 0x1413e6607: shr r11, 0x20
    r11 = t130;

    // 0x1413e660b: shr r11, cl
    r11 = t131;

    // 0x1413e6618: xor rcx, r9
    rcx = t132;

    // 0x1413e661b: xor r11, rdi
    r11 = t133;

    // 0x1413e661e: imul r11, rax
    r11 = t134;

    // 0x1413e6622: xor r11, r8
    r11 = t135;

    // 0x1413e662f: xor rdi, r11
    rdi = t136;

    // 0x1413e6632: or rdi, rcx
    rdi = t137;

    // 0x1413e663f: mov r9, rsi
    r9 = v4505;

    // 0x1413e6642: mov rbx, rsi
    rbx = v4505;

    // 0x1413e6645: xor r9, rax
    r9 = t138;

    // 0x1413e6648: imul r9, rax
    r9 = t139;

    // 0x1413e664c: mov rcx, r9
    rcx = v4722;

    // 0x1413e664f: shr rcx, 0x3c
    rcx = t140;

    // 0x1413e6653: mov r11, r9
    r11 = v4722;

    // 0x1413e6656: shr r11, 0x20
    r11 = t141;

    // 0x1413e665a: shr r11, cl
    r11 = t142;

    // 0x1413e665d: xor r11, r9
    r11 = t143;

    // 0x1413e6660: imul r11, rax
    r11 = t144;

    // 0x1413e6664: xor r11, r8
    r11 = t145;

    // 0x1413e6671: xor rcx, r11
    rcx = t146;

    // 0x1413e6674: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2911;

    // 0x1413e6687: sub r9, rdx
    r9 = t147;

    // 0x1413e668a: add r9, 0x50200
    r9 = t148;

    // 0x1413e6695: imul r9, r15
    r9 = v4799;

    // 0x1413e669b: or rcx, rdi
    rcx = t149;

    // 0x1413e669e: sete al
    rax = t150;

    // 0x1413e66af: xor rbx, r11
    rbx = t151;

    // 0x1413e66b2: imul rbx, r11
    rbx = t152;

    // 0x1413e66b6: mov rcx, rbx
    rcx = v4842;

    // 0x1413e66b9: shr rcx, 0x3c
    rcx = t153;

    // 0x1413e66bd: mov rdi, rbx
    rdi = v4842;

    // 0x1413e66c0: shr rdi, 0x20
    rdi = t154;

    // 0x1413e66c4: shr rdi, cl
    rdi = t155;

    // 0x1413e66c7: and eax, esi
    rax = t156;

    // 0x1413e66c9: xor rdi, rbx
    rdi = t157;

    // 0x1413e66cc: imul rdi, r11
    rdi = t158;

    // 0x1413e66d0: xor rdi, r8
    rdi = t159;

    // 0x1413e66d3: add r9, rdx
    r9 = t160;

    // 0x1413e66d6: mov rcx, rdi
    rcx = v4890;

    // 0x1413e66d9: sub rcx, r9
    rcx = t161;

    // 0x1413e66e6: add rsi, rcx
    rsi = t162;

    // 0x1413e66e9: imul rsi, rax
    rsi = t163;

    // 0x1413e66ed: mov r12, rax
    r12 = v4872;

    // 0x1413e66f0: add rsi, r9
    rsi = t164;

    // 0x1413e66fd: mov r13, qword ptr [rbp - 0x88]
    r13 = v3008;

    // 0x1413e6704: mov r8, r13
    r8 = v4941;

    // 0x1413e6707: xor r8, r9
    r8 = v4939;

    // 0x1413e670e: mov rcx, r8
    rcx = v4952;

    // 0x1413e6715: mov rdx, r8
    rdx = v4952;

    // 0x1413e672c: mov rbx, r13
    rbx = v4941;

    // 0x1413e672f: xor rbx, r11
    rbx = v4988;

    // 0x1413e6736: mov rcx, rbx
    rcx = v4999;

    // 0x1413e673d: mov r8, rbx
    r8 = v4999;

    // 0x1413e675f: mov r11, r13
    r11 = v4941;

    // 0x1413e6762: xor r11, r9
    r11 = v5050;

    // 0x1413e6769: mov rcx, r11
    rcx = v5061;

    // 0x1413e6770: mov rbx, r11
    rbx = v5061;

    // 0x1413e67ab: mov r11, r13
    r11 = v4941;

    // 0x1413e67ae: xor r11, rdx
    r11 = v5133;

    // 0x1413e67b5: mov rcx, r11
    rcx = v5144;

    // 0x1413e67bc: mov rbx, r11
    rbx = v5144;

    // 0x1413e67ed: sub rdx, rsi
    rdx = t165;

    // 0x1413e67f7: imul rdx, rax
    rdx = v5211;

    // 0x1413e6809: mov rbx, rax
    rbx = v5247;

    // 0x1413e681a: mov r10, r13
    r10 = v4941;

    // 0x1413e681d: xor r10, r9
    r10 = v5267;

    // 0x1413e6824: mov rcx, r10
    rcx = v5278;

    // 0x1413e682b: mov rax, r10
    rax = v5278;

    // 0x1413e6846: mov rcx, rax
    rcx = v5318;

    // 0x1413e6849: sub rcx, rsi
    rcx = t166;

    // 0x1413e684c: sub rcx, rdx
    rcx = t167;

    // 0x1413e6859: add r8, rcx
    r8 = t168;

    // 0x1413e687a: mov r9, qword ptr [rbp - 0x18]
    r9 = v3274;

    // 0x1413e687e: xor rax, r9
    rax = t169;

    // 0x1413e688f: xor r9, r10
    r9 = t170;

    // 0x1413e6892: imul r9, r10
    r9 = t171;

    // 0x1413e6896: mov rcx, r9
    rcx = v5423;

    // 0x1413e6899: shr rcx, 0x3c
    rcx = t172;

    // 0x1413e689d: mov r11, r9
    r11 = v5423;

    // 0x1413e68a0: shr r11, 0x20
    r11 = t173;

    // 0x1413e68a4: shr r11, cl
    r11 = t174;

    // 0x1413e68a7: xor r11, r9
    r11 = t175;

    // 0x1413e68aa: imul r11, r10
    r11 = t176;

    // 0x1413e68ae: xor r11, qword ptr [rbp - 0x40]
    r11 = t177;

    // 0x1413e68b6: lea rcx, [rdx + r8]
    rcx = v5232;

    // 0x1413e68ba: add rcx, rsi
    rcx = t178;

    // 0x1413e68bd: sub r11, rsi
    r11 = t179;

    // 0x1413e68c0: sub r11, rdx
    r11 = t180;

    // 0x1413e68c3: sub r11, r8
    r11 = v5492;

    // 0x1413e68c6: mov rax, qword ptr [rbp - 0x20]
    rax = v3266;

    // 0x1413e68de: sub rdx, rcx
    rdx = t181;

    // 0x1413e68e5: sub r11, rdx
    r11 = v5500;

    // 0x1413e68f2: add rsi, r11
    rsi = t182;

    // 0x1413e68f5: add rcx, qword ptr [rbp - 0xa8]
    rcx = t183;

    // 0x1413e68fc: add rcx, rdx
    rcx = v5562;

    // 0x1413e6909: add rax, rcx
    rax = t184;

    // 0x1413e6911: add rax, rsi
    rax = v5580;

    // 0x1413e6922: mov rax, qword ptr [rbp - 0x10]
    rax = v3984;

    // 0x1413e6926: imul rcx, rax
    rcx = t185;

    // 0x1413e6934: imul r8, rax
    r8 = t186;

    // 0x1413e6942: add rax, rdi
    rax = t187;

    // 0x1413e6945: mov r10, rax
    r10 = v5627;

    // 0x1413e6948: sub rcx, r13
    rcx = v5615;

    // 0x1413e694b: imul rcx, r15
    rcx = v5637;

    // 0x1413e6956: mov rdi, r12
    rdi = v4929;

    // 0x1413e6959: or r12, r15
    r12 = t188;

    // 0x1413e6966: imul rax, r15
    rax = v5669;

    // 0x1413e6971: mov r11, r15
    r11 = v4807;

    // 0x1413e6974: mov r14, r15
    r14 = v4807;

    // 0x1413e6981: imul r15, rax
    r15 = v5690;

    // 0x1413e6985: sub r8, r13
    r8 = v5621;

    // 0x1413e6996: mov rax, qword ptr [rbp - 0x48]
    rax = v3680;

    // 0x1413e699a: imul rdx, rax
    rdx = t189;

    // 0x1413e699e: mov r9, qword ptr [rbp - 0x50]
    r9 = v2941;

    // 0x1413e69a2: or r9, qword ptr [rbp - 0xa0]
    r9 = v3593;

    // 0x1413e69ad: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3693;

    // 0x1413e69b4: imul r11, rbx
    r11 = v5734;

    // 0x1413e69c9: imul rsi, rbx
    rsi = t190;

    // 0x1413e69d7: imul rbx, r11
    rbx = t191;

    // 0x1413e69db: add rsi, rbx
    rsi = t192;

    // 0x1413e69de: imul rsi, rdi
    rsi = t193;

    // 0x1413e69e9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3734;

    // 0x1413e69f0: imul r14, rsi
    r14 = v5786;

    // 0x1413e6a05: imul r13, rsi
    r13 = t194;

    // 0x1413e6a13: imul rsi, r14
    rsi = t195;

    // 0x1413e6a1b: add r13, rsi
    r13 = t196;

    // 0x1413e6a1e: mov rsi, rdi
    rsi = v5660;

    // 0x1413e6a21: imul r13, rdi
    r13 = t197;

    // 0x1413e6a29: sub r8, rcx
    r8 = t198;

    // 0x1413e6a2c: imul r8, rdi
    r8 = t199;

    // 0x1413e6a37: imul r10, rdi
    r10 = t200;

    // 0x1413e6a50: imul r14, rdi
    r14 = t201;

    // 0x1413e6a5b: or rsi, r9
    rsi = v5834;

    // 0x1413e6a5e: imul rsi, rax
    rsi = t202;

    // 0x1413e6a70: imul rdi, rsi
    rdi = t203;

    // 0x1413e6a74: add rdi, rdx
    rdi = t204;

    // 0x1413e6a81: imul rsi, rcx
    rsi = t205;

    // 0x1413e6a85: imul r8, rax
    r8 = t206;

    // 0x1413e6a89: add r8, qword ptr [rbp - 0x28]
    r8 = t207;

    // 0x1413e6a8d: add r8, rsi
    r8 = t208;

    // 0x1413e6a90: mov r10, qword ptr [rbp - 0x30]
    r10 = v5219;

    // 0x1413e6a94: imul r8, r10
    r8 = v5953;

    // 0x1413e6a98: add rdi, r8
    rdi = t209;

    // 0x1413e6a9b: sub rsi, r8
    rsi = t210;

    // 0x1413e6aa8: imul rcx, rax
    rcx = t211;

    // 0x1413e6ab6: imul r8, rax
    r8 = t212;

    // 0x1413e6aba: add rcx, rsi
    rcx = t213;

    // 0x1413e6abd: add r8, rsi
    r8 = t214;

    // 0x1413e6ac0: mov r9, qword ptr [rbp - 0x78]
    r9 = v5247;

    // 0x1413e6ac8: add rdi, rcx
    rdi = v5967;

    // 0x1413e6acb: sub r8, rcx
    r8 = v6003;

    // 0x1413e6ad8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3747;

    // 0x1413e6adc: imul rcx, rdx
    rcx = t215;

    // 0x1413e6ae0: mov rax, qword ptr [rbp - 0x58]
    rax = v3801;

    // 0x1413e6ae4: sub rcx, rax
    rcx = t216;

    // 0x1413e6ae7: imul r12, rcx
    r12 = t217;

    // 0x1413e6aeb: add r12, rax
    r12 = t218;

    // 0x1413e6aee: sub r15, r14
    r15 = t219;

    // 0x1413e6afb: add r14, r15
    r14 = t220;

    // 0x1413e6afe: mov rax, r10
    rax = v5961;

    // 0x1413e6b01: imul r14, r10
    r14 = v6073;

    // 0x1413e6b09: sub r15, r14
    r15 = t221;

    // 0x1413e6b0c: add r13, r15
    r13 = t222;

    // 0x1413e6b17: sub r15, r13
    r15 = v6098;

    // 0x1413e6b24: add rsi, r15
    rsi = t223;

    // 0x1413e6b27: mov r10, qword ptr [rbp - 0x20]
    r10 = v5517;

    // 0x1413e6b36: sub r15, rsi
    r15 = v6129;

    // 0x1413e6b43: add rsi, r15
    rsi = t224;

    // 0x1413e6b46: mov r15, rsi
    r15 = v6174;

    // 0x1413e6b49: mov r13, qword ptr [rbp - 0x88]
    r13 = v3008;

    // 0x1413e6b5a: sub rcx, r12
    rcx = t225;

    // 0x1413e6b5d: imul rcx, rax
    rcx = v6199;

    // 0x1413e6b6b: mov rax, rdx
    rax = v6035;

    // 0x1413e6b6e: imul r11, rdx
    r11 = t226;

    // 0x1413e6b72: sub r11, r12
    r11 = t227;

    // 0x1413e6b75: sub r11, rcx
    r11 = t228;

    // 0x1413e6b86: imul r9, rdx
    r9 = t229;

    // 0x1413e6b8a: sub r9, r12
    r9 = t230;

    // 0x1413e6b8d: sub r9, rcx
    r9 = t231;

    // 0x1413e6b90: sub r9, r11
    r9 = v6253;

    // 0x1413e6b97: sub rax, r12
    rax = t232;

    // 0x1413e6b9a: sub rax, rcx
    rax = t233;

    // 0x1413e6b9d: sub rax, r11
    rax = v6281;

    // 0x1413e6ba0: sub rax, r9
    rax = v6289;

    // 0x1413e6ba3: mov r14, qword ptr [rbp - 0x38]
    r14 = v3569;

    // 0x1413e6bba: or r14, r10
    r14 = v6147;

    // 0x1413e6bc5: add r8, rdi
    r8 = v6017;

    // 0x1413e6bc8: mov rax, qword ptr [rbp - 0x68]
    rax = v3073;

    // 0x1413e6bcc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5592;

    // 0x1413e6be1: imul rax, qword ptr [rbp - 0xe0]
    rax = t234;

    // 0x1413e6be9: add rax, qword ptr [rbp - 0x90]
    rax = t235;

    // 0x1413e6bf0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5771;

    // 0x1413e6bf7: add rax, rsi
    rax = t236;

    // 0x1413e6bfa: sub rbx, rsi
    rbx = t237;

    // 0x1413e6bfd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5859;

    // 0x1413e6c04: add r12, qword ptr [rbp - 0xd0]
    r12 = t238;

    // 0x1413e6c0b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2941;

    // 0x1413e6c0f: or dil, byte ptr [rbp - 1]
    rdi = t239;

    // 0x1413e6c13: movzx edi, dil
    rdi = t240;

    // 0x1413e6c17: mov r10, qword ptr [rbp - 0x10]
    r10 = v5716;

    // 0x1413e6c2c: sub rdi, qword ptr [rbp - 0xb0]
    rdi = t241;

    // 0x1413e6c3d: add rsi, rdi
    rsi = t242;

    // 0x1413e6c4e: lea r14, [r12 + r13]
    r14 = v6427;

    // 0x1413e6c52: mov r13, qword ptr [rbp - 0x18]
    r13 = v5811;

    // 0x1413e6c56: sub r13, qword ptr [rbp - 0x70]
    r13 = t243;

    // 0x1413e6c5e: mov r15, qword ptr [rbp - 0x30]
    r15 = v5219;

    // 0x1413e6c62: imul r13, r15
    r13 = v6494;

    // 0x1413e6c66: sub rdi, r12
    rdi = t244;

    // 0x1413e6c69: neg r12
    r12 = t244;

    // 0x1413e6c6c: mov r8, r12
    r8 = v6527;

    // 0x1413e6c6f: imul r8, r15
    r8 = v6535;

    // 0x1413e6c73: or r10, r15
    r10 = v6513;

    // 0x1413e6c7a: imul rsi, r15
    rsi = v6476;

    // 0x1413e6c82: mov r10, qword ptr [rbp - 0x78]
    r10 = v5247;

    // 0x1413e6c86: or r15, r10
    r15 = v6513;

    // 0x1413e6c89: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6337;

    // 0x1413e6c8d: or r15, rsi
    r15 = v6576;

    // 0x1413e6c90: imul rbx, r15
    rbx = v6417;

    // 0x1413e6c94: add rbx, rax
    rbx = t245;

    // 0x1413e6c97: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3073;

    // 0x1413e6c9f: mov rax, qword ptr [rbp - 0x150]
    rax = v2851;

    // 0x1413e6ca6: or rax, qword ptr [rbp - 0xa0]
    rax = v3593;

    // 0x1413e6cad: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3706;

    // 0x1413e6cb4: mov r15, qword ptr [rbp - 0x28]
    r15 = v5396;

    // 0x1413e6cb8: sub rbx, r15
    rbx = t246;

    // 0x1413e6cbb: or rax, r10
    rax = v6574;

    // 0x1413e6cbe: or rax, rsi
    rax = v6583;

    // 0x1413e6cc5: add rax, r15
    rax = v6628;

    // 0x1413e6cd6: imul rax, qword ptr [rbp - 0xe8]
    rax = t247;

    // 0x1413e6cde: mov r15, qword ptr [rbp - 0x98]
    r15 = v3734;

    // 0x1413e6ce5: add rax, r15
    rax = t248;

    // 0x1413e6ce8: add rax, qword ptr [rbp - 0x70]
    rax = t249;

    // 0x1413e6cf6: imul rbx, r15
    rbx = t250;

    // 0x1413e6cfa: add rax, r13
    rax = t251;

    // 0x1413e6cfd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6494;

    // 0x1413e6d01: add rbx, rdx
    rbx = t252;

    // 0x1413e6d04: sub rbx, r13
    rbx = t253;

    // 0x1413e6d0e: add rax, rbx
    rax = v6705;

    // 0x1413e6d11: sub rdx, rbx
    rdx = v6731;

    // 0x1413e6d18: add rdx, rax
    rdx = v6743;

    // 0x1413e6d1b: mov rax, qword ptr [rbp - 0x68]
    rax = v3073;

    // 0x1413e6d26: add r14, r8
    r14 = t254;

    // 0x1413e6d29: sub rdi, r8
    rdi = t255;

    // 0x1413e6d2c: sub r12, r8
    r12 = t256;

    // 0x1413e6d33: add r14, rdi
    r14 = v6784;

    // 0x1413e6d36: sub r12, rdi
    r12 = v6800;

    // 0x1413e6d3d: add r12, r14
    r12 = v6812;

    // 0x1413e6d47: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3652;

    // 0x1413e6d55: add rcx, qword ptr [rbp - 0xc0]
    rcx = t257;

    // 0x1413e6d5c: add rcx, r11
    rcx = v6864;

    // 0x1413e6d5f: add rcx, r9
    rcx = v6872;

    // 0x1413e6d62: add rcx, qword ptr [rbp - 0x60]
    rcx = v6880;

    // 0x1413e6d6d: mov r12, rax
    r12 = v6771;

    // 0x1413e6d7e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3760;

    // 0x1413e6d89: mov r11, qword ptr [rbp - 0x10]
    r11 = v6541;

    // 0x1413e6d8d: mov rdx, r11
    rdx = v6919;

    // 0x1413e6d9e: mov rdi, rdx
    rdi = v6923;

    // 0x1413e6da5: add rdi, rcx
    rdi = v6915;

    // 0x1413e6dbe: add rax, rdx
    rax = v6943;

    // 0x1413e6dc1: add r8, rdx
    r8 = v6943;

    // 0x1413e6dc8: add rdi, rax
    rdi = v6973;

    // 0x1413e6dcb: sub r8, rax
    r8 = v6965;

    // 0x1413e6dd2: add r8, rdi
    r8 = v6977;

    // 0x1413e6deb: mov r8, qword ptr [rbp - 0x140]
    r8 = v3775;

    // 0x1413e6df6: mov rdx, r11
    rdx = v6919;

    // 0x1413e6e07: mov rdi, rdx
    rdi = v7028;

    // 0x1413e6e0e: add rdi, rcx
    rdi = v7022;

    // 0x1413e6e27: add rax, rdx
    rax = v7048;

    // 0x1413e6e2a: add r8, rdx
    r8 = v7048;

    // 0x1413e6e31: add rdi, rax
    rdi = v7078;

    // 0x1413e6e34: sub r8, rax
    r8 = v7070;

    // 0x1413e6e3b: add r8, rdi
    r8 = v7082;

    // 0x1413e6e5e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3788;

    // 0x1413e6e65: imul rcx, rdx
    rcx = t258;

    // 0x1413e6e69: sub rdx, rax
    rdx = t259;

    // 0x1413e6e76: add rdx, r8
    rdx = t260;

    // 0x1413e6e79: mov rdi, r11
    rdi = v6919;

    // 0x1413e6e7c: imul rdi, rdx
    rdi = v7148;

    // 0x1413e6e80: sub rcx, rdi
    rcx = t261;

    // 0x1413e6e83: sub rcx, rax
    rcx = t262;

    // 0x1413e6e86: add rcx, r8
    rcx = t263;

    // 0x1413e6e8d: sub rdx, rcx
    rdx = v7148;

    // 0x1413e6e93: add rdi, rax
    rdi = t264;

    // 0x1413e6e96: add rdi, rcx
    rdi = v7206;

    // 0x1413e6ea3: add rax, rdi
    rax = t265;

    // 0x1413e6eaa: add rax, rdx
    rax = v7224;

    // 0x1413e6ebf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2996;

    // 0x1413e6ec6: imul rax, rcx
    rax = t266;

    // 0x1413e6eca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6559;

    // 0x1413e6ece: sub rax, rdx
    rax = t267;

    // 0x1413e6ed5: add rax, rdx
    rax = v7263;

    // 0x1413e6ed8: add rcx, rax
    rcx = t268;

    // 0x1413e6edb: neg rax
    rax = t269;

    // 0x1413e6ee2: add rax, rcx
    rax = v7285;

    // 0x1413e6eed: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5318;

    // 0x1413e6ef4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5874;

    // 0x1413e6efb: sub rcx, rdx
    rcx = t270;

    // 0x1413e6f08: add rax, rcx
    rax = t271;

    // 0x1413e6f0f: add rax, rdx
    rax = v7326;

    // 0x1413e6f1c: sub rcx, rax
    rcx = t272;

    // 0x1413e6f24: add rax, qword ptr [rbp - 0xa8]
    rax = t273;

    // 0x1413e6f35: add rdx, rax
    rdx = t274;

    // 0x1413e6f38: add rdx, rcx
    rdx = v7382;

    // 0x1413e6f43: mov rax, qword ptr [rbp - 0x110]
    rax = v5671;

    // 0x1413e6f51: add rax, qword ptr [rbp - 0x100]
    rax = t275;

    // 0x1413e6f58: add rax, qword ptr [rbp - 0x48]
    rax = t276;

    // 0x1413e6f5c: add rax, qword ptr [rbp - 0x58]
    rax = v7427;

    // 0x1413e6f60: add rax, qword ptr [rbp - 0xf8]
    rax = v7435;

    // 0x1413e6f67: add rax, qword ptr [rbp - 0xf0]
    rax = v7443;

    // 0x1413e6f6e: mov rcx, rax
    rcx = v7451;

    // 0x1413e6f7b: add rax, rcx
    rax = t277;

    // 0x1413e6f7e: add rax, qword ptr [rbp - 0x40]
    rax = t278;

    // 0x1413e6f89: pop rbp
    rbp = v2057;

    // 0x14047feb5: mov rsp, r12
    rsp = v6907;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6596;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6656;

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
    r9 = v6763;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6832;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6851;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6888;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6997;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7102;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7236;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7305;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7561;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7505;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7505;

    // 0x1401b0898: imul rdx, rax
    rdx = t279;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7635;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t280;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7635;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t281;

    // 0x1401b08aa: shr rbx, cl
    rbx = t282;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t283;

    // 0x1401b08b0: imul rbx, rax
    rbx = t284;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t285;

    // 0x1401b08c1: imul rax, rbx
    rax = t286;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t287;

    // 0x1401b08d2: xor rcx, rax
    rcx = t288;

    // 0x1401b08df: imul rax, rbx
    rax = t289;

    // 0x1401b08ed: xor r8, rax
    r8 = t290;

    // 0x1401b08fa: imul rax, rbx
    rax = t291;

    // 0x1401b0905: sub r9, rax
    r9 = t292;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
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
    *(uint8_t*)0x7fff001fee77 = t300;
    *(uint8_t*)0x7fff001fee76 = t301;
    *(uint8_t*)0x7fff001fee75 = t302;
    *(uint8_t*)0x7fff001fee74 = t303;
    *(uint8_t*)0x7fff001fee73 = t304;
    *(uint8_t*)0x7fff001fee72 = t305;
    *(uint8_t*)0x7fff001fee71 = t306;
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
    *(uint8_t*)0x7fff001fee97 = t307;
    *(uint8_t*)0x7fff001fee96 = t308;
    *(uint8_t*)0x7fff001fee95 = t309;
    *(uint8_t*)0x7fff001fee94 = t310;
    *(uint8_t*)0x7fff001fee93 = t311;
    *(uint8_t*)0x7fff001fee92 = t312;
    *(uint8_t*)0x7fff001fee91 = t313;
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
    *(uint8_t*)0x7fff001feecf = t314;
    *(uint8_t*)0x7fff001feece = t315;
    *(uint8_t*)0x7fff001feecd = t316;
    *(uint8_t*)0x7fff001feecc = t317;
    *(uint8_t*)0x7fff001feecb = t318;
    *(uint8_t*)0x7fff001feeca = t319;
    *(uint8_t*)0x7fff001feec9 = t320;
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
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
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
    *(uint8_t*)0x7fff001fef2f = t328;
    *(uint8_t*)0x7fff001fef2e = t329;
    *(uint8_t*)0x7fff001fef2d = t330;
    *(uint8_t*)0x7fff001fef2c = t331;
    *(uint8_t*)0x7fff001fef2b = t332;
    *(uint8_t*)0x7fff001fef2a = t333;
    *(uint8_t*)0x7fff001fef29 = t334;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t335;
    *(uint8_t*)0x7fff001fef3e = t336;
    *(uint8_t*)0x7fff001fef3d = t337;
    *(uint8_t*)0x7fff001fef3c = t338;
    *(uint8_t*)0x7fff001fef3b = t339;
    *(uint8_t*)0x7fff001fef3a = t340;
    *(uint8_t*)0x7fff001fef39 = t341;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t342;
    *(uint8_t*)0x7fff001fef46 = t343;
    *(uint8_t*)0x7fff001fef45 = t344;
    *(uint8_t*)0x7fff001fef44 = t345;
    *(uint8_t*)0x7fff001fef43 = t346;
    *(uint8_t*)0x7fff001fef42 = t347;
    *(uint8_t*)0x7fff001fef41 = t348;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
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
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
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

    // 0x14049b2cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d20c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d20cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416d20e4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1413e5fe7: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413e5ffa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1413e602c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa9e6f5d094b88b3;

    // 0x1413e6033: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2851;

    // 0x1413e6046: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa9e6f5d094b88b4;

    // 0x1413e604d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x1413e605e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x28693bdb7cdb02e8;

    // 0x1413e6065: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2911;

    // 0x1413e6076: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x28693bdb7cdb02e7;

    // 0x1413e607d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2941;

    // 0x1413e6088: mov r11d, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x1413e608b: and r11d, 0x7f
    *(bytes<0>*)<sym> = t385;

    // 0x1413e6096: lea ebx, [r9 + r9]
    *(bytes<0>*)<sym> = t386;

    // 0x1413e609d: and ebx, 0x3f00
    *(bytes<0>*)<sym> = t387;

    // 0x1413e60b2: lea ecx, [r9 + r11*2]
    *(bytes<0>*)<sym> = t388;

    // 0x1413e60b6: add ecx, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x1413e60b8: lea r14d, [rbx + r11*2]
    *(bytes<0>*)<sym> = t390;

    // 0x1413e60bc: add r11d, r11d
    *(bytes<0>*)<sym> = t391;

    // 0x1413e60bf: and ecx, 0x3ffe
    *(bytes<0>*)<sym> = t392;

    // 0x1413e60c5: mov r15d, esi
    *(bytes<0>*)<sym> = t393;

    // 0x1413e60c8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t394;
    *(uint8_t*)0x7fff001fed86 = t395;
    *(uint8_t*)0x7fff001fed85 = t396;
    *(uint8_t*)0x7fff001fed84 = t397;
    *(uint8_t*)0x7fff001fed83 = t398;
    *(uint8_t*)0x7fff001fed82 = t399;
    *(uint8_t*)0x7fff001fed81 = t400;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x1413e60cf: shr r15d, 0xe
    *(bytes<0>*)<sym> = t401;

    // 0x1413e60d6: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3008;

    // 0x1413e60f4: cmp r11w, r14w
    *(bytes<0>*)<sym> = t402;

    // 0x1413e60ff: cmp r9w, cx
    *(bytes<0>*)<sym> = t403;

    // 0x1413e610a: add r12d, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x1413e610d: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e6119: adc ebx, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x1413e611c: add ebx, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x1413e611f: add ebx, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x1413e6122: shl ebx, 0xe
    *(bytes<0>*)<sym> = t408;

    // 0x1413e6125: or ebx, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1413e6134: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc88f5e120f920ced;

    // 0x1413e6147: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc88f5e120f920cee;

    // 0x1413e61c0: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
    *(uint64_t*)0x7fff001fee18 = v3274;

    // 0x1413e61f0: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
    *(uint64_t*)0x7fff001fedf0 = v3370;

    // 0x1413e6246: cmp r13, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x1413e6256: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3569;

    // 0x1413e6264: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3593;

    // 0x1413e628c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v3073;

    // 0x1413e6298: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t425;
    *(uint8_t*)0x7fff001fed06 = t426;
    *(uint8_t*)0x7fff001fed05 = t427;
    *(uint8_t*)0x7fff001fed04 = t428;
    *(uint8_t*)0x7fff001fed03 = t429;
    *(uint8_t*)0x7fff001fed02 = t430;
    *(uint8_t*)0x7fff001fed01 = t431;
    *(uint64_t*)0x7fff001fed00 = v3652;

    // 0x1413e62a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd5;
    *(uint8_t*)0x7fff001fed8e = 0xd3;
    *(uint8_t*)0x7fff001fed8d = 0x19;
    *(uint8_t*)0x7fff001fed8c = 0xe6;
    *(uint8_t*)0x7fff001fed8b = 0x6a;
    *(uint8_t*)0x7fff001fed8a = 0xc1;
    *(uint8_t*)0x7fff001fed89 = 0x43;
    *(uint64_t*)0x7fff001fed88 = v3667;

    // 0x1413e62ad: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t432;
    *(uint8_t*)0x7fff001fedee = t433;
    *(uint8_t*)0x7fff001feded = t434;
    *(uint8_t*)0x7fff001fedec = t435;
    *(uint8_t*)0x7fff001fedeb = t436;
    *(uint8_t*)0x7fff001fedea = t437;
    *(uint8_t*)0x7fff001fede9 = t438;
    *(uint64_t*)0x7fff001fede8 = v3680;

    // 0x1413e62b5: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t439;
    *(uint8_t*)0x7fff001feda6 = t440;
    *(uint8_t*)0x7fff001feda5 = t441;
    *(uint8_t*)0x7fff001feda4 = t442;
    *(uint8_t*)0x7fff001feda3 = t443;
    *(uint8_t*)0x7fff001feda2 = t444;
    *(uint8_t*)0x7fff001feda1 = t445;
    *(uint64_t*)0x7fff001feda0 = v3693;

    // 0x1413e62c0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3706;

    // 0x1413e62d5: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3721;

    // 0x1413e62e3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t446;
    *(uint8_t*)0x7fff001fed9e = t447;
    *(uint8_t*)0x7fff001fed9d = t448;
    *(uint8_t*)0x7fff001fed9c = t449;
    *(uint8_t*)0x7fff001fed9b = t450;
    *(uint8_t*)0x7fff001fed9a = t451;
    *(uint8_t*)0x7fff001fed99 = t452;
    *(uint64_t*)0x7fff001fed98 = v3734;

    // 0x1413e62f1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v3747;

    // 0x1413e62fc: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3760;

    // 0x1413e6311: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3775;

    // 0x1413e631f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t460;
    *(uint8_t*)0x7fff001fecee = t461;
    *(uint8_t*)0x7fff001feced = t462;
    *(uint8_t*)0x7fff001fecec = t463;
    *(uint8_t*)0x7fff001feceb = t464;
    *(uint8_t*)0x7fff001fecea = t465;
    *(uint8_t*)0x7fff001fece9 = t466;
    *(uint64_t*)0x7fff001fece8 = v3788;

    // 0x1413e632d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3801;

    // 0x1413e6335: mov word ptr [r8 + rax], bx
    *(uint8_t*)0x7fff001fed79 = t467;
    *(uint8_t*)0x7fff001fed78 = t468;
    *(uint16_t*)0x7fff001fed78 = t469;

    // 0x1413e63d3: imul edx, r15d, 0xa1182a77
    *(bytes<0>*)<sym> = t470;

    // 0x1413e63da: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
    *(uint64_t*)0x7fff001fee20 = v3984;

    // 0x1413e6419: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3266;

    // 0x1413e641d: mov qword ptr [rdi + rax], rbx
    *(uint8_t*)0x7fff001ff00f = t478;
    *(uint8_t*)0x7fff001ff00e = t479;
    *(uint8_t*)0x7fff001ff00d = t480;
    *(uint8_t*)0x7fff001ff00c = t481;
    *(uint8_t*)0x7fff001ff00b = t482;
    *(uint8_t*)0x7fff001ff00a = t483;
    *(uint8_t*)0x7fff001ff009 = t484;
    *(uint64_t*)0x7fff001ff008 = v4068;

    // 0x1413e6564: mov dword ptr [r11 + rcx], r12d
    *(uint8_t*)0x7fff001fed7b = 0x37;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0x34;
    *(uint8_t*)0x7fff001fed78 = 0x6;
    *(uint32_t*)0x7fff001fed78 = 0x37983406;

    // 0x1413e657e: cmp r13, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x1413e65ad: and edx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1413e66a1: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2f = t487;

    // 0x1413e66c7: and eax, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1413e67f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5219;

    // 0x1413e680c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5247;

    // 0x1413e683f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x64;
    *(uint8_t*)0x7fff001fed1e = 0xc2;
    *(uint8_t*)0x7fff001fed1d = 0x36;
    *(uint8_t*)0x7fff001fed1c = 0x75;
    *(uint8_t*)0x7fff001fed1b = 0xbe;
    *(uint8_t*)0x7fff001fed1a = 0xd5;
    *(uint8_t*)0x7fff001fed19 = 0x3a;
    *(uint64_t*)0x7fff001fed18 = v5318;

    // 0x1413e6866: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xa3;
    *(uint8_t*)0x7fff001fedb6 = 0x60;
    *(uint8_t*)0x7fff001fedb5 = 0x6e;
    *(uint8_t*)0x7fff001fedb4 = 0xd0;
    *(uint8_t*)0x7fff001fedb3 = 0x93;
    *(uint8_t*)0x7fff001fedb2 = 0x8e;
    *(uint8_t*)0x7fff001fedb1 = 0x33;
    *(uint64_t*)0x7fff001fedb0 = v3823;

    // 0x1413e6881: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t489;
    *(uint8_t*)0x7fff001fee0e = t490;
    *(uint8_t*)0x7fff001fee0d = t491;
    *(uint8_t*)0x7fff001fee0c = t492;
    *(uint8_t*)0x7fff001fee0b = t493;
    *(uint8_t*)0x7fff001fee0a = t494;
    *(uint8_t*)0x7fff001fee09 = t495;
    *(uint64_t*)0x7fff001fee08 = v5396;

    // 0x1413e68d0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5517;

    // 0x1413e6914: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t496;
    *(uint8_t*)0x7fff001fedf6 = t497;
    *(uint8_t*)0x7fff001fedf5 = t498;
    *(uint8_t*)0x7fff001fedf4 = t499;
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint64_t*)0x7fff001fedf0 = v5592;

    // 0x1413e694f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t503;
    *(uint8_t*)0x7fff001fed66 = t504;
    *(uint8_t*)0x7fff001fed65 = t505;
    *(uint8_t*)0x7fff001fed64 = t506;
    *(uint8_t*)0x7fff001fed63 = t507;
    *(uint8_t*)0x7fff001fed62 = t508;
    *(uint8_t*)0x7fff001fed61 = t509;
    *(uint64_t*)0x7fff001fed60 = v5645;

    // 0x1413e696a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x64;
    *(uint8_t*)0x7fff001fed26 = 0x52;
    *(uint8_t*)0x7fff001fed25 = 0x9e;
    *(uint8_t*)0x7fff001fed24 = 0x3e;
    *(uint8_t*)0x7fff001fed23 = 0x34;
    *(uint8_t*)0x7fff001fed22 = 0x38;
    *(uint8_t*)0x7fff001fed21 = 0xd1;
    *(uint64_t*)0x7fff001fed20 = v5671;

    // 0x1413e69a9: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x1413e69b8: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v5736;

    // 0x1413e69e2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t517;
    *(uint8_t*)0x7fff001fed5e = t518;
    *(uint8_t*)0x7fff001fed5d = t519;
    *(uint8_t*)0x7fff001fed5c = t520;
    *(uint8_t*)0x7fff001fed5b = t521;
    *(uint8_t*)0x7fff001fed5a = t522;
    *(uint8_t*)0x7fff001fed59 = t523;
    *(uint64_t*)0x7fff001fed58 = v5771;

    // 0x1413e69f4: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t524;
    *(uint8_t*)0x7fff001fed4e = t525;
    *(uint8_t*)0x7fff001fed4d = t526;
    *(uint8_t*)0x7fff001fed4c = t527;
    *(uint8_t*)0x7fff001fed4b = t528;
    *(uint8_t*)0x7fff001fed4a = t529;
    *(uint8_t*)0x7fff001fed49 = t530;
    *(uint64_t*)0x7fff001fed48 = v5788;

    // 0x1413e6a17: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t531;
    *(uint8_t*)0x7fff001fee1e = t532;
    *(uint8_t*)0x7fff001fee1d = t533;
    *(uint8_t*)0x7fff001fee1c = t534;
    *(uint8_t*)0x7fff001fee1b = t535;
    *(uint8_t*)0x7fff001fee1a = t536;
    *(uint8_t*)0x7fff001fee19 = t537;
    *(uint64_t*)0x7fff001fee18 = v5811;

    // 0x1413e6a25: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v5836;

    // 0x1413e6a30: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t545;
    *(uint8_t*)0x7fff001fed6e = t546;
    *(uint8_t*)0x7fff001fed6d = t547;
    *(uint8_t*)0x7fff001fed6c = t548;
    *(uint8_t*)0x7fff001fed6b = t549;
    *(uint8_t*)0x7fff001fed6a = t550;
    *(uint8_t*)0x7fff001fed69 = t551;
    *(uint64_t*)0x7fff001fed68 = v5859;

    // 0x1413e6a3b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t552;
    *(uint8_t*)0x7fff001fed2e = t553;
    *(uint8_t*)0x7fff001fed2d = t554;
    *(uint8_t*)0x7fff001fed2c = t555;
    *(uint8_t*)0x7fff001fed2b = t556;
    *(uint8_t*)0x7fff001fed2a = t557;
    *(uint8_t*)0x7fff001fed29 = t558;
    *(uint64_t*)0x7fff001fed28 = v5874;

    // 0x1413e6a54: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t559;
    *(uint8_t*)0x7fff001fed36 = t560;
    *(uint8_t*)0x7fff001fed35 = t561;
    *(uint8_t*)0x7fff001fed34 = t562;
    *(uint8_t*)0x7fff001fed33 = t563;
    *(uint8_t*)0x7fff001fed32 = t564;
    *(uint8_t*)0x7fff001fed31 = t565;
    *(uint64_t*)0x7fff001fed30 = v5893;

    // 0x1413e6b05: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v6083;

    // 0x1413e6b13: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6114;

    // 0x1413e6b2f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6149;

    // 0x1413e6b53: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t573;
    *(uint8_t*)0x7fff001fed76 = t574;
    *(uint8_t*)0x7fff001fed75 = t575;
    *(uint8_t*)0x7fff001fed74 = t576;
    *(uint8_t*)0x7fff001fed73 = t577;
    *(uint8_t*)0x7fff001fed72 = t578;
    *(uint8_t*)0x7fff001fed71 = t579;
    *(uint64_t*)0x7fff001fed70 = v6055;

    // 0x1413e6bab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6307;

    // 0x1413e6bb3: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6322;

    // 0x1413e6bbd: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6337;

    // 0x1413e6bd0: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v6369;

    // 0x1413e6bd3: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v6359;

    // 0x1413e6c13: movzx edi, dil
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t594;

    // 0x1413e6c5a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t595;
    *(uint8_t*)0x7fff001fee1e = t596;
    *(uint8_t*)0x7fff001fee1d = t597;
    *(uint8_t*)0x7fff001fee1c = t598;
    *(uint8_t*)0x7fff001fee1b = t599;
    *(uint8_t*)0x7fff001fee1a = t600;
    *(uint8_t*)0x7fff001fee19 = t601;
    *(uint64_t*)0x7fff001fee18 = v6494;

    // 0x1413e6c76: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6541;

    // 0x1413e6c7e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t602;
    *(uint8_t*)0x7fff001fede6 = t603;
    *(uint8_t*)0x7fff001fede5 = t604;
    *(uint8_t*)0x7fff001fede4 = t605;
    *(uint8_t*)0x7fff001fede3 = t606;
    *(uint8_t*)0x7fff001fede2 = t607;
    *(uint8_t*)0x7fff001fede1 = t608;
    *(uint64_t*)0x7fff001fede0 = v6559;

    // 0x1413e6c9b: mov qword ptr [rdx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v6596;

    // 0x1413e6cc8: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t616;
    *(uint8_t*)0x7fff001fee8e = t617;
    *(uint8_t*)0x7fff001fee8d = t618;
    *(uint8_t*)0x7fff001fee8c = t619;
    *(uint8_t*)0x7fff001fee8b = t620;
    *(uint8_t*)0x7fff001fee8a = t621;
    *(uint8_t*)0x7fff001fee89 = t622;
    *(uint64_t*)0x7fff001fee88 = v6656;

    // 0x1413e6d1f: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v6763;

    // 0x1413e6d40: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t630;
    *(uint8_t*)0x7fff001fef36 = t631;
    *(uint8_t*)0x7fff001fef35 = t632;
    *(uint8_t*)0x7fff001fef34 = t633;
    *(uint8_t*)0x7fff001fef33 = t634;
    *(uint8_t*)0x7fff001fef32 = t635;
    *(uint8_t*)0x7fff001fef31 = t636;
    *(uint64_t*)0x7fff001fef30 = v6832;

    // 0x1413e6d4e: mov qword ptr [rax + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t637;
    *(uint8_t*)0x7fff001fef3e = t638;
    *(uint8_t*)0x7fff001fef3d = t639;
    *(uint8_t*)0x7fff001fef3c = t640;
    *(uint8_t*)0x7fff001fef3b = t641;
    *(uint8_t*)0x7fff001fef3a = t642;
    *(uint8_t*)0x7fff001fef39 = t643;
    *(uint64_t*)0x7fff001fef38 = v6851;

    // 0x1413e6d66: mov qword ptr [rax + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t644;
    *(uint8_t*)0x7fff001fef46 = t645;
    *(uint8_t*)0x7fff001fef45 = t646;
    *(uint8_t*)0x7fff001fef44 = t647;
    *(uint8_t*)0x7fff001fef43 = t648;
    *(uint8_t*)0x7fff001fef42 = t649;
    *(uint8_t*)0x7fff001fef41 = t650;
    *(uint64_t*)0x7fff001fef40 = v6888;

    // 0x1413e6dd5: mov qword ptr [r12 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6997;

    // 0x1413e6e3e: mov qword ptr [r12 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7102;

    // 0x1413e6ead: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t651;
    *(uint8_t*)0x7fff001fef96 = t652;
    *(uint8_t*)0x7fff001fef95 = t653;
    *(uint8_t*)0x7fff001fef94 = t654;
    *(uint8_t*)0x7fff001fef93 = t655;
    *(uint8_t*)0x7fff001fef92 = t656;
    *(uint8_t*)0x7fff001fef91 = t657;
    *(uint64_t*)0x7fff001fef90 = v7236;

    // 0x1413e6ee5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v7305;

    // 0x1413e6f3b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t665;
    *(uint8_t*)0x7fff001fefde = t666;
    *(uint8_t*)0x7fff001fefdd = t667;
    *(uint8_t*)0x7fff001fefdc = t668;
    *(uint8_t*)0x7fff001fefdb = t669;
    *(uint8_t*)0x7fff001fefda = t670;
    *(uint8_t*)0x7fff001fefd9 = t671;
    *(uint64_t*)0x7fff001fefd8 = v7390;

    // 0x14047feb8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14047febd;

    // 0x14047fec5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14047fec9;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t672;
    *(uint8_t*)0x7fff001feff6 = t673;
    *(uint8_t*)0x7fff001feff5 = t674;
    *(uint8_t*)0x7fff001feff4 = t675;
    *(uint8_t*)0x7fff001feff3 = t676;
    *(uint8_t*)0x7fff001feff2 = t677;
    *(uint8_t*)0x7fff001feff1 = t678;
    *(uint64_t*)0x7fff001feff0 = v7525;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t679;
    *(uint8_t*)0x7fff001fefee = t680;
    *(uint8_t*)0x7fff001fefed = t681;
    *(uint8_t*)0x7fff001fefec = t682;
    *(uint8_t*)0x7fff001fefeb = t683;
    *(uint8_t*)0x7fff001fefea = t684;
    *(uint8_t*)0x7fff001fefe9 = t685;
    *(uint64_t*)0x7fff001fefe8 = v7557;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t686;
    *(uint8_t*)0x7fff001fefe6 = t687;
    *(uint8_t*)0x7fff001fefe5 = t688;
    *(uint8_t*)0x7fff001fefe4 = t689;
    *(uint8_t*)0x7fff001fefe3 = t690;
    *(uint8_t*)0x7fff001fefe2 = t691;
    *(uint8_t*)0x7fff001fefe1 = t692;
    *(uint64_t*)0x7fff001fefe0 = v7555;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x7019ba1e4143f666: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t693;
    *(uint8_t*)0x1f568a3a64c8e4cc = t693;

    // 0x7019ba1e4143f668: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t694;
    *(uint8_t*)0x1f568a3a64c8e4cc = t694;

    // 0x7019ba1e4143f66a: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t695;
    *(uint8_t*)0x1f568a3a64c8e4cc = t695;

    // 0x7019ba1e4143f66c: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t696;
    *(uint8_t*)0x1f568a3a64c8e4cc = t696;

    // 0x7019ba1e4143f66e: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t697;
    *(uint8_t*)0x1f568a3a64c8e4cc = t697;

    // 0x7019ba1e4143f670: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t698;
    *(uint8_t*)0x1f568a3a64c8e4cc = t698;

    // 0x7019ba1e4143f672: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t699;
    *(uint8_t*)0x1f568a3a64c8e4cc = t699;

    // 0x7019ba1e4143f674: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t700;
    *(uint8_t*)0x1f568a3a64c8e4cc = t700;

    // 0x7019ba1e4143f676: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t701;
    *(uint8_t*)0x1f568a3a64c8e4cc = t701;

    // 0x7019ba1e4143f678: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t702;
    *(uint8_t*)0x1f568a3a64c8e4cc = t702;

    // 0x7019ba1e4143f67a: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t703;
    *(uint8_t*)0x1f568a3a64c8e4cc = t703;

    // 0x7019ba1e4143f67c: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t704;
    *(uint8_t*)0x1f568a3a64c8e4cc = t704;

    // 0x7019ba1e4143f67e: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t705;
    *(uint8_t*)0x1f568a3a64c8e4cc = t705;

    // 0x7019ba1e4143f680: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t706;
    *(uint8_t*)0x1f568a3a64c8e4cc = t706;

    // 0x7019ba1e4143f682: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t707;
    *(uint8_t*)0x1f568a3a64c8e4cc = t707;

    // 0x7019ba1e4143f684: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t708;
    *(uint8_t*)0x1f568a3a64c8e4cc = t708;

    // 0x7019ba1e4143f686: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t709;
    *(uint8_t*)0x1f568a3a64c8e4cc = t709;

    // 0x7019ba1e4143f688: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t710;
    *(uint8_t*)0x1f568a3a64c8e4cc = t710;

    // 0x7019ba1e4143f68a: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t711;
    *(uint8_t*)0x1f568a3a64c8e4cc = t711;

    // 0x7019ba1e4143f68c: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t712;
    *(uint8_t*)0x1f568a3a64c8e4cc = t712;

    // 0x7019ba1e4143f68e: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t713;
    *(uint8_t*)0x1f568a3a64c8e4cc = t713;

    // 0x7019ba1e4143f690: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t714;
    *(uint8_t*)0x1f568a3a64c8e4cc = t714;

    // 0x7019ba1e4143f692: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t715;
    *(uint8_t*)0x1f568a3a64c8e4cc = t715;

    // 0x7019ba1e4143f694: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t716;
    *(uint8_t*)0x1f568a3a64c8e4cc = t716;

    // 0x7019ba1e4143f696: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t717;
    *(uint8_t*)0x1f568a3a64c8e4cc = t717;

    // 0x7019ba1e4143f698: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t718;
    *(uint8_t*)0x1f568a3a64c8e4cc = t718;

    // 0x7019ba1e4143f69a: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t719;
    *(uint8_t*)0x1f568a3a64c8e4cc = t719;

    // 0x7019ba1e4143f69c: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t720;
    *(uint8_t*)0x1f568a3a64c8e4cc = t720;

    // 0x7019ba1e4143f69e: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t721;
    *(uint8_t*)0x1f568a3a64c8e4cc = t721;

    // 0x7019ba1e4143f6a0: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t722;
    *(uint8_t*)0x1f568a3a64c8e4cc = t722;

    // 0x7019ba1e4143f6a2: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t723;
    *(uint8_t*)0x1f568a3a64c8e4cc = t723;

    // 0x7019ba1e4143f6a4: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t724;
    *(uint8_t*)0x1f568a3a64c8e4cc = t724;

    // 0x7019ba1e4143f6a6: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t725;
    *(uint8_t*)0x1f568a3a64c8e4cc = t725;

    // 0x7019ba1e4143f6a8: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t726;
    *(uint8_t*)0x1f568a3a64c8e4cc = t726;

    // 0x7019ba1e4143f6aa: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t727;
    *(uint8_t*)0x1f568a3a64c8e4cc = t727;

    // 0x7019ba1e4143f6ac: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t728;
    *(uint8_t*)0x1f568a3a64c8e4cc = t728;

    // 0x7019ba1e4143f6ae: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t729;
    *(uint8_t*)0x1f568a3a64c8e4cc = t729;

    // 0x7019ba1e4143f6b0: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t730;
    *(uint8_t*)0x1f568a3a64c8e4cc = t730;

    // 0x7019ba1e4143f6b2: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t731;
    *(uint8_t*)0x1f568a3a64c8e4cc = t731;

    // 0x7019ba1e4143f6b4: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t732;
    *(uint8_t*)0x1f568a3a64c8e4cc = t732;

    // 0x7019ba1e4143f6b6: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t733;
    *(uint8_t*)0x1f568a3a64c8e4cc = t733;

    // 0x7019ba1e4143f6b8: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t734;
    *(uint8_t*)0x1f568a3a64c8e4cc = t734;

    // 0x7019ba1e4143f6ba: add byte ptr [rax], al
    *(uint8_t*)0x1f568a3a64c8e4cc = t735;
    *(uint8_t*)0x1f568a3a64c8e4cc = t735;
```
