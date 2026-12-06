# Devirtualized pseudocode — chain driver_14043a324

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a324` |
| seed | `0xc7e3d3b9e61d280e` |
| insns_emulated | `3434` |
| expected_insns | `747` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa8f8761c6938db9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 746 |
| raw mem_writes | 6189 |
| stmts after lifting | 1829 |
| constant-only writes before fold | 890 |
| constant-only writes after fold  | 890 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 378 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xa8f8761c6938c758
   rcx = 0xa95cbe9d87884497
   rdx = 0x632b52cc9b653263
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa8f8761c6938dba0
```

## CSE common sub-expressions

```
    t1 = (v3283 ^ v3281)
    t2 = (v3285 * v3281)
    t3 = (v3296 >> 0x3c)
    t4 = (v3305 >> 0x20)
    t5 = (v3307 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
    t6 = (v3323 ^ v3321)
    t7 = (v3327 * v3321)
    t8 = (v3338 >> 0x3c)
    t9 = (v3347 >> 0x20)
   t10 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t11 = (v3314 ^ v3292)
   t12 = (v3363 * v3281)
   t13 = (v3356 ^ v3334)
   t14 = (v3374 * v3321)
   t15 = (v3387 ^ v3385)
   t16 = (v3389 * v3385)
   t17 = (v3400 >> 0x3c)
   t18 = (v3409 >> 0x20)
   t19 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t20 = (v3418 ^ v3396)
   t21 = (v3425 * v3385)
   t22 = (v3446 + v3438)
   t23 = (v3438 + v2403)
   t24 = (v3381 ^ v3370)
   t25 = (v3504 + v3486)
   t26 = (v3432 ^ v3370)
   t27 = (v3521 ^ v3514)
   t28 = concat(0x0, ((v3535 == 0) ? 0x1 : 0x0))
   t29 = (v3552 ^ v3550)
   t30 = (v3567 * v3550)
   t31 = (v3578 >> 0x3c)
   t32 = (v3587 >> 0x20)
   t33 = (v3589 >> (zext<64>(extract<7:0>(v3580)) & 0x3f))
   t34 = (v3596 ^ v3574)
   t35 = (v3603 * v3550)
   t36 = (v3610 ^ v3370)
   t37 = (v3621 ^ v3614)
   t38 = concat(0x0, ((v3635 == 0) ? 0x1 : 0x0))
   t39 = (v3630 | v3530)
   t40 = concat(0x0, ((v3662 == 1) ? 0x1 : 0x0))
   t41 = (v3668 ^ v3666)
   t42 = (v3670 * v3666)
   t43 = (v3681 >> 0x3c)
   t44 = (v3690 >> 0x20)
   t45 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t46 = (v3699 ^ v3677)
   t47 = (v3706 * v3666)
   t48 = (v3713 ^ v3370)
   t49 = concat(0x0, ((v3739 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3739 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3758)
   t52 = (v3783 ^ v3781)
   t53 = (v3787 * v3781)
   t54 = (v3798 >> 0x3c)
   t55 = (v3807 >> 0x20)
   t56 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t57 = (v3825 ^ v3823)
   t58 = (v3829 * v3823)
   t59 = (v3840 >> 0x3c)
   t60 = (v3849 >> 0x20)
   t61 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t62 = (v3816 ^ v3794)
   t63 = (v3865 * v3781)
   t64 = (v3858 ^ v3836)
   t65 = (v3876 * v3823)
   t66 = (v3872 ^ v3883)
   t67 = (v3894 ^ v3887)
   t68 = (v3905 ^ v3903)
   t69 = (v3907 * v3903)
   t70 = (v3918 >> 0x3c)
   t71 = (v3927 >> 0x20)
   t72 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t73 = (v3936 ^ v3914)
   t74 = (v3943 * v3903)
   t75 = (v3950 ^ v3883)
   t76 = (v3961 ^ v3954)
   t77 = (v3506 * v3766)
   t78 = (v3996 - v3970)
   t79 = (v3963 | v3896)
   t80 = concat(extract<63:8>(v3836), ((v4015 == 1) ? 0x1 : 0x0))
   t81 = (v4021 ^ v4019)
   t82 = (v4036 * v4019)
   t83 = (v4047 >> 0x3c)
   t84 = (v4056 >> 0x20)
   t85 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t86 = (v4065 ^ v4043)
   t87 = (v4072 * v4019)
   t88 = (v4079 ^ v3883)
   t89 = concat(0x0, ((v4112 == 1) ? 0x1 : 0x0))
   t90 = (v4118 ^ v4116)
   t91 = (v4120 * v4116)
   t92 = (v4131 >> 0x3c)
   t93 = (v4140 >> 0x20)
   t94 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t95 = (v4149 ^ v4127)
   t96 = (v4176 * v4116)
   t97 = (v4183 ^ v3883)
   t98 = (v4213 - v4205)
   t99 = (v4223 + v4215)
  t100 = (v4241 ^ v4239)
  t101 = (v4243 * v4239)
  t102 = (v4254 >> 0x3c)
  t103 = (v4263 >> 0x20)
  t104 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
  t105 = (v4272 ^ v4250)
  t106 = (v4287 * v4239)
  t107 = (v4300 ^ v4298)
  t108 = (v4302 * v4298)
  t109 = (v4313 >> 0x3c)
  t110 = (v4322 >> 0x20)
  t111 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
  t112 = (v4331 ^ v4309)
  t113 = (v4338 * v4298)
  t114 = (v4345 ^ v4294)
  t115 = (v4356 ^ v4349)
  t116 = (v4367 ^ v4365)
  t117 = (v4369 * v4365)
  t118 = (v4380 >> 0x3c)
  t119 = (v4389 >> 0x20)
  t120 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
  t121 = (v4398 ^ v4376)
  t122 = (v4405 * v4365)
  t123 = (v4412 ^ v4294)
  t124 = (v4425 ^ v4423)
  t125 = (v4440 * v4423)
  t126 = (v4451 >> 0x3c)
  t127 = (v4460 >> 0x20)
  t128 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t129 = (v4476 ^ v4416)
  t130 = (v4478 | v4358)
  t131 = (v4469 ^ v4447)
  t132 = (v4492 * v4423)
  t133 = (v4499 ^ v4294)
  t134 = (v4510 ^ v4503)
  t135 = (v4539 - v4279)
  t136 = (v4512 | v4485)
  t137 = concat(0x0, ((v4578 == 1) ? 0x1 : 0x0))
  t138 = (v4584 ^ v4582)
  t139 = (v4586 * v4582)
  t140 = (v4597 >> 0x3c)
  t141 = (v4606 >> 0x20)
  t142 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
  t143 = (v4615 ^ v4593)
  t144 = (v4642 * v4582)
  t145 = (v4649 ^ v4294)
  t146 = (v4653 - v4279)
  t147 = (v4684 ^ v4682)
  t148 = (v4686 * v4682)
  t149 = (v4697 >> 0x3c)
  t150 = (v4706 >> 0x20)
  t151 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
  t152 = (v4722 + v4668)
  t153 = (v4715 ^ v4693)
  t154 = (v4732 * v4682)
  t155 = (v4745 ^ v4743)
  t156 = (v4747 * v4743)
  t157 = (v4758 >> 0x3c)
  t158 = (v4767 >> 0x20)
  t159 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
  t160 = (v4776 ^ v4754)
  t161 = (v4783 * v4743)
  t162 = (v4739 ^ v4790)
  t163 = (v4801 ^ v4794)
  t164 = (v4812 ^ v4810)
  t165 = (v4814 * v4810)
  t166 = (v4825 >> 0x3c)
  t167 = (v4834 >> 0x20)
  t168 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
  t169 = (v4843 ^ v4821)
  t170 = (v4850 * v4810)
  t171 = (v4857 ^ v4790)
  t172 = (v4868 ^ v4861)
  t173 = (v4902 - v4894)
  t174 = (v4870 | v4803)
  t175 = concat(extract<63:8>(v4803), ((v4934 == 1) ? 0x1 : 0x0))
  t176 = (v4940 ^ v4938)
  t177 = (v4942 * v4938)
  t178 = (v4953 >> 0x3c)
  t179 = (v4962 >> 0x20)
  t180 = (v4964 >> (zext<64>(extract<7:0>(v4955)) & 0x3f))
  t181 = concat(extract<63:8>(v4803), 0x0)
  t182 = (v4971 ^ v4949)
  t183 = (v4985 * v4938)
  t184 = (v4992 ^ v4790)
  t185 = concat(0x0, ((v5018 == 1) ? 0x1 : 0x0))
  t186 = (v5024 ^ v5022)
  t187 = (v5026 * v5022)
  t188 = (v5037 >> 0x3c)
  t189 = (v5046 >> 0x20)
  t190 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
  t191 = (v5055 ^ v5033)
  t192 = (v5071 * v5022)
  t193 = (v5078 ^ v4790)
  t194 = (v5100 - v4279)
  t195 = (v5134 + v5126)
  t196 = (v4894 + v5155)
  t197 = (v5184 + v5176)
  t198 = (v5442 - v5435)
  t199 = (v5444 * v5493)
  t200 = (v5500 + v5504)
  t201 = (v5726 - v5719)
  t202 = (v5728 * v5493)
  t203 = (v5736 + v5719)
  t204 = (v5759 | v3637)
  t205 = (v5768 | v5761)
  t206 = (v5800 * v5793)
  t207 = (v5808 + v5802)
  t208 = (v5818 * v5806)
  t209 = (v5824 + v5820)
  t210 = (v5826 * v3325)
  t211 = (v5838 - v5435)
  t212 = (v5840 * v5493)
  t213 = (v5848 + v5504)
  t214 = zext<?>(v5860)
  t215 = zext<?>(v5863)
  t216 = (v5864 + v5864)
  t217 = (v5879 + v4678)
  t218 = (v5881 - v5871)
  t219 = (v5899 & v5542)
  t220 = (v5889 & v5542)
  t221 = (v5891 & v5542)
  t222 = (v5810 * v4678)
  t223 = (v5926 >> 0x21)
  t224 = (v4678 >> 0x20)
  t225 = zext<?>(v5942)
  t226 = concat(0x0, (((~(v5959) & ~(v5963)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v5967)
  t228 = zext<?>(v6057)
  t229 = zext<?>(v6066)
  t230 = zext<?>(v6075)
  t231 = (v6076 << 0x21)
  t232 = (v6084 | v5915)
  t233 = (v6098 - v6091)
  t234 = (v6100 * v5493)
  t235 = (v6108 + v6091)
  t236 = (v6142 - v6150)
  t237 = (v6160 + v6152)
  t238 = (v6193 - v6183)
  t239 = (v6195 + v5082)
  t240 = (v6211 - v6183)
  t241 = (v6235 + v6227)
  t242 = (v6183 + v6140)
  t243 = (v6261 + v6253)
  t244 = (v6296 + v4187)
  t245 = (v6351 * v6353)
  t246 = (v6359 * v6353)
  t247 = (v6365 + v6361)
  t248 = (v6396 + v6388)
  t249 = (v6418 + v6410)
  t250 = (v6440 + v6432)
  t251 = (v6355 + v6320)
  t252 = (v6494 + v6486)
  t253 = (v6496 + v5985)
  t254 = (v6678 * v6676)
  t255 = (v6684 >> 0x20)
  t256 = (v6693 >> 0x3c)
  t257 = (v6686 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
  t258 = (v6702 ^ v6680)
  t259 = (v6709 * v6676)
  t260 = (v6716 ^ v6594)
  t261 = (v6740 * v6720)
  t262 = (v6746 ^ v6594)
  t263 = (v6748 ^ v6742)
  t264 = (v6720 * v6674)
  t265 = (v6766 - v6762)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v3448)
  t351 = extract<55:48>(v3448)
  t352 = extract<47:40>(v3448)
  t353 = extract<39:32>(v3448)
  t354 = extract<31:24>(v3448)
  t355 = extract<23:16>(v3448)
  t356 = extract<15:8>(v3448)
  t357 = extract<63:56>(v3467)
  t358 = extract<55:48>(v3467)
  t359 = extract<47:40>(v3467)
  t360 = extract<39:32>(v3467)
  t361 = extract<31:24>(v3467)
  t362 = extract<23:16>(v3467)
  t363 = extract<15:8>(v3467)
  t364 = extract<63:56>(v3486)
  t365 = extract<55:48>(v3486)
  t366 = extract<47:40>(v3486)
  t367 = extract<39:32>(v3486)
  t368 = extract<31:24>(v3486)
  t369 = extract<23:16>(v3486)
  t370 = extract<15:8>(v3486)
  t371 = extract<63:56>(v3325)
  t372 = extract<55:48>(v3325)
  t373 = extract<47:40>(v3325)
  t374 = extract<39:32>(v3325)
  t375 = extract<31:24>(v3325)
  t376 = extract<23:16>(v3325)
  t377 = extract<15:8>(v3325)
  t378 = (v3717 - v3724)
  t379 = (extract<31:0>(v3756) & extract<31:0>(v3664))
  t380 = extract<63:56>(v3759)
  t381 = extract<55:48>(v3759)
  t382 = extract<47:40>(v3759)
  t383 = extract<39:32>(v3759)
  t384 = extract<31:24>(v3758)
  t385 = extract<23:16>(v3758)
  t386 = extract<15:8>(v3758)
  t387 = extract<63:56>(v3827)
  t388 = extract<55:48>(v3827)
  t389 = extract<47:40>(v3827)
  t390 = extract<39:32>(v3827)
  t391 = extract<31:24>(v3827)
  t392 = extract<23:16>(v3827)
  t393 = extract<15:8>(v3827)
  t394 = (v4090 - v4097)
  t395 = extract<63:56>(v4187)
  t396 = extract<55:48>(v4187)
  t397 = extract<47:40>(v4187)
  t398 = extract<39:32>(v4187)
  t399 = extract<31:24>(v4187)
  t400 = extract<23:16>(v4187)
  t401 = extract<15:8>(v4187)
  t402 = extract<63:56>(v4237)
  t403 = extract<55:48>(v4237)
  t404 = extract<47:40>(v4237)
  t405 = extract<39:32>(v4237)
  t406 = extract<31:24>(v4237)
  t407 = extract<23:16>(v4237)
  t408 = extract<15:8>(v4237)
  t409 = (v4996 - v5003)
  t410 = extract<63:56>(v5082)
  t411 = extract<55:48>(v5082)
  t412 = extract<47:40>(v5082)
  t413 = extract<39:32>(v5082)
  t414 = extract<31:24>(v5082)
  t415 = extract<23:16>(v5082)
  t416 = extract<15:8>(v5082)
  t417 = extract<63:56>(v5211)
  t418 = extract<55:48>(v5211)
  t419 = extract<47:40>(v5211)
  t420 = extract<39:32>(v5211)
  t421 = extract<31:24>(v5211)
  t422 = extract<23:16>(v5211)
  t423 = extract<15:8>(v5211)
  t424 = extract<63:56>(v5523)
  t425 = extract<55:48>(v5523)
  t426 = extract<47:40>(v5523)
  t427 = extract<39:32>(v5523)
  t428 = extract<31:24>(v5523)
  t429 = extract<23:16>(v5523)
  t430 = extract<15:8>(v5523)
  t431 = extract<63:56>(v5740)
  t432 = extract<55:48>(v5740)
  t433 = extract<47:40>(v5740)
  t434 = extract<39:32>(v5740)
  t435 = extract<31:24>(v5740)
  t436 = extract<23:16>(v5740)
  t437 = extract<15:8>(v5740)
  t438 = extract<31:0>(v4678)
  t439 = (v5860 & 0x9b653263)
  t440 = (extract<31:0>(v5935) & 0x632b52cc)
  t441 = (v5915 - v5908)
  t442 = (extract<31:0>(v5965) | v5942)
  t443 = (v5908 - v5901)
  t444 = extract<63:56>(v5985)
  t445 = extract<55:48>(v5985)
  t446 = extract<47:40>(v5985)
  t447 = extract<39:32>(v5985)
  t448 = extract<31:24>(v5985)
  t449 = extract<23:16>(v5985)
  t450 = extract<15:8>(v5985)
  t451 = extract<63:56>(v5998)
  t452 = extract<55:48>(v5998)
  t453 = extract<47:40>(v5998)
  t454 = extract<39:32>(v5998)
  t455 = extract<31:24>(v5998)
  t456 = extract<23:16>(v5998)
  t457 = extract<15:8>(v5998)
  t458 = extract<63:56>(v6011)
  t459 = extract<55:48>(v6011)
  t460 = extract<47:40>(v6011)
  t461 = extract<39:32>(v6011)
  t462 = extract<31:24>(v6011)
  t463 = extract<23:16>(v6011)
  t464 = extract<15:8>(v6011)
  t465 = extract<63:56>(v5922)
  t466 = extract<55:48>(v5922)
  t467 = extract<47:40>(v5922)
  t468 = extract<39:32>(v5922)
  t469 = extract<31:24>(v5922)
  t470 = extract<23:16>(v5922)
  t471 = extract<15:8>(v5922)
  t472 = extract<63:56>(v5834)
  t473 = extract<55:48>(v5834)
  t474 = extract<47:40>(v5834)
  t475 = extract<39:32>(v5834)
  t476 = extract<31:24>(v5834)
  t477 = extract<23:16>(v5834)
  t478 = extract<15:8>(v5834)
  t479 = extract<63:56>(v5852)
  t480 = extract<55:48>(v5852)
  t481 = extract<47:40>(v5852)
  t482 = extract<39:32>(v5852)
  t483 = extract<31:24>(v5852)
  t484 = extract<23:16>(v5852)
  t485 = extract<15:8>(v5852)
  t486 = (extract<31:0>(v5928) + zext<?>(v5977))
  t487 = (v6057 - v5967)
  t488 = (v6066 + 0x3195a966)
  t489 = extract<63:56>(v6112)
  t490 = extract<55:48>(v6112)
  t491 = extract<47:40>(v6112)
  t492 = extract<39:32>(v6112)
  t493 = extract<31:24>(v6112)
  t494 = extract<23:16>(v6112)
  t495 = extract<15:8>(v6112)
  t496 = extract<63:56>(v6277)
  t497 = extract<55:48>(v6277)
  t498 = extract<47:40>(v6277)
  t499 = extract<39:32>(v6277)
  t500 = extract<31:24>(v6277)
  t501 = extract<23:16>(v6277)
  t502 = extract<15:8>(v6277)
  t503 = extract<63:56>(v6550)
  t504 = extract<55:48>(v6550)
  t505 = extract<47:40>(v6550)
  t506 = extract<39:32>(v6550)
  t507 = extract<31:24>(v6550)
  t508 = extract<23:16>(v6550)
  t509 = extract<15:8>(v6550)
  t510 = extract<63:56>(v6558)
  t511 = extract<55:48>(v6558)
  t512 = extract<47:40>(v6558)
  t513 = extract<39:32>(v6558)
  t514 = extract<31:24>(v6558)
  t515 = extract<23:16>(v6558)
  t516 = extract<15:8>(v6558)
  t517 = extract<63:56>(v6590)
  t518 = extract<55:48>(v6590)
  t519 = extract<47:40>(v6590)
  t520 = extract<39:32>(v6590)
  t521 = extract<31:24>(v6590)
  t522 = extract<23:16>(v6590)
  t523 = extract<15:8>(v6590)
  t524 = extract<63:56>(v6588)
  t525 = extract<55:48>(v6588)
  t526 = extract<47:40>(v6588)
  t527 = extract<39:32>(v6588)
  t528 = extract<31:24>(v6588)
  t529 = extract<23:16>(v6588)
  t530 = extract<15:8>(v6588)
  t531 = extract<63:56>(v6544)
  t532 = extract<55:48>(v6544)
  t533 = extract<47:40>(v6544)
  t534 = extract<39:32>(v6544)
  t535 = extract<31:24>(v6544)
  t536 = extract<23:16>(v6544)
  t537 = extract<15:8>(v6544)
  t538 = extract<7:0>(v6768)
  t539 = (0x2 * extract<7:0>(v6768))
  t540 = (0x3 * extract<7:0>(v6768))
  t541 = (0x4 * extract<7:0>(v6768))
  t542 = (0x5 * extract<7:0>(v6768))
  t543 = (0x6 * extract<7:0>(v6768))
  t544 = (0x7 * extract<7:0>(v6768))
  t545 = (0x8 * extract<7:0>(v6768))
  t546 = (0x9 * extract<7:0>(v6768))
  t547 = (0xa * extract<7:0>(v6768))
  t548 = (0xb * extract<7:0>(v6768))
  t549 = (0xc * extract<7:0>(v6768))
  t550 = (0xd * extract<7:0>(v6768))
  t551 = (0xe * extract<7:0>(v6768))
  t552 = (0xf * extract<7:0>(v6768))
  t553 = (0x10 * extract<7:0>(v6768))
  t554 = (0x11 * extract<7:0>(v6768))
  t555 = (0x12 * extract<7:0>(v6768))
  t556 = (0x13 * extract<7:0>(v6768))
  t557 = (0x14 * extract<7:0>(v6768))
  t558 = (0x15 * extract<7:0>(v6768))
  t559 = (0x16 * extract<7:0>(v6768))
  t560 = (0x17 * extract<7:0>(v6768))
  t561 = (0x18 * extract<7:0>(v6768))
  t562 = (0x19 * extract<7:0>(v6768))
  t563 = (0x1a * extract<7:0>(v6768))
  t564 = (0x1b * extract<7:0>(v6768))
  t565 = (0x1c * extract<7:0>(v6768))
  t566 = (0x1d * extract<7:0>(v6768))
  t567 = (0x1e * extract<7:0>(v6768))
  t568 = (0x1f * extract<7:0>(v6768))
  t569 = (0x20 * extract<7:0>(v6768))
  t570 = (0x21 * extract<7:0>(v6768))
  t571 = (0x22 * extract<7:0>(v6768))
  t572 = (0x23 * extract<7:0>(v6768))
  t573 = (0x24 * extract<7:0>(v6768))
  t574 = (0x25 * extract<7:0>(v6768))
  t575 = (0x26 * extract<7:0>(v6768))
  t576 = (0x27 * extract<7:0>(v6768))
  t577 = (0x28 * extract<7:0>(v6768))
  t578 = (0x29 * extract<7:0>(v6768))
  t579 = (0x2a * extract<7:0>(v6768))
  t580 = (0x2b * extract<7:0>(v6768))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141012a92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099e660: mov rbp, rsp
    rbp = v2770;

    // 0x14099e66a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14099e672: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14099e699: mov rdi, rdx
    rdi = v2822;

    // 0x14099e6db: mov r9, r11
    r9 = v2792;

    // 0x14099e6de: mov rax, r11
    rax = v2792;

    // 0x14099e6f1: mov r11, r9
    r11 = v2925;

    // 0x14099e6fb: mov r11, rax
    r11 = v2899;

    // 0x14099e72d: mov r10, rax
    r10 = v2899;

    // 0x14099e746: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14099e751: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14099e768: btr r13, 0x3f
    r13 = v3012;

    // 0x14099e76d: add rcx, rdi
    rcx = v2837;

    // 0x14099e776: add r13, r9
    r13 = v3079;

    // 0x14099e795: sub rsi, rdi
    rsi = v2857;

    // 0x14099e798: sub rsi, r13
    rsi = v3155;

    // 0x14099e79f: add r13, rcx
    r13 = v3089;

    // 0x14099e7a2: add r13, rsi
    r13 = v3175;

    // 0x14099e7da: mov r13, rdx
    r13 = v2886;

    // 0x14099e7ed: add rsi, rdi
    rsi = v3254;

    // 0x14099e801: mov r8, r11
    r8 = v3055;

    // 0x14099e804: xor r8, rsi
    r8 = t1;

    // 0x14099e807: imul r8, rsi
    r8 = t2;

    // 0x14099e80b: mov rcx, r8
    rcx = v3292;

    // 0x14099e80e: shr rcx, 0x3c
    rcx = t3;

    // 0x14099e812: mov rdi, r8
    rdi = v3292;

    // 0x14099e815: shr rdi, 0x20
    rdi = t4;

    // 0x14099e819: shr rdi, cl
    rdi = t5;

    // 0x14099e826: mov r10, r11
    r10 = v3055;

    // 0x14099e829: mov rbx, r11
    rbx = v3055;

    // 0x14099e82c: xor r10, r9
    r10 = t6;

    // 0x14099e82f: imul r10, r9
    r10 = t7;

    // 0x14099e833: mov rcx, r10
    rcx = v3334;

    // 0x14099e836: shr rcx, 0x3c
    rcx = t8;

    // 0x14099e83a: mov r11, r10
    r11 = v3334;

    // 0x14099e83d: shr r11, 0x20
    r11 = t9;

    // 0x14099e841: shr r11, cl
    r11 = t10;

    // 0x14099e844: xor rdi, r8
    rdi = t11;

    // 0x14099e847: imul rdi, rsi
    rdi = t12;

    // 0x14099e84b: xor r11, r10
    r11 = t13;

    // 0x14099e84e: imul r11, r9
    r11 = t14;

    // 0x14099e85c: mov r8, rbx
    r8 = v3325;

    // 0x14099e85f: xor r8, rsi
    r8 = t15;

    // 0x14099e862: imul r8, rsi
    r8 = t16;

    // 0x14099e866: mov rcx, r8
    rcx = v3396;

    // 0x14099e869: shr rcx, 0x3c
    rcx = t17;

    // 0x14099e86d: mov r9, r8
    r9 = v3396;

    // 0x14099e870: shr r9, 0x20
    r9 = t18;

    // 0x14099e874: shr r9, cl
    r9 = t19;

    // 0x14099e877: xor r9, r8
    r9 = t20;

    // 0x14099e87a: imul r9, rsi
    r9 = t21;

    // 0x14099e88b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14099e890: add rax, rcx
    rax = t22;

    // 0x14099e897: add rcx, qword ptr [r12 + 0x150]
    rcx = t23;

    // 0x14099e8a6: xor r11, rdi
    r11 = t24;

    // 0x14099e8ba: add rsi, r11
    rsi = t25;

    // 0x14099e8bd: xor r9, rdi
    r9 = t26;

    // 0x14099e8cc: xor r8, r9
    r8 = t27;

    // 0x14099e8cf: setne al
    rax = t28;

    // 0x14099e8e3: mov r10, rbx
    r10 = v3325;

    // 0x14099e8e6: mov rax, rbx
    rax = v3325;

    // 0x14099e8f0: xor r10, r9
    r10 = t29;

    // 0x14099e8f3: imul r10, r9
    r10 = t30;

    // 0x14099e8f7: mov rcx, r10
    rcx = v3574;

    // 0x14099e8fa: shr rcx, 0x3c
    rcx = t31;

    // 0x14099e8fe: mov r11, r10
    r11 = v3574;

    // 0x14099e901: shr r11, 0x20
    r11 = t32;

    // 0x14099e905: shr r11, cl
    r11 = t33;

    // 0x14099e908: xor r11, r10
    r11 = t34;

    // 0x14099e90b: imul r11, r9
    r11 = t35;

    // 0x14099e90f: xor r11, rdi
    r11 = t36;

    // 0x14099e91f: xor rcx, r11
    rcx = t37;

    // 0x14099e922: setne r9b
    r9 = t38;

    // 0x14099e92f: or rcx, r8
    rcx = t39;

    // 0x14099e932: sete bl
    rbx = t40;

    // 0x14099e93f: mov r9, rax
    r9 = v3554;

    // 0x14099e942: xor r9, r8
    r9 = t41;

    // 0x14099e945: imul r9, r8
    r9 = t42;

    // 0x14099e949: mov rcx, r9
    rcx = v3677;

    // 0x14099e94c: shr rcx, 0x3c
    rcx = t43;

    // 0x14099e950: mov r10, r9
    r10 = v3677;

    // 0x14099e953: shr r10, 0x20
    r10 = t44;

    // 0x14099e957: shr r10, cl
    r10 = t45;

    // 0x14099e95a: xor r10, r9
    r10 = t46;

    // 0x14099e95d: imul r10, r8
    r10 = t47;

    // 0x14099e961: xor r10, rdi
    r10 = t48;

    // 0x14099e973: setne al
    rax = t49;

    // 0x14099e982: sete cl
    rcx = t50;

    // 0x14099e985: and ecx, ebx
    rcx = t51;

    // 0x14099e987: mov r14, rcx
    r14 = v3759;

    // 0x14099e98e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14099e9a0: mov r10, rcx
    r10 = v3779;

    // 0x14099e9a3: mov rdi, rcx
    rdi = v3779;

    // 0x14099e9a6: xor r10, r9
    r10 = t52;

    // 0x14099e9a9: imul r10, r9
    r10 = t53;

    // 0x14099e9ad: mov rcx, r10
    rcx = v3794;

    // 0x14099e9b0: shr rcx, 0x3c
    rcx = t54;

    // 0x14099e9b4: mov r8, r10
    r8 = v3794;

    // 0x14099e9b7: shr r8, 0x20
    r8 = t55;

    // 0x14099e9bb: shr r8, cl
    r8 = t56;

    // 0x14099e9c8: mov rbx, rdi
    rbx = v3785;

    // 0x14099e9cb: mov rax, rdi
    rax = v3785;

    // 0x14099e9ce: xor rbx, r11
    rbx = t57;

    // 0x14099e9d1: imul rbx, r11
    rbx = t58;

    // 0x14099e9d5: mov rcx, rbx
    rcx = v3836;

    // 0x14099e9d8: shr rcx, 0x3c
    rcx = t59;

    // 0x14099e9dc: mov rdi, rbx
    rdi = v3836;

    // 0x14099e9df: shr rdi, 0x20
    rdi = t60;

    // 0x14099e9e3: shr rdi, cl
    rdi = t61;

    // 0x14099e9e6: xor r8, r10
    r8 = t62;

    // 0x14099e9e9: imul r8, r9
    r8 = t63;

    // 0x14099e9ed: xor rdi, rbx
    rdi = t64;

    // 0x14099e9f0: imul rdi, r11
    rdi = t65;

    // 0x14099e9f4: xor r8, rdi
    r8 = t66;

    // 0x14099ea01: xor r9, r8
    r9 = t67;

    // 0x14099ea0e: mov r10, rax
    r10 = v3827;

    // 0x14099ea11: xor r10, r8
    r10 = t68;

    // 0x14099ea14: imul r10, r8
    r10 = t69;

    // 0x14099ea18: mov rcx, r10
    rcx = v3914;

    // 0x14099ea1b: shr rcx, 0x3c
    rcx = t70;

    // 0x14099ea1f: mov r11, r10
    r11 = v3914;

    // 0x14099ea22: shr r11, 0x20
    r11 = t71;

    // 0x14099ea26: shr r11, cl
    r11 = t72;

    // 0x14099ea29: xor r11, r10
    r11 = t73;

    // 0x14099ea2c: imul r11, r8
    r11 = t74;

    // 0x14099ea30: xor r11, rdi
    r11 = t75;

    // 0x14099ea3d: xor rcx, r11
    rcx = t76;

    // 0x14099ea40: imul rsi, r14
    rsi = t77;

    // 0x14099ea47: mov rdx, qword ptr [rbp - 8]
    rdx = v2822;

    // 0x14099ea5c: sub r8, rsi
    r8 = t78;

    // 0x14099ea63: or rcx, r9
    rcx = t79;

    // 0x14099ea66: sete bl
    rbx = t80;

    // 0x14099ea73: mov r10, rax
    r10 = v3827;

    // 0x14099ea76: mov r14, rax
    r14 = v3827;

    // 0x14099ea7d: xor r10, r9
    r10 = t81;

    // 0x14099ea80: imul r10, r9
    r10 = t82;

    // 0x14099ea84: mov rcx, r10
    rcx = v4043;

    // 0x14099ea87: shr rcx, 0x3c
    rcx = t83;

    // 0x14099ea8b: mov r11, r10
    r11 = v4043;

    // 0x14099ea8e: shr r11, 0x20
    r11 = t84;

    // 0x14099ea92: shr r11, cl
    r11 = t85;

    // 0x14099ea95: xor r11, r10
    r11 = t86;

    // 0x14099ea98: imul r11, r9
    r11 = t87;

    // 0x14099ea9e: xor r11, rdi
    r11 = t88;

    // 0x14099eab0: sete al
    rax = t89;

    // 0x14099eabd: mov r10, r14
    r10 = v4023;

    // 0x14099eac0: xor r10, r9
    r10 = t90;

    // 0x14099eac3: imul r10, r9
    r10 = t91;

    // 0x14099eac7: mov rcx, r10
    rcx = v4127;

    // 0x14099eaca: shr rcx, 0x3c
    rcx = t92;

    // 0x14099eace: mov r11, r10
    r11 = v4127;

    // 0x14099ead1: shr r11, 0x20
    r11 = t93;

    // 0x14099ead5: shr r11, cl
    r11 = t94;

    // 0x14099eae1: xor r11, r10
    r11 = t95;

    // 0x14099eae4: imul r11, r9
    r11 = t96;

    // 0x14099eae8: xor r11, rdi
    r11 = t97;

    // 0x14099eaf2: add r8, rsi
    r8 = v3970;

    // 0x14099eaf5: mov rcx, r11
    rcx = v4187;

    // 0x14099eaf8: sub rcx, r8
    rcx = t98;

    // 0x14099eb05: add rdi, rcx
    rdi = t99;

    // 0x14099eb0c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14099eb1b: mov r9, rax
    r9 = v4237;

    // 0x14099eb1e: xor r9, rsi
    r9 = t100;

    // 0x14099eb21: imul r9, rsi
    r9 = t101;

    // 0x14099eb25: mov rcx, r9
    rcx = v4250;

    // 0x14099eb28: shr rcx, 0x3c
    rcx = t102;

    // 0x14099eb2c: mov rdx, r9
    rdx = v4250;

    // 0x14099eb2f: shr rdx, 0x20
    rdx = t103;

    // 0x14099eb33: shr rdx, cl
    rdx = t104;

    // 0x14099eb36: add rdi, r8
    rdi = v4205;

    // 0x14099eb39: xor rdx, r9
    rdx = t105;

    // 0x14099eb3c: imul rdx, rsi
    rdx = t106;

    // 0x14099eb4a: mov r8, rax
    r8 = v4237;

    // 0x14099eb4d: xor r8, rsi
    r8 = t107;

    // 0x14099eb50: imul r8, rsi
    r8 = t108;

    // 0x14099eb54: mov rcx, r8
    rcx = v4309;

    // 0x14099eb57: shr rcx, 0x3c
    rcx = t109;

    // 0x14099eb5b: mov r9, r8
    r9 = v4309;

    // 0x14099eb5e: shr r9, 0x20
    r9 = t110;

    // 0x14099eb62: shr r9, cl
    r9 = t111;

    // 0x14099eb65: xor r9, r8
    r9 = t112;

    // 0x14099eb68: imul r9, rsi
    r9 = t113;

    // 0x14099eb6c: xor r9, rdx
    r9 = t114;

    // 0x14099eb79: xor rsi, r9
    rsi = t115;

    // 0x14099eb86: mov r10, rax
    r10 = v4237;

    // 0x14099eb89: xor r10, r9
    r10 = t116;

    // 0x14099eb8c: imul r10, r9
    r10 = t117;

    // 0x14099eb90: mov rcx, r10
    rcx = v4376;

    // 0x14099eb93: shr rcx, 0x3c
    rcx = t118;

    // 0x14099eb97: mov r8, r10
    r8 = v4376;

    // 0x14099eb9a: shr r8, 0x20
    r8 = t119;

    // 0x14099eb9e: shr r8, cl
    r8 = t120;

    // 0x14099eba1: xor r8, r10
    r8 = t121;

    // 0x14099eba4: imul r8, r9
    r8 = t122;

    // 0x14099eba8: xor r8, rdx
    r8 = t123;

    // 0x14099ebb5: mov r10, rax
    r10 = v4237;

    // 0x14099ebb8: mov r14, rax
    r14 = v4237;

    // 0x14099ebbf: xor r10, r9
    r10 = t124;

    // 0x14099ebc2: imul r10, r9
    r10 = t125;

    // 0x14099ebc6: mov rcx, r10
    rcx = v4447;

    // 0x14099ebc9: shr rcx, 0x3c
    rcx = t126;

    // 0x14099ebcd: mov r11, r10
    r11 = v4447;

    // 0x14099ebd0: shr r11, 0x20
    r11 = t127;

    // 0x14099ebd4: shr r11, cl
    r11 = t128;

    // 0x14099ebe1: xor rcx, r8
    rcx = t129;

    // 0x14099ebe4: or rcx, rsi
    rcx = t130;

    // 0x14099ebe7: xor r11, r10
    r11 = t131;

    // 0x14099ebea: imul r11, r9
    r11 = t132;

    // 0x14099ebee: xor r11, rdx
    r11 = t133;

    // 0x14099ebfb: xor rsi, r11
    rsi = t134;

    // 0x14099ec12: sub r10, rdi
    r10 = t135;

    // 0x14099ec22: or rsi, rcx
    rsi = t136;

    // 0x14099ec25: sete al
    rax = t137;

    // 0x14099ec32: mov r9, r14
    r9 = v4427;

    // 0x14099ec35: xor r9, r8
    r9 = t138;

    // 0x14099ec38: imul r9, r8
    r9 = t139;

    // 0x14099ec3c: mov rcx, r9
    rcx = v4593;

    // 0x14099ec3f: shr rcx, 0x3c
    rcx = t140;

    // 0x14099ec43: mov rsi, r9
    rsi = v4593;

    // 0x14099ec46: shr rsi, 0x20
    rsi = t141;

    // 0x14099ec4a: shr rsi, cl
    rsi = t142;

    // 0x14099ec50: mov r11, rax
    r11 = v4622;

    // 0x14099ec57: xor rsi, r9
    rsi = t143;

    // 0x14099ec5a: imul rsi, r8
    rsi = t144;

    // 0x14099ec5e: xor rsi, rdx
    rsi = t145;

    // 0x14099ec61: sub rsi, rdi
    rsi = t146;

    // 0x14099ec64: sub rsi, r10
    rsi = v4660;

    // 0x14099ec67: mov rax, r12
    rax = v2673;

    // 0x14099ec6a: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14099ec6f: mov r13, rax
    r13 = v4676;

    // 0x14099ec7c: mov r8, r12
    r8 = v4678;

    // 0x14099ec7f: xor r8, rdx
    r8 = t147;

    // 0x14099ec82: imul r8, rdx
    r8 = t148;

    // 0x14099ec86: mov rcx, r8
    rcx = v4693;

    // 0x14099ec89: shr rcx, 0x3c
    rcx = t149;

    // 0x14099ec8d: mov r9, r8
    r9 = v4693;

    // 0x14099ec90: shr r9, 0x20
    r9 = t150;

    // 0x14099ec94: shr r9, cl
    r9 = t151;

    // 0x14099eca1: add rax, rsi
    rax = t152;

    // 0x14099eca4: xor r9, r8
    r9 = t153;

    // 0x14099eca7: imul r9, rdx
    r9 = t154;

    // 0x14099ecb5: mov r8, r12
    r8 = v4678;

    // 0x14099ecb8: xor r8, rsi
    r8 = t155;

    // 0x14099ecbb: imul r8, rsi
    r8 = t156;

    // 0x14099ecbf: mov rcx, r8
    rcx = v4754;

    // 0x14099ecc2: shr rcx, 0x3c
    rcx = t157;

    // 0x14099ecc6: mov rdx, r8
    rdx = v4754;

    // 0x14099ecc9: shr rdx, 0x20
    rdx = t158;

    // 0x14099eccd: shr rdx, cl
    rdx = t159;

    // 0x14099ecd0: xor rdx, r8
    rdx = t160;

    // 0x14099ecd3: imul rdx, rsi
    rdx = t161;

    // 0x14099ecd7: xor r9, rdx
    r9 = t162;

    // 0x14099ece4: xor r8, r9
    r8 = t163;

    // 0x14099ecf1: mov r9, r12
    r9 = v4678;

    // 0x14099ecf4: xor r9, rsi
    r9 = t164;

    // 0x14099ecf7: imul r9, rsi
    r9 = t165;

    // 0x14099ecfb: mov rcx, r9
    rcx = v4821;

    // 0x14099ecfe: shr rcx, 0x3c
    rcx = t166;

    // 0x14099ed02: mov rbx, r9
    rbx = v4821;

    // 0x14099ed05: shr rbx, 0x20
    rbx = t167;

    // 0x14099ed09: shr rbx, cl
    rbx = t168;

    // 0x14099ed0c: xor rbx, r9
    rbx = t169;

    // 0x14099ed0f: imul rbx, rsi
    rbx = t170;

    // 0x14099ed13: xor rbx, rdx
    rbx = t171;

    // 0x14099ed20: xor rcx, rbx
    rcx = t172;

    // 0x14099ed27: mov r11, qword ptr [rbp - 0x18]
    r11 = v3142;

    // 0x14099ed35: add rsi, rdi
    rsi = v4279;

    // 0x14099ed42: sub r9, rsi
    r9 = t173;

    // 0x14099ed50: or rcx, r8
    rcx = t174;

    // 0x14099ed53: sete r8b
    r8 = t175;

    // 0x14099ed61: mov r14, r12
    r14 = v4678;

    // 0x14099ed64: xor r14, rbx
    r14 = t176;

    // 0x14099ed67: imul r14, rbx
    r14 = t177;

    // 0x14099ed6b: mov rcx, r14
    rcx = v4949;

    // 0x14099ed6e: shr rcx, 0x3c
    rcx = t178;

    // 0x14099ed72: mov r15, r14
    r15 = v4949;

    // 0x14099ed75: shr r15, 0x20
    r15 = t179;

    // 0x14099ed79: shr r15, cl
    r15 = t180;

    // 0x14099ed7c: and r8b, r11b
    r8 = t181;

    // 0x14099ed7f: xor r15, r14
    r15 = t182;

    // 0x14099ed82: imul r15, rbx
    r15 = t183;

    // 0x14099ed86: xor r15, rdx
    r15 = t184;

    // 0x14099ed99: sete r11b
    r11 = t185;

    // 0x14099eda7: mov r15, r12
    r15 = v4678;

    // 0x14099edaa: xor r15, r14
    r15 = t186;

    // 0x14099edad: imul r15, r14
    r15 = t187;

    // 0x14099edb1: mov rcx, r15
    rcx = v5033;

    // 0x14099edb4: shr rcx, 0x3c
    rcx = t188;

    // 0x14099edb8: mov rbx, r15
    rbx = v5033;

    // 0x14099edbb: shr rbx, 0x20
    rbx = t189;

    // 0x14099edbf: shr rbx, cl
    rbx = t190;

    // 0x14099edc9: xor rbx, r15
    rbx = t191;

    // 0x14099edcc: imul rbx, r14
    rbx = t192;

    // 0x14099edd0: xor rbx, rdx
    rbx = t193;

    // 0x14099edd7: mov rcx, rbx
    rcx = v5082;

    // 0x14099edda: sub rcx, rdi
    rcx = t194;

    // 0x14099eddd: sub rcx, r10
    rcx = v5102;

    // 0x14099ede0: sub rcx, rax
    rcx = v5110;

    // 0x14099ede3: sub rcx, r9
    rcx = v5118;

    // 0x14099edf0: add rax, rcx
    rax = t195;

    // 0x14099edf7: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x14099edff: add rsi, rcx
    rsi = t196;

    // 0x14099ee02: add rsi, r9
    rsi = v5168;

    // 0x14099ee0f: add rcx, rsi
    rcx = t197;

    // 0x14099ee16: mov rbx, r11
    rbx = v5064;

    // 0x14099ee1d: add rcx, rax
    rcx = v5186;

    // 0x14099ee32: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v2406;

    // 0x14099ee3e: mov rax, rsi
    rax = v5240;

    // 0x14099ee44: mov r13, rsi
    r13 = v5240;

    // 0x14099ee55: mov rdi, r9
    rdi = v5269;

    // 0x14099ee63: add rdi, r15
    rdi = v5282;

    // 0x14099ee6d: mov r10, rdx
    r10 = v5294;

    // 0x14099ee74: add r10, rdi
    r10 = v5286;

    // 0x14099ee91: add r8, r8
    r8 = v5333;

    // 0x14099ee9a: add r10, r11
    r10 = v5348;

    // 0x14099ee9d: mov r11, r10
    r11 = v5350;

    // 0x14099eea0: sub r10, r8
    r10 = v5350;

    // 0x14099eeda: mov rax, qword ptr [rbp - 0x20]
    rax = v3448;

    // 0x14099eede: sub rax, r9
    rax = t198;

    // 0x14099eee1: mov r13, qword ptr [rbp - 0x48]
    r13 = v4549;

    // 0x14099eee5: or r13, qword ptr [rbp - 0x38]
    r13 = v4912;

    // 0x14099eee9: or r13, qword ptr [rbp - 0x50]
    r13 = v3978;

    // 0x14099eeed: or r13, rbx
    r13 = v5198;

    // 0x14099eef0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3759;

    // 0x14099eef4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4622;

    // 0x14099eef8: or rsi, rbx
    rsi = v5475;

    // 0x14099eefb: or rsi, r13
    rsi = v5479;

    // 0x14099eefe: or rsi, qword ptr [rbp - 0x40]
    rsi = v5486;

    // 0x14099ef02: imul rax, rsi
    rax = t199;

    // 0x14099ef0d: add rax, r14
    rax = t200;

    // 0x14099ef21: mov rax, rcx
    rax = v5324;

    // 0x14099ef42: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3183;

    // 0x14099ef49: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3262;

    // 0x14099ef91: mov rcx, qword ptr [rbp - 8]
    rcx = v4237;

    // 0x14099ef95: sub rcx, rax
    rcx = t201;

    // 0x14099ef98: imul rcx, rsi
    rcx = t202;

    // 0x14099ef9c: add rcx, rax
    rcx = t203;

    // 0x14099efa3: mov rax, qword ptr [rbp - 0xa8]
    rax = v3537;

    // 0x14099efaa: or rax, qword ptr [rbp - 0x98]
    rax = t204;

    // 0x14099efb1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3741;

    // 0x14099efb8: or rdx, rax
    rdx = t205;

    // 0x14099efbb: or rdx, rbx
    rdx = v5770;

    // 0x14099efbe: or rdx, r13
    rdx = v5777;

    // 0x14099efc1: mov r15, qword ptr [rbp - 0x40]
    r15 = v4158;

    // 0x14099efc5: or rdx, r15
    rdx = v5784;

    // 0x14099efd2: imul rcx, rdx
    rcx = t206;

    // 0x14099efd6: mov rdi, rdx
    rdi = v5793;

    // 0x14099efe3: add rax, rcx
    rax = t207;

    // 0x14099eff0: imul rdx, rdi
    rdx = t208;

    // 0x14099effe: add rcx, rdx
    rcx = t209;

    // 0x14099f001: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t210;

    // 0x14099f009: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3467;

    // 0x14099f010: sub r11, r9
    r11 = t211;

    // 0x14099f013: imul r11, rsi
    r11 = t212;

    // 0x14099f017: add r11, qword ptr [rbp - 0x10]
    r11 = t213;

    // 0x14099f01b: mov edi, r12d
    rdi = t214;

    // 0x14099f01e: and edi, 0x9b653263
    rdi = t215;

    // 0x14099f024: add rdi, rdi
    rdi = t216;

    // 0x14099f02c: add rdx, r12
    rdx = t217;

    // 0x14099f02f: mov r8, rdx
    r8 = v5881;

    // 0x14099f032: sub rdx, rdi
    rdx = t218;

    // 0x14099f035: mov r9, r12
    r9 = v4678;

    // 0x14099f038: and r9, r14
    r9 = t219;

    // 0x14099f03b: and r8, r14
    r8 = t220;

    // 0x14099f03e: and rdx, r14
    rdx = t221;

    // 0x14099f041: imul rax, r12
    rax = t222;

    // 0x14099f045: mov rdi, r12
    rdi = v4678;

    // 0x14099f048: shr rdi, 0x21
    rdi = t223;

    // 0x14099f04c: shr r12, 0x20
    r12 = t224;

    // 0x14099f050: and r12d, 0x632b52cc
    r12 = t225;

    // 0x14099f05d: seta r10b
    r10 = t226;

    // 0x14099f061: or r10d, r12d
    r10 = t227;

    // 0x14099f067: mov r12, qword ptr [rbp - 0x68]
    r12 = v4680;

    // 0x14099f06b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5211;

    // 0x14099f073: mov r8, qword ptr [rbp - 0x20]
    r8 = v5523;

    // 0x14099f07c: mov r8, qword ptr [rbp - 8]
    r8 = v5740;

    // 0x14099f09a: adc edi, 0
    rdi = t228;

    // 0x14099f09d: sub edi, r10d
    rdi = t229;

    // 0x14099f0a0: add edi, 0x3195a966
    rdi = t230;

    // 0x14099f0a6: shl rdi, 0x21
    rdi = t231;

    // 0x14099f0aa: or rdi, rdx
    rdi = t232;

    // 0x14099f0ad: mov rax, qword ptr [rbp - 0x80]
    rax = v3827;

    // 0x14099f0b1: sub rax, rdi
    rax = t233;

    // 0x14099f0b4: imul rax, rsi
    rax = t234;

    // 0x14099f0b8: add rax, rdi
    rax = t235;

    // 0x14099f0d1: mov r14, qword ptr [rbp - 0x78]
    r14 = v5155;

    // 0x14099f0d8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3486;

    // 0x14099f0df: sub rcx, rdx
    rcx = t236;

    // 0x14099f0ec: add rax, rcx
    rax = t237;

    // 0x14099f0ef: mov r8, qword ptr [rbp - 0x50]
    r8 = v3978;

    // 0x14099f0f3: or r8, r15
    r8 = v5791;

    // 0x14099f0fa: add rax, rdx
    rax = v6150;

    // 0x14099f0fd: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3064;

    // 0x14099f104: mov rcx, rdi
    rcx = v6191;

    // 0x14099f107: sub rcx, rax
    rcx = t238;

    // 0x14099f10a: add rcx, qword ptr [rbp - 0x18]
    rcx = t239;

    // 0x14099f118: sub rdx, rax
    rdx = t240;

    // 0x14099f11b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4912;

    // 0x14099f123: sub rcx, rdx
    rcx = v6203;

    // 0x14099f130: add rsi, rcx
    rsi = t241;

    // 0x14099f133: add rax, r14
    rax = t242;

    // 0x14099f136: add rax, rdx
    rax = v6245;

    // 0x14099f143: add rcx, rax
    rcx = t243;

    // 0x14099f146: mov r11, qword ptr [rbp - 0x60]
    r11 = v5064;

    // 0x14099f14e: add rcx, rsi
    rcx = v6263;

    // 0x14099f163: add rax, qword ptr [rbp - 0x88]
    rax = t244;

    // 0x14099f16e: mov rdx, r14
    rdx = v6140;

    // 0x14099f174: mov r9, rdi
    r9 = v6191;

    // 0x14099f184: add rcx, rax
    rcx = v6324;

    // 0x14099f199: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3759;

    // 0x14099f19d: imul rax, rcx
    rax = t245;

    // 0x14099f1ab: imul rdx, rcx
    rdx = t246;

    // 0x14099f1b9: add rcx, rdx
    rcx = t247;

    // 0x14099f1c0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4622;

    // 0x14099f1c4: or rdi, qword ptr [rbp - 0x48]
    rdi = v4549;

    // 0x14099f1c8: sub rdx, rcx
    rdx = v6361;

    // 0x14099f1d5: add rsi, rdx
    rsi = t248;

    // 0x14099f1dc: sub rdx, rsi
    rdx = v6388;

    // 0x14099f1e9: add rdi, rdx
    rdi = t249;

    // 0x14099f1f0: sub rdx, rdi
    rdx = v6410;

    // 0x14099f1fd: add r8, rdx
    r8 = t250;

    // 0x14099f204: add rax, r9
    rax = t251;

    // 0x14099f207: add rax, rcx
    rax = v6454;

    // 0x14099f20a: add rax, rsi
    rax = v6462;

    // 0x14099f20d: add rax, rdi
    rax = v6470;

    // 0x14099f210: add rax, r8
    rax = v6478;

    // 0x14099f21d: add rcx, rax
    rcx = t252;

    // 0x14099f220: add rcx, rbx
    rcx = t253;

    // 0x14099f22a: pop rbp
    rbp = v2057;

    // 0x1403e3198: mov rsp, r12
    rsp = v5983;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5998;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6011;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5922;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5834;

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
    rax = v2406;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5852;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6112;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002223b: mov rsi, rcx
    rsi = v6538;

    // 0x140022248: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140022252: mov r10, rdx
    r10 = v6594;

    // 0x140022255: imul r10, r9
    r10 = t254;

    // 0x140022259: mov rbx, r10
    rbx = v6680;

    // 0x14002225c: shr rbx, 0x20
    rbx = t255;

    // 0x140022260: mov rcx, r10
    rcx = v6680;

    // 0x140022263: shr rcx, 0x3c
    rcx = t256;

    // 0x140022267: shr rbx, cl
    rbx = t257;

    // 0x14002226a: xor rbx, r10
    rbx = t258;

    // 0x14002226d: imul rbx, r9
    rbx = t259;

    // 0x140022271: xor rbx, rdx
    rbx = t260;

    // 0x140022277: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14002228a: imul rcx, rbx
    rcx = t261;

    // 0x140022298: xor rdi, rdx
    rdi = t262;

    // 0x14002229b: xor rdi, rcx
    rdi = t263;

    // 0x14002229e: imul rbx, rax
    rbx = t264;

    // 0x1400222a9: sub rax, rbx
    rax = t265;

    // 0x1400222ac: mov rcx, rdi
    rcx = v6755;

    // 0x1400222af: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x14043a33b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141012aa3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141012ab4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14099e65f: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14099e693: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2b7316c81b65c4e;

    // 0x14099e69c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x14099e6ca: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd5061ce607ea85c8;

    // 0x14099e6e7: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14099e705: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14099e730: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x14099e738: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x14099e759: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3064;

    // 0x14099e78a: cmp r15, r8
    *(bytes<0>*)<sym> = 0xb1e6bd98d43f98be;

    // 0x14099e791: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3142;

    // 0x14099e7a5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x50;
    *(uint8_t*)0x7fff001fed76 = 0x1a;
    *(uint8_t*)0x7fff001fed75 = 0xc2;
    *(uint8_t*)0x7fff001fed74 = 0xb5;
    *(uint8_t*)0x7fff001fed73 = 0x5c;
    *(uint8_t*)0x7fff001fed72 = 0xb1;
    *(uint8_t*)0x7fff001fed71 = 0x87;
    *(uint64_t*)0x7fff001fed70 = v3183;

    // 0x14099e7f0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x2;
    *(uint8_t*)0x7fff001fed81 = 0x22;
    *(uint64_t*)0x7fff001fed80 = v3262;

    // 0x14099e893: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v3448;

    // 0x14099e89f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t357;
    *(uint8_t*)0x7fff001fed7e = t358;
    *(uint8_t*)0x7fff001fed7d = t359;
    *(uint8_t*)0x7fff001fed7c = t360;
    *(uint8_t*)0x7fff001fed7b = t361;
    *(uint8_t*)0x7fff001fed7a = t362;
    *(uint8_t*)0x7fff001fed79 = t363;
    *(uint64_t*)0x7fff001fed78 = v3467;

    // 0x14099e8a9: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t364;
    *(uint8_t*)0x7fff001fed6e = t365;
    *(uint8_t*)0x7fff001fed6d = t366;
    *(uint8_t*)0x7fff001fed6c = t367;
    *(uint8_t*)0x7fff001fed6b = t368;
    *(uint8_t*)0x7fff001fed6a = t369;
    *(uint8_t*)0x7fff001fed69 = t370;
    *(uint64_t*)0x7fff001fed68 = v3486;

    // 0x14099e8d2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3537;

    // 0x14099e8e9: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t371;
    *(uint8_t*)0x7fff001fed96 = t372;
    *(uint8_t*)0x7fff001fed95 = t373;
    *(uint8_t*)0x7fff001fed94 = t374;
    *(uint8_t*)0x7fff001fed93 = t375;
    *(uint8_t*)0x7fff001fed92 = t376;
    *(uint8_t*)0x7fff001fed91 = t377;
    *(uint64_t*)0x7fff001fed90 = v3325;

    // 0x14099e926: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3637;

    // 0x14099e970: cmp r10, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x14099e976: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3741;

    // 0x14099e985: and ecx, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x14099e98a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t380;
    *(uint8_t*)0x7fff001fedde = t381;
    *(uint8_t*)0x7fff001feddd = t382;
    *(uint8_t*)0x7fff001feddc = t383;
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint64_t*)0x7fff001fedd8 = v3759;

    // 0x14099ea4e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3978;

    // 0x14099ea79: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t387;
    *(uint8_t*)0x7fff001fedb6 = t388;
    *(uint8_t*)0x7fff001fedb5 = t389;
    *(uint8_t*)0x7fff001fedb4 = t390;
    *(uint8_t*)0x7fff001fedb3 = t391;
    *(uint8_t*)0x7fff001fedb2 = t392;
    *(uint8_t*)0x7fff001fedb1 = t393;
    *(uint64_t*)0x7fff001fedb0 = v3827;

    // 0x14099eaad: cmp r11, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x14099eadd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4158;

    // 0x14099eaeb: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t395;
    *(uint8_t*)0x7fff001fedae = t396;
    *(uint8_t*)0x7fff001fedad = t397;
    *(uint8_t*)0x7fff001fedac = t398;
    *(uint8_t*)0x7fff001fedab = t399;
    *(uint8_t*)0x7fff001fedaa = t400;
    *(uint8_t*)0x7fff001feda9 = t401;
    *(uint64_t*)0x7fff001feda8 = v4187;

    // 0x14099ebbb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t402;
    *(uint8_t*)0x7fff001fee2e = t403;
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2c = t405;
    *(uint8_t*)0x7fff001fee2b = t406;
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee29 = t408;
    *(uint64_t*)0x7fff001fee28 = v4237;

    // 0x14099ec01: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x97;
    *(uint8_t*)0x7fff001fee06 = 0x80;
    *(uint8_t*)0x7fff001fee05 = 0x5;
    *(uint8_t*)0x7fff001fee04 = 0xad;
    *(uint8_t*)0x7fff001fee03 = 0x29;
    *(uint8_t*)0x7fff001fee02 = 0x9e;
    *(uint8_t*)0x7fff001fee01 = 0x63;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x14099ec18: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4549;

    // 0x14099ec53: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4622;

    // 0x14099ed48: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4912;

    // 0x14099ed96: cmp r15, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x14099edd3: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
    *(uint64_t*)0x7fff001fee18 = v5082;

    // 0x14099edf3: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4680;

    // 0x14099edfb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x11;
    *(uint8_t*)0x7fff001fedbd = 0xd9;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0xab;
    *(uint8_t*)0x7fff001fedba = 0x43;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v5155;

    // 0x14099ee19: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5064;

    // 0x14099ee20: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t417;
    *(uint8_t*)0x7fff001fedc6 = t418;
    *(uint8_t*)0x7fff001fedc5 = t419;
    *(uint8_t*)0x7fff001fedc4 = t420;
    *(uint8_t*)0x7fff001fedc3 = t421;
    *(uint8_t*)0x7fff001fedc2 = t422;
    *(uint8_t*)0x7fff001fedc1 = t423;
    *(uint64_t*)0x7fff001fedc0 = v5211;

    // 0x14099ef09: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v5504;

    // 0x14099ef10: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v5523;

    // 0x14099ef2b: cmp r15, rdi
    *(bytes<0>*)<sym> = v5282;

    // 0x14099ef32: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5324;

    // 0x14099ef50: mov qword ptr [rdx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x22;
    *(uint64_t*)0x7fff001ff008 = v5597;

    // 0x14099ef5f: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099ef7e: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099ef9f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t431;
    *(uint8_t*)0x7fff001fee2e = t432;
    *(uint8_t*)0x7fff001fee2d = t433;
    *(uint8_t*)0x7fff001fee2c = t434;
    *(uint8_t*)0x7fff001fee2b = t435;
    *(uint8_t*)0x7fff001fee2a = t436;
    *(uint8_t*)0x7fff001fee29 = t437;
    *(uint64_t*)0x7fff001fee28 = v5740;

    // 0x14099f01b: mov edi, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x14099f01e: and edi, 0x9b653263
    *(bytes<0>*)<sym> = t439;

    // 0x14099f050: and r12d, 0x632b52cc
    *(bytes<0>*)<sym> = t440;

    // 0x14099f05a: cmp rdx, r8
    *(bytes<0>*)<sym> = t441;

    // 0x14099f061: or r10d, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x14099f064: cmp r8, r9
    *(bytes<0>*)<sym> = t443;

    // 0x14099f06f: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v5985;

    // 0x14099f077: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v5998;

    // 0x14099f080: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v6011;

    // 0x14099f085: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
    *(uint64_t*)0x7fff001fee90 = v5922;

    // 0x14099f08a: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
    *(uint64_t*)0x7fff001feec8 = v5834;

    // 0x14099f092: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v5852;

    // 0x14099f09a: adc edi, 0
    *(bytes<0>*)<sym> = t486;

    // 0x14099f09d: sub edi, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x14099f0a0: add edi, 0x3195a966
    *(bytes<0>*)<sym> = t488;

    // 0x14099f0bb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v6112;

    // 0x14099f151: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v6277;

    // 0x14099f187: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6332;

    // 0x1403e319b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1403e31a0;

    // 0x1403e31a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1403e31ac;

    // 0x140022232: push r14
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v6550;

    // 0x140022234: push rsi
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v6558;

    // 0x140022235: push rdi
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v6590;

    // 0x140022236: push rbx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v6588;

    // 0x140022274: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t531;
    *(uint8_t*)0x7fff001ff05e = t532;
    *(uint8_t*)0x7fff001ff05d = t533;
    *(uint8_t*)0x7fff001ff05c = t534;
    *(uint8_t*)0x7fff001ff05b = t535;
    *(uint8_t*)0x7fff001ff05a = t536;
    *(uint8_t*)0x7fff001ff059 = t537;
    *(uint64_t*)0x7fff001ff058 = v6544;

    // 0x1400222af: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x22;
    *(uint64_t*)0x7fff001fefa8 = 0x1400222b1;

    // 0xa8f8761c6938c758: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t538;
    *(uint8_t*)0xa8f8761c6938c758 = t538;

    // 0xa8f8761c6938c75a: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t539;
    *(uint8_t*)0xa8f8761c6938c758 = t539;

    // 0xa8f8761c6938c75c: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t540;
    *(uint8_t*)0xa8f8761c6938c758 = t540;

    // 0xa8f8761c6938c75e: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t541;
    *(uint8_t*)0xa8f8761c6938c758 = t541;

    // 0xa8f8761c6938c760: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t542;
    *(uint8_t*)0xa8f8761c6938c758 = t542;

    // 0xa8f8761c6938c762: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t543;
    *(uint8_t*)0xa8f8761c6938c758 = t543;

    // 0xa8f8761c6938c764: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t544;
    *(uint8_t*)0xa8f8761c6938c758 = t544;

    // 0xa8f8761c6938c766: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t545;
    *(uint8_t*)0xa8f8761c6938c758 = t545;

    // 0xa8f8761c6938c768: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t546;
    *(uint8_t*)0xa8f8761c6938c758 = t546;

    // 0xa8f8761c6938c76a: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t547;
    *(uint8_t*)0xa8f8761c6938c758 = t547;

    // 0xa8f8761c6938c76c: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t548;
    *(uint8_t*)0xa8f8761c6938c758 = t548;

    // 0xa8f8761c6938c76e: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t549;
    *(uint8_t*)0xa8f8761c6938c758 = t549;

    // 0xa8f8761c6938c770: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t550;
    *(uint8_t*)0xa8f8761c6938c758 = t550;

    // 0xa8f8761c6938c772: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t551;
    *(uint8_t*)0xa8f8761c6938c758 = t551;

    // 0xa8f8761c6938c774: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t552;
    *(uint8_t*)0xa8f8761c6938c758 = t552;

    // 0xa8f8761c6938c776: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t553;
    *(uint8_t*)0xa8f8761c6938c758 = t553;

    // 0xa8f8761c6938c778: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t554;
    *(uint8_t*)0xa8f8761c6938c758 = t554;

    // 0xa8f8761c6938c77a: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t555;
    *(uint8_t*)0xa8f8761c6938c758 = t555;

    // 0xa8f8761c6938c77c: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t556;
    *(uint8_t*)0xa8f8761c6938c758 = t556;

    // 0xa8f8761c6938c77e: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t557;
    *(uint8_t*)0xa8f8761c6938c758 = t557;

    // 0xa8f8761c6938c780: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t558;
    *(uint8_t*)0xa8f8761c6938c758 = t558;

    // 0xa8f8761c6938c782: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t559;
    *(uint8_t*)0xa8f8761c6938c758 = t559;

    // 0xa8f8761c6938c784: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t560;
    *(uint8_t*)0xa8f8761c6938c758 = t560;

    // 0xa8f8761c6938c786: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t561;
    *(uint8_t*)0xa8f8761c6938c758 = t561;

    // 0xa8f8761c6938c788: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t562;
    *(uint8_t*)0xa8f8761c6938c758 = t562;

    // 0xa8f8761c6938c78a: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t563;
    *(uint8_t*)0xa8f8761c6938c758 = t563;

    // 0xa8f8761c6938c78c: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t564;
    *(uint8_t*)0xa8f8761c6938c758 = t564;

    // 0xa8f8761c6938c78e: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t565;
    *(uint8_t*)0xa8f8761c6938c758 = t565;

    // 0xa8f8761c6938c790: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t566;
    *(uint8_t*)0xa8f8761c6938c758 = t566;

    // 0xa8f8761c6938c792: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t567;
    *(uint8_t*)0xa8f8761c6938c758 = t567;

    // 0xa8f8761c6938c794: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t568;
    *(uint8_t*)0xa8f8761c6938c758 = t568;

    // 0xa8f8761c6938c796: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t569;
    *(uint8_t*)0xa8f8761c6938c758 = t569;

    // 0xa8f8761c6938c798: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t570;
    *(uint8_t*)0xa8f8761c6938c758 = t570;

    // 0xa8f8761c6938c79a: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t571;
    *(uint8_t*)0xa8f8761c6938c758 = t571;

    // 0xa8f8761c6938c79c: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t572;
    *(uint8_t*)0xa8f8761c6938c758 = t572;

    // 0xa8f8761c6938c79e: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t573;
    *(uint8_t*)0xa8f8761c6938c758 = t573;

    // 0xa8f8761c6938c7a0: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t574;
    *(uint8_t*)0xa8f8761c6938c758 = t574;

    // 0xa8f8761c6938c7a2: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t575;
    *(uint8_t*)0xa8f8761c6938c758 = t575;

    // 0xa8f8761c6938c7a4: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t576;
    *(uint8_t*)0xa8f8761c6938c758 = t576;

    // 0xa8f8761c6938c7a6: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t577;
    *(uint8_t*)0xa8f8761c6938c758 = t577;

    // 0xa8f8761c6938c7a8: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t578;
    *(uint8_t*)0xa8f8761c6938c758 = t578;

    // 0xa8f8761c6938c7aa: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t579;
    *(uint8_t*)0xa8f8761c6938c758 = t579;

    // 0xa8f8761c6938c7ac: add byte ptr [rax], al
    *(uint8_t*)0xa8f8761c6938c758 = t580;
    *(uint8_t*)0xa8f8761c6938c758 = t580;
```
