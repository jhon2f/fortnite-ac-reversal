# Devirtualized pseudocode — chain bdll_18040874a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040874a` |
| seed | `0x75bfb8671b35caf3` |
| insns_emulated | `3944` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1167 |
| raw mem_writes | 6818 |
| stmts after lifting | 2849 |
| constant-only writes before fold | 1707 |
| constant-only writes after fold  | 1707 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 922 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b2c
```

## CSE common sub-expressions

```
    t1 = (v2833 * v2805)
    t2 = concat(extract<63:8>(v2054), 0x1)
    t3 = (v2952 * v2805)
    t4 = (v2954 + v2795)
    t5 = (v2966 + 0xfffffffffffffe98)
    t6 = (v2968 - v2958)
    t7 = (v2984 + v2976)
    t8 = zext<?>(v3169)
    t9 = concat(extract<63:8>(v3170), 0x1)
   t10 = (v3486 ^ v3484)
   t11 = (v3488 * v3484)
   t12 = (v3499 >> 0x3c)
   t13 = (v3508 >> 0x20)
   t14 = (v3510 >> (zext<64>(extract<7:0>(v3501)) & 0x3f))
   t15 = (v3517 ^ v3495)
   t16 = (v3524 * v3484)
   t17 = (v3537 ^ v3535)
   t18 = (v3539 * v3535)
   t19 = (v3550 >> 0x3c)
   t20 = (v3559 >> 0x20)
   t21 = (v3561 >> (zext<64>(extract<7:0>(v3552)) & 0x3f))
   t22 = (v3568 ^ v3546)
   t23 = (v3575 * v3535)
   t24 = (v3531 ^ v3582)
   t25 = (v3606 ^ v3593)
   t26 = (v3608 * v3593)
   t27 = (v3619 >> 0x3c)
   t28 = (v3628 >> 0x20)
   t29 = (v3630 >> (zext<64>(extract<7:0>(v3621)) & 0x3f))
   t30 = (v3644 ^ v3586)
   t31 = (v3637 ^ v3615)
   t32 = (v3653 * v3593)
   t33 = (v3660 ^ v3582)
   t34 = (v3684 ^ v3664)
   t35 = (v3686 | v3646)
   t36 = (v3702 ^ v3700)
   t37 = (v3704 * v3700)
   t38 = (v3715 >> 0x3c)
   t39 = (v3724 >> 0x20)
   t40 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t41 = (v3733 ^ v3711)
   t42 = (v3784 * v3700)
   t43 = (v3791 ^ v3671)
   t44 = (v3902 ^ v3857)
   t45 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t46 = (v4113 ^ v4111)
   t47 = (v4115 * v4111)
   t48 = (v4126 >> 0x3c)
   t49 = (v4135 >> 0x20)
   t50 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t51 = (v4153 ^ v4151)
   t52 = (v4155 * v4151)
   t53 = (v4166 >> 0x3c)
   t54 = (v4175 >> 0x20)
   t55 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t56 = (v4144 ^ v4122)
   t57 = (v4191 * v4111)
   t58 = (v4184 ^ v4162)
   t59 = (v4202 * v4151)
   t60 = (v4198 ^ v4209)
   t61 = (v4220 ^ v4213)
   t62 = (v4242 ^ v4229)
   t63 = (v4244 * v4229)
   t64 = (v4255 >> 0x3c)
   t65 = (v4264 >> 0x20)
   t66 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t67 = (v4273 ^ v4251)
   t68 = (v4280 * v4229)
   t69 = (v4287 ^ v4209)
   t70 = (v4309 ^ v4291)
   t71 = (v4311 | v4222)
   t72 = concat(0xeb5a55d6ba4652, ((v4336 == 1) ? 0x1 : 0x0))
   t73 = (v4109 ^ v4340)
   t74 = (v4342 * v4340)
   t75 = (v4353 >> 0x3c)
   t76 = (v4362 >> 0x20)
   t77 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t78 = (v4371 ^ v4349)
   t79 = (v4378 * v4340)
   t80 = (v4385 ^ v4209)
   t81 = concat(0x0, ((v4411 == 1) ? 0x1 : 0x0))
   t82 = (v4481 ^ v4468)
   t83 = concat(extract<63:8>(v4468), 0x1)
   t84 = (v3911 | v3693)
   t85 = concat(0x0, ((v4531 == 0) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v4531 == 0) ? 0x1 : 0x0) | 0x1))
   t87 = zext<?>(v4545)
   t88 = zext<?>(v4548)
   t89 = (v4563 * v4556)
   t90 = (v4569 + v4565)
   t91 = (v4696 + v4698)
   t92 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4778)
   t94 = (v4799 ^ v4797)
   t95 = (v4801 * v4797)
   t96 = (v4812 >> 0x3c)
   t97 = (v4821 >> 0x20)
   t98 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t99 = (v4830 ^ v4808)
  t100 = (v4698 ^ v4844)
  t101 = (v4846 * v4844)
  t102 = (v4857 >> 0x3c)
  t103 = (v4866 >> 0x20)
  t104 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t105 = (v4837 * v4797)
  t106 = (v4875 ^ v4853)
  t107 = (v4886 * v4844)
  t108 = zext<?>(v4897)
  t109 = zext<?>(v4900)
  t110 = (v4893 ^ v4882)
  t111 = (v4915 ^ v4908)
  t112 = (v4924 + v4917)
  t113 = zext<?>(v4936)
  t114 = zext<?>(v4946)
  t115 = zext<?>(v4988)
  t116 = (v5031 * v4779)
  t117 = (v5041 - v5033)
  t118 = (v5033 + v4719)
  t119 = zext<?>(v5102)
  t120 = zext<?>(v5114)
  t121 = zext<?>(v5130)
  t122 = zext<?>(v5133)
  t123 = zext<?>(v5141)
  t124 = zext<?>(v5152)
  t125 = (v4926 >> 0x1a)
  t126 = zext<?>(v5237)
  t127 = zext<?>(v5267)
  t128 = zext<?>(v5275)
  t129 = zext<?>(v5299)
  t130 = zext<?>(v5391)
  t131 = concat(extract<63:16>(v5300), (extract<15:0>(v5299) + zext<?>(v5401)))
  t132 = zext<?>(v5415)
  t133 = zext<?>(v5418)
  t134 = zext<?>(v5430)
  t135 = concat(0x0, zext<?>(v5442))
  t136 = concat(extract<63:16>(v5300), ((extract<15:0>(v5299) + zext<?>(v5401)) + zext<?>(v5458)))
  t137 = zext<?>(v5472)
  t138 = zext<?>(v5481)
  t139 = zext<?>(v5490)
  t140 = zext<?>(v5498)
  t141 = (v5550 * v5558)
  t142 = (v5564 - v5560)
  t143 = (v5560 + v5530)
  t144 = concat(0x0, 0x0, 0x0, 0x0, v5511, v5512, v5513, v5514)
  t145 = (v5646 * v5558)
  t146 = (v5706 + v5714)
  t147 = (v5776 - v5778)
  t148 = (v6622 ^ v6620)
  t149 = (v6624 * v6620)
  t150 = (v6635 >> 0x3c)
  t151 = (v6644 >> 0x20)
  t152 = (v6646 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
  t153 = (v6653 ^ v6631)
  t154 = (v6660 * v6620)
  t155 = (v6667 ^ v3582)
  t156 = (v6721 + v6713)
  t157 = (v6908 ^ v6906)
  t158 = (v6910 * v6906)
  t159 = (v6921 >> 0x3c)
  t160 = (v6930 >> 0x20)
  t161 = (v6932 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t162 = (v6939 ^ v6917)
  t163 = (v6956 * v6906)
  t164 = (v6963 ^ v4209)
  t165 = (v7052 + v7044)
  t166 = (v7135 - v7117)
  t167 = (v7158 + v7137)
  t168 = (v7261 + v7242)
  t169 = (v7608 - v7581)
  t170 = (v7757 - v7755)
  t171 = (v7528 ^ v4468)
  t172 = (v7789 * v7782)
  t173 = (v7795 - v7797)
  t174 = (v7791 - v7797)
  t175 = (v8224 + v8232)
  t176 = (v8301 - v8299)
  t177 = (v8340 - v8299)
  t178 = (v9039 * v9037)
  t179 = (v9045 >> 0x20)
  t180 = (v9054 >> 0x3c)
  t181 = zext<?>(v9065)
  t182 = (v9063 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t183 = (v9068 ^ v9041)
  t184 = (v9075 * v9037)
  t185 = (v9082 ^ v9035)
  t186 = zext<?>(v9363)
  t187 = (v9047 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t188 = (v9041 ^ v9366)
  t189 = (v9373 * v9037)
  t190 = (v9380 ^ v9035)
  t191 = (v9391 * v9086)
  t192 = -(v9393)
  t193 = (v9409 * v9086)
  t194 = -(v9411)
  t195 = (v9427 * v9086)
  t196 = -(v9429)
  t197 = (v9445 * v9086)
  t198 = -(v9447)
  t199 = (v9463 * v9384)
  t200 = (v9469 ^ v9035)
  t201 = (v9471 ^ v9465)
  t202 = (v9485 * v9086)
  t203 = (v9491 - v9487)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2247)
  t261 = extract<55:48>(v2247)
  t262 = extract<47:40>(v2247)
  t263 = extract<39:32>(v2247)
  t264 = extract<31:24>(v2247)
  t265 = extract<23:16>(v2247)
  t266 = extract<15:8>(v2247)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2805)
  t289 = extract<55:48>(v2805)
  t290 = extract<47:40>(v2805)
  t291 = extract<39:32>(v2805)
  t292 = extract<31:24>(v2805)
  t293 = extract<23:16>(v2805)
  t294 = extract<15:8>(v2805)
  t295 = extract<31:0>(v2946)
  t296 = extract<63:56>(v3192)
  t297 = extract<55:48>(v3192)
  t298 = extract<47:40>(v3192)
  t299 = extract<39:32>(v3192)
  t300 = extract<31:24>(v3192)
  t301 = extract<23:16>(v3192)
  t302 = extract<15:8>(v3192)
  t303 = extract<63:56>(v2839)
  t304 = extract<55:48>(v2839)
  t305 = extract<47:40>(v2839)
  t306 = extract<39:32>(v2839)
  t307 = extract<31:24>(v2839)
  t308 = extract<23:16>(v2839)
  t309 = extract<15:8>(v2839)
  t310 = extract<63:56>(v3582)
  t311 = extract<55:48>(v3582)
  t312 = extract<47:40>(v3582)
  t313 = extract<39:32>(v3582)
  t314 = extract<31:24>(v3582)
  t315 = extract<23:16>(v3582)
  t316 = extract<15:8>(v3582)
  t317 = extract<63:56>(v4109)
  t318 = extract<55:48>(v4109)
  t319 = extract<47:40>(v4109)
  t320 = extract<39:32>(v4109)
  t321 = extract<31:24>(v4109)
  t322 = extract<23:16>(v4109)
  t323 = extract<15:8>(v4109)
  t324 = extract<63:56>(v4209)
  t325 = extract<55:48>(v4209)
  t326 = extract<47:40>(v4209)
  t327 = extract<39:32>(v4209)
  t328 = extract<31:24>(v4209)
  t329 = extract<23:16>(v4209)
  t330 = extract<15:8>(v4209)
  t331 = (v4396 - v4403)
  t332 = extract<63:56>(v4468)
  t333 = extract<55:48>(v4468)
  t334 = extract<47:40>(v4468)
  t335 = extract<39:32>(v4468)
  t336 = extract<31:24>(v4468)
  t337 = extract<23:16>(v4468)
  t338 = extract<15:8>(v4468)
  t339 = extract<63:56>(v4483)
  t340 = extract<55:48>(v4483)
  t341 = extract<47:40>(v4483)
  t342 = extract<39:32>(v4483)
  t343 = extract<31:24>(v4483)
  t344 = extract<23:16>(v4483)
  t345 = extract<15:8>(v4483)
  t346 = (((v4531 == 0) ? 0x1 : 0x0) | 0x1)
  t347 = zext<?>(v4544)
  t348 = (v4545 & 0x1)
  t349 = extract<63:56>(v4618)
  t350 = extract<55:48>(v4618)
  t351 = extract<47:40>(v4618)
  t352 = extract<39:32>(v4618)
  t353 = extract<31:24>(v4618)
  t354 = extract<23:16>(v4618)
  t355 = extract<15:8>(v4618)
  t356 = extract<63:56>(v4644)
  t357 = extract<55:48>(v4644)
  t358 = extract<47:40>(v4644)
  t359 = extract<39:32>(v4644)
  t360 = extract<31:24>(v4644)
  t361 = extract<23:16>(v4644)
  t362 = extract<15:8>(v4644)
  t363 = extract<63:56>(v4657)
  t364 = extract<55:48>(v4657)
  t365 = extract<47:40>(v4657)
  t366 = extract<39:32>(v4657)
  t367 = extract<31:24>(v4657)
  t368 = extract<23:16>(v4657)
  t369 = extract<15:8>(v4657)
  t370 = extract<63:56>(v4670)
  t371 = extract<55:48>(v4670)
  t372 = extract<47:40>(v4670)
  t373 = extract<39:32>(v4670)
  t374 = extract<31:24>(v4670)
  t375 = extract<23:16>(v4670)
  t376 = extract<15:8>(v4670)
  t377 = (extract<31:0>(v4776) & extract<31:0>(v4774))
  t378 = extract<63:56>(v4779)
  t379 = extract<55:48>(v4779)
  t380 = extract<47:40>(v4779)
  t381 = extract<39:32>(v4779)
  t382 = extract<31:24>(v4778)
  t383 = extract<23:16>(v4778)
  t384 = extract<15:8>(v4778)
  t385 = extract<31:0>(v4893)
  t386 = (v4897 ^ extract<31:0>(v4882))
  t387 = (0x3ffe000 & extract<31:0>(v4926))
  t388 = (0x1fff & extract<31:0>(v4926))
  t389 = (v4936 >> 0xd)
  t390 = extract<63:56>(v5068)
  t391 = extract<55:48>(v5068)
  t392 = extract<47:40>(v5068)
  t393 = extract<39:32>(v5068)
  t394 = extract<31:24>(v5068)
  t395 = extract<23:16>(v5068)
  t396 = extract<15:8>(v5068)
  t397 = extract<63:56>(v5087)
  t398 = extract<55:48>(v5087)
  t399 = extract<47:40>(v5087)
  t400 = extract<39:32>(v5087)
  t401 = extract<31:24>(v5087)
  t402 = extract<23:16>(v5087)
  t403 = extract<15:8>(v5087)
  t404 = (v4900 ^ 0x5ccac98f)
  t405 = (v5102 + 0x4a950753)
  t406 = extract<31:24>(v5114)
  t407 = extract<23:16>(v5114)
  t408 = extract<15:8>(v5114)
  t409 = extract<31:0>((v5115 + v5110))
  t410 = (v5114 & 0x92)
  t411 = (v5133 + v5133)
  t412 = (v5130 - v5141)
  t413 = extract<31:0>((0x4a950753 + v5103))
  t414 = (v5114 & 0x3ffff)
  t415 = (v5130 & 0x3ffff)
  t416 = extract<31:24>(v5275)
  t417 = extract<23:16>(v5275)
  t418 = extract<15:8>(v5275)
  t419 = (v5237 >> 0x12)
  t420 = (v5267 >> 0x11)
  t421 = extract<31:0>(v5407)
  t422 = extract<31:0>((v5392 + (v5416 * 0x2)))
  t423 = (v5152 & 0x3ffff)
  t424 = (v5275 - v5430)
  t425 = (v5275 - 0x92)
  t426 = extract<31:0>(v5464)
  t427 = (v5472 - extract<31:0>(v5448))
  t428 = (v5481 << 0x12)
  t429 = (v5490 | v5430)
  t430 = extract<31:24>(v5498)
  t431 = extract<23:16>(v5498)
  t432 = extract<15:8>(v5498)
  t433 = extract<7:0>(v5498)
  t434 = extract<63:56>(v5792)
  t435 = extract<55:48>(v5792)
  t436 = extract<47:40>(v5792)
  t437 = extract<39:32>(v5792)
  t438 = extract<31:24>(v5792)
  t439 = extract<23:16>(v5792)
  t440 = extract<15:8>(v5792)
  t441 = extract<63:56>(v7242)
  t442 = extract<55:48>(v7242)
  t443 = extract<47:40>(v7242)
  t444 = extract<39:32>(v7242)
  t445 = extract<31:24>(v7242)
  t446 = extract<23:16>(v7242)
  t447 = extract<15:8>(v7242)
  t448 = extract<63:56>(v7610)
  t449 = extract<55:48>(v7610)
  t450 = extract<47:40>(v7610)
  t451 = extract<39:32>(v7610)
  t452 = extract<31:24>(v7610)
  t453 = extract<23:16>(v7610)
  t454 = extract<15:8>(v7610)
  t455 = extract<63:56>(v7759)
  t456 = extract<55:48>(v7759)
  t457 = extract<47:40>(v7759)
  t458 = extract<39:32>(v7759)
  t459 = extract<31:24>(v7759)
  t460 = extract<23:16>(v7759)
  t461 = extract<15:8>(v7759)
  t462 = extract<63:56>(v8151)
  t463 = extract<55:48>(v8151)
  t464 = extract<47:40>(v8151)
  t465 = extract<39:32>(v8151)
  t466 = extract<31:24>(v8151)
  t467 = extract<23:16>(v8151)
  t468 = extract<15:8>(v8151)
  t469 = extract<63:56>(v8370)
  t470 = extract<55:48>(v8370)
  t471 = extract<47:40>(v8370)
  t472 = extract<39:32>(v8370)
  t473 = extract<31:24>(v8370)
  t474 = extract<23:16>(v8370)
  t475 = extract<15:8>(v8370)
  t476 = extract<63:56>(v8885)
  t477 = extract<55:48>(v8885)
  t478 = extract<47:40>(v8885)
  t479 = extract<39:32>(v8885)
  t480 = extract<31:24>(v8885)
  t481 = extract<23:16>(v8885)
  t482 = extract<15:8>(v8885)
  t483 = extract<63:56>(v8889)
  t484 = extract<55:48>(v8889)
  t485 = extract<47:40>(v8889)
  t486 = extract<39:32>(v8889)
  t487 = extract<31:24>(v8889)
  t488 = extract<23:16>(v8889)
  t489 = extract<15:8>(v8889)
  t490 = extract<63:56>(v8909)
  t491 = extract<55:48>(v8909)
  t492 = extract<47:40>(v8909)
  t493 = extract<39:32>(v8909)
  t494 = extract<31:24>(v8909)
  t495 = extract<23:16>(v8909)
  t496 = extract<15:8>(v8909)
  t497 = extract<63:56>(v8905)
  t498 = extract<55:48>(v8905)
  t499 = extract<47:40>(v8905)
  t500 = extract<39:32>(v8905)
  t501 = extract<31:24>(v8905)
  t502 = extract<23:16>(v8905)
  t503 = extract<15:8>(v8905)
  t504 = extract<63:56>(v8863)
  t505 = extract<55:48>(v8863)
  t506 = extract<47:40>(v8863)
  t507 = extract<39:32>(v8863)
  t508 = extract<31:24>(v8863)
  t509 = extract<23:16>(v8863)
  t510 = extract<15:8>(v8863)
  t511 = extract<63:56>(v8897)
  t512 = extract<55:48>(v8897)
  t513 = extract<47:40>(v8897)
  t514 = extract<39:32>(v8897)
  t515 = extract<31:24>(v8897)
  t516 = extract<23:16>(v8897)
  t517 = extract<15:8>(v8897)
  t518 = extract<31:0>(v9056)
  t519 = extract<7:0>(v9487)
  t520 = (0x2 * extract<7:0>(v9487))
  t521 = (0x3 * extract<7:0>(v9487))
  t522 = (0x4 * extract<7:0>(v9487))
  t523 = (0x5 * extract<7:0>(v9487))
  t524 = (0x6 * extract<7:0>(v9487))
  t525 = (0x7 * extract<7:0>(v9487))
  t526 = (0x8 * extract<7:0>(v9487))
  t527 = (0x9 * extract<7:0>(v9487))
  t528 = (0xa * extract<7:0>(v9487))
  t529 = (0xb * extract<7:0>(v9487))
  t530 = (0xc * extract<7:0>(v9487))
  t531 = (0xd * extract<7:0>(v9487))
  t532 = (0xe * extract<7:0>(v9487))
  t533 = (0xf * extract<7:0>(v9487))
  t534 = (0x10 * extract<7:0>(v9487))
  t535 = (0x11 * extract<7:0>(v9487))
  t536 = (0x12 * extract<7:0>(v9487))
  t537 = (0x13 * extract<7:0>(v9487))
  t538 = (0x14 * extract<7:0>(v9487))
  t539 = (0x15 * extract<7:0>(v9487))
  t540 = (0x16 * extract<7:0>(v9487))
  t541 = (0x17 * extract<7:0>(v9487))
  t542 = (0x18 * extract<7:0>(v9487))
  t543 = (0x19 * extract<7:0>(v9487))
  t544 = (0x1a * extract<7:0>(v9487))
  t545 = (0x1b * extract<7:0>(v9487))
  t546 = (0x1c * extract<7:0>(v9487))
  t547 = (0x1d * extract<7:0>(v9487))
  t548 = (0x1e * extract<7:0>(v9487))
  t549 = (0x1f * extract<7:0>(v9487))
  t550 = (0x20 * extract<7:0>(v9487))
  t551 = (0x21 * extract<7:0>(v9487))
  t552 = (0x22 * extract<7:0>(v9487))
  t553 = (0x23 * extract<7:0>(v9487))
  t554 = (0x24 * extract<7:0>(v9487))
  t555 = (0x25 * extract<7:0>(v9487))
  t556 = (0x26 * extract<7:0>(v9487))
  t557 = (0x27 * extract<7:0>(v9487))
  t558 = (0x28 * extract<7:0>(v9487))
  t559 = (0x29 * extract<7:0>(v9487))
  t560 = (0x2a * extract<7:0>(v9487))
  t561 = (0x2b * extract<7:0>(v9487))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815a7f12: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809e11dc: mov rbp, rsp
    rbp = v2783;

    // 0x1809e11e6: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1809e11ee: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1809e11fa: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x1809e1210: imul rcx, rdi
    rcx = t1;

    // 0x1809e1214: mov r11, rcx
    r11 = v2835;

    // 0x1809e123f: mov r15, r8
    r15 = v2878;

    // 0x1809e1246: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1809e127a: setb r14b
    r14 = t2;

    // 0x1809e128c: imul rax, rdi
    rax = t3;

    // 0x1809e1293: lea rdx, [rax + rbp]
    rdx = t4;

    // 0x1809e1297: add rdx, -0x168
    rdx = t5;

    // 0x1809e129e: sub rdx, rcx
    rdx = t6;

    // 0x1809e12ab: add rax, rdx
    rax = t7;

    // 0x1809e12ae: mov r10, rax
    r10 = v2986;

    // 0x1809e132b: mov edx, r14d
    rdx = t8;

    // 0x1809e132e: or dl, r15b
    rdx = t9;

    // 0x1809e1338: imul r10, rax
    r10 = v2994;

    // 0x1809e13ea: mov rdi, r11
    rdi = v2839;

    // 0x1809e13ed: xor rdi, rsi
    rdi = t10;

    // 0x1809e13f0: imul rdi, rsi
    rdi = t11;

    // 0x1809e13f4: mov rcx, rdi
    rcx = v3495;

    // 0x1809e13f7: shr rcx, 0x3c
    rcx = t12;

    // 0x1809e13fb: mov rdx, rdi
    rdx = v3495;

    // 0x1809e13fe: shr rdx, 0x20
    rdx = t13;

    // 0x1809e1402: shr rdx, cl
    rdx = t14;

    // 0x1809e1405: xor rdx, rdi
    rdx = t15;

    // 0x1809e1408: imul rdx, rsi
    rdx = t16;

    // 0x1809e1416: mov rdi, r11
    rdi = v2839;

    // 0x1809e1419: xor rdi, rsi
    rdi = t17;

    // 0x1809e141c: imul rdi, rsi
    rdi = t18;

    // 0x1809e1420: mov rcx, rdi
    rcx = v3546;

    // 0x1809e1423: shr rcx, 0x3c
    rcx = t19;

    // 0x1809e1427: mov rax, rdi
    rax = v3546;

    // 0x1809e142a: shr rax, 0x20
    rax = t20;

    // 0x1809e142e: shr rax, cl
    rax = t21;

    // 0x1809e1431: xor rax, rdi
    rax = t22;

    // 0x1809e1434: imul rax, rsi
    rax = t23;

    // 0x1809e1438: xor rdx, rax
    rdx = t24;

    // 0x1809e1449: mov rdi, r11
    rdi = v2839;

    // 0x1809e144c: xor rdi, rsi
    rdi = t25;

    // 0x1809e144f: imul rdi, rsi
    rdi = t26;

    // 0x1809e1453: mov rcx, rdi
    rcx = v3615;

    // 0x1809e1456: shr rcx, 0x3c
    rcx = t27;

    // 0x1809e145a: mov r8, rdi
    r8 = v3615;

    // 0x1809e145d: shr r8, 0x20
    r8 = t28;

    // 0x1809e1461: shr r8, cl
    r8 = t29;

    // 0x1809e146e: xor rcx, rdx
    rcx = t30;

    // 0x1809e1471: xor r8, rdi
    r8 = t31;

    // 0x1809e1474: imul r8, rsi
    r8 = t32;

    // 0x1809e1478: xor r8, rax
    r8 = t33;

    // 0x1809e147b: mov rdx, rax
    rdx = v3582;

    // 0x1809e148f: xor r15, r8
    r15 = t34;

    // 0x1809e1492: or r15, rcx
    r15 = t35;

    // 0x1809e149f: mov r8, r11
    r8 = v2839;

    // 0x1809e14a2: xor r8, rsi
    r8 = t36;

    // 0x1809e14a5: imul r8, rsi
    r8 = t37;

    // 0x1809e14a9: mov rcx, r8
    rcx = v3711;

    // 0x1809e14ac: shr rcx, 0x3c
    rcx = t38;

    // 0x1809e14b0: mov rdi, r8
    rdi = v3711;

    // 0x1809e14b3: shr rdi, 0x20
    rdi = t39;

    // 0x1809e14b7: shr rdi, cl
    rdi = t40;

    // 0x1809e14cc: mov r11, rcx
    r11 = v3740;

    // 0x1809e14cf: mov rbx, rcx
    rbx = v3740;

    // 0x1809e14d9: mov rcx, r11
    rcx = v3755;

    // 0x1809e14e0: mov rax, r11
    rax = v3755;

    // 0x1809e14ea: xor rdi, r8
    rdi = t41;

    // 0x1809e14ed: imul rdi, rsi
    rdi = t42;

    // 0x1809e1502: mov r8, rbx
    r8 = v3746;

    // 0x1809e150c: mov rcx, r8
    rcx = v3817;

    // 0x1809e1513: mov r10, r8
    r10 = v3817;

    // 0x1809e1524: xor rdi, rdx
    rdi = t43;

    // 0x1809e1543: mov r13, r12
    r13 = v2673;

    // 0x1809e1552: xor r12, rdi
    r12 = t44;

    // 0x1809e1555: sete cl
    rcx = t45;

    // 0x1809e1566: mov r10, rbx
    r10 = v3746;

    // 0x1809e1574: mov rcx, r10
    rcx = v3953;

    // 0x1809e157b: mov rdi, r10
    rdi = v3953;

    // 0x1809e15a0: mov r10, rbx
    r10 = v3746;

    // 0x1809e15aa: mov rcx, r10
    rcx = v4022;

    // 0x1809e15b1: mov r11, r10
    r11 = v4022;

    // 0x1809e15e7: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2247;

    // 0x1809e15f8: mov r10, rdx
    r10 = v4109;

    // 0x1809e15fb: xor r10, r8
    r10 = t46;

    // 0x1809e15fe: imul r10, r8
    r10 = t47;

    // 0x1809e1602: mov rcx, r10
    rcx = v4122;

    // 0x1809e1605: shr rcx, 0x3c
    rcx = t48;

    // 0x1809e1609: mov rdi, r10
    rdi = v4122;

    // 0x1809e160c: shr rdi, 0x20
    rdi = t49;

    // 0x1809e1610: shr rdi, cl
    rdi = t50;

    // 0x1809e161d: mov rbx, rdx
    rbx = v4109;

    // 0x1809e1620: xor rbx, r11
    rbx = t51;

    // 0x1809e1623: imul rbx, r11
    rbx = t52;

    // 0x1809e1627: mov rcx, rbx
    rcx = v4162;

    // 0x1809e162a: shr rcx, 0x3c
    rcx = t53;

    // 0x1809e162e: mov rsi, rbx
    rsi = v4162;

    // 0x1809e1631: shr rsi, 0x20
    rsi = t54;

    // 0x1809e1635: shr rsi, cl
    rsi = t55;

    // 0x1809e1638: xor rdi, r10
    rdi = t56;

    // 0x1809e163b: imul rdi, r8
    rdi = t57;

    // 0x1809e163f: xor rsi, rbx
    rsi = t58;

    // 0x1809e1642: imul rsi, r11
    rsi = t59;

    // 0x1809e1646: xor rdi, rsi
    rdi = t60;

    // 0x1809e1653: xor r8, rdi
    r8 = t61;

    // 0x1809e1667: mov r10, rdx
    r10 = v4109;

    // 0x1809e166a: xor r10, rdi
    r10 = t62;

    // 0x1809e166d: imul r10, rdi
    r10 = t63;

    // 0x1809e1671: mov rcx, r10
    rcx = v4251;

    // 0x1809e1674: shr rcx, 0x3c
    rcx = t64;

    // 0x1809e1678: mov r11, r10
    r11 = v4251;

    // 0x1809e167b: shr r11, 0x20
    r11 = t65;

    // 0x1809e167f: shr r11, cl
    r11 = t66;

    // 0x1809e1682: xor r11, r10
    r11 = t67;

    // 0x1809e1685: imul r11, rdi
    r11 = t68;

    // 0x1809e1689: xor r11, rsi
    r11 = t69;

    // 0x1809e169d: xor rcx, r11
    rcx = t70;

    // 0x1809e16a0: mov rax, qword ptr [rbp - 0x20]
    rax = v2878;

    // 0x1809e16a6: mov r9, qword ptr [rbp - 0x10]
    r9 = v2820;

    // 0x1809e16ad: or rcx, r8
    rcx = t71;

    // 0x1809e16b0: sete dil
    rdi = t72;

    // 0x1809e16be: xor rdx, r8
    rdx = t73;

    // 0x1809e16c1: imul rdx, r8
    rdx = t74;

    // 0x1809e16c5: mov rcx, rdx
    rcx = v4349;

    // 0x1809e16c8: shr rcx, 0x3c
    rcx = t75;

    // 0x1809e16cc: mov r11, rdx
    r11 = v4349;

    // 0x1809e16cf: shr r11, 0x20
    r11 = t76;

    // 0x1809e16d3: shr r11, cl
    r11 = t77;

    // 0x1809e16d6: xor r11, rdx
    r11 = t78;

    // 0x1809e16d9: imul r11, r8
    r11 = t79;

    // 0x1809e16e0: xor r11, rsi
    r11 = t80;

    // 0x1809e16f6: sete r8b
    r8 = t81;

    // 0x1809e1712: or r8, rax
    r8 = v4437;

    // 0x1809e171c: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x1809e172a: mov rdi, qword ptr [r13 + 0xb8]
    rdi = v2054;

    // 0x1809e1731: xor rdi, rcx
    rdi = t82;

    // 0x1809e1743: setne cl
    rcx = t83;

    // 0x1809e1749: or cl, al
    rcx = t83;

    // 0x1809e174b: or r12, r15
    r12 = t84;

    // 0x1809e174e: setne bl
    rbx = t85;

    // 0x1809e1751: or bl, al
    rbx = t86;

    // 0x1809e1756: movzx esi, bl
    rsi = t87;

    // 0x1809e1759: and esi, ecx
    rsi = t88;

    // 0x1809e175b: or rsi, r8
    rsi = v4549;

    // 0x1809e1768: imul rcx, rsi
    rcx = t89;

    // 0x1809e1776: add rsi, rcx
    rsi = t90;

    // 0x1809e178f: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1809e179a: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1809e17a5: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1809e17b0: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x1809e17b8: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x1809e17c6: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x1809e17d4: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x1809e17e2: mov rax, qword ptr [rbp - 0x80]
    rax = v2998;

    // 0x1809e17e6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2839;

    // 0x1809e17ea: lea rcx, [rax + rdi]
    rcx = t91;

    // 0x1809e17ee: mov rax, qword ptr [rbp - 0x30]
    rax = v3192;

    // 0x1809e180c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2807;

    // 0x1809e182c: sete al
    rax = t92;

    // 0x1809e182f: mov r11, qword ptr [rbp - 0x18]
    r11 = v3918;

    // 0x1809e1833: and r11d, eax
    r11 = t93;

    // 0x1809e1844: mov rsi, rdi
    rsi = v4698;

    // 0x1809e1847: xor rsi, rdx
    rsi = t94;

    // 0x1809e184a: imul rsi, rdx
    rsi = t95;

    // 0x1809e184e: mov rcx, rsi
    rcx = v4808;

    // 0x1809e1851: shr rcx, 0x3c
    rcx = t96;

    // 0x1809e1855: mov rax, rsi
    rax = v4808;

    // 0x1809e1858: shr rax, 0x20
    rax = t97;

    // 0x1809e185c: shr rax, cl
    rax = t98;

    // 0x1809e185f: xor rax, rsi
    rax = t99;

    // 0x1809e186c: xor rdi, rsi
    rdi = t100;

    // 0x1809e186f: imul rdi, rsi
    rdi = t101;

    // 0x1809e1873: mov rcx, rdi
    rcx = v4853;

    // 0x1809e1876: shr rcx, 0x3c
    rcx = t102;

    // 0x1809e187a: mov r10, rdi
    r10 = v4853;

    // 0x1809e187d: shr r10, 0x20
    r10 = t103;

    // 0x1809e1881: shr r10, cl
    r10 = t104;

    // 0x1809e1884: imul rax, rdx
    rax = t105;

    // 0x1809e1888: xor r10, rdi
    r10 = t106;

    // 0x1809e188b: imul r10, rsi
    r10 = t107;

    // 0x1809e188f: mov r9d, r10d
    r9 = t108;

    // 0x1809e1892: xor r9d, eax
    r9 = t109;

    // 0x1809e1895: xor r10, rax
    r10 = t110;

    // 0x1809e18a2: xor rcx, r10
    rcx = t111;

    // 0x1809e18af: add rdx, rcx
    rdx = t112;

    // 0x1809e18b7: and eax, edx
    rax = t113;

    // 0x1809e18bf: and r14d, edx
    r14 = t114;

    // 0x1809e18c2: mov ecx, r14d
    rcx = t114;

    // 0x1809e18d6: mov ebx, r14d
    rbx = t114;

    // 0x1809e18d9: mov r15d, r14d
    r15 = t114;

    // 0x1809e18e5: shr eax, 0xd
    rax = t115;

    // 0x1809e18e8: mov esi, eax
    rsi = t115;

    // 0x1809e18ea: mov ecx, eax
    rcx = t115;

    // 0x1809e1900: mov rax, r12
    rax = v4752;

    // 0x1809e1903: imul rax, r11
    rax = t116;

    // 0x1809e190e: mov rdi, r12
    rdi = v5037;

    // 0x1809e191b: sub rdi, rax
    rdi = t117;

    // 0x1809e191e: add rax, r13
    rax = t118;

    // 0x1809e1928: imul rdi, qword ptr [rbp - 0x38]
    rdi = v5060;

    // 0x1809e1931: xor r9d, 0x5ccac98f
    r9 = t119;

    // 0x1809e193c: lea eax, [r9 + r8]
    rax = t119;

    // 0x1809e1940: add eax, 0x4a950753
    rax = t120;

    // 0x1809e194b: lea r11d, [rax + r10]
    r11 = t121;

    // 0x1809e194f: and eax, r10d
    rax = t122;

    // 0x1809e1952: add eax, eax
    rax = t123;

    // 0x1809e1954: mov r13d, r11d
    r13 = t121;

    // 0x1809e1957: sub r11d, eax
    r11 = t124;

    // 0x1809e1966: shr rdx, 0x1a
    rdx = t125;

    // 0x1809e1988: lea eax, [r9 + 0x4a950753]
    rax = t126;

    // 0x1809e19a1: mov edi, dword ptr [rbp - 0x88]
    rdi = t120;

    // 0x1809e19a7: and edi, ecx
    rdi = t127;

    // 0x1809e19a9: and r13d, ecx
    r13 = t128;

    // 0x1809e19b7: shr eax, 0x12
    rax = t129;

    // 0x1809e19e4: mov ecx, edi
    rcx = t127;

    // 0x1809e19e6: shr ecx, 0x11
    rcx = t130;

    // 0x1809e19ec: adc ax, 0
    rax = t131;

    // 0x1809e19f0: lea edx, [rax + rsi]
    rdx = t132;

    // 0x1809e19f3: lea ecx, [rcx + rdx*2]
    rcx = t133;

    // 0x1809e19fe: and r11d, edx
    r11 = t134;

    // 0x1809e1a01: mov edx, dword ptr [rbp - 8]
    rdx = t128;

    // 0x1809e1a07: adc cx, 0
    rcx = t135;

    // 0x1809e1a0e: adc ax, r14w
    rax = t136;

    // 0x1809e1a12: add eax, esi
    rax = t137;

    // 0x1809e1a14: sub eax, ecx
    rax = t138;

    // 0x1809e1a16: shl eax, 0x12
    rax = t139;

    // 0x1809e1a19: or eax, r11d
    rax = t140;

    // 0x1809e1a1c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5087;

    // 0x1809e1a20: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5068;

    // 0x1809e1a34: mov r13, qword ptr [rbp - 0x10]
    r13 = v2820;

    // 0x1809e1a3b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4631;

    // 0x1809e1a5c: mov r9, qword ptr [rbp - 0x18]
    r9 = v4779;

    // 0x1809e1a60: imul rax, r9
    rax = t141;

    // 0x1809e1a64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5041;

    // 0x1809e1a6b: sub rcx, rax
    rcx = t142;

    // 0x1809e1a6e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5566;

    // 0x1809e1a73: add rax, rbx
    rax = t143;

    // 0x1809e1a76: mov r8, qword ptr [rcx + rax]
    r8 = t144;

    // 0x1809e1abd: mov r15, qword ptr [rbp - 0x78]
    r15 = v3746;

    // 0x1809e1ad4: mov rdx, r11
    rdx = v5625;

    // 0x1809e1adb: mov rax, rbx
    rax = v5530;

    // 0x1809e1ae1: sub rax, rdx
    rax = v5690;

    // 0x1809e1ae7: imul rsi, r9
    rsi = t145;

    // 0x1809e1aeb: add rax, rsi
    rax = t146;

    // 0x1809e1aee: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2923;

    // 0x1809e1af6: sub r12, rdx
    r12 = v5674;

    // 0x1809e1af9: sub r12, rax
    r12 = v5732;

    // 0x1809e1b01: add rdx, rcx
    rdx = v5656;

    // 0x1809e1b04: add rdx, rax
    rdx = v5752;

    // 0x1809e1b07: add rdx, r12
    rdx = v5760;

    // 0x1809e1b0a: mov rcx, r8
    rcx = v5586;

    // 0x1809e1b0d: mov rax, qword ptr [rbp - 0xa8]
    rax = v4670;

    // 0x1809e1b14: sub rcx, rax
    rcx = t147;

    // 0x1809e1b1b: add rcx, rax
    rcx = v5778;

    // 0x1809e1b36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2893;

    // 0x1809e1b3d: mov rsi, r9
    rsi = v5815;

    // 0x1809e1b40: xor rsi, rdx
    rsi = v5813;

    // 0x1809e1b47: mov rcx, rsi
    rcx = v5826;

    // 0x1809e1b4e: mov rdi, rsi
    rdi = v5826;

    // 0x1809e1b5b: mov rax, rdi
    rax = v5855;

    // 0x1809e1b68: mov r8, r9
    r8 = v5815;

    // 0x1809e1b6b: xor r8, rdi
    r8 = v5864;

    // 0x1809e1b72: mov rcx, r8
    rcx = v5875;

    // 0x1809e1b79: mov rsi, r8
    rsi = v5875;

    // 0x1809e1b98: mov rdi, r9
    rdi = v5815;

    // 0x1809e1b9b: mov r10, r9
    r10 = v5815;

    // 0x1809e1b9e: xor rdi, rdx
    rdi = v5919;

    // 0x1809e1ba5: mov rcx, rdi
    rcx = v5932;

    // 0x1809e1bac: mov r9, rdi
    r9 = v5932;

    // 0x1809e1bd7: mov rdi, r10
    rdi = v5923;

    // 0x1809e1bda: xor rdi, rdx
    rdi = v5988;

    // 0x1809e1be1: mov rcx, rdi
    rcx = v5999;

    // 0x1809e1be8: mov r9, rdi
    r9 = v5999;

    // 0x1809e1c30: mov r9, r10
    r9 = v5923;

    // 0x1809e1c33: mov rax, r10
    rax = v5923;

    // 0x1809e1c36: xor r9, r8
    r9 = v6099;

    // 0x1809e1c3d: mov rcx, r9
    rcx = v6112;

    // 0x1809e1c44: mov r10, r9
    r10 = v6112;

    // 0x1809e1c6f: mov r14, rcx
    r14 = v6173;

    // 0x1809e1c80: mov r8, rax
    r8 = v6103;

    // 0x1809e1c83: xor r8, rdi
    r8 = v6193;

    // 0x1809e1c8a: mov rcx, r8
    rcx = v6204;

    // 0x1809e1c91: mov rsi, r8
    rsi = v6204;

    // 0x1809e1ca8: mov r10, rax
    r10 = v6103;

    // 0x1809e1cab: xor r10, r9
    r10 = v6240;

    // 0x1809e1cb2: mov rcx, r10
    rcx = v6251;

    // 0x1809e1cb9: mov r8, r10
    r8 = v6251;

    // 0x1809e1cdb: mov r9, rax
    r9 = v6103;

    // 0x1809e1cde: xor r9, rdi
    r9 = v6302;

    // 0x1809e1ce5: mov rcx, r9
    rcx = v6313;

    // 0x1809e1cec: mov r10, r9
    r10 = v6313;

    // 0x1809e1d2e: sub rdi, rdx
    rdi = v6391;

    // 0x1809e1d4d: mov r9, rax
    r9 = v6103;

    // 0x1809e1d50: mov r14, rax
    r14 = v6103;

    // 0x1809e1d53: xor r9, r8
    r9 = v6427;

    // 0x1809e1d5a: mov rcx, r9
    rcx = v6440;

    // 0x1809e1d61: mov r10, r9
    r10 = v6440;

    // 0x1809e1d68: shr r10, cl
    r10 = v6455;

    // 0x1809e1d96: mov r8, r14
    r8 = v6431;

    // 0x1809e1d99: xor r8, rax
    r8 = v6513;

    // 0x1809e1da0: mov rcx, r8
    rcx = v6524;

    // 0x1809e1da7: mov r14, r8
    r14 = v6524;

    // 0x1809e1dc1: add rdi, rdx
    rdi = v6378;

    // 0x1809e1dc4: mov rax, r14
    rax = v6573;

    // 0x1809e1dc7: sub rax, rdi
    rax = v6588;

    // 0x1809e1ddb: add rdx, rdi
    rdx = v6580;

    // 0x1809e1de8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2839;

    // 0x1809e1dec: xor rsi, rax
    rsi = t148;

    // 0x1809e1def: imul rsi, rax
    rsi = t149;

    // 0x1809e1df3: mov rcx, rsi
    rcx = v6631;

    // 0x1809e1df6: shr rcx, 0x3c
    rcx = t150;

    // 0x1809e1dfa: mov r8, rsi
    r8 = v6631;

    // 0x1809e1dfd: shr r8, 0x20
    r8 = t151;

    // 0x1809e1e01: shr r8, cl
    r8 = t152;

    // 0x1809e1e04: xor r8, rsi
    r8 = t153;

    // 0x1809e1e07: imul r8, rax
    r8 = t154;

    // 0x1809e1e0b: xor r8, qword ptr [rbp - 0xc0]
    r8 = t155;

    // 0x1809e1e12: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2923;

    // 0x1809e1e25: sub rdi, rdx
    rdi = v6689;

    // 0x1809e1e30: sub r8, rdx
    r8 = v6671;

    // 0x1809e1e33: sub r8, rdi
    r8 = v6705;

    // 0x1809e1e40: add rsi, r8
    rsi = t156;

    // 0x1809e1e43: mov rax, qword ptr [rbp - 0x18]
    rax = v4779;

    // 0x1809e1e51: mov rax, qword ptr [rbp - 0x68]
    rax = v4091;

    // 0x1809e1e61: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3887;

    // 0x1809e1e83: mov rcx, r15
    rcx = v6804;

    // 0x1809e1e8a: mov rax, r15
    rax = v6804;

    // 0x1809e1eac: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4605;

    // 0x1809e1ebd: sub rax, rdx
    rax = v6844;

    // 0x1809e1ec0: sub rax, rdi
    rax = v6882;

    // 0x1809e1ec3: sub rax, rsi
    rax = v6890;

    // 0x1809e1ed0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4109;

    // 0x1809e1ed7: xor r11, r8
    r11 = t157;

    // 0x1809e1eda: imul r11, r8
    r11 = t158;

    // 0x1809e1ede: mov rcx, r11
    rcx = v6917;

    // 0x1809e1ee1: shr rcx, 0x3c
    rcx = t159;

    // 0x1809e1ee5: mov r9, r11
    r9 = v6917;

    // 0x1809e1ee8: shr r9, 0x20
    r9 = t160;

    // 0x1809e1eec: shr r9, cl
    r9 = t161;

    // 0x1809e1efc: xor r9, r11
    r9 = t162;

    // 0x1809e1eff: imul r9, r8
    r9 = t163;

    // 0x1809e1f03: xor r9, qword ptr [rbp - 0xc8]
    r9 = t164;

    // 0x1809e1f0e: add r8, rdx
    r8 = v6612;

    // 0x1809e1f11: sub r9, rdx
    r9 = v6967;

    // 0x1809e1f14: sub r9, rdi
    r9 = v6984;

    // 0x1809e1f17: sub r9, rsi
    r9 = v6992;

    // 0x1809e1f1e: add r8, rcx
    r8 = v7008;

    // 0x1809e1f21: sub r9, rcx
    r9 = v7000;

    // 0x1809e1f2e: sub rax, r8
    rax = v7028;

    // 0x1809e1f31: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4437;

    // 0x1809e1f3c: sub r9, rax
    r9 = v7020;

    // 0x1809e1f49: add rcx, r9
    rcx = t165;

    // 0x1809e1f4c: mov rsi, rbx
    rsi = v6853;

    // 0x1809e1f4f: add r8, rbx
    r8 = v6853;

    // 0x1809e1f52: add r8, rax
    r8 = v7064;

    // 0x1809e1f6a: add r8, rcx
    r8 = v7086;

    // 0x1809e1f7b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2820;

    // 0x1809e1f89: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2805;

    // 0x1809e1f90: sub rdx, rcx
    rdx = t166;

    // 0x1809e1f93: mov r8, r12
    r8 = v6555;

    // 0x1809e1f96: mov rax, r12
    rax = v6555;

    // 0x1809e1f99: mov r11, qword ptr [rbp - 0x20]
    r11 = v6401;

    // 0x1809e1f9d: or rax, r11
    rax = v7149;

    // 0x1809e1faa: add rcx, rdx
    rcx = t167;

    // 0x1809e1fd4: mov r10, qword ptr [rbp - 8]
    r10 = v6055;

    // 0x1809e1fe3: add r10, rcx
    r10 = v7191;

    // 0x1809e1ff6: sub rdx, rax
    rdx = v7137;

    // 0x1809e200a: add rax, rdx
    rax = t168;

    // 0x1809e2015: mov rcx, rdi
    rcx = v7038;

    // 0x1809e2018: or rcx, r11
    rcx = v7149;

    // 0x1809e201b: mov rdx, r11
    rdx = v7149;

    // 0x1809e201e: or rcx, r13
    rcx = v6699;

    // 0x1809e2028: sub r12, qword ptr [rbp - 0xe0]
    r12 = v7185;

    // 0x1809e2048: add r10, rbx
    r10 = v7353;

    // 0x1809e205c: mov rdi, rcx
    rdi = v7379;

    // 0x1809e207c: add rcx, r14
    rcx = v7402;

    // 0x1809e208a: sub r14, rcx
    r14 = v7398;

    // 0x1809e2097: add rcx, r14
    rcx = v7435;

    // 0x1809e209e: mov r12, r8
    r12 = v7145;

    // 0x1809e20af: sub r14, rcx
    r14 = v7427;

    // 0x1809e20b2: lea rax, [r14 + r15]
    rax = v7084;

    // 0x1809e20c4: mov r11, r13
    r11 = v6699;

    // 0x1809e20c7: or r11, rdx
    r11 = v7295;

    // 0x1809e20d4: mov rdx, r9
    rdx = v7115;

    // 0x1809e2100: mov rcx, rdx
    rcx = v7517;

    // 0x1809e211b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3746;

    // 0x1809e2129: mov rdx, r12
    rdx = v7449;

    // 0x1809e212c: or rdx, r11
    rdx = v7508;

    // 0x1809e212f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4657;

    // 0x1809e2136: sub rcx, r8
    rcx = t169;

    // 0x1809e2140: mov r12, rdx
    r12 = v7601;

    // 0x1809e2143: mov r13, rdx
    r13 = v7601;

    // 0x1809e2151: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2998;

    // 0x1809e2158: sub rcx, rdx
    rcx = v7650;

    // 0x1809e2164: add rdx, r8
    rdx = v7581;

    // 0x1809e2171: sub r9, rcx
    r9 = v7700;

    // 0x1809e2185: add r10, rdi
    r10 = v7361;

    // 0x1809e2195: mov r9, qword ptr [rbp - 0x110]
    r9 = v4483;

    // 0x1809e219c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4644;

    // 0x1809e21a0: sub rcx, r9
    rcx = t170;

    // 0x1809e21ab: xor rax, qword ptr [rbp - 0x118]
    rax = t171;

    // 0x1809e21bc: imul rdi, rax
    rdi = t172;

    // 0x1809e21c0: mov rdx, rax
    rdx = v7782;

    // 0x1809e21c3: lea r10, [r9 + r13]
    r10 = v7755;

    // 0x1809e21c7: sub rdx, r10
    rdx = t173;

    // 0x1809e21ca: mov rax, qword ptr [rbp - 0x18]
    rax = v6733;

    // 0x1809e21d2: sub rdi, r10
    rdi = t174;

    // 0x1809e21d5: sub rdi, rdx
    rdi = v7813;

    // 0x1809e21d8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6777;

    // 0x1809e21e3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7718;

    // 0x1809e2213: sub r14, qword ptr [rbp - 0x48]
    r14 = v7473;

    // 0x1809e2221: add rcx, r14
    rcx = v7900;

    // 0x1809e222c: sub r14, rcx
    r14 = v7892;

    // 0x1809e2239: add rcx, r14
    rcx = v7933;

    // 0x1809e2247: or r9, rax
    r9 = v7807;

    // 0x1809e2259: mov rax, qword ptr [rbp - 0x138]
    rax = v4618;

    // 0x1809e2260: sub rax, rsi
    rax = v7987;

    // 0x1809e2267: sub r15, rsi
    r15 = v7546;

    // 0x1809e226a: sub r15, r12
    r15 = v8001;

    // 0x1809e227a: add rsi, r12
    rsi = v7997;

    // 0x1809e227d: sub rax, r12
    rax = v7989;

    // 0x1809e2284: add rsi, rcx
    rsi = v8043;

    // 0x1809e2287: sub rax, rcx
    rax = v8035;

    // 0x1809e228a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4450;

    // 0x1809e2295: add rax, rsi
    rax = v8047;

    // 0x1809e2298: mov r12, qword ptr [rbp - 0x140]
    r12 = v3900;

    // 0x1809e229f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7094;

    // 0x1809e22ac: add r13, rdx
    r13 = v7809;

    // 0x1809e22af: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7759;

    // 0x1809e22b3: sub rsi, r13
    rsi = v8111;

    // 0x1809e22b6: add rdx, r10
    rdx = v7797;

    // 0x1809e22b9: sub rsi, rdi
    rsi = v8113;

    // 0x1809e22bc: add rdx, rdi
    rdx = v8121;

    // 0x1809e22c3: mov r10, rcx
    r10 = v8063;

    // 0x1809e22c6: add rdx, rsi
    rdx = v8137;

    // 0x1809e22ce: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7117;

    // 0x1809e22d8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7168;

    // 0x1809e22df: sub rbx, rdx
    rbx = v8172;

    // 0x1809e22e2: mov r8, qword ptr [rbp - 0x30]
    r8 = v7271;

    // 0x1809e22e6: sub rbx, r8
    rbx = v8182;

    // 0x1809e22fa: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7242;

    // 0x1809e2301: sub rcx, r8
    rcx = v8214;

    // 0x1809e2304: sub rcx, rax
    rcx = v8216;

    // 0x1809e2311: add rcx, rdi
    rcx = t175;

    // 0x1809e2314: add rdx, rsi
    rdx = v8170;

    // 0x1809e2317: add rdx, r8
    rdx = v8242;

    // 0x1809e231a: add rdx, rax
    rdx = v8250;

    // 0x1809e232e: add rax, rcx
    rax = v8268;

    // 0x1809e2339: mov rax, qword ptr [rbp - 0x110]
    rax = v4483;

    // 0x1809e2340: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4468;

    // 0x1809e2347: sub rcx, rax
    rcx = t176;

    // 0x1809e234a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6173;

    // 0x1809e234e: or r11, rdi
    r11 = v8311;

    // 0x1809e2351: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7145;

    // 0x1809e2358: or r11, rsi
    r11 = v8320;

    // 0x1809e235b: or r11, r9
    r11 = v7958;

    // 0x1809e2362: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4683;

    // 0x1809e2369: sub rcx, rax
    rcx = t177;

    // 0x1809e236c: add rax, r11
    rax = v8299;

    // 0x1809e236f: sub rcx, r11
    rcx = v8342;

    // 0x1809e2376: add rcx, rax
    rcx = v8350;

    // 0x1809e2381: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7681;

    // 0x1809e2388: mov r8, qword ptr [rbp - 0x80]
    r8 = v7666;

    // 0x1809e238c: add rcx, r8
    rcx = v8389;

    // 0x1809e238f: add r8, qword ptr [rbp - 0x90]
    r8 = v7633;

    // 0x1809e2396: mov rax, qword ptr [rbp - 0x100]
    rax = v7610;

    // 0x1809e239d: sub rax, r8
    rax = v8409;

    // 0x1809e23a0: mov r8, qword ptr [rbp - 0x10]
    r8 = v7837;

    // 0x1809e23a4: add rcx, r8
    rcx = v8393;

    // 0x1809e23a7: sub rax, r8
    rax = v8411;

    // 0x1809e23ae: add rax, rcx
    rax = v8421;

    // 0x1809e23b9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7297;

    // 0x1809e23c0: or rcx, qword ptr [rbp - 0x120]
    rcx = v4419;

    // 0x1809e23c7: or rcx, rdi
    rcx = v8311;

    // 0x1809e23ca: or rcx, rsi
    rcx = v8320;

    // 0x1809e23cd: mov rax, qword ptr [rbp - 0x78]
    rax = v3746;

    // 0x1809e23d1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7581;

    // 0x1809e23db: or rcx, r9
    rcx = v7958;

    // 0x1809e23e2: add rcx, rsi
    rcx = v8485;

    // 0x1809e23ed: mov rax, qword ptr [rbp - 0xe0]
    rax = v2893;

    // 0x1809e23f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5586;

    // 0x1809e23f8: sub rcx, rax
    rcx = v8527;

    // 0x1809e23fb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7323;

    // 0x1809e2402: sub rcx, rsi
    rcx = v8529;

    // 0x1809e2409: add rcx, rsi
    rcx = v8537;

    // 0x1809e240c: add rax, rcx
    rax = v8551;

    // 0x1809e2416: add rcx, rax
    rcx = v8559;

    // 0x1809e2421: mov rax, qword ptr [rbp - 0x158]
    rax = v4590;

    // 0x1809e2430: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4605;

    // 0x1809e2437: mov rax, qword ptr [rbp - 8]
    rax = v6055;

    // 0x1809e243e: add rax, qword ptr [rbp - 0x60]
    rax = v8615;

    // 0x1809e2442: add rax, qword ptr [rbp - 0xc8]
    rax = v8623;

    // 0x1809e2449: add rax, qword ptr [rbp - 0x28]
    rax = v8631;

    // 0x1809e244d: mov rsi, rax
    rsi = v8639;

    // 0x1809e245d: add rax, qword ptr [rbp - 0xa8]
    rax = v8651;

    // 0x1809e2479: add rax, qword ptr [rbp - 0x20]
    rax = v8680;

    // 0x1809e2497: mov rax, qword ptr [rbp - 0x68]
    rax = v6863;

    // 0x1809e24b1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7943;

    // 0x1809e24b8: sub r14, rsi
    r14 = v7925;

    // 0x1809e24c5: add rcx, r14
    rcx = v8749;

    // 0x1809e24cc: add rax, qword ptr [rbp - 0x128]
    rax = v4631;

    // 0x1809e24d3: add rax, qword ptr [rbp - 0xd8]
    rax = v8763;

    // 0x1809e24da: add rax, qword ptr [rbp - 0xd0]
    rax = v8771;

    // 0x1809e24e1: add rax, qword ptr [rbp - 0x48]
    rax = v8779;

    // 0x1809e24e5: add rax, qword ptr [rbp - 0x70]
    rax = v8787;

    // 0x1809e24e9: add rax, rsi
    rax = v8795;

    // 0x1809e24ec: add rax, rcx
    rax = v8803;

    // 0x1809e2507: pop rbp
    rbp = v2057;

    // 0x1803ada22: mov rsp, r12
    rsp = v8077;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8069;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8151;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8280;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8370;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8441;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8506;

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
    rax = v8579;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8598;

    // 0x180185f47: mov rsi, r9
    rsi = v8891;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8877;

    // 0x180185f57: mov r15, rcx
    r15 = v8877;

    // 0x180185f5a: imul r15, r14
    r15 = t178;

    // 0x180185f5e: mov r13, r15
    r13 = v9041;

    // 0x180185f61: shr r13, 0x20
    r13 = t179;

    // 0x180185f65: mov rbx, r15
    rbx = v9041;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t180;

    // 0x180185f6c: mov r12, r13
    r12 = v9047;

    // 0x180185f6f: mov ecx, ebx
    rcx = t181;

    // 0x180185f71: shr r12, cl
    r12 = t182;

    // 0x180185f74: xor r12, r15
    r12 = t183;

    // 0x180185f77: imul r12, r14
    r12 = t184;

    // 0x180185f7b: xor r12, rdi
    r12 = t185;

    // 0x180185f82: or rsi, r8
    rsi = v9093;

    // 0x180185f87: mov rax, rdx
    rax = v8879;

    // 0x180185f8a: mov rcx, rsi
    rcx = v9100;

    // 0x180185f8f: mov r8, rax
    r8 = v9108;

    // 0x1802925d0: mov rax, rcx
    rax = v9110;

    // 0x1802925d3: mov r9, rcx
    r9 = v9110;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180292896: mov r9, rcx
    r9 = v9110;

    // 0x180292906: mov r11, r9
    r11 = v9239;

    // 0x180292915: add r11, r10
    r11 = 0x180292937;

    // 0x180185f97: mov ecx, ebx
    rcx = t186;

    // 0x180185f99: shr r13, cl
    r13 = t187;

    // 0x180185f9c: xor r15, r13
    r15 = t188;

    // 0x180185f9f: imul r15, r14
    r15 = t189;

    // 0x180185fa3: xor r15, rdi
    r15 = t190;

    // 0x180185fb0: imul rax, r12
    rax = t191;

    // 0x180185fbb: neg rax
    rax = t192;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t193;

    // 0x180185fd7: neg rax
    rax = t194;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t195;

    // 0x180185ff3: neg rax
    rax = t196;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t197;

    // 0x18018600f: neg rax
    rax = t198;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t199;

    // 0x18018602e: xor r8, rdi
    r8 = t200;

    // 0x180186031: xor r8, rax
    r8 = t201;

    // 0x18018603e: imul rax, r12
    rax = t202;

    // 0x180186049: sub r9, rax
    r9 = t203;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee7f = t211;
    *(uint8_t*)0x7fff001fee7e = t212;
    *(uint8_t*)0x7fff001fee7d = t213;
    *(uint8_t*)0x7fff001fee7c = t214;
    *(uint8_t*)0x7fff001fee7b = t215;
    *(uint8_t*)0x7fff001fee7a = t216;
    *(uint8_t*)0x7fff001fee79 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001feebf = t225;
    *(uint8_t*)0x7fff001feebe = t226;
    *(uint8_t*)0x7fff001feebd = t227;
    *(uint8_t*)0x7fff001feebc = t228;
    *(uint8_t*)0x7fff001feebb = t229;
    *(uint8_t*)0x7fff001feeba = t230;
    *(uint8_t*)0x7fff001feeb9 = t231;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t232;
    *(uint8_t*)0x7fff001feec6 = t233;
    *(uint8_t*)0x7fff001feec5 = t234;
    *(uint8_t*)0x7fff001feec4 = t235;
    *(uint8_t*)0x7fff001feec3 = t236;
    *(uint8_t*)0x7fff001feec2 = t237;
    *(uint8_t*)0x7fff001feec1 = t238;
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
    *(uint8_t*)0x7fff001feee7 = t239;
    *(uint8_t*)0x7fff001feee6 = t240;
    *(uint8_t*)0x7fff001feee5 = t241;
    *(uint8_t*)0x7fff001feee4 = t242;
    *(uint8_t*)0x7fff001feee3 = t243;
    *(uint8_t*)0x7fff001feee2 = t244;
    *(uint8_t*)0x7fff001feee1 = t245;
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
    *(uint8_t*)0x7fff001feeff = t246;
    *(uint8_t*)0x7fff001feefe = t247;
    *(uint8_t*)0x7fff001feefd = t248;
    *(uint8_t*)0x7fff001feefc = t249;
    *(uint8_t*)0x7fff001feefb = t250;
    *(uint8_t*)0x7fff001feefa = t251;
    *(uint8_t*)0x7fff001feef9 = t252;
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
    *(uint8_t*)0x7fff001fef0f = t253;
    *(uint8_t*)0x7fff001fef0e = t254;
    *(uint8_t*)0x7fff001fef0d = t255;
    *(uint8_t*)0x7fff001fef0c = t256;
    *(uint8_t*)0x7fff001fef0b = t257;
    *(uint8_t*)0x7fff001fef0a = t258;
    *(uint8_t*)0x7fff001fef09 = t259;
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
    *(uint8_t*)0x7fff001fef37 = t260;
    *(uint8_t*)0x7fff001fef36 = t261;
    *(uint8_t*)0x7fff001fef35 = t262;
    *(uint8_t*)0x7fff001fef34 = t263;
    *(uint8_t*)0x7fff001fef33 = t264;
    *(uint8_t*)0x7fff001fef32 = t265;
    *(uint8_t*)0x7fff001fef31 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef7f = t274;
    *(uint8_t*)0x7fff001fef7e = t275;
    *(uint8_t*)0x7fff001fef7d = t276;
    *(uint8_t*)0x7fff001fef7c = t277;
    *(uint8_t*)0x7fff001fef7b = t278;
    *(uint8_t*)0x7fff001fef7a = t279;
    *(uint8_t*)0x7fff001fef79 = t280;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t281;
    *(uint8_t*)0x7fff001fefbe = t282;
    *(uint8_t*)0x7fff001fefbd = t283;
    *(uint8_t*)0x7fff001fefbc = t284;
    *(uint8_t*)0x7fff001fefbb = t285;
    *(uint8_t*)0x7fff001fefba = t286;
    *(uint8_t*)0x7fff001fefb9 = t287;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180408761: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815a7f23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815a7f31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815a7f46: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1809e11db: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809e11f6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1809e1202: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x1809e1217: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t288;
    *(uint8_t*)0x7fff001fed2e = t289;
    *(uint8_t*)0x7fff001fed2d = t290;
    *(uint8_t*)0x7fff001fed2c = t291;
    *(uint8_t*)0x7fff001fed2b = t292;
    *(uint8_t*)0x7fff001fed2a = t293;
    *(uint8_t*)0x7fff001fed29 = t294;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1809e1238: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcf8e64aabec912dc;

    // 0x1809e1242: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1809e124e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2893;

    // 0x1809e1262: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xee3dae67b9bfee76;

    // 0x1809e1269: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2923;

    // 0x1809e1277: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xee3dae67b9bfee75;

    // 0x1809e12be: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2998;

    // 0x1809e130e: mov dword ptr [rbp - 0x58], r8d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1809e131b: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1809e132b: mov edx, r14d
    *(bytes<0>*)<sym> = t295;

    // 0x1809e1334: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3179;

    // 0x1809e133c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t296;
    *(uint8_t*)0x7fff001fee06 = t297;
    *(uint8_t*)0x7fff001fee05 = t298;
    *(uint8_t*)0x7fff001fee04 = t299;
    *(uint8_t*)0x7fff001fee03 = t300;
    *(uint8_t*)0x7fff001fee02 = t301;
    *(uint8_t*)0x7fff001fee01 = t302;
    *(uint64_t*)0x7fff001fee00 = v3192;

    // 0x1809e1382: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e138d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e1399: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xaa33;

    // 0x1809e13c0: cmp sil, 5
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809e13d2: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3450;

    // 0x1809e13dd: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x27a92;

    // 0x1809e1445: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t303;
    *(uint8_t*)0x7fff001fedd6 = t304;
    *(uint8_t*)0x7fff001fedd5 = t305;
    *(uint8_t*)0x7fff001fedd4 = t306;
    *(uint8_t*)0x7fff001fedd3 = t307;
    *(uint8_t*)0x7fff001fedd2 = t308;
    *(uint8_t*)0x7fff001fedd1 = t309;
    *(uint64_t*)0x7fff001fedd0 = v2839;

    // 0x1809e147e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v3582;

    // 0x1809e153c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3887;

    // 0x1809e1558: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3918;

    // 0x1809e1569: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3746;

    // 0x1809e158f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3802;

    // 0x1809e15c8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x1809e15e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4091;

    // 0x1809e1660: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t317;
    *(uint8_t*)0x7fff001fed66 = t318;
    *(uint8_t*)0x7fff001fed65 = t319;
    *(uint8_t*)0x7fff001fed64 = t320;
    *(uint8_t*)0x7fff001fed63 = t321;
    *(uint8_t*)0x7fff001fed62 = t322;
    *(uint8_t*)0x7fff001fed61 = t323;
    *(uint64_t*)0x7fff001fed60 = v4109;

    // 0x1809e168c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v4209;

    // 0x1809e16ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1809e1701: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4419;

    // 0x1809e170b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4437;

    // 0x1809e1715: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4450;

    // 0x1809e1723: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t332;
    *(uint8_t*)0x7fff001fed1e = t333;
    *(uint8_t*)0x7fff001fed1d = t334;
    *(uint8_t*)0x7fff001fed1c = t335;
    *(uint8_t*)0x7fff001fed1b = t336;
    *(uint8_t*)0x7fff001fed1a = t337;
    *(uint8_t*)0x7fff001fed19 = t338;
    *(uint64_t*)0x7fff001fed18 = v4468;

    // 0x1809e1734: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t339;
    *(uint8_t*)0x7fff001fed26 = t340;
    *(uint8_t*)0x7fff001fed25 = t341;
    *(uint8_t*)0x7fff001fed24 = t342;
    *(uint8_t*)0x7fff001fed23 = t343;
    *(uint8_t*)0x7fff001fed22 = t344;
    *(uint8_t*)0x7fff001fed21 = t345;
    *(uint64_t*)0x7fff001fed20 = v4483;

    // 0x1809e1756: movzx esi, bl
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x1809e1759: and esi, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1809e1779: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v3900;

    // 0x1809e1788: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4590;

    // 0x1809e1793: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0x70;
    *(uint8_t*)0x7fff001fed45 = 0x4c;
    *(uint8_t*)0x7fff001fed44 = 0x22;
    *(uint8_t*)0x7fff001fed43 = 0xc3;
    *(uint8_t*)0x7fff001fed42 = 0x30;
    *(uint8_t*)0x7fff001fed41 = 0x5;
    *(uint64_t*)0x7fff001fed40 = v4605;

    // 0x1809e179e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t349;
    *(uint8_t*)0x7fff001fecfe = t350;
    *(uint8_t*)0x7fff001fecfd = t351;
    *(uint8_t*)0x7fff001fecfc = t352;
    *(uint8_t*)0x7fff001fecfb = t353;
    *(uint8_t*)0x7fff001fecfa = t354;
    *(uint8_t*)0x7fff001fecf9 = t355;
    *(uint64_t*)0x7fff001fecf8 = v4618;

    // 0x1809e17a9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v4631;

    // 0x1809e17b4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t356;
    *(uint8_t*)0x7fff001fede6 = t357;
    *(uint8_t*)0x7fff001fede5 = t358;
    *(uint8_t*)0x7fff001fede4 = t359;
    *(uint8_t*)0x7fff001fede3 = t360;
    *(uint8_t*)0x7fff001fede2 = t361;
    *(uint8_t*)0x7fff001fede1 = t362;
    *(uint64_t*)0x7fff001fede0 = v4644;

    // 0x1809e17bf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v4657;

    // 0x1809e17cd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v4670;

    // 0x1809e17db: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xa3;
    *(uint8_t*)0x7fff001fece6 = 0x67;
    *(uint8_t*)0x7fff001fece5 = 0x54;
    *(uint8_t*)0x7fff001fece4 = 0xc9;
    *(uint8_t*)0x7fff001fece3 = 0x35;
    *(uint8_t*)0x7fff001fece2 = 0x9a;
    *(uint8_t*)0x7fff001fece1 = 0x6e;
    *(uint64_t*)0x7fff001fece0 = v4683;

    // 0x1809e1813: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4723;

    // 0x1809e1829: test r15, r15
    *(bytes<0>*)<sym> = v3693;

    // 0x1809e1833: and r11d, eax
    *(bytes<0>*)<sym> = t377;

    // 0x1809e1836: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t378;
    *(uint8_t*)0x7fff001fee1e = t379;
    *(uint8_t*)0x7fff001fee1d = t380;
    *(uint8_t*)0x7fff001fee1c = t381;
    *(uint8_t*)0x7fff001fee1b = t382;
    *(uint8_t*)0x7fff001fee1a = t383;
    *(uint8_t*)0x7fff001fee19 = t384;
    *(uint64_t*)0x7fff001fee18 = v4779;

    // 0x1809e188f: mov r9d, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x1809e1892: xor r9d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1809e18b7: and eax, edx
    *(bytes<0>*)<sym> = t387;

    // 0x1809e18bf: and r14d, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1809e18d0: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1809e18e5: shr eax, 0xd
    *(bytes<0>*)<sym> = t389;

    // 0x1809e1914: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5041;

    // 0x1809e1921: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t390;
    *(uint8_t*)0x7fff001fed96 = t391;
    *(uint8_t*)0x7fff001fed95 = t392;
    *(uint8_t*)0x7fff001fed94 = t393;
    *(uint8_t*)0x7fff001fed93 = t394;
    *(uint8_t*)0x7fff001fed92 = t395;
    *(uint8_t*)0x7fff001fed91 = t396;
    *(uint64_t*)0x7fff001fed90 = v5068;

    // 0x1809e192d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v5087;

    // 0x1809e1931: xor r9d, 0x5ccac98f
    *(bytes<0>*)<sym> = t404;

    // 0x1809e1940: add eax, 0x4a950753
    *(bytes<0>*)<sym> = t405;

    // 0x1809e1945: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint32_t*)0x7fff001feda8 = v5114;

    // 0x1809e194b: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t409;

    // 0x1809e194f: and eax, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x1809e1952: add eax, eax
    *(bytes<0>*)<sym> = t411;

    // 0x1809e1957: sub r11d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1809e1988: lea eax, [r9 + 0x4a950753]
    *(bytes<0>*)<sym> = t413;

    // 0x1809e19a7: and edi, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x1809e19a9: and r13d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1809e19ac: mov dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2a = t417;
    *(uint8_t*)0x7fff001fee29 = t418;
    *(uint32_t*)0x7fff001fee28 = v5275;

    // 0x1809e19b7: shr eax, 0x12
    *(bytes<0>*)<sym> = t419;

    // 0x1809e19c2: cmp dword ptr [rbp - 0x98], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e19d2: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e19e6: shr ecx, 0x11
    *(bytes<0>*)<sym> = t420;

    // 0x1809e19e9: cmp edi, r8d
    *(bytes<0>*)<sym> = v5267;

    // 0x1809e19f0: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t421;

    // 0x1809e19f3: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t422;

    // 0x1809e19fe: and r11d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1809e1a04: cmp edx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x1809e1a0b: cmp edx, r15d
    *(bytes<0>*)<sym> = t425;

    // 0x1809e1a12: add eax, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1809e1a14: sub eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1809e1a16: shl eax, 0x12
    *(bytes<0>*)<sym> = t428;

    // 0x1809e1a19: or eax, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x1809e1a27: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001feccb = t430;
    *(uint8_t*)0x7fff001fecca = t431;
    *(uint8_t*)0x7fff001fecc9 = t432;
    *(uint8_t*)0x7fff001fecc8 = t433;
    *(uint32_t*)0x7fff001fecc8 = v5498;

    // 0x1809e1a7a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = v5511;
    *(uint8_t*)0x7fff001fedda = v5512;
    *(uint8_t*)0x7fff001fedd9 = v5513;
    *(uint64_t*)0x7fff001fedd8 = v5586;

    // 0x1809e1a98: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf63dcfadc75d9c8a;

    // 0x1809e1b28: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x600000000447 = t434;
    *(uint8_t*)0x600000000446 = t435;
    *(uint8_t*)0x600000000445 = t436;
    *(uint8_t*)0x600000000444 = t437;
    *(uint8_t*)0x600000000443 = t438;
    *(uint8_t*)0x600000000442 = t439;
    *(uint8_t*)0x600000000441 = t440;
    *(uint64_t*)0x600000000440 = v5792;

    // 0x1809e1c0c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x21;
    *(uint8_t*)0x7fff001fee2e = 0x52;
    *(uint8_t*)0x7fff001fee2d = 0xf6;
    *(uint8_t*)0x7fff001fee2c = 0x99;
    *(uint8_t*)0x7fff001fee2b = 0xa1;
    *(uint8_t*)0x7fff001fee2a = 0xf1;
    *(uint8_t*)0x7fff001fee29 = 0xf5;
    *(uint64_t*)0x7fff001fee28 = v6055;

    // 0x1809e1c62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba14c1d1162783c2;

    // 0x1809e1c72: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6173;

    // 0x1809e1d35: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6401;

    // 0x1809e1d85: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa36f31d1386d5124;

    // 0x1809e1e49: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6733;

    // 0x1809e1e6b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6777;

    // 0x1809e1eb9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x9f;
    *(uint8_t*)0x7fff001fedce = 0xe2;
    *(uint8_t*)0x7fff001fedcd = 0x72;
    *(uint8_t*)0x7fff001fedcc = 0xc1;
    *(uint8_t*)0x7fff001fedcb = 0xa5;
    *(uint8_t*)0x7fff001fedca = 0x89;
    *(uint8_t*)0x7fff001fedc9 = 0x86;
    *(uint64_t*)0x7fff001fedc8 = v6863;

    // 0x1809e1f6d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x5a;
    *(uint8_t*)0x7fff001fedf6 = 0xd6;
    *(uint8_t*)0x7fff001fedf5 = 0xa4;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0xd5;
    *(uint8_t*)0x7fff001fedf2 = 0x62;
    *(uint8_t*)0x7fff001fedf1 = 0x6d;
    *(uint64_t*)0x7fff001fedf0 = v7094;

    // 0x1809e1f82: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x30;
    *(uint8_t*)0x7fff001fed7e = 0x34;
    *(uint8_t*)0x7fff001fed7d = 0x5a;
    *(uint8_t*)0x7fff001fed7c = 0xbb;
    *(uint8_t*)0x7fff001fed7b = 0x34;
    *(uint8_t*)0x7fff001fed7a = 0xed;
    *(uint8_t*)0x7fff001fed79 = 0x4b;
    *(uint64_t*)0x7fff001fed78 = v7117;

    // 0x1809e1fb1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7168;

    // 0x1809e1fdf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7201;

    // 0x1809e1ff9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t441;
    *(uint8_t*)0x7fff001fed2e = t442;
    *(uint8_t*)0x7fff001fed2d = t443;
    *(uint8_t*)0x7fff001fed2c = t444;
    *(uint8_t*)0x7fff001fed2b = t445;
    *(uint8_t*)0x7fff001fed2a = t446;
    *(uint8_t*)0x7fff001fed29 = t447;
    *(uint64_t*)0x7fff001fed28 = v7242;

    // 0x1809e2011: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7271;

    // 0x1809e2021: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7297;

    // 0x1809e2033: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7323;

    // 0x1809e203e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7338;

    // 0x1809e205f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7379;

    // 0x1809e2083: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7412;

    // 0x1809e20a1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7145;

    // 0x1809e20a8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7445;

    // 0x1809e20c0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7491;

    // 0x1809e2122: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x30;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7581;

    // 0x1809e2139: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t448;
    *(uint8_t*)0x7fff001fed36 = t449;
    *(uint8_t*)0x7fff001fed35 = t450;
    *(uint8_t*)0x7fff001fed34 = t451;
    *(uint8_t*)0x7fff001fed33 = t452;
    *(uint8_t*)0x7fff001fed32 = t453;
    *(uint8_t*)0x7fff001fed31 = t454;
    *(uint64_t*)0x7fff001fed30 = v7610;

    // 0x1809e214a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7633;

    // 0x1809e2160: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7666;

    // 0x1809e2167: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x30;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7681;

    // 0x1809e2181: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7718;

    // 0x1809e21a3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t455;
    *(uint8_t*)0x7fff001fede6 = t456;
    *(uint8_t*)0x7fff001fede5 = t457;
    *(uint8_t*)0x7fff001fede4 = t458;
    *(uint8_t*)0x7fff001fede3 = t459;
    *(uint8_t*)0x7fff001fede2 = t460;
    *(uint8_t*)0x7fff001fede1 = t461;
    *(uint64_t*)0x7fff001fede0 = v7759;

    // 0x1809e21eb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7837;

    // 0x1809e21f3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7852;

    // 0x1809e220f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7877;

    // 0x1809e2228: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7910;

    // 0x1809e2240: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7943;

    // 0x1809e22a3: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0xa4;
    *(uint8_t*)0x7fff001fee43 = 0xd5;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v8079;

    // 0x1809e22a7: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8069;

    // 0x1809e22c9: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v8151;

    // 0x1809e2331: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8280;

    // 0x1809e2379: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t469;
    *(uint8_t*)0x7fff001feee6 = t470;
    *(uint8_t*)0x7fff001feee5 = t471;
    *(uint8_t*)0x7fff001feee4 = t472;
    *(uint8_t*)0x7fff001feee3 = t473;
    *(uint8_t*)0x7fff001feee2 = t474;
    *(uint8_t*)0x7fff001feee1 = t475;
    *(uint64_t*)0x7fff001feee0 = v8370;

    // 0x1809e23b1: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x30;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8441;

    // 0x1809e23e5: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x30;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8506;

    // 0x1809e2419: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8579;

    // 0x1809e2428: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8598;

    // 0x1809e2464: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8659;

    // 0x1809e247d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8688;

    // 0x1809e248f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8707;

    // 0x1809e249b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8720;

    // 0x1803ada25: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803ada2a;

    // 0x1803ada32: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803ada37;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t476;
    *(uint8_t*)0x7fff001feff6 = t477;
    *(uint8_t*)0x7fff001feff5 = t478;
    *(uint8_t*)0x7fff001feff4 = t479;
    *(uint8_t*)0x7fff001feff3 = t480;
    *(uint8_t*)0x7fff001feff2 = t481;
    *(uint8_t*)0x7fff001feff1 = t482;
    *(uint64_t*)0x7fff001feff0 = v8885;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t483;
    *(uint8_t*)0x7fff001fefee = t484;
    *(uint8_t*)0x7fff001fefed = t485;
    *(uint8_t*)0x7fff001fefec = t486;
    *(uint8_t*)0x7fff001fefeb = t487;
    *(uint8_t*)0x7fff001fefea = t488;
    *(uint8_t*)0x7fff001fefe9 = t489;
    *(uint64_t*)0x7fff001fefe8 = v8889;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t490;
    *(uint8_t*)0x7fff001fefe6 = t491;
    *(uint8_t*)0x7fff001fefe5 = t492;
    *(uint8_t*)0x7fff001fefe4 = t493;
    *(uint8_t*)0x7fff001fefe3 = t494;
    *(uint8_t*)0x7fff001fefe2 = t495;
    *(uint8_t*)0x7fff001fefe1 = t496;
    *(uint64_t*)0x7fff001fefe0 = v8909;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x30;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8899;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t497;
    *(uint8_t*)0x7fff001fefd6 = t498;
    *(uint8_t*)0x7fff001fefd5 = t499;
    *(uint8_t*)0x7fff001fefd4 = t500;
    *(uint8_t*)0x7fff001fefd3 = t501;
    *(uint8_t*)0x7fff001fefd2 = t502;
    *(uint8_t*)0x7fff001fefd1 = t503;
    *(uint64_t*)0x7fff001fefd0 = v8905;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t504;
    *(uint8_t*)0x7fff001fefce = t505;
    *(uint8_t*)0x7fff001fefcd = t506;
    *(uint8_t*)0x7fff001fefcc = t507;
    *(uint8_t*)0x7fff001fefcb = t508;
    *(uint8_t*)0x7fff001fefca = t509;
    *(uint8_t*)0x7fff001fefc9 = t510;
    *(uint64_t*)0x7fff001fefc8 = v8863;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t511;
    *(uint8_t*)0x7fff001fefc6 = t512;
    *(uint8_t*)0x7fff001fefc5 = t513;
    *(uint8_t*)0x7fff001fefc4 = t514;
    *(uint8_t*)0x7fff001fefc3 = t515;
    *(uint8_t*)0x7fff001fefc2 = t516;
    *(uint8_t*)0x7fff001fefc1 = t517;
    *(uint64_t*)0x7fff001fefc0 = v8897;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x41;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x30;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff80050;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x60000000041f = 0x0;
    *(uint8_t*)0x60000000041e = 0x0;
    *(uint8_t*)0x60000000041d = 0x0;
    *(uint8_t*)0x60000000041c = 0x0;
    *(uint8_t*)0x60000000041b = 0x0;
    *(uint8_t*)0x60000000041a = 0x0;
    *(uint8_t*)0x600000000419 = 0x0;
    *(uint8_t*)0x600000000418 = 0x0;
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x0;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x0;
    *(uint128_t*)0x600000000410 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x60000000042f = 0x0;
    *(uint8_t*)0x60000000042e = 0x0;
    *(uint8_t*)0x60000000042d = 0x0;
    *(uint8_t*)0x60000000042c = 0x0;
    *(uint8_t*)0x60000000042b = 0x0;
    *(uint8_t*)0x60000000042a = 0x0;
    *(uint8_t*)0x600000000429 = 0x0;
    *(uint8_t*)0x600000000428 = 0x0;
    *(uint8_t*)0x600000000427 = 0x0;
    *(uint8_t*)0x600000000426 = 0x0;
    *(uint8_t*)0x600000000425 = 0x0;
    *(uint8_t*)0x600000000424 = 0x0;
    *(uint8_t*)0x600000000423 = 0x0;
    *(uint8_t*)0x600000000422 = 0x0;
    *(uint8_t*)0x600000000421 = 0x0;
    *(uint128_t*)0x600000000420 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x60000000043f = 0x0;
    *(uint8_t*)0x60000000043e = 0x0;
    *(uint8_t*)0x60000000043d = 0x0;
    *(uint8_t*)0x60000000043c = 0x0;
    *(uint8_t*)0x60000000043b = 0x0;
    *(uint8_t*)0x60000000043a = 0x0;
    *(uint8_t*)0x600000000439 = 0x0;
    *(uint8_t*)0x600000000438 = 0x0;
    *(uint8_t*)0x600000000437 = 0x0;
    *(uint8_t*)0x600000000436 = 0x0;
    *(uint8_t*)0x600000000435 = 0x0;
    *(uint8_t*)0x600000000434 = 0x0;
    *(uint8_t*)0x600000000433 = 0x0;
    *(uint8_t*)0x600000000432 = 0x0;
    *(uint8_t*)0x600000000431 = 0x0;
    *(uint128_t*)0x600000000430 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x60000000044f = 0x0;
    *(uint8_t*)0x60000000044e = 0x0;
    *(uint8_t*)0x60000000044d = 0x0;
    *(uint8_t*)0x60000000044c = 0x0;
    *(uint8_t*)0x60000000044b = 0x0;
    *(uint8_t*)0x60000000044a = 0x0;
    *(uint8_t*)0x600000000449 = 0x0;
    *(uint8_t*)0x600000000448 = 0x0;
    *(uint8_t*)0x600000000447 = 0x0;
    *(uint8_t*)0x600000000446 = 0x0;
    *(uint8_t*)0x600000000445 = 0x0;
    *(uint8_t*)0x600000000444 = 0x0;
    *(uint8_t*)0x600000000443 = 0x0;
    *(uint8_t*)0x600000000442 = 0x0;
    *(uint8_t*)0x600000000441 = 0x0;
    *(uint128_t*)0x600000000440 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x0;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x0;
    *(uint8_t*)0x600000000408 = 0x0;
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint128_t*)0x600000000400 = 0x0;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;
```
