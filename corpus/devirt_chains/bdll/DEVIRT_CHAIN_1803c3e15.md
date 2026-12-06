# Devirtualized pseudocode — chain bdll_1803c3e15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3e15` |
| seed | `0x7f50d437ab1afa1e` |
| insns_emulated | `3472` |
| expected_insns | `742` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab259` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 758 |
| raw mem_writes | 6433 |
| stmts after lifting | 2081 |
| constant-only writes before fold | 1075 |
| constant-only writes after fold  | 1075 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x28
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab25b
```

## CSE common sub-expressions

```
    t1 = (v2850 + v2844)
    t2 = -(v2857)
    t3 = (v2859 + v2782)
    t4 = (v2867 + 0xffffffffffffff58)
    t5 = (v2877 + v2869)
    t6 = (v2844 + v2950)
    t7 = (v2969 * v3318)
    t8 = (v3044 + v3320)
    t9 = (v3320 - v3348)
   t10 = (v3044 - v3078)
   t11 = (v3401 + v3394)
   t12 = (v3417 + v3409)
   t13 = (v3628 ^ v3624)
   t14 = (v3630 * v3624)
   t15 = (v3641 >> 0x3c)
   t16 = (v3650 >> 0x20)
   t17 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t18 = (v3659 ^ v3637)
   t19 = (v3675 ^ v3673)
   t20 = (v3677 * v3673)
   t21 = (v3688 >> 0x3c)
   t22 = (v3697 >> 0x20)
   t23 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t24 = (v3666 * v3624)
   t25 = (v3706 ^ v3684)
   t26 = (v3717 * v3673)
   t27 = (v3724 ^ v3713)
   t28 = (v3748 ^ v3735)
   t29 = (v3750 * v3735)
   t30 = (v3761 >> 0x3c)
   t31 = (v3770 >> 0x20)
   t32 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t33 = (v3786 + v3728)
   t34 = (v3779 ^ v3757)
   t35 = (v3796 * v3735)
   t36 = (v3803 ^ v3713)
   t37 = (v3814 ^ v3807)
   t38 = (v3825 ^ v3823)
   t39 = (v3827 * v3823)
   t40 = (v3838 >> 0x3c)
   t41 = (v3847 >> 0x20)
   t42 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t43 = (v3856 ^ v3834)
   t44 = (v3863 * v3823)
   t45 = (v3870 ^ v3713)
   t46 = (v3881 ^ v3874)
   t47 = (v3883 | v3816)
   t48 = concat(0x0, ((v3917 == 1) ? 0x1 : 0x0))
   t49 = (v3626 ^ v3921)
   t50 = (v3923 * v3921)
   t51 = (v3934 >> 0x3c)
   t52 = (v3943 >> 0x20)
   t53 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t54 = (v3952 ^ v3930)
   t55 = (v3959 * v3921)
   t56 = (v3966 ^ v3713)
   t57 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4044)
   t59 = (v3788 * v4052)
   t60 = (v4214 - v4210)
   t61 = (v4224 + v4210)
   t62 = (v4400 - v4392)
   t63 = (v4410 + v4402)
   t64 = (v4428 ^ v4424)
   t65 = (v4430 * v4424)
   t66 = (v4441 >> 0x3c)
   t67 = (v4450 >> 0x20)
   t68 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t69 = (v4459 ^ v4437)
   t70 = (v4474 * v4424)
   t71 = (v4487 ^ v4485)
   t72 = (v4491 * v4485)
   t73 = (v4502 >> 0x3c)
   t74 = (v4511 >> 0x20)
   t75 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t76 = (v4520 ^ v4498)
   t77 = (v4527 * v4485)
   t78 = (v4481 ^ v4534)
   t79 = (v4545 ^ v4538)
   t80 = (v4554 ^ v3673)
   t81 = (v4556 * v3673)
   t82 = (v4567 >> 0x3c)
   t83 = (v4576 >> 0x20)
   t84 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t85 = (v4585 ^ v4563)
   t86 = (v4592 * v3673)
   t87 = (v4599 ^ v4534)
   t88 = (v4610 ^ v4603)
   t89 = (v4632 - v4466)
   t90 = (v4612 | v4547)
   t91 = concat(extract<63:8>(v4655), ((v4666 == 1) ? 0x1 : 0x0))
   t92 = (v4672 ^ v4670)
   t93 = (v4674 * v4670)
   t94 = (v4685 >> 0x3c)
   t95 = (v4694 >> 0x20)
   t96 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t97 = concat(extract<63:8>(v4655), (((v4666 == 1) ? 0x1 : 0x0) & 0x1))
   t98 = (v4703 ^ v4681)
   t99 = (v4734 * v4670)
  t100 = (v4741 ^ v4534)
  t101 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
  t102 = (v4775 ^ v4773)
  t103 = (v4777 * v4773)
  t104 = (v4788 >> 0x3c)
  t105 = (v4797 >> 0x20)
  t106 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
  t107 = zext<?>(v4814)
  t108 = zext<?>(v4817)
  t109 = (v4806 ^ v4784)
  t110 = (v4838 * v4773)
  t111 = (v4845 ^ v4534)
  t112 = (v4849 - v4466)
  t113 = (v4867 - v4659)
  t114 = (v4936 + v4886)
  t115 = (v5104 * v4825)
  t116 = (v4659 + v5106)
  t117 = (v5132 + v4466)
  t118 = (v5153 - v5134)
  t119 = (v5335 * v5337)
  t120 = (v5343 + v5339)
  t121 = (v5339 - v5355)
  t122 = (v5378 + v5370)
  t123 = (v5413 + v5405)
  t124 = (v5405 - v5425)
  t125 = (v5448 + v5440)
  t126 = (v5450 * v5458)
  t127 = (v5458 | v5423)
  t128 = (v5522 * v5337)
  t129 = (v5528 | v5353)
  t130 = (v5530 | v5475)
  t131 = (v5555 * v2969)
  t132 = (v5562 - v3348)
  t133 = (v5720 - v4466)
  t134 = (v5722 - v4659)
  t135 = (v5730 - v5106)
  t136 = (v5756 + v5748)
  t137 = (v5766 + v2792)
  t138 = (v5784 + v5776)
  t139 = (v5440 - v5460)
  t140 = (v5853 + v5845)
  t141 = (v5877 + v5869)
  t142 = (v5546 * v5937)
  t143 = (v5962 - v5956)
  t144 = (v6026 - v6024)
  t145 = (v6028 * v5475)
  t146 = -(v6024)
  t147 = (v6024 + v6036)
  t148 = (v6042 - v6036)
  t149 = (v6089 * v2969)
  t150 = (v5925 + v3320)
  t151 = (v6091 + v6103)
  t152 = (v6095 - v6103)
  t153 = (v6133 * v5475)
  t154 = (v6123 + v6149)
  t155 = (v6141 - v6149)
  t156 = (v6208 * v5475)
  t157 = (v6226 - v6236)
  t158 = -(v6285)
  t159 = (v6309 * v6287)
  t160 = (v6316 + v6285)
  t161 = (v5524 + v2831)
  t162 = (v6417 + v5355)
  t163 = (v6433 + v5425)
  t164 = (v6441 + v5460)
  t165 = (v6473 + v6465)
  t166 = (v6475 + v5800)
  t167 = (v6707 * v6705)
  t168 = (v6713 >> 0x20)
  t169 = (v6722 >> 0x3c)
  t170 = (v6715 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
  t171 = (v6709 ^ v6731)
  t172 = (v6771 * v6705)
  t173 = (v6778 ^ v6545)
  t174 = (v6833 * v6782)
  t175 = (v6850 ^ v6835)
  t176 = zext<?>(v6861)
  t177 = (v6871 * v6782)
  t178 = (v6877 ^ v6873)
  t179 = (((v6905 | v6909) == 1) ? v6823 : v6895)
  t180 = (((~(v6926) & ~(v6930)) == 1) ? v6879 : v6922)
  t181 = (v6934 * v6782)
  t182 = (v6940 ^ v6545)
  t183 = (v6953 ^ v6936)
  t184 = (v6967 * v6782)
  t185 = (v6973 - v6969)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2247)
  t243 = extract<55:48>(v2247)
  t244 = extract<47:40>(v2247)
  t245 = extract<39:32>(v2247)
  t246 = extract<31:24>(v2247)
  t247 = extract<23:16>(v2247)
  t248 = extract<15:8>(v2247)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2805)
  t271 = extract<55:48>(v2805)
  t272 = extract<47:40>(v2805)
  t273 = extract<39:32>(v2805)
  t274 = extract<31:24>(v2805)
  t275 = extract<23:16>(v2805)
  t276 = extract<15:8>(v2805)
  t277 = extract<63:56>(v2818)
  t278 = extract<55:48>(v2818)
  t279 = extract<47:40>(v2818)
  t280 = extract<39:32>(v2818)
  t281 = extract<31:24>(v2818)
  t282 = extract<23:16>(v2818)
  t283 = extract<15:8>(v2818)
  t284 = extract<63:56>(v2969)
  t285 = extract<55:48>(v2969)
  t286 = extract<47:40>(v2969)
  t287 = extract<39:32>(v2969)
  t288 = extract<31:24>(v2969)
  t289 = extract<23:16>(v2969)
  t290 = extract<15:8>(v2969)
  t291 = extract<63:56>(v3003)
  t292 = extract<55:48>(v3003)
  t293 = extract<47:40>(v3003)
  t294 = extract<39:32>(v3003)
  t295 = extract<31:24>(v3003)
  t296 = extract<23:16>(v3003)
  t297 = extract<15:8>(v3003)
  t298 = extract<63:56>(v3016)
  t299 = extract<55:48>(v3016)
  t300 = extract<47:40>(v3016)
  t301 = extract<39:32>(v3016)
  t302 = extract<31:24>(v3016)
  t303 = extract<23:16>(v3016)
  t304 = extract<15:8>(v3016)
  t305 = extract<63:56>(v3031)
  t306 = extract<55:48>(v3031)
  t307 = extract<47:40>(v3031)
  t308 = extract<39:32>(v3031)
  t309 = extract<31:24>(v3031)
  t310 = extract<23:16>(v3031)
  t311 = extract<15:8>(v3031)
  t312 = extract<63:56>(v3320)
  t313 = extract<55:48>(v3320)
  t314 = extract<47:40>(v3320)
  t315 = extract<39:32>(v3320)
  t316 = extract<31:24>(v3320)
  t317 = extract<23:16>(v3320)
  t318 = extract<15:8>(v3320)
  t319 = extract<63:56>(v3044)
  t320 = extract<55:48>(v3044)
  t321 = extract<47:40>(v3044)
  t322 = extract<39:32>(v3044)
  t323 = extract<31:24>(v3044)
  t324 = extract<23:16>(v3044)
  t325 = extract<15:8>(v3044)
  t326 = extract<63:56>(v3348)
  t327 = extract<55:48>(v3348)
  t328 = extract<47:40>(v3348)
  t329 = extract<39:32>(v3348)
  t330 = extract<31:24>(v3348)
  t331 = extract<23:16>(v3348)
  t332 = extract<15:8>(v3348)
  t333 = extract<63:56>(v3373)
  t334 = extract<55:48>(v3373)
  t335 = extract<47:40>(v3373)
  t336 = extract<39:32>(v3373)
  t337 = extract<31:24>(v3373)
  t338 = extract<23:16>(v3373)
  t339 = extract<15:8>(v3373)
  t340 = (v3970 - v3977)
  t341 = (extract<31:0>(v3994) & extract<31:0>(v3919))
  t342 = extract<63:56>(v4045)
  t343 = extract<55:48>(v4045)
  t344 = extract<47:40>(v4045)
  t345 = extract<39:32>(v4045)
  t346 = extract<31:24>(v4044)
  t347 = extract<23:16>(v4044)
  t348 = extract<15:8>(v4044)
  t349 = (v4745 - v4752)
  t350 = (((v4666 == 1) ? 0x1 : 0x0) & 0x1)
  t351 = zext<?>(v4813)
  t352 = (extract<31:0>(v4771) & v4814)
  t353 = extract<63:56>(v4818)
  t354 = extract<55:48>(v4818)
  t355 = extract<47:40>(v4818)
  t356 = extract<39:32>(v4818)
  t357 = extract<31:24>(v4817)
  t358 = extract<23:16>(v4817)
  t359 = extract<15:8>(v4817)
  t360 = extract<63:56>(v4466)
  t361 = extract<55:48>(v4466)
  t362 = extract<47:40>(v4466)
  t363 = extract<39:32>(v4466)
  t364 = extract<31:24>(v4466)
  t365 = extract<23:16>(v4466)
  t366 = extract<15:8>(v4466)
  t367 = extract<63:56>(v4659)
  t368 = extract<55:48>(v4659)
  t369 = extract<47:40>(v4659)
  t370 = extract<39:32>(v4659)
  t371 = extract<31:24>(v4659)
  t372 = extract<23:16>(v4659)
  t373 = extract<15:8>(v4659)
  t374 = extract<63:56>(v5106)
  t375 = extract<55:48>(v5106)
  t376 = extract<47:40>(v5106)
  t377 = extract<39:32>(v5106)
  t378 = extract<31:24>(v5106)
  t379 = extract<23:16>(v5106)
  t380 = extract<15:8>(v5106)
  t381 = extract<63:56>(v5134)
  t382 = extract<55:48>(v5134)
  t383 = extract<47:40>(v5134)
  t384 = extract<39:32>(v5134)
  t385 = extract<31:24>(v5134)
  t386 = extract<23:16>(v5134)
  t387 = extract<15:8>(v5134)
  t388 = extract<63:56>(v5355)
  t389 = extract<55:48>(v5355)
  t390 = extract<47:40>(v5355)
  t391 = extract<39:32>(v5355)
  t392 = extract<31:24>(v5355)
  t393 = extract<23:16>(v5355)
  t394 = extract<15:8>(v5355)
  t395 = extract<63:56>(v5425)
  t396 = extract<55:48>(v5425)
  t397 = extract<47:40>(v5425)
  t398 = extract<39:32>(v5425)
  t399 = extract<31:24>(v5425)
  t400 = extract<23:16>(v5425)
  t401 = extract<15:8>(v5425)
  t402 = extract<63:56>(v5460)
  t403 = extract<55:48>(v5460)
  t404 = extract<47:40>(v5460)
  t405 = extract<39:32>(v5460)
  t406 = extract<31:24>(v5460)
  t407 = extract<23:16>(v5460)
  t408 = extract<15:8>(v5460)
  t409 = extract<63:56>(v5800)
  t410 = extract<55:48>(v5800)
  t411 = extract<47:40>(v5800)
  t412 = extract<39:32>(v5800)
  t413 = extract<31:24>(v5800)
  t414 = extract<23:16>(v5800)
  t415 = extract<15:8>(v5800)
  t416 = extract<63:56>(v5937)
  t417 = extract<55:48>(v5937)
  t418 = extract<47:40>(v5937)
  t419 = extract<39:32>(v5937)
  t420 = extract<31:24>(v5937)
  t421 = extract<23:16>(v5937)
  t422 = extract<15:8>(v5937)
  t423 = extract<63:56>(v6000)
  t424 = extract<55:48>(v6000)
  t425 = extract<47:40>(v6000)
  t426 = extract<39:32>(v6000)
  t427 = extract<31:24>(v6000)
  t428 = extract<23:16>(v6000)
  t429 = extract<15:8>(v6000)
  t430 = extract<63:56>(v5990)
  t431 = extract<55:48>(v5990)
  t432 = extract<47:40>(v5990)
  t433 = extract<39:32>(v5990)
  t434 = extract<31:24>(v5990)
  t435 = extract<23:16>(v5990)
  t436 = extract<15:8>(v5990)
  t437 = extract<63:56>(v6070)
  t438 = extract<55:48>(v6070)
  t439 = extract<47:40>(v6070)
  t440 = extract<39:32>(v6070)
  t441 = extract<31:24>(v6070)
  t442 = extract<23:16>(v6070)
  t443 = extract<15:8>(v6070)
  t444 = extract<63:56>(v6173)
  t445 = extract<55:48>(v6173)
  t446 = extract<47:40>(v6173)
  t447 = extract<39:32>(v6173)
  t448 = extract<31:24>(v6173)
  t449 = extract<23:16>(v6173)
  t450 = extract<15:8>(v6173)
  t451 = extract<63:56>(v6260)
  t452 = extract<55:48>(v6260)
  t453 = extract<47:40>(v6260)
  t454 = extract<39:32>(v6260)
  t455 = extract<31:24>(v6260)
  t456 = extract<23:16>(v6260)
  t457 = extract<15:8>(v6260)
  t458 = extract<63:56>(v6320)
  t459 = extract<55:48>(v6320)
  t460 = extract<47:40>(v6320)
  t461 = extract<39:32>(v6320)
  t462 = extract<31:24>(v6320)
  t463 = extract<23:16>(v6320)
  t464 = extract<15:8>(v6320)
  t465 = extract<63:56>(v6539)
  t466 = extract<55:48>(v6539)
  t467 = extract<47:40>(v6539)
  t468 = extract<39:32>(v6539)
  t469 = extract<31:24>(v6539)
  t470 = extract<23:16>(v6539)
  t471 = extract<15:8>(v6539)
  t472 = extract<63:56>(v6543)
  t473 = extract<55:48>(v6543)
  t474 = extract<47:40>(v6543)
  t475 = extract<39:32>(v6543)
  t476 = extract<31:24>(v6543)
  t477 = extract<23:16>(v6543)
  t478 = extract<15:8>(v6543)
  t479 = extract<63:56>(v6563)
  t480 = extract<55:48>(v6563)
  t481 = extract<47:40>(v6563)
  t482 = extract<39:32>(v6563)
  t483 = extract<31:24>(v6563)
  t484 = extract<23:16>(v6563)
  t485 = extract<15:8>(v6563)
  t486 = extract<63:56>(v6559)
  t487 = extract<55:48>(v6559)
  t488 = extract<47:40>(v6559)
  t489 = extract<39:32>(v6559)
  t490 = extract<31:24>(v6559)
  t491 = extract<23:16>(v6559)
  t492 = extract<15:8>(v6559)
  t493 = extract<63:56>(v6517)
  t494 = extract<55:48>(v6517)
  t495 = extract<47:40>(v6517)
  t496 = extract<39:32>(v6517)
  t497 = extract<31:24>(v6517)
  t498 = extract<23:16>(v6517)
  t499 = extract<15:8>(v6517)
  t500 = extract<63:56>(v6573)
  t501 = extract<55:48>(v6573)
  t502 = extract<47:40>(v6573)
  t503 = extract<39:32>(v6573)
  t504 = extract<31:24>(v6573)
  t505 = extract<23:16>(v6573)
  t506 = extract<15:8>(v6573)
  t507 = extract<63:56>(v6551)
  t508 = extract<55:48>(v6551)
  t509 = extract<47:40>(v6551)
  t510 = extract<39:32>(v6551)
  t511 = extract<31:24>(v6551)
  t512 = extract<23:16>(v6551)
  t513 = extract<15:8>(v6551)
  t514 = extract<63:56>(v6701)
  t515 = extract<55:48>(v6701)
  t516 = extract<47:40>(v6701)
  t517 = extract<39:32>(v6701)
  t518 = extract<31:24>(v6701)
  t519 = extract<23:16>(v6701)
  t520 = extract<15:8>(v6701)
  t521 = extract<31:0>(v6852)
  t522 = -(v6823)
  t523 = extract<63:56>(v6823)
  t524 = extract<55:48>(v6823)
  t525 = extract<47:40>(v6823)
  t526 = extract<39:32>(v6823)
  t527 = extract<31:24>(v6823)
  t528 = extract<23:16>(v6823)
  t529 = extract<15:8>(v6823)
  t530 = -(v6888)
  t531 = extract<63:56>(v6545)
  t532 = extract<55:48>(v6545)
  t533 = extract<47:40>(v6545)
  t534 = extract<39:32>(v6545)
  t535 = extract<31:24>(v6545)
  t536 = extract<23:16>(v6545)
  t537 = extract<15:8>(v6545)
  t538 = extract<7:0>(v6969)
  t539 = (0x2 * extract<7:0>(v6969))
  t540 = (0x3 * extract<7:0>(v6969))
  t541 = (0x4 * extract<7:0>(v6969))
  t542 = (0x5 * extract<7:0>(v6969))
  t543 = (0x6 * extract<7:0>(v6969))
  t544 = (0x7 * extract<7:0>(v6969))
  t545 = (0x8 * extract<7:0>(v6969))
  t546 = (0x9 * extract<7:0>(v6969))
  t547 = (0xa * extract<7:0>(v6969))
  t548 = (0xb * extract<7:0>(v6969))
  t549 = (0xc * extract<7:0>(v6969))
  t550 = (0xd * extract<7:0>(v6969))
  t551 = (0xe * extract<7:0>(v6969))
  t552 = (0xf * extract<7:0>(v6969))
  t553 = (0x10 * extract<7:0>(v6969))
  t554 = (0x11 * extract<7:0>(v6969))
  t555 = (0x12 * extract<7:0>(v6969))
  t556 = (0x13 * extract<7:0>(v6969))
  t557 = (0x14 * extract<7:0>(v6969))
  t558 = (0x15 * extract<7:0>(v6969))
  t559 = (0x16 * extract<7:0>(v6969))
  t560 = (0x17 * extract<7:0>(v6969))
  t561 = (0x18 * extract<7:0>(v6969))
  t562 = (0x19 * extract<7:0>(v6969))
  t563 = (0x1a * extract<7:0>(v6969))
  t564 = (0x1b * extract<7:0>(v6969))
  t565 = (0x1c * extract<7:0>(v6969))
  t566 = (0x1d * extract<7:0>(v6969))
  t567 = (0x1e * extract<7:0>(v6969))
  t568 = (0x1f * extract<7:0>(v6969))
  t569 = (0x20 * extract<7:0>(v6969))
  t570 = (0x21 * extract<7:0>(v6969))
  t571 = (0x22 * extract<7:0>(v6969))
  t572 = (0x23 * extract<7:0>(v6969))
  t573 = (0x24 * extract<7:0>(v6969))
  t574 = (0x25 * extract<7:0>(v6969))
  t575 = (0x26 * extract<7:0>(v6969))
  t576 = (0x27 * extract<7:0>(v6969))
  t577 = (0x28 * extract<7:0>(v6969))
  t578 = (0x29 * extract<7:0>(v6969))
  t579 = (0x2a * extract<7:0>(v6969))
  t580 = (0x2b * extract<7:0>(v6969))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e0fc7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b486e4: mov rbp, rsp
    rbp = v2770;

    // 0x180b486ee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b486f9: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b48702: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b4870b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b48717: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180b4871f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b48734: lea rdx, [rax + rcx]
    rdx = t1;

    // 0x180b48738: neg rdx
    rdx = t2;

    // 0x180b4873b: lea rsi, [rdx + rbp]
    rsi = t3;

    // 0x180b4873f: add rsi, -0xa8
    rsi = t4;

    // 0x180b48750: add rdx, rsi
    rdx = t5;

    // 0x180b487a4: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x180b487bb: add rcx, rdi
    rcx = t6;

    // 0x180b487be: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b487cd: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b487d9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180b487e1: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180b487f0: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x180b487f8: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180b4881f: mov rdi, rax
    rdi = v3078;

    // 0x180b48836: add rcx, rdx
    rcx = v3070;

    // 0x180b48839: mov rdx, rbx
    rdx = v3029;

    // 0x180b4883c: mov rdi, rbx
    rdi = v3029;

    // 0x180b48876: imul rbx, r9
    rbx = v3154;

    // 0x180b488a0: sub r11, r10
    r11 = v2805;

    // 0x180b488a7: add r11, r10
    r11 = v3059;

    // 0x180b488c4: mov r9, rdx
    r9 = v3296;

    // 0x180b488d8: imul r14, rdx
    r14 = t7;

    // 0x180b488ea: lea rdx, [r15 + r14]
    rdx = t8;

    // 0x180b488ee: imul rdx, r9
    rdx = v3346;

    // 0x180b488f6: sub r14, rdx
    r14 = t9;

    // 0x180b48903: add r14, qword ptr [rdx + rcx]
    r14 = v3363;

    // 0x180b4891b: sub r15, rax
    r15 = t10;

    // 0x180b4891e: add r15, rcx
    r15 = t11;

    // 0x180b4892b: add rax, r15
    rax = t12;

    // 0x180b4894b: mov rcx, rdi
    rcx = v3114;

    // 0x180b4894e: mov r10, qword ptr [rbp - 0x10]
    r10 = v3046;

    // 0x180b48952: sub rcx, r10
    rcx = v3467;

    // 0x180b48990: imul rax, rsi
    rax = v3498;

    // 0x180b489aa: add rax, r10
    rax = v3536;

    // 0x180b489ad: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2923;

    // 0x180b489b1: imul r9, rbx
    r9 = v3548;

    // 0x180b489d6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2818;

    // 0x180b489da: mov rdi, rdx
    rdi = v3626;

    // 0x180b489dd: xor rdi, r11
    rdi = t13;

    // 0x180b489e0: imul rdi, r11
    rdi = t14;

    // 0x180b489e4: mov rcx, rdi
    rcx = v3637;

    // 0x180b489e7: shr rcx, 0x3c
    rcx = t15;

    // 0x180b489eb: mov r9, rdi
    r9 = v3637;

    // 0x180b489ee: shr r9, 0x20
    r9 = t16;

    // 0x180b489f2: shr r9, cl
    r9 = t17;

    // 0x180b489f5: xor r9, rdi
    r9 = t18;

    // 0x180b48a02: mov r15, rdx
    r15 = v3626;

    // 0x180b48a05: xor r15, rdi
    r15 = t19;

    // 0x180b48a08: imul r15, rdi
    r15 = t20;

    // 0x180b48a0c: mov rcx, r15
    rcx = v3684;

    // 0x180b48a0f: shr rcx, 0x3c
    rcx = t21;

    // 0x180b48a13: mov r14, r15
    r14 = v3684;

    // 0x180b48a16: shr r14, 0x20
    r14 = t22;

    // 0x180b48a1a: shr r14, cl
    r14 = t23;

    // 0x180b48a1d: imul r9, r11
    r9 = t24;

    // 0x180b48a21: xor r14, r15
    r14 = t25;

    // 0x180b48a24: imul r14, rdi
    r14 = t26;

    // 0x180b48a28: xor r14, r9
    r14 = t27;

    // 0x180b48a3c: mov r12, rdx
    r12 = v3626;

    // 0x180b48a3f: xor r12, r15
    r12 = t28;

    // 0x180b48a42: imul r12, r15
    r12 = t29;

    // 0x180b48a46: mov rcx, r12
    rcx = v3757;

    // 0x180b48a49: shr rcx, 0x3c
    rcx = t30;

    // 0x180b48a4d: mov r13, r12
    r13 = v3757;

    // 0x180b48a50: shr r13, 0x20
    r13 = t31;

    // 0x180b48a54: shr r13, cl
    r13 = t32;

    // 0x180b48a61: add r11, r14
    r11 = t33;

    // 0x180b48a64: xor r13, r12
    r13 = t34;

    // 0x180b48a67: imul r13, r15
    r13 = t35;

    // 0x180b48a6b: xor r13, r9
    r13 = t36;

    // 0x180b48a78: xor r15, r13
    r15 = t37;

    // 0x180b48a85: mov r12, rdx
    r12 = v3626;

    // 0x180b48a88: xor r12, r14
    r12 = t38;

    // 0x180b48a8b: imul r12, r14
    r12 = t39;

    // 0x180b48a8f: mov rcx, r12
    rcx = v3834;

    // 0x180b48a92: shr rcx, 0x3c
    rcx = t40;

    // 0x180b48a96: mov r13, r12
    r13 = v3834;

    // 0x180b48a99: shr r13, 0x20
    r13 = t41;

    // 0x180b48a9d: shr r13, cl
    r13 = t42;

    // 0x180b48aa0: xor r13, r12
    r13 = t43;

    // 0x180b48aa3: imul r13, r14
    r13 = t44;

    // 0x180b48aa7: xor r13, r9
    r13 = t45;

    // 0x180b48ab4: xor rcx, r13
    rcx = t46;

    // 0x180b48ac1: or rcx, r15
    rcx = t47;

    // 0x180b48ac4: sete al
    rax = t48;

    // 0x180b48ad1: xor rdx, r15
    rdx = t49;

    // 0x180b48ad4: imul rdx, r15
    rdx = t50;

    // 0x180b48ad8: mov rcx, rdx
    rcx = v3930;

    // 0x180b48adb: shr rcx, 0x3c
    rcx = t51;

    // 0x180b48adf: mov r13, rdx
    r13 = v3930;

    // 0x180b48ae2: shr r13, 0x20
    r13 = t52;

    // 0x180b48ae6: shr r13, cl
    r13 = t53;

    // 0x180b48ae9: xor r13, rdx
    r13 = t54;

    // 0x180b48aec: imul r13, r15
    r13 = t55;

    // 0x180b48af0: xor r13, r9
    r13 = t56;

    // 0x180b48b02: sete dl
    rdx = t57;

    // 0x180b48b21: mov r13, r14
    r13 = v4000;

    // 0x180b48b24: xor r13, r15
    r13 = v4004;

    // 0x180b48b2b: mov rcx, r13
    rcx = v4015;

    // 0x180b48b32: mov r12, r13
    r12 = v4015;

    // 0x180b48b3c: and edx, eax
    rdx = t58;

    // 0x180b48b3e: mov rax, rdx
    rax = v4045;

    // 0x180b48b59: mov r13, r14
    r13 = v4000;

    // 0x180b48b5c: xor r13, rdx
    r13 = v4076;

    // 0x180b48b63: mov rcx, r13
    rcx = v4087;

    // 0x180b48b6a: mov r15, r13
    r15 = v4087;

    // 0x180b48b88: mov r9, r14
    r9 = v4000;

    // 0x180b48b8b: xor r9, rdx
    r9 = v4134;

    // 0x180b48b92: mov rcx, r9
    rcx = v4145;

    // 0x180b48b99: mov r13, r9
    r13 = v4145;

    // 0x180b48bc7: imul r11, rax
    r11 = t59;

    // 0x180b48bd5: sub r13, r11
    r13 = t60;

    // 0x180b48bd8: imul r13, qword ptr [rbp - 8]
    r13 = v4216;

    // 0x180b48bed: mov r8, r14
    r8 = v4000;

    // 0x180b48bf0: xor r8, r9
    r8 = v4237;

    // 0x180b48bf7: mov rcx, r8
    rcx = v4248;

    // 0x180b48bfe: mov r12, r8
    r12 = v4248;

    // 0x180b48c41: xor r14, rsi
    r14 = v4336;

    // 0x180b48c48: mov rcx, r14
    rcx = v4345;

    // 0x180b48c4f: mov r10, r14
    r10 = v4345;

    // 0x180b48c63: add r13, r11
    r13 = t61;

    // 0x180b48c66: mov rcx, r10
    rcx = v4385;

    // 0x180b48c69: sub rcx, r13
    rcx = t62;

    // 0x180b48c76: add r8, rcx
    r8 = t63;

    // 0x180b48c87: mov rax, qword ptr [rbp - 0x30]
    rax = v3016;

    // 0x180b48c8b: mov r11, rax
    r11 = v4426;

    // 0x180b48c8e: xor r11, rsi
    r11 = t64;

    // 0x180b48c91: imul r11, rsi
    r11 = t65;

    // 0x180b48c95: mov rcx, r11
    rcx = v4437;

    // 0x180b48c98: shr rcx, 0x3c
    rcx = t66;

    // 0x180b48c9c: mov r9, r11
    r9 = v4437;

    // 0x180b48c9f: shr r9, 0x20
    r9 = t67;

    // 0x180b48ca3: shr r9, cl
    r9 = t68;

    // 0x180b48ca6: add r8, r13
    r8 = v4392;

    // 0x180b48ca9: xor r9, r11
    r9 = t69;

    // 0x180b48cac: imul r9, rsi
    r9 = t70;

    // 0x180b48cba: mov r14, rax
    r14 = v4426;

    // 0x180b48cbd: mov r13, rax
    r13 = v4426;

    // 0x180b48cc0: xor r14, r11
    r14 = t71;

    // 0x180b48cc3: imul r14, r11
    r14 = t72;

    // 0x180b48cc7: mov rcx, r14
    rcx = v4498;

    // 0x180b48cca: shr rcx, 0x3c
    rcx = t73;

    // 0x180b48cce: mov rsi, r14
    rsi = v4498;

    // 0x180b48cd1: shr rsi, 0x20
    rsi = t74;

    // 0x180b48cd5: shr rsi, cl
    rsi = t75;

    // 0x180b48cd8: xor rsi, r14
    rsi = t76;

    // 0x180b48cdb: imul rsi, r11
    rsi = t77;

    // 0x180b48cdf: xor r9, rsi
    r9 = t78;

    // 0x180b48cec: xor r11, r9
    r11 = t79;

    // 0x180b48cef: mov r9, rax
    r9 = v4426;

    // 0x180b48cf2: xor r9, rdi
    r9 = t80;

    // 0x180b48cf5: imul r9, rdi
    r9 = t81;

    // 0x180b48cf9: mov rcx, r9
    rcx = v4563;

    // 0x180b48cfc: shr rcx, 0x3c
    rcx = t82;

    // 0x180b48d00: mov r14, r9
    r14 = v4563;

    // 0x180b48d03: shr r14, 0x20
    r14 = t83;

    // 0x180b48d07: shr r14, cl
    r14 = t84;

    // 0x180b48d0a: xor r14, r9
    r14 = t85;

    // 0x180b48d0d: imul r14, rdi
    r14 = t86;

    // 0x180b48d11: xor r14, rsi
    r14 = t87;

    // 0x180b48d1e: xor rcx, r14
    rcx = t88;

    // 0x180b48d21: mov r15, qword ptr [rbp - 0x18]
    r15 = v2846;

    // 0x180b48d28: mov rax, rbx
    rax = v3581;

    // 0x180b48d38: sub r9, r8
    r9 = t89;

    // 0x180b48d46: imul r9, rdx
    r9 = v4634;

    // 0x180b48d4a: mov rdx, r9
    rdx = v4655;

    // 0x180b48d4d: or rcx, r11
    rcx = t90;

    // 0x180b48d50: sete r9b
    r9 = t91;

    // 0x180b48d5e: mov r11, r13
    r11 = v4489;

    // 0x180b48d61: xor r11, rdi
    r11 = t92;

    // 0x180b48d64: imul r11, rdi
    r11 = t93;

    // 0x180b48d68: mov rcx, r11
    rcx = v4681;

    // 0x180b48d6b: shr rcx, 0x3c
    rcx = t94;

    // 0x180b48d6f: mov r14, r11
    r14 = v4681;

    // 0x180b48d72: shr r14, 0x20
    r14 = t95;

    // 0x180b48d76: shr r14, cl
    r14 = t96;

    // 0x180b48d79: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3220;

    // 0x180b48d7d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3258;

    // 0x180b48d81: mov r12, qword ptr [rbp - 0x40]
    r12 = v3201;

    // 0x180b48d89: and r9b, al
    r9 = t97;

    // 0x180b48d8c: xor r14, r11
    r14 = t98;

    // 0x180b48d8f: imul r14, rdi
    r14 = t99;

    // 0x180b48d93: xor r14, rsi
    r14 = t100;

    // 0x180b48da5: sete al
    rax = t101;

    // 0x180b48da8: mov rbx, rax
    rbx = v4769;

    // 0x180b48db5: mov rax, r13
    rax = v4489;

    // 0x180b48db8: xor rax, r11
    rax = t102;

    // 0x180b48dbb: imul rax, r11
    rax = t103;

    // 0x180b48dbf: mov rcx, rax
    rcx = v4784;

    // 0x180b48dc2: shr rcx, 0x3c
    rcx = t104;

    // 0x180b48dc6: mov rdi, rax
    rdi = v4784;

    // 0x180b48dc9: shr rdi, 0x20
    rdi = t105;

    // 0x180b48dcd: shr rdi, cl
    rdi = t106;

    // 0x180b48dd0: movzx ecx, r9b
    rcx = t107;

    // 0x180b48dd4: and ebx, ecx
    rbx = t108;

    // 0x180b48dd6: mov r12, rbx
    r12 = v4818;

    // 0x180b48de0: xor rdi, rax
    rdi = t109;

    // 0x180b48de3: imul rdi, r11
    rdi = t110;

    // 0x180b48de7: xor rdi, rsi
    rdi = t111;

    // 0x180b48df1: sub rdi, r8
    rdi = t112;

    // 0x180b48dfb: sub rdi, rdx
    rdi = t113;

    // 0x180b48e08: mov r11, qword ptr [rbp - 0x10]
    r11 = v3046;

    // 0x180b48e0c: mov r9, r11
    r9 = v4896;

    // 0x180b48e0f: xor r9, rax
    r9 = v4894;

    // 0x180b48e16: mov rcx, r9
    rcx = v4907;

    // 0x180b48e1d: mov rsi, r9
    rsi = v4907;

    // 0x180b48e31: add rbx, rdi
    rbx = t114;

    // 0x180b48e45: mov rdi, r11
    rdi = v4896;

    // 0x180b48e48: xor rdi, rax
    rdi = v4957;

    // 0x180b48e4f: mov rcx, rdi
    rcx = v4968;

    // 0x180b48e56: mov r14, rdi
    r14 = v4968;

    // 0x180b48e81: mov rdi, r11
    rdi = v4896;

    // 0x180b48e84: mov r13, r11
    r13 = v4896;

    // 0x180b48e87: xor rdi, rsi
    rdi = v5024;

    // 0x180b48e8e: mov rcx, rdi
    rcx = v5037;

    // 0x180b48e95: mov r9, rdi
    r9 = v5037;

    // 0x180b48eba: mov rsi, rbx
    rsi = v4938;

    // 0x180b48ebd: imul rsi, r12
    rsi = t115;

    // 0x180b48ec8: mov r11, qword ptr [rbp - 0x28]
    r11 = v2904;

    // 0x180b48ecf: lea rdi, [rdx + rsi]
    rdi = t116;

    // 0x180b48ed3: add rdi, r8
    rdi = t117;

    // 0x180b48ee4: sub rsi, rdi
    rsi = t118;

    // 0x180b48f06: mov rdi, r13
    rdi = v5028;

    // 0x180b48f09: mov r8, r13
    r8 = v5028;

    // 0x180b48f0c: xor rdi, rsi
    rdi = v5200;

    // 0x180b48f13: mov rcx, rdi
    rcx = v5213;

    // 0x180b48f1a: mov r9, rdi
    r9 = v5213;

    // 0x180b48f45: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3427;

    // 0x180b48f50: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3587;

    // 0x180b48f54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3890;

    // 0x180b48f7e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4045;

    // 0x180b48f85: imul rax, r9
    rax = t119;

    // 0x180b48f93: add rcx, rax
    rcx = t120;

    // 0x180b48f96: mov rsi, qword ptr [rbp - 8]
    rsi = v3300;

    // 0x180b48f9a: imul rcx, rsi
    rcx = v5345;

    // 0x180b48fa2: sub rax, rcx
    rax = t121;

    // 0x180b48faf: add rcx, rax
    rcx = t122;

    // 0x180b48fb2: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4318;

    // 0x180b48fc1: sub rax, rcx
    rax = v5370;

    // 0x180b48fce: add rdx, rax
    rdx = t123;

    // 0x180b48fd1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4642;

    // 0x180b48fd8: imul rdx, rcx
    rdx = v5415;

    // 0x180b48fe3: sub rax, rdx
    rax = t124;

    // 0x180b48ff0: add r12, rax
    r12 = t125;

    // 0x180b48ff3: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4818;

    // 0x180b48ffa: imul r12, r13
    r12 = t126;

    // 0x180b49005: or r13, rcx
    r13 = t127;

    // 0x180b49012: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2831;

    // 0x180b49029: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2846;

    // 0x180b4903f: imul r14, r9
    r14 = t128;

    // 0x180b49043: mov rdx, r9
    rdx = v5337;

    // 0x180b49046: or rdx, rsi
    rdx = t129;

    // 0x180b49049: mov r9, rsi
    r9 = v5353;

    // 0x180b4904c: or rdx, r13
    rdx = t130;

    // 0x180b4904f: or rdx, r15
    rdx = v5539;

    // 0x180b4905f: imul rsi, qword ptr [rbp - 0x88]
    rsi = t131;

    // 0x180b49067: sub rsi, qword ptr [rbp - 0x80]
    rsi = t132;

    // 0x180b49079: or rsi, r15
    rsi = v5388;

    // 0x180b49080: or r15, r9
    r15 = v5537;

    // 0x180b49083: mov r10, r8
    r10 = v5204;

    // 0x180b49098: add rcx, r8
    rcx = v5204;

    // 0x180b490b0: xor r10, r9
    r10 = v5664;

    // 0x180b490b7: mov rcx, r10
    rcx = v5673;

    // 0x180b490be: mov r8, r10
    r8 = v5673;

    // 0x180b490d3: mov rcx, r8
    rcx = v5713;

    // 0x180b490d6: sub rcx, qword ptr [rbp - 0xd0]
    rcx = t133;

    // 0x180b490dd: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t134;

    // 0x180b490e4: sub rcx, qword ptr [rbp - 0x40]
    rcx = t135;

    // 0x180b490e8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5176;

    // 0x180b490ec: sub rcx, r10
    rcx = v5738;

    // 0x180b490f9: add r9, rcx
    r9 = t136;

    // 0x180b490fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5134;

    // 0x180b49100: add rcx, qword ptr [rbp - 0xa0]
    rcx = t137;

    // 0x180b49107: add rcx, r10
    rcx = v5768;

    // 0x180b49114: add r10, rcx
    r10 = t138;

    // 0x180b49117: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5317;

    // 0x180b49122: add r10, r9
    r10 = v5786;

    // 0x180b4912c: sub r8, r11
    r8 = v5819;

    // 0x180b4913c: sub rax, r12
    rax = t139;

    // 0x180b49149: add r9, rax
    r9 = t140;

    // 0x180b4914c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5163;

    // 0x180b49154: sub rax, r9
    rax = v5845;

    // 0x180b49161: add r12, rax
    r12 = t141;

    // 0x180b49164: mov r8, rcx
    r8 = v5794;

    // 0x180b49173: or r8, rdi
    r8 = v5863;

    // 0x180b4918a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x180b4918e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5298;

    // 0x180b49192: sub rcx, rdi
    rcx = v5933;

    // 0x180b49199: imul rdx, rcx
    rdx = t142;

    // 0x180b4919d: mov rbx, rax
    rbx = v5925;

    // 0x180b491a0: sub rbx, rdi
    rbx = v5960;

    // 0x180b491a3: sub rbx, rdx
    rbx = t143;

    // 0x180b491a6: add rdx, rdi
    rdx = v5956;

    // 0x180b491ad: add rbx, rdx
    rbx = v5978;

    // 0x180b491b0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x180b491b7: mov rcx, qword ptr [rbp - 8]
    rcx = v5800;

    // 0x180b491c4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2818;

    // 0x180b491c8: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2950;

    // 0x180b491cf: sub rbx, rdx
    rbx = t144;

    // 0x180b491d2: imul rbx, r13
    rbx = t145;

    // 0x180b491d6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5281;

    // 0x180b491da: sub rcx, rdx
    rcx = t146;

    // 0x180b491dd: add rdx, rbx
    rdx = t147;

    // 0x180b491e0: sub rcx, rbx
    rcx = t148;

    // 0x180b491e7: add rcx, rdx
    rcx = v6050;

    // 0x180b491f9: imul rdx, qword ptr [rbp - 0x88]
    rdx = t149;

    // 0x180b49201: add rax, qword ptr [rbp - 0x110]
    rax = t150;

    // 0x180b49208: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3348;

    // 0x180b4920c: add rdx, rbx
    rdx = t151;

    // 0x180b4920f: sub rax, rbx
    rax = t152;

    // 0x180b49212: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5574;

    // 0x180b49216: add rdx, rcx
    rdx = v6105;

    // 0x180b49219: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3373;

    // 0x180b49220: sub rbx, rcx
    rbx = v6131;

    // 0x180b49223: sub rax, rcx
    rax = v6113;

    // 0x180b49226: imul rbx, r13
    rbx = t153;

    // 0x180b4922a: add rdx, rbx
    rdx = t154;

    // 0x180b4922d: sub rax, rbx
    rax = t155;

    // 0x180b49234: add rax, rdx
    rax = v6153;

    // 0x180b4923c: mov rax, qword ptr [rbp - 0x128]
    rax = v3003;

    // 0x180b49243: sub rax, rdi
    rax = v6192;

    // 0x180b4924a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5937;

    // 0x180b4924e: sub rdx, rsi
    rdx = v6206;

    // 0x180b49251: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3044;

    // 0x180b49258: sub rbx, rdi
    rbx = v6216;

    // 0x180b4925b: sub rbx, rsi
    rbx = v6218;

    // 0x180b49262: imul rdx, r13
    rdx = t156;

    // 0x180b49266: add rax, rdx
    rax = v6236;

    // 0x180b49269: sub rbx, rdx
    rbx = t157;

    // 0x180b49270: add rbx, rax
    rbx = v6240;

    // 0x180b49289: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3031;

    // 0x180b49290: sub rdi, rdx
    rdi = t158;

    // 0x180b49293: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3059;

    // 0x180b4929a: add rsi, rax
    rsi = v6281;

    // 0x180b492a1: or r13, r8
    r13 = v5475;

    // 0x180b492a4: imul r13, rdi
    r13 = t159;

    // 0x180b492a8: add r13, rdx
    r13 = t160;

    // 0x180b492b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5628;

    // 0x180b492b7: add rcx, rsi
    rcx = v6305;

    // 0x180b492ba: sub rax, rsi
    rax = v6281;

    // 0x180b492c1: add rax, rcx
    rax = v6341;

    // 0x180b492cc: add r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x180b492e0: add rax, r10
    rax = v6390;

    // 0x180b492eb: add r14, qword ptr [rbp - 0x90]
    r14 = t161;

    // 0x180b492f2: add r14, qword ptr [rbp - 0x38]
    r14 = t162;

    // 0x180b492f6: add r14, qword ptr [rbp - 0x28]
    r14 = v6425;

    // 0x180b492fa: add r14, qword ptr [rbp - 0xc0]
    r14 = t163;

    // 0x180b49301: add r14, qword ptr [rbp - 0xb0]
    r14 = t164;

    // 0x180b49308: add r14, r9
    r14 = v6449;

    // 0x180b4930b: add r14, qword ptr [rbp - 0x10]
    r14 = v6457;

    // 0x180b49319: add rax, r14
    rax = t165;

    // 0x180b4931c: add rax, qword ptr [rbp - 8]
    rax = t166;

    // 0x180b49327: pop rbp
    rbp = v2057;

    // 0x1803c9bec: mov rsp, r12
    rsp = v5998;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5990;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6070;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6173;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6260;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6320;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6361;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v6523;

    // 0x18006d4e7: mov r12, rdx
    r12 = v6533;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v6531;

    // 0x18006d4f7: mov rdi, r9
    rdi = v6545;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t167;

    // 0x18006d4fe: mov r8, rdi
    r8 = v6709;

    // 0x18006d501: shr r8, 0x20
    r8 = t168;

    // 0x18006d505: mov rcx, rdi
    rcx = v6709;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t169;

    // 0x18006d50c: shr r8, cl
    r8 = t170;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v4712;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v6750;

    // 0x18006d52d: sub rcx, r15
    rcx = v6752;

    // 0x18006d539: xor rdi, r8
    rdi = t171;

    // 0x18006d53c: imul rdi, rdx
    rdi = t172;

    // 0x18006d540: xor rdi, r9
    rdi = t173;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v6748;

    // 0x18006d54f: sub rcx, r12
    rcx = v6802;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v6699;

    // 0x18006d55b: sub rax, r12
    rax = v6750;

    // 0x18006d568: imul rcx, rdi
    rcx = t174;

    // 0x18006d57b: xor r13, rcx
    r13 = t175;

    // 0x18006d57e: mov rbp, rax
    rbp = v6825;

    // 0x18006d581: mov ecx, r13d
    rcx = t176;

    // 0x18006d591: imul rcx, rdi
    rcx = t177;

    // 0x18006d59f: xor rdx, rcx
    rdx = t178;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v6879;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v6886;

    // 0x18006d5a8: add rbp, rax
    rbp = v6825;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t179;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t180;

    // 0x18006d5c8: imul rax, rdi
    rax = t181;

    // 0x18006d5db: xor rcx, r9
    rcx = t182;

    // 0x18006d5de: xor rcx, rax
    rcx = t183;

    // 0x18006d5eb: imul rax, rdi
    rax = t184;

    // 0x18006d5f6: sub r8, rax
    r8 = t185;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v6932;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee7f = t193;
    *(uint8_t*)0x7fff001fee7e = t194;
    *(uint8_t*)0x7fff001fee7d = t195;
    *(uint8_t*)0x7fff001fee7c = t196;
    *(uint8_t*)0x7fff001fee7b = t197;
    *(uint8_t*)0x7fff001fee7a = t198;
    *(uint8_t*)0x7fff001fee79 = t199;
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
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t214;
    *(uint8_t*)0x7fff001feec6 = t215;
    *(uint8_t*)0x7fff001feec5 = t216;
    *(uint8_t*)0x7fff001feec4 = t217;
    *(uint8_t*)0x7fff001feec3 = t218;
    *(uint8_t*)0x7fff001feec2 = t219;
    *(uint8_t*)0x7fff001feec1 = t220;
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
    *(uint8_t*)0x7fff001feee7 = t221;
    *(uint8_t*)0x7fff001feee6 = t222;
    *(uint8_t*)0x7fff001feee5 = t223;
    *(uint8_t*)0x7fff001feee4 = t224;
    *(uint8_t*)0x7fff001feee3 = t225;
    *(uint8_t*)0x7fff001feee2 = t226;
    *(uint8_t*)0x7fff001feee1 = t227;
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
    *(uint8_t*)0x7fff001feeff = t228;
    *(uint8_t*)0x7fff001feefe = t229;
    *(uint8_t*)0x7fff001feefd = t230;
    *(uint8_t*)0x7fff001feefc = t231;
    *(uint8_t*)0x7fff001feefb = t232;
    *(uint8_t*)0x7fff001feefa = t233;
    *(uint8_t*)0x7fff001feef9 = t234;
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
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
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
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef7f = t256;
    *(uint8_t*)0x7fff001fef7e = t257;
    *(uint8_t*)0x7fff001fef7d = t258;
    *(uint8_t*)0x7fff001fef7c = t259;
    *(uint8_t*)0x7fff001fef7b = t260;
    *(uint8_t*)0x7fff001fef7a = t261;
    *(uint8_t*)0x7fff001fef79 = t262;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c3e2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e0fd8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e0fe9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b486e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b486f2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x13;
    *(uint8_t*)0x7fff001fed95 = 0xeb;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x11;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180b486fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t270;
    *(uint8_t*)0x7fff001fedc6 = t271;
    *(uint8_t*)0x7fff001fedc5 = t272;
    *(uint8_t*)0x7fff001fedc4 = t273;
    *(uint8_t*)0x7fff001fedc3 = t274;
    *(uint8_t*)0x7fff001fedc2 = t275;
    *(uint8_t*)0x7fff001fedc1 = t276;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180b48707: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t277;
    *(uint8_t*)0x7fff001fedbe = t278;
    *(uint8_t*)0x7fff001fedbd = t279;
    *(uint8_t*)0x7fff001fedbc = t280;
    *(uint8_t*)0x7fff001fedbb = t281;
    *(uint8_t*)0x7fff001fedba = t282;
    *(uint8_t*)0x7fff001fedb9 = t283;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x180b48710: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x180b48760: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf0989e87b93d5f24;

    // 0x180b48774: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x3169eb609aca46f0;

    // 0x180b4877b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x180b48789: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x3169eb609aca46ef;

    // 0x180b4879d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x180b487a9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t284;
    *(uint8_t*)0x7fff001fedae = t285;
    *(uint8_t*)0x7fff001fedad = t286;
    *(uint8_t*)0x7fff001fedac = t287;
    *(uint8_t*)0x7fff001fedab = t288;
    *(uint8_t*)0x7fff001fedaa = t289;
    *(uint8_t*)0x7fff001feda9 = t290;
    *(uint64_t*)0x7fff001feda8 = v2969;

    // 0x180b487c6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t291;
    *(uint8_t*)0x7fff001fed0e = t292;
    *(uint8_t*)0x7fff001fed0d = t293;
    *(uint8_t*)0x7fff001fed0c = t294;
    *(uint8_t*)0x7fff001fed0b = t295;
    *(uint8_t*)0x7fff001fed0a = t296;
    *(uint8_t*)0x7fff001fed09 = t297;
    *(uint64_t*)0x7fff001fed08 = v3003;

    // 0x180b487d5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t298;
    *(uint8_t*)0x7fff001fee06 = t299;
    *(uint8_t*)0x7fff001fee05 = t300;
    *(uint8_t*)0x7fff001fee04 = t301;
    *(uint8_t*)0x7fff001fee03 = t302;
    *(uint8_t*)0x7fff001fee02 = t303;
    *(uint8_t*)0x7fff001fee01 = t304;
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x180b487e9: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t305;
    *(uint8_t*)0x7fff001fed06 = t306;
    *(uint8_t*)0x7fff001fed05 = t307;
    *(uint8_t*)0x7fff001fed04 = t308;
    *(uint8_t*)0x7fff001fed03 = t309;
    *(uint8_t*)0x7fff001fed02 = t310;
    *(uint8_t*)0x7fff001fed01 = t311;
    *(uint64_t*)0x7fff001fed00 = v3031;

    // 0x180b48800: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3046;

    // 0x180b4883f: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3029;

    // 0x180b4888d: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3201;

    // 0x180b48895: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3220;

    // 0x180b48899: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x180b488aa: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3258;

    // 0x180b488ba: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x62c9eb00c3127eb8;

    // 0x180b488ca: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3300;

    // 0x180b488dc: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t312;
    *(uint8_t*)0x7fff001fed26 = t313;
    *(uint8_t*)0x7fff001fed25 = t314;
    *(uint8_t*)0x7fff001fed24 = t315;
    *(uint8_t*)0x7fff001fed23 = t316;
    *(uint8_t*)0x7fff001fed22 = t317;
    *(uint8_t*)0x7fff001fed21 = t318;
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x180b488e3: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t319;
    *(uint8_t*)0x7fff001fed1e = t320;
    *(uint8_t*)0x7fff001fed1d = t321;
    *(uint8_t*)0x7fff001fed1c = t322;
    *(uint8_t*)0x7fff001fed1b = t323;
    *(uint8_t*)0x7fff001fed1a = t324;
    *(uint8_t*)0x7fff001fed19 = t325;
    *(uint64_t*)0x7fff001fed18 = v3044;

    // 0x180b488f2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t326;
    *(uint8_t*)0x7fff001fedb6 = t327;
    *(uint8_t*)0x7fff001fedb5 = t328;
    *(uint8_t*)0x7fff001fedb4 = t329;
    *(uint8_t*)0x7fff001fedb3 = t330;
    *(uint8_t*)0x7fff001fedb2 = t331;
    *(uint8_t*)0x7fff001fedb1 = t332;
    *(uint64_t*)0x7fff001fedb0 = v3348;

    // 0x180b48907: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t333;
    *(uint8_t*)0x7fff001fed2e = t334;
    *(uint8_t*)0x7fff001fed2d = t335;
    *(uint8_t*)0x7fff001fed2c = t336;
    *(uint8_t*)0x7fff001fed2b = t337;
    *(uint8_t*)0x7fff001fed2a = t338;
    *(uint8_t*)0x7fff001fed29 = t339;
    *(uint64_t*)0x7fff001fed28 = v3373;

    // 0x180b48932: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3427;

    // 0x180b48936: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x180b48944: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x62c9eb00c3127eb7;

    // 0x180b4897f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x180b489b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3587;

    // 0x180b48a35: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180b48abb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3890;

    // 0x180b48aff: cmp r13, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x180b48b3c: and edx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x180b48b41: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t342;
    *(uint8_t*)0x7fff001fed46 = t343;
    *(uint8_t*)0x7fff001fed45 = t344;
    *(uint8_t*)0x7fff001fed44 = t345;
    *(uint8_t*)0x7fff001fed43 = t346;
    *(uint8_t*)0x7fff001fed42 = t347;
    *(uint8_t*)0x7fff001fed41 = t348;
    *(uint64_t*)0x7fff001fed40 = v4045;

    // 0x180b48c1f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6130ca831fe8f185;

    // 0x180b48c30: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4318;

    // 0x180b48d3f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4642;

    // 0x180b48d85: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4712;

    // 0x180b48da2: cmp r14, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x180b48dd0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x180b48dd4: and ebx, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x180b48dd9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t353;
    *(uint8_t*)0x7fff001fed6e = t354;
    *(uint8_t*)0x7fff001fed6d = t355;
    *(uint8_t*)0x7fff001fed6c = t356;
    *(uint8_t*)0x7fff001fed6b = t357;
    *(uint8_t*)0x7fff001fed6a = t358;
    *(uint8_t*)0x7fff001fed69 = t359;
    *(uint64_t*)0x7fff001fed68 = v4818;

    // 0x180b48dea: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t360;
    *(uint8_t*)0x7fff001fed66 = t361;
    *(uint8_t*)0x7fff001fed65 = t362;
    *(uint8_t*)0x7fff001fed64 = t363;
    *(uint8_t*)0x7fff001fed63 = t364;
    *(uint8_t*)0x7fff001fed62 = t365;
    *(uint8_t*)0x7fff001fed61 = t366;
    *(uint64_t*)0x7fff001fed60 = v4466;

    // 0x180b48df4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t367;
    *(uint8_t*)0x7fff001fed5e = t368;
    *(uint8_t*)0x7fff001fed5d = t369;
    *(uint8_t*)0x7fff001fed5c = t370;
    *(uint8_t*)0x7fff001fed5b = t371;
    *(uint8_t*)0x7fff001fed5a = t372;
    *(uint8_t*)0x7fff001fed59 = t373;
    *(uint64_t*)0x7fff001fed58 = v4659;

    // 0x180b48ea9: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xc9;
    *(uint8_t*)0x7fff001fee16 = 0x3f;
    *(uint8_t*)0x7fff001fee15 = 0xb9;
    *(uint8_t*)0x7fff001fee14 = 0x53;
    *(uint8_t*)0x7fff001fee13 = 0x90;
    *(uint8_t*)0x7fff001fee12 = 0x78;
    *(uint8_t*)0x7fff001fee11 = 0x2f;
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x180b48ec1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t374;
    *(uint8_t*)0x7fff001fedf6 = t375;
    *(uint8_t*)0x7fff001fedf5 = t376;
    *(uint8_t*)0x7fff001fedf4 = t377;
    *(uint8_t*)0x7fff001fedf3 = t378;
    *(uint8_t*)0x7fff001fedf2 = t379;
    *(uint8_t*)0x7fff001fedf1 = t380;
    *(uint64_t*)0x7fff001fedf0 = v5106;

    // 0x180b48ed6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v5134;

    // 0x180b48eea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5163;

    // 0x180b48ef2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5176;

    // 0x180b48f3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdabf4e6bc3df5892;

    // 0x180b48f4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5281;

    // 0x180b48f5c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5298;

    // 0x180b48f6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5317;

    // 0x180b48f9e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t388;
    *(uint8_t*)0x7fff001fedfe = t389;
    *(uint8_t*)0x7fff001fedfd = t390;
    *(uint8_t*)0x7fff001fedfc = t391;
    *(uint8_t*)0x7fff001fedfb = t392;
    *(uint8_t*)0x7fff001fedfa = t393;
    *(uint8_t*)0x7fff001fedf9 = t394;
    *(uint64_t*)0x7fff001fedf8 = v5355;

    // 0x180b48fbd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5390;

    // 0x180b48fdc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t395;
    *(uint8_t*)0x7fff001fed76 = t396;
    *(uint8_t*)0x7fff001fed75 = t397;
    *(uint8_t*)0x7fff001fed74 = t398;
    *(uint8_t*)0x7fff001fed73 = t399;
    *(uint8_t*)0x7fff001fed72 = t400;
    *(uint8_t*)0x7fff001fed71 = t401;
    *(uint64_t*)0x7fff001fed70 = v5425;

    // 0x180b48ffe: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t402;
    *(uint8_t*)0x7fff001fed86 = t403;
    *(uint8_t*)0x7fff001fed85 = t404;
    *(uint8_t*)0x7fff001fed84 = t405;
    *(uint8_t*)0x7fff001fed83 = t406;
    *(uint8_t*)0x7fff001fed82 = t407;
    *(uint8_t*)0x7fff001fed81 = t408;
    *(uint64_t*)0x7fff001fed80 = v5460;

    // 0x180b4906f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5574;

    // 0x180b4909b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5628;

    // 0x180b4909f: sub qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x180b49125: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t409;
    *(uint8_t*)0x7fff001fee2e = t410;
    *(uint8_t*)0x7fff001fee2d = t411;
    *(uint8_t*)0x7fff001fee2c = t412;
    *(uint8_t*)0x7fff001fee2b = t413;
    *(uint8_t*)0x7fff001fee2a = t414;
    *(uint8_t*)0x7fff001fee29 = t415;
    *(uint64_t*)0x7fff001fee28 = v5800;

    // 0x180b4916f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5893;

    // 0x180b49195: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t416;
    *(uint8_t*)0x7fff001fedc6 = t417;
    *(uint8_t*)0x7fff001fedc5 = t418;
    *(uint8_t*)0x7fff001fedc4 = t419;
    *(uint8_t*)0x7fff001fedc3 = t420;
    *(uint8_t*)0x7fff001fedc2 = t421;
    *(uint8_t*)0x7fff001fedc1 = t422;
    *(uint64_t*)0x7fff001fedc0 = v5937;

    // 0x180b491bb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v6000;

    // 0x180b491bf: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v5990;

    // 0x180b491ea: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v6070;

    // 0x180b49237: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t444;
    *(uint8_t*)0x7fff001feebe = t445;
    *(uint8_t*)0x7fff001feebd = t446;
    *(uint8_t*)0x7fff001feebc = t447;
    *(uint8_t*)0x7fff001feebb = t448;
    *(uint8_t*)0x7fff001feeba = t449;
    *(uint8_t*)0x7fff001feeb9 = t450;
    *(uint64_t*)0x7fff001feeb8 = v6173;

    // 0x180b49273: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v6260;

    // 0x180b492ab: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
    *(uint64_t*)0x7fff001fef08 = v6320;

    // 0x180b492c4: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6361;

    // 0x180b492e3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6398;

    // 0x1803c9bef: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9bf4;

    // 0x1803c9bfc: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9c01;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v6539;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint8_t*)0x7fff001fefed = t474;
    *(uint8_t*)0x7fff001fefec = t475;
    *(uint8_t*)0x7fff001fefeb = t476;
    *(uint8_t*)0x7fff001fefea = t477;
    *(uint8_t*)0x7fff001fefe9 = t478;
    *(uint64_t*)0x7fff001fefe8 = v6543;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v6563;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6553;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t486;
    *(uint8_t*)0x7fff001fefd6 = t487;
    *(uint8_t*)0x7fff001fefd5 = t488;
    *(uint8_t*)0x7fff001fefd4 = t489;
    *(uint8_t*)0x7fff001fefd3 = t490;
    *(uint8_t*)0x7fff001fefd2 = t491;
    *(uint8_t*)0x7fff001fefd1 = t492;
    *(uint64_t*)0x7fff001fefd0 = v6559;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t493;
    *(uint8_t*)0x7fff001fefce = t494;
    *(uint8_t*)0x7fff001fefcd = t495;
    *(uint8_t*)0x7fff001fefcc = t496;
    *(uint8_t*)0x7fff001fefcb = t497;
    *(uint8_t*)0x7fff001fefca = t498;
    *(uint8_t*)0x7fff001fefc9 = t499;
    *(uint64_t*)0x7fff001fefc8 = v6517;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t500;
    *(uint8_t*)0x7fff001fefc6 = t501;
    *(uint8_t*)0x7fff001fefc5 = t502;
    *(uint8_t*)0x7fff001fefc4 = t503;
    *(uint8_t*)0x7fff001fefc3 = t504;
    *(uint8_t*)0x7fff001fefc2 = t505;
    *(uint8_t*)0x7fff001fefc1 = t506;
    *(uint64_t*)0x7fff001fefc0 = v6573;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t507;
    *(uint8_t*)0x7fff001fefbe = t508;
    *(uint8_t*)0x7fff001fefbd = t509;
    *(uint8_t*)0x7fff001fefbc = t510;
    *(uint8_t*)0x7fff001fefbb = t511;
    *(uint8_t*)0x7fff001fefba = t512;
    *(uint8_t*)0x7fff001fefb9 = t513;
    *(uint64_t*)0x7fff001fefb8 = v6551;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v6699;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v6699;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v6701;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6804;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6746;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t522;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t523;
    *(uint8_t*)0x7fff001fefae = t524;
    *(uint8_t*)0x7fff001fefad = t525;
    *(uint8_t*)0x7fff001fefac = t526;
    *(uint8_t*)0x7fff001fefab = t527;
    *(uint8_t*)0x7fff001fefaa = t528;
    *(uint8_t*)0x7fff001fefa9 = t529;
    *(uint64_t*)0x7fff001fefa8 = v6823;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t531;
    *(uint8_t*)0x7fff001fefa6 = t532;
    *(uint8_t*)0x7fff001fefa5 = t533;
    *(uint8_t*)0x7fff001fefa4 = t534;
    *(uint8_t*)0x7fff001fefa3 = t535;
    *(uint8_t*)0x7fff001fefa2 = t536;
    *(uint8_t*)0x7fff001fefa1 = t537;
    *(uint64_t*)0x7fff001fefa0 = v6545;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;
```
