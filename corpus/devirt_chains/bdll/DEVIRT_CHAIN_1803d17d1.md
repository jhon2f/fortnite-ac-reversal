# Devirtualized pseudocode — chain bdll_1803d17d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d17d1` |
| seed | `0x7a44ec703a1bfd60` |
| insns_emulated | `3350` |
| expected_insns | `647` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2b29d35fe6206676` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 666 |
| raw mem_writes | 6171 |
| stmts after lifting | 1727 |
| constant-only writes before fold | 829 |
| constant-only writes after fold  | 829 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 355 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x5768e6c9f62f8ceb
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2b29d35fe6206678
```

## CSE common sub-expressions

```
    t1 = (v3046 - v3044)
    t2 = (v3090 + v2977)
    t3 = (v3094 + v3129)
    t4 = -(v3145)
    t5 = (v3195 + v3145)
    t6 = (v3211 + v3219)
    t7 = (v3246 ^ v3244)
    t8 = (v3250 * v3244)
    t9 = (v3261 >> 0x3c)
   t10 = (v3270 >> 0x20)
   t11 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
   t12 = (v3288 ^ v3286)
   t13 = (v3290 * v3286)
   t14 = (v3301 >> 0x3c)
   t15 = (v3310 >> 0x20)
   t16 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t17 = (v3279 ^ v3257)
   t18 = (v3326 * v3244)
   t19 = (v3319 ^ v3297)
   t20 = (v3337 * v3286)
   t21 = (v3333 ^ v3344)
   t22 = (v3355 + v3348)
   t23 = (v3367 ^ v3365)
   t24 = (v3369 * v3365)
   t25 = (v3380 >> 0x3c)
   t26 = (v3389 >> 0x20)
   t27 = (v3391 >> (zext<64>(extract<7:0>(v3382)) & 0x3f))
   t28 = (v3398 ^ v3376)
   t29 = (v3405 * v3365)
   t30 = (v3412 ^ v3344)
   t31 = (v3423 ^ v3416)
   t32 = (v3434 ^ v3432)
   t33 = (v3447 * v3432)
   t34 = (v3458 >> 0x3c)
   t35 = (v3467 >> 0x20)
   t36 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t37 = (v3476 ^ v3454)
   t38 = (v3483 * v3432)
   t39 = (v3490 ^ v3344)
   t40 = (v3501 ^ v3494)
   t41 = (v3503 | v3425)
   t42 = concat(0x0, ((v3522 == 1) ? 0x1 : 0x0))
   t43 = (v3528 ^ v3526)
   t44 = (v3530 * v3526)
   t45 = (v3541 >> 0x3c)
   t46 = (v3550 >> 0x20)
   t47 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t48 = (v3559 ^ v3537)
   t49 = (v3566 * v3526)
   t50 = (v3573 ^ v3344)
   t51 = concat(0x0, ((v3592 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3598)
   t53 = (v3630 * v3042)
   t54 = (v3638 + v3642)
   t55 = (v3665 ^ v3663)
   t56 = (v3667 * v3663)
   t57 = (v3678 >> 0x3c)
   t58 = (v3687 >> 0x20)
   t59 = (v3689 >> (zext<64>(extract<7:0>(v3680)) & 0x3f))
   t60 = (v3705 ^ v3703)
   t61 = (v3707 * v3703)
   t62 = (v3718 >> 0x3c)
   t63 = (v3727 >> 0x20)
   t64 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t65 = (v3696 ^ v3674)
   t66 = (v3743 * v3663)
   t67 = (v3736 ^ v3714)
   t68 = (v3754 * v3703)
   t69 = (v3761 ^ v3750)
   t70 = (v3772 ^ v3765)
   t71 = (v3783 ^ v3781)
   t72 = (v3785 * v3781)
   t73 = (v3796 >> 0x3c)
   t74 = (v3805 >> 0x20)
   t75 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t76 = (v3814 ^ v3792)
   t77 = (v3821 * v3781)
   t78 = (v3828 ^ v3750)
   t79 = (v3839 ^ v3832)
   t80 = (v3357 * v3606)
   t81 = (v3872 - v3848)
   t82 = (v3841 | v3774)
   t83 = concat(extract<63:8>(v3774), ((v3891 == 1) ? 0x1 : 0x0))
   t84 = (v3897 ^ v3895)
   t85 = (v3899 * v3895)
   t86 = (v3910 >> 0x3c)
   t87 = (v3919 >> 0x20)
   t88 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t89 = (v3928 ^ v3906)
   t90 = (v3935 * v3895)
   t91 = concat(0x0, (0x1 & ((v3891 == 1) ? 0x1 : 0x0)))
   t92 = (v3942 ^ v3750)
   t93 = concat(0x0, ((v3975 == 1) ? 0x1 : 0x0))
   t94 = (v3655 ^ v3981)
   t95 = (v3983 * v3981)
   t96 = (v3994 >> 0x3c)
   t97 = (v4003 >> 0x20)
   t98 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t99 = zext<?>(v4020)
  t100 = zext<?>(v4023)
  t101 = (v4012 ^ v3990)
  t102 = (v4042 * v3981)
  t103 = (v4049 ^ v3750)
  t104 = (v3882 + v3848)
  t105 = (v4079 - v4071)
  t106 = (v4089 + v4081)
  t107 = (v4091 * v4024)
  t108 = (v4099 + v4071)
  t109 = (v4131 - v4103)
  t110 = (v4103 + v4154)
  t111 = (v4180 - v4178)
  t112 = (v4178 + v4190)
  t113 = (v4246 - v4194)
  t114 = (v4577 - v4103)
  t115 = (v4584 - v4154)
  t116 = (v4592 - v4190)
  t117 = (v4600 - v4403)
  t118 = (v4616 + v4608)
  t119 = (v4103 + v4628)
  t120 = (v4641 + v4154)
  t121 = (v4649 + v4190)
  t122 = (v4657 + v4403)
  t123 = (v4673 + v4665)
  t124 = (v4719 & v4721)
  t125 = (v4723 + v4723)
  t126 = (v4721 + v4738)
  t127 = (v4740 - v4730)
  t128 = (v4742 & v4752)
  t129 = (v4761 >> 0x26)
  t130 = (v4770 >> 0x25)
  t131 = zext<?>(v4779)
  t132 = zext<?>(v4795)
  t133 = (v4744 & v4752)
  t134 = zext<?>(v4819)
  t135 = zext<?>(v4864)
  t136 = (v4865 << 0x26)
  t137 = (v4873 | v4804)
  t138 = (v4839 - v4880)
  t139 = (v4928 | v4935)
  t140 = (v4937 | v4955)
  t141 = (v4957 * v4887)
  t142 = (v4964 + v4880)
  t143 = (v4984 | v4919)
  t144 = (v4986 | v4955)
  t145 = (v4976 * v5004)
  t146 = (v5034 - v5026)
  t147 = zext<?>(v5061)
  t148 = zext<?>(v5064)
  t149 = zext<?>(v5072)
  t150 = zext<?>(v5081)
  t151 = zext<?>(v5086)
  t152 = zext<?>(v5094)
  t153 = zext<?>(v5103)
  t154 = zext<?>(v5106)
  t155 = zext<?>(v5115)
  t156 = (v5123 >> 0x16)
  t157 = (v5132 >> 0x15)
  t158 = zext<?>(v5141)
  t159 = concat(0x0, ((v5158 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v5175) & ~(v5179)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5183)
  t162 = zext<?>(v5194)
  t163 = zext<?>(v5201)
  t164 = zext<?>(v5209)
  t165 = zext<?>(v5218)
  t166 = zext<?>(v5227)
  t167 = (v5219 << 0x16)
  t168 = (v5116 | v5235)
  t169 = (v5249 >> 0x2c)
  t170 = (v4721 >> 0x2b)
  t171 = zext<?>(v5265)
  t172 = concat(0x0, ((v5285 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5289)
  t174 = concat(0x0, ((v5306 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5314)
  t176 = concat(0x0, (((~(v5331) & ~(v5335)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v5377)
  t178 = zext<?>(v5385)
  t179 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v5410)
  t181 = zext<?>(v5418)
  t182 = zext<?>(v5426)
  t183 = zext<?>(v5435)
  t184 = zext<?>(v5444)
  t185 = (v5453 & v5242)
  t186 = zext<?>(v5462)
  t187 = (v5463 << 0x2c)
  t188 = (v5455 - v5026)
  t189 = (v5478 - v5486)
  t190 = (v5488 + v5471)
  t191 = (v5486 + v5026)
  t192 = (v5504 + v5514)
  t193 = (v5537 * v5004)
  t194 = (v5557 - v5549)
  t195 = (v5573 - v5549)
  t196 = (v5549 + v5569)
  t197 = (v5575 - v5569)
  t198 = (v5599 + v5583)
  t199 = (v5622 * v5624)
  t200 = (v5638 + v5630)
  t201 = (v5654 - v5650)
  t202 = (v5662 * v4937)
  t203 = (v5670 + v5650)
  t204 = (v5763 + v4053)
  t205 = (v5765 * v4024)
  t206 = (v5777 - v5773)
  t207 = (v5773 + v4628)
  t208 = (v5799 + v5791)
  t209 = (v5801 + v5787)
  t210 = (v5828 * v5830)
  t211 = (v5836 * v5830)
  t212 = (v5842 + v5838)
  t213 = (v5838 - v5852)
  t214 = (v5864 + v5856)
  t215 = (v5866 * v4986)
  t216 = (v5856 - v5874)
  t217 = (v5886 + v5878)
  t218 = (v5878 - v5896)
  t219 = (v5908 + v5900)
  t220 = (v5900 - v5918)
  t221 = (v5930 + v5922)
  t222 = (v5832 + v2807)
  t223 = (v5944 + v5852)
  t224 = (v5952 + v5874)
  t225 = (v5960 + v5896)
  t226 = (v5968 + v5918)
  t227 = (v5992 + v5984)
  t228 = (v5994 + v4700)
  t229 = (v6188 * v6186)
  t230 = (v6194 >> 0x20)
  t231 = (v6203 >> 0x3c)
  t232 = (v6196 >> (zext<64>(extract<7:0>(v6205)) & 0x3f))
  t233 = (v6212 ^ v6190)
  t234 = (v6221 * v6186)
  t235 = (v6228 ^ v6184)
  t236 = (v6239 * v6232)
  t237 = -(v6241)
  t238 = (v6257 * v6232)
  t239 = -(v6259)
  t240 = (v6275 * v6232)
  t241 = -(v6277)
  t242 = (v6293 * v6232)
  t243 = (v6299 ^ v6184)
  t244 = (v6301 ^ v6295)
  t245 = (v6315 * v6232)
  t246 = (v6321 - v6317)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2247)
  t304 = extract<55:48>(v2247)
  t305 = extract<47:40>(v2247)
  t306 = extract<39:32>(v2247)
  t307 = extract<31:24>(v2247)
  t308 = extract<23:16>(v2247)
  t309 = extract<15:8>(v2247)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v3042)
  t332 = extract<55:48>(v3042)
  t333 = extract<47:40>(v3042)
  t334 = extract<39:32>(v3042)
  t335 = extract<31:24>(v3042)
  t336 = extract<23:16>(v3042)
  t337 = extract<15:8>(v3042)
  t338 = extract<63:56>(v3223)
  t339 = extract<55:48>(v3223)
  t340 = extract<47:40>(v3223)
  t341 = extract<39:32>(v3223)
  t342 = extract<31:24>(v3223)
  t343 = extract<23:16>(v3223)
  t344 = extract<15:8>(v3223)
  t345 = extract<63:56>(v3248)
  t346 = extract<55:48>(v3248)
  t347 = extract<47:40>(v3248)
  t348 = extract<39:32>(v3248)
  t349 = extract<31:24>(v3248)
  t350 = extract<23:16>(v3248)
  t351 = extract<15:8>(v3248)
  t352 = (v3577 - v3584)
  t353 = (extract<31:0>(v3596) & extract<31:0>(v3524))
  t354 = extract<63:56>(v3599)
  t355 = extract<55:48>(v3599)
  t356 = extract<47:40>(v3599)
  t357 = extract<39:32>(v3599)
  t358 = extract<31:24>(v3598)
  t359 = extract<23:16>(v3598)
  t360 = extract<15:8>(v3598)
  t361 = extract<63:56>(v3642)
  t362 = extract<55:48>(v3642)
  t363 = extract<47:40>(v3642)
  t364 = extract<39:32>(v3642)
  t365 = extract<31:24>(v3642)
  t366 = extract<23:16>(v3642)
  t367 = extract<15:8>(v3642)
  t368 = (v3953 - v3960)
  t369 = (0x1 & ((v3891 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v4019)
  t371 = (extract<31:0>(v3979) & v4020)
  t372 = extract<63:56>(v4024)
  t373 = extract<55:48>(v4024)
  t374 = extract<47:40>(v4024)
  t375 = extract<39:32>(v4024)
  t376 = extract<31:24>(v4023)
  t377 = extract<23:16>(v4023)
  t378 = extract<15:8>(v4023)
  t379 = extract<63:56>(v4053)
  t380 = extract<55:48>(v4053)
  t381 = extract<47:40>(v4053)
  t382 = extract<39:32>(v4053)
  t383 = extract<31:24>(v4053)
  t384 = extract<23:16>(v4053)
  t385 = extract<15:8>(v4053)
  t386 = extract<63:56>(v4700)
  t387 = extract<55:48>(v4700)
  t388 = extract<47:40>(v4700)
  t389 = extract<39:32>(v4700)
  t390 = extract<31:24>(v4700)
  t391 = extract<23:16>(v4700)
  t392 = extract<15:8>(v4700)
  t393 = (extract<31:0>(v4772) & 0x39f0249)
  t394 = (v4754 - v4738)
  t395 = (extract<31:0>(v4763) + zext<?>(v4789))
  t396 = (v4754 - v4804)
  t397 = (v4795 - (v4779 + zext<?>(v4813)))
  t398 = extract<63:56>(v4845)
  t399 = extract<55:48>(v4845)
  t400 = extract<47:40>(v4845)
  t401 = extract<39:32>(v4845)
  t402 = extract<31:24>(v4845)
  t403 = extract<23:16>(v4845)
  t404 = extract<15:8>(v4845)
  t405 = (v4819 + 0x3cf8124)
  t406 = extract<63:56>(v4937)
  t407 = extract<55:48>(v4937)
  t408 = extract<47:40>(v4937)
  t409 = extract<39:32>(v4937)
  t410 = extract<31:24>(v4937)
  t411 = extract<23:16>(v4937)
  t412 = extract<15:8>(v4937)
  t413 = extract<63:56>(v4986)
  t414 = extract<55:48>(v4986)
  t415 = extract<47:40>(v4986)
  t416 = extract<39:32>(v4986)
  t417 = extract<31:24>(v4986)
  t418 = extract<23:16>(v4986)
  t419 = extract<15:8>(v4986)
  t420 = extract<63:56>(v5004)
  t421 = extract<55:48>(v5004)
  t422 = extract<47:40>(v5004)
  t423 = extract<39:32>(v5004)
  t424 = extract<31:24>(v5004)
  t425 = extract<23:16>(v5004)
  t426 = extract<15:8>(v5004)
  t427 = extract<63:56>(v5044)
  t428 = extract<55:48>(v5044)
  t429 = extract<47:40>(v5044)
  t430 = extract<39:32>(v5044)
  t431 = extract<31:24>(v5044)
  t432 = extract<23:16>(v5044)
  t433 = extract<15:8>(v5044)
  t434 = extract<31:0>(v4721)
  t435 = (v5061 & 0x18626a)
  t436 = (v5064 + v5064)
  t437 = extract<31:0>((v4721 + v5059))
  t438 = (v5081 & 0x3fffff)
  t439 = -(v5072)
  t440 = extract<31:0>((v4721 + v5095))
  t441 = (v5103 + 0x18626a)
  t442 = (v5106 & 0x3fffff)
  t443 = (extract<31:0>(v5134) & 0x2fb314)
  t444 = (v5086 - 0x18626a)
  t445 = (v5115 - v5086)
  t446 = (extract<31:0>(v5125) + extract<31:0>(v5164))
  t447 = extract<31:0>((v5184 + v5192))
  t448 = (v5194 & 0x3fffff)
  t449 = (v5194 - v5141)
  t450 = (v5209 - extract<31:0>(v5181))
  t451 = (0x3fffff & v5218)
  t452 = (extract<31:0>(v5258) & 0xeee79)
  t453 = (v5183 & 0x3fffff)
  t454 = (extract<31:0>(v5287) & extract<31:0>(v5164))
  t455 = (v5201 - 0x37d98a)
  t456 = (extract<31:0>(v5312) | v5289)
  t457 = (v5227 - v5201)
  t458 = extract<63:56>(v5349)
  t459 = extract<55:48>(v5349)
  t460 = extract<47:40>(v5349)
  t461 = extract<39:32>(v5349)
  t462 = extract<31:24>(v5349)
  t463 = extract<23:16>(v5349)
  t464 = extract<15:8>(v5349)
  t465 = extract<63:56>(v4968)
  t466 = extract<55:48>(v4968)
  t467 = extract<47:40>(v4968)
  t468 = extract<39:32>(v4968)
  t469 = extract<31:24>(v4968)
  t470 = extract<23:16>(v4968)
  t471 = extract<15:8>(v4968)
  t472 = (v5141 | extract<31:0>(v5181))
  t473 = -(v5377)
  t474 = (v5385 & 0x3fffff)
  t475 = (extract<31:0>(v5408) & extract<31:0>(v5181))
  t476 = (v5410 | extract<31:0>(v5375))
  t477 = (v5418 + v5265)
  t478 = (v5314 + extract<31:0>(v5251))
  t479 = (v5435 - v5426)
  t480 = (v5444 + 0x7773c)
  t481 = extract<63:56>(v5518)
  t482 = extract<55:48>(v5518)
  t483 = extract<47:40>(v5518)
  t484 = extract<39:32>(v5518)
  t485 = extract<31:24>(v5518)
  t486 = extract<23:16>(v5518)
  t487 = extract<15:8>(v5518)
  t488 = extract<63:56>(v5603)
  t489 = extract<55:48>(v5603)
  t490 = extract<47:40>(v5603)
  t491 = extract<39:32>(v5603)
  t492 = extract<31:24>(v5603)
  t493 = extract<23:16>(v5603)
  t494 = extract<15:8>(v5603)
  t495 = extract<63:56>(v5682)
  t496 = extract<55:48>(v5682)
  t497 = extract<47:40>(v5682)
  t498 = extract<39:32>(v5682)
  t499 = extract<31:24>(v5682)
  t500 = extract<23:16>(v5682)
  t501 = extract<15:8>(v5682)
  t502 = extract<63:56>(v5809)
  t503 = extract<55:48>(v5809)
  t504 = extract<47:40>(v5809)
  t505 = extract<39:32>(v5809)
  t506 = extract<31:24>(v5809)
  t507 = extract<23:16>(v5809)
  t508 = extract<15:8>(v5809)
  t509 = extract<63:56>(v6064)
  t510 = extract<55:48>(v6064)
  t511 = extract<47:40>(v6064)
  t512 = extract<39:32>(v6064)
  t513 = extract<31:24>(v6064)
  t514 = extract<23:16>(v6064)
  t515 = extract<15:8>(v6064)
  t516 = extract<63:56>(v6080)
  t517 = extract<55:48>(v6080)
  t518 = extract<47:40>(v6080)
  t519 = extract<39:32>(v6080)
  t520 = extract<31:24>(v6080)
  t521 = extract<23:16>(v6080)
  t522 = extract<15:8>(v6080)
  t523 = extract<63:56>(v6038)
  t524 = extract<55:48>(v6038)
  t525 = extract<47:40>(v6038)
  t526 = extract<39:32>(v6038)
  t527 = extract<31:24>(v6038)
  t528 = extract<23:16>(v6038)
  t529 = extract<15:8>(v6038)
  t530 = extract<63:56>(v6094)
  t531 = extract<55:48>(v6094)
  t532 = extract<47:40>(v6094)
  t533 = extract<39:32>(v6094)
  t534 = extract<31:24>(v6094)
  t535 = extract<23:16>(v6094)
  t536 = extract<15:8>(v6094)
  t537 = extract<63:56>(v6072)
  t538 = extract<55:48>(v6072)
  t539 = extract<47:40>(v6072)
  t540 = extract<39:32>(v6072)
  t541 = extract<31:24>(v6072)
  t542 = extract<23:16>(v6072)
  t543 = extract<15:8>(v6072)
  t544 = extract<7:0>(v6317)
  t545 = (0x2 * extract<7:0>(v6317))
  t546 = (0x3 * extract<7:0>(v6317))
  t547 = (0x4 * extract<7:0>(v6317))
  t548 = (0x5 * extract<7:0>(v6317))
  t549 = (0x6 * extract<7:0>(v6317))
  t550 = (0x7 * extract<7:0>(v6317))
  t551 = (0x8 * extract<7:0>(v6317))
  t552 = (0x9 * extract<7:0>(v6317))
  t553 = (0xa * extract<7:0>(v6317))
  t554 = (0xb * extract<7:0>(v6317))
  t555 = (0xc * extract<7:0>(v6317))
  t556 = (0xd * extract<7:0>(v6317))
  t557 = (0xe * extract<7:0>(v6317))
  t558 = (0xf * extract<7:0>(v6317))
  t559 = (0x10 * extract<7:0>(v6317))
  t560 = (0x11 * extract<7:0>(v6317))
  t561 = (0x12 * extract<7:0>(v6317))
  t562 = (0x13 * extract<7:0>(v6317))
  t563 = (0x14 * extract<7:0>(v6317))
  t564 = (0x15 * extract<7:0>(v6317))
  t565 = (0x16 * extract<7:0>(v6317))
  t566 = (0x17 * extract<7:0>(v6317))
  t567 = (0x18 * extract<7:0>(v6317))
  t568 = (0x19 * extract<7:0>(v6317))
  t569 = (0x1a * extract<7:0>(v6317))
  t570 = (0x1b * extract<7:0>(v6317))
  t571 = (0x1c * extract<7:0>(v6317))
  t572 = (0x1d * extract<7:0>(v6317))
  t573 = (0x1e * extract<7:0>(v6317))
  t574 = (0x1f * extract<7:0>(v6317))
  t575 = (0x20 * extract<7:0>(v6317))
  t576 = (0x21 * extract<7:0>(v6317))
  t577 = (0x22 * extract<7:0>(v6317))
  t578 = (0x23 * extract<7:0>(v6317))
  t579 = (0x24 * extract<7:0>(v6317))
  t580 = (0x25 * extract<7:0>(v6317))
  t581 = (0x26 * extract<7:0>(v6317))
  t582 = (0x27 * extract<7:0>(v6317))
  t583 = (0x28 * extract<7:0>(v6317))
  t584 = (0x29 * extract<7:0>(v6317))
  t585 = (0x2a * extract<7:0>(v6317))
  t586 = (0x2b * extract<7:0>(v6317))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18095f7a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180538f5f: mov rbp, rsp
    rbp = v2783;

    // 0x180538f69: mov r13, r12
    r13 = v2673;

    // 0x180538f6c: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180538f71: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180538fa4: mov rcx, rax
    rcx = v2841;

    // 0x180538fb7: imul rdi, r10
    rdi = v2861;

    // 0x180538fd2: mov rcx, rax
    rcx = v2841;

    // 0x180538fe5: imul rdi, r10
    rdi = v2921;

    // 0x180539013: mov rcx, rax
    rcx = v2979;

    // 0x180539016: imul rcx, r10
    rcx = v2987;

    // 0x180539048: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180539057: mov rbx, r15
    rbx = v3042;

    // 0x18053905e: sub rbx, r11
    rbx = t1;

    // 0x180539075: imul r8, rbx
    r8 = v3059;

    // 0x180539079: add r8, r9
    r8 = t2;

    // 0x18053908c: add r8, r11
    r8 = t3;

    // 0x18053908f: imul r8, rdi
    r8 = v3137;

    // 0x1805390b4: sub rax, r8
    rax = t4;

    // 0x1805390b7: add rdx, r8
    rdx = t5;

    // 0x1805390ba: imul rax, r11
    rax = v3203;

    // 0x1805390be: add rdx, rax
    rdx = t6;

    // 0x1805390c8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805390d7: mov r11, rcx
    r11 = v3242;

    // 0x1805390da: mov rdx, rcx
    rdx = v3242;

    // 0x1805390dd: xor r11, rax
    r11 = t7;

    // 0x1805390e0: imul r11, rax
    r11 = t8;

    // 0x1805390e4: mov rcx, r11
    rcx = v3257;

    // 0x1805390e7: shr rcx, 0x3c
    rcx = t9;

    // 0x1805390eb: mov r9, r11
    r9 = v3257;

    // 0x1805390ee: shr r9, 0x20
    r9 = t10;

    // 0x1805390f2: shr r9, cl
    r9 = t11;

    // 0x1805390ff: mov r14, rdx
    r14 = v3248;

    // 0x180539102: xor r14, rbx
    r14 = t12;

    // 0x180539105: imul r14, rbx
    r14 = t13;

    // 0x180539109: mov rcx, r14
    rcx = v3297;

    // 0x18053910c: shr rcx, 0x3c
    rcx = t14;

    // 0x180539110: mov r8, r14
    r8 = v3297;

    // 0x180539113: shr r8, 0x20
    r8 = t15;

    // 0x180539117: shr r8, cl
    r8 = t16;

    // 0x18053911a: xor r9, r11
    r9 = t17;

    // 0x18053911d: imul r9, rax
    r9 = t18;

    // 0x180539121: xor r8, r14
    r8 = t19;

    // 0x180539124: imul r8, rbx
    r8 = t20;

    // 0x180539128: xor r9, r8
    r9 = t21;

    // 0x180539135: add rax, r9
    rax = t22;

    // 0x180539142: mov r11, rdx
    r11 = v3248;

    // 0x180539145: xor r11, r9
    r11 = t23;

    // 0x180539148: imul r11, r9
    r11 = t24;

    // 0x18053914c: mov rcx, r11
    rcx = v3376;

    // 0x18053914f: shr rcx, 0x3c
    rcx = t25;

    // 0x180539153: mov rbx, r11
    rbx = v3376;

    // 0x180539156: shr rbx, 0x20
    rbx = t26;

    // 0x18053915a: shr rbx, cl
    rbx = t27;

    // 0x18053915d: xor rbx, r11
    rbx = t28;

    // 0x180539160: imul rbx, r9
    rbx = t29;

    // 0x180539164: xor rbx, r8
    rbx = t30;

    // 0x180539171: xor r9, rbx
    r9 = t31;

    // 0x18053917e: mov rbx, rdx
    rbx = v3248;

    // 0x180539185: xor rbx, r11
    rbx = t32;

    // 0x180539188: imul rbx, r11
    rbx = t33;

    // 0x18053918c: mov rcx, rbx
    rcx = v3454;

    // 0x18053918f: shr rcx, 0x3c
    rcx = t34;

    // 0x180539193: mov r14, rbx
    r14 = v3454;

    // 0x180539196: shr r14, 0x20
    r14 = t35;

    // 0x18053919a: shr r14, cl
    r14 = t36;

    // 0x18053919d: xor r14, rbx
    r14 = t37;

    // 0x1805391a0: imul r14, r11
    r14 = t38;

    // 0x1805391a4: xor r14, r8
    r14 = t39;

    // 0x1805391b1: xor rcx, r14
    rcx = t40;

    // 0x1805391b6: or rcx, r9
    rcx = t41;

    // 0x1805391b9: sete bl
    rbx = t42;

    // 0x1805391c6: mov r11, rdx
    r11 = v3248;

    // 0x1805391c9: xor r11, r9
    r11 = t43;

    // 0x1805391cc: imul r11, r9
    r11 = t44;

    // 0x1805391d0: mov rcx, r11
    rcx = v3537;

    // 0x1805391d3: shr rcx, 0x3c
    rcx = t45;

    // 0x1805391d7: mov r14, r11
    r14 = v3537;

    // 0x1805391da: shr r14, 0x20
    r14 = t46;

    // 0x1805391de: shr r14, cl
    r14 = t47;

    // 0x1805391e1: xor r14, r11
    r14 = t48;

    // 0x1805391e4: imul r14, r9
    r14 = t49;

    // 0x1805391e8: xor r14, r8
    r14 = t50;

    // 0x1805391fd: sete cl
    rcx = t51;

    // 0x180539200: and ecx, ebx
    rcx = t52;

    // 0x180539202: mov rdx, rcx
    rdx = v3599;

    // 0x180539226: imul r9, r15
    r9 = t53;

    // 0x18053922a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180539239: add r9, rcx
    r9 = t54;

    // 0x180539246: mov r11, r9
    r11 = v3655;

    // 0x180539249: xor r11, r8
    r11 = t55;

    // 0x18053924c: imul r11, r8
    r11 = t56;

    // 0x180539250: mov rcx, r11
    rcx = v3674;

    // 0x180539253: shr rcx, 0x3c
    rcx = t57;

    // 0x180539257: mov rbx, r11
    rbx = v3674;

    // 0x18053925a: shr rbx, 0x20
    rbx = t58;

    // 0x18053925e: shr rbx, cl
    rbx = t59;

    // 0x18053926b: mov r15, r9
    r15 = v3655;

    // 0x18053926e: xor r15, r14
    r15 = t60;

    // 0x180539271: imul r15, r14
    r15 = t61;

    // 0x180539275: mov rcx, r15
    rcx = v3714;

    // 0x180539278: shr rcx, 0x3c
    rcx = t62;

    // 0x18053927c: mov r12, r15
    r12 = v3714;

    // 0x18053927f: shr r12, 0x20
    r12 = t63;

    // 0x180539283: shr r12, cl
    r12 = t64;

    // 0x180539286: xor rbx, r11
    rbx = t65;

    // 0x180539289: imul rbx, r8
    rbx = t66;

    // 0x18053928d: xor r12, r15
    r12 = t67;

    // 0x180539290: imul r12, r14
    r12 = t68;

    // 0x180539294: xor r12, rbx
    r12 = t69;

    // 0x1805392a1: xor r11, r12
    r11 = t70;

    // 0x1805392ae: mov r14, r9
    r14 = v3655;

    // 0x1805392b1: xor r14, r8
    r14 = t71;

    // 0x1805392b4: imul r14, r8
    r14 = t72;

    // 0x1805392b8: mov rcx, r14
    rcx = v3792;

    // 0x1805392bb: shr rcx, 0x3c
    rcx = t73;

    // 0x1805392bf: mov r15, r14
    r15 = v3792;

    // 0x1805392c2: shr r15, 0x20
    r15 = t74;

    // 0x1805392c6: shr r15, cl
    r15 = t75;

    // 0x1805392c9: xor r15, r14
    r15 = t76;

    // 0x1805392cc: imul r15, r8
    r15 = t77;

    // 0x1805392d0: xor r15, rbx
    r15 = t78;

    // 0x1805392dd: xor rcx, r15
    rcx = t79;

    // 0x1805392e0: imul rax, rdx
    rax = t80;

    // 0x1805392f7: sub r8, rax
    r8 = t81;

    // 0x1805392fa: imul r8, rdx
    r8 = v3874;

    // 0x1805392fe: or rcx, r11
    rcx = t82;

    // 0x180539301: sete r11b
    r11 = t83;

    // 0x18053930f: mov r15, r9
    r15 = v3655;

    // 0x180539312: xor r15, r14
    r15 = t84;

    // 0x180539315: imul r15, r14
    r15 = t85;

    // 0x180539319: mov rcx, r15
    rcx = v3906;

    // 0x18053931c: shr rcx, 0x3c
    rcx = t86;

    // 0x180539320: mov r12, r15
    r12 = v3906;

    // 0x180539323: shr r12, 0x20
    r12 = t87;

    // 0x180539327: shr r12, cl
    r12 = t88;

    // 0x18053932a: xor r12, r15
    r12 = t89;

    // 0x18053932d: imul r12, r14
    r12 = t90;

    // 0x180539331: and r10b, r11b
    r10 = t91;

    // 0x180539334: xor r12, rbx
    r12 = t92;

    // 0x180539346: sete dl
    rdx = t93;

    // 0x180539349: mov r14, rdx
    r14 = v3977;

    // 0x180539356: xor r9, r11
    r9 = t94;

    // 0x180539359: imul r9, r11
    r9 = t95;

    // 0x18053935d: mov rcx, r9
    rcx = v3990;

    // 0x180539360: shr rcx, 0x3c
    rcx = t96;

    // 0x180539364: mov rdx, r9
    rdx = v3990;

    // 0x180539367: shr rdx, 0x20
    rdx = t97;

    // 0x18053936b: shr rdx, cl
    rdx = t98;

    // 0x18053936e: movzx ecx, r10b
    rcx = t99;

    // 0x180539372: and r14d, ecx
    r14 = t100;

    // 0x180539379: xor rdx, r9
    rdx = t101;

    // 0x18053937c: imul rdx, r11
    rdx = t102;

    // 0x180539380: xor rdx, rbx
    rdx = t103;

    // 0x18053938a: add r8, rax
    r8 = t104;

    // 0x18053938d: mov rcx, rdx
    rcx = v4053;

    // 0x180539390: sub rcx, r8
    rcx = t105;

    // 0x18053939d: add rax, rcx
    rax = t106;

    // 0x1805393a0: imul rax, r14
    rax = t107;

    // 0x1805393a4: add rax, r8
    rax = t108;

    // 0x1805393a7: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x1805393c0: sub rdx, rax
    rdx = t109;

    // 0x1805393ca: imul rdx, rcx
    rdx = v4133;

    // 0x1805393da: lea rdi, [rax + rdx]
    rdi = t110;

    // 0x1805393e8: sub rsi, rdi
    rsi = t111;

    // 0x1805393eb: imul rsi, rcx
    rsi = v4182;

    // 0x1805393ef: add rdi, rsi
    rdi = t112;

    // 0x1805393f2: mov r10, qword ptr [r13 + 0x170]
    r10 = v2411;

    // 0x1805393f9: mov r12, r13
    r12 = v2805;

    // 0x180539406: mov r11, r10
    r11 = v4202;

    // 0x180539409: xor r11, r9
    r11 = v4206;

    // 0x180539410: mov rcx, r11
    rcx = v4217;

    // 0x180539417: mov r13, r11
    r13 = v4217;

    // 0x18053941e: shr r13, cl
    r13 = v4232;

    // 0x18053942b: sub rbx, rdi
    rbx = t113;

    // 0x18053943f: mov r11, r10
    r11 = v4202;

    // 0x180539442: xor r11, r9
    r11 = v4267;

    // 0x180539449: mov rcx, r11
    rcx = v4278;

    // 0x180539450: mov rdi, r11
    rdi = v4278;

    // 0x18053946e: mov r11, r10
    r11 = v4202;

    // 0x180539471: xor r11, r9
    r11 = v4325;

    // 0x180539478: mov rcx, r11
    rcx = v4336;

    // 0x18053947f: mov r14, r11
    r14 = v4336;

    // 0x1805394b1: imul rbx, r8
    rbx = v4248;

    // 0x1805394b5: mov r14, r8
    r14 = v4401;

    // 0x1805394d7: mov r9, r10
    r9 = v4202;

    // 0x1805394da: xor r9, r8
    r9 = v4436;

    // 0x1805394e1: mov rcx, r9
    rcx = v4458;

    // 0x1805394e8: mov r11, r9
    r11 = v4458;

    // 0x180539524: xor r10, rdi
    r10 = v4528;

    // 0x18053952b: mov rcx, r10
    rcx = v4537;

    // 0x180539532: mov r9, r10
    r9 = v4537;

    // 0x180539546: sub r9, rax
    r9 = t114;

    // 0x180539549: sub r9, rdx
    r9 = t115;

    // 0x18053954c: sub r9, rsi
    r9 = t116;

    // 0x18053954f: sub r9, rbx
    r9 = t117;

    // 0x18053955c: add rcx, r9
    rcx = t118;

    // 0x18053955f: mov r15, r12
    r15 = v4204;

    // 0x180539562: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18053956d: add rax, rdi
    rax = t119;

    // 0x180539570: add rax, rdx
    rax = t120;

    // 0x180539573: add rax, rsi
    rax = t121;

    // 0x180539576: add rax, rbx
    rax = t122;

    // 0x180539583: add rdx, rax
    rdx = t123;

    // 0x180539586: mov r10, r8
    r10 = v4521;

    // 0x180539591: add rdx, rcx
    rdx = v4675;

    // 0x1805395a2: mov r12, qword ptr [rbp - 0x48]
    r12 = v3248;

    // 0x1805395a6: and rax, r12
    rax = t124;

    // 0x1805395a9: add rax, rax
    rax = t125;

    // 0x1805395b6: lea rcx, [r12 + rdx]
    rcx = t126;

    // 0x1805395ba: mov rsi, rcx
    rsi = v4740;

    // 0x1805395bd: sub rcx, rax
    rcx = t127;

    // 0x1805395ca: and rsi, rdi
    rsi = t128;

    // 0x1805395cd: mov rax, r12
    rax = v4721;

    // 0x1805395d0: shr rax, 0x26
    rax = t129;

    // 0x1805395d4: mov r8, r12
    r8 = v4721;

    // 0x1805395d7: shr r8, 0x25
    r8 = t130;

    // 0x1805395db: and r8d, 0x39f0249
    r8 = t131;

    // 0x1805395e5: adc eax, 0
    rax = t132;

    // 0x1805395e8: and rcx, rdi
    rcx = t133;

    // 0x1805395ee: sbb eax, r8d
    rax = t134;

    // 0x1805395f5: mov rdi, qword ptr [r15 + 0x38]
    rdi = v2050;

    // 0x1805395f9: mov rbx, qword ptr [r15 + 0x78]
    rbx = v2048;

    // 0x1805395fd: mov r11, qword ptr [r15 + 0x80]
    r11 = v2049;

    // 0x180539604: mov rsi, qword ptr [r15 + 0xf0]
    rsi = v2247;

    // 0x180539619: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2881;

    // 0x180539621: add eax, 0x3cf8124
    rax = t135;

    // 0x180539626: shl rax, 0x26
    rax = t136;

    // 0x18053962a: or rax, rcx
    rax = t137;

    // 0x18053962d: sub rdi, rax
    rdi = t138;

    // 0x180539630: mov rcx, r10
    rcx = v4683;

    // 0x180539633: or rcx, r14
    rcx = v4407;

    // 0x18053963a: mov r10, qword ptr [rbp - 0x28]
    r10 = v4165;

    // 0x18053963e: mov r8, r10
    r8 = v4915;

    // 0x180539641: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4141;

    // 0x18053964b: mov r14, qword ptr [rbp - 0x38]
    r14 = v4024;

    // 0x18053964f: or r8, r14
    r8 = t139;

    // 0x180539656: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3854;

    // 0x18053965a: or r8, rcx
    r8 = t140;

    // 0x18053965d: imul r8, rdi
    r8 = t141;

    // 0x180539661: add r8, rax
    r8 = t142;

    // 0x180539664: sub rbx, rdx
    rbx = v4841;

    // 0x180539667: mov rax, r14
    rax = v4935;

    // 0x18053966a: or rax, rsi
    rax = t143;

    // 0x180539671: or rax, rcx
    rax = t144;

    // 0x180539678: imul rbx, rax
    rbx = t145;

    // 0x18053967c: add rbx, rdx
    rbx = v5022;

    // 0x18053967f: mov rax, qword ptr [rbp - 0x20]
    rax = v3042;

    // 0x180539683: sub rax, rbx
    rax = t146;

    // 0x180539686: imul rax, r10
    rax = v5036;

    // 0x180539693: mov eax, r12d
    rax = t147;

    // 0x180539696: and eax, ecx
    rax = t148;

    // 0x180539698: add eax, eax
    rax = t149;

    // 0x18053969a: lea r15d, [r12 + rcx]
    r15 = t150;

    // 0x1805396a4: and r15d, r9d
    r15 = t151;

    // 0x1805396a7: neg eax
    rax = t152;

    // 0x1805396a9: lea edi, [r12 + rax]
    rdi = t153;

    // 0x1805396ad: add edi, 0x18626a
    rdi = t154;

    // 0x1805396b3: and edi, r9d
    rdi = t155;

    // 0x1805396b6: mov rax, r12
    rax = v4721;

    // 0x1805396b9: shr rax, 0x16
    rax = t156;

    // 0x1805396bd: mov r10, r12
    r10 = v4721;

    // 0x1805396c0: shr r10, 0x15
    r10 = t157;

    // 0x1805396c4: and r10d, 0x2fb314
    r10 = t158;

    // 0x1805396d1: setb r14b
    r14 = t159;

    // 0x1805396da: seta sil
    rsi = t160;

    // 0x1805396de: add eax, r14d
    rax = t161;

    // 0x1805396e6: lea r15d, [rax + rcx]
    r15 = t162;

    // 0x1805396f0: mov edx, r15d
    rdx = t162;

    // 0x1805396f3: and edx, r9d
    rdx = t163;

    // 0x1805396f6: sub r15d, r10d
    r15 = t164;

    // 0x1805396f9: sub r15d, esi
    r15 = t165;

    // 0x1805396fc: and r9d, r15d
    r9 = t166;

    // 0x1805396ff: shl r15, 0x16
    r15 = t167;

    // 0x180539703: or rdi, r15
    rdi = t168;

    // 0x180539706: mov r15, r12
    r15 = v4721;

    // 0x180539709: shr r15, 0x2c
    r15 = t169;

    // 0x18053970d: shr r12, 0x2b
    r12 = t170;

    // 0x180539711: and r12d, 0xeee79
    r12 = t171;

    // 0x18053971f: sete cl
    rcx = t172;

    // 0x180539722: and ecx, r14d
    rcx = t173;

    // 0x18053972a: setb al
    rax = t174;

    // 0x18053972d: or eax, ecx
    rax = t175;

    // 0x18053973e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2941;

    // 0x180539753: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3223;

    // 0x18053975e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4700;

    // 0x180539762: mov r13, qword ptr [rbp - 0x50]
    r13 = v4626;

    // 0x18053976e: seta cl
    rcx = t176;

    // 0x180539771: or r10d, esi
    r10 = t177;

    // 0x180539774: neg r10d
    r10 = t178;

    // 0x180539780: sete dl
    rdx = t179;

    // 0x180539783: and edx, esi
    rdx = t180;

    // 0x180539785: or edx, ecx
    rdx = t181;

    // 0x180539787: add edx, r12d
    rdx = t182;

    // 0x18053978a: add eax, r15d
    rax = t183;

    // 0x18053978d: sub eax, edx
    rax = t184;

    // 0x180539799: and rcx, rdi
    rcx = t185;

    // 0x18053979c: add eax, 0x7773c
    rax = t186;

    // 0x1805397a1: shl rax, 0x2c
    rax = t187;

    // 0x1805397a5: sub rcx, rbx
    rcx = t188;

    // 0x1805397a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5044;

    // 0x1805397ac: sub rcx, rdx
    rcx = t189;

    // 0x1805397af: add rcx, rax
    rcx = t190;

    // 0x1805397b2: add rdx, rbx
    rdx = t191;

    // 0x1805397b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4897;

    // 0x1805397b9: imul rcx, rdi
    rcx = v5496;

    // 0x1805397bd: add rdx, rcx
    rdx = t192;

    // 0x1805397c4: sub r11, r9
    r11 = v4843;

    // 0x1805397c7: imul r11, qword ptr [rbp - 0x58]
    r11 = t193;

    // 0x1805397cc: add r11, r9
    r11 = v5545;

    // 0x1805397cf: mov rax, qword ptr [rbp - 0x48]
    rax = v3248;

    // 0x1805397d3: sub rax, r11
    rax = t194;

    // 0x1805397d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4165;

    // 0x1805397da: imul rax, r8
    rax = v5559;

    // 0x1805397de: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4845;

    // 0x1805397e2: sub rcx, r11
    rcx = t195;

    // 0x1805397e5: add r11, rax
    r11 = t196;

    // 0x1805397e8: sub rcx, rax
    rcx = t197;

    // 0x1805397eb: imul rcx, rdi
    rcx = v5591;

    // 0x1805397ef: add rcx, r11
    rcx = t198;

    // 0x180539803: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3642;

    // 0x18053980a: imul rax, rdx
    rax = t199;

    // 0x18053980e: sub rax, r14
    rax = v5626;

    // 0x18053981b: add rcx, rax
    rcx = t200;

    // 0x18053981e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3854;

    // 0x180539822: imul rcx, rsi
    rcx = v5640;

    // 0x180539826: sub rdx, r14
    rdx = v5624;

    // 0x180539829: sub rdx, rcx
    rdx = t201;

    // 0x18053982c: imul rdx, qword ptr [rbp - 0x70]
    rdx = t202;

    // 0x180539831: add rdx, rcx
    rdx = t203;

    // 0x180539834: add rdx, r14
    rdx = v5674;

    // 0x180539849: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3010;

    // 0x180539850: or rcx, rax
    rcx = v5707;

    // 0x180539853: or rcx, rdi
    rcx = v5512;

    // 0x180539856: mov rax, qword ptr [rbp - 0x90]
    rax = v4202;

    // 0x18053985d: sub rax, r9
    rax = v5730;

    // 0x180539864: add rcx, r9
    rcx = v5347;

    // 0x180539878: add rax, qword ptr [rbp - 0x98]
    rax = t204;

    // 0x18053987f: imul rax, qword ptr [rbp - 0x38]
    rax = t205;

    // 0x18053988e: sub rcx, rax
    rcx = t206;

    // 0x180539891: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5779;

    // 0x180539896: add rax, qword ptr [rbp - 0x88]
    rax = t207;

    // 0x1805398a7: add rdx, rax
    rdx = t208;

    // 0x1805398aa: add rdx, rcx
    rdx = t209;

    // 0x1805398be: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3599;

    // 0x1805398c5: imul rax, rcx
    rax = t210;

    // 0x1805398d3: imul rdx, rcx
    rdx = t211;

    // 0x1805398e1: add rcx, rdx
    rcx = t212;

    // 0x1805398e4: imul rcx, rsi
    rcx = v5844;

    // 0x1805398e8: sub rdx, rcx
    rdx = t213;

    // 0x1805398f5: add rsi, rdx
    rsi = t214;

    // 0x1805398f8: imul rsi, qword ptr [rbp - 0x18]
    rsi = t215;

    // 0x1805398fd: sub rdx, rsi
    rdx = t216;

    // 0x18053990a: add rdi, rdx
    rdi = t217;

    // 0x18053990d: imul rdi, r8
    rdi = v5888;

    // 0x180539911: sub rdx, rdi
    rdx = t218;

    // 0x18053991e: add r8, rdx
    r8 = t219;

    // 0x180539921: imul r8, qword ptr [rbp - 0x78]
    r8 = v5910;

    // 0x180539926: sub rdx, r8
    rdx = t220;

    // 0x180539933: add r9, rdx
    r9 = t221;

    // 0x18053993b: add rax, qword ptr [rbp - 0xc8]
    rax = t222;

    // 0x180539942: add rax, rcx
    rax = t223;

    // 0x180539945: add rax, rsi
    rax = t224;

    // 0x180539948: add rax, rdi
    rax = t225;

    // 0x18053994b: add rax, r8
    rax = t226;

    // 0x18053994e: add rax, r9
    rax = v5976;

    // 0x18053995b: add rcx, rax
    rcx = t227;

    // 0x18053995e: add rcx, qword ptr [rbp - 0x10]
    rcx = t228;

    // 0x180539962: mov r12, r13
    r12 = v5351;

    // 0x18053996c: pop rbp
    rbp = v2057;

    // 0x18039f1e5: mov rsp, r12
    rsp = v6010;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4968;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5518;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5603;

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
    r9 = v2051;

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
    rsi = v5682;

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
    rax = v5744;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v6052;

    // 0x18019f210: mov r8, rcx
    r8 = v6052;

    // 0x18019f213: imul r8, rax
    r8 = t229;

    // 0x18019f217: mov r14, r8
    r14 = v6190;

    // 0x18019f21a: shr r14, 0x20
    r14 = t230;

    // 0x18019f21e: mov rcx, r8
    rcx = v6190;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t231;

    // 0x18019f225: shr r14, cl
    r14 = t232;

    // 0x18019f228: mov rsi, rdx
    rsi = v6054;

    // 0x18019f22b: xor r14, r8
    r14 = t233;

    // 0x18019f22e: imul r14, rax
    r14 = t234;

    // 0x18019f232: xor r14, rdi
    r14 = t235;

    // 0x18019f23f: imul rax, r14
    rax = t236;

    // 0x18019f24a: neg rax
    rax = t237;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t238;

    // 0x18019f266: neg rax
    rax = t239;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t240;

    // 0x18019f282: neg rax
    rax = t241;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t242;

    // 0x18019f2a1: xor r8, rdi
    r8 = t243;

    // 0x18019f2a4: xor r8, rax
    r8 = t244;

    // 0x18019f2b1: imul rax, r14
    rax = t245;

    // 0x18019f2bc: sub r9, rax
    r9 = t246;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee7f = t254;
    *(uint8_t*)0x7fff001fee7e = t255;
    *(uint8_t*)0x7fff001fee7d = t256;
    *(uint8_t*)0x7fff001fee7c = t257;
    *(uint8_t*)0x7fff001fee7b = t258;
    *(uint8_t*)0x7fff001fee7a = t259;
    *(uint8_t*)0x7fff001fee79 = t260;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001feebf = t268;
    *(uint8_t*)0x7fff001feebe = t269;
    *(uint8_t*)0x7fff001feebd = t270;
    *(uint8_t*)0x7fff001feebc = t271;
    *(uint8_t*)0x7fff001feebb = t272;
    *(uint8_t*)0x7fff001feeba = t273;
    *(uint8_t*)0x7fff001feeb9 = t274;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t275;
    *(uint8_t*)0x7fff001feec6 = t276;
    *(uint8_t*)0x7fff001feec5 = t277;
    *(uint8_t*)0x7fff001feec4 = t278;
    *(uint8_t*)0x7fff001feec3 = t279;
    *(uint8_t*)0x7fff001feec2 = t280;
    *(uint8_t*)0x7fff001feec1 = t281;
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
    *(uint8_t*)0x7fff001feee7 = t282;
    *(uint8_t*)0x7fff001feee6 = t283;
    *(uint8_t*)0x7fff001feee5 = t284;
    *(uint8_t*)0x7fff001feee4 = t285;
    *(uint8_t*)0x7fff001feee3 = t286;
    *(uint8_t*)0x7fff001feee2 = t287;
    *(uint8_t*)0x7fff001feee1 = t288;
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
    *(uint8_t*)0x7fff001feeff = t289;
    *(uint8_t*)0x7fff001feefe = t290;
    *(uint8_t*)0x7fff001feefd = t291;
    *(uint8_t*)0x7fff001feefc = t292;
    *(uint8_t*)0x7fff001feefb = t293;
    *(uint8_t*)0x7fff001feefa = t294;
    *(uint8_t*)0x7fff001feef9 = t295;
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
    *(uint8_t*)0x7fff001fef0f = t296;
    *(uint8_t*)0x7fff001fef0e = t297;
    *(uint8_t*)0x7fff001fef0d = t298;
    *(uint8_t*)0x7fff001fef0c = t299;
    *(uint8_t*)0x7fff001fef0b = t300;
    *(uint8_t*)0x7fff001fef0a = t301;
    *(uint8_t*)0x7fff001fef09 = t302;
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
    *(uint8_t*)0x7fff001fef37 = t303;
    *(uint8_t*)0x7fff001fef36 = t304;
    *(uint8_t*)0x7fff001fef35 = t305;
    *(uint8_t*)0x7fff001fef34 = t306;
    *(uint8_t*)0x7fff001fef33 = t307;
    *(uint8_t*)0x7fff001fef32 = t308;
    *(uint8_t*)0x7fff001fef31 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef7f = t317;
    *(uint8_t*)0x7fff001fef7e = t318;
    *(uint8_t*)0x7fff001fef7d = t319;
    *(uint8_t*)0x7fff001fef7c = t320;
    *(uint8_t*)0x7fff001fef7b = t321;
    *(uint8_t*)0x7fff001fef7a = t322;
    *(uint8_t*)0x7fff001fef79 = t323;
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
    *(uint8_t*)0x7fff001fefbf = t324;
    *(uint8_t*)0x7fff001fefbe = t325;
    *(uint8_t*)0x7fff001fefbd = t326;
    *(uint8_t*)0x7fff001fefbc = t327;
    *(uint8_t*)0x7fff001fefbb = t328;
    *(uint8_t*)0x7fff001fefba = t329;
    *(uint8_t*)0x7fff001fefb9 = t330;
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

    // 0x1803d17e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18095f7b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18095f7c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18095f7db: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180538f5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180538f93: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9e018a4d42f850b6;

    // 0x180538fc1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x180538fef: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x2e;
    *(uint8_t*)0x7fff001fed7e = 0xe6;
    *(uint8_t*)0x7fff001fed7d = 0x1a;
    *(uint8_t*)0x7fff001fed7c = 0x92;
    *(uint8_t*)0x7fff001fed7b = 0x77;
    *(uint8_t*)0x7fff001fed7a = 0x13;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v2941;

    // 0x180539027: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x755b86e918c60aff;

    // 0x18053902e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3010;

    // 0x180539041: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x755b86e918c60b00;

    // 0x18053905a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t331;
    *(uint8_t*)0x7fff001fee16 = t332;
    *(uint8_t*)0x7fff001fee15 = t333;
    *(uint8_t*)0x7fff001fee14 = t334;
    *(uint8_t*)0x7fff001fee13 = t335;
    *(uint8_t*)0x7fff001fee12 = t336;
    *(uint8_t*)0x7fff001fee11 = t337;
    *(uint64_t*)0x7fff001fee10 = v3042;

    // 0x18053906d: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = 0x3;
    *(uint8_t*)0x7fff001fee2e = 0x68;
    *(uint8_t*)0x7fff001fee2d = 0x65;
    *(uint8_t*)0x7fff001fee2c = 0x1d;
    *(uint32_t*)0x7fff001fee2c = 0x368651d;

    // 0x18053907f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x1805390a0: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x15d1c7d51de591c2;

    // 0x1805390a7: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x1805390c1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t342;
    *(uint8_t*)0x7fff001fed82 = t343;
    *(uint8_t*)0x7fff001fed81 = t344;
    *(uint64_t*)0x7fff001fed80 = v3223;

    // 0x180539181: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v3248;

    // 0x1805391f5: cmp r14, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x180539200: and ecx, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x180539205: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t354;
    *(uint8_t*)0x7fff001fed96 = t355;
    *(uint8_t*)0x7fff001fed95 = t356;
    *(uint8_t*)0x7fff001fed94 = t357;
    *(uint8_t*)0x7fff001fed93 = t358;
    *(uint8_t*)0x7fff001fed92 = t359;
    *(uint8_t*)0x7fff001fed91 = t360;
    *(uint64_t*)0x7fff001fed90 = v3599;

    // 0x180539232: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v3642;

    // 0x1805392e9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x180539343: cmp r12, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x18053936e: movzx ecx, r10b
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x180539372: and r14d, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x180539375: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t372;
    *(uint8_t*)0x7fff001fedfe = t373;
    *(uint8_t*)0x7fff001fedfd = t374;
    *(uint8_t*)0x7fff001fedfc = t375;
    *(uint8_t*)0x7fff001fedfb = t376;
    *(uint8_t*)0x7fff001fedfa = t377;
    *(uint8_t*)0x7fff001fedf9 = t378;
    *(uint64_t*)0x7fff001fedf8 = v4024;

    // 0x180539383: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t379;
    *(uint8_t*)0x7fff001fed9e = t380;
    *(uint8_t*)0x7fff001fed9d = t381;
    *(uint8_t*)0x7fff001fed9c = t382;
    *(uint8_t*)0x7fff001fed9b = t383;
    *(uint8_t*)0x7fff001fed9a = t384;
    *(uint8_t*)0x7fff001fed99 = t385;
    *(uint64_t*)0x7fff001fed98 = v4053;

    // 0x1805393c6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4141;

    // 0x1805393d6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4165;

    // 0x1805394b8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4401;

    // 0x1805394d0: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4202;

    // 0x180539506: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc4fc5b5208b06a;

    // 0x180539566: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x91;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0x88;
    *(uint8_t*)0x7fff001fedab = 0x25;
    *(uint8_t*)0x7fff001fedaa = 0x70;
    *(uint8_t*)0x7fff001feda9 = 0xd5;
    *(uint64_t*)0x7fff001feda8 = v4628;

    // 0x180539589: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4521;

    // 0x180539594: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
    *(uint64_t*)0x7fff001fee20 = v4700;

    // 0x1805395db: and r8d, 0x39f0249
    *(bytes<0>*)<sym> = t393;

    // 0x1805395e2: cmp rsi, rdx
    *(bytes<0>*)<sym> = t394;

    // 0x1805395e5: adc eax, 0
    *(bytes<0>*)<sym> = t395;

    // 0x1805395eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1805395ee: sbb eax, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x1805395f1: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v4626;

    // 0x18053960b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v4845;

    // 0x180539621: add eax, 0x3cf8124
    *(bytes<0>*)<sym> = t405;

    // 0x180539636: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x180539652: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t406;
    *(uint8_t*)0x7fff001fedc6 = t407;
    *(uint8_t*)0x7fff001fedc5 = t408;
    *(uint8_t*)0x7fff001fedc4 = t409;
    *(uint8_t*)0x7fff001fedc3 = t410;
    *(uint8_t*)0x7fff001fedc2 = t411;
    *(uint8_t*)0x7fff001fedc1 = t412;
    *(uint64_t*)0x7fff001fedc0 = v4937;

    // 0x18053966d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v4986;

    // 0x180539674: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t420;
    *(uint8_t*)0x7fff001fedde = t421;
    *(uint8_t*)0x7fff001feddd = t422;
    *(uint8_t*)0x7fff001feddc = t423;
    *(uint8_t*)0x7fff001feddb = t424;
    *(uint8_t*)0x7fff001fedda = t425;
    *(uint8_t*)0x7fff001fedd9 = t426;
    *(uint64_t*)0x7fff001fedd8 = v5004;

    // 0x18053968a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v5044;

    // 0x180539693: mov eax, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x180539696: and eax, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x180539698: add eax, eax
    *(bytes<0>*)<sym> = t436;

    // 0x18053969a: lea r15d, [r12 + rcx]
    *(bytes<0>*)<sym> = t437;

    // 0x1805396a4: and r15d, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1805396a7: neg eax
    *(bytes<0>*)<sym> = t439;

    // 0x1805396a9: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t440;

    // 0x1805396ad: add edi, 0x18626a
    *(bytes<0>*)<sym> = t441;

    // 0x1805396b3: and edi, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x1805396c4: and r10d, 0x2fb314
    *(bytes<0>*)<sym> = t443;

    // 0x1805396ce: cmp r15d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x1805396d7: cmp edi, r15d
    *(bytes<0>*)<sym> = t445;

    // 0x1805396de: add eax, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x1805396e6: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t447;

    // 0x1805396f3: and edx, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x1805396f6: sub r15d, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x1805396f9: sub r15d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x1805396fc: and r9d, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x180539711: and r12d, 0xeee79
    *(bytes<0>*)<sym> = t452;

    // 0x18053971a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t453;

    // 0x180539722: and ecx, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x180539727: cmp edx, r13d
    *(bytes<0>*)<sym> = t455;

    // 0x18053972d: or eax, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x180539731: cmp r9d, edx
    *(bytes<0>*)<sym> = t457;

    // 0x180539766: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t458;
    *(uint8_t*)0x7fff001fee46 = t459;
    *(uint8_t*)0x7fff001fee45 = t460;
    *(uint8_t*)0x7fff001fee44 = t461;
    *(uint8_t*)0x7fff001fee43 = t462;
    *(uint8_t*)0x7fff001fee42 = t463;
    *(uint8_t*)0x7fff001fee41 = t464;
    *(uint64_t*)0x7fff001fee40 = v5349;

    // 0x18053976a: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t465;
    *(uint8_t*)0x7fff001fee7e = t466;
    *(uint8_t*)0x7fff001fee7d = t467;
    *(uint8_t*)0x7fff001fee7c = t468;
    *(uint8_t*)0x7fff001fee7b = t469;
    *(uint8_t*)0x7fff001fee7a = t470;
    *(uint8_t*)0x7fff001fee79 = t471;
    *(uint64_t*)0x7fff001fee78 = v4968;

    // 0x180539771: or r10d, esi
    *(bytes<0>*)<sym> = t472;

    // 0x180539774: neg r10d
    *(bytes<0>*)<sym> = t473;

    // 0x180539779: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t474;

    // 0x180539783: and edx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x180539785: or edx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x180539787: add edx, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x18053978a: add eax, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x18053978d: sub eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x18053979c: add eax, 0x7773c
    *(bytes<0>*)<sym> = t480;

    // 0x1805397c0: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t481;
    *(uint8_t*)0x7fff001feebe = t482;
    *(uint8_t*)0x7fff001feebd = t483;
    *(uint8_t*)0x7fff001feebc = t484;
    *(uint8_t*)0x7fff001feebb = t485;
    *(uint8_t*)0x7fff001feeba = t486;
    *(uint8_t*)0x7fff001feeb9 = t487;
    *(uint64_t*)0x7fff001feeb8 = v5518;

    // 0x1805397f2: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t488;
    *(uint8_t*)0x7fff001feec6 = t489;
    *(uint8_t*)0x7fff001feec5 = t490;
    *(uint8_t*)0x7fff001feec4 = t491;
    *(uint8_t*)0x7fff001feec3 = t492;
    *(uint8_t*)0x7fff001feec2 = t493;
    *(uint8_t*)0x7fff001feec1 = t494;
    *(uint64_t*)0x7fff001feec0 = v5603;

    // 0x180539837: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
    *(uint64_t*)0x7fff001fef60 = v5682;

    // 0x180539867: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5744;

    // 0x1805398ad: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v5809;

    // 0x18039f1e8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x18039f1ed;

    // 0x18039f1f5: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x18039f1fa;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v6064;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v6080;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v6038;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v6094;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t537;
    *(uint8_t*)0x7fff001fefd6 = t538;
    *(uint8_t*)0x7fff001fefd5 = t539;
    *(uint8_t*)0x7fff001fefd4 = t540;
    *(uint8_t*)0x7fff001fefd3 = t541;
    *(uint8_t*)0x7fff001fefd2 = t542;
    *(uint8_t*)0x7fff001fefd1 = t543;
    *(uint64_t*)0x7fff001fefd0 = v6072;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x2b29d35fe620522c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t544;
    *(uint8_t*)0x5768e6c9f62f8ceb = t544;

    // 0x2b29d35fe620522e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t545;
    *(uint8_t*)0x5768e6c9f62f8ceb = t545;

    // 0x2b29d35fe6205230: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t546;
    *(uint8_t*)0x5768e6c9f62f8ceb = t546;

    // 0x2b29d35fe6205232: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t547;
    *(uint8_t*)0x5768e6c9f62f8ceb = t547;

    // 0x2b29d35fe6205234: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t548;
    *(uint8_t*)0x5768e6c9f62f8ceb = t548;

    // 0x2b29d35fe6205236: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t549;
    *(uint8_t*)0x5768e6c9f62f8ceb = t549;

    // 0x2b29d35fe6205238: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t550;
    *(uint8_t*)0x5768e6c9f62f8ceb = t550;

    // 0x2b29d35fe620523a: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t551;
    *(uint8_t*)0x5768e6c9f62f8ceb = t551;

    // 0x2b29d35fe620523c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t552;
    *(uint8_t*)0x5768e6c9f62f8ceb = t552;

    // 0x2b29d35fe620523e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t553;
    *(uint8_t*)0x5768e6c9f62f8ceb = t553;

    // 0x2b29d35fe6205240: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t554;
    *(uint8_t*)0x5768e6c9f62f8ceb = t554;

    // 0x2b29d35fe6205242: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t555;
    *(uint8_t*)0x5768e6c9f62f8ceb = t555;

    // 0x2b29d35fe6205244: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t556;
    *(uint8_t*)0x5768e6c9f62f8ceb = t556;

    // 0x2b29d35fe6205246: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t557;
    *(uint8_t*)0x5768e6c9f62f8ceb = t557;

    // 0x2b29d35fe6205248: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t558;
    *(uint8_t*)0x5768e6c9f62f8ceb = t558;

    // 0x2b29d35fe620524a: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t559;
    *(uint8_t*)0x5768e6c9f62f8ceb = t559;

    // 0x2b29d35fe620524c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t560;
    *(uint8_t*)0x5768e6c9f62f8ceb = t560;

    // 0x2b29d35fe620524e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t561;
    *(uint8_t*)0x5768e6c9f62f8ceb = t561;

    // 0x2b29d35fe6205250: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t562;
    *(uint8_t*)0x5768e6c9f62f8ceb = t562;

    // 0x2b29d35fe6205252: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t563;
    *(uint8_t*)0x5768e6c9f62f8ceb = t563;

    // 0x2b29d35fe6205254: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t564;
    *(uint8_t*)0x5768e6c9f62f8ceb = t564;

    // 0x2b29d35fe6205256: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t565;
    *(uint8_t*)0x5768e6c9f62f8ceb = t565;

    // 0x2b29d35fe6205258: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t566;
    *(uint8_t*)0x5768e6c9f62f8ceb = t566;

    // 0x2b29d35fe620525a: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t567;
    *(uint8_t*)0x5768e6c9f62f8ceb = t567;

    // 0x2b29d35fe620525c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t568;
    *(uint8_t*)0x5768e6c9f62f8ceb = t568;

    // 0x2b29d35fe620525e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t569;
    *(uint8_t*)0x5768e6c9f62f8ceb = t569;

    // 0x2b29d35fe6205260: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t570;
    *(uint8_t*)0x5768e6c9f62f8ceb = t570;

    // 0x2b29d35fe6205262: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t571;
    *(uint8_t*)0x5768e6c9f62f8ceb = t571;

    // 0x2b29d35fe6205264: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t572;
    *(uint8_t*)0x5768e6c9f62f8ceb = t572;

    // 0x2b29d35fe6205266: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t573;
    *(uint8_t*)0x5768e6c9f62f8ceb = t573;

    // 0x2b29d35fe6205268: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t574;
    *(uint8_t*)0x5768e6c9f62f8ceb = t574;

    // 0x2b29d35fe620526a: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t575;
    *(uint8_t*)0x5768e6c9f62f8ceb = t575;

    // 0x2b29d35fe620526c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t576;
    *(uint8_t*)0x5768e6c9f62f8ceb = t576;

    // 0x2b29d35fe620526e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t577;
    *(uint8_t*)0x5768e6c9f62f8ceb = t577;

    // 0x2b29d35fe6205270: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t578;
    *(uint8_t*)0x5768e6c9f62f8ceb = t578;

    // 0x2b29d35fe6205272: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t579;
    *(uint8_t*)0x5768e6c9f62f8ceb = t579;

    // 0x2b29d35fe6205274: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t580;
    *(uint8_t*)0x5768e6c9f62f8ceb = t580;

    // 0x2b29d35fe6205276: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t581;
    *(uint8_t*)0x5768e6c9f62f8ceb = t581;

    // 0x2b29d35fe6205278: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t582;
    *(uint8_t*)0x5768e6c9f62f8ceb = t582;

    // 0x2b29d35fe620527a: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t583;
    *(uint8_t*)0x5768e6c9f62f8ceb = t583;

    // 0x2b29d35fe620527c: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t584;
    *(uint8_t*)0x5768e6c9f62f8ceb = t584;

    // 0x2b29d35fe620527e: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t585;
    *(uint8_t*)0x5768e6c9f62f8ceb = t585;

    // 0x2b29d35fe6205280: add byte ptr [rax], al
    *(uint8_t*)0x5768e6c9f62f8ceb = t586;
    *(uint8_t*)0x5768e6c9f62f8ceb = t586;
```
