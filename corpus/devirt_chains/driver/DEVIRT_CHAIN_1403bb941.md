# Devirtualized pseudocode — chain driver_1403bb941

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb941` |
| seed | `0xa3d1070a638dfdf3` |
| insns_emulated | `3257` |
| expected_insns | `805` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 768 |
| raw mem_writes | 5790 |
| stmts after lifting | 1862 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 518 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b61a
```

## CSE common sub-expressions

```
    t1 = (v3464 ^ v3462)
    t2 = (v3466 * v3462)
    t3 = (v3477 >> 0x3c)
    t4 = (v3486 >> 0x20)
    t5 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
    t6 = (v3495 ^ v3473)
    t7 = (v3502 * v3462)
    t8 = (v3515 ^ v3513)
    t9 = (v3519 * v3513)
   t10 = (v3530 >> 0x3c)
   t11 = (v3539 >> 0x20)
   t12 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
   t13 = (v3548 ^ v3526)
   t14 = (v3555 * v3513)
   t15 = (v3562 ^ v3509)
   t16 = (v3517 ^ v3575)
   t17 = (v3590 * v3575)
   t18 = (v3601 >> 0x3c)
   t19 = (v3610 >> 0x20)
   t20 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t21 = (v3626 ^ v3566)
   t22 = (v3619 ^ v3597)
   t23 = (v3646 * v3575)
   t24 = (v3653 ^ v3573)
   t25 = (v3677 ^ v3675)
   t26 = (v3679 * v3675)
   t27 = (v3690 >> 0x3c)
   t28 = (v3699 >> 0x20)
   t29 = (v3701 >> (zext<64>(extract<7:0>(v3692)) & 0x3f))
   t30 = (v3715 ^ v3657)
   t31 = (v3708 ^ v3686)
   t32 = (v3724 * v3675)
   t33 = (v3731 ^ v3573)
   t34 = (v3757 ^ v3750)
   t35 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t36 = (v3801 ^ v3799)
   t37 = (v3803 * v3799)
   t38 = (v3814 >> 0x3c)
   t39 = (v3823 >> 0x20)
   t40 = (v3825 >> (zext<64>(extract<7:0>(v3816)) & 0x3f))
   t41 = (v3854 ^ v3839)
   t42 = (v3856 * v3839)
   t43 = (v3867 >> 0x3c)
   t44 = (v3876 >> 0x20)
   t45 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t46 = (v3832 ^ v3810)
   t47 = (v3892 * v3799)
   t48 = (v3885 ^ v3863)
   t49 = (v3903 * v3839)
   t50 = (v3899 ^ v3910)
   t51 = (v3921 ^ v3914)
   t52 = (v3932 ^ v3930)
   t53 = (v3934 * v3930)
   t54 = (v3945 >> 0x3c)
   t55 = (v3954 >> 0x20)
   t56 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t57 = (v3963 ^ v3941)
   t58 = (v3970 * v3930)
   t59 = (v3977 ^ v3910)
   t60 = (v3988 ^ v3981)
   t61 = (v3999 ^ v3997)
   t62 = (v4001 * v3997)
   t63 = (v4012 >> 0x3c)
   t64 = (v4021 >> 0x20)
   t65 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
   t66 = (v3990 | v3923)
   t67 = (v4030 ^ v4008)
   t68 = (v4044 * v3997)
   t69 = (v4051 ^ v3910)
   t70 = (v4062 ^ v4055)
   t71 = (v4064 | v4037)
   t72 = concat(0x0, ((v4103 == 1) ? 0x1 : 0x0))
   t73 = (v4113 ^ v4111)
   t74 = (v4115 * v4111)
   t75 = (v4126 >> 0x3c)
   t76 = (v4135 >> 0x20)
   t77 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t78 = zext<?>(v4151)
   t79 = (v4144 ^ v4122)
   t80 = (v4172 * v4111)
   t81 = (v4185 ^ v4183)
   t82 = (v4187 * v4183)
   t83 = (v4198 >> 0x3c)
   t84 = (v4207 >> 0x20)
   t85 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t86 = (v4216 ^ v4194)
   t87 = (v4223 * v4183)
   t88 = (v4179 ^ v4230)
   t89 = (v4241 ^ v4234)
   t90 = (v4252 ^ v4250)
   t91 = (v4265 * v4250)
   t92 = (v4276 >> 0x3c)
   t93 = (v4285 >> 0x20)
   t94 = (v4287 >> (zext<64>(extract<7:0>(v4278)) & 0x3f))
   t95 = (v4294 ^ v4272)
   t96 = (v4301 * v4250)
   t97 = (v4308 ^ v4230)
   t98 = (v4109 ^ v4319)
   t99 = (v4321 * v4319)
  t100 = (v4332 >> 0x3c)
  t101 = (v4341 >> 0x20)
  t102 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
  t103 = (v4357 ^ v4312)
  t104 = (v4359 | v4243)
  t105 = (v4350 ^ v4328)
  t106 = (v4373 * v4319)
  t107 = (v4380 ^ v4230)
  t108 = (v4391 ^ v4384)
  t109 = (v4393 | v4366)
  t110 = concat(0x0, ((v4423 == 1) ? 0x1 : 0x0))
  t111 = (v3717 | v3628)
  t112 = concat(0x0, ((v4523 == 0) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v4523 == 0) ? 0x1 : 0x0) & 0x2a))
  t114 = (v4541 | v4159)
  t115 = zext<?>(v4569)
  t116 = (v4561 | v4570)
  t117 = (v4579 * v4572)
  t118 = (v4629 + v4581)
  t119 = (v4631 * v2057)
  t120 = concat(0x740c79b8a24332, ((v5129 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (0x1 & ((v5129 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v5141)
  t123 = zext<?>(v5146)
  t124 = (v5167 ^ v5165)
  t125 = (v5169 * v5165)
  t126 = (v5180 >> 0x3c)
  t127 = (v5189 >> 0x20)
  t128 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
  t129 = (v5198 ^ v5176)
  t130 = (v5205 * v5165)
  t131 = (v5212 ^ v3573)
  t132 = (v5231 - v5223)
  t133 = (v5241 + v5233)
  t134 = (v5243 * v5147)
  t135 = (v5251 + v5223)
  t136 = (v3797 ^ v5263)
  t137 = (v5265 * v5263)
  t138 = (v5276 >> 0x3c)
  t139 = (v5285 >> 0x20)
  t140 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t141 = (v5294 ^ v5272)
  t142 = (v5301 * v5263)
  t143 = (v5308 ^ v3910)
  t144 = (v5319 - v5255)
  t145 = (v5335 - v5255)
  t146 = (v5337 - v5331)
  t147 = (v5353 + v5345)
  t148 = (v5397 - v5395)
  t149 = (v5388 * v5399)
  t150 = (v5407 + v5395)
  t151 = (v5395 ^ v5419)
  t152 = (v5421 * v5419)
  t153 = (v5432 >> 0x3c)
  t154 = (v5441 >> 0x20)
  t155 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t156 = (v5450 ^ v5428)
  t157 = (v5457 * v5419)
  t158 = (v5464 ^ v4230)
  t159 = (v5355 * v5379)
  t160 = (v5331 + v5486)
  t161 = (v5490 + v5255)
  t162 = (v5500 - v5255)
  t163 = (v5502 - v5331)
  t164 = (v5510 - v5486)
  t165 = (v5526 - v5492)
  t166 = (v5550 + v5542)
  t167 = (v5492 + v4947)
  t168 = (v5592 * v4572)
  t169 = (v5598 + v5594)
  t170 = (v5600 * v2831)
  t171 = (v5612 | v5091)
  t172 = (v5696 * v5379)
  t173 = (v5680 + v5698)
  t174 = (v5716 - v5698)
  t175 = (v5688 - v5698)
  t176 = (v5772 + v5590)
  t177 = (v5774 + 0xa17c6)
  t178 = (v5590 + v5772)
  t179 = (v6090 * v6098)
  t180 = (v6100 + v6080)
  t181 = (v6112 - v6104)
  t182 = (v6114 * v6122)
  t183 = (v6124 + v6104)
  t184 = (v6136 - v6128)
  t185 = (v6160 - v6152)
  t186 = (v6225 * v6098)
  t187 = (v6233 + v6215)
  t188 = (v6245 - v6237)
  t189 = (v6247 * v6122)
  t190 = (v6255 + v6237)
  t191 = (v6267 - v6259)
  t192 = (v6289 - v6281)
  t193 = (v6299 + v6281)
  t194 = (v5312 + v6197)
  t195 = (v6340 + v6332)
  t196 = (v6350 * v6098)
  t197 = (v6342 + v6352)
  t198 = (v6356 * v6122)
  t199 = (v6352 - v6364)
  t200 = (v6376 + v6368)
  t201 = (v6398 + v6390)
  t202 = (v6408 * v6098)
  t203 = (v6364 + v6410)
  t204 = (v6430 + v6422)
  t205 = (v5216 - v6479)
  t206 = (v6495 + v6487)
  t207 = (v6497 * v5147)
  t208 = (v6511 - v6505)
  t209 = (v6531 - v6479)
  t210 = (v6533 - v6505)
  t211 = (v6559 + v6557)
  t212 = (v6569 + v6505)
  t213 = (v6593 + v6585)
  t214 = (v6640 * v6098)
  t215 = -(v6648)
  t216 = (v6660 + v6652)
  t217 = (v6652 - v6670)
  t218 = (v6682 + v6674)
  t219 = (v6684 * v6122)
  t220 = (v6674 - v6692)
  t221 = (v6704 + v6696)
  t222 = (v6718 + v6726)
  t223 = (v6740 + v6195)
  t224 = (v6742 + 0xa17c6)
  t225 = (v6758 + v6670)
  t226 = (v6766 + v6692)
  t227 = (v6798 + v6790)
  t228 = (v6800 + v6750)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v3517)
  t314 = extract<55:48>(v3517)
  t315 = extract<47:40>(v3517)
  t316 = extract<39:32>(v3517)
  t317 = extract<31:24>(v3517)
  t318 = extract<23:16>(v3517)
  t319 = extract<15:8>(v3517)
  t320 = extract<63:56>(v3628)
  t321 = extract<55:48>(v3628)
  t322 = extract<47:40>(v3628)
  t323 = extract<39:32>(v3628)
  t324 = extract<31:24>(v3628)
  t325 = extract<23:16>(v3628)
  t326 = extract<15:8>(v3628)
  t327 = extract<63:56>(v3573)
  t328 = extract<55:48>(v3573)
  t329 = extract<47:40>(v3573)
  t330 = extract<39:32>(v3573)
  t331 = extract<31:24>(v3573)
  t332 = extract<23:16>(v3573)
  t333 = extract<15:8>(v3573)
  t334 = extract<63:56>(v3766)
  t335 = extract<55:48>(v3766)
  t336 = extract<47:40>(v3766)
  t337 = extract<39:32>(v3766)
  t338 = extract<31:24>(v3766)
  t339 = extract<23:16>(v3766)
  t340 = extract<15:8>(v3766)
  t341 = (extract<31:0>(v4107) & 0x1)
  t342 = extract<63:56>(v4152)
  t343 = extract<55:48>(v4152)
  t344 = extract<47:40>(v4152)
  t345 = extract<39:32>(v4152)
  t346 = extract<31:24>(v4151)
  t347 = extract<23:16>(v4151)
  t348 = extract<15:8>(v4151)
  t349 = extract<63:56>(v4109)
  t350 = extract<55:48>(v4109)
  t351 = extract<47:40>(v4109)
  t352 = extract<39:32>(v4109)
  t353 = extract<31:24>(v4109)
  t354 = extract<23:16>(v4109)
  t355 = extract<15:8>(v4109)
  t356 = extract<63:56>(v4447)
  t357 = extract<55:48>(v4447)
  t358 = extract<47:40>(v4447)
  t359 = extract<39:32>(v4447)
  t360 = extract<31:24>(v4447)
  t361 = extract<23:16>(v4447)
  t362 = extract<15:8>(v4447)
  t363 = extract<63:56>((v3766 | v4447))
  t364 = extract<55:48>((v3766 | v4447))
  t365 = extract<47:40>((v3766 | v4447))
  t366 = extract<39:32>((v3766 | v4447))
  t367 = extract<31:24>((v3766 | v4447))
  t368 = extract<23:16>((v3766 | v4447))
  t369 = extract<15:8>((v3766 | v4447))
  t370 = (v3766 | v4447)
  t371 = (((v4523 == 0) ? 0x1 : 0x0) & 0x2a)
  t372 = zext<?>(v4568)
  t373 = extract<63:56>(v4848)
  t374 = extract<55:48>(v4848)
  t375 = extract<47:40>(v4848)
  t376 = extract<39:32>(v4848)
  t377 = extract<31:24>(v4848)
  t378 = extract<23:16>(v4848)
  t379 = extract<15:8>(v4848)
  t380 = extract<63:56>(v4960)
  t381 = extract<55:48>(v4960)
  t382 = extract<47:40>(v4960)
  t383 = extract<39:32>(v4960)
  t384 = extract<31:24>(v4960)
  t385 = extract<23:16>(v4960)
  t386 = extract<15:8>(v4960)
  t387 = (0x1 & ((v5129 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v5140)
  t389 = (extract<31:0>(v5144) & v5141)
  t390 = extract<63:56>(v5147)
  t391 = extract<55:48>(v5147)
  t392 = extract<47:40>(v5147)
  t393 = extract<39:32>(v5147)
  t394 = extract<31:24>(v5146)
  t395 = extract<23:16>(v5146)
  t396 = extract<15:8>(v5146)
  t397 = extract<63:56>(v5468)
  t398 = extract<55:48>(v5468)
  t399 = extract<47:40>(v5468)
  t400 = extract<39:32>(v5468)
  t401 = extract<31:24>(v5468)
  t402 = extract<23:16>(v5468)
  t403 = extract<15:8>(v5468)
  t404 = extract<63:56>(v5614)
  t405 = extract<55:48>(v5614)
  t406 = extract<47:40>(v5614)
  t407 = extract<39:32>(v5614)
  t408 = extract<31:24>(v5614)
  t409 = extract<23:16>(v5614)
  t410 = extract<15:8>(v5614)
  t411 = extract<63:56>(v5776)
  t412 = extract<55:48>(v5776)
  t413 = extract<47:40>(v5776)
  t414 = extract<39:32>(v5776)
  t415 = extract<31:24>(v5776)
  t416 = extract<23:16>(v5776)
  t417 = extract<15:8>(v5776)
  t418 = extract<63:56>(v5795)
  t419 = extract<55:48>(v5795)
  t420 = extract<47:40>(v5795)
  t421 = extract<39:32>(v5795)
  t422 = extract<31:24>(v5795)
  t423 = extract<23:16>(v5795)
  t424 = extract<15:8>(v5795)
  t425 = extract<63:56>(v5975)
  t426 = extract<55:48>(v5975)
  t427 = extract<47:40>(v5975)
  t428 = extract<39:32>(v5975)
  t429 = extract<31:24>(v5975)
  t430 = extract<23:16>(v5975)
  t431 = extract<15:8>(v5975)
  t432 = extract<63:56>(v5411)
  t433 = extract<55:48>(v5411)
  t434 = extract<47:40>(v5411)
  t435 = extract<39:32>(v5411)
  t436 = extract<31:24>(v5411)
  t437 = extract<23:16>(v5411)
  t438 = extract<15:8>(v5411)
  t439 = extract<63:56>(v5608)
  t440 = extract<55:48>(v5608)
  t441 = extract<47:40>(v5608)
  t442 = extract<39:32>(v5608)
  t443 = extract<31:24>(v5608)
  t444 = extract<23:16>(v5608)
  t445 = extract<15:8>(v5608)
  t446 = extract<63:56>(v5764)
  t447 = extract<55:48>(v5764)
  t448 = extract<47:40>(v5764)
  t449 = extract<39:32>(v5764)
  t450 = extract<31:24>(v5764)
  t451 = extract<23:16>(v5764)
  t452 = extract<15:8>(v5764)
  t453 = extract<63:56>(v6021)
  t454 = extract<55:48>(v6021)
  t455 = extract<47:40>(v6021)
  t456 = extract<39:32>(v6021)
  t457 = extract<31:24>(v6021)
  t458 = extract<23:16>(v6021)
  t459 = extract<15:8>(v6021)
  t460 = extract<63:56>(v6176)
  t461 = extract<55:48>(v6176)
  t462 = extract<47:40>(v6176)
  t463 = extract<39:32>(v6176)
  t464 = extract<31:24>(v6176)
  t465 = extract<23:16>(v6176)
  t466 = extract<15:8>(v6176)
  t467 = extract<63:56>(v6313)
  t468 = extract<55:48>(v6313)
  t469 = extract<47:40>(v6313)
  t470 = extract<39:32>(v6313)
  t471 = extract<31:24>(v6313)
  t472 = extract<23:16>(v6313)
  t473 = extract<15:8>(v6313)
  t474 = extract<63:56>(v6444)
  t475 = extract<55:48>(v6444)
  t476 = extract<47:40>(v6444)
  t477 = extract<39:32>(v6444)
  t478 = extract<31:24>(v6444)
  t479 = extract<23:16>(v6444)
  t480 = extract<15:8>(v6444)
  t481 = extract<63:56>(v6607)
  t482 = extract<55:48>(v6607)
  t483 = extract<47:40>(v6607)
  t484 = extract<39:32>(v6607)
  t485 = extract<31:24>(v6607)
  t486 = extract<23:16>(v6607)
  t487 = extract<15:8>(v6607)
  t488 = extract<7:0>(v6874)
  t489 = (0x2 * extract<7:0>(v6874))
  t490 = (0x3 * extract<7:0>(v6874))
  t491 = (0x4 * extract<7:0>(v6874))
  t492 = (0x5 * extract<7:0>(v6874))
  t493 = (0x6 * extract<7:0>(v6874))
  t494 = (0x7 * extract<7:0>(v6874))
  t495 = (0x8 * extract<7:0>(v6874))
  t496 = (0x9 * extract<7:0>(v6874))
  t497 = (0xa * extract<7:0>(v6874))
  t498 = (0xb * extract<7:0>(v6874))
  t499 = (0xc * extract<7:0>(v6874))
  t500 = (0xd * extract<7:0>(v6874))
  t501 = (0xe * extract<7:0>(v6874))
  t502 = (0xf * extract<7:0>(v6874))
  t503 = (0x10 * extract<7:0>(v6874))
  t504 = (0x11 * extract<7:0>(v6874))
  t505 = (0x12 * extract<7:0>(v6874))
  t506 = (0x13 * extract<7:0>(v6874))
  t507 = (0x14 * extract<7:0>(v6874))
  t508 = (0x15 * extract<7:0>(v6874))
  t509 = (0x16 * extract<7:0>(v6874))
  t510 = (0x17 * extract<7:0>(v6874))
  t511 = (0x18 * extract<7:0>(v6874))
  t512 = (0x19 * extract<7:0>(v6874))
  t513 = (0x1a * extract<7:0>(v6874))
  t514 = (0x1b * extract<7:0>(v6874))
  t515 = (0x1c * extract<7:0>(v6874))
  t516 = (0x1d * extract<7:0>(v6874))
  t517 = (0x1e * extract<7:0>(v6874))
  t518 = (0x1f * extract<7:0>(v6874))
  t519 = (0x20 * extract<7:0>(v6874))
  t520 = (0x21 * extract<7:0>(v6874))
  t521 = (0x22 * extract<7:0>(v6874))
  t522 = (0x23 * extract<7:0>(v6874))
  t523 = (0x24 * extract<7:0>(v6874))
  t524 = (0x25 * extract<7:0>(v6874))
  t525 = (0x26 * extract<7:0>(v6874))
  t526 = (0x27 * extract<7:0>(v6874))
  t527 = (0x28 * extract<7:0>(v6874))
  t528 = (0x29 * extract<7:0>(v6874))
  t529 = (0x2a * extract<7:0>(v6874))
  t530 = (0x2b * extract<7:0>(v6874))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142681c6b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d64783: mov rbp, rsp
    rbp = v2809;

    // 0x140d6478d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140d64799: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140d647a8: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x140d64825: add rsi, rax
    rsi = v2951;

    // 0x140d64836: mov rsi, r8
    rsi = v2844;

    // 0x140d64847: mov rax, rsi
    rax = v3006;

    // 0x140d6484d: mov rdi, rax
    rdi = v3017;

    // 0x140d64867: mov rax, rcx
    rax = v3024;

    // 0x140d64870: add rax, rdi
    rax = v3022;

    // 0x140d648a2: mov rsi, rax
    rsi = v3060;

    // 0x140d648ad: mov r9, rax
    r9 = v3060;

    // 0x140d648e4: mov r8, rax
    r8 = v3060;

    // 0x140d6491f: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140d64968: mov rdx, rsi
    rdx = v3388;

    // 0x140d6496b: xor rdx, rax
    rdx = t1;

    // 0x140d6496e: imul rdx, rax
    rdx = t2;

    // 0x140d64972: mov rcx, rdx
    rcx = v3473;

    // 0x140d64975: shr rcx, 0x3c
    rcx = t3;

    // 0x140d64979: mov rdi, rdx
    rdi = v3473;

    // 0x140d6497c: shr rdi, 0x20
    rdi = t4;

    // 0x140d64980: shr rdi, cl
    rdi = t5;

    // 0x140d64983: xor rdi, rdx
    rdi = t6;

    // 0x140d64986: imul rdi, rax
    rdi = t7;

    // 0x140d64994: mov rdx, rsi
    rdx = v3388;

    // 0x140d64997: mov r8, rsi
    r8 = v3388;

    // 0x140d6499a: xor rdx, rax
    rdx = t8;

    // 0x140d6499d: imul rdx, rax
    rdx = t9;

    // 0x140d649a1: mov rcx, rdx
    rcx = v3526;

    // 0x140d649a4: shr rcx, 0x3c
    rcx = t10;

    // 0x140d649a8: mov rsi, rdx
    rsi = v3526;

    // 0x140d649ab: shr rsi, 0x20
    rsi = t11;

    // 0x140d649af: shr rsi, cl
    rsi = t12;

    // 0x140d649b2: xor rsi, rdx
    rsi = t13;

    // 0x140d649b5: imul rsi, rax
    rsi = t14;

    // 0x140d649b9: xor rsi, rdi
    rsi = t15;

    // 0x140d649bc: mov r9, rdi
    r9 = v3509;

    // 0x140d649c9: mov rdx, r8
    rdx = v3517;

    // 0x140d649d3: xor r8, rdi
    r8 = t16;

    // 0x140d649d6: imul r8, rdi
    r8 = t17;

    // 0x140d649da: mov rcx, r8
    rcx = v3597;

    // 0x140d649dd: shr rcx, 0x3c
    rcx = t18;

    // 0x140d649e1: mov rax, r8
    rax = v3597;

    // 0x140d649e4: shr rax, 0x20
    rax = t19;

    // 0x140d649e8: shr rax, cl
    rax = t20;

    // 0x140d649f5: xor rcx, rsi
    rcx = t21;

    // 0x140d649fc: xor rax, r8
    rax = t22;

    // 0x140d649ff: imul rax, rdi
    rax = t23;

    // 0x140d64a03: xor rax, r9
    rax = t24;

    // 0x140d64a17: mov rdi, rdx
    rdi = v3577;

    // 0x140d64a1a: xor rdi, rsi
    rdi = t25;

    // 0x140d64a1d: imul rdi, rsi
    rdi = t26;

    // 0x140d64a21: mov rcx, rdi
    rcx = v3686;

    // 0x140d64a24: shr rcx, 0x3c
    rcx = t27;

    // 0x140d64a28: mov r10, rdi
    r10 = v3686;

    // 0x140d64a2b: shr r10, 0x20
    r10 = t28;

    // 0x140d64a2f: shr r10, cl
    r10 = t29;

    // 0x140d64a3c: xor r8, rax
    r8 = t30;

    // 0x140d64a3f: xor r10, rdi
    r10 = t31;

    // 0x140d64a42: imul r10, rsi
    r10 = t32;

    // 0x140d64a49: mov rdx, r14
    rdx = v2857;

    // 0x140d64a51: xor r10, r9
    r10 = t33;

    // 0x140d64a60: xor rcx, r10
    rcx = t34;

    // 0x140d64a67: sete al
    rax = t35;

    // 0x140d64a6e: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x140d64a80: mov rbx, r14
    rbx = v3797;

    // 0x140d64a83: xor rbx, rsi
    rbx = t36;

    // 0x140d64a86: imul rbx, rsi
    rbx = t37;

    // 0x140d64a8a: mov rcx, rbx
    rcx = v3810;

    // 0x140d64a8d: shr rcx, 0x3c
    rcx = t38;

    // 0x140d64a91: mov rdi, rbx
    rdi = v3810;

    // 0x140d64a94: shr rdi, 0x20
    rdi = t39;

    // 0x140d64a98: shr rdi, cl
    rdi = t40;

    // 0x140d64aa5: mov r9, r12
    r9 = v2673;

    // 0x140d64aac: mov r12, r14
    r12 = v3797;

    // 0x140d64aaf: xor r12, r15
    r12 = t41;

    // 0x140d64ab2: imul r12, r15
    r12 = t42;

    // 0x140d64ab6: mov rcx, r12
    rcx = v3863;

    // 0x140d64ab9: shr rcx, 0x3c
    rcx = t43;

    // 0x140d64abd: mov r11, r12
    r11 = v3863;

    // 0x140d64ac0: shr r11, 0x20
    r11 = t44;

    // 0x140d64ac4: shr r11, cl
    r11 = t45;

    // 0x140d64ac7: xor rdi, rbx
    rdi = t46;

    // 0x140d64aca: imul rdi, rsi
    rdi = t47;

    // 0x140d64ace: xor r11, r12
    r11 = t48;

    // 0x140d64ad1: imul r11, r15
    r11 = t49;

    // 0x140d64ad5: xor rdi, r11
    rdi = t50;

    // 0x140d64ae2: xor rsi, rdi
    rsi = t51;

    // 0x140d64aef: mov rbx, r14
    rbx = v3797;

    // 0x140d64af2: xor rbx, rdi
    rbx = t52;

    // 0x140d64af5: imul rbx, rdi
    rbx = t53;

    // 0x140d64af9: mov rcx, rbx
    rcx = v3941;

    // 0x140d64afc: shr rcx, 0x3c
    rcx = t54;

    // 0x140d64b00: mov r15, rbx
    r15 = v3941;

    // 0x140d64b03: shr r15, 0x20
    r15 = t55;

    // 0x140d64b07: shr r15, cl
    r15 = t56;

    // 0x140d64b0a: xor r15, rbx
    r15 = t57;

    // 0x140d64b0d: imul r15, rdi
    r15 = t58;

    // 0x140d64b11: xor r15, r11
    r15 = t59;

    // 0x140d64b1e: xor rdi, r15
    rdi = t60;

    // 0x140d64b2b: mov r15, r14
    r15 = v3797;

    // 0x140d64b2e: xor r15, rbx
    r15 = t61;

    // 0x140d64b31: imul r15, rbx
    r15 = t62;

    // 0x140d64b35: mov rcx, r15
    rcx = v4008;

    // 0x140d64b38: shr rcx, 0x3c
    rcx = t63;

    // 0x140d64b3c: mov r12, r15
    r12 = v4008;

    // 0x140d64b3f: shr r12, 0x20
    r12 = t64;

    // 0x140d64b43: shr r12, cl
    r12 = t65;

    // 0x140d64b46: or rdi, rsi
    rdi = t66;

    // 0x140d64b49: xor r12, r15
    r12 = t67;

    // 0x140d64b4c: imul r12, rbx
    r12 = t68;

    // 0x140d64b50: xor r12, r11
    r12 = t69;

    // 0x140d64b5d: xor rcx, r12
    rcx = t70;

    // 0x140d64b6b: or rcx, rdi
    rcx = t71;

    // 0x140d64b6e: sete al
    rax = t72;

    // 0x140d64b71: mov r10, rax
    r10 = v4105;

    // 0x140d64b74: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140d64b82: mov rdi, rax
    rdi = v4109;

    // 0x140d64b85: xor rdi, rsi
    rdi = t73;

    // 0x140d64b88: imul rdi, rsi
    rdi = t74;

    // 0x140d64b8c: mov rcx, rdi
    rcx = v4122;

    // 0x140d64b8f: shr rcx, 0x3c
    rcx = t75;

    // 0x140d64b93: mov r15, rdi
    r15 = v4122;

    // 0x140d64b96: shr r15, 0x20
    r15 = t76;

    // 0x140d64b9a: shr r15, cl
    r15 = t77;

    // 0x140d64b9d: and r10d, r13d
    r10 = t78;

    // 0x140d64ba0: mov r9, r10
    r9 = v4152;

    // 0x140d64ba7: xor r15, rdi
    r15 = t79;

    // 0x140d64baa: imul r15, rsi
    r15 = t80;

    // 0x140d64bb8: mov r12, rax
    r12 = v4109;

    // 0x140d64bbb: xor r12, rsi
    r12 = t81;

    // 0x140d64bbe: imul r12, rsi
    r12 = t82;

    // 0x140d64bc2: mov rcx, r12
    rcx = v4194;

    // 0x140d64bc5: shr rcx, 0x3c
    rcx = t83;

    // 0x140d64bc9: mov r10, r12
    r10 = v4194;

    // 0x140d64bcc: shr r10, 0x20
    r10 = t84;

    // 0x140d64bd0: shr r10, cl
    r10 = t85;

    // 0x140d64bd3: xor r10, r12
    r10 = t86;

    // 0x140d64bd6: imul r10, rsi
    r10 = t87;

    // 0x140d64bda: xor r15, r10
    r15 = t88;

    // 0x140d64be7: xor rsi, r15
    rsi = t89;

    // 0x140d64bf4: mov r13, rax
    r13 = v4109;

    // 0x140d64bfe: xor r13, r12
    r13 = t90;

    // 0x140d64c01: imul r13, r12
    r13 = t91;

    // 0x140d64c05: mov rcx, r13
    rcx = v4272;

    // 0x140d64c08: shr rcx, 0x3c
    rcx = t92;

    // 0x140d64c0c: mov r15, r13
    r15 = v4272;

    // 0x140d64c0f: shr r15, 0x20
    r15 = t93;

    // 0x140d64c13: shr r15, cl
    r15 = t94;

    // 0x140d64c16: xor r15, r13
    r15 = t95;

    // 0x140d64c19: imul r15, r12
    r15 = t96;

    // 0x140d64c1d: xor r15, r10
    r15 = t97;

    // 0x140d64c2a: xor rax, r12
    rax = t98;

    // 0x140d64c2d: imul rax, r12
    rax = t99;

    // 0x140d64c31: mov rcx, rax
    rcx = v4328;

    // 0x140d64c34: shr rcx, 0x3c
    rcx = t100;

    // 0x140d64c38: mov r13, rax
    r13 = v4328;

    // 0x140d64c3b: shr r13, 0x20
    r13 = t101;

    // 0x140d64c3f: shr r13, cl
    r13 = t102;

    // 0x140d64c4c: xor rcx, r15
    rcx = t103;

    // 0x140d64c4f: or rcx, rsi
    rcx = t104;

    // 0x140d64c52: xor r13, rax
    r13 = t105;

    // 0x140d64c55: imul r13, r12
    r13 = t106;

    // 0x140d64c59: xor r13, r10
    r13 = t107;

    // 0x140d64c66: xor rax, r13
    rax = t108;

    // 0x140d64c69: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2885;

    // 0x140d64c75: or rax, rcx
    rax = t109;

    // 0x140d64c78: sete r15b
    r15 = t110;

    // 0x140d64c7c: mov rax, rdi
    rax = v4400;

    // 0x140d64c86: or r8, qword ptr [rbp - 0x18]
    r8 = t111;

    // 0x140d64c96: or rax, rcx
    rax = v4465;

    // 0x140d64c99: mov rdi, rax
    rdi = v4478;

    // 0x140d64cb1: setne cl
    rcx = t112;

    // 0x140d64cb4: or cl, sil
    rcx = t112;

    // 0x140d64cb7: and cl, al
    rcx = t113;

    // 0x140d64cc0: or rbx, r9
    rbx = t114;

    // 0x140d64cc3: or rbx, rdi
    rbx = v4554;

    // 0x140d64cc6: movzx eax, cl
    rax = t115;

    // 0x140d64cc9: or rbx, rax
    rbx = t116;

    // 0x140d64cd6: imul rax, rbx
    rax = t117;

    // 0x140d64cda: mov r9, qword ptr [rbp - 0x68]
    r9 = v2673;

    // 0x140d64cde: mov rdx, qword ptr [r9 + 0x1a8]
    rdx = v2755;

    // 0x140d64cef: mov r15, rdx
    r15 = v4587;

    // 0x140d64cf9: mov rcx, r15
    rcx = v4600;

    // 0x140d64d00: mov rdi, r15
    rdi = v4600;

    // 0x140d64d14: add r8, rax
    r8 = t118;

    // 0x140d64d2c: mov r15, rdx
    r15 = v4587;

    // 0x140d64d36: mov rcx, r15
    rcx = v4672;

    // 0x140d64d3d: mov rsi, r15
    rsi = v4672;

    // 0x140d64d51: mov rax, rdx
    rax = v4587;

    // 0x140d64d5b: mov rcx, rax
    rcx = v4712;

    // 0x140d64d62: mov r13, rax
    r13 = v4712;

    // 0x140d64d94: mov rdi, rdx
    rdi = v4587;

    // 0x140d64d9e: mov rcx, rdi
    rcx = v4790;

    // 0x140d64da5: mov r15, rdi
    r15 = v4790;

    // 0x140d64dc6: mov rax, r9
    rax = v4585;

    // 0x140d64dc9: imul r8, qword ptr [r9 + 0x120]
    r8 = t119;

    // 0x140d64dd8: mov r8, qword ptr [rbp - 8]
    r8 = v4646;

    // 0x140d64e0b: mov rcx, rdx
    rcx = v4918;

    // 0x140d64e12: mov r13, rdx
    r13 = v4918;

    // 0x140d64e1c: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140d64e23: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140d64e2b: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140d64e39: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x140d64e51: mov r8, qword ptr [rbp - 0x28]
    r8 = v3430;

    // 0x140d64e55: mov r12, qword ptr [rbp - 0x48]
    r12 = v2983;

    // 0x140d64e93: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3737;

    // 0x140d64ead: sub rsi, r9
    rsi = v5109;

    // 0x140d64eb0: imul rsi, rdi
    rsi = v5111;

    // 0x140d64eb9: sete cl
    rcx = t120;

    // 0x140d64ebc: and dl, cl
    rdx = t121;

    // 0x140d64ebe: movzx ecx, dl
    rcx = t122;

    // 0x140d64ec1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3784;

    // 0x140d64ec5: and edi, ecx
    rdi = t123;

    // 0x140d64ed5: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3517;

    // 0x140d64edc: xor r15, rdx
    r15 = t124;

    // 0x140d64edf: imul r15, rdx
    r15 = t125;

    // 0x140d64ee3: mov rcx, r15
    rcx = v5176;

    // 0x140d64ee6: shr rcx, 0x3c
    rcx = t126;

    // 0x140d64eea: mov r8, r15
    r8 = v5176;

    // 0x140d64eed: shr r8, 0x20
    r8 = t127;

    // 0x140d64ef1: shr r8, cl
    r8 = t128;

    // 0x140d64ef4: xor r8, r15
    r8 = t129;

    // 0x140d64ef7: imul r8, rdx
    r8 = t130;

    // 0x140d64efb: xor r8, qword ptr [rbp - 0x98]
    r8 = t131;

    // 0x140d64f02: add rsi, r9
    rsi = v5119;

    // 0x140d64f05: mov rcx, r8
    rcx = v5216;

    // 0x140d64f08: sub rcx, rsi
    rcx = t132;

    // 0x140d64f15: add rax, rcx
    rax = t133;

    // 0x140d64f18: imul rax, rdi
    rax = t134;

    // 0x140d64f1c: add rax, rsi
    rax = t135;

    // 0x140d64f29: xor r14, rdx
    r14 = t136;

    // 0x140d64f2c: imul r14, rdx
    r14 = t137;

    // 0x140d64f30: mov rcx, r14
    rcx = v5272;

    // 0x140d64f33: shr rcx, 0x3c
    rcx = t138;

    // 0x140d64f37: mov r9, r14
    r9 = v5272;

    // 0x140d64f3a: shr r9, 0x20
    r9 = t139;

    // 0x140d64f3e: shr r9, cl
    r9 = t140;

    // 0x140d64f41: xor r9, r14
    r9 = t141;

    // 0x140d64f44: imul r9, rdx
    r9 = t142;

    // 0x140d64f48: xor r9, r11
    r9 = t143;

    // 0x140d64f55: sub r14, rax
    r14 = t144;

    // 0x140d64f58: mov r12, qword ptr [rbp - 0x10]
    r12 = v4541;

    // 0x140d64f5c: imul r14, r12
    r14 = v5321;

    // 0x140d64f60: mov rcx, r9
    rcx = v5312;

    // 0x140d64f63: sub rcx, rax
    rcx = t145;

    // 0x140d64f66: sub rcx, r14
    rcx = t146;

    // 0x140d64f73: add rsi, rcx
    rsi = t147;

    // 0x140d64f7f: or r11, qword ptr [rbp - 0x50]
    r11 = v2929;

    // 0x140d64f83: mov r13, qword ptr [rbp - 0x60]
    r13 = v4152;

    // 0x140d64f87: or r11, r13
    r11 = v5379;

    // 0x140d64f8a: or r11, qword ptr [rbp - 0x90]
    r11 = v5381;

    // 0x140d64f91: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4109;

    // 0x140d64f98: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4960;

    // 0x140d64f9c: sub rcx, rdi
    rcx = t148;

    // 0x140d64f9f: imul r11, rcx
    r11 = t149;

    // 0x140d64fa3: add r11, rdi
    r11 = t150;

    // 0x140d64fb0: xor rdi, r15
    rdi = t151;

    // 0x140d64fb3: imul rdi, r15
    rdi = t152;

    // 0x140d64fb7: mov rcx, rdi
    rcx = v5428;

    // 0x140d64fba: shr rcx, 0x3c
    rcx = t153;

    // 0x140d64fbe: mov rdx, rdi
    rdx = v5428;

    // 0x140d64fc1: shr rdx, 0x20
    rdx = t154;

    // 0x140d64fc5: shr rdx, cl
    rdx = t155;

    // 0x140d64fc8: xor rdx, rdi
    rdx = t156;

    // 0x140d64fcb: imul rdx, r15
    rdx = t157;

    // 0x140d64fcf: xor rdx, r10
    rdx = t158;

    // 0x140d64fd6: imul rsi, r13
    rsi = t159;

    // 0x140d64fda: lea rdi, [r14 + rsi]
    rdi = t160;

    // 0x140d64fde: add rdi, rax
    rdi = t161;

    // 0x140d64fe1: mov rcx, rdx
    rcx = v5468;

    // 0x140d64fe4: sub rcx, rax
    rcx = t162;

    // 0x140d64fe7: sub rcx, r14
    rcx = t163;

    // 0x140d64fea: sub rcx, rsi
    rcx = t164;

    // 0x140d64ff7: sub rax, rdi
    rax = t165;

    // 0x140d64ffa: mov r15, qword ptr [rbp - 0x70]
    r15 = v4465;

    // 0x140d65002: sub rcx, rax
    rcx = v5518;

    // 0x140d6500f: add rsi, rcx
    rsi = t166;

    // 0x140d65012: add rdi, qword ptr [rbp - 0x18]
    rdi = t167;

    // 0x140d65016: add rdi, rax
    rdi = v5560;

    // 0x140d65019: mov r14, qword ptr [rbp - 0x40]
    r14 = v4429;

    // 0x140d65021: add rdi, rsi
    rdi = v5568;

    // 0x140d65024: mov rdx, rdi
    rdx = v5582;

    // 0x140d65031: imul rax, rbx
    rax = t168;

    // 0x140d6503f: add r10, rax
    r10 = t169;

    // 0x140d65042: imul r10, qword ptr [rbp - 0x58]
    r10 = t170;

    // 0x140d65047: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5147;

    // 0x140d6504b: or rcx, qword ptr [rbp - 0x38]
    rcx = t171;

    // 0x140d65053: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2844;

    // 0x140d6507a: mov rcx, rbx
    rcx = v5646;

    // 0x140d6507d: sub rcx, rdi
    rcx = v5650;

    // 0x140d65080: add rcx, qword ptr [rbp - 0x28]
    rcx = v3430;

    // 0x140d65084: add rax, rdi
    rax = v5632;

    // 0x140d65087: imul rcx, r12
    rcx = v5660;

    // 0x140d6508b: add rax, rcx
    rax = v5676;

    // 0x140d65091: mov rcx, rbx
    rcx = v5688;

    // 0x140d65094: imul rcx, r13
    rcx = t172;

    // 0x140d65098: add rax, rcx
    rax = t173;

    // 0x140d650a9: add rsi, rbx
    rsi = v5688;

    // 0x140d650ac: sub rsi, rcx
    rsi = t174;

    // 0x140d650af: sub rbx, rcx
    rbx = t175;

    // 0x140d650b6: add rax, rsi
    rax = v5702;

    // 0x140d650b9: sub rbx, rsi
    rbx = v5732;

    // 0x140d650c0: add rbx, rax
    rbx = v5744;

    // 0x140d650cd: lea rcx, [rax + rdx]
    rcx = t176;

    // 0x140d650d1: add rcx, 0xa17c6
    rcx = t177;

    // 0x140d650dc: add rdx, rax
    rdx = t178;

    // 0x140d650e8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4986;

    // 0x140d65110: mov rsi, rdi
    rsi = v5632;

    // 0x140d65113: lea r15, [rdx + rdi]
    r15 = v5845;

    // 0x140d65124: lea r14, [rsi + rdx]
    r14 = v5845;

    // 0x140d65141: mov r15, rcx
    r15 = v5816;

    // 0x140d65165: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140d65169: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5776;

    // 0x140d65186: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4848;

    // 0x140d651b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5048;

    // 0x140d651b8: add rax, r15
    rax = v6057;

    // 0x140d651c8: mov r14, qword ptr [rbp - 0x58]
    r14 = v5614;

    // 0x140d651cc: imul rcx, r14
    rcx = t179;

    // 0x140d651d0: add rcx, rax
    rcx = t180;

    // 0x140d651dd: sub rax, rcx
    rax = t181;

    // 0x140d651e0: mov r15, qword ptr [rbp - 0x60]
    r15 = v4152;

    // 0x140d651e4: imul rax, r15
    rax = t182;

    // 0x140d651e8: add rax, rcx
    rax = t183;

    // 0x140d651f5: sub rcx, rax
    rcx = t184;

    // 0x140d651f8: mov r10, qword ptr [rbp - 0x70]
    r10 = v4465;

    // 0x140d65200: add rcx, rax
    rcx = v6128;

    // 0x140d6520d: sub rax, rcx
    rax = t185;

    // 0x140d65210: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4429;

    // 0x140d65218: add rax, rcx
    rax = v6152;

    // 0x140d65223: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4973;

    // 0x140d6522a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4947;

    // 0x140d65243: add rcx, rax
    rcx = v6199;

    // 0x140d65253: imul rax, r14
    rax = t186;

    // 0x140d65257: add rax, rcx
    rax = t187;

    // 0x140d65264: sub rcx, rax
    rcx = t188;

    // 0x140d65267: imul rcx, r15
    rcx = t189;

    // 0x140d6526b: add rcx, rax
    rcx = t190;

    // 0x140d65278: sub rax, rcx
    rax = t191;

    // 0x140d6527f: add rax, rcx
    rax = v6259;

    // 0x140d6528c: sub rcx, rax
    rcx = t192;

    // 0x140d65299: add rsi, rax
    rsi = t193;

    // 0x140d652a0: add rsi, rcx
    rsi = v6301;

    // 0x140d652ab: add r9, rbx
    r9 = t194;

    // 0x140d652b8: add rax, r9
    rax = t195;

    // 0x140d652c5: imul rcx, r14
    rcx = t196;

    // 0x140d652c9: add rax, rcx
    rax = t197;

    // 0x140d652cc: imul rax, r15
    rax = t198;

    // 0x140d652d0: sub rcx, rax
    rcx = t199;

    // 0x140d652dd: add rsi, rcx
    rsi = t200;

    // 0x140d652e4: sub rcx, rsi
    rcx = v6368;

    // 0x140d652f1: add r9, rcx
    r9 = t201;

    // 0x140d652fe: imul rcx, r14
    rcx = t202;

    // 0x140d65302: add rax, rcx
    rax = t203;

    // 0x140d65305: add rax, rsi
    rax = v6414;

    // 0x140d65312: add rcx, rax
    rcx = t204;

    // 0x140d65319: add rcx, r9
    rcx = v6432;

    // 0x140d6532e: mov rcx, qword ptr [rbp - 8]
    rcx = v4865;

    // 0x140d65335: imul rax, qword ptr [rbp - 0x38]
    rax = v6467;

    // 0x140d6533d: sub r8, rax
    r8 = t205;

    // 0x140d6534a: add rcx, r8
    rcx = t206;

    // 0x140d6534d: imul rcx, qword ptr [rbp - 0x30]
    rcx = t207;

    // 0x140d6535f: sub r8, rcx
    r8 = t208;

    // 0x140d65366: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5468;

    // 0x140d6536a: sub rsi, rax
    rsi = t209;

    // 0x140d6536d: sub rsi, rcx
    rsi = t210;

    // 0x140d65370: sub rsi, r8
    rsi = v6541;

    // 0x140d65373: mov r9, rsi
    r9 = v6549;

    // 0x140d65380: add rsi, r9
    rsi = t211;

    // 0x140d65386: add rax, rcx
    rax = t212;

    // 0x140d65389: add rax, r8
    rax = v6577;

    // 0x140d65396: add rcx, rax
    rcx = t213;

    // 0x140d6539d: add rcx, rsi
    rcx = v6595;

    // 0x140d653ce: add rdx, rsi
    rdx = v6638;

    // 0x140d653d1: imul rdx, r14
    rdx = t214;

    // 0x140d653d5: sub rsi, rdx
    rsi = t215;

    // 0x140d653e2: add rax, rsi
    rax = t216;

    // 0x140d653e5: imul rax, qword ptr [rbp - 0x10]
    rax = v6662;

    // 0x140d653ea: sub rsi, rax
    rsi = t217;

    // 0x140d653f7: add rcx, rsi
    rcx = t218;

    // 0x140d653fa: imul rcx, r15
    rcx = t219;

    // 0x140d653fe: sub rsi, rcx
    rsi = t220;

    // 0x140d6540b: add r9, rsi
    r9 = t221;

    // 0x140d65412: sub rsi, r9
    rsi = v6696;

    // 0x140d6541f: add rsi, r10
    rsi = t222;

    // 0x140d65426: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5795;

    // 0x140d6542a: add rdi, r11
    rdi = t223;

    // 0x140d6542d: add rdi, 0xa17c6
    rdi = t224;

    // 0x140d65434: add rdx, r8
    rdx = v6648;

    // 0x140d65437: add rdx, rax
    rdx = t225;

    // 0x140d6543a: add rdx, rcx
    rdx = t226;

    // 0x140d6543d: add rdx, r9
    rdx = v6774;

    // 0x140d65440: add rdx, rsi
    rdx = v6782;

    // 0x140d6544d: add rax, rdx
    rax = t227;

    // 0x140d65450: add rax, rdi
    rax = t228;

    // 0x140d6545a: pop rbp
    rbp = v2057;

    // 0x1404215bc: mov rsp, r12
    rsp = v5973;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5411;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v5764;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6021;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404215cc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x1403bb958: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142681c7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142681c8a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142681c9c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142681cae: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142681cc3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140d64782: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d64795: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x140d647a1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x140d647c9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb9fc14dc2825f20;

    // 0x140d647d0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2885;

    // 0x140d647e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4526579bd23f6a54;

    // 0x140d647f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4526579bd23f6a53;

    // 0x140d647fd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2929;

    // 0x140d64828: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2983;

    // 0x140d648be: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d648c5: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x140d64904: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d64913: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6491d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x11a12c;

    // 0x140d64949: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3430;

    // 0x140d64957: cmp r14, rax
    *(bytes<0>*)<sym> = 0x59d7a4a519bdb799;

    // 0x140d649cc: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t313;
    *(uint8_t*)0x7fff001fed7e = t314;
    *(uint8_t*)0x7fff001fed7d = t315;
    *(uint8_t*)0x7fff001fed7c = t316;
    *(uint8_t*)0x7fff001fed7b = t317;
    *(uint8_t*)0x7fff001fed7a = t318;
    *(uint8_t*)0x7fff001fed79 = t319;
    *(uint64_t*)0x7fff001fed78 = v3517;

    // 0x140d649f8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t320;
    *(uint8_t*)0x7fff001fee1e = t321;
    *(uint8_t*)0x7fff001fee1d = t322;
    *(uint8_t*)0x7fff001fee1c = t323;
    *(uint8_t*)0x7fff001fee1b = t324;
    *(uint8_t*)0x7fff001fee1a = t325;
    *(uint8_t*)0x7fff001fee19 = t326;
    *(uint64_t*)0x7fff001fee18 = v3628;

    // 0x140d64a06: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t327;
    *(uint8_t*)0x7fff001fed9e = t328;
    *(uint8_t*)0x7fff001fed9d = t329;
    *(uint8_t*)0x7fff001fed9c = t330;
    *(uint8_t*)0x7fff001fed9b = t331;
    *(uint8_t*)0x7fff001fed9a = t332;
    *(uint8_t*)0x7fff001fed99 = t333;
    *(uint64_t*)0x7fff001fed98 = v3573;

    // 0x140d64a63: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v3766;

    // 0x140d64a6a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3784;

    // 0x140d64aa8: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140d64b62: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3737;

    // 0x140d64b9d: and r10d, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x140d64ba3: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t342;
    *(uint8_t*)0x7fff001fedd6 = t343;
    *(uint8_t*)0x7fff001fedd5 = t344;
    *(uint8_t*)0x7fff001fedd4 = t345;
    *(uint8_t*)0x7fff001fedd3 = t346;
    *(uint8_t*)0x7fff001fedd2 = t347;
    *(uint8_t*)0x7fff001fedd1 = t348;
    *(uint64_t*)0x7fff001fedd0 = v4152;

    // 0x140d64bf7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v4109;

    // 0x140d64c82: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4429;

    // 0x140d64c8a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t356;
    *(uint8_t*)0x7fff001fedbe = t357;
    *(uint8_t*)0x7fff001fedbd = t358;
    *(uint8_t*)0x7fff001fedbc = t359;
    *(uint8_t*)0x7fff001fedbb = t360;
    *(uint8_t*)0x7fff001fedba = t361;
    *(uint8_t*)0x7fff001fedb9 = t362;
    *(uint64_t*)0x7fff001fedb8 = v4447;

    // 0x140d64c92: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4465;

    // 0x140d64c9c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4478;

    // 0x140d64cad: or qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = t370;

    // 0x140d64cbc: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4541;

    // 0x140d64cc6: movzx eax, cl
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x140d64d1e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4646;

    // 0x140d64dd1: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v4848;

    // 0x140d64ddf: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0xb7;
    *(uint8_t*)0x7fff001fee2e = 0x2f;
    *(uint8_t*)0x7fff001fee2d = 0x39;
    *(uint8_t*)0x7fff001fee2c = 0x36;
    *(uint8_t*)0x7fff001fee2b = 0xa2;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0x82;
    *(uint64_t*)0x7fff001fee28 = v4865;

    // 0x140d64e1f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xdb;
    *(uint8_t*)0x7fff001fee1e = 0x1d;
    *(uint8_t*)0x7fff001fee1d = 0x63;
    *(uint8_t*)0x7fff001fee1c = 0x81;
    *(uint8_t*)0x7fff001fee1b = 0xd7;
    *(uint8_t*)0x7fff001fee1a = 0x70;
    *(uint8_t*)0x7fff001fee19 = 0x10;
    *(uint64_t*)0x7fff001fee18 = v4947;

    // 0x140d64e27: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t380;
    *(uint8_t*)0x7fff001fedb6 = t381;
    *(uint8_t*)0x7fff001fedb5 = t382;
    *(uint8_t*)0x7fff001fedb4 = t383;
    *(uint8_t*)0x7fff001fedb3 = t384;
    *(uint8_t*)0x7fff001fedb2 = t385;
    *(uint8_t*)0x7fff001fedb1 = t386;
    *(uint64_t*)0x7fff001fedb0 = v4960;

    // 0x140d64e32: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4973;

    // 0x140d64e40: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xab;
    *(uint8_t*)0x7fff001fedae = 0x5c;
    *(uint8_t*)0x7fff001fedad = 0x2c;
    *(uint8_t*)0x7fff001fedac = 0x47;
    *(uint8_t*)0x7fff001fedab = 0xde;
    *(uint8_t*)0x7fff001fedaa = 0x2;
    *(uint8_t*)0x7fff001feda9 = 0xd2;
    *(uint64_t*)0x7fff001feda8 = v4986;

    // 0x140d64e59: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v5001;

    // 0x140d64e71: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4dd3408fb3e5e22d;

    // 0x140d64e7f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5048;

    // 0x140d64e97: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x59d7a4a519bdb79a;

    // 0x140d64e9f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5091;

    // 0x140d64eb4: cmp qword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = v4447;

    // 0x140d64ebe: movzx ecx, dl
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x140d64ec5: and edi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x140d64ec7: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v5147;

    // 0x140d64fd2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t397;
    *(uint8_t*)0x7fff001fee16 = t398;
    *(uint8_t*)0x7fff001fee15 = t399;
    *(uint8_t*)0x7fff001fee14 = t400;
    *(uint8_t*)0x7fff001fee13 = t401;
    *(uint8_t*)0x7fff001fee12 = t402;
    *(uint8_t*)0x7fff001fee11 = t403;
    *(uint64_t*)0x7fff001fee10 = v5468;

    // 0x140d6504f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t404;
    *(uint8_t*)0x7fff001fedde = t405;
    *(uint8_t*)0x7fff001feddd = t406;
    *(uint8_t*)0x7fff001feddc = t407;
    *(uint8_t*)0x7fff001feddb = t408;
    *(uint8_t*)0x7fff001fedda = t409;
    *(uint8_t*)0x7fff001fedd9 = t410;
    *(uint64_t*)0x7fff001fedd8 = v5614;

    // 0x140d650d8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v5776;

    // 0x140d650df: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t418;
    *(uint8_t*)0x7fff001fede6 = t419;
    *(uint8_t*)0x7fff001fede5 = t420;
    *(uint8_t*)0x7fff001fede4 = t421;
    *(uint8_t*)0x7fff001fede3 = t422;
    *(uint8_t*)0x7fff001fede2 = t423;
    *(uint8_t*)0x7fff001fede1 = t424;
    *(uint64_t*)0x7fff001fede0 = v5795;

    // 0x140d65132: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6513b: cmp r14, 8
    *(bytes<0>*)<sym> = 0xef0169628;

    // 0x140d65162: cmp rdx, r12
    *(bytes<0>*)<sym> = 0xef0000000;

    // 0x140d6516d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t425;
    *(uint8_t*)0x7fff001fee46 = t426;
    *(uint8_t*)0x7fff001fee45 = t427;
    *(uint8_t*)0x7fff001fee44 = t428;
    *(uint8_t*)0x7fff001fee43 = t429;
    *(uint8_t*)0x7fff001fee42 = t430;
    *(uint8_t*)0x7fff001fee41 = t431;
    *(uint64_t*)0x7fff001fee40 = v5975;

    // 0x140d65171: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v5411;

    // 0x140d65176: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t439;
    *(uint8_t*)0x7fff001feeee = t440;
    *(uint8_t*)0x7fff001feeed = t441;
    *(uint8_t*)0x7fff001feeec = t442;
    *(uint8_t*)0x7fff001feeeb = t443;
    *(uint8_t*)0x7fff001feeea = t444;
    *(uint8_t*)0x7fff001feee9 = t445;
    *(uint64_t*)0x7fff001feee8 = v5608;

    // 0x140d6517e: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t446;
    *(uint8_t*)0x7fff001fef36 = t447;
    *(uint8_t*)0x7fff001fef35 = t448;
    *(uint8_t*)0x7fff001fef34 = t449;
    *(uint8_t*)0x7fff001fef33 = t450;
    *(uint8_t*)0x7fff001fef32 = t451;
    *(uint8_t*)0x7fff001fef31 = t452;
    *(uint64_t*)0x7fff001fef30 = v5764;

    // 0x140d6518d: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
    *(uint64_t*)0x7fff001fef60 = v6021;

    // 0x140d6521b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v6176;

    // 0x140d652a3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t467;
    *(uint8_t*)0x7fff001fefe6 = t468;
    *(uint8_t*)0x7fff001fefe5 = t469;
    *(uint8_t*)0x7fff001fefe4 = t470;
    *(uint8_t*)0x7fff001fefe3 = t471;
    *(uint8_t*)0x7fff001fefe2 = t472;
    *(uint8_t*)0x7fff001fefe1 = t473;
    *(uint64_t*)0x7fff001fefe0 = v6313;

    // 0x140d6531c: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v6444;

    // 0x140d653a0: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t481;
    *(uint8_t*)0x7fff001feff6 = t482;
    *(uint8_t*)0x7fff001feff5 = t483;
    *(uint8_t*)0x7fff001feff4 = t484;
    *(uint8_t*)0x7fff001feff3 = t485;
    *(uint8_t*)0x7fff001feff2 = t486;
    *(uint8_t*)0x7fff001feff1 = t487;
    *(uint64_t*)0x7fff001feff0 = v6607;

    // 0x1404215bf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1404215c4;

    // 0x1404215cc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1404215d0;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t488;
    *(uint8_t*)0x515a08d09627a36c = t488;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t489;
    *(uint8_t*)0x515a08d09627a36c = t489;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t490;
    *(uint8_t*)0x515a08d09627a36c = t490;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t491;
    *(uint8_t*)0x515a08d09627a36c = t491;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t492;
    *(uint8_t*)0x515a08d09627a36c = t492;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t493;
    *(uint8_t*)0x515a08d09627a36c = t493;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t508;
    *(uint8_t*)0x515a08d09627a36c = t508;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t509;
    *(uint8_t*)0x515a08d09627a36c = t509;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t510;
    *(uint8_t*)0x515a08d09627a36c = t510;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t511;
    *(uint8_t*)0x515a08d09627a36c = t511;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t512;
    *(uint8_t*)0x515a08d09627a36c = t512;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t513;
    *(uint8_t*)0x515a08d09627a36c = t513;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t514;
    *(uint8_t*)0x515a08d09627a36c = t514;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t515;
    *(uint8_t*)0x515a08d09627a36c = t515;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t516;
    *(uint8_t*)0x515a08d09627a36c = t516;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t517;
    *(uint8_t*)0x515a08d09627a36c = t517;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t518;
    *(uint8_t*)0x515a08d09627a36c = t518;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t519;
    *(uint8_t*)0x515a08d09627a36c = t519;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t520;
    *(uint8_t*)0x515a08d09627a36c = t520;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t521;
    *(uint8_t*)0x515a08d09627a36c = t521;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t522;
    *(uint8_t*)0x515a08d09627a36c = t522;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t523;
    *(uint8_t*)0x515a08d09627a36c = t523;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t524;
    *(uint8_t*)0x515a08d09627a36c = t524;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t525;
    *(uint8_t*)0x515a08d09627a36c = t525;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t526;
    *(uint8_t*)0x515a08d09627a36c = t526;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t527;
    *(uint8_t*)0x515a08d09627a36c = t527;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t528;
    *(uint8_t*)0x515a08d09627a36c = t528;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t529;
    *(uint8_t*)0x515a08d09627a36c = t529;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t530;
    *(uint8_t*)0x515a08d09627a36c = t530;
```
