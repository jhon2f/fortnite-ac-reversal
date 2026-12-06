# Devirtualized pseudocode — chain driver_14047204a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047204a` |
| seed | `0x61a470c77bf1409` |
| insns_emulated | `3290` |
| expected_insns | `591` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57bebebd048df9c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 600 |
| raw mem_writes | 6197 |
| stmts after lifting | 1669 |
| constant-only writes before fold | 822 |
| constant-only writes after fold  | 822 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 349 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x57bebebd048de568
   rcx = 0x4a34dee24b47fd5e
   rdx = 0x93ac86566e213664
   r12 = 0x600000000400
   r13 = 0x280
   rsp = 0x7fff001fefa8
   rip = 0x57bebebd048df9c6
```

## CSE common sub-expressions

```
    t1 = (v3198 - v2881)
    t2 = concat(v3044, v3045, v3046, v3047, v3158, v3159, v3160, v3161)
    t3 = (v3264 - v3256)
    t4 = (v3274 + v3266)
    t5 = (v3302 ^ v3300)
    t6 = (v3304 * v3300)
    t7 = (v3315 >> 0x3c)
    t8 = (v3341 >> 0x20)
    t9 = zext<?>(v3352)
   t10 = (v3345 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
   t11 = (v3383 ^ v3381)
   t12 = (v3385 * v3381)
   t13 = (v3396 >> 0x3c)
   t14 = (v3405 >> 0x20)
   t15 = zext<?>(v3416)
   t16 = (v3409 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t17 = (v3355 ^ v3311)
   t18 = (v3426 * v3300)
   t19 = (v3419 ^ v3392)
   t20 = (v3437 * v3381)
   t21 = (v3450 ^ v3448)
   t22 = (v3452 * v3448)
   t23 = (v3463 >> 0x3c)
   t24 = (v3472 >> 0x20)
   t25 = zext<?>(v3483)
   t26 = (v3476 >> (zext<64>(extract<7:0>(v3465)) & 0x3f))
   t27 = (v3486 ^ v3459)
   t28 = (v3493 * v3448)
   t29 = (v3504 ^ v3433)
   t30 = (v3524 + v3506)
   t31 = (v3500 ^ v3433)
   t32 = (v3541 ^ v3534)
   t33 = concat(0x0, ((v3555 == 0) ? 0x1 : 0x0))
   t34 = (v3572 ^ v3570)
   t35 = (v3574 * v3570)
   t36 = (v3585 >> 0x3c)
   t37 = (v3594 >> 0x20)
   t38 = zext<?>(v3605)
   t39 = (v3598 >> (zext<64>(extract<7:0>(v3587)) & 0x3f))
   t40 = (v3608 ^ v3581)
   t41 = (v3615 * v3570)
   t42 = (v3622 ^ v3433)
   t43 = (v3633 ^ v3626)
   t44 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t45 = (v3642 | v3550)
   t46 = concat(0x0, ((v3674 == 1) ? 0x1 : 0x0))
   t47 = (v3028 ^ v3678)
   t48 = (v3680 * v3678)
   t49 = (v3691 >> 0x3c)
   t50 = (v3700 >> 0x20)
   t51 = zext<?>(v3711)
   t52 = (v3704 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t53 = (v3714 ^ v3687)
   t54 = (v3721 * v3678)
   t55 = (v3728 ^ v3433)
   t56 = concat(0x0, ((v3761 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v3761 == 1) ? 0x1 : 0x0))
   t58 = (v3780 ^ v3778)
   t59 = (v3782 * v3778)
   t60 = (v3793 >> 0x3c)
   t61 = (v3830 >> 0x2)
   t62 = zext<?>(v3841)
   t63 = (v3834 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t64 = zext<?>(v3851)
   t65 = (v3844 ^ v3789)
   t66 = (v3859 * v3778)
   t67 = (v3872 ^ v3870)
   t68 = (v3874 * v3870)
   t69 = (v3885 >> 0x3c)
   t70 = (v3894 >> 0x2)
   t71 = zext<?>(v3905)
   t72 = (v3898 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t73 = (v3908 ^ v3881)
   t74 = (v3915 * v3870)
   t75 = (v3922 ^ v3866)
   t76 = (v3933 ^ v3926)
   t77 = (v3944 ^ v3942)
   t78 = (v3946 * v3942)
   t79 = (v3957 >> 0x3c)
   t80 = (v3966 >> 0x2)
   t81 = zext<?>(v3977)
   t82 = (v3970 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t83 = (v3980 ^ v3953)
   t84 = (v3987 * v3942)
   t85 = (v3994 ^ v3866)
   t86 = (v4005 ^ v3998)
   t87 = (v3526 * v3852)
   t88 = (v4038 - v4014)
   t89 = (v4007 | v3935)
   t90 = concat(0x750be53118cc0f, ((v4057 == 1) ? 0x1 : 0x0))
   t91 = (v4063 ^ v4061)
   t92 = (v4065 * v4061)
   t93 = (v4076 >> 0x3c)
   t94 = (v4085 >> 0x2)
   t95 = zext<?>(v4096)
   t96 = (v4089 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t97 = (v4099 ^ v4072)
   t98 = (v4106 * v4061)
   t99 = (v4113 ^ v3866)
  t100 = concat(0x0, ((v4146 == 1) ? 0x1 : 0x0))
  t101 = (v3212 ^ v4159)
  t102 = (v4161 * v4159)
  t103 = (v4172 >> 0x3c)
  t104 = (v4181 >> 0x2)
  t105 = zext<?>(v4192)
  t106 = (v4185 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
  t107 = (v4195 ^ v4168)
  t108 = (v4202 * v4159)
  t109 = (v4209 ^ v3866)
  t110 = (v4231 - v4014)
  t111 = (v4249 + v4241)
  t112 = (v4014 + v2792)
  t113 = (v4275 + v4267)
  t114 = (v4312 & v4308)
  t115 = (v4314 + v4314)
  t116 = (v4310 + v4308)
  t117 = (v4329 - v4321)
  t118 = (v4331 & v4341)
  t119 = (v4350 >> 0x26)
  t120 = (v4310 >> 0x25)
  t121 = zext<?>(v4366)
  t122 = (v4333 & v4341)
  t123 = concat(0x0, (((~(v4390) & ~(v4394)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v4398)
  t125 = zext<?>(v4414)
  t126 = zext<?>(v4423)
  t127 = zext<?>(v4432)
  t128 = (v4433 << 0x26)
  t129 = (v4441 | v4374)
  t130 = (v4455 * v4457)
  t131 = (v4459 - v4448)
  t132 = (v4463 * v3852)
  t133 = (v4471 + v4448)
  t134 = (v4504 - v4475)
  t135 = (v4496 + v4506)
  t136 = (v4526 - v4475)
  t137 = (v4849 * v4851)
  t138 = (v4853 - v4842)
  t139 = (v4857 * v3852)
  t140 = (v4865 + v4842)
  t141 = (v4900 + v4907)
  t142 = (v4907 - v4869)
  t143 = (v4888 + v4917)
  t144 = (v4939 - v4869)
  t145 = (v4988 * v4990)
  t146 = (v5030 - v5021)
  t147 = (v5040 + v5032)
  t148 = (v5086 + v5092)
  t149 = (v5119 | v3649)
  t150 = (v5121 | v5130)
  t151 = (v5153 * v5151)
  t152 = (v5159 + v5155)
  t153 = (v5184 - v4909)
  t154 = (v5194 * v5196)
  t155 = (v5198 + v5186)
  t156 = (v5202 * v3852)
  t157 = (v5214 * v3852)
  t158 = (v5220 * v3852)
  t159 = (v5186 + v5233)
  t160 = (v5226 * v5235)
  t161 = (v5241 * v5233)
  t162 = (v5243 + v5186)
  t163 = (v5247 - v5237)
  t164 = (v5267 + v4909)
  t165 = (v5237 + v5269)
  t166 = (v5304 * v5306)
  t167 = (v5092 - v5335)
  t168 = (v5349 * v5335)
  t169 = (v5052 - v4909)
  t170 = (v5394 - v5210)
  t171 = (v5410 + v5402)
  t172 = (v5420 * v5196)
  t173 = (v5422 + v5186)
  t174 = (v5426 - v5210)
  t175 = (v5210 + v5269)
  t176 = (v5497 + v4213)
  t177 = (v5553 + v3506)
  t178 = (v5580 + v5222)
  t179 = (v5602 + v5594)
  t180 = (v5216 + v2937)
  t181 = (v5632 + v4289)
  t182 = (v5648 + v5640)
  t183 = (v5826 * v5824)
  t184 = (v5832 >> 0x20)
  t185 = (v5841 >> 0x3c)
  t186 = (v5834 >> (zext<64>(extract<7:0>(v5843)) & 0x3f))
  t187 = (v5850 ^ v5828)
  t188 = (v5857 * v5824)
  t189 = (v5864 ^ v5820)
  t190 = (v5888 * v5868)
  t191 = (v5894 ^ v5820)
  t192 = (v5896 ^ v5890)
  t193 = (v5868 * v5822)
  t194 = (v5914 - v5910)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2805)
  t280 = extract<55:48>(v2805)
  t281 = extract<47:40>(v2805)
  t282 = extract<39:32>(v2805)
  t283 = extract<31:24>(v2805)
  t284 = extract<23:16>(v2805)
  t285 = extract<15:8>(v2805)
  t286 = extract<63:56>(v2818)
  t287 = extract<55:48>(v2818)
  t288 = extract<47:40>(v2818)
  t289 = extract<39:32>(v2818)
  t290 = extract<31:24>(v2818)
  t291 = extract<23:16>(v2818)
  t292 = extract<15:8>(v2818)
  t293 = extract<63:56>(v2831)
  t294 = extract<55:48>(v2831)
  t295 = extract<47:40>(v2831)
  t296 = extract<39:32>(v2831)
  t297 = extract<31:24>(v2831)
  t298 = extract<23:16>(v2831)
  t299 = extract<15:8>(v2831)
  t300 = extract<63:56>(v2920)
  t301 = extract<55:48>(v2920)
  t302 = extract<47:40>(v2920)
  t303 = extract<39:32>(v2920)
  t304 = extract<31:24>(v2920)
  t305 = extract<23:16>(v2920)
  t306 = extract<15:8>(v2920)
  t307 = extract<63:56>(v2950)
  t308 = extract<55:48>(v2950)
  t309 = extract<47:40>(v2950)
  t310 = extract<39:32>(v2950)
  t311 = extract<31:24>(v2950)
  t312 = extract<23:16>(v2950)
  t313 = extract<15:8>(v2950)
  t314 = extract<63:56>(v2976)
  t315 = extract<55:48>(v2976)
  t316 = extract<47:40>(v2976)
  t317 = extract<39:32>(v2976)
  t318 = extract<31:24>(v2976)
  t319 = extract<23:16>(v2976)
  t320 = extract<15:8>(v2976)
  t321 = extract<63:56>(v2989)
  t322 = extract<55:48>(v2989)
  t323 = extract<47:40>(v2989)
  t324 = extract<39:32>(v2989)
  t325 = extract<31:24>(v2989)
  t326 = extract<23:16>(v2989)
  t327 = extract<15:8>(v2989)
  t328 = extract<63:56>(v3002)
  t329 = extract<55:48>(v3002)
  t330 = extract<47:40>(v3002)
  t331 = extract<39:32>(v3002)
  t332 = extract<31:24>(v3002)
  t333 = extract<23:16>(v3002)
  t334 = extract<15:8>(v3002)
  t335 = extract<63:56>(v3015)
  t336 = extract<55:48>(v3015)
  t337 = extract<47:40>(v3015)
  t338 = extract<39:32>(v3015)
  t339 = extract<31:24>(v3015)
  t340 = extract<23:16>(v3015)
  t341 = extract<15:8>(v3015)
  t342 = extract<63:56>(v3030)
  t343 = extract<55:48>(v3030)
  t344 = extract<47:40>(v3030)
  t345 = extract<39:32>(v3030)
  t346 = extract<31:24>(v3030)
  t347 = extract<23:16>(v3030)
  t348 = extract<15:8>(v3030)
  t349 = extract<31:0>(v3317)
  t350 = extract<31:0>(v3398)
  t351 = extract<31:0>(v3465)
  t352 = extract<63:56>(v3506)
  t353 = extract<55:48>(v3506)
  t354 = extract<47:40>(v3506)
  t355 = extract<39:32>(v3506)
  t356 = extract<31:24>(v3506)
  t357 = extract<23:16>(v3506)
  t358 = extract<15:8>(v3506)
  t359 = extract<31:0>(v3587)
  t360 = extract<31:0>(v3693)
  t361 = (v3732 - v3739)
  t362 = extract<31:0>(v3795)
  t363 = (extract<31:0>(v3776) & extract<31:0>(v3676))
  t364 = extract<31:0>(v3887)
  t365 = extract<31:0>(v3959)
  t366 = extract<31:0>(v4078)
  t367 = (v4124 - v4131)
  t368 = extract<31:0>(v4174)
  t369 = extract<63:56>(v4213)
  t370 = extract<55:48>(v4213)
  t371 = extract<47:40>(v4213)
  t372 = extract<39:32>(v4213)
  t373 = extract<31:24>(v4213)
  t374 = extract<23:16>(v4213)
  t375 = extract<15:8>(v4213)
  t376 = extract<63:56>(v4289)
  t377 = extract<55:48>(v4289)
  t378 = extract<47:40>(v4289)
  t379 = extract<39:32>(v4289)
  t380 = extract<31:24>(v4289)
  t381 = extract<23:16>(v4289)
  t382 = extract<15:8>(v4289)
  t383 = (extract<31:0>(v4359) & 0x265dea)
  t384 = (v4374 - v4343)
  t385 = (extract<31:0>(v4396) | v4366)
  t386 = (v4343 - v4308)
  t387 = (extract<31:0>(v4352) + zext<?>(v4408))
  t388 = (v4414 - v4398)
  t389 = (v4423 + 0x2132ef5)
  t390 = extract<63:56>(v4556)
  t391 = extract<55:48>(v4556)
  t392 = extract<47:40>(v4556)
  t393 = extract<39:32>(v4556)
  t394 = extract<31:24>(v4556)
  t395 = extract<23:16>(v4556)
  t396 = extract<15:8>(v4556)
  t397 = extract<63:56>(v4969)
  t398 = extract<55:48>(v4969)
  t399 = extract<47:40>(v4969)
  t400 = extract<39:32>(v4969)
  t401 = extract<31:24>(v4969)
  t402 = extract<23:16>(v4969)
  t403 = extract<15:8>(v4969)
  t404 = extract<63:56>(v5000)
  t405 = extract<55:48>(v5000)
  t406 = extract<47:40>(v5000)
  t407 = extract<39:32>(v5000)
  t408 = extract<31:24>(v5000)
  t409 = extract<23:16>(v5000)
  t410 = extract<15:8>(v5000)
  t411 = extract<63:56>(v5100)
  t412 = extract<55:48>(v5100)
  t413 = extract<47:40>(v5100)
  t414 = extract<39:32>(v5100)
  t415 = extract<31:24>(v5100)
  t416 = extract<23:16>(v5100)
  t417 = extract<15:8>(v5100)
  t418 = extract<63:56>(v5285)
  t419 = extract<55:48>(v5285)
  t420 = extract<47:40>(v5285)
  t421 = extract<39:32>(v5285)
  t422 = extract<31:24>(v5285)
  t423 = extract<23:16>(v5285)
  t424 = extract<15:8>(v5285)
  t425 = extract<63:56>(v5316)
  t426 = extract<55:48>(v5316)
  t427 = extract<47:40>(v5316)
  t428 = extract<39:32>(v5316)
  t429 = extract<31:24>(v5316)
  t430 = extract<23:16>(v5316)
  t431 = extract<15:8>(v5316)
  t432 = extract<63:56>(v5375)
  t433 = extract<55:48>(v5375)
  t434 = extract<47:40>(v5375)
  t435 = extract<39:32>(v5375)
  t436 = extract<31:24>(v5375)
  t437 = extract<23:16>(v5375)
  t438 = extract<15:8>(v5375)
  t439 = extract<63:56>(v5474)
  t440 = extract<55:48>(v5474)
  t441 = extract<47:40>(v5474)
  t442 = extract<39:32>(v5474)
  t443 = extract<31:24>(v5474)
  t444 = extract<23:16>(v5474)
  t445 = extract<15:8>(v5474)
  t446 = extract<63:56>(v5561)
  t447 = extract<55:48>(v5561)
  t448 = extract<47:40>(v5561)
  t449 = extract<39:32>(v5561)
  t450 = extract<31:24>(v5561)
  t451 = extract<23:16>(v5561)
  t452 = extract<15:8>(v5561)
  t453 = extract<63:56>(v5696)
  t454 = extract<55:48>(v5696)
  t455 = extract<47:40>(v5696)
  t456 = extract<39:32>(v5696)
  t457 = extract<31:24>(v5696)
  t458 = extract<23:16>(v5696)
  t459 = extract<15:8>(v5696)
  t460 = extract<63:56>(v5704)
  t461 = extract<55:48>(v5704)
  t462 = extract<47:40>(v5704)
  t463 = extract<39:32>(v5704)
  t464 = extract<31:24>(v5704)
  t465 = extract<23:16>(v5704)
  t466 = extract<15:8>(v5704)
  t467 = extract<63:56>(v5736)
  t468 = extract<55:48>(v5736)
  t469 = extract<47:40>(v5736)
  t470 = extract<39:32>(v5736)
  t471 = extract<31:24>(v5736)
  t472 = extract<23:16>(v5736)
  t473 = extract<15:8>(v5736)
  t474 = extract<63:56>(v5734)
  t475 = extract<55:48>(v5734)
  t476 = extract<47:40>(v5734)
  t477 = extract<39:32>(v5734)
  t478 = extract<31:24>(v5734)
  t479 = extract<23:16>(v5734)
  t480 = extract<15:8>(v5734)
  t481 = extract<63:56>(v5690)
  t482 = extract<55:48>(v5690)
  t483 = extract<47:40>(v5690)
  t484 = extract<39:32>(v5690)
  t485 = extract<31:24>(v5690)
  t486 = extract<23:16>(v5690)
  t487 = extract<15:8>(v5690)
  t488 = extract<7:0>(v5916)
  t489 = (0x2 * extract<7:0>(v5916))
  t490 = (0x3 * extract<7:0>(v5916))
  t491 = (0x4 * extract<7:0>(v5916))
  t492 = (0x5 * extract<7:0>(v5916))
  t493 = (0x6 * extract<7:0>(v5916))
  t494 = (0x7 * extract<7:0>(v5916))
  t495 = (0x8 * extract<7:0>(v5916))
  t496 = (0x9 * extract<7:0>(v5916))
  t497 = (0xa * extract<7:0>(v5916))
  t498 = (0xb * extract<7:0>(v5916))
  t499 = (0xc * extract<7:0>(v5916))
  t500 = (0xd * extract<7:0>(v5916))
  t501 = (0xe * extract<7:0>(v5916))
  t502 = (0xf * extract<7:0>(v5916))
  t503 = (0x10 * extract<7:0>(v5916))
  t504 = (0x11 * extract<7:0>(v5916))
  t505 = (0x12 * extract<7:0>(v5916))
  t506 = (0x13 * extract<7:0>(v5916))
  t507 = (0x14 * extract<7:0>(v5916))
  t508 = (0x15 * extract<7:0>(v5916))
  t509 = (0x16 * extract<7:0>(v5916))
  t510 = (0x17 * extract<7:0>(v5916))
  t511 = (0x18 * extract<7:0>(v5916))
  t512 = (0x19 * extract<7:0>(v5916))
  t513 = (0x1a * extract<7:0>(v5916))
  t514 = (0x1b * extract<7:0>(v5916))
  t515 = (0x1c * extract<7:0>(v5916))
  t516 = (0x1d * extract<7:0>(v5916))
  t517 = (0x1e * extract<7:0>(v5916))
  t518 = (0x1f * extract<7:0>(v5916))
  t519 = (0x20 * extract<7:0>(v5916))
  t520 = (0x21 * extract<7:0>(v5916))
  t521 = (0x22 * extract<7:0>(v5916))
  t522 = (0x23 * extract<7:0>(v5916))
  t523 = (0x24 * extract<7:0>(v5916))
  t524 = (0x25 * extract<7:0>(v5916))
  t525 = (0x26 * extract<7:0>(v5916))
  t526 = (0x27 * extract<7:0>(v5916))
  t527 = (0x28 * extract<7:0>(v5916))
  t528 = (0x29 * extract<7:0>(v5916))
  t529 = (0x2a * extract<7:0>(v5916))
  t530 = (0x2b * extract<7:0>(v5916))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414c66ac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14214d46d: mov rbp, rsp
    rbp = v2770;

    // 0x14214d477: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14214d47f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14214d488: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14214d491: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x14214d49d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14214d4a5: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14214d4d9: mov rdx, rax
    rdx = v2844;

    // 0x14214d4fc: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14214d50c: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14214d51b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14214d52a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14214d536: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14214d545: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14214d554: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14214d560: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14214d56f: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14214d577: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14214d611: mov rax, rbx
    rax = v2831;

    // 0x14214d614: sub rax, rcx
    rax = t1;

    // 0x14214d61b: mov r15, qword ptr [rax + rcx]
    r15 = t2;

    // 0x14214d630: add rsi, rax
    rsi = v3190;

    // 0x14214d647: mov rcx, r15
    rcx = v3212;

    // 0x14214d64a: sub rcx, rax
    rcx = t3;

    // 0x14214d657: add rbx, rcx
    rbx = t4;

    // 0x14214d667: mov r9, rcx
    r9 = v3286;

    // 0x14214d678: mov r11, rdi
    r11 = v3028;

    // 0x14214d67b: xor r11, r8
    r11 = t5;

    // 0x14214d67e: imul r11, r8
    r11 = t6;

    // 0x14214d682: mov rdx, r11
    rdx = v3311;

    // 0x14214d685: shr rdx, 0x3c
    rdx = t7;

    // 0x14214d690: mov rsi, r11
    rsi = v3311;

    // 0x14214d695: shr rsi, cl
    rsi = t8;

    // 0x14214d698: mov ecx, edx
    rcx = t9;

    // 0x14214d69a: shr rsi, cl
    rsi = t10;

    // 0x14214d69d: add r9, rbx
    r9 = v3294;

    // 0x14214d6ae: mov r13, rdi
    r13 = v3028;

    // 0x14214d6b1: xor r13, rbx
    r13 = t11;

    // 0x14214d6b4: imul r13, rbx
    r13 = t12;

    // 0x14214d6b8: mov rdx, r13
    rdx = v3392;

    // 0x14214d6bb: shr rdx, 0x3c
    rdx = t13;

    // 0x14214d6bf: mov r9, r13
    r9 = v3392;

    // 0x14214d6c4: shr r9, cl
    r9 = t14;

    // 0x14214d6c7: mov ecx, edx
    rcx = t15;

    // 0x14214d6c9: shr r9, cl
    r9 = t16;

    // 0x14214d6cc: xor rsi, r11
    rsi = t17;

    // 0x14214d6cf: imul rsi, r8
    rsi = t18;

    // 0x14214d6d3: xor r9, r13
    r9 = t19;

    // 0x14214d6d6: imul r9, rbx
    r9 = t20;

    // 0x14214d6e4: mov r11, rdi
    r11 = v3028;

    // 0x14214d6e7: xor r11, r8
    r11 = t21;

    // 0x14214d6ea: imul r11, r8
    r11 = t22;

    // 0x14214d6ee: mov rdx, r11
    rdx = v3459;

    // 0x14214d6f1: shr rdx, 0x3c
    rdx = t23;

    // 0x14214d6f5: mov rbx, r11
    rbx = v3459;

    // 0x14214d6fa: shr rbx, cl
    rbx = t24;

    // 0x14214d6fd: mov ecx, edx
    rcx = t25;

    // 0x14214d6ff: shr rbx, cl
    rbx = t26;

    // 0x14214d702: xor rbx, r11
    rbx = t27;

    // 0x14214d705: imul rbx, r8
    rbx = t28;

    // 0x14214d709: mov rcx, r9
    rcx = v3444;

    // 0x14214d70c: xor rcx, rsi
    rcx = t29;

    // 0x14214d720: add r9, rcx
    r9 = t30;

    // 0x14214d723: xor rbx, rsi
    rbx = t31;

    // 0x14214d732: xor r8, rbx
    r8 = t32;

    // 0x14214d735: setne cl
    rcx = t33;

    // 0x14214d746: mov rdx, rdi
    rdx = v3028;

    // 0x14214d749: xor rdx, r11
    rdx = t34;

    // 0x14214d74c: imul rdx, r11
    rdx = t35;

    // 0x14214d750: mov r13, rdx
    r13 = v3581;

    // 0x14214d753: shr r13, 0x3c
    r13 = t36;

    // 0x14214d757: mov rbx, rdx
    rbx = v3581;

    // 0x14214d75c: shr rbx, cl
    rbx = t37;

    // 0x14214d75f: mov ecx, r13d
    rcx = t38;

    // 0x14214d762: shr rbx, cl
    rbx = t39;

    // 0x14214d765: xor rbx, rdx
    rbx = t40;

    // 0x14214d768: imul rbx, r11
    rbx = t41;

    // 0x14214d76c: xor rbx, rsi
    rbx = t42;

    // 0x14214d77b: xor rcx, rbx
    rcx = t43;

    // 0x14214d77e: setne dl
    rdx = t44;

    // 0x14214d787: or rcx, r8
    rcx = t45;

    // 0x14214d78a: sete bl
    rbx = t46;

    // 0x14214d797: xor rdi, r8
    rdi = t47;

    // 0x14214d79a: imul rdi, r8
    rdi = t48;

    // 0x14214d79e: mov rdx, rdi
    rdx = v3687;

    // 0x14214d7a1: shr rdx, 0x3c
    rdx = t49;

    // 0x14214d7a5: mov r13, rdi
    r13 = v3687;

    // 0x14214d7aa: shr r13, cl
    r13 = t50;

    // 0x14214d7ad: mov ecx, edx
    rcx = t51;

    // 0x14214d7af: shr r13, cl
    r13 = t52;

    // 0x14214d7b2: xor r13, rdi
    r13 = t53;

    // 0x14214d7b5: imul r13, r8
    r13 = t54;

    // 0x14214d7b9: xor r13, rsi
    r13 = t55;

    // 0x14214d7ce: setne cl
    rcx = t56;

    // 0x14214d7d5: sete r11b
    r11 = t57;

    // 0x14214d7e3: mov r8, r15
    r8 = v3212;

    // 0x14214d7e6: xor r8, rdi
    r8 = t58;

    // 0x14214d7e9: imul r8, rdi
    r8 = t59;

    // 0x14214d7ed: mov rdx, r8
    rdx = v3789;

    // 0x14214d7f0: shr rdx, 0x3c
    rdx = t60;

    // 0x14214d7ff: mov rsi, r8
    rsi = v3789;

    // 0x14214d804: shr rsi, cl
    rsi = t61;

    // 0x14214d807: mov ecx, edx
    rcx = t62;

    // 0x14214d809: shr rsi, cl
    rsi = t63;

    // 0x14214d80c: and r11d, ebx
    r11 = t64;

    // 0x14214d80f: xor rsi, r8
    rsi = t65;

    // 0x14214d812: imul rsi, rdi
    rsi = t66;

    // 0x14214d820: mov r8, r15
    r8 = v3212;

    // 0x14214d823: xor r8, rdi
    r8 = t67;

    // 0x14214d826: imul r8, rdi
    r8 = t68;

    // 0x14214d82a: mov rdx, r8
    rdx = v3881;

    // 0x14214d82d: shr rdx, 0x3c
    rdx = t69;

    // 0x14214d831: mov rbx, r8
    rbx = v3881;

    // 0x14214d836: shr rbx, cl
    rbx = t70;

    // 0x14214d839: mov ecx, edx
    rcx = t71;

    // 0x14214d83b: shr rbx, cl
    rbx = t72;

    // 0x14214d83e: xor rbx, r8
    rbx = t73;

    // 0x14214d841: imul rbx, rdi
    rbx = t74;

    // 0x14214d845: xor rbx, rsi
    rbx = t75;

    // 0x14214d852: xor rdi, rbx
    rdi = t76;

    // 0x14214d85f: mov rbx, r15
    rbx = v3212;

    // 0x14214d862: xor rbx, r8
    rbx = t77;

    // 0x14214d865: imul rbx, r8
    rbx = t78;

    // 0x14214d869: mov rdx, rbx
    rdx = v3953;

    // 0x14214d86c: shr rdx, 0x3c
    rdx = t79;

    // 0x14214d870: mov r13, rbx
    r13 = v3953;

    // 0x14214d875: shr r13, cl
    r13 = t80;

    // 0x14214d878: mov ecx, edx
    rcx = t81;

    // 0x14214d87a: shr r13, cl
    r13 = t82;

    // 0x14214d87d: xor r13, rbx
    r13 = t83;

    // 0x14214d880: imul r13, r8
    r13 = t84;

    // 0x14214d884: xor r13, rsi
    r13 = t85;

    // 0x14214d891: xor rcx, r13
    rcx = t86;

    // 0x14214d894: imul r9, r11
    r9 = t87;

    // 0x14214d8ac: sub r8, r9
    r8 = t88;

    // 0x14214d8b3: or rcx, rdi
    rcx = t89;

    // 0x14214d8b6: sete r10b
    r10 = t90;

    // 0x14214d8c4: mov rdi, r15
    rdi = v3212;

    // 0x14214d8c7: xor rdi, r13
    rdi = t91;

    // 0x14214d8ca: imul rdi, r13
    rdi = t92;

    // 0x14214d8ce: mov rbx, rdi
    rbx = v4072;

    // 0x14214d8d1: shr rbx, 0x3c
    rbx = t93;

    // 0x14214d8d5: mov rdx, rdi
    rdx = v4072;

    // 0x14214d8da: shr rdx, cl
    rdx = t94;

    // 0x14214d8dd: mov ecx, ebx
    rcx = t95;

    // 0x14214d8df: shr rdx, cl
    rdx = t96;

    // 0x14214d8e2: xor rdx, rdi
    rdx = t97;

    // 0x14214d8e5: imul rdx, r13
    rdx = t98;

    // 0x14214d8ec: xor rdx, rsi
    rdx = t99;

    // 0x14214d8ff: sete r13b
    r13 = t100;

    // 0x14214d914: xor r15, rbx
    r15 = t101;

    // 0x14214d917: imul r15, rbx
    r15 = t102;

    // 0x14214d91b: mov rdx, r15
    rdx = v4168;

    // 0x14214d91e: shr rdx, 0x3c
    rdx = t103;

    // 0x14214d922: mov rdi, r15
    rdi = v4168;

    // 0x14214d927: shr rdi, cl
    rdi = t104;

    // 0x14214d92a: mov ecx, edx
    rcx = t105;

    // 0x14214d92c: shr rdi, cl
    rdi = t106;

    // 0x14214d92f: xor rdi, r15
    rdi = t107;

    // 0x14214d932: imul rdi, rbx
    rdi = t108;

    // 0x14214d936: xor rdi, rsi
    rdi = t109;

    // 0x14214d93d: mov rax, rdi
    rax = v4213;

    // 0x14214d940: sub rax, r9
    rax = t110;

    // 0x14214d943: sub rax, r8
    rax = v4233;

    // 0x14214d950: add rcx, rax
    rcx = t111;

    // 0x14214d953: add r9, qword ptr [rbp - 0x20]
    r9 = t112;

    // 0x14214d957: add r9, r8
    r9 = v4259;

    // 0x14214d964: add r14, r9
    r14 = t113;

    // 0x14214d96b: add r14, rcx
    r14 = v4277;

    // 0x14214d97c: mov r9, qword ptr [rbp - 0x38]
    r9 = v2920;

    // 0x14214d980: mov rax, r9
    rax = v4310;

    // 0x14214d983: and rax, rdx
    rax = t114;

    // 0x14214d986: add rax, rax
    rax = t115;

    // 0x14214d989: lea rcx, [r9 + rdx]
    rcx = t116;

    // 0x14214d98d: mov rsi, rcx
    rsi = v4329;

    // 0x14214d990: sub rcx, rax
    rcx = t117;

    // 0x14214d99d: and rsi, r8
    rsi = t118;

    // 0x14214d9a0: mov rax, r9
    rax = v4310;

    // 0x14214d9a3: shr rax, 0x26
    rax = t119;

    // 0x14214d9a7: shr r9, 0x25
    r9 = t120;

    // 0x14214d9ab: and r9d, 0x265dea
    r9 = t121;

    // 0x14214d9b2: and rcx, r8
    rcx = t122;

    // 0x14214d9ba: seta bl
    rbx = t123;

    // 0x14214d9bd: or ebx, r9d
    rbx = t124;

    // 0x14214d9c3: adc eax, 0
    rax = t125;

    // 0x14214d9c6: sub eax, ebx
    rax = t126;

    // 0x14214d9c8: add eax, 0x2132ef5
    rax = t127;

    // 0x14214d9cd: shl rax, 0x26
    rax = t128;

    // 0x14214d9d1: or rax, rcx
    rax = t129;

    // 0x14214d9de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x14214d9e2: imul rcx, rdx
    rcx = t130;

    // 0x14214d9e6: sub rcx, rax
    rcx = t131;

    // 0x14214d9e9: imul rcx, r11
    rcx = t132;

    // 0x14214d9ed: add rcx, rax
    rcx = t133;

    // 0x14214d9fa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2846;

    // 0x14214da0e: mov rax, qword ptr [rbp - 0x18]
    rax = v3002;

    // 0x14214da12: sub rax, rcx
    rax = t134;

    // 0x14214da15: add r9, rax
    r9 = t135;

    // 0x14214da1d: mov rax, rdx
    rax = v4457;

    // 0x14214da20: sub rax, rcx
    rax = t136;

    // 0x14214da23: sub rax, r9
    rax = v4528;

    // 0x14214da26: add r9, rcx
    r9 = v4475;

    // 0x14214da2d: add r9, rax
    r9 = v4544;

    // 0x14214da30: mov r10, qword ptr [rbp - 0x50]
    r10 = v2963;

    // 0x14214da34: mov rcx, r10
    rcx = v4564;

    // 0x14214da45: mov rax, rcx
    rax = v4568;

    // 0x14214da4b: mov rsi, rax
    rsi = v4579;

    // 0x14214da70: add rax, rsi
    rax = v4584;

    // 0x14214da7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3228;

    // 0x14214da83: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3362;

    // 0x14214da95: mov rsi, rax
    rsi = v4620;

    // 0x14214da9b: add rsi, rsi
    rsi = v4657;

    // 0x14214da9e: add rcx, rax
    rcx = v4653;

    // 0x14214daa1: mov r15, rcx
    r15 = v4672;

    // 0x14214daa4: sub rcx, rsi
    rcx = v4672;

    // 0x14214daad: mov rsi, rax
    rsi = v4620;

    // 0x14214dab6: mov rdx, rax
    rdx = v4620;

    // 0x14214dafd: mov r8, qword ptr [rbp - 0x80]
    r8 = v2818;

    // 0x14214db01: imul rcx, r8
    rcx = t137;

    // 0x14214db05: sub rcx, rsi
    rcx = t138;

    // 0x14214db08: imul rcx, r11
    rcx = t139;

    // 0x14214db0c: add rcx, rsi
    rcx = t140;

    // 0x14214db33: mov r9, rdi
    r9 = v4485;

    // 0x14214db39: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3002;

    // 0x14214db3d: add rax, rsi
    rax = t141;

    // 0x14214db40: sub rsi, rcx
    rsi = t142;

    // 0x14214db43: add rdx, rsi
    rdx = t143;

    // 0x14214db46: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4020;

    // 0x14214db4e: mov rsi, r8
    rsi = v4851;

    // 0x14214db51: sub rsi, rcx
    rsi = t144;

    // 0x14214db54: add rcx, rdx
    rcx = v4869;

    // 0x14214db57: sub rsi, rdx
    rsi = v4941;

    // 0x14214db5e: add rsi, rcx
    rsi = v4949;

    // 0x14214db70: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x14214db77: imul rcx, rdx
    rcx = t145;

    // 0x14214db7f: add rcx, rdx
    rcx = v4990;

    // 0x14214db94: mov r8, r9
    r8 = v4898;

    // 0x14214db97: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2950;

    // 0x14214db9e: sub rcx, rdx
    rcx = t146;

    // 0x14214dbab: add rsi, rcx
    rsi = t147;

    // 0x14214dbcb: or r8, r13
    r8 = v5072;

    // 0x14214dbce: imul r8, rsi
    r8 = v5042;

    // 0x14214dbdf: add r8, rsi
    r8 = t148;

    // 0x14214dbea: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3557;

    // 0x14214dbee: or rdx, qword ptr [rbp - 0x70]
    rdx = t149;

    // 0x14214dbf2: mov r8, qword ptr [rbp - 0x68]
    r8 = v3763;

    // 0x14214dbf6: or r8, rdi
    r8 = v5128;

    // 0x14214dbf9: or rdx, r8
    rdx = t150;

    // 0x14214dbfc: or rdx, r13
    rdx = v5137;

    // 0x14214dbff: mov r8, rdx
    r8 = v5144;

    // 0x14214dc0c: imul rdx, r8
    rdx = t151;

    // 0x14214dc1a: add r8, rdx
    r8 = t152;

    // 0x14214dc33: sub r8, rax
    r8 = t153;

    // 0x14214dc40: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3030;

    // 0x14214dc47: imul rdx, r10
    rdx = t154;

    // 0x14214dc4b: add rdx, r8
    rdx = t155;

    // 0x14214dc4e: imul rdx, r11
    rdx = t156;

    // 0x14214dc5c: imul r9, r11
    r9 = t157;

    // 0x14214dc6a: imul r14, r11
    r14 = t158;

    // 0x14214dc6e: or r11, rdi
    r11 = v3852;

    // 0x14214dc71: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2976;

    // 0x14214dc78: lea rbx, [r8 + r15]
    rbx = t159;

    // 0x14214dc7c: imul r11, rbx
    r11 = t160;

    // 0x14214dc8a: imul rbx, r15
    rbx = t161;

    // 0x14214dc8e: add rbx, r8
    rbx = t162;

    // 0x14214dc91: sub rbx, r11
    rbx = t163;

    // 0x14214dca2: add r15, rax
    r15 = t164;

    // 0x14214dca5: add r11, r15
    r11 = t165;

    // 0x14214dca8: add r11, rbx
    r11 = v5277;

    // 0x14214dcbd: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2989;

    // 0x14214dcc4: imul r11, rbx
    r11 = t166;

    // 0x14214dccc: add r11, rbx
    r11 = v5306;

    // 0x14214dcd7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3015;

    // 0x14214dcde: sub rsi, rbx
    rsi = t167;

    // 0x14214dcef: imul r11, rbx
    r11 = t168;

    // 0x14214dcf3: add rbx, rsi
    rbx = v5335;

    // 0x14214dcf6: sub r11, rsi
    r11 = v5351;

    // 0x14214dcfd: add r11, rbx
    r11 = v5355;

    // 0x14214dd08: sub rcx, rax
    rcx = t169;

    // 0x14214dd0b: sub rcx, rdx
    rcx = t170;

    // 0x14214dd18: add rax, rcx
    rax = t171;

    // 0x14214dd25: imul rcx, r10
    rcx = t172;

    // 0x14214dd29: add rcx, r8
    rcx = t173;

    // 0x14214dd2c: sub rcx, rdx
    rcx = t174;

    // 0x14214dd2f: add rdx, r15
    rdx = t175;

    // 0x14214dd36: sub rcx, rax
    rcx = v5434;

    // 0x14214dd39: add rdx, rax
    rdx = v5442;

    // 0x14214dd40: add rdx, rcx
    rdx = v5462;

    // 0x14214dd55: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x14214dd5c: add rax, qword ptr [rbp - 0x60]
    rax = t176;

    // 0x14214dd6e: add rcx, rax
    rcx = v5517;

    // 0x14214dd98: add rax, qword ptr [rbp - 0x98]
    rax = t177;

    // 0x14214ddb1: add rax, r14
    rax = t178;

    // 0x14214ddb8: sub r14, rax
    r14 = v5222;

    // 0x14214ddc5: add rcx, r14
    rcx = t179;

    // 0x14214ddcc: add r9, qword ptr [rbp - 0xa8]
    r9 = t180;

    // 0x14214ddd3: add r9, rax
    r9 = v5616;

    // 0x14214ddd6: add r9, rcx
    r9 = v5624;

    // 0x14214ddd9: add r9, qword ptr [rbp - 0x30]
    r9 = t181;

    // 0x14214dde7: add rax, r9
    rax = t182;

    // 0x14214ddf1: pop rbp
    rbp = v2057;

    // 0x14046d993: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4556;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4969;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5000;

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
    r9 = v5100;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5169;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5285;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5316;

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
    rbx = v5375;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5474;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v5740;

    // 0x1400256a2: mov rax, rcx
    rax = v5684;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v5684;

    // 0x1400256bc: imul r10, r9
    r10 = t183;

    // 0x1400256c0: mov rbx, r10
    rbx = v5828;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t184;

    // 0x1400256c7: mov rcx, r10
    rcx = v5828;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t185;

    // 0x1400256ce: shr rbx, cl
    rbx = t186;

    // 0x1400256d1: xor rbx, r10
    rbx = t187;

    // 0x1400256d4: imul rbx, r9
    rbx = t188;

    // 0x1400256d8: xor rbx, rax
    rbx = t189;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t190;

    // 0x1400256ff: xor rdi, rax
    rdi = t191;

    // 0x140025702: xor rdi, rcx
    rdi = t192;

    // 0x140025705: imul rbx, rdx
    rbx = t193;

    // 0x140025710: sub rax, rbx
    rax = t194;

    // 0x140025713: mov rcx, rdi
    rcx = v5903;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x140472061: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414c66bd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414c66ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14214d46c: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14214d47b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xba;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x87;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x13;
    *(uint8_t*)0x7fff001fee12 = 0xef;
    *(uint8_t*)0x7fff001fee11 = 0x56;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14214d484: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t279;
    *(uint8_t*)0x7fff001fedde = t280;
    *(uint8_t*)0x7fff001feddd = t281;
    *(uint8_t*)0x7fff001feddc = t282;
    *(uint8_t*)0x7fff001feddb = t283;
    *(uint8_t*)0x7fff001fedda = t284;
    *(uint8_t*)0x7fff001fedd9 = t285;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14214d48d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t286;
    *(uint8_t*)0x7fff001fedb6 = t287;
    *(uint8_t*)0x7fff001fedb5 = t288;
    *(uint8_t*)0x7fff001fedb4 = t289;
    *(uint8_t*)0x7fff001fedb3 = t290;
    *(uint8_t*)0x7fff001fedb2 = t291;
    *(uint8_t*)0x7fff001fedb1 = t292;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x14214d496: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t293;
    *(uint8_t*)0x7fff001fedae = t294;
    *(uint8_t*)0x7fff001fedad = t295;
    *(uint8_t*)0x7fff001fedac = t296;
    *(uint8_t*)0x7fff001fedab = t297;
    *(uint8_t*)0x7fff001fedaa = t298;
    *(uint8_t*)0x7fff001feda9 = t299;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x14214d4b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd3e4c688c1198f9;

    // 0x14214d4ba: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14214d4cb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd3e4c688c1198fa;

    // 0x14214d504: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t300;
    *(uint8_t*)0x7fff001fedfe = t301;
    *(uint8_t*)0x7fff001fedfd = t302;
    *(uint8_t*)0x7fff001fedfc = t303;
    *(uint8_t*)0x7fff001fedfb = t304;
    *(uint8_t*)0x7fff001fedfa = t305;
    *(uint8_t*)0x7fff001fedf9 = t306;
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x14214d514: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2937;

    // 0x14214d523: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t307;
    *(uint8_t*)0x7fff001feda6 = t308;
    *(uint8_t*)0x7fff001feda5 = t309;
    *(uint8_t*)0x7fff001feda4 = t310;
    *(uint8_t*)0x7fff001feda3 = t311;
    *(uint8_t*)0x7fff001feda2 = t312;
    *(uint8_t*)0x7fff001feda1 = t313;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x14214d532: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x14214d53e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t314;
    *(uint8_t*)0x7fff001fed86 = t315;
    *(uint8_t*)0x7fff001fed85 = t316;
    *(uint8_t*)0x7fff001fed84 = t317;
    *(uint8_t*)0x7fff001fed83 = t318;
    *(uint8_t*)0x7fff001fed82 = t319;
    *(uint8_t*)0x7fff001fed81 = t320;
    *(uint64_t*)0x7fff001fed80 = v2976;

    // 0x14214d54d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t321;
    *(uint8_t*)0x7fff001fed76 = t322;
    *(uint8_t*)0x7fff001fed75 = t323;
    *(uint8_t*)0x7fff001fed74 = t324;
    *(uint8_t*)0x7fff001fed73 = t325;
    *(uint8_t*)0x7fff001fed72 = t326;
    *(uint8_t*)0x7fff001fed71 = t327;
    *(uint64_t*)0x7fff001fed70 = v2989;

    // 0x14214d55c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t328;
    *(uint8_t*)0x7fff001fee1e = t329;
    *(uint8_t*)0x7fff001fee1d = t330;
    *(uint8_t*)0x7fff001fee1c = t331;
    *(uint8_t*)0x7fff001fee1b = t332;
    *(uint8_t*)0x7fff001fee1a = t333;
    *(uint8_t*)0x7fff001fee19 = t334;
    *(uint64_t*)0x7fff001fee18 = v3002;

    // 0x14214d568: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t335;
    *(uint8_t*)0x7fff001fed7e = t336;
    *(uint8_t*)0x7fff001fed7d = t337;
    *(uint8_t*)0x7fff001fed7c = t338;
    *(uint8_t*)0x7fff001fed7b = t339;
    *(uint8_t*)0x7fff001fed7a = t340;
    *(uint8_t*)0x7fff001fed79 = t341;
    *(uint64_t*)0x7fff001fed78 = v3015;

    // 0x14214d57f: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t342;
    *(uint8_t*)0x7fff001fed96 = t343;
    *(uint8_t*)0x7fff001fed95 = t344;
    *(uint8_t*)0x7fff001fed94 = t345;
    *(uint8_t*)0x7fff001fed93 = t346;
    *(uint8_t*)0x7fff001fed92 = t347;
    *(uint8_t*)0x7fff001fed91 = t348;
    *(uint64_t*)0x7fff001fed90 = v3030;

    // 0x14214d586: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fed6f = t335;
    *(uint8_t*)0x7fff001fed6e = t336;
    *(uint8_t*)0x7fff001fed6d = t337;
    *(uint8_t*)0x7fff001fed6c = t338;
    *(uint8_t*)0x7fff001fed6b = t339;
    *(uint8_t*)0x7fff001fed6a = t340;
    *(uint8_t*)0x7fff001fed69 = t341;
    *(uint64_t*)0x7fff001fed68 = v3015;

    // 0x14214d5ee: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed6b = 0xf5;
    *(uint8_t*)0x7fff001fed6a = 0x57;
    *(uint8_t*)0x7fff001fed69 = 0xd2;
    *(uint32_t*)0x7fff001fed68 = 0xf557d2a4;

    // 0x14214d633: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xa3;
    *(uint8_t*)0x7fff001fedee = 0x3f;
    *(uint8_t*)0x7fff001feded = 0x3e;
    *(uint8_t*)0x7fff001fedec = 0x3d;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0x20;
    *(uint8_t*)0x7fff001fede9 = 0x12;
    *(uint64_t*)0x7fff001fede8 = v3228;

    // 0x14214d698: mov ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x14214d6a0: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x2;
    *(uint8_t*)0x7fff001fedf1 = 0x56;
    *(uint64_t*)0x7fff001fedf0 = v3362;

    // 0x14214d6c7: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x14214d6fd: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x14214d70f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t352;
    *(uint8_t*)0x7fff001fed9e = t353;
    *(uint8_t*)0x7fff001fed9d = t354;
    *(uint8_t*)0x7fff001fed9c = t355;
    *(uint8_t*)0x7fff001fed9b = t356;
    *(uint8_t*)0x7fff001fed9a = t357;
    *(uint8_t*)0x7fff001fed99 = t358;
    *(uint64_t*)0x7fff001fed98 = v3506;

    // 0x14214d738: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3557;

    // 0x14214d75f: mov ecx, r13d
    *(bytes<0>*)<sym> = t359;

    // 0x14214d781: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3649;

    // 0x14214d7ad: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x14214d7cb: cmp r13, rax
    *(bytes<0>*)<sym> = t361;

    // 0x14214d7d1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3763;

    // 0x14214d7f4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x75;
    *(uint8_t*)0x7fff001fee0e = 0xb;
    *(uint8_t*)0x7fff001fee0d = 0xe5;
    *(uint8_t*)0x7fff001fee0c = 0x31;
    *(uint8_t*)0x7fff001fee0b = 0x18;
    *(uint8_t*)0x7fff001fee0a = 0xcc;
    *(uint8_t*)0x7fff001fee09 = 0xf;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x14214d807: mov ecx, edx
    *(bytes<0>*)<sym> = t362;

    // 0x14214d80c: and r11d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x14214d839: mov ecx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x14214d878: mov ecx, edx
    *(bytes<0>*)<sym> = t365;

    // 0x14214d89e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4020;

    // 0x14214d8dd: mov ecx, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x14214d8fc: cmp rdx, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x14214d92a: mov ecx, edx
    *(bytes<0>*)<sym> = t368;

    // 0x14214d939: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t369;
    *(uint8_t*)0x7fff001fedd6 = t370;
    *(uint8_t*)0x7fff001fedd5 = t371;
    *(uint8_t*)0x7fff001fedd4 = t372;
    *(uint8_t*)0x7fff001fedd3 = t373;
    *(uint8_t*)0x7fff001fedd2 = t374;
    *(uint8_t*)0x7fff001fedd1 = t375;
    *(uint64_t*)0x7fff001fedd0 = v4213;

    // 0x14214d96e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v4289;

    // 0x14214d9ab: and r9d, 0x265dea
    *(bytes<0>*)<sym> = t383;

    // 0x14214d9b7: cmp rcx, rsi
    *(bytes<0>*)<sym> = t384;

    // 0x14214d9bd: or ebx, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x14214d9c0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t386;

    // 0x14214d9c3: adc eax, 0
    *(bytes<0>*)<sym> = t387;

    // 0x14214d9c6: sub eax, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x14214d9c8: add eax, 0x2132ef5
    *(bytes<0>*)<sym> = t389;

    // 0x14214da87: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v4640;

    // 0x14214dacd: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14214dad5: cmp r15, rdx
    *(bytes<0>*)<sym> = v4729;

    // 0x14214dad8: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t376;
    *(uint8_t*)0x7fff001fee46 = t377;
    *(uint8_t*)0x7fff001fee45 = t378;
    *(uint8_t*)0x7fff001fee44 = t379;
    *(uint8_t*)0x7fff001fee43 = t380;
    *(uint8_t*)0x7fff001fee42 = t381;
    *(uint8_t*)0x7fff001fee41 = t382;
    *(uint64_t*)0x7fff001fee40 = v4289;

    // 0x14214dadf: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v4556;

    // 0x14214db61: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v4969;

    // 0x14214db82: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t404;
    *(uint8_t*)0x7fff001fee96 = t405;
    *(uint8_t*)0x7fff001fee95 = t406;
    *(uint8_t*)0x7fff001fee94 = t407;
    *(uint8_t*)0x7fff001fee93 = t408;
    *(uint8_t*)0x7fff001fee92 = t409;
    *(uint8_t*)0x7fff001fee91 = t410;
    *(uint64_t*)0x7fff001fee90 = v5000;

    // 0x14214dbe2: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v5100;

    // 0x14214dc21: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5169;

    // 0x14214dcab: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v5285;

    // 0x14214dccf: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
    *(uint64_t*)0x7fff001fef40 = v5316;

    // 0x14214dd00: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v5375;

    // 0x14214dd43: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v5474;

    // 0x14214dd71: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5519;

    // 0x14214dd83: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5538;

    // 0x14214dd9f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t446;
    *(uint8_t*)0x7fff001fefee = t447;
    *(uint8_t*)0x7fff001fefed = t448;
    *(uint8_t*)0x7fff001fefec = t449;
    *(uint8_t*)0x7fff001fefeb = t450;
    *(uint8_t*)0x7fff001fefea = t451;
    *(uint8_t*)0x7fff001fefe9 = t452;
    *(uint64_t*)0x7fff001fefe8 = v5561;

    // 0x14046d996: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14046d99b;

    // 0x14046d9a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14046d9a7;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t453;
    *(uint8_t*)0x7fff001feff6 = t454;
    *(uint8_t*)0x7fff001feff5 = t455;
    *(uint8_t*)0x7fff001feff4 = t456;
    *(uint8_t*)0x7fff001feff3 = t457;
    *(uint8_t*)0x7fff001feff2 = t458;
    *(uint8_t*)0x7fff001feff1 = t459;
    *(uint64_t*)0x7fff001feff0 = v5696;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t460;
    *(uint8_t*)0x7fff001fefee = t461;
    *(uint8_t*)0x7fff001fefed = t462;
    *(uint8_t*)0x7fff001fefec = t463;
    *(uint8_t*)0x7fff001fefeb = t464;
    *(uint8_t*)0x7fff001fefea = t465;
    *(uint8_t*)0x7fff001fefe9 = t466;
    *(uint64_t*)0x7fff001fefe8 = v5704;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t467;
    *(uint8_t*)0x7fff001fefe6 = t468;
    *(uint8_t*)0x7fff001fefe5 = t469;
    *(uint8_t*)0x7fff001fefe4 = t470;
    *(uint8_t*)0x7fff001fefe3 = t471;
    *(uint8_t*)0x7fff001fefe2 = t472;
    *(uint8_t*)0x7fff001fefe1 = t473;
    *(uint64_t*)0x7fff001fefe0 = v5736;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t474;
    *(uint8_t*)0x7fff001fefde = t475;
    *(uint8_t*)0x7fff001fefdd = t476;
    *(uint8_t*)0x7fff001fefdc = t477;
    *(uint8_t*)0x7fff001fefdb = t478;
    *(uint8_t*)0x7fff001fefda = t479;
    *(uint8_t*)0x7fff001fefd9 = t480;
    *(uint64_t*)0x7fff001fefd8 = v5734;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x287 = t481;
    *(uint8_t*)0x286 = t482;
    *(uint8_t*)0x285 = t483;
    *(uint8_t*)0x284 = t484;
    *(uint8_t*)0x283 = t485;
    *(uint8_t*)0x282 = t486;
    *(uint8_t*)0x281 = t487;
    *(uint64_t*)0x280 = v5690;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x57bebebd048de568: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t488;
    *(uint8_t*)0x57bebebd048de568 = t488;

    // 0x57bebebd048de56a: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t489;
    *(uint8_t*)0x57bebebd048de568 = t489;

    // 0x57bebebd048de56c: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t490;
    *(uint8_t*)0x57bebebd048de568 = t490;

    // 0x57bebebd048de56e: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t491;
    *(uint8_t*)0x57bebebd048de568 = t491;

    // 0x57bebebd048de570: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t492;
    *(uint8_t*)0x57bebebd048de568 = t492;

    // 0x57bebebd048de572: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t493;
    *(uint8_t*)0x57bebebd048de568 = t493;

    // 0x57bebebd048de574: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t494;
    *(uint8_t*)0x57bebebd048de568 = t494;

    // 0x57bebebd048de576: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t495;
    *(uint8_t*)0x57bebebd048de568 = t495;

    // 0x57bebebd048de578: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t496;
    *(uint8_t*)0x57bebebd048de568 = t496;

    // 0x57bebebd048de57a: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t497;
    *(uint8_t*)0x57bebebd048de568 = t497;

    // 0x57bebebd048de57c: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t498;
    *(uint8_t*)0x57bebebd048de568 = t498;

    // 0x57bebebd048de57e: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t499;
    *(uint8_t*)0x57bebebd048de568 = t499;

    // 0x57bebebd048de580: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t500;
    *(uint8_t*)0x57bebebd048de568 = t500;

    // 0x57bebebd048de582: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t501;
    *(uint8_t*)0x57bebebd048de568 = t501;

    // 0x57bebebd048de584: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t502;
    *(uint8_t*)0x57bebebd048de568 = t502;

    // 0x57bebebd048de586: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t503;
    *(uint8_t*)0x57bebebd048de568 = t503;

    // 0x57bebebd048de588: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t504;
    *(uint8_t*)0x57bebebd048de568 = t504;

    // 0x57bebebd048de58a: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t505;
    *(uint8_t*)0x57bebebd048de568 = t505;

    // 0x57bebebd048de58c: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t506;
    *(uint8_t*)0x57bebebd048de568 = t506;

    // 0x57bebebd048de58e: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t507;
    *(uint8_t*)0x57bebebd048de568 = t507;

    // 0x57bebebd048de590: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t508;
    *(uint8_t*)0x57bebebd048de568 = t508;

    // 0x57bebebd048de592: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t509;
    *(uint8_t*)0x57bebebd048de568 = t509;

    // 0x57bebebd048de594: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t510;
    *(uint8_t*)0x57bebebd048de568 = t510;

    // 0x57bebebd048de596: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t511;
    *(uint8_t*)0x57bebebd048de568 = t511;

    // 0x57bebebd048de598: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t512;
    *(uint8_t*)0x57bebebd048de568 = t512;

    // 0x57bebebd048de59a: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t513;
    *(uint8_t*)0x57bebebd048de568 = t513;

    // 0x57bebebd048de59c: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t514;
    *(uint8_t*)0x57bebebd048de568 = t514;

    // 0x57bebebd048de59e: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t515;
    *(uint8_t*)0x57bebebd048de568 = t515;

    // 0x57bebebd048de5a0: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t516;
    *(uint8_t*)0x57bebebd048de568 = t516;

    // 0x57bebebd048de5a2: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t517;
    *(uint8_t*)0x57bebebd048de568 = t517;

    // 0x57bebebd048de5a4: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t518;
    *(uint8_t*)0x57bebebd048de568 = t518;

    // 0x57bebebd048de5a6: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t519;
    *(uint8_t*)0x57bebebd048de568 = t519;

    // 0x57bebebd048de5a8: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t520;
    *(uint8_t*)0x57bebebd048de568 = t520;

    // 0x57bebebd048de5aa: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t521;
    *(uint8_t*)0x57bebebd048de568 = t521;

    // 0x57bebebd048de5ac: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t522;
    *(uint8_t*)0x57bebebd048de568 = t522;

    // 0x57bebebd048de5ae: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t523;
    *(uint8_t*)0x57bebebd048de568 = t523;

    // 0x57bebebd048de5b0: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t524;
    *(uint8_t*)0x57bebebd048de568 = t524;

    // 0x57bebebd048de5b2: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t525;
    *(uint8_t*)0x57bebebd048de568 = t525;

    // 0x57bebebd048de5b4: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t526;
    *(uint8_t*)0x57bebebd048de568 = t526;

    // 0x57bebebd048de5b6: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t527;
    *(uint8_t*)0x57bebebd048de568 = t527;

    // 0x57bebebd048de5b8: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t528;
    *(uint8_t*)0x57bebebd048de568 = t528;

    // 0x57bebebd048de5ba: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t529;
    *(uint8_t*)0x57bebebd048de568 = t529;

    // 0x57bebebd048de5bc: add byte ptr [rax], al
    *(uint8_t*)0x57bebebd048de568 = t530;
    *(uint8_t*)0x57bebebd048de568 = t530;
```
