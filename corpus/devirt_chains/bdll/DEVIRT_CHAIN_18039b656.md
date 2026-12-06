# Devirtualized pseudocode — chain bdll_18039b656

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039b656` |
| seed | `0x8f446c902878c572` |
| insns_emulated | `2783` |
| expected_insns | `457` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcb2b227e8b273b42` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 490 |
| raw mem_writes | 5354 |
| stmts after lifting | 1488 |
| constant-only writes before fold | 743 |
| constant-only writes after fold  | 743 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 314 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.70 |

## Final register state (meta.final_regs)

```
   rax = 0xb76797ab5128b52d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcb2b227e8b273b44
```

## CSE common sub-expressions

```
    t1 = (v3317 ^ v3315)
    t2 = (v3319 * v3315)
    t3 = (v3330 >> 0x3c)
    t4 = (v3339 >> 0x20)
    t5 = (v3341 >> (zext<64>(extract<7:0>(v3332)) & 0x3f))
    t6 = (v3348 ^ v3326)
    t7 = (v3365 * v3315)
    t8 = (v3378 ^ v3376)
    t9 = (v3380 * v3376)
   t10 = (v3391 >> 0x3c)
   t11 = (v3400 >> 0x20)
   t12 = (v3402 >> (zext<64>(extract<7:0>(v3393)) & 0x3f))
   t13 = (v3418 ^ v3416)
   t14 = (v3420 * v3416)
   t15 = (v3431 >> 0x3c)
   t16 = (v3440 >> 0x20)
   t17 = (v3442 >> (zext<64>(extract<7:0>(v3433)) & 0x3f))
   t18 = (v3409 ^ v3387)
   t19 = (v3456 * v3376)
   t20 = (v3449 ^ v3427)
   t21 = (v3467 * v3416)
   t22 = (v3474 ^ v3372)
   t23 = (v3485 ^ v3478)
   t24 = (v3496 ^ v3494)
   t25 = (v3498 * v3494)
   t26 = (v3509 >> 0x3c)
   t27 = (v3518 >> 0x20)
   t28 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t29 = (v3527 ^ v3505)
   t30 = (v3534 * v3494)
   t31 = (v3541 ^ v3372)
   t32 = (v3552 ^ v3545)
   t33 = (v3463 ^ v3372)
   t34 = (v3587 + v3569)
   t35 = (v3554 | v3487)
   t36 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t37 = (v2805 ^ v3628)
   t38 = (v3630 * v3628)
   t39 = (v3641 >> 0x3c)
   t40 = (v3650 >> 0x20)
   t41 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t42 = (v3659 ^ v3637)
   t43 = (v3677 * v3628)
   t44 = (v3684 ^ v3372)
   t45 = concat(0x0, ((v3710 == 1) ? 0x1 : 0x0))
   t46 = (v3720 ^ v3716)
   t47 = (v3722 * v3716)
   t48 = (v3733 >> 0x3c)
   t49 = (v3742 >> 0x20)
   t50 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t51 = zext<?>(v3758)
   t52 = (v3751 ^ v3729)
   t53 = (v3766 * v3716)
   t54 = (v3779 ^ v3777)
   t55 = (v3781 * v3777)
   t56 = (v3792 >> 0x3c)
   t57 = (v3801 >> 0x20)
   t58 = (v3803 >> (zext<64>(extract<7:0>(v3794)) & 0x3f))
   t59 = (v3810 ^ v3788)
   t60 = (v3817 * v3777)
   t61 = (v3773 ^ v3824)
   t62 = (v3835 ^ v3828)
   t63 = (v3846 ^ v3844)
   t64 = (v3848 * v3844)
   t65 = (v3859 >> 0x3c)
   t66 = (v3868 >> 0x20)
   t67 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t68 = (v3877 ^ v3855)
   t69 = (v3884 * v3844)
   t70 = (v3891 ^ v3824)
   t71 = (v3904 ^ v3902)
   t72 = (v3906 * v3902)
   t73 = (v3917 >> 0x3c)
   t74 = (v3926 >> 0x20)
   t75 = (v3928 >> (zext<64>(extract<7:0>(v3919)) & 0x3f))
   t76 = (v3942 ^ v3895)
   t77 = (v3944 | v3837)
   t78 = (v3935 ^ v3913)
   t79 = (v3958 * v3902)
   t80 = (v3965 ^ v3824)
   t81 = (v3976 ^ v3969)
   t82 = (v3589 * v3759)
   t83 = (v4000 - v3985)
   t84 = (v3978 | v3951)
   t85 = concat(0x0, ((v4026 == 1) ? 0x1 : 0x0))
   t86 = (v4032 ^ v4030)
   t87 = (v4034 * v4030)
   t88 = (v4045 >> 0x3c)
   t89 = (v4054 >> 0x20)
   t90 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t91 = (v4063 ^ v4041)
   t92 = (v4077 * v4030)
   t93 = (v4084 ^ v3824)
   t94 = (v4095 - v3985)
   t95 = (v4113 + v4105)
   t96 = (v3985 + v2792)
   t97 = (v4139 + v4131)
   t98 = (v4178 & v4174)
   t99 = (v4180 + v4180)
  t100 = (v4176 + v4174)
  t101 = (v4195 - v4187)
  t102 = (v4199 & v4209)
  t103 = (v4201 & v4209)
  t104 = (v4225 >> 0x27)
  t105 = (v4197 >> 0x26)
  t106 = zext<?>(v4241)
  t107 = concat(0x0, (((~(v4258) & ~(v4262)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v4266)
  t109 = zext<?>(v4282)
  t110 = zext<?>(v4291)
  t111 = zext<?>(v4300)
  t112 = (v4301 << 0x27)
  t113 = (v4309 | v4218)
  t114 = (v4323 * v4316)
  t115 = (v4316 - v3718)
  t116 = (v4325 - v3718)
  t117 = (v4088 - v3569)
  t118 = (v4452 + v4444)
  t119 = (v4466 - v4464)
  t120 = (v4468 * v3759)
  t121 = (v4478 + v4464)
  t122 = (v4437 - v4482)
  t123 = (v4503 - v4482)
  t124 = (v4596 * v4476)
  t125 = (v4615 + v4598)
  t126 = (v4629 + v4637)
  t127 = (v4410 ^ v4677)
  t128 = (v4688 - v4679)
  t129 = (v4690 * v4602)
  t130 = (v4702 - v4679)
  t131 = (v4679 + v4698)
  t132 = (v4704 - v4698)
  t133 = (v4782 - v4780)
  t134 = (v4669 - v4815)
  t135 = (v4686 - v4677)
  t136 = (v4908 + v2792)
  t137 = (v4918 + v4910)
  t138 = (v4947 * v4949)
  t139 = (v4951 + v2820)
  t140 = (v4971 + v4153)
  t141 = (v4987 + v4979)
  t142 = (v5173 * v5171)
  t143 = (v5179 >> 0x20)
  t144 = (v5188 >> 0x3c)
  t145 = (v5181 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t146 = (v5197 ^ v5175)
  t147 = (v5206 * v5171)
  t148 = (v5213 ^ v5169)
  t149 = (v5224 * v5217)
  t150 = -(v5226)
  t151 = (v5242 * v5217)
  t152 = -(v5244)
  t153 = (v5260 * v5217)
  t154 = -(v5262)
  t155 = (v5278 * v5217)
  t156 = (v5284 ^ v5169)
  t157 = (v5286 ^ v5280)
  t158 = (v5300 * v5217)
  t159 = (v5306 - v5302)
  t160 = extract<63:56>(v2059)
  t161 = extract<55:48>(v2059)
  t162 = extract<47:40>(v2059)
  t163 = extract<39:32>(v2059)
  t164 = extract<31:24>(v2059)
  t165 = extract<23:16>(v2059)
  t166 = extract<15:8>(v2059)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2056)
  t175 = extract<55:48>(v2056)
  t176 = extract<47:40>(v2056)
  t177 = extract<39:32>(v2056)
  t178 = extract<31:24>(v2056)
  t179 = extract<23:16>(v2056)
  t180 = extract<15:8>(v2056)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2055)
  t196 = extract<55:48>(v2055)
  t197 = extract<47:40>(v2055)
  t198 = extract<39:32>(v2055)
  t199 = extract<31:24>(v2055)
  t200 = extract<23:16>(v2055)
  t201 = extract<15:8>(v2055)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2051)
  t210 = extract<55:48>(v2051)
  t211 = extract<47:40>(v2051)
  t212 = extract<39:32>(v2051)
  t213 = extract<31:24>(v2051)
  t214 = extract<23:16>(v2051)
  t215 = extract<15:8>(v2051)
  t216 = extract<63:56>(v2247)
  t217 = extract<55:48>(v2247)
  t218 = extract<47:40>(v2247)
  t219 = extract<39:32>(v2247)
  t220 = extract<31:24>(v2247)
  t221 = extract<23:16>(v2247)
  t222 = extract<15:8>(v2247)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2807)
  t245 = extract<55:48>(v2807)
  t246 = extract<47:40>(v2807)
  t247 = extract<39:32>(v2807)
  t248 = extract<31:24>(v2807)
  t249 = extract<23:16>(v2807)
  t250 = extract<15:8>(v2807)
  t251 = extract<63:56>(v2822)
  t252 = extract<55:48>(v2822)
  t253 = extract<47:40>(v2822)
  t254 = extract<39:32>(v2822)
  t255 = extract<31:24>(v2822)
  t256 = extract<23:16>(v2822)
  t257 = extract<15:8>(v2822)
  t258 = extract<63:56>(v2897)
  t259 = extract<55:48>(v2897)
  t260 = extract<47:40>(v2897)
  t261 = extract<39:32>(v2897)
  t262 = extract<31:24>(v2897)
  t263 = extract<23:16>(v2897)
  t264 = extract<15:8>(v2897)
  t265 = extract<63:56>(v2914)
  t266 = extract<55:48>(v2914)
  t267 = extract<47:40>(v2914)
  t268 = extract<39:32>(v2914)
  t269 = extract<31:24>(v2914)
  t270 = extract<23:16>(v2914)
  t271 = extract<15:8>(v2914)
  t272 = extract<63:56>(v2927)
  t273 = extract<55:48>(v2927)
  t274 = extract<47:40>(v2927)
  t275 = extract<39:32>(v2927)
  t276 = extract<31:24>(v2927)
  t277 = extract<23:16>(v2927)
  t278 = extract<15:8>(v2927)
  t279 = extract<63:56>(v2940)
  t280 = extract<55:48>(v2940)
  t281 = extract<47:40>(v2940)
  t282 = extract<39:32>(v2940)
  t283 = extract<31:24>(v2940)
  t284 = extract<23:16>(v2940)
  t285 = extract<15:8>(v2940)
  t286 = extract<63:56>(v2805)
  t287 = extract<55:48>(v2805)
  t288 = extract<47:40>(v2805)
  t289 = extract<39:32>(v2805)
  t290 = extract<31:24>(v2805)
  t291 = extract<23:16>(v2805)
  t292 = extract<15:8>(v2805)
  t293 = extract<63:56>(v3569)
  t294 = extract<55:48>(v3569)
  t295 = extract<47:40>(v3569)
  t296 = extract<39:32>(v3569)
  t297 = extract<31:24>(v3569)
  t298 = extract<23:16>(v3569)
  t299 = extract<15:8>(v3569)
  t300 = (v3688 - v3695)
  t301 = (extract<31:0>(v3714) & extract<31:0>(v3626))
  t302 = extract<63:56>(v4153)
  t303 = extract<55:48>(v4153)
  t304 = extract<47:40>(v4153)
  t305 = extract<39:32>(v4153)
  t306 = extract<31:24>(v4153)
  t307 = extract<23:16>(v4153)
  t308 = extract<15:8>(v4153)
  t309 = (extract<31:0>(v4234) & 0x46a0ca)
  t310 = (v4218 - v4211)
  t311 = (extract<31:0>(v4264) | v4241)
  t312 = (v4211 - v4174)
  t313 = (extract<31:0>(v4227) + zext<?>(v4276))
  t314 = (v4282 - v4266)
  t315 = (v4291 + 0x235065)
  t316 = extract<63:56>(v4161)
  t317 = extract<55:48>(v4161)
  t318 = extract<47:40>(v4161)
  t319 = extract<39:32>(v4161)
  t320 = extract<31:24>(v4161)
  t321 = extract<23:16>(v4161)
  t322 = extract<15:8>(v4161)
  t323 = extract<63:56>(v4369)
  t324 = extract<55:48>(v4369)
  t325 = extract<47:40>(v4369)
  t326 = extract<39:32>(v4369)
  t327 = extract<31:24>(v4369)
  t328 = extract<23:16>(v4369)
  t329 = extract<15:8>(v4369)
  t330 = extract<63:56>(v4482)
  t331 = extract<55:48>(v4482)
  t332 = extract<47:40>(v4482)
  t333 = extract<39:32>(v4482)
  t334 = extract<31:24>(v4482)
  t335 = extract<23:16>(v4482)
  t336 = extract<15:8>(v4482)
  t337 = extract<63:56>(v4476)
  t338 = extract<55:48>(v4476)
  t339 = extract<47:40>(v4476)
  t340 = extract<39:32>(v4476)
  t341 = extract<31:24>(v3758)
  t342 = extract<23:16>(v3758)
  t343 = extract<15:8>(v3758)
  t344 = extract<63:56>(v4732)
  t345 = extract<55:48>(v4732)
  t346 = extract<47:40>(v4732)
  t347 = extract<39:32>(v4732)
  t348 = extract<31:24>(v4732)
  t349 = extract<23:16>(v4732)
  t350 = extract<15:8>(v4732)
  t351 = extract<63:56>(v4761)
  t352 = extract<55:48>(v4761)
  t353 = extract<47:40>(v4761)
  t354 = extract<39:32>(v4761)
  t355 = extract<31:24>(v4761)
  t356 = extract<23:16>(v4761)
  t357 = extract<15:8>(v4761)
  t358 = extract<63:56>(v4796)
  t359 = extract<55:48>(v4796)
  t360 = extract<47:40>(v4796)
  t361 = extract<39:32>(v4796)
  t362 = extract<31:24>(v4796)
  t363 = extract<23:16>(v4796)
  t364 = extract<15:8>(v4796)
  t365 = extract<63:56>(v4829)
  t366 = extract<55:48>(v4829)
  t367 = extract<47:40>(v4829)
  t368 = extract<39:32>(v4829)
  t369 = extract<31:24>(v4829)
  t370 = extract<23:16>(v4829)
  t371 = extract<15:8>(v4829)
  t372 = extract<63:56>(v4860)
  t373 = extract<55:48>(v4860)
  t374 = extract<47:40>(v4860)
  t375 = extract<39:32>(v4860)
  t376 = extract<31:24>(v4860)
  t377 = extract<23:16>(v4860)
  t378 = extract<15:8>(v4860)
  t379 = extract<63:56>(v4928)
  t380 = extract<55:48>(v4928)
  t381 = extract<47:40>(v4928)
  t382 = extract<39:32>(v4928)
  t383 = extract<31:24>(v4928)
  t384 = extract<23:16>(v4928)
  t385 = extract<15:8>(v4928)
  t386 = extract<63:56>(v5049)
  t387 = extract<55:48>(v5049)
  t388 = extract<47:40>(v5049)
  t389 = extract<39:32>(v5049)
  t390 = extract<31:24>(v5049)
  t391 = extract<23:16>(v5049)
  t392 = extract<15:8>(v5049)
  t393 = extract<63:56>(v5065)
  t394 = extract<55:48>(v5065)
  t395 = extract<47:40>(v5065)
  t396 = extract<39:32>(v5065)
  t397 = extract<31:24>(v5065)
  t398 = extract<23:16>(v5065)
  t399 = extract<15:8>(v5065)
  t400 = extract<63:56>(v5023)
  t401 = extract<55:48>(v5023)
  t402 = extract<47:40>(v5023)
  t403 = extract<39:32>(v5023)
  t404 = extract<31:24>(v5023)
  t405 = extract<23:16>(v5023)
  t406 = extract<15:8>(v5023)
  t407 = extract<63:56>(v5079)
  t408 = extract<55:48>(v5079)
  t409 = extract<47:40>(v5079)
  t410 = extract<39:32>(v5079)
  t411 = extract<31:24>(v5079)
  t412 = extract<23:16>(v5079)
  t413 = extract<15:8>(v5079)
  t414 = extract<63:56>(v5057)
  t415 = extract<55:48>(v5057)
  t416 = extract<47:40>(v5057)
  t417 = extract<39:32>(v5057)
  t418 = extract<31:24>(v5057)
  t419 = extract<23:16>(v5057)
  t420 = extract<15:8>(v5057)
  t421 = extract<7:0>(v5302)
  t422 = (0x2 * extract<7:0>(v5302))
  t423 = (0x3 * extract<7:0>(v5302))
  t424 = (0x4 * extract<7:0>(v5302))
  t425 = (0x5 * extract<7:0>(v5302))
  t426 = (0x6 * extract<7:0>(v5302))
  t427 = (0x7 * extract<7:0>(v5302))
  t428 = (0x8 * extract<7:0>(v5302))
  t429 = (0x9 * extract<7:0>(v5302))
  t430 = (0xa * extract<7:0>(v5302))
  t431 = (0xb * extract<7:0>(v5302))
  t432 = (0xc * extract<7:0>(v5302))
  t433 = (0xd * extract<7:0>(v5302))
  t434 = (0xe * extract<7:0>(v5302))
  t435 = (0xf * extract<7:0>(v5302))
  t436 = (0x10 * extract<7:0>(v5302))
  t437 = (0x11 * extract<7:0>(v5302))
  t438 = (0x12 * extract<7:0>(v5302))
  t439 = (0x13 * extract<7:0>(v5302))
  t440 = (0x14 * extract<7:0>(v5302))
  t441 = (0x15 * extract<7:0>(v5302))
  t442 = (0x16 * extract<7:0>(v5302))
  t443 = (0x17 * extract<7:0>(v5302))
  t444 = (0x18 * extract<7:0>(v5302))
  t445 = (0x19 * extract<7:0>(v5302))
  t446 = (0x1a * extract<7:0>(v5302))
  t447 = (0x1b * extract<7:0>(v5302))
  t448 = (0x1c * extract<7:0>(v5302))
  t449 = (0x1d * extract<7:0>(v5302))
  t450 = (0x1e * extract<7:0>(v5302))
  t451 = (0x1f * extract<7:0>(v5302))
  t452 = (0x20 * extract<7:0>(v5302))
  t453 = (0x21 * extract<7:0>(v5302))
  t454 = (0x22 * extract<7:0>(v5302))
  t455 = (0x23 * extract<7:0>(v5302))
  t456 = (0x24 * extract<7:0>(v5302))
  t457 = (0x25 * extract<7:0>(v5302))
  t458 = (0x26 * extract<7:0>(v5302))
  t459 = (0x27 * extract<7:0>(v5302))
  t460 = (0x28 * extract<7:0>(v5302))
  t461 = (0x29 * extract<7:0>(v5302))
  t462 = (0x2a * extract<7:0>(v5302))
  t463 = (0x2b * extract<7:0>(v5302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e15a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a9e574: mov rbp, rsp
    rbp = v2770;

    // 0x180a9e57e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a9e586: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180a9e58b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a9e594: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a9e599: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180a9e5a2: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180a9e5bc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180a9e5d8: mov rcx, rsi
    rcx = v2856;

    // 0x180a9e5ee: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180a9e5fe: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180a9e60a: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x180a9e616: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180a9e622: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180a9e6bc: mov rdi, rax
    rdi = v2820;

    // 0x180a9e75a: mov r14, r11
    r14 = v2805;

    // 0x180a9e75d: xor r14, rsi
    r14 = t1;

    // 0x180a9e760: imul r14, rsi
    r14 = t2;

    // 0x180a9e764: mov rcx, r14
    rcx = v3326;

    // 0x180a9e767: shr rcx, 0x3c
    rcx = t3;

    // 0x180a9e76b: mov r10, r14
    r10 = v3326;

    // 0x180a9e76e: shr r10, 0x20
    r10 = t4;

    // 0x180a9e772: shr r10, cl
    r10 = t5;

    // 0x180a9e782: xor r10, r14
    r10 = t6;

    // 0x180a9e785: imul r10, rsi
    r10 = t7;

    // 0x180a9e793: mov rsi, r11
    rsi = v2805;

    // 0x180a9e796: xor rsi, rdx
    rsi = t8;

    // 0x180a9e799: imul rsi, rdx
    rsi = t9;

    // 0x180a9e79d: mov rcx, rsi
    rcx = v3387;

    // 0x180a9e7a0: shr rcx, 0x3c
    rcx = t10;

    // 0x180a9e7a4: mov r14, rsi
    r14 = v3387;

    // 0x180a9e7a7: shr r14, 0x20
    r14 = t11;

    // 0x180a9e7ab: shr r14, cl
    r14 = t12;

    // 0x180a9e7b8: mov r8, r11
    r8 = v2805;

    // 0x180a9e7bb: xor r8, r15
    r8 = t13;

    // 0x180a9e7be: imul r8, r15
    r8 = t14;

    // 0x180a9e7c2: mov rcx, r8
    rcx = v3427;

    // 0x180a9e7c5: shr rcx, 0x3c
    rcx = t15;

    // 0x180a9e7c9: mov rax, r8
    rax = v3427;

    // 0x180a9e7cc: shr rax, 0x20
    rax = t16;

    // 0x180a9e7d0: shr rax, cl
    rax = t17;

    // 0x180a9e7d3: xor r14, rsi
    r14 = t18;

    // 0x180a9e7d6: imul r14, rdx
    r14 = t19;

    // 0x180a9e7da: xor rax, r8
    rax = t20;

    // 0x180a9e7dd: imul rax, r15
    rax = t21;

    // 0x180a9e7e1: xor rax, r10
    rax = t22;

    // 0x180a9e7ee: xor r15, rax
    r15 = t23;

    // 0x180a9e7fb: mov rdx, r11
    rdx = v2805;

    // 0x180a9e7fe: xor rdx, rax
    rdx = t24;

    // 0x180a9e801: imul rdx, rax
    rdx = t25;

    // 0x180a9e805: mov rcx, rdx
    rcx = v3505;

    // 0x180a9e808: shr rcx, 0x3c
    rcx = t26;

    // 0x180a9e80c: mov rsi, rdx
    rsi = v3505;

    // 0x180a9e80f: shr rsi, 0x20
    rsi = t27;

    // 0x180a9e813: shr rsi, cl
    rsi = t28;

    // 0x180a9e816: xor rsi, rdx
    rsi = t29;

    // 0x180a9e819: imul rsi, rax
    rsi = t30;

    // 0x180a9e81d: xor rsi, r10
    rsi = t31;

    // 0x180a9e82a: xor rax, rsi
    rax = t32;

    // 0x180a9e835: xor r14, r10
    r14 = t33;

    // 0x180a9e846: add rsi, r14
    rsi = t34;

    // 0x180a9e84b: or rax, r15
    rax = t35;

    // 0x180a9e855: mov rax, qword ptr [r9 + r14]
    rax = v3164;

    // 0x180a9e85d: sete dl
    rdx = t36;

    // 0x180a9e86a: xor r11, rax
    r11 = t37;

    // 0x180a9e86d: imul r11, rax
    r11 = t38;

    // 0x180a9e871: mov rcx, r11
    rcx = v3637;

    // 0x180a9e874: shr rcx, 0x3c
    rcx = t39;

    // 0x180a9e878: mov r8, r11
    r8 = v3637;

    // 0x180a9e87b: shr r8, 0x20
    r8 = t40;

    // 0x180a9e87f: shr r8, cl
    r8 = t41;

    // 0x180a9e886: xor r8, r11
    r8 = t42;

    // 0x180a9e889: imul r8, rax
    r8 = t43;

    // 0x180a9e88d: xor r8, r10
    r8 = t44;

    // 0x180a9e89f: sete cl
    rcx = t45;

    // 0x180a9e8a2: mov r13, rcx
    r13 = v3712;

    // 0x180a9e8af: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180a9e8b3: mov r8, r14
    r8 = v3718;

    // 0x180a9e8b6: xor r8, rax
    r8 = t46;

    // 0x180a9e8b9: imul r8, rax
    r8 = t47;

    // 0x180a9e8bd: mov rcx, r8
    rcx = v3729;

    // 0x180a9e8c0: shr rcx, 0x3c
    rcx = t48;

    // 0x180a9e8c4: mov rdi, r8
    rdi = v3729;

    // 0x180a9e8c7: shr rdi, 0x20
    rdi = t49;

    // 0x180a9e8cb: shr rdi, cl
    rdi = t50;

    // 0x180a9e8ce: and r13d, edx
    r13 = t51;

    // 0x180a9e8d1: xor rdi, r8
    rdi = t52;

    // 0x180a9e8d4: imul rdi, rax
    rdi = t53;

    // 0x180a9e8e2: mov r8, r14
    r8 = v3718;

    // 0x180a9e8e5: xor r8, rdx
    r8 = t54;

    // 0x180a9e8e8: imul r8, rdx
    r8 = t55;

    // 0x180a9e8ec: mov rcx, r8
    rcx = v3788;

    // 0x180a9e8ef: shr rcx, 0x3c
    rcx = t56;

    // 0x180a9e8f3: mov rax, r8
    rax = v3788;

    // 0x180a9e8f6: shr rax, 0x20
    rax = t57;

    // 0x180a9e8fa: shr rax, cl
    rax = t58;

    // 0x180a9e8fd: xor rax, r8
    rax = t59;

    // 0x180a9e900: imul rax, rdx
    rax = t60;

    // 0x180a9e904: xor rdi, rax
    rdi = t61;

    // 0x180a9e911: xor rdx, rdi
    rdx = t62;

    // 0x180a9e91e: mov r9, r14
    r9 = v3718;

    // 0x180a9e921: xor r9, r8
    r9 = t63;

    // 0x180a9e924: imul r9, r8
    r9 = t64;

    // 0x180a9e928: mov rcx, r9
    rcx = v3855;

    // 0x180a9e92b: shr rcx, 0x3c
    rcx = t65;

    // 0x180a9e92f: mov rdi, r9
    rdi = v3855;

    // 0x180a9e932: shr rdi, 0x20
    rdi = t66;

    // 0x180a9e936: shr rdi, cl
    rdi = t67;

    // 0x180a9e939: xor rdi, r9
    rdi = t68;

    // 0x180a9e93c: imul rdi, r8
    rdi = t69;

    // 0x180a9e940: xor rdi, rax
    rdi = t70;

    // 0x180a9e94d: mov r9, r14
    r9 = v3718;

    // 0x180a9e950: xor r9, r8
    r9 = t71;

    // 0x180a9e953: imul r9, r8
    r9 = t72;

    // 0x180a9e957: mov rcx, r9
    rcx = v3913;

    // 0x180a9e95a: shr rcx, 0x3c
    rcx = t73;

    // 0x180a9e95e: mov r10, r9
    r10 = v3913;

    // 0x180a9e961: shr r10, 0x20
    r10 = t74;

    // 0x180a9e965: shr r10, cl
    r10 = t75;

    // 0x180a9e972: xor rcx, rdi
    rcx = t76;

    // 0x180a9e975: or rcx, rdx
    rcx = t77;

    // 0x180a9e978: xor r10, r9
    r10 = t78;

    // 0x180a9e97b: imul r10, r8
    r10 = t79;

    // 0x180a9e97f: xor r10, rax
    r10 = t80;

    // 0x180a9e98c: xor rdx, r10
    rdx = t81;

    // 0x180a9e98f: imul rsi, r13
    rsi = t82;

    // 0x180a9e993: mov r15, qword ptr [rbp - 0x50]
    r15 = v2835;

    // 0x180a9e9a7: sub rdi, rsi
    rdi = t83;

    // 0x180a9e9b1: or rdx, rcx
    rdx = t84;

    // 0x180a9e9b4: sete r10b
    r10 = t85;

    // 0x180a9e9c2: mov r9, r14
    r9 = v3718;

    // 0x180a9e9c5: xor r9, r8
    r9 = t86;

    // 0x180a9e9c8: imul r9, r8
    r9 = t87;

    // 0x180a9e9cc: mov rcx, r9
    rcx = v4041;

    // 0x180a9e9cf: shr rcx, 0x3c
    rcx = t88;

    // 0x180a9e9d3: mov rdx, r9
    rdx = v4041;

    // 0x180a9e9d6: shr rdx, 0x20
    rdx = t89;

    // 0x180a9e9da: shr rdx, cl
    rdx = t90;

    // 0x180a9e9e0: xor rdx, r9
    rdx = t91;

    // 0x180a9e9e3: imul rdx, r8
    rdx = t92;

    // 0x180a9e9e7: xor rdx, rax
    rdx = t93;

    // 0x180a9e9ea: mov rax, rdx
    rax = v4088;

    // 0x180a9e9ed: sub rax, rsi
    rax = t94;

    // 0x180a9e9f0: sub rax, rdi
    rax = v4097;

    // 0x180a9e9fd: add rcx, rax
    rcx = t95;

    // 0x180a9ea00: add rsi, qword ptr [rbp - 0x38]
    rsi = t96;

    // 0x180a9ea04: add rsi, rdi
    rsi = v4123;

    // 0x180a9ea11: add rax, rsi
    rax = t97;

    // 0x180a9ea18: add rax, rcx
    rax = v4141;

    // 0x180a9ea1b: mov r9, rax
    r9 = v4153;

    // 0x180a9ea2c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2822;

    // 0x180a9ea30: mov rsi, rdi
    rsi = v4176;

    // 0x180a9ea33: and rsi, rcx
    rsi = t98;

    // 0x180a9ea36: add rsi, rsi
    rsi = t99;

    // 0x180a9ea39: lea rax, [rdi + rcx]
    rax = t100;

    // 0x180a9ea3d: mov r8, rdi
    r8 = v4176;

    // 0x180a9ea40: mov rdi, rax
    rdi = v4195;

    // 0x180a9ea43: sub rax, rsi
    rax = t101;

    // 0x180a9ea50: and rdi, rsi
    rdi = t102;

    // 0x180a9ea53: and rax, rsi
    rax = t103;

    // 0x180a9ea56: mov rsi, r8
    rsi = v4197;

    // 0x180a9ea59: shr rsi, 0x27
    rsi = t104;

    // 0x180a9ea5d: shr r8, 0x26
    r8 = t105;

    // 0x180a9ea61: and r8d, 0x46a0ca
    r8 = t106;

    // 0x180a9ea6d: seta bl
    rbx = t107;

    // 0x180a9ea70: or ebx, r8d
    rbx = t108;

    // 0x180a9ea76: adc esi, 0
    rsi = t109;

    // 0x180a9ea79: sub esi, ebx
    rsi = t110;

    // 0x180a9ea7b: add esi, 0x235065
    rsi = t111;

    // 0x180a9ea81: shl rsi, 0x27
    rsi = t112;

    // 0x180a9ea85: or rsi, rax
    rsi = t113;

    // 0x180a9ea92: imul rax, rsi
    rax = t114;

    // 0x180a9ea96: sub rsi, r14
    rsi = t115;

    // 0x180a9ea9d: sub rax, r14
    rax = t116;

    // 0x180a9eaa0: sub rax, rsi
    rax = v4341;

    // 0x180a9eaa7: add rax, rsi
    rax = v4337;

    // 0x180a9eaaa: add rax, r14
    rax = v3718;

    // 0x180a9eaee: sub rdx, qword ptr [rbp - 0x20]
    rdx = t117;

    // 0x180a9eafc: add rax, rdx
    rax = t118;

    // 0x180a9eaff: mov rcx, rax
    rcx = v4454;

    // 0x180a9eb02: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2927;

    // 0x180a9eb06: mov rax, qword ptr [rbp - 0x10]
    rax = v2897;

    // 0x180a9eb0a: sub rax, rdx
    rax = t119;

    // 0x180a9eb0d: mov rsi, r13
    rsi = v3759;

    // 0x180a9eb10: imul rax, r13
    rax = t120;

    // 0x180a9eb14: add rax, rdx
    rax = t121;

    // 0x180a9eb29: sub r8, rax
    r8 = t122;

    // 0x180a9eb30: sub r13, rax
    r13 = t123;

    // 0x180a9eb33: sub r13, r8
    r13 = v4519;

    // 0x180a9eb44: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3297;

    // 0x180a9eb4c: mov rax, qword ptr [rbp - 0x30]
    rax = v2953;

    // 0x180a9eb50: sub rdi, rax
    rdi = v4541;

    // 0x180a9eb57: sub rdx, rax
    rdx = v4543;

    // 0x180a9eb5a: sub rdx, rdi
    rdx = v4561;

    // 0x180a9eb73: imul rcx, rsi
    rcx = t124;

    // 0x180a9eb77: mov rbx, rsi
    rbx = v4476;

    // 0x180a9eb88: add rsi, rcx
    rsi = t125;

    // 0x180a9eb8f: sub rcx, rsi
    rcx = v4598;

    // 0x180a9eb9c: add rcx, rax
    rcx = t126;

    // 0x180a9eba3: or r10, r11
    r10 = v3993;

    // 0x180a9ebc0: mov r15, qword ptr [rbp - 0x78]
    r15 = v2940;

    // 0x180a9ebc4: xor r14, r15
    r14 = t127;

    // 0x180a9ebc7: mov r9, qword ptr [rbp - 0x18]
    r9 = v2822;

    // 0x180a9ebcb: mov r11, r9
    r11 = v4686;

    // 0x180a9ebce: sub r11, r14
    r11 = t128;

    // 0x180a9ebd1: imul r11, rbx
    r11 = t129;

    // 0x180a9ebd5: mov rbx, rax
    rbx = v4669;

    // 0x180a9ebd8: sub rbx, r14
    rbx = t130;

    // 0x180a9ebdb: add r14, r11
    r14 = t131;

    // 0x180a9ebde: sub rbx, r11
    rbx = t132;

    // 0x180a9ebe5: add rbx, r14
    rbx = v4712;

    // 0x180a9ebed: mov r11, qword ptr [rbp - 0x10]
    r11 = v4482;

    // 0x180a9ebf1: add r11, r8
    r11 = v4751;

    // 0x180a9ebf4: add r13, r11
    r13 = v4753;

    // 0x180a9ebff: mov r8, qword ptr [rbp - 0x80]
    r8 = v2914;

    // 0x180a9ec03: mov r11, qword ptr [rbp - 0x68]
    r11 = v3613;

    // 0x180a9ec07: sub r11, r8
    r11 = t133;

    // 0x180a9ec0e: add r11, r8
    r11 = v4780;

    // 0x180a9ec19: mov r8, qword ptr [rbp - 0x28]
    r8 = v2927;

    // 0x180a9ec1d: sub rax, r8
    rax = t134;

    // 0x180a9ec24: add rax, r8
    rax = v4815;

    // 0x180a9ec2f: sub r9, r15
    r9 = t135;

    // 0x180a9ec36: add r9, r15
    r9 = v4677;

    // 0x180a9ec41: mov rax, qword ptr [rbp - 0x30]
    rax = v2953;

    // 0x180a9ec45: add rax, rdi
    rax = v4557;

    // 0x180a9ec48: add rdx, rax
    rdx = v4881;

    // 0x180a9ec53: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3569;

    // 0x180a9ec57: add rdx, qword ptr [rbp - 0x38]
    rdx = t136;

    // 0x180a9ec65: add rax, rdx
    rax = t137;

    // 0x180a9ec68: add rax, qword ptr [rbp - 8]
    rax = v4920;

    // 0x180a9ec74: mov rax, qword ptr [rbp - 0x40]
    rax = v4476;

    // 0x180a9ec82: imul rax, rdx
    rax = t138;

    // 0x180a9ec86: add rax, qword ptr [rbp - 0x70]
    rax = t139;

    // 0x180a9ec8a: add rax, rsi
    rax = v4955;

    // 0x180a9ec8d: add rax, rcx
    rax = v4963;

    // 0x180a9ec90: add rax, qword ptr [rbp - 0x48]
    rax = t140;

    // 0x180a9ec9e: add rcx, rax
    rcx = t141;

    // 0x180a9eca8: pop rbp
    rbp = v2057;

    // 0x1803e4025: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4369;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4732;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4761;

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
    r9 = v4796;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v4829;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v4860;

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
    rax = v4889;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v5037;

    // 0x18019f210: mov r8, rcx
    r8 = v5037;

    // 0x18019f213: imul r8, rax
    r8 = t142;

    // 0x18019f217: mov r14, r8
    r14 = v5175;

    // 0x18019f21a: shr r14, 0x20
    r14 = t143;

    // 0x18019f21e: mov rcx, r8
    rcx = v5175;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t144;

    // 0x18019f225: shr r14, cl
    r14 = t145;

    // 0x18019f228: mov rsi, rdx
    rsi = v5039;

    // 0x18019f22b: xor r14, r8
    r14 = t146;

    // 0x18019f22e: imul r14, rax
    r14 = t147;

    // 0x18019f232: xor r14, rdi
    r14 = t148;

    // 0x18019f23f: imul rax, r14
    rax = t149;

    // 0x18019f24a: neg rax
    rax = t150;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t151;

    // 0x18019f266: neg rax
    rax = t152;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t153;

    // 0x18019f282: neg rax
    rax = t154;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t155;

    // 0x18019f2a1: xor r8, rdi
    r8 = t156;

    // 0x18019f2a4: xor r8, rax
    r8 = t157;

    // 0x18019f2b1: imul rax, r14
    rax = t158;

    // 0x18019f2bc: sub r9, rax
    r9 = t159;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee7f = t167;
    *(uint8_t*)0x7fff001fee7e = t168;
    *(uint8_t*)0x7fff001fee7d = t169;
    *(uint8_t*)0x7fff001fee7c = t170;
    *(uint8_t*)0x7fff001fee7b = t171;
    *(uint8_t*)0x7fff001fee7a = t172;
    *(uint8_t*)0x7fff001fee79 = t173;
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
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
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
    *(uint8_t*)0x7fff001feebf = t181;
    *(uint8_t*)0x7fff001feebe = t182;
    *(uint8_t*)0x7fff001feebd = t183;
    *(uint8_t*)0x7fff001feebc = t184;
    *(uint8_t*)0x7fff001feebb = t185;
    *(uint8_t*)0x7fff001feeba = t186;
    *(uint8_t*)0x7fff001feeb9 = t187;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t188;
    *(uint8_t*)0x7fff001feec6 = t189;
    *(uint8_t*)0x7fff001feec5 = t190;
    *(uint8_t*)0x7fff001feec4 = t191;
    *(uint8_t*)0x7fff001feec3 = t192;
    *(uint8_t*)0x7fff001feec2 = t193;
    *(uint8_t*)0x7fff001feec1 = t194;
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
    *(uint8_t*)0x7fff001feee7 = t195;
    *(uint8_t*)0x7fff001feee6 = t196;
    *(uint8_t*)0x7fff001feee5 = t197;
    *(uint8_t*)0x7fff001feee4 = t198;
    *(uint8_t*)0x7fff001feee3 = t199;
    *(uint8_t*)0x7fff001feee2 = t200;
    *(uint8_t*)0x7fff001feee1 = t201;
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
    *(uint8_t*)0x7fff001feeff = t202;
    *(uint8_t*)0x7fff001feefe = t203;
    *(uint8_t*)0x7fff001feefd = t204;
    *(uint8_t*)0x7fff001feefc = t205;
    *(uint8_t*)0x7fff001feefb = t206;
    *(uint8_t*)0x7fff001feefa = t207;
    *(uint8_t*)0x7fff001feef9 = t208;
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
    *(uint8_t*)0x7fff001fef0f = t209;
    *(uint8_t*)0x7fff001fef0e = t210;
    *(uint8_t*)0x7fff001fef0d = t211;
    *(uint8_t*)0x7fff001fef0c = t212;
    *(uint8_t*)0x7fff001fef0b = t213;
    *(uint8_t*)0x7fff001fef0a = t214;
    *(uint8_t*)0x7fff001fef09 = t215;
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
    *(uint8_t*)0x7fff001fef37 = t216;
    *(uint8_t*)0x7fff001fef36 = t217;
    *(uint8_t*)0x7fff001fef35 = t218;
    *(uint8_t*)0x7fff001fef34 = t219;
    *(uint8_t*)0x7fff001fef33 = t220;
    *(uint8_t*)0x7fff001fef32 = t221;
    *(uint8_t*)0x7fff001fef31 = t222;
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
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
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
    *(uint8_t*)0x7fff001fef7f = t230;
    *(uint8_t*)0x7fff001fef7e = t231;
    *(uint8_t*)0x7fff001fef7d = t232;
    *(uint8_t*)0x7fff001fef7c = t233;
    *(uint8_t*)0x7fff001fef7b = t234;
    *(uint8_t*)0x7fff001fef7a = t235;
    *(uint8_t*)0x7fff001fef79 = t236;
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
    *(uint8_t*)0x7fff001fefbf = t237;
    *(uint8_t*)0x7fff001fefbe = t238;
    *(uint8_t*)0x7fff001fefbd = t239;
    *(uint8_t*)0x7fff001fefbc = t240;
    *(uint8_t*)0x7fff001fefbb = t241;
    *(uint8_t*)0x7fff001fefba = t242;
    *(uint8_t*)0x7fff001fefb9 = t243;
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

    // 0x18039b66d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e15ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e15cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a9e573: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a9e582: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xc9;
    *(uint8_t*)0x7fff001fedfe = 0x3b;
    *(uint8_t*)0x7fff001fedfd = 0x9;
    *(uint8_t*)0x7fff001fedfc = 0x48;
    *(uint8_t*)0x7fff001fedfb = 0xd1;
    *(uint8_t*)0x7fff001fedfa = 0x3e;
    *(uint8_t*)0x7fff001fedf9 = 0x49;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180a9e590: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t244;
    *(uint8_t*)0x7fff001fedde = t245;
    *(uint8_t*)0x7fff001feddd = t246;
    *(uint8_t*)0x7fff001feddc = t247;
    *(uint8_t*)0x7fff001feddb = t248;
    *(uint8_t*)0x7fff001fedda = t249;
    *(uint8_t*)0x7fff001fedd9 = t250;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x180a9e59e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t251;
    *(uint8_t*)0x7fff001fee1e = t252;
    *(uint8_t*)0x7fff001fee1d = t253;
    *(uint8_t*)0x7fff001fee1c = t254;
    *(uint8_t*)0x7fff001fee1b = t255;
    *(uint8_t*)0x7fff001fee1a = t256;
    *(uint8_t*)0x7fff001fee19 = t257;
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x180a9e5b6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9d0db78f1524736c;

    // 0x180a9e5f6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x180a9e606: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v2914;

    // 0x180a9e612: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x180a9e61e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t279;
    *(uint8_t*)0x7fff001fedbe = t280;
    *(uint8_t*)0x7fff001fedbd = t281;
    *(uint8_t*)0x7fff001fedbc = t282;
    *(uint8_t*)0x7fff001fedbb = t283;
    *(uint8_t*)0x7fff001fedba = t284;
    *(uint8_t*)0x7fff001fedb9 = t285;
    *(uint64_t*)0x7fff001fedb8 = v2940;

    // 0x180a9e62a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2953;

    // 0x180a9e62e: mov qword ptr [rdi + r14], rdx
    *(uint8_t*)0x7fff001fedaf = t279;
    *(uint8_t*)0x7fff001fedae = t280;
    *(uint8_t*)0x7fff001fedad = t281;
    *(uint8_t*)0x7fff001fedac = t282;
    *(uint8_t*)0x7fff001fedab = t283;
    *(uint8_t*)0x7fff001fedaa = t284;
    *(uint8_t*)0x7fff001feda9 = t285;
    *(uint64_t*)0x7fff001feda8 = v2940;

    // 0x180a9e653: mov qword ptr [rdi + r14], r11
    *(uint8_t*)0x7fff001fedaf = t286;
    *(uint8_t*)0x7fff001fedae = t287;
    *(uint8_t*)0x7fff001fedad = t288;
    *(uint8_t*)0x7fff001fedac = t289;
    *(uint8_t*)0x7fff001fedab = t290;
    *(uint8_t*)0x7fff001fedaa = t291;
    *(uint8_t*)0x7fff001feda9 = t292;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180a9e678: mov qword ptr [rdi + r14], r10
    *(uint8_t*)0x7fff001fedaf = t272;
    *(uint8_t*)0x7fff001fedae = t273;
    *(uint8_t*)0x7fff001fedad = t274;
    *(uint8_t*)0x7fff001fedac = t275;
    *(uint8_t*)0x7fff001fedab = t276;
    *(uint8_t*)0x7fff001fedaa = t277;
    *(uint8_t*)0x7fff001feda9 = t278;
    *(uint64_t*)0x7fff001feda8 = v2927;

    // 0x180a9e6b8: mov qword ptr [rdi + r14], r9
    *(uint64_t*)0x7fff001feda8 = v3091;

    // 0x180a9e6bf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x180a9e6ea: mov qword ptr [r10 + r14], rdx
    *(uint64_t*)0x7fff001feda8 = v3164;

    // 0x180a9e718: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x2a;
    *(uint8_t*)0x7fff001fede6 = 0x2e;
    *(uint8_t*)0x7fff001fede5 = 0x38;
    *(uint8_t*)0x7fff001fede4 = 0x4c;
    *(uint8_t*)0x7fff001fede3 = 0x61;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x180a9e73c: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3261;

    // 0x180a9e74c: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3297;

    // 0x180a9e838: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t293;
    *(uint8_t*)0x7fff001fee16 = t294;
    *(uint8_t*)0x7fff001fee15 = t295;
    *(uint8_t*)0x7fff001fee14 = t296;
    *(uint8_t*)0x7fff001fee13 = t297;
    *(uint8_t*)0x7fff001fee12 = t298;
    *(uint8_t*)0x7fff001fee11 = t299;
    *(uint64_t*)0x7fff001fee10 = v3569;

    // 0x180a9e859: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd4;
    *(uint8_t*)0x7fff001fedce = 0x5e;
    *(uint8_t*)0x7fff001fedcd = 0x1c;
    *(uint8_t*)0x7fff001fedcc = 0x13;
    *(uint8_t*)0x7fff001fedcb = 0x16;
    *(uint8_t*)0x7fff001fedca = 0xb9;
    *(uint8_t*)0x7fff001fedc9 = 0x3c;
    *(uint64_t*)0x7fff001fedc8 = v3613;

    // 0x180a9e882: mov qword ptr [rdi + r14], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3297;

    // 0x180a9e89c: cmp r8, rax
    *(bytes<0>*)<sym> = t300;

    // 0x180a9e8ce: and r13d, edx
    *(bytes<0>*)<sym> = t301;

    // 0x180a9ea1e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedee = t303;
    *(uint8_t*)0x7fff001feded = t304;
    *(uint8_t*)0x7fff001fedec = t305;
    *(uint8_t*)0x7fff001fedeb = t306;
    *(uint8_t*)0x7fff001fedea = t307;
    *(uint8_t*)0x7fff001fede9 = t308;
    *(uint64_t*)0x7fff001fede8 = v4153;

    // 0x180a9ea61: and r8d, 0x46a0ca
    *(bytes<0>*)<sym> = t309;

    // 0x180a9ea6a: cmp rax, rdi
    *(bytes<0>*)<sym> = t310;

    // 0x180a9ea70: or ebx, r8d
    *(bytes<0>*)<sym> = t311;

    // 0x180a9ea73: cmp rdi, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x180a9ea76: adc esi, 0
    *(bytes<0>*)<sym> = t313;

    // 0x180a9ea79: sub esi, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x180a9ea7b: add esi, 0x235065
    *(bytes<0>*)<sym> = t315;

    // 0x180a9eaad: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t316;
    *(uint8_t*)0x7fff001fee46 = t317;
    *(uint8_t*)0x7fff001fee45 = t318;
    *(uint8_t*)0x7fff001fee44 = t319;
    *(uint8_t*)0x7fff001fee43 = t320;
    *(uint8_t*)0x7fff001fee42 = t321;
    *(uint8_t*)0x7fff001fee41 = t322;
    *(uint64_t*)0x7fff001fee40 = v4161;

    // 0x180a9eab1: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t323;
    *(uint8_t*)0x7fff001fee7e = t324;
    *(uint8_t*)0x7fff001fee7d = t325;
    *(uint8_t*)0x7fff001fee7c = t326;
    *(uint8_t*)0x7fff001fee7b = t327;
    *(uint8_t*)0x7fff001fee7a = t328;
    *(uint8_t*)0x7fff001fee79 = t329;
    *(uint64_t*)0x7fff001fee78 = v4369;

    // 0x180a9eb17: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v4482;

    // 0x180a9eb65: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4581;

    // 0x180a9eb7a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t337;
    *(uint8_t*)0x7fff001fedf6 = t338;
    *(uint8_t*)0x7fff001fedf5 = t339;
    *(uint8_t*)0x7fff001fedf4 = t340;
    *(uint8_t*)0x7fff001fedf3 = t341;
    *(uint8_t*)0x7fff001fedf2 = t342;
    *(uint8_t*)0x7fff001fedf1 = t343;
    *(uint64_t*)0x7fff001fedf0 = v4476;

    // 0x180a9ebe8: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t344;
    *(uint8_t*)0x7fff001feebe = t345;
    *(uint8_t*)0x7fff001feebd = t346;
    *(uint8_t*)0x7fff001feebc = t347;
    *(uint8_t*)0x7fff001feebb = t348;
    *(uint8_t*)0x7fff001feeba = t349;
    *(uint8_t*)0x7fff001feeb9 = t350;
    *(uint64_t*)0x7fff001feeb8 = v4732;

    // 0x180a9ebf7: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t351;
    *(uint8_t*)0x7fff001feec6 = t352;
    *(uint8_t*)0x7fff001feec5 = t353;
    *(uint8_t*)0x7fff001feec4 = t354;
    *(uint8_t*)0x7fff001feec3 = t355;
    *(uint8_t*)0x7fff001feec2 = t356;
    *(uint8_t*)0x7fff001feec1 = t357;
    *(uint64_t*)0x7fff001feec0 = v4761;

    // 0x180a9ec11: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t358;
    *(uint8_t*)0x7fff001fef0e = t359;
    *(uint8_t*)0x7fff001fef0d = t360;
    *(uint8_t*)0x7fff001fef0c = t361;
    *(uint8_t*)0x7fff001fef0b = t362;
    *(uint8_t*)0x7fff001fef0a = t363;
    *(uint8_t*)0x7fff001fef09 = t364;
    *(uint64_t*)0x7fff001fef08 = v4796;

    // 0x180a9ec27: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v4829;

    // 0x180a9ec39: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v4860;

    // 0x180a9ec4b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v4889;

    // 0x180a9ec6c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v4928;

    // 0x1803e4028: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803e402d;

    // 0x1803e4035: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803e403a;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v5049;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v5065;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v5023;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v5079;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t414;
    *(uint8_t*)0x7fff001fefd6 = t415;
    *(uint8_t*)0x7fff001fefd5 = t416;
    *(uint8_t*)0x7fff001fefd4 = t417;
    *(uint8_t*)0x7fff001fefd3 = t418;
    *(uint8_t*)0x7fff001fefd2 = t419;
    *(uint8_t*)0x7fff001fefd1 = t420;
    *(uint64_t*)0x7fff001fefd0 = v5057;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0xcb2b227e8b2729ea: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t421;
    *(uint8_t*)0xb76797ab5128b52d = t421;

    // 0xcb2b227e8b2729ec: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t422;
    *(uint8_t*)0xb76797ab5128b52d = t422;

    // 0xcb2b227e8b2729ee: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t423;
    *(uint8_t*)0xb76797ab5128b52d = t423;

    // 0xcb2b227e8b2729f0: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t424;
    *(uint8_t*)0xb76797ab5128b52d = t424;

    // 0xcb2b227e8b2729f2: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t425;
    *(uint8_t*)0xb76797ab5128b52d = t425;

    // 0xcb2b227e8b2729f4: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t426;
    *(uint8_t*)0xb76797ab5128b52d = t426;

    // 0xcb2b227e8b2729f6: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t427;
    *(uint8_t*)0xb76797ab5128b52d = t427;

    // 0xcb2b227e8b2729f8: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t428;
    *(uint8_t*)0xb76797ab5128b52d = t428;

    // 0xcb2b227e8b2729fa: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t429;
    *(uint8_t*)0xb76797ab5128b52d = t429;

    // 0xcb2b227e8b2729fc: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t430;
    *(uint8_t*)0xb76797ab5128b52d = t430;

    // 0xcb2b227e8b2729fe: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t431;
    *(uint8_t*)0xb76797ab5128b52d = t431;

    // 0xcb2b227e8b272a00: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t432;
    *(uint8_t*)0xb76797ab5128b52d = t432;

    // 0xcb2b227e8b272a02: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t433;
    *(uint8_t*)0xb76797ab5128b52d = t433;

    // 0xcb2b227e8b272a04: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t434;
    *(uint8_t*)0xb76797ab5128b52d = t434;

    // 0xcb2b227e8b272a06: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t435;
    *(uint8_t*)0xb76797ab5128b52d = t435;

    // 0xcb2b227e8b272a08: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t436;
    *(uint8_t*)0xb76797ab5128b52d = t436;

    // 0xcb2b227e8b272a0a: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t437;
    *(uint8_t*)0xb76797ab5128b52d = t437;

    // 0xcb2b227e8b272a0c: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t438;
    *(uint8_t*)0xb76797ab5128b52d = t438;

    // 0xcb2b227e8b272a0e: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t439;
    *(uint8_t*)0xb76797ab5128b52d = t439;

    // 0xcb2b227e8b272a10: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t440;
    *(uint8_t*)0xb76797ab5128b52d = t440;

    // 0xcb2b227e8b272a12: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t441;
    *(uint8_t*)0xb76797ab5128b52d = t441;

    // 0xcb2b227e8b272a14: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t442;
    *(uint8_t*)0xb76797ab5128b52d = t442;

    // 0xcb2b227e8b272a16: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t443;
    *(uint8_t*)0xb76797ab5128b52d = t443;

    // 0xcb2b227e8b272a18: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t444;
    *(uint8_t*)0xb76797ab5128b52d = t444;

    // 0xcb2b227e8b272a1a: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t445;
    *(uint8_t*)0xb76797ab5128b52d = t445;

    // 0xcb2b227e8b272a1c: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t446;
    *(uint8_t*)0xb76797ab5128b52d = t446;

    // 0xcb2b227e8b272a1e: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t447;
    *(uint8_t*)0xb76797ab5128b52d = t447;

    // 0xcb2b227e8b272a20: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t448;
    *(uint8_t*)0xb76797ab5128b52d = t448;

    // 0xcb2b227e8b272a22: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t449;
    *(uint8_t*)0xb76797ab5128b52d = t449;

    // 0xcb2b227e8b272a24: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t450;
    *(uint8_t*)0xb76797ab5128b52d = t450;

    // 0xcb2b227e8b272a26: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t451;
    *(uint8_t*)0xb76797ab5128b52d = t451;

    // 0xcb2b227e8b272a28: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t452;
    *(uint8_t*)0xb76797ab5128b52d = t452;

    // 0xcb2b227e8b272a2a: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t453;
    *(uint8_t*)0xb76797ab5128b52d = t453;

    // 0xcb2b227e8b272a2c: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t454;
    *(uint8_t*)0xb76797ab5128b52d = t454;

    // 0xcb2b227e8b272a2e: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t455;
    *(uint8_t*)0xb76797ab5128b52d = t455;

    // 0xcb2b227e8b272a30: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t456;
    *(uint8_t*)0xb76797ab5128b52d = t456;

    // 0xcb2b227e8b272a32: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t457;
    *(uint8_t*)0xb76797ab5128b52d = t457;

    // 0xcb2b227e8b272a34: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t458;
    *(uint8_t*)0xb76797ab5128b52d = t458;

    // 0xcb2b227e8b272a36: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t459;
    *(uint8_t*)0xb76797ab5128b52d = t459;

    // 0xcb2b227e8b272a38: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t460;
    *(uint8_t*)0xb76797ab5128b52d = t460;

    // 0xcb2b227e8b272a3a: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t461;
    *(uint8_t*)0xb76797ab5128b52d = t461;

    // 0xcb2b227e8b272a3c: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t462;
    *(uint8_t*)0xb76797ab5128b52d = t462;

    // 0xcb2b227e8b272a3e: add byte ptr [rax], al
    *(uint8_t*)0xb76797ab5128b52d = t463;
    *(uint8_t*)0xb76797ab5128b52d = t463;
```
