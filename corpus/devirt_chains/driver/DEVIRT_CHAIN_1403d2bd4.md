# Devirtualized pseudocode — chain driver_1403d2bd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2bd4` |
| seed | `0xc210c95d2d86593b` |
| insns_emulated | `3557` |
| expected_insns | `949` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 894 |
| raw mem_writes | 6283 |
| stmts after lifting | 2169 |
| constant-only writes before fold | 966 |
| constant-only writes after fold  | 966 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 453 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13e6
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = zext<?>(v2820)
    t3 = zext<?>(v2823)
    t4 = zext<?>(v2831)
    t5 = (v2839 & 0xfffffffffff00000)
    t6 = (v2832 + (v2841 * 0x8))
    t7 = (v2850 & v2848)
    t8 = (v2848 + v2792)
    t9 = (v2859 & v2807)
   t10 = (v2792 >> 0x28)
   t11 = (v2881 >> 0x25)
   t12 = zext<?>(v2890)
   t13 = zext<?>(v2893)
   t14 = (v2901 >> 0x28)
   t15 = zext<?>(v2910)
   t16 = zext<?>(v2918)
   t17 = zext<?>(v2921)
   t18 = zext<?>(v2929)
   t19 = zext<?>(v2945)
   t20 = zext<?>(v2964)
   t21 = (v2965 << 0x28)
   t22 = (v2973 | v2867)
   t23 = concat(extract<63:8>(v2980), 0x1)
   t24 = (v3067 ^ v3065)
   t25 = (v3069 * v3065)
   t26 = (v3080 >> 0x3c)
   t27 = (v3089 >> 0x20)
   t28 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t29 = (v3098 ^ v3076)
   t30 = (v3105 * v3065)
   t31 = (v3118 ^ v3116)
   t32 = (v3120 * v3116)
   t33 = (v3131 >> 0x3c)
   t34 = (v3140 >> 0x20)
   t35 = (v3142 >> (zext<64>(extract<7:0>(v3133)) & 0x3f))
   t36 = (v3149 ^ v3127)
   t37 = (v3156 * v3116)
   t38 = (v3163 ^ v3112)
   t39 = (v3174 + v3167)
   t40 = (v3186 ^ v3184)
   t41 = (v3188 * v3184)
   t42 = (v3199 >> 0x3c)
   t43 = (v3208 >> 0x20)
   t44 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t45 = (v3217 ^ v3195)
   t46 = (v3224 * v3184)
   t47 = (v3231 ^ v3112)
   t48 = (v3244 ^ v3242)
   t49 = (v3257 * v3242)
   t50 = (v3268 >> 0x3c)
   t51 = (v3277 >> 0x20)
   t52 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t53 = (v3293 ^ v3235)
   t54 = (v3286 ^ v3264)
   t55 = (v3302 * v3242)
   t56 = (v3309 ^ v3112)
   t57 = (v3320 ^ v3313)
   t58 = (v3349 - v2987)
   t59 = (v3322 | v3295)
   t60 = concat(0x0, ((v3388 == 1) ? 0x1 : 0x0))
   t61 = (v2805 ^ v3392)
   t62 = (v3394 * v3392)
   t63 = (v3405 >> 0x3c)
   t64 = (v3414 >> 0x20)
   t65 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t66 = (v3423 ^ v3401)
   t67 = (v3430 * v3392)
   t68 = (v3437 ^ v3112)
   t69 = concat(0x0, ((v3456 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v3462)
   t71 = (v3463 * v3176)
   t72 = (v3628 + v3474)
   t73 = zext<?>(v3869)
   t74 = zext<?>(v3872)
   t75 = zext<?>(v3929)
   t76 = (v3942 >> 0x18)
   t77 = zext<?>(v3967)
   t78 = zext<?>(v3975)
   t79 = (v3983 >> 0x19)
   t80 = zext<?>(v4012)
   t81 = zext<?>(v4015)
   t82 = zext<?>(v4067)
   t83 = zext<?>(v4091)
   t84 = (v4083 << 0x19)
   t85 = (v3976 | v4099)
   t86 = (v3865 >> 0x31)
   t87 = (v4136 >> 0x32)
   t88 = concat(0x0, (((~(v4175) & ~(v4179)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4214)
   t90 = zext<?>(v4293)
   t91 = zext<?>(v4302)
   t92 = (v4319 & v4106)
   t93 = (v4311 << 0x32)
   t94 = (v4321 | v4328)
   t95 = (v4353 - v4335)
   t96 = (v4382 + v4361)
   t97 = (v4396 ^ v4392)
   t98 = (v4398 * v4392)
   t99 = (v4409 >> 0x3c)
  t100 = (v4418 >> 0x20)
  t101 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
  t102 = (v4436 ^ v4434)
  t103 = (v4440 * v4434)
  t104 = (v4451 >> 0x3c)
  t105 = (v4460 >> 0x20)
  t106 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t107 = (v4427 ^ v4405)
  t108 = (v4476 * v4392)
  t109 = (v4469 ^ v4447)
  t110 = (v4487 * v4434)
  t111 = (v4494 ^ v4483)
  t112 = (v4505 ^ v4498)
  t113 = (v4516 ^ v4514)
  t114 = (v4518 * v4514)
  t115 = (v4529 >> 0x3c)
  t116 = (v4538 >> 0x20)
  t117 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
  t118 = (v4547 ^ v4525)
  t119 = (v4554 * v4514)
  t120 = (v4561 ^ v4483)
  t121 = (v4572 ^ v4565)
  t122 = -(v4606)
  t123 = (v4627 - v4604)
  t124 = (v4629 + 0xb1b7)
  t125 = (v4574 | v4507)
  t126 = concat(0x0, ((v4667 == 1) ? 0x1 : 0x0))
  t127 = (v4821 ^ v4819)
  t128 = (v4823 * v4819)
  t129 = (v4834 >> 0x3c)
  t130 = (v4843 >> 0x20)
  t131 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
  t132 = concat(0x0, (((v4667 == 1) ? 0x1 : 0x0) & 0x1))
  t133 = (v4852 ^ v4830)
  t134 = (v4879 * v4819)
  t135 = (v4886 ^ v4483)
  t136 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v4912)
  t138 = zext<?>(v4915)
  t139 = (v4938 ^ v4936)
  t140 = (v4940 * v4936)
  t141 = (v4951 >> 0x3c)
  t142 = (v4960 >> 0x20)
  t143 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
  t144 = (v4969 ^ v4947)
  t145 = (v4976 * v4936)
  t146 = (v4983 ^ v4483)
  t147 = (v4987 - v4604)
  t148 = (v5004 - v4658)
  t149 = (v5014 + v5006)
  t150 = (v5016 * v4923)
  t151 = (v5030 ^ v5028)
  t152 = (v5032 * v5028)
  t153 = (v5043 >> 0x3c)
  t154 = (v5052 >> 0x20)
  t155 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
  t156 = (v5024 + v4658)
  t157 = (v5061 ^ v5039)
  t158 = (v5076 * v5028)
  t159 = (v5089 ^ v5087)
  t160 = (v5091 * v5087)
  t161 = (v5102 >> 0x3c)
  t162 = (v5111 >> 0x20)
  t163 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
  t164 = (v5120 ^ v5098)
  t165 = (v5127 * v5087)
  t166 = (v5134 ^ v5083)
  t167 = (v5145 ^ v5138)
  t168 = (v5156 ^ v5154)
  t169 = (v5158 * v5154)
  t170 = (v5169 >> 0x3c)
  t171 = (v5178 >> 0x20)
  t172 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
  t173 = (v5187 ^ v5165)
  t174 = (v5194 * v5154)
  t175 = (v5201 ^ v5083)
  t176 = (v5214 ^ v5212)
  t177 = (v5216 * v5212)
  t178 = (v5227 >> 0x3c)
  t179 = (v5236 >> 0x20)
  t180 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
  t181 = (v5252 ^ v5205)
  t182 = (v5254 | v5147)
  t183 = (v5245 ^ v5223)
  t184 = (v5268 * v5212)
  t185 = (v5275 ^ v5083)
  t186 = (v5286 ^ v5279)
  t187 = (v5321 - v5068)
  t188 = (v5331 + v5323)
  t189 = (v5288 | v5261)
  t190 = concat(0x0, ((v5370 == 1) ? 0x1 : 0x0))
  t191 = (v4712 ^ v5378)
  t192 = (v5380 * v5378)
  t193 = (v5391 >> 0x3c)
  t194 = (v5400 >> 0x20)
  t195 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t196 = (v5409 ^ v5387)
  t197 = (v5434 * v5378)
  t198 = (v5441 ^ v5083)
  t199 = (v5445 - v5002)
  t200 = (v5471 - v5068)
  t201 = (v5481 + v5489)
  t202 = (v5513 + v5505)
  t203 = (v5525 ^ v5523)
  t204 = (v5527 * v5523)
  t205 = (v5538 >> 0x3c)
  t206 = (v5547 >> 0x20)
  t207 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
  t208 = (v5556 ^ v5534)
  t209 = (v5572 ^ v5570)
  t210 = (v5574 * v5570)
  t211 = (v5585 >> 0x3c)
  t212 = (v5594 >> 0x20)
  t213 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
  t214 = (v5563 * v5523)
  t215 = (v5603 ^ v5581)
  t216 = (v5614 * v5570)
  t217 = (v5621 ^ v5610)
  t218 = (v5634 ^ v5632)
  t219 = (v5636 * v5632)
  t220 = (v5647 >> 0x3c)
  t221 = (v5656 >> 0x20)
  t222 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t223 = (v5672 ^ v5625)
  t224 = (v5665 ^ v5643)
  t225 = (v5681 * v5632)
  t226 = (v5688 ^ v5610)
  t227 = (v5699 ^ v5692)
  t228 = (v5701 | v5674)
  t229 = (v5717 ^ v5715)
  t230 = (v5719 * v5715)
  t231 = (v5730 >> 0x3c)
  t232 = (v5739 >> 0x20)
  t233 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
  t234 = (v5748 ^ v5726)
  t235 = (v5755 * v5715)
  t236 = (v5762 ^ v5610)
  t237 = (v5773 ^ v5766)
  t238 = (v5775 | v5708)
  t239 = concat(0x0, ((v5817 == 1) ? 0x1 : 0x0))
  t240 = (v4710 ^ v5832)
  t241 = (v5834 * v5832)
  t242 = (v5845 >> 0x3c)
  t243 = (v5854 >> 0x20)
  t244 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t245 = (v5863 ^ v5841)
  t246 = (v5870 * v5832)
  t247 = (v5877 ^ v5610)
  t248 = (v5881 - v5002)
  t249 = (v5907 - v5068)
  t250 = (v5941 + v5933)
  t251 = (v5068 + v3630)
  t252 = (v5998 + v4994)
  t253 = (v6014 * v6010)
  t254 = (v6020 + v6016)
  t255 = (v6032 | v6024)
  t256 = (v6079 * v6012)
  t257 = (v6090 * v6012)
  t258 = (v6012 * v6096)
  t259 = (v6098 + v6026)
  t260 = (v6086 - v6026)
  t261 = (v6008 * v6030)
  t262 = (v6135 * v6030)
  t263 = (v6030 * v6110)
  t264 = (v6026 + v6158)
  t265 = (v6016 - v6190)
  t266 = (v6110 - v6158)
  t267 = (v6092 - v6190)
  t268 = (v6158 + v6102)
  t269 = (v6355 + v6353)
  t270 = (v6357 + 0x77a57)
  t271 = concat(extract<63:8>(v6345), 0x18)
  t272 = concat(extract<63:8>(v6345), 0x19)
  t273 = concat(0xa0999458b0547d, ((v5370 == 0) ? 0x1 : 0x0))
  t274 = concat(0xa0999458b0547d, (((v5370 == 0) ? 0x1 : 0x0) | 0x1))
  t275 = (v6432 * v6434)
  t276 = (v6434 - v6440)
  t277 = concat(0xa0999458b0547d, ((((v5370 == 0) ? 0x1 : 0x0) | 0x1) & 0x19))
  t278 = zext<?>(v6465)
  t279 = (v6442 * v6466)
  t280 = (v6436 - v6440)
  t281 = (v6440 + v6468)
  t282 = (v6472 - v6468)
  t283 = (v6523 * v6519)
  t284 = (v6533 * v6034)
  t285 = (v6558 * v6521)
  t286 = (v6566 * v6560)
  t287 = (v6560 * v6572)
  t288 = (v6574 + v6525)
  t289 = (v6645 * v6564)
  t290 = (v6647 + v6568)
  t291 = (v6684 - v6545)
  t292 = (v6700 + v6692)
  t293 = zext<?>(v6719)
  t294 = zext<?>(v6722)
  t295 = (v6731 * v6723)
  t296 = (v6737 * v6739)
  t297 = (v6745 * v6466)
  t298 = (v6768 - v6770)
  t299 = (v6772 + v6780)
  t300 = (v6815 - v6796)
  t301 = (v6825 + v6817)
  t302 = (v6852 - v6796)
  t303 = (v6870 + v6862)
  t304 = (v6917 - v6143)
  t305 = (v6927 + v6919)
  t306 = (v7020 + v7012)
  t307 = (v7053 + v7045)
  t308 = (v6733 - v6717)
  t309 = (v7120 * v2792)
  t310 = (v7130 * v2805)
  t311 = (v7140 - v6753)
  t312 = (v7199 * v7201)
  t313 = (v7217 + v7203)
  t314 = -(v7274)
  t315 = (v7468 + v3630)
  t316 = (v7488 + v7486)
  t317 = (v7519 + v6143)
  t318 = (v7569 + v7567)
  t319 = (v7571 + v6365)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2792)
  t405 = extract<55:48>(v2792)
  t406 = extract<47:40>(v2792)
  t407 = extract<39:32>(v2792)
  t408 = extract<31:24>(v2792)
  t409 = extract<23:16>(v2792)
  t410 = extract<15:8>(v2792)
  t411 = extract<31:0>(v2805)
  t412 = (v2820 & 0xfffff)
  t413 = (v2823 << 0x3)
  t414 = extract<31:0>(v2883)
  t415 = (v2890 & 0x7)
  t416 = (extract<31:0>(v2903) & 0xfffff)
  t417 = extract<31:0>((v2894 + (v2911 * 0x8)))
  t418 = (extract<31:0>(v2883) & 0x800000)
  t419 = (v2921 | v2918)
  t420 = (v2852 - v2832)
  t421 = (v2929 + zext<?>(v2939))
  t422 = (v2867 - v2811)
  t423 = ((v2945 + extract<31:0>(v2874)) + zext<?>(v2958))
  t424 = extract<63:56>(v2980)
  t425 = extract<55:48>(v2980)
  t426 = extract<47:40>(v2980)
  t427 = extract<39:32>(v2980)
  t428 = extract<31:24>(v2980)
  t429 = extract<23:16>(v2980)
  t430 = extract<15:8>(v2980)
  t431 = extract<63:56>(v2805)
  t432 = extract<55:48>(v2805)
  t433 = extract<47:40>(v2805)
  t434 = extract<39:32>(v2805)
  t435 = extract<31:24>(v2805)
  t436 = extract<23:16>(v2805)
  t437 = extract<15:8>(v2805)
  t438 = extract<63:56>(v3361)
  t439 = extract<55:48>(v3361)
  t440 = extract<47:40>(v3361)
  t441 = extract<39:32>(v3361)
  t442 = extract<31:24>(v3361)
  t443 = extract<23:16>(v3361)
  t444 = extract<15:8>(v3361)
  t445 = (v3441 - v3448)
  t446 = (extract<31:0>(v3460) & extract<31:0>(v3390))
  t447 = extract<63:56>(v3470)
  t448 = extract<55:48>(v3470)
  t449 = extract<47:40>(v3470)
  t450 = extract<39:32>(v3470)
  t451 = extract<31:24>(v3470)
  t452 = extract<23:16>(v3470)
  t453 = extract<15:8>(v3470)
  t454 = extract<63:56>(v3630)
  t455 = extract<55:48>(v3630)
  t456 = extract<47:40>(v3630)
  t457 = extract<39:32>(v3630)
  t458 = extract<31:24>(v3630)
  t459 = extract<23:16>(v3630)
  t460 = extract<15:8>(v3630)
  t461 = extract<31:0>(v3865)
  t462 = (v3869 & 0x1ffffff)
  t463 = (v3929 & 0x1ffffff)
  t464 = extract<31:0>(v3985)
  t465 = (extract<31:0>(v3985) & 0x1ffffff)
  t466 = (v4012 & 0x1ffffff)
  t467 = (0x1ffffff & v4012)
  t468 = (v4015 - v4067)
  t469 = extract<31:0>(v4181)
  t470 = extract<31:0>(v4159)
  t471 = (v4293 + v4214)
  t472 = extract<63:56>(v4335)
  t473 = extract<55:48>(v4335)
  t474 = extract<47:40>(v4335)
  t475 = extract<39:32>(v4335)
  t476 = extract<31:24>(v4335)
  t477 = extract<23:16>(v4335)
  t478 = extract<15:8>(v4335)
  t479 = extract<63:56>(v4608)
  t480 = extract<55:48>(v4608)
  t481 = extract<47:40>(v4608)
  t482 = extract<39:32>(v4608)
  t483 = extract<31:24>(v4608)
  t484 = extract<23:16>(v4608)
  t485 = extract<15:8>(v4608)
  t486 = extract<63:56>(v4671)
  t487 = extract<55:48>(v4671)
  t488 = extract<47:40>(v4671)
  t489 = extract<39:32>(v4671)
  t490 = extract<31:24>(v4671)
  t491 = extract<23:16>(v4671)
  t492 = extract<15:8>(v4671)
  t493 = extract<63:56>(v4684)
  t494 = extract<55:48>(v4684)
  t495 = extract<47:40>(v4684)
  t496 = extract<39:32>(v4684)
  t497 = extract<31:24>(v4684)
  t498 = extract<23:16>(v4684)
  t499 = extract<15:8>(v4684)
  t500 = extract<63:56>(v4714)
  t501 = extract<55:48>(v4714)
  t502 = extract<47:40>(v4714)
  t503 = extract<39:32>(v4714)
  t504 = extract<31:24>(v4714)
  t505 = extract<23:16>(v4714)
  t506 = extract<15:8>(v4714)
  t507 = extract<63:56>(v4727)
  t508 = extract<55:48>(v4727)
  t509 = extract<47:40>(v4727)
  t510 = extract<39:32>(v4727)
  t511 = extract<31:24>(v4727)
  t512 = extract<23:16>(v4727)
  t513 = extract<15:8>(v4727)
  t514 = extract<63:56>(v4740)
  t515 = extract<55:48>(v4740)
  t516 = extract<47:40>(v4740)
  t517 = extract<39:32>(v4740)
  t518 = extract<31:24>(v4740)
  t519 = extract<23:16>(v4740)
  t520 = extract<15:8>(v4740)
  t521 = extract<63:56>(v4753)
  t522 = extract<55:48>(v4753)
  t523 = extract<47:40>(v4753)
  t524 = extract<39:32>(v4753)
  t525 = extract<31:24>(v4753)
  t526 = extract<23:16>(v4753)
  t527 = extract<15:8>(v4753)
  t528 = extract<63:56>(v4585)
  t529 = extract<55:48>(v4585)
  t530 = extract<47:40>(v4585)
  t531 = extract<39:32>(v4585)
  t532 = extract<31:24>(v4585)
  t533 = extract<23:16>(v4585)
  t534 = extract<15:8>(v4585)
  t535 = (v4890 - v4897)
  t536 = (((v4667 == 1) ? 0x1 : 0x0) & 0x1)
  t537 = zext<?>(v4911)
  t538 = (extract<31:0>(v4909) & v4912)
  t539 = extract<63:56>(v4916)
  t540 = extract<55:48>(v4916)
  t541 = extract<47:40>(v4916)
  t542 = extract<39:32>(v4916)
  t543 = extract<31:24>(v4915)
  t544 = extract<23:16>(v4915)
  t545 = extract<15:8>(v4915)
  t546 = ((v5370 == 0) ? 0x1 : 0x0)
  t547 = extract<63:56>(v5452)
  t548 = extract<55:48>(v5452)
  t549 = extract<47:40>(v5452)
  t550 = extract<39:32>(v5452)
  t551 = extract<31:24>(v5452)
  t552 = extract<23:16>(v5452)
  t553 = extract<15:8>(v5452)
  t554 = extract<63:56>(v5888)
  t555 = extract<55:48>(v5888)
  t556 = extract<47:40>(v5888)
  t557 = extract<39:32>(v5888)
  t558 = extract<31:24>(v5888)
  t559 = extract<23:16>(v5888)
  t560 = extract<15:8>(v5888)
  t561 = extract<63:56>(v5979)
  t562 = extract<55:48>(v5979)
  t563 = extract<47:40>(v5979)
  t564 = extract<39:32>(v5979)
  t565 = extract<31:24>(v5979)
  t566 = extract<23:16>(v5979)
  t567 = extract<15:8>(v5979)
  t568 = extract<63:56>(v6118)
  t569 = extract<55:48>(v6118)
  t570 = extract<47:40>(v6118)
  t571 = extract<39:32>(v6118)
  t572 = extract<31:24>(v6118)
  t573 = extract<23:16>(v6118)
  t574 = extract<15:8>(v6118)
  t575 = extract<63:56>(v6143)
  t576 = extract<55:48>(v6143)
  t577 = extract<47:40>(v6143)
  t578 = extract<39:32>(v6143)
  t579 = extract<31:24>(v6143)
  t580 = extract<23:16>(v6143)
  t581 = extract<15:8>(v6143)
  t582 = extract<63:56>(v6365)
  t583 = extract<55:48>(v6365)
  t584 = extract<47:40>(v6365)
  t585 = extract<39:32>(v6365)
  t586 = extract<31:24>(v6365)
  t587 = extract<23:16>(v6365)
  t588 = extract<15:8>(v6365)
  t589 = extract<63:56>(v6345)
  t590 = extract<55:48>(v6345)
  t591 = extract<47:40>(v6345)
  t592 = extract<39:32>(v6345)
  t593 = extract<31:24>(v6345)
  t594 = extract<23:16>(v6345)
  t595 = extract<15:8>(v6345)
  t596 = ((((v5370 == 0) ? 0x1 : 0x0) | 0x1) & 0x19)
  t597 = zext<?>(v6464)
  t598 = extract<63:56>(v6500)
  t599 = extract<55:48>(v6500)
  t600 = extract<47:40>(v6500)
  t601 = extract<39:32>(v6500)
  t602 = extract<31:24>(v6500)
  t603 = extract<23:16>(v6500)
  t604 = extract<15:8>(v6500)
  t605 = extract<63:56>(v6541)
  t606 = extract<55:48>(v6541)
  t607 = extract<47:40>(v6541)
  t608 = extract<39:32>(v6541)
  t609 = extract<31:24>(v6541)
  t610 = extract<23:16>(v6541)
  t611 = extract<15:8>(v6541)
  t612 = extract<31:0>((v6710 + v6717))
  t613 = (v6719 + 0x56d813e2)
  t614 = extract<63:56>(v6753)
  t615 = extract<55:48>(v6753)
  t616 = extract<47:40>(v6753)
  t617 = extract<39:32>(v6753)
  t618 = extract<31:24>(v6753)
  t619 = extract<23:16>(v6753)
  t620 = extract<15:8>(v6753)
  t621 = extract<63:56>(v6796)
  t622 = extract<55:48>(v6796)
  t623 = extract<47:40>(v6796)
  t624 = extract<39:32>(v6796)
  t625 = extract<31:24>(v6796)
  t626 = extract<23:16>(v6796)
  t627 = extract<15:8>(v6796)
  t628 = extract<63:56>(v6872)
  t629 = extract<55:48>(v6872)
  t630 = extract<47:40>(v6872)
  t631 = extract<39:32>(v6872)
  t632 = extract<31:24>(v6872)
  t633 = extract<23:16>(v6872)
  t634 = extract<15:8>(v6872)
  t635 = extract<63:56>(v7253)
  t636 = extract<55:48>(v7253)
  t637 = extract<47:40>(v7253)
  t638 = extract<39:32>(v7253)
  t639 = extract<31:24>(v7253)
  t640 = extract<23:16>(v7253)
  t641 = extract<15:8>(v7253)
  t642 = extract<63:56>(v7304)
  t643 = extract<55:48>(v7304)
  t644 = extract<47:40>(v7304)
  t645 = extract<39:32>(v7304)
  t646 = extract<31:24>(v7304)
  t647 = extract<23:16>(v7304)
  t648 = extract<15:8>(v7304)
  t649 = extract<63:56>(v7345)
  t650 = extract<55:48>(v7345)
  t651 = extract<47:40>(v7345)
  t652 = extract<39:32>(v7345)
  t653 = extract<31:24>(v7345)
  t654 = extract<23:16>(v7345)
  t655 = extract<15:8>(v7345)
  t656 = extract<63:56>(v7380)
  t657 = extract<55:48>(v7380)
  t658 = extract<47:40>(v7380)
  t659 = extract<39:32>(v7380)
  t660 = extract<31:24>(v7380)
  t661 = extract<23:16>(v7380)
  t662 = extract<15:8>(v7380)
  t663 = extract<63:56>(v7399)
  t664 = extract<55:48>(v7399)
  t665 = extract<47:40>(v7399)
  t666 = extract<39:32>(v7399)
  t667 = extract<31:24>(v7399)
  t668 = extract<23:16>(v7399)
  t669 = extract<15:8>(v7399)
  t670 = extract<63:56>(v7418)
  t671 = extract<55:48>(v7418)
  t672 = extract<47:40>(v7418)
  t673 = extract<39:32>(v7418)
  t674 = extract<31:24>(v7418)
  t675 = extract<23:16>(v7418)
  t676 = extract<15:8>(v7418)
  t677 = extract<63:56>(v7449)
  t678 = extract<55:48>(v7449)
  t679 = extract<47:40>(v7449)
  t680 = extract<39:32>(v7449)
  t681 = extract<31:24>(v7449)
  t682 = extract<23:16>(v7449)
  t683 = extract<15:8>(v7449)
  t684 = extract<63:56>(v7498)
  t685 = extract<55:48>(v7498)
  t686 = extract<47:40>(v7498)
  t687 = extract<39:32>(v7498)
  t688 = extract<31:24>(v7498)
  t689 = extract<23:16>(v7498)
  t690 = extract<15:8>(v7498)
  t691 = extract<7:0>(v7647)
  t692 = (0x2 * extract<7:0>(v7647))
  t693 = (0x3 * extract<7:0>(v7647))
  t694 = (0x4 * extract<7:0>(v7647))
  t695 = (0x5 * extract<7:0>(v7647))
  t696 = (0x6 * extract<7:0>(v7647))
  t697 = (0x7 * extract<7:0>(v7647))
  t698 = (0x8 * extract<7:0>(v7647))
  t699 = (0x9 * extract<7:0>(v7647))
  t700 = (0xa * extract<7:0>(v7647))
  t701 = (0xb * extract<7:0>(v7647))
  t702 = (0xc * extract<7:0>(v7647))
  t703 = (0xd * extract<7:0>(v7647))
  t704 = (0xe * extract<7:0>(v7647))
  t705 = (0xf * extract<7:0>(v7647))
  t706 = (0x10 * extract<7:0>(v7647))
  t707 = (0x11 * extract<7:0>(v7647))
  t708 = (0x12 * extract<7:0>(v7647))
  t709 = (0x13 * extract<7:0>(v7647))
  t710 = (0x14 * extract<7:0>(v7647))
  t711 = (0x15 * extract<7:0>(v7647))
  t712 = (0x16 * extract<7:0>(v7647))
  t713 = (0x17 * extract<7:0>(v7647))
  t714 = (0x18 * extract<7:0>(v7647))
  t715 = (0x19 * extract<7:0>(v7647))
  t716 = (0x1a * extract<7:0>(v7647))
  t717 = (0x1b * extract<7:0>(v7647))
  t718 = (0x1c * extract<7:0>(v7647))
  t719 = (0x1d * extract<7:0>(v7647))
  t720 = (0x1e * extract<7:0>(v7647))
  t721 = (0x1f * extract<7:0>(v7647))
  t722 = (0x20 * extract<7:0>(v7647))
  t723 = (0x21 * extract<7:0>(v7647))
  t724 = (0x22 * extract<7:0>(v7647))
  t725 = (0x23 * extract<7:0>(v7647))
  t726 = (0x24 * extract<7:0>(v7647))
  t727 = (0x25 * extract<7:0>(v7647))
  t728 = (0x26 * extract<7:0>(v7647))
  t729 = (0x27 * extract<7:0>(v7647))
  t730 = (0x28 * extract<7:0>(v7647))
  t731 = (0x29 * extract<7:0>(v7647))
  t732 = (0x2a * extract<7:0>(v7647))
  t733 = (0x2b * extract<7:0>(v7647))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f0006c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14173f075: mov rbp, rsp
    rbp = v2770;

    // 0x14173f07f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14173f08e: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14173f0a0: mov rax, r8
    rax = v2792;

    // 0x14173f0a3: and rax, r9
    rax = t1;

    // 0x14173f0ab: mov edx, r11d
    rdx = t2;

    // 0x14173f0ae: and edx, esi
    rdx = t3;

    // 0x14173f0b0: shl edx, 3
    rdx = t4;

    // 0x14173f0b3: mov rcx, r11
    rcx = v2805;

    // 0x14173f0b6: and rcx, 0xfffffffffff00000
    rcx = t5;

    // 0x14173f0bd: lea rcx, [rdx + rcx*8]
    rcx = t6;

    // 0x14173f0cb: and rdi, rcx
    rdi = t7;

    // 0x14173f0ce: add rcx, r8
    rcx = t8;

    // 0x14173f0d1: and rcx, r9
    rcx = t9;

    // 0x14173f0d4: shr r8, 0x28
    r8 = t10;

    // 0x14173f0d8: mov rbx, r11
    rbx = v2805;

    // 0x14173f0db: shr rbx, 0x25
    rbx = t11;

    // 0x14173f0df: mov r9d, ebx
    r9 = t12;

    // 0x14173f0e2: and r9d, 7
    r9 = t13;

    // 0x14173f0e6: mov r10, r11
    r10 = v2805;

    // 0x14173f0e9: shr r10, 0x28
    r10 = t14;

    // 0x14173f0ed: and r10d, esi
    r10 = t15;

    // 0x14173f0f0: lea esi, [r9 + r10*8]
    rsi = t16;

    // 0x14173f0f4: and ebx, 0x800000
    rbx = t17;

    // 0x14173f0fa: or ebx, esi
    rbx = t18;

    // 0x14173f0ff: adc ebx, 0
    rbx = t19;

    // 0x14173f102: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14173f10d: adc ebx, r8d
    rbx = t20;

    // 0x14173f110: shl rbx, 0x28
    rbx = t21;

    // 0x14173f114: or rbx, rcx
    rbx = t22;

    // 0x14173f117: mov r13, rbx
    r13 = v2980;

    // 0x14173f155: setb bl
    rbx = t23;

    // 0x14173f165: mov rsi, r11
    rsi = v2805;

    // 0x14173f168: xor rsi, rdx
    rsi = t24;

    // 0x14173f16b: imul rsi, rdx
    rsi = t25;

    // 0x14173f16f: mov rcx, rsi
    rcx = v3076;

    // 0x14173f172: shr rcx, 0x3c
    rcx = t26;

    // 0x14173f176: mov rax, rsi
    rax = v3076;

    // 0x14173f179: shr rax, 0x20
    rax = t27;

    // 0x14173f17d: shr rax, cl
    rax = t28;

    // 0x14173f180: xor rax, rsi
    rax = t29;

    // 0x14173f183: imul rax, rdx
    rax = t30;

    // 0x14173f191: mov rsi, r11
    rsi = v2805;

    // 0x14173f194: xor rsi, rdx
    rsi = t31;

    // 0x14173f197: imul rsi, rdx
    rsi = t32;

    // 0x14173f19b: mov rcx, rsi
    rcx = v3127;

    // 0x14173f19e: shr rcx, 0x3c
    rcx = t33;

    // 0x14173f1a2: mov rdi, rsi
    rdi = v3127;

    // 0x14173f1a5: shr rdi, 0x20
    rdi = t34;

    // 0x14173f1a9: shr rdi, cl
    rdi = t35;

    // 0x14173f1ac: xor rdi, rsi
    rdi = t36;

    // 0x14173f1af: imul rdi, rdx
    rdi = t37;

    // 0x14173f1b3: xor rdi, rax
    rdi = t38;

    // 0x14173f1c0: add rsi, rdi
    rsi = t39;

    // 0x14173f1cd: mov r8, r11
    r8 = v2805;

    // 0x14173f1d0: xor r8, rdi
    r8 = t40;

    // 0x14173f1d3: imul r8, rdi
    r8 = t41;

    // 0x14173f1d7: mov rcx, r8
    rcx = v3195;

    // 0x14173f1da: shr rcx, 0x3c
    rcx = t42;

    // 0x14173f1de: mov rdx, r8
    rdx = v3195;

    // 0x14173f1e1: shr rdx, 0x20
    rdx = t43;

    // 0x14173f1e5: shr rdx, cl
    rdx = t44;

    // 0x14173f1e8: xor rdx, r8
    rdx = t45;

    // 0x14173f1eb: imul rdx, rdi
    rdx = t46;

    // 0x14173f1ef: xor rdx, rax
    rdx = t47;

    // 0x14173f1fc: mov r8, r11
    r8 = v2805;

    // 0x14173f206: xor r8, rdi
    r8 = t48;

    // 0x14173f209: imul r8, rdi
    r8 = t49;

    // 0x14173f20d: mov rcx, r8
    rcx = v3264;

    // 0x14173f210: shr rcx, 0x3c
    rcx = t50;

    // 0x14173f214: mov r9, r8
    r9 = v3264;

    // 0x14173f217: shr r9, 0x20
    r9 = t51;

    // 0x14173f21b: shr r9, cl
    r9 = t52;

    // 0x14173f228: xor rcx, rdx
    rcx = t53;

    // 0x14173f22b: xor r9, r8
    r9 = t54;

    // 0x14173f22e: imul r9, rdi
    r9 = t55;

    // 0x14173f232: xor r9, rax
    r9 = t56;

    // 0x14173f23f: xor r8, r9
    r8 = t57;

    // 0x14173f242: or bl, r14b
    rbx = t23;

    // 0x14173f250: mov rdi, rdx
    rdi = v3347;

    // 0x14173f253: sub rdi, r13
    rdi = t58;

    // 0x14173f25a: imul rdi, r10
    rdi = v3351;

    // 0x14173f264: or r8, rcx
    r8 = t59;

    // 0x14173f267: sete dil
    rdi = t60;

    // 0x14173f275: xor r11, r8
    r11 = t61;

    // 0x14173f278: imul r11, r8
    r11 = t62;

    // 0x14173f27c: mov rcx, r11
    rcx = v3401;

    // 0x14173f27f: shr rcx, 0x3c
    rcx = t63;

    // 0x14173f283: mov rbx, r11
    rbx = v3401;

    // 0x14173f286: shr rbx, 0x20
    rbx = t64;

    // 0x14173f28a: shr rbx, cl
    rbx = t65;

    // 0x14173f28d: xor rbx, r11
    rbx = t66;

    // 0x14173f290: imul rbx, r8
    rbx = t67;

    // 0x14173f294: xor rbx, rax
    rbx = t68;

    // 0x14173f2a9: sete al
    rax = t69;

    // 0x14173f2ac: and eax, edi
    rax = t70;

    // 0x14173f2ae: imul rax, rsi
    rax = t71;

    // 0x14173f2b2: mov r9, rax
    r9 = v3470;

    // 0x14173f2c6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14173f2ce: mov rax, rdx
    rax = v3347;

    // 0x14173f2d4: mov rcx, rax
    rcx = v3500;

    // 0x14173f2e7: imul rsi, r10
    rsi = v3520;

    // 0x14173f319: imul rcx, r10
    rcx = v3589;

    // 0x14173f327: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14173f32b: add rax, r9
    rax = t72;

    // 0x14173f347: mov rsi, rcx
    rsi = v3666;

    // 0x14173f34e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14173f38a: imul rcx, rsi
    rcx = v3721;

    // 0x14173f3a3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14173f3ab: mov rsi, rax
    rsi = v3772;

    // 0x14173f3ae: mov r8, rax
    r8 = v3772;

    // 0x14173f3c6: mov rax, rsi
    rax = v3789;

    // 0x14173f3cc: mov r10, rax
    r10 = v3800;

    // 0x14173f3cf: add r13, rcx
    r13 = v3746;

    // 0x14173f3da: add rsi, rdx
    rsi = v3801;

    // 0x14173f3f3: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14173f401: mov r14d, edi
    r14 = t73;

    // 0x14173f404: and r14d, r11d
    r14 = t74;

    // 0x14173f421: add rax, r10
    rax = v3805;

    // 0x14173f42d: lea r8d, [rax + rdi]
    r8 = t75;

    // 0x14173f431: mov ebx, r8d
    rbx = t75;

    // 0x14173f434: sub r8d, esi
    r8 = t75;

    // 0x14173f437: mov rsi, rdi
    rsi = v3865;

    // 0x14173f43a: shr rsi, 0x18
    rsi = t76;

    // 0x14173f43e: mov r10, rax
    r10 = v3896;

    // 0x14173f448: and ebx, r11d
    rbx = t77;

    // 0x14173f44b: and r8d, r11d
    r8 = t78;

    // 0x14173f44e: mov rsi, rdi
    rsi = v3865;

    // 0x14173f451: shr rsi, 0x19
    rsi = t79;

    // 0x14173f45c: mov r12, rax
    r12 = v3896;

    // 0x14173f463: lea r9d, [r12 + rsi]
    r9 = t80;

    // 0x14173f467: and esi, r11d
    rsi = t81;

    // 0x14173f47e: add r9d, r15d
    r9 = t80;

    // 0x14173f481: mov ebx, r9d
    rbx = t80;

    // 0x14173f484: and ebx, r11d
    rbx = t82;

    // 0x14173f487: sub r9d, r10d
    r9 = t80;

    // 0x14173f48a: sub r9d, r14d
    r9 = t80;

    // 0x14173f48d: and r11d, r9d
    r11 = t83;

    // 0x14173f490: shl r9, 0x19
    r9 = t84;

    // 0x14173f494: or r8, r9
    r8 = t85;

    // 0x14173f497: mov r9, rax
    r9 = v3896;

    // 0x14173f4a4: mov r9, rdi
    r9 = v3865;

    // 0x14173f4a7: shr rdi, 0x31
    rdi = t86;

    // 0x14173f4b1: shr r9, 0x32
    r9 = t87;

    // 0x14173f4b9: seta cl
    rcx = t88;

    // 0x14173f4ce: or eax, ecx
    rax = t89;

    // 0x14173f4f2: add edx, r9d
    rdx = t90;

    // 0x14173f4f5: add edx, eax
    rdx = t91;

    // 0x14173f4f7: sub edx, esi
    rdx = t91;

    // 0x14173f503: and rcx, r8
    rcx = t92;

    // 0x14173f506: shl rdx, 0x32
    rdx = t93;

    // 0x14173f50a: or rcx, rdx
    rcx = t94;

    // 0x14173f517: mov r14, qword ptr [rbp - 0x10]
    r14 = v2954;

    // 0x14173f525: sub rax, rcx
    rax = t95;

    // 0x14173f528: mov rbx, rcx
    rbx = v4335;

    // 0x14173f53c: add rsi, rax
    rsi = t96;

    // 0x14173f549: mov r10, qword ptr [rbp - 0x98]
    r10 = v2805;

    // 0x14173f550: mov rdi, r10
    rdi = v4394;

    // 0x14173f553: xor rdi, rdx
    rdi = t97;

    // 0x14173f556: imul rdi, rdx
    rdi = t98;

    // 0x14173f55a: mov rcx, rdi
    rcx = v4405;

    // 0x14173f55d: shr rcx, 0x3c
    rcx = t99;

    // 0x14173f561: mov rax, rdi
    rax = v4405;

    // 0x14173f564: shr rax, 0x20
    rax = t100;

    // 0x14173f568: shr rax, cl
    rax = t101;

    // 0x14173f575: mov r9, r10
    r9 = v4394;

    // 0x14173f578: mov r11, r10
    r11 = v4394;

    // 0x14173f57b: xor r9, r8
    r9 = t102;

    // 0x14173f57e: imul r9, r8
    r9 = t103;

    // 0x14173f582: mov rcx, r9
    rcx = v4447;

    // 0x14173f585: shr rcx, 0x3c
    rcx = t104;

    // 0x14173f589: mov r10, r9
    r10 = v4447;

    // 0x14173f58c: shr r10, 0x20
    r10 = t105;

    // 0x14173f590: shr r10, cl
    r10 = t106;

    // 0x14173f593: xor rax, rdi
    rax = t107;

    // 0x14173f596: imul rax, rdx
    rax = t108;

    // 0x14173f59a: xor r10, r9
    r10 = t109;

    // 0x14173f59d: imul r10, r8
    r10 = t110;

    // 0x14173f5a1: xor r10, rax
    r10 = t111;

    // 0x14173f5ae: xor rdx, r10
    rdx = t112;

    // 0x14173f5bb: mov r8, r11
    r8 = v4438;

    // 0x14173f5be: xor r8, rdi
    r8 = t113;

    // 0x14173f5c1: imul r8, rdi
    r8 = t114;

    // 0x14173f5c5: mov rcx, r8
    rcx = v4525;

    // 0x14173f5c8: shr rcx, 0x3c
    rcx = t115;

    // 0x14173f5cc: mov r9, r8
    r9 = v4525;

    // 0x14173f5cf: shr r9, 0x20
    r9 = t116;

    // 0x14173f5d3: shr r9, cl
    r9 = t117;

    // 0x14173f5d6: xor r9, r8
    r9 = t118;

    // 0x14173f5d9: imul r9, rdi
    r9 = t119;

    // 0x14173f5dd: xor r9, rax
    r9 = t120;

    // 0x14173f5ea: xor rcx, r9
    rcx = t121;

    // 0x14173f5f2: add rsi, rbx
    rsi = v4369;

    // 0x14173f5f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v3666;

    // 0x14173f5ff: mov r14, qword ptr [rbp - 0x70]
    r14 = v3470;

    // 0x14173f603: mov rdi, r14
    rdi = v4604;

    // 0x14173f606: neg rdi
    rdi = t122;

    // 0x14173f617: sub r15, r14
    r15 = t123;

    // 0x14173f61a: add r15, 0xb1b7
    r15 = t124;

    // 0x14173f628: imul r15, rdi
    r15 = v4637;

    // 0x14173f62c: or rcx, rdx
    rcx = t125;

    // 0x14173f62f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x14173f636: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x14173f63e: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x14173f654: mov r12, qword ptr [rcx + 0x50]
    r12 = v2054;

    // 0x14173f658: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14173f65f: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x14173f66d: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x14173f67b: mov rdi, qword ptr [rcx + 0x120]
    rdi = v2057;

    // 0x14173f689: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x14173f694: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2980;

    // 0x14173f698: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3361;

    // 0x14173f6b1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3551;

    // 0x14173f6ca: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3609;

    // 0x14173f6d6: sete bl
    rbx = t126;

    // 0x14173f6e3: mov r8, r11
    r8 = v4438;

    // 0x14173f6e6: xor r8, rdi
    r8 = t127;

    // 0x14173f6e9: imul r8, rdi
    r8 = t128;

    // 0x14173f6ed: mov rcx, r8
    rcx = v4830;

    // 0x14173f6f0: shr rcx, 0x3c
    rcx = t129;

    // 0x14173f6f4: mov r9, r8
    r9 = v4830;

    // 0x14173f6f7: shr r9, 0x20
    r9 = t130;

    // 0x14173f6fb: shr r9, cl
    r9 = t131;

    // 0x14173f6fe: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3834;

    // 0x14173f707: and bl, r10b
    rbx = t132;

    // 0x14173f70a: xor r9, r8
    r9 = t133;

    // 0x14173f70d: imul r9, rdi
    r9 = t134;

    // 0x14173f711: xor r9, rax
    r9 = t135;

    // 0x14173f726: sete sil
    rsi = t136;

    // 0x14173f72a: movzx ecx, bl
    rcx = t137;

    // 0x14173f72d: and esi, ecx
    rsi = t138;

    // 0x14173f72f: mov r8, rsi
    r8 = v4916;

    // 0x14173f740: mov rdi, r11
    rdi = v4438;

    // 0x14173f743: xor rdi, rsi
    rdi = t139;

    // 0x14173f746: imul rdi, rsi
    rdi = t140;

    // 0x14173f74a: mov rcx, rdi
    rcx = v4947;

    // 0x14173f74d: shr rcx, 0x3c
    rcx = t141;

    // 0x14173f751: mov r13, rdi
    r13 = v4947;

    // 0x14173f754: shr r13, 0x20
    r13 = t142;

    // 0x14173f758: shr r13, cl
    r13 = t143;

    // 0x14173f75b: xor r13, rdi
    r13 = t144;

    // 0x14173f75e: imul r13, rsi
    r13 = t145;

    // 0x14173f762: xor r13, rax
    r13 = t146;

    // 0x14173f765: sub r13, r14
    r13 = t147;

    // 0x14173f768: mov r10, r14
    r10 = v4604;

    // 0x14173f76b: mov rax, r13
    rax = v4994;

    // 0x14173f76e: sub rax, r15
    rax = t148;

    // 0x14173f77b: add rbx, rax
    rbx = t149;

    // 0x14173f77e: imul rbx, r8
    rbx = t150;

    // 0x14173f78c: mov rdi, rdx
    rdi = v4712;

    // 0x14173f78f: xor rdi, rsi
    rdi = t151;

    // 0x14173f792: imul rdi, rsi
    rdi = t152;

    // 0x14173f796: mov rcx, rdi
    rcx = v5039;

    // 0x14173f799: shr rcx, 0x3c
    rcx = t153;

    // 0x14173f79d: mov rax, rdi
    rax = v5039;

    // 0x14173f7a0: shr rax, 0x20
    rax = t154;

    // 0x14173f7a4: shr rax, cl
    rax = t155;

    // 0x14173f7a7: add rbx, r15
    rbx = t156;

    // 0x14173f7aa: xor rax, rdi
    rax = t157;

    // 0x14173f7ad: imul rax, rsi
    rax = t158;

    // 0x14173f7bb: mov rdi, rdx
    rdi = v4712;

    // 0x14173f7be: xor rdi, rsi
    rdi = t159;

    // 0x14173f7c1: imul rdi, rsi
    rdi = t160;

    // 0x14173f7c5: mov rcx, rdi
    rcx = v5098;

    // 0x14173f7c8: shr rcx, 0x3c
    rcx = t161;

    // 0x14173f7cc: mov r8, rdi
    r8 = v5098;

    // 0x14173f7cf: shr r8, 0x20
    r8 = t162;

    // 0x14173f7d3: shr r8, cl
    r8 = t163;

    // 0x14173f7d6: xor r8, rdi
    r8 = t164;

    // 0x14173f7d9: imul r8, rsi
    r8 = t165;

    // 0x14173f7dd: xor r8, rax
    r8 = t166;

    // 0x14173f7ea: xor rsi, r8
    rsi = t167;

    // 0x14173f7f7: mov r9, rdx
    r9 = v4712;

    // 0x14173f7fa: xor r9, r8
    r9 = t168;

    // 0x14173f7fd: imul r9, r8
    r9 = t169;

    // 0x14173f801: mov rcx, r9
    rcx = v5165;

    // 0x14173f804: shr rcx, 0x3c
    rcx = t170;

    // 0x14173f808: mov rdi, r9
    rdi = v5165;

    // 0x14173f80b: shr rdi, 0x20
    rdi = t171;

    // 0x14173f80f: shr rdi, cl
    rdi = t172;

    // 0x14173f812: xor rdi, r9
    rdi = t173;

    // 0x14173f815: imul rdi, r8
    rdi = t174;

    // 0x14173f819: xor rdi, rax
    rdi = t175;

    // 0x14173f826: mov r9, rdx
    r9 = v4712;

    // 0x14173f829: xor r9, r8
    r9 = t176;

    // 0x14173f82c: imul r9, r8
    r9 = t177;

    // 0x14173f830: mov rcx, r9
    rcx = v5223;

    // 0x14173f833: shr rcx, 0x3c
    rcx = t178;

    // 0x14173f837: mov r11, r9
    r11 = v5223;

    // 0x14173f83a: shr r11, 0x20
    r11 = t179;

    // 0x14173f83e: shr r11, cl
    r11 = t180;

    // 0x14173f84b: xor rcx, rdi
    rcx = t181;

    // 0x14173f84e: or rcx, rsi
    rcx = t182;

    // 0x14173f851: xor r11, r9
    r11 = t183;

    // 0x14173f854: imul r11, r8
    r11 = t184;

    // 0x14173f858: xor r11, rax
    r11 = t185;

    // 0x14173f865: xor rdi, r11
    rdi = t186;

    // 0x14173f868: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2954;

    // 0x14173f877: mov r9, qword ptr [rbp - 0x18]
    r9 = v3036;

    // 0x14173f881: mov r11, qword ptr [rbp - 0x68]
    r11 = v4608;

    // 0x14173f885: sub r11, rbx
    r11 = t187;

    // 0x14173f892: add rsi, r11
    rsi = t188;

    // 0x14173f8a4: or rdi, rcx
    rdi = t189;

    // 0x14173f8a7: sete r8b
    r8 = t190;

    // 0x14173f8b9: xor rdx, rdi
    rdx = t191;

    // 0x14173f8bc: imul rdx, rdi
    rdx = t192;

    // 0x14173f8c0: mov rcx, rdx
    rcx = v5387;

    // 0x14173f8c3: shr rcx, 0x3c
    rcx = t193;

    // 0x14173f8c7: mov r14, rdx
    r14 = v5387;

    // 0x14173f8ca: shr r14, 0x20
    r14 = t194;

    // 0x14173f8ce: shr r14, cl
    r14 = t195;

    // 0x14173f8d8: xor r14, rdx
    r14 = t196;

    // 0x14173f8db: imul r14, rdi
    r14 = t197;

    // 0x14173f8df: xor r14, rax
    r14 = t198;

    // 0x14173f8e2: sub r14, r10
    r14 = t199;

    // 0x14173f8e9: mov rdi, r14
    rdi = v5452;

    // 0x14173f8ec: sub rdi, rbx
    rdi = t200;

    // 0x14173f8ef: sub rdi, rsi
    rdi = v5473;

    // 0x14173f8fc: add rdi, rax
    rdi = t201;

    // 0x14173f907: sub r11, r8
    r11 = v5323;

    // 0x14173f914: add rdx, r11
    rdx = t202;

    // 0x14173f921: mov r11, r12
    r11 = v4710;

    // 0x14173f924: xor r11, r9
    r11 = t203;

    // 0x14173f927: imul r11, r9
    r11 = t204;

    // 0x14173f92b: mov rcx, r11
    rcx = v5534;

    // 0x14173f92e: shr rcx, 0x3c
    rcx = t205;

    // 0x14173f932: mov rax, r11
    rax = v5534;

    // 0x14173f935: shr rax, 0x20
    rax = t206;

    // 0x14173f939: shr rax, cl
    rax = t207;

    // 0x14173f93c: xor rax, r11
    rax = t208;

    // 0x14173f949: mov r15, r12
    r15 = v4710;

    // 0x14173f94c: xor r15, r14
    r15 = t209;

    // 0x14173f94f: imul r15, r14
    r15 = t210;

    // 0x14173f953: mov rcx, r15
    rcx = v5581;

    // 0x14173f956: shr rcx, 0x3c
    rcx = t211;

    // 0x14173f95a: mov r11, r15
    r11 = v5581;

    // 0x14173f95d: shr r11, 0x20
    r11 = t212;

    // 0x14173f961: shr r11, cl
    r11 = t213;

    // 0x14173f964: imul rax, r9
    rax = t214;

    // 0x14173f968: xor r11, r15
    r11 = t215;

    // 0x14173f96b: imul r11, r14
    r11 = t216;

    // 0x14173f96f: xor r11, rax
    r11 = t217;

    // 0x14173f97c: mov r14, r12
    r14 = v4710;

    // 0x14173f97f: xor r14, r9
    r14 = t218;

    // 0x14173f982: imul r14, r9
    r14 = t219;

    // 0x14173f986: mov rcx, r14
    rcx = v5643;

    // 0x14173f989: shr rcx, 0x3c
    rcx = t220;

    // 0x14173f98d: mov r15, r14
    r15 = v5643;

    // 0x14173f990: shr r15, 0x20
    r15 = t221;

    // 0x14173f994: shr r15, cl
    r15 = t222;

    // 0x14173f9a1: xor rcx, r11
    rcx = t223;

    // 0x14173f9a4: xor r15, r14
    r15 = t224;

    // 0x14173f9a7: imul r15, r9
    r15 = t225;

    // 0x14173f9ab: xor r15, rax
    r15 = t226;

    // 0x14173f9b8: xor r9, r15
    r9 = t227;

    // 0x14173f9bb: or r9, rcx
    r9 = t228;

    // 0x14173f9c8: mov r14, r12
    r14 = v4710;

    // 0x14173f9cb: xor r14, r11
    r14 = t229;

    // 0x14173f9ce: imul r14, r11
    r14 = t230;

    // 0x14173f9d2: mov rcx, r14
    rcx = v5726;

    // 0x14173f9d5: shr rcx, 0x3c
    rcx = t231;

    // 0x14173f9d9: mov r15, r14
    r15 = v5726;

    // 0x14173f9dc: shr r15, 0x20
    r15 = t232;

    // 0x14173f9e0: shr r15, cl
    r15 = t233;

    // 0x14173f9e3: xor r15, r14
    r15 = t234;

    // 0x14173f9e6: imul r15, r11
    r15 = t235;

    // 0x14173f9ea: xor r15, rax
    r15 = t236;

    // 0x14173f9f7: xor rcx, r15
    rcx = t237;

    // 0x14173f9fa: mov r15, qword ptr [rbp - 0x10]
    r15 = v2954;

    // 0x14173fa01: mov r14, qword ptr [rbp - 0x78]
    r14 = v3017;

    // 0x14173fa14: or rcx, r9
    rcx = t238;

    // 0x14173fa1c: sete cl
    rcx = t239;

    // 0x14173fa22: mov r14, rcx
    r14 = v5823;

    // 0x14173fa2f: xor r12, r9
    r12 = t240;

    // 0x14173fa32: imul r12, r9
    r12 = t241;

    // 0x14173fa36: mov rcx, r12
    rcx = v5841;

    // 0x14173fa39: shr rcx, 0x3c
    rcx = t242;

    // 0x14173fa3d: mov r11, r12
    r11 = v5841;

    // 0x14173fa40: shr r11, 0x20
    r11 = t243;

    // 0x14173fa44: shr r11, cl
    r11 = t244;

    // 0x14173fa47: xor r11, r12
    r11 = t245;

    // 0x14173fa4a: imul r11, r9
    r11 = t246;

    // 0x14173fa4e: xor r11, rax
    r11 = t247;

    // 0x14173fa51: sub r11, r10
    r11 = t248;

    // 0x14173fa58: mov rax, r11
    rax = v5888;

    // 0x14173fa5b: sub rax, rbx
    rax = t249;

    // 0x14173fa5e: sub rax, rsi
    rax = v5909;

    // 0x14173fa61: sub rax, rdi
    rax = v5917;

    // 0x14173fa64: sub rax, rdx
    rax = v5925;

    // 0x14173fa71: add rcx, rax
    rcx = t250;

    // 0x14173fa74: add rbx, qword ptr [rbp - 0xc0]
    rbx = t251;

    // 0x14173fa7b: add rbx, r8
    rbx = v5951;

    // 0x14173fa7e: add rbx, rdx
    rbx = v5959;

    // 0x14173fa85: add rbx, rcx
    rbx = v5967;

    // 0x14173fa96: add rax, r13
    rax = t252;

    // 0x14173fa99: mov r13, rax
    r13 = v6000;

    // 0x14173faa6: mov r11, qword ptr [rbp - 0x60]
    r11 = v4671;

    // 0x14173faaa: mov r8, r11
    r8 = v6012;

    // 0x14173faad: imul r8, rax
    r8 = t253;

    // 0x14173fab1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4740;

    // 0x14173fab8: lea rdi, [rcx + r8]
    rdi = t254;

    // 0x14173fabc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4645;

    // 0x14173fac0: imul rdi, rcx
    rdi = v6022;

    // 0x14173fac4: mov r9, qword ptr [rbp - 0x30]
    r9 = v4916;

    // 0x14173fac8: mov r10, r9
    r10 = v6030;

    // 0x14173facb: or r10, rcx
    r10 = t255;

    // 0x14173fad8: mov rsi, rcx
    rsi = v6024;

    // 0x14173fadb: imul rdx, rcx
    rdx = v6041;

    // 0x14173faf0: imul rsi, rcx
    rsi = v6060;

    // 0x14173faf4: mov rdx, rsi
    rdx = v6062;

    // 0x14173fafe: imul rax, r11
    rax = t256;

    // 0x14173fb0c: imul rsi, r11
    rsi = t257;

    // 0x14173fb1a: imul r11, rbx
    r11 = t258;

    // 0x14173fb1e: add r11, rdi
    r11 = t259;

    // 0x14173fb21: sub rax, rdi
    rax = t260;

    // 0x14173fb24: imul r13, r9
    r13 = t261;

    // 0x14173fb3c: imul rcx, r9
    rcx = t262;

    // 0x14173fb44: imul r9, rax
    r9 = t263;

    // 0x14173fb51: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4787;

    // 0x14173fb58: mov r13, r15
    r13 = v6179;

    // 0x14173fb5e: add rdi, r9
    rdi = t264;

    // 0x14173fb61: sub r8, rdi
    r8 = t265;

    // 0x14173fb64: lea rcx, [r8 + r13]
    rcx = v6198;

    // 0x14173fb6c: add r13, r8
    r13 = v6198;

    // 0x14173fb74: sub rax, r9
    rax = t266;

    // 0x14173fb77: sub rax, rcx
    rax = v6224;

    // 0x14173fb7a: sub rsi, rdi
    rsi = t267;

    // 0x14173fb7d: add r9, r11
    r9 = t268;

    // 0x14173fb80: sub r13, rcx
    r13 = v6212;

    // 0x14173fb83: sub rsi, rcx
    rsi = v6240;

    // 0x14173fb86: add r9, rcx
    r9 = v6248;

    // 0x14173fb8e: sub rax, r13
    rax = v6232;

    // 0x14173fb91: sub rsi, r13
    rsi = v6264;

    // 0x14173fb94: add r9, r13
    r9 = v6272;

    // 0x14173fb97: mov r8, qword ptr [rbp - 0x38]
    r8 = v5795;

    // 0x14173fb9f: sub rsi, rax
    rsi = v6292;

    // 0x14173fba2: add r9, rax
    r9 = v6300;

    // 0x14173fbb0: add r9, rsi
    r9 = v6322;

    // 0x14173fbbd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5979;

    // 0x14173fbc1: add rcx, rax
    rcx = t269;

    // 0x14173fbc4: add rcx, 0x77a57
    rcx = t270;

    // 0x14173fbcf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x14173fbe0: mov r9b, byte ptr [rbp - 0x20]
    r9 = t271;

    // 0x14173fbe4: or r9b, al
    r9 = t272;

    // 0x14173fbeb: mov bl, byte ptr [rbp - 1]
    rbx = t273;

    // 0x14173fbee: or bl, al
    rbx = t274;

    // 0x14173fbfa: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4684;

    // 0x14173fc01: imul rcx, rsi
    rcx = t275;

    // 0x14173fc05: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4697;

    // 0x14173fc0c: sub rsi, rdi
    rsi = t276;

    // 0x14173fc0f: and bl, r9b
    rbx = t277;

    // 0x14173fc12: or bl, r8b
    rbx = t277;

    // 0x14173fc15: movzx r11d, bl
    r11 = t278;

    // 0x14173fc19: imul rsi, r11
    rsi = t279;

    // 0x14173fc1d: sub rcx, rdi
    rcx = t280;

    // 0x14173fc20: add rdi, rsi
    rdi = t281;

    // 0x14173fc23: sub rcx, rsi
    rcx = t282;

    // 0x14173fc2a: add rcx, rdi
    rcx = v6480;

    // 0x14173fc3b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4714;

    // 0x14173fc42: mov rsi, r9
    rsi = v6521;

    // 0x14173fc45: imul rsi, rcx
    rsi = t283;

    // 0x14173fc49: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3772;

    // 0x14173fc50: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4335;

    // 0x14173fc57: sub rdi, r8
    rdi = v6531;

    // 0x14173fc5a: imul rdi, r10
    rdi = t284;

    // 0x14173fc5e: mov rbx, rdi
    rbx = v6541;

    // 0x14173fc68: mov r14, r10
    r14 = v6034;

    // 0x14173fc6b: imul r14, r9
    r14 = t285;

    // 0x14173fc6f: mov r10, r9
    r10 = v6521;

    // 0x14173fc76: imul r9, r14
    r9 = t286;

    // 0x14173fc84: imul r14, rax
    r14 = t287;

    // 0x14173fc88: add r14, rsi
    r14 = t288;

    // 0x14173fc8b: mov rdx, r15
    rdx = v6179;

    // 0x14173fcb0: or r15, rdx
    r15 = v6631;

    // 0x14173fcb7: imul rdx, r10
    rdx = t289;

    // 0x14173fcbb: add rdx, r9
    rdx = t290;

    // 0x14173fcbe: lea r12, [rdx + r15]
    r12 = v6651;

    // 0x14173fcc6: add r15, rdx
    r15 = v6651;

    // 0x14173fcd3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2954;

    // 0x14173fcda: sub rcx, r8
    rcx = v6677;

    // 0x14173fcdd: sub rcx, rbx
    rcx = t291;

    // 0x14173fcea: add rsi, rcx
    rsi = t292;

    // 0x14173fcf3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4727;

    // 0x14173fcfa: lea ecx, [rdx + r13]
    rcx = t293;

    // 0x14173fcfe: add ecx, 0x56d813e2
    rcx = t294;

    // 0x14173fd0e: imul r10, rcx
    r10 = t295;

    // 0x14173fd1c: mov rax, qword ptr [rbp - 0x80]
    rax = v4753;

    // 0x14173fd20: imul rbx, rax
    rbx = t296;

    // 0x14173fd24: sub rax, qword ptr [rbp - 0x50]
    rax = v6739;

    // 0x14173fd28: imul rax, r11
    rax = t297;

    // 0x14173fd30: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5452;

    // 0x14173fd34: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6118;

    // 0x14173fd3b: sub rcx, rdx
    rcx = t298;

    // 0x14173fd48: add rcx, rax
    rcx = t299;

    // 0x14173fd4b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5416;

    // 0x14173fd53: add rcx, rdx
    rcx = v6770;

    // 0x14173fd5a: mov rax, qword ptr [rbp - 0x68]
    rax = v4608;

    // 0x14173fd5e: sub rax, rcx
    rax = t300;

    // 0x14173fd6b: add rdx, rax
    rdx = t301;

    // 0x14173fd6e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5795;

    // 0x14173fd7a: mov rax, qword ptr [rbp - 0x78]
    rax = v5888;

    // 0x14173fd7e: sub rax, rcx
    rax = t302;

    // 0x14173fd81: sub rax, rdx
    rax = v6854;

    // 0x14173fd8e: add rcx, rax
    rcx = t303;

    // 0x14173fd95: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5341;

    // 0x14173fda1: mov r11, r8
    r11 = v6790;

    // 0x14173fda4: or r11, rcx
    r11 = v6891;

    // 0x14173fda7: mov rax, qword ptr [rbp - 0x48]
    rax = v6062;

    // 0x14173fdab: sub rax, qword ptr [rbp - 0x60]
    rax = t304;

    // 0x14173fdb9: add rdx, rax
    rdx = t305;

    // 0x14173fdc4: sub r15, r12
    r15 = v6665;

    // 0x14173fdd7: or rcx, r8
    rcx = v6975;

    // 0x14173fdda: sub rax, rdx
    rax = v6919;

    // 0x14173fde5: sub rax, r8
    rax = v6989;

    // 0x14173fdf2: add rdx, rax
    rdx = t306;

    // 0x14173fdfd: sub rax, rdx
    rax = v7012;

    // 0x14173fe0a: add rdx, rax
    rdx = t307;

    // 0x14173fe0d: mov r12, rdx
    r12 = v7055;

    // 0x14173fe18: sub r10, r13
    r10 = t308;

    // 0x14173fe29: add r10, rax
    r10 = v7073;

    // 0x14173fe30: sub rax, r10
    rax = v7083;

    // 0x14173fe33: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5830;

    // 0x14173fe3e: or rcx, rdx
    rcx = v6982;

    // 0x14173fe4b: imul r8, qword ptr [rbp - 0xd0]
    r8 = t309;

    // 0x14173fe61: imul rdi, qword ptr [rbp - 0x98]
    rdi = t310;

    // 0x14173fe6d: sub rbx, qword ptr [rbp - 0x50]
    rbx = v6741;

    // 0x14173fe71: sub rbx, qword ptr [rbp - 0x58]
    rbx = t311;

    // 0x14173fe79: mov r13, qword ptr [rbp - 0x10]
    r13 = v6872;

    // 0x14173fe8d: or rdx, qword ptr [rbp - 0x38]
    rdx = v5795;

    // 0x14173fe91: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4714;

    // 0x14173fea2: imul r13, r12
    r13 = t312;

    // 0x14173fea6: mov r12, qword ptr [rbp - 0x80]
    r12 = v6893;

    // 0x14173feaa: add r14, r12
    r14 = v6578;

    // 0x14173fead: sub r9, r12
    r9 = v6568;

    // 0x14173feb0: add r9, r13
    r9 = t313;

    // 0x14173feb3: add r14, r15
    r14 = v7209;

    // 0x14173feb6: sub r9, r15
    r9 = v7225;

    // 0x14173febd: add r9, r14
    r9 = v7233;

    // 0x14173fec0: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x14173fece: add rsi, qword ptr [rbp - 0x90]
    rsi = v6541;

    // 0x14173fed5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3772;

    // 0x14173fedc: add r9, rsi
    r9 = v7274;

    // 0x14173fedf: neg rsi
    rsi = t314;

    // 0x14173fee6: add rsi, r9
    rsi = v7284;

    // 0x14173fefe: add rdx, qword ptr [rbp - 0xa8]
    rdx = v4727;

    // 0x14173ff05: add rdx, r10
    rdx = v7329;

    // 0x14173ff08: add rax, rdx
    rax = v7337;

    // 0x14173ff12: mov rax, qword ptr [rbp - 0xb0]
    rax = v4740;

    // 0x14173ff19: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4770;

    // 0x14173ff20: sub rax, rdx
    rax = v7364;

    // 0x14173ff23: imul rcx, rax
    rcx = v7368;

    // 0x14173ff27: add rcx, rdx
    rcx = v7376;

    // 0x14173ff31: add r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x14173ff3f: add rdi, qword ptr [rbp - 0x98]
    rdi = v2805;

    // 0x14173ff4d: mov rax, qword ptr [rbp - 0x58]
    rax = v6753;

    // 0x14173ff51: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4804;

    // 0x14173ff55: add rax, rcx
    rax = v7437;

    // 0x14173ff58: add rbx, rax
    rbx = v7441;

    // 0x14173ff62: mov rax, qword ptr [rbp - 0x40]
    rax = v6796;

    // 0x14173ff66: add rax, qword ptr [rbp - 0xc0]
    rax = t315;

    // 0x14173ff6d: add rax, qword ptr [rbp - 0x68]
    rax = v7470;

    // 0x14173ff71: mov rcx, rax
    rcx = v7478;

    // 0x14173ff7e: add rax, rcx
    rax = t316;

    // 0x14173ff81: add rax, qword ptr [rbp - 0x10]
    rax = v7490;

    // 0x14173ff8c: mov rax, qword ptr [rbp - 0xd8]
    rax = v6045;

    // 0x14173ff9a: add rax, qword ptr [rbp - 0x60]
    rax = t317;

    // 0x14173ff9e: add rax, qword ptr [rbp - 0x48]
    rax = v7527;

    // 0x14173ffa2: add rax, qword ptr [rbp - 0x18]
    rax = v7535;

    // 0x14173ffa6: add rax, qword ptr [rbp - 0x20]
    rax = v7543;

    // 0x14173ffaa: add rax, qword ptr [rbp - 0x28]
    rax = v7551;

    // 0x14173ffae: mov rdx, rax
    rdx = v7559;

    // 0x14173ffbb: add rax, rdx
    rax = t318;

    // 0x14173ffbe: add rax, qword ptr [rbp - 0x30]
    rax = t319;

    // 0x14173ffc2: mov r12, r14
    r12 = v7261;

    // 0x14173ffcc: pop rbp
    rbp = v2057;

    // 0x140499f3d: mov rsp, r12
    rsp = v7587;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6500;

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
    r9 = v7253;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7304;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7345;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7380;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7399;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7418;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7449;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140499f4d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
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
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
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
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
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

    // 0x1403d2beb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f0007d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f0008e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14173f074: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14173f087: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t404;
    *(uint8_t*)0x7fff001fed66 = t405;
    *(uint8_t*)0x7fff001fed65 = t406;
    *(uint8_t*)0x7fff001fed64 = t407;
    *(uint8_t*)0x7fff001fed63 = t408;
    *(uint8_t*)0x7fff001fed62 = t409;
    *(uint8_t*)0x7fff001fed61 = t410;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14173f0ab: mov edx, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x14173f0ae: and edx, esi
    *(bytes<0>*)<sym> = t412;

    // 0x14173f0b0: shl edx, 3
    *(bytes<0>*)<sym> = t413;

    // 0x14173f0df: mov r9d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x14173f0e2: and r9d, 7
    *(bytes<0>*)<sym> = t415;

    // 0x14173f0ed: and r10d, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14173f0f0: lea esi, [r9 + r10*8]
    *(bytes<0>*)<sym> = t417;

    // 0x14173f0f4: and ebx, 0x800000
    *(bytes<0>*)<sym> = t418;

    // 0x14173f0fa: or ebx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x14173f0fc: cmp rdi, rdx
    *(bytes<0>*)<sym> = t420;

    // 0x14173f0ff: adc ebx, 0
    *(bytes<0>*)<sym> = t421;

    // 0x14173f10a: cmp rcx, rax
    *(bytes<0>*)<sym> = t422;

    // 0x14173f10d: adc ebx, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x14173f11a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v2980;

    // 0x14173f12b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb2fc3a661d20505a;

    // 0x14173f13e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf781d6f3a4124a5c;

    // 0x14173f144: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3036;

    // 0x14173f152: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf781d6f3a4124a5b;

    // 0x14173f1ff: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t431;
    *(uint8_t*)0x7fff001fed9e = t432;
    *(uint8_t*)0x7fff001fed9d = t433;
    *(uint8_t*)0x7fff001fed9c = t434;
    *(uint8_t*)0x7fff001fed9b = t435;
    *(uint8_t*)0x7fff001fed9a = t436;
    *(uint8_t*)0x7fff001fed99 = t437;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x14173f245: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3017;

    // 0x14173f25e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v3361;

    // 0x14173f2a1: cmp rbx, rax
    *(bytes<0>*)<sym> = t445;

    // 0x14173f2ac: and eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14173f2b5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v3470;

    // 0x14173f2ee: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3496;

    // 0x14173f2f8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3551;

    // 0x14173f323: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3609;

    // 0x14173f32e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t454;
    *(uint8_t*)0x7fff001fed76 = t455;
    *(uint8_t*)0x7fff001fed75 = t456;
    *(uint8_t*)0x7fff001fed74 = t457;
    *(uint8_t*)0x7fff001fed73 = t458;
    *(uint8_t*)0x7fff001fed72 = t459;
    *(uint8_t*)0x7fff001fed71 = t460;
    *(uint64_t*)0x7fff001fed70 = v3630;

    // 0x14173f341: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2e6888dd4d2f98f2;

    // 0x14173f34a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3666;

    // 0x14173f366: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x14173f3b1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3772;

    // 0x14173f3e8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3834;

    // 0x14173f401: mov r14d, edi
    *(bytes<0>*)<sym> = t461;

    // 0x14173f404: and r14d, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x14173f42d: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t461;

    // 0x14173f448: and ebx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x14173f44b: and r8d, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x14173f455: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14173f463: lea r9d, [r12 + rsi]
    *(bytes<0>*)<sym> = t464;

    // 0x14173f467: and esi, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x14173f46d: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173f477: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173f484: and ebx, r11d
    *(bytes<0>*)<sym> = t466;

    // 0x14173f48d: and r11d, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x14173f4b7: cmp esi, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x14173f4c1: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173f4ce: or eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14173f4d2: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173f4e0: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173f4f2: add edx, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x14173f4f5: add edx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x14173f52b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t472;
    *(uint8_t*)0x7fff001feda6 = t473;
    *(uint8_t*)0x7fff001feda5 = t474;
    *(uint8_t*)0x7fff001feda4 = t475;
    *(uint8_t*)0x7fff001feda3 = t476;
    *(uint8_t*)0x7fff001feda2 = t477;
    *(uint8_t*)0x7fff001feda1 = t478;
    *(uint64_t*)0x7fff001feda0 = v4335;

    // 0x14173f609: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v4608;

    // 0x14173f624: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4645;

    // 0x14173f63a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t486;
    *(uint8_t*)0x7fff001fedd6 = t487;
    *(uint8_t*)0x7fff001fedd5 = t488;
    *(uint8_t*)0x7fff001fedd4 = t489;
    *(uint8_t*)0x7fff001fedd3 = t490;
    *(uint8_t*)0x7fff001fedd2 = t491;
    *(uint8_t*)0x7fff001fedd1 = t492;
    *(uint64_t*)0x7fff001fedd0 = v4671;

    // 0x14173f642: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t493;
    *(uint8_t*)0x7fff001fed3e = t494;
    *(uint8_t*)0x7fff001fed3d = t495;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint8_t*)0x7fff001fed3b = t497;
    *(uint8_t*)0x7fff001fed3a = t498;
    *(uint8_t*)0x7fff001fed39 = t499;
    *(uint64_t*)0x7fff001fed38 = v4684;

    // 0x14173f64d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v4697;

    // 0x14173f666: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v4714;

    // 0x14173f674: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t507;
    *(uint8_t*)0x7fff001fed8e = t508;
    *(uint8_t*)0x7fff001fed8d = t509;
    *(uint8_t*)0x7fff001fed8c = t510;
    *(uint8_t*)0x7fff001fed8b = t511;
    *(uint8_t*)0x7fff001fed8a = t512;
    *(uint8_t*)0x7fff001fed89 = t513;
    *(uint64_t*)0x7fff001fed88 = v4727;

    // 0x14173f682: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t514;
    *(uint8_t*)0x7fff001fed86 = t515;
    *(uint8_t*)0x7fff001fed85 = t516;
    *(uint8_t*)0x7fff001fed84 = t517;
    *(uint8_t*)0x7fff001fed83 = t518;
    *(uint8_t*)0x7fff001fed82 = t519;
    *(uint8_t*)0x7fff001fed81 = t520;
    *(uint64_t*)0x7fff001fed80 = v4740;

    // 0x14173f690: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v4753;

    // 0x14173f6a0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4770;

    // 0x14173f6b9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4787;

    // 0x14173f6d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4804;

    // 0x14173f702: mov qword ptr [r13 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = t528;
    *(uint8_t*)0x7fff001ff00e = t529;
    *(uint8_t*)0x7fff001ff00d = t530;
    *(uint8_t*)0x7fff001ff00c = t531;
    *(uint8_t*)0x7fff001ff00b = t532;
    *(uint8_t*)0x7fff001ff00a = t533;
    *(uint8_t*)0x7fff001ff009 = t534;
    *(uint64_t*)0x7fff001ff008 = v4585;

    // 0x14173f71e: cmp r9, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x14173f72a: movzx ecx, bl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14173f72d: and esi, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x14173f732: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v4916;

    // 0x14173f899: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5341;

    // 0x14173f8ab: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t546;
    *(uint8_t*)0x7fff001fee2f = t546;

    // 0x14173f8d4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5416;

    // 0x14173f8e5: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t547;
    *(uint8_t*)0x7fff001fedf6 = t548;
    *(uint8_t*)0x7fff001fedf5 = t549;
    *(uint8_t*)0x7fff001fedf4 = t550;
    *(uint8_t*)0x7fff001fedf3 = t551;
    *(uint8_t*)0x7fff001fedf2 = t552;
    *(uint8_t*)0x7fff001fedf1 = t553;
    *(uint64_t*)0x7fff001fedf0 = v5452;

    // 0x14173fa0c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5795;

    // 0x14173fa54: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t554;
    *(uint8_t*)0x7fff001fedbe = t555;
    *(uint8_t*)0x7fff001fedbd = t556;
    *(uint8_t*)0x7fff001fedbc = t557;
    *(uint8_t*)0x7fff001fedbb = t558;
    *(uint8_t*)0x7fff001fedba = t559;
    *(uint8_t*)0x7fff001fedb9 = t560;
    *(uint64_t*)0x7fff001fedb8 = v5888;

    // 0x14173fa88: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t561;
    *(uint8_t*)0x7fff001fedc6 = t562;
    *(uint8_t*)0x7fff001fedc5 = t563;
    *(uint8_t*)0x7fff001fedc4 = t564;
    *(uint8_t*)0x7fff001fedc3 = t565;
    *(uint8_t*)0x7fff001fedc2 = t566;
    *(uint8_t*)0x7fff001fedc1 = t567;
    *(uint64_t*)0x7fff001fedc0 = v5979;

    // 0x14173fadf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xa0;
    *(uint8_t*)0x7fff001fed5e = 0xa9;
    *(uint8_t*)0x7fff001fed5d = 0xcc;
    *(uint8_t*)0x7fff001fed5c = 0x28;
    *(uint8_t*)0x7fff001fed5b = 0x7d;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v6045;

    // 0x14173faf7: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6062;

    // 0x14173fb28: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t568;
    *(uint8_t*)0x7fff001fed4e = t569;
    *(uint8_t*)0x7fff001fed4d = t570;
    *(uint8_t*)0x7fff001fed4c = t571;
    *(uint8_t*)0x7fff001fed4b = t572;
    *(uint8_t*)0x7fff001fed4a = t573;
    *(uint8_t*)0x7fff001fed49 = t574;
    *(uint64_t*)0x7fff001fed48 = v6118;

    // 0x14173fb40: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t575;
    *(uint8_t*)0x7fff001fedd6 = t576;
    *(uint8_t*)0x7fff001fedd5 = t577;
    *(uint8_t*)0x7fff001fedd4 = t578;
    *(uint8_t*)0x7fff001fedd3 = t579;
    *(uint8_t*)0x7fff001fedd2 = t580;
    *(uint8_t*)0x7fff001fedd1 = t581;
    *(uint64_t*)0x7fff001fedd0 = v6143;

    // 0x14173fba5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5830;

    // 0x14173fbcb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t582;
    *(uint8_t*)0x7fff001fee06 = t583;
    *(uint8_t*)0x7fff001fee05 = t584;
    *(uint8_t*)0x7fff001fee04 = t585;
    *(uint8_t*)0x7fff001fee03 = t586;
    *(uint8_t*)0x7fff001fee02 = t587;
    *(uint8_t*)0x7fff001fee01 = t588;
    *(uint64_t*)0x7fff001fee00 = v6365;

    // 0x14173fbd6: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v6365;

    // 0x14173fbd9: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x14173fc15: movzx r11d, bl
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x14173fc2d: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6500;

    // 0x14173fc61: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t605;
    *(uint8_t*)0x7fff001feda6 = t606;
    *(uint8_t*)0x7fff001feda5 = t607;
    *(uint8_t*)0x7fff001feda4 = t608;
    *(uint8_t*)0x7fff001feda3 = t609;
    *(uint8_t*)0x7fff001feda2 = t610;
    *(uint8_t*)0x7fff001feda1 = t611;
    *(uint64_t*)0x7fff001feda0 = v6541;

    // 0x14173fcfa: lea ecx, [rdx + r13]
    *(bytes<0>*)<sym> = t612;

    // 0x14173fcfe: add ecx, 0x56d813e2
    *(bytes<0>*)<sym> = t613;

    // 0x14173fd2c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v6753;

    // 0x14173fd56: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t621;
    *(uint8_t*)0x7fff001fedf6 = t622;
    *(uint8_t*)0x7fff001fedf5 = t623;
    *(uint8_t*)0x7fff001fedf4 = t624;
    *(uint8_t*)0x7fff001fedf3 = t625;
    *(uint8_t*)0x7fff001fedf2 = t626;
    *(uint8_t*)0x7fff001fedf1 = t627;
    *(uint64_t*)0x7fff001fedf0 = v6796;

    // 0x14173fd76: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6837;

    // 0x14173fd91: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v6872;

    // 0x14173fd9d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6893;

    // 0x14173fdc0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6937;

    // 0x14173fde1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6997;

    // 0x14173fdf9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7030;

    // 0x14173fe81: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7162;

    // 0x14173fe89: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7177;

    // 0x14173fec7: mov qword ptr [r14 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t635;
    *(uint8_t*)0x7fff001fef2e = t636;
    *(uint8_t*)0x7fff001fef2d = t637;
    *(uint8_t*)0x7fff001fef2c = t638;
    *(uint8_t*)0x7fff001fef2b = t639;
    *(uint8_t*)0x7fff001fef2a = t640;
    *(uint8_t*)0x7fff001fef29 = t641;
    *(uint64_t*)0x7fff001fef28 = v7253;

    // 0x14173fee9: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t642;
    *(uint8_t*)0x7fff001fef36 = t643;
    *(uint8_t*)0x7fff001fef35 = t644;
    *(uint8_t*)0x7fff001fef34 = t645;
    *(uint8_t*)0x7fff001fef33 = t646;
    *(uint8_t*)0x7fff001fef32 = t647;
    *(uint8_t*)0x7fff001fef31 = t648;
    *(uint64_t*)0x7fff001fef30 = v7304;

    // 0x14173ff0b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t649;
    *(uint8_t*)0x7fff001fef3e = t650;
    *(uint8_t*)0x7fff001fef3d = t651;
    *(uint8_t*)0x7fff001fef3c = t652;
    *(uint8_t*)0x7fff001fef3b = t653;
    *(uint8_t*)0x7fff001fef3a = t654;
    *(uint8_t*)0x7fff001fef39 = t655;
    *(uint64_t*)0x7fff001fef38 = v7345;

    // 0x14173ff2a: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t656;
    *(uint8_t*)0x7fff001fef66 = t657;
    *(uint8_t*)0x7fff001fef65 = t658;
    *(uint8_t*)0x7fff001fef64 = t659;
    *(uint8_t*)0x7fff001fef63 = t660;
    *(uint8_t*)0x7fff001fef62 = t661;
    *(uint8_t*)0x7fff001fef61 = t662;
    *(uint64_t*)0x7fff001fef60 = v7380;

    // 0x14173ff38: mov qword ptr [r14 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t663;
    *(uint8_t*)0x7fff001fef96 = t664;
    *(uint8_t*)0x7fff001fef95 = t665;
    *(uint8_t*)0x7fff001fef94 = t666;
    *(uint8_t*)0x7fff001fef93 = t667;
    *(uint8_t*)0x7fff001fef92 = t668;
    *(uint8_t*)0x7fff001fef91 = t669;
    *(uint64_t*)0x7fff001fef90 = v7399;

    // 0x14173ff46: mov qword ptr [r14 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t670;
    *(uint8_t*)0x7fff001fef9e = t671;
    *(uint8_t*)0x7fff001fef9d = t672;
    *(uint8_t*)0x7fff001fef9c = t673;
    *(uint8_t*)0x7fff001fef9b = t674;
    *(uint8_t*)0x7fff001fef9a = t675;
    *(uint8_t*)0x7fff001fef99 = t676;
    *(uint64_t*)0x7fff001fef98 = v7418;

    // 0x14173ff5b: mov qword ptr [r14 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v7449;

    // 0x14173ff85: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t684;
    *(uint8_t*)0x7fff001fefde = t685;
    *(uint8_t*)0x7fff001fefdd = t686;
    *(uint8_t*)0x7fff001fefdc = t687;
    *(uint8_t*)0x7fff001fefdb = t688;
    *(uint8_t*)0x7fff001fefda = t689;
    *(uint8_t*)0x7fff001fefd9 = t690;
    *(uint64_t*)0x7fff001fefd8 = v7498;

    // 0x140499f40: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140499f45;

    // 0x140499f4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140499f51;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;
```
