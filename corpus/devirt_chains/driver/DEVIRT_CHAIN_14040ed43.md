# Devirtualized pseudocode — chain driver_14040ed43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ed43` |
| seed | `0x73e2e8a01954d442` |
| insns_emulated | `3388` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xec6eba895e86dc60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 724 |
| raw mem_writes | 6128 |
| stmts after lifting | 1784 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 415 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x6e002bbe4c53370c
   rcx = 0x2b97afa9af2980b7
   rdx = 0xec6eba895e86c840
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xec6eba895e86dc62
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3203 - v2903)
    t3 = (v3104 - v2903)
    t4 = (v3482 ^ v3478)
    t5 = (v3484 * v3478)
    t6 = (v3495 >> 0x3c)
    t7 = (v3504 >> 0x20)
    t8 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
    t9 = (v3513 ^ v3491)
   t10 = (v3529 ^ v3527)
   t11 = (v3533 * v3527)
   t12 = (v3544 >> 0x3c)
   t13 = (v3553 >> 0x20)
   t14 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t15 = (v3520 * v3478)
   t16 = (v3562 ^ v3540)
   t17 = (v3573 * v3527)
   t18 = (v3588 ^ v3586)
   t19 = (v3590 * v3586)
   t20 = (v3601 >> 0x3c)
   t21 = (v3610 >> 0x20)
   t22 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t23 = (v3619 ^ v3597)
   t24 = (v3626 * v3586)
   t25 = (v3633 ^ v3569)
   t26 = (v3644 ^ v3637)
   t27 = (v3655 ^ v3653)
   t28 = (v3657 * v3653)
   t29 = (v3668 >> 0x3c)
   t30 = (v3677 >> 0x20)
   t31 = (v3679 >> (zext<64>(extract<7:0>(v3670)) & 0x3f))
   t32 = (v3686 ^ v3664)
   t33 = (v3693 * v3653)
   t34 = (v3700 ^ v3569)
   t35 = (v3711 ^ v3704)
   t36 = (v3584 ^ v3569)
   t37 = (v3738 + v3720)
   t38 = (v3713 | v3646)
   t39 = concat(0x0, ((v3760 == 1) ? 0x1 : 0x0))
   t40 = (v3766 ^ v3764)
   t41 = (v3768 * v3764)
   t42 = (v3779 >> 0x3c)
   t43 = (v3788 >> 0x20)
   t44 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t45 = (v3797 ^ v3775)
   t46 = (v3804 * v3764)
   t47 = (v3811 ^ v3569)
   t48 = concat(0x0, ((v3830 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3836)
   t50 = (v3740 * v3844)
   t51 = (v4131 - v4118)
   t52 = (v4266 - v4258)
   t53 = (v4276 + v4268)
   t54 = (v4288 ^ v4286)
   t55 = (v4290 * v4286)
   t56 = (v4301 >> 0x3c)
   t57 = (v4310 >> 0x20)
   t58 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t59 = (v4319 ^ v4297)
   t60 = (v4338 * v4286)
   t61 = (v4351 ^ v4349)
   t62 = (v4353 * v4349)
   t63 = (v4364 >> 0x3c)
   t64 = (v4373 >> 0x20)
   t65 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t66 = (v4382 ^ v4360)
   t67 = (v4389 * v4349)
   t68 = (v4396 ^ v4345)
   t69 = (v4409 ^ v4407)
   t70 = (v4411 * v4407)
   t71 = (v4422 >> 0x3c)
   t72 = (v4431 >> 0x20)
   t73 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t74 = (v4447 ^ v4400)
   t75 = (v4440 ^ v4418)
   t76 = (v4469 * v4407)
   t77 = (v4476 ^ v4345)
   t78 = (v4489 ^ v4487)
   t79 = (v4491 * v4487)
   t80 = (v4502 >> 0x3c)
   t81 = (v4511 >> 0x20)
   t82 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t83 = (v4527 ^ v4480)
   t84 = (v4520 ^ v4498)
   t85 = (v4549 * v4487)
   t86 = (v4556 ^ v4345)
   t87 = (v4578 ^ v4560)
   t88 = (v4609 - v4330)
   t89 = (v4636 | v4456)
   t90 = (v4638 | v4580)
   t91 = concat(0x0, ((v4650 == 1) ? 0x1 : 0x0))
   t92 = (v4678 ^ v4676)
   t93 = (v4680 * v4676)
   t94 = (v4691 >> 0x3c)
   t95 = (v4700 >> 0x20)
   t96 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t97 = (v4709 ^ v4687)
   t98 = (v4716 * v4676)
   t99 = (v4723 ^ v4345)
  t100 = (v4745 - v4330)
  t101 = (v4763 + v4755)
  t102 = (v4985 - v4977)
  t103 = (v5176 - v4330)
  t104 = (v5210 + v5202)
  t105 = (v4977 + v2792)
  t106 = (v5236 + v5228)
  t107 = (v5271 & v5273)
  t108 = (v5275 + v5275)
  t109 = (v5290 + v5273)
  t110 = (v5292 - v5282)
  t111 = (v5312 & v5310)
  t112 = (v5300 & v5310)
  t113 = (v5328 >> 0x22)
  t114 = (v5273 >> 0x21)
  t115 = zext<?>(v5344)
  t116 = zext<?>(v5360)
  t117 = (v5302 & v5310)
  t118 = zext<?>(v5384)
  t119 = zext<?>(v5393)
  t120 = (v5394 << 0x22)
  t121 = (v5402 | v5369)
  t122 = (v5445 - v5409)
  t123 = (v5455 * v5438)
  t124 = (v5409 + v5457)
  t125 = (v5478 - v5461)
  t126 = (v5492 - v5461)
  t127 = (v5526 - v5518)
  t128 = (v4580 | v4449)
  t129 = (v5585 - v5583)
  t130 = (v5572 | v4529)
  t131 = concat(extract<63:8>(v5564), ((v5629 == 0) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v5564), (((v5629 == 0) ? 0x1 : 0x0) | 0x1))
  t133 = concat(extract<63:8>(v5564), ((((v5629 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3))
  t134 = zext<?>(v5672)
  t135 = (v5682 * v5675)
  t136 = (v5684 + v5583)
  t137 = (v5709 - v5707)
  t138 = (v5711 * v5675)
  t139 = (v5719 + v5707)
  t140 = (v5744 * v5436)
  t141 = (v5746 + v5750)
  t142 = (v5766 + v5758)
  t143 = (v5782 + v5750)
  t144 = (v5806 + v5798)
  t145 = (v5855 * v5833)
  t146 = (v5894 - v5896)
  t147 = (v5438 * v5898)
  t148 = (v5887 - v5896)
  t149 = (v5910 - v5906)
  t150 = (v5926 + v5918)
  t151 = (v5906 + v5896)
  t152 = (v5898 - v5906)
  t153 = (v5993 + v5991)
  t154 = (v6005 - v5995)
  t155 = (v6027 - v6019)
  t156 = (v6003 - v6041)
  t157 = (v6057 + v6041)
  t158 = (v6116 + v6108)
  t159 = (v6207 * v3837)
  t160 = (v6213 + v6221)
  t161 = (v6209 + v3026)
  t162 = (v6283 + v6275)
  t163 = (v6285 + v5250)
  t164 = (v6441 * v6439)
  t165 = (v6447 >> 0x20)
  t166 = (v6456 >> 0x3c)
  t167 = (v6449 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
  t168 = (v6465 ^ v6443)
  t169 = (v6472 * v6439)
  t170 = (v6479 ^ v6437)
  t171 = concat(extract<63:8>(v6377), 0x0)
  t172 = (v6494 * v6483)
  t173 = (v6500 ^ v6437)
  t174 = (v6502 ^ v6496)
  t175 = (v6516 * v6483)
  t176 = (v6522 - v6518)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2805)
  t262 = extract<55:48>(v2805)
  t263 = extract<47:40>(v2805)
  t264 = extract<39:32>(v2805)
  t265 = extract<31:24>(v2805)
  t266 = extract<23:16>(v2805)
  t267 = extract<15:8>(v2805)
  t268 = extract<63:56>(v2974)
  t269 = extract<55:48>(v2974)
  t270 = extract<47:40>(v2974)
  t271 = extract<39:32>(v2974)
  t272 = extract<31:24>(v2974)
  t273 = extract<23:16>(v2974)
  t274 = extract<15:8>(v2974)
  t275 = extract<63:56>(v3000)
  t276 = extract<55:48>(v3000)
  t277 = extract<47:40>(v3000)
  t278 = extract<39:32>(v3000)
  t279 = extract<31:24>(v3000)
  t280 = extract<23:16>(v3000)
  t281 = extract<15:8>(v3000)
  t282 = extract<63:56>(v3013)
  t283 = extract<55:48>(v3013)
  t284 = extract<47:40>(v3013)
  t285 = extract<39:32>(v3013)
  t286 = extract<31:24>(v3013)
  t287 = extract<23:16>(v3013)
  t288 = extract<15:8>(v3013)
  t289 = extract<63:56>(v3039)
  t290 = extract<55:48>(v3039)
  t291 = extract<47:40>(v3039)
  t292 = extract<39:32>(v3039)
  t293 = extract<31:24>(v3039)
  t294 = extract<23:16>(v3039)
  t295 = extract<15:8>(v3039)
  t296 = extract<63:56>(v3065)
  t297 = extract<55:48>(v3065)
  t298 = extract<47:40>(v3065)
  t299 = extract<39:32>(v3065)
  t300 = extract<31:24>(v3065)
  t301 = extract<23:16>(v3065)
  t302 = extract<15:8>(v3065)
  t303 = extract<63:56>(v3078)
  t304 = extract<55:48>(v3078)
  t305 = extract<47:40>(v3078)
  t306 = extract<39:32>(v3078)
  t307 = extract<31:24>(v3078)
  t308 = extract<23:16>(v3078)
  t309 = extract<15:8>(v3078)
  t310 = extract<63:56>(v3091)
  t311 = extract<55:48>(v3091)
  t312 = extract<47:40>(v3091)
  t313 = extract<39:32>(v3091)
  t314 = extract<31:24>(v3091)
  t315 = extract<23:16>(v3091)
  t316 = extract<15:8>(v3091)
  t317 = extract<63:56>(v3106)
  t318 = extract<55:48>(v3106)
  t319 = extract<47:40>(v3106)
  t320 = extract<39:32>(v3106)
  t321 = extract<31:24>(v3106)
  t322 = extract<23:16>(v3106)
  t323 = extract<15:8>(v3106)
  t324 = extract<63:56>(v3720)
  t325 = extract<55:48>(v3720)
  t326 = extract<47:40>(v3720)
  t327 = extract<39:32>(v3720)
  t328 = extract<31:24>(v3720)
  t329 = extract<23:16>(v3720)
  t330 = extract<15:8>(v3720)
  t331 = (v3815 - v3822)
  t332 = (extract<31:0>(v3834) & extract<31:0>(v3762))
  t333 = extract<63:56>(v3837)
  t334 = extract<55:48>(v3837)
  t335 = extract<47:40>(v3837)
  t336 = extract<39:32>(v3837)
  t337 = extract<31:24>(v3836)
  t338 = extract<23:16>(v3836)
  t339 = extract<15:8>(v3836)
  t340 = extract<63:56>(v4449)
  t341 = extract<55:48>(v4449)
  t342 = extract<47:40>(v4449)
  t343 = extract<39:32>(v4449)
  t344 = extract<31:24>(v4449)
  t345 = extract<23:16>(v4449)
  t346 = extract<15:8>(v4449)
  t347 = extract<63:56>(v4529)
  t348 = extract<55:48>(v4529)
  t349 = extract<47:40>(v4529)
  t350 = extract<39:32>(v4529)
  t351 = extract<31:24>(v4529)
  t352 = extract<23:16>(v4529)
  t353 = extract<15:8>(v4529)
  t354 = extract<63:56>(v4727)
  t355 = extract<55:48>(v4727)
  t356 = extract<47:40>(v4727)
  t357 = extract<39:32>(v4727)
  t358 = extract<31:24>(v4727)
  t359 = extract<23:16>(v4727)
  t360 = extract<15:8>(v4727)
  t361 = extract<63:56>(v5250)
  t362 = extract<55:48>(v5250)
  t363 = extract<47:40>(v5250)
  t364 = extract<39:32>(v5250)
  t365 = extract<31:24>(v5250)
  t366 = extract<23:16>(v5250)
  t367 = extract<15:8>(v5250)
  t368 = (extract<31:0>(v5337) & 0x5773e35)
  t369 = (v5321 - v5314)
  t370 = (extract<31:0>(v5330) + zext<?>(v5354))
  t371 = (v5321 - v5369)
  t372 = (v5360 - (v5344 + zext<?>(v5378)))
  t373 = (v5384 + 0x2bb9f1a)
  t374 = extract<63:56>(v5258)
  t375 = extract<55:48>(v5258)
  t376 = extract<47:40>(v5258)
  t377 = extract<39:32>(v5258)
  t378 = extract<31:24>(v5258)
  t379 = extract<23:16>(v5258)
  t380 = extract<15:8>(v5258)
  t381 = extract<63:56>(v5564)
  t382 = extract<55:48>(v5564)
  t383 = extract<47:40>(v5564)
  t384 = extract<39:32>(v5564)
  t385 = extract<31:24>(v5564)
  t386 = extract<23:16>(v5564)
  t387 = extract<15:8>(v5564)
  t388 = ((((v5629 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3)
  t389 = zext<?>(v5671)
  t390 = extract<63:56>(v5688)
  t391 = extract<55:48>(v5688)
  t392 = extract<47:40>(v5688)
  t393 = extract<39:32>(v5688)
  t394 = extract<31:24>(v5688)
  t395 = extract<23:16>(v5688)
  t396 = extract<15:8>(v5688)
  t397 = extract<63:56>(v5723)
  t398 = extract<55:48>(v5723)
  t399 = extract<47:40>(v5723)
  t400 = extract<39:32>(v5723)
  t401 = extract<31:24>(v5723)
  t402 = extract<23:16>(v5723)
  t403 = extract<15:8>(v5723)
  t404 = extract<63:56>(v5866)
  t405 = extract<55:48>(v5866)
  t406 = extract<47:40>(v5866)
  t407 = extract<39:32>(v5866)
  t408 = extract<31:24>(v5866)
  t409 = extract<23:16>(v5866)
  t410 = extract<15:8>(v5866)
  t411 = extract<63:56>(v5970)
  t412 = extract<55:48>(v5970)
  t413 = extract<47:40>(v5970)
  t414 = extract<39:32>(v5970)
  t415 = extract<31:24>(v5970)
  t416 = extract<23:16>(v5970)
  t417 = extract<15:8>(v5970)
  t418 = extract<63:56>(v6073)
  t419 = extract<55:48>(v6073)
  t420 = extract<47:40>(v6073)
  t421 = extract<39:32>(v6073)
  t422 = extract<31:24>(v6073)
  t423 = extract<23:16>(v6073)
  t424 = extract<15:8>(v6073)
  t425 = extract<63:56>(v6347)
  t426 = extract<55:48>(v6347)
  t427 = extract<47:40>(v6347)
  t428 = extract<39:32>(v6347)
  t429 = extract<31:24>(v6347)
  t430 = extract<23:16>(v6347)
  t431 = extract<15:8>(v6347)
  t432 = extract<63:56>(v6377)
  t433 = extract<55:48>(v6377)
  t434 = extract<47:40>(v6377)
  t435 = extract<39:32>(v6377)
  t436 = extract<31:24>(v6377)
  t437 = extract<23:16>(v6377)
  t438 = extract<15:8>(v6377)
  t439 = extract<7:0>(v6518)
  t440 = (0x2 * extract<7:0>(v6518))
  t441 = (0x3 * extract<7:0>(v6518))
  t442 = (0x4 * extract<7:0>(v6518))
  t443 = (0x5 * extract<7:0>(v6518))
  t444 = (0x6 * extract<7:0>(v6518))
  t445 = (0x7 * extract<7:0>(v6518))
  t446 = (0x8 * extract<7:0>(v6518))
  t447 = (0x9 * extract<7:0>(v6518))
  t448 = (0xa * extract<7:0>(v6518))
  t449 = (0xb * extract<7:0>(v6518))
  t450 = (0xc * extract<7:0>(v6518))
  t451 = (0xd * extract<7:0>(v6518))
  t452 = (0xe * extract<7:0>(v6518))
  t453 = (0xf * extract<7:0>(v6518))
  t454 = (0x10 * extract<7:0>(v6518))
  t455 = (0x11 * extract<7:0>(v6518))
  t456 = (0x12 * extract<7:0>(v6518))
  t457 = (0x13 * extract<7:0>(v6518))
  t458 = (0x14 * extract<7:0>(v6518))
  t459 = (0x15 * extract<7:0>(v6518))
  t460 = (0x16 * extract<7:0>(v6518))
  t461 = (0x17 * extract<7:0>(v6518))
  t462 = (0x18 * extract<7:0>(v6518))
  t463 = (0x19 * extract<7:0>(v6518))
  t464 = (0x1a * extract<7:0>(v6518))
  t465 = (0x1b * extract<7:0>(v6518))
  t466 = (0x1c * extract<7:0>(v6518))
  t467 = (0x1d * extract<7:0>(v6518))
  t468 = (0x1e * extract<7:0>(v6518))
  t469 = (0x1f * extract<7:0>(v6518))
  t470 = (0x20 * extract<7:0>(v6518))
  t471 = (0x21 * extract<7:0>(v6518))
  t472 = (0x22 * extract<7:0>(v6518))
  t473 = (0x23 * extract<7:0>(v6518))
  t474 = (0x24 * extract<7:0>(v6518))
  t475 = (0x25 * extract<7:0>(v6518))
  t476 = (0x26 * extract<7:0>(v6518))
  t477 = (0x27 * extract<7:0>(v6518))
  t478 = (0x28 * extract<7:0>(v6518))
  t479 = (0x29 * extract<7:0>(v6518))
  t480 = (0x2a * extract<7:0>(v6518))
  t481 = (0x2b * extract<7:0>(v6518))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b52ca4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14111629b: mov rbp, rsp
    rbp = v2770;

    // 0x1411162a5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411162ad: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411162b9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1411162c1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14111630f: setb bl
    rbx = t1;

    // 0x141116315: or bl, r15b
    rbx = t1;

    // 0x14111631f: mov rdx, r11
    rdx = v2903;

    // 0x141116325: mov rdi, rdx
    rdi = v2907;

    // 0x14111633c: imul r9, r8
    r9 = v2927;

    // 0x141116355: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14111636a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141116376: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141116382: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141116391: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411163a0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411163ac: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1411163bb: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1411163c7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1411163d6: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1411163de: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141116408: mov r9, rdx
    r9 = v2907;

    // 0x14111641b: imul r10, r8
    r10 = v3149;

    // 0x141116442: mov rsi, rax
    rsi = v3078;

    // 0x141116445: sub rsi, r11
    rsi = t2;

    // 0x141116448: sub rdi, r11
    rdi = t3;

    // 0x14111644b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2867;

    // 0x141116453: lea rax, [rsi + r11]
    rax = v2903;

    // 0x141116457: sub rdi, rsi
    rdi = v3213;

    // 0x141116499: add rdi, r8
    rdi = v3256;

    // 0x1411164cd: sub rdx, r8
    rdx = v3352;

    // 0x1411164e0: add rdi, r8
    rdi = v3378;

    // 0x1411164e7: add rdi, r9
    rdi = v3386;

    // 0x14111651b: mov r15, r10
    r15 = v3221;

    // 0x14111651e: add rsi, rdx
    rsi = v3443;

    // 0x141116539: mov r9, qword ptr [rbp - 0x10]
    r9 = v3013;

    // 0x14111653d: mov rdi, r9
    rdi = v3480;

    // 0x141116540: xor rdi, rdx
    rdi = t4;

    // 0x141116543: imul rdi, rdx
    rdi = t5;

    // 0x141116547: mov rcx, rdi
    rcx = v3491;

    // 0x14111654a: shr rcx, 0x3c
    rcx = t6;

    // 0x14111654e: mov rsi, rdi
    rsi = v3491;

    // 0x141116551: shr rsi, 0x20
    rsi = t7;

    // 0x141116555: shr rsi, cl
    rsi = t8;

    // 0x141116558: xor rsi, rdi
    rsi = t9;

    // 0x141116565: mov r8, r9
    r8 = v3480;

    // 0x141116568: mov r14, r9
    r14 = v3480;

    // 0x14111656b: xor r8, rdi
    r8 = t10;

    // 0x14111656e: imul r8, rdi
    r8 = t11;

    // 0x141116572: mov rcx, r8
    rcx = v3540;

    // 0x141116575: shr rcx, 0x3c
    rcx = t12;

    // 0x141116579: mov r9, r8
    r9 = v3540;

    // 0x14111657c: shr r9, 0x20
    r9 = t13;

    // 0x141116580: shr r9, cl
    r9 = t14;

    // 0x141116583: imul rsi, rdx
    rsi = t15;

    // 0x141116587: xor r9, r8
    r9 = t16;

    // 0x14111658a: imul r9, rdi
    r9 = t17;

    // 0x14111658e: mov r10, r9
    r10 = v3580;

    // 0x14111659b: mov rdi, r14
    rdi = v3531;

    // 0x14111659e: xor rdi, rdx
    rdi = t18;

    // 0x1411165a1: imul rdi, rdx
    rdi = t19;

    // 0x1411165a5: mov rcx, rdi
    rcx = v3597;

    // 0x1411165a8: shr rcx, 0x3c
    rcx = t20;

    // 0x1411165ac: mov r9, rdi
    r9 = v3597;

    // 0x1411165af: shr r9, 0x20
    r9 = t21;

    // 0x1411165b3: shr r9, cl
    r9 = t22;

    // 0x1411165b6: xor r9, rdi
    r9 = t23;

    // 0x1411165b9: imul r9, rdx
    r9 = t24;

    // 0x1411165bd: xor r9, rsi
    r9 = t25;

    // 0x1411165ca: xor r8, r9
    r8 = t26;

    // 0x1411165d7: mov rdi, r14
    rdi = v3531;

    // 0x1411165da: xor rdi, rdx
    rdi = t27;

    // 0x1411165dd: imul rdi, rdx
    rdi = t28;

    // 0x1411165e1: mov rcx, rdi
    rcx = v3664;

    // 0x1411165e4: shr rcx, 0x3c
    rcx = t29;

    // 0x1411165e8: mov r9, rdi
    r9 = v3664;

    // 0x1411165eb: shr r9, 0x20
    r9 = t30;

    // 0x1411165ef: shr r9, cl
    r9 = t31;

    // 0x1411165f2: xor r9, rdi
    r9 = t32;

    // 0x1411165f5: imul r9, rdx
    r9 = t33;

    // 0x1411165f9: xor r9, rsi
    r9 = t34;

    // 0x141116606: xor rcx, r9
    rcx = t35;

    // 0x141116609: xor r10, rsi
    r10 = t36;

    // 0x14111661d: add rdx, r10
    rdx = t37;

    // 0x141116622: or rcx, r8
    rcx = t38;

    // 0x141116625: sete dil
    rdi = t39;

    // 0x141116633: mov r9, r14
    r9 = v3531;

    // 0x141116636: xor r9, r8
    r9 = t40;

    // 0x141116639: imul r9, r8
    r9 = t41;

    // 0x14111663d: mov rcx, r9
    rcx = v3775;

    // 0x141116640: shr rcx, 0x3c
    rcx = t42;

    // 0x141116644: mov r10, r9
    r10 = v3775;

    // 0x141116647: shr r10, 0x20
    r10 = t43;

    // 0x14111664b: shr r10, cl
    r10 = t44;

    // 0x14111664e: xor r10, r9
    r10 = t45;

    // 0x141116651: imul r10, r8
    r10 = t46;

    // 0x141116655: xor r10, rsi
    r10 = t47;

    // 0x14111666a: sete cl
    rcx = t48;

    // 0x14111666d: and ecx, edi
    rcx = t49;

    // 0x14111666f: mov rbx, rcx
    rbx = v3837;

    // 0x141116680: mov r11, qword ptr [rbp - 0x50]
    r11 = v2987;

    // 0x141116684: mov r8, r11
    r8 = v3859;

    // 0x14111668e: mov rcx, r8
    rcx = v3870;

    // 0x141116695: mov rsi, r8
    rsi = v3870;

    // 0x1411166ac: mov r10, r11
    r10 = v3859;

    // 0x1411166b6: mov rcx, r10
    rcx = v3917;

    // 0x1411166bd: mov r8, r10
    r8 = v3917;

    // 0x1411166c4: shr r8, cl
    r8 = v3932;

    // 0x1411166df: mov r9, r11
    r9 = v3859;

    // 0x1411166e9: mov rcx, r9
    rcx = v3979;

    // 0x1411166f0: mov r10, r9
    r10 = v3979;

    // 0x14111672b: mov r9, r11
    r9 = v3859;

    // 0x141116735: mov rcx, r9
    rcx = v4062;

    // 0x14111673c: mov r10, r9
    r10 = v4062;

    // 0x14111675d: imul rdx, rbx
    rdx = t50;

    // 0x141116770: sub rdi, rdx
    rdi = t51;

    // 0x14111678c: mov r9, rcx
    r9 = v4169;

    // 0x14111679d: mov r8, r11
    r8 = v3859;

    // 0x1411167a7: mov rcx, r8
    rcx = v4200;

    // 0x1411167ae: mov r10, r8
    r10 = v4200;

    // 0x1411167c9: add rdi, rdx
    rdi = v4118;

    // 0x1411167cc: mov rax, r10
    rax = v4240;

    // 0x1411167cf: sub rax, rdi
    rax = t52;

    // 0x1411167dc: add r11, rax
    r11 = t53;

    // 0x1411167e9: mov rsi, r14
    rsi = v3531;

    // 0x1411167ec: xor rsi, rdx
    rsi = t54;

    // 0x1411167ef: imul rsi, rdx
    rsi = t55;

    // 0x1411167f3: mov rcx, rsi
    rcx = v4297;

    // 0x1411167f6: shr rcx, 0x3c
    rcx = t56;

    // 0x1411167fa: mov rax, rsi
    rax = v4297;

    // 0x1411167fd: shr rax, 0x20
    rax = t57;

    // 0x141116801: shr rax, cl
    rax = t58;

    // 0x141116808: add r11, rdi
    r11 = v4258;

    // 0x14111680b: xor rax, rsi
    rax = t59;

    // 0x14111680e: imul rax, rdx
    rax = t60;

    // 0x14111681c: mov rdi, r14
    rdi = v3531;

    // 0x14111681f: xor rdi, rdx
    rdi = t61;

    // 0x141116822: imul rdi, rdx
    rdi = t62;

    // 0x141116826: mov rcx, rdi
    rcx = v4360;

    // 0x141116829: shr rcx, 0x3c
    rcx = t63;

    // 0x14111682d: mov rsi, rdi
    rsi = v4360;

    // 0x141116830: shr rsi, 0x20
    rsi = t64;

    // 0x141116834: shr rsi, cl
    rsi = t65;

    // 0x141116837: xor rsi, rdi
    rsi = t66;

    // 0x14111683a: imul rsi, rdx
    rsi = t67;

    // 0x14111683e: xor rsi, rax
    rsi = t68;

    // 0x14111684b: mov r8, r14
    r8 = v3531;

    // 0x14111684e: xor r8, rdi
    r8 = t69;

    // 0x141116851: imul r8, rdi
    r8 = t70;

    // 0x141116855: mov rcx, r8
    rcx = v4418;

    // 0x141116858: shr rcx, 0x3c
    rcx = t71;

    // 0x14111685c: mov rdx, r8
    rdx = v4418;

    // 0x14111685f: shr rdx, 0x20
    rdx = t72;

    // 0x141116863: shr rdx, cl
    rdx = t73;

    // 0x141116870: xor rcx, rsi
    rcx = t74;

    // 0x141116873: mov r9, rcx
    r9 = v4449;

    // 0x14111687a: xor rdx, r8
    rdx = t75;

    // 0x14111687d: imul rdx, rdi
    rdx = t76;

    // 0x141116881: xor rdx, rax
    rdx = t77;

    // 0x14111688e: mov rdi, r14
    rdi = v3531;

    // 0x141116891: xor rdi, rsi
    rdi = t78;

    // 0x141116894: imul rdi, rsi
    rdi = t79;

    // 0x141116898: mov rcx, rdi
    rcx = v4498;

    // 0x14111689b: shr rcx, 0x3c
    rcx = t80;

    // 0x14111689f: mov r8, rdi
    r8 = v4498;

    // 0x1411168a2: shr r8, 0x20
    r8 = t81;

    // 0x1411168a6: shr r8, cl
    r8 = t82;

    // 0x1411168b3: xor rcx, rdx
    rcx = t83;

    // 0x1411168b6: mov rbx, rcx
    rbx = v4529;

    // 0x1411168c0: xor r8, rdi
    r8 = t84;

    // 0x1411168c3: imul r8, rsi
    r8 = t85;

    // 0x1411168c7: xor r8, rax
    r8 = t86;

    // 0x1411168db: xor r12, r8
    r12 = t87;

    // 0x1411168de: mov rdx, r15
    rdx = v3455;

    // 0x1411168f4: sub r10, r11
    r10 = t88;

    // 0x141116902: mov rcx, rbx
    rcx = v4536;

    // 0x141116905: or rcx, r9
    rcx = t89;

    // 0x141116908: or rcx, r12
    rcx = t90;

    // 0x141116910: sete cl
    rcx = t91;

    // 0x141116915: mov rbx, rcx
    rbx = v4656;

    // 0x141116926: mov rsi, r14
    rsi = v3531;

    // 0x141116929: xor rsi, rdx
    rsi = t92;

    // 0x14111692c: imul rsi, rdx
    rsi = t93;

    // 0x141116930: mov rcx, rsi
    rcx = v4687;

    // 0x141116933: shr rcx, 0x3c
    rcx = t94;

    // 0x141116937: mov rdi, rsi
    rdi = v4687;

    // 0x14111693a: shr rdi, 0x20
    rdi = t95;

    // 0x14111693e: shr rdi, cl
    rdi = t96;

    // 0x141116941: xor rdi, rsi
    rdi = t97;

    // 0x141116944: imul rdi, rdx
    rdi = t98;

    // 0x141116948: xor rdi, rax
    rdi = t99;

    // 0x141116952: mov rax, rdi
    rax = v4727;

    // 0x141116955: sub rax, r11
    rax = t100;

    // 0x141116958: sub rax, r10
    rax = v4747;

    // 0x141116965: add r9, rax
    r9 = t101;

    // 0x141116972: mov r8, qword ptr [rbp - 0x58]
    r8 = v3052;

    // 0x141116976: mov rax, r8
    rax = v4775;

    // 0x141116979: xor rax, rsi
    rax = v4773;

    // 0x141116980: mov rcx, rax
    rcx = v4786;

    // 0x141116987: mov rdx, rax
    rdx = v4786;

    // 0x141116994: mov r14, r8
    r14 = v4775;

    // 0x1411169a1: xor r14, r15
    r14 = v4824;

    // 0x1411169a8: mov rcx, r14
    rcx = v4833;

    // 0x1411169af: mov rax, r14
    rax = v4833;

    // 0x1411169c7: mov rsi, r8
    rsi = v4775;

    // 0x1411169d4: xor rsi, r14
    rsi = v4886;

    // 0x1411169db: mov rcx, rsi
    rcx = v4895;

    // 0x1411169e2: mov r15, rsi
    r15 = v4895;

    // 0x141116a17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2848;

    // 0x141116a22: add r14, r11
    r14 = v4330;

    // 0x141116a2f: sub rdx, r14
    rdx = t102;

    // 0x141116a48: mov r13, r8
    r13 = v4775;

    // 0x141116a55: xor r13, rdi
    r13 = v5030;

    // 0x141116a5c: mov rcx, r13
    rcx = v5039;

    // 0x141116a63: mov r15, r13
    r15 = v5039;

    // 0x141116a9c: xor r8, r13
    r8 = v5109;

    // 0x141116aa3: mov rcx, r8
    rcx = v5118;

    // 0x141116aaa: mov rsi, r8
    rsi = v5118;

    // 0x141116ac2: mov rax, rsi
    rax = v5158;

    // 0x141116ac5: sub rax, r11
    rax = t103;

    // 0x141116ac8: sub rax, r10
    rax = v5178;

    // 0x141116acb: sub rax, r9
    rax = v5186;

    // 0x141116ace: sub rax, rdx
    rax = v5194;

    // 0x141116adb: add rcx, rax
    rcx = t104;

    // 0x141116ade: add r14, qword ptr [rbp - 0x70]
    r14 = t105;

    // 0x141116ae2: add r14, rdx
    r14 = v5220;

    // 0x141116aef: add rax, r14
    rax = t106;

    // 0x141116af6: add rax, rcx
    rax = v5238;

    // 0x141116af9: mov r13, rax
    r13 = v5250;

    // 0x141116b0a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3013;

    // 0x141116b0e: and rax, rdi
    rax = t107;

    // 0x141116b11: add rax, rax
    rax = t108;

    // 0x141116b1e: add rcx, rdi
    rcx = t109;

    // 0x141116b21: mov rdx, rcx
    rdx = v5292;

    // 0x141116b24: sub rcx, rax
    rcx = t110;

    // 0x141116b31: mov r9, rdi
    r9 = v5273;

    // 0x141116b34: and r9, r8
    r9 = t111;

    // 0x141116b37: and rdx, r8
    rdx = t112;

    // 0x141116b3a: mov rax, rdi
    rax = v5273;

    // 0x141116b3d: shr rax, 0x22
    rax = t113;

    // 0x141116b41: shr rdi, 0x21
    rdi = t114;

    // 0x141116b45: and edi, 0x5773e35
    rdi = t115;

    // 0x141116b4e: adc eax, 0
    rax = t116;

    // 0x141116b51: and rcx, r8
    rcx = t117;

    // 0x141116b57: sbb eax, edi
    rax = t118;

    // 0x141116b59: add eax, 0x2bb9f1a
    rax = t119;

    // 0x141116b5e: shl rax, 0x22
    rax = t120;

    // 0x141116b62: or rax, rcx
    rax = t121;

    // 0x141116b65: mov r10, qword ptr [rbp - 0x20]
    r10 = v4141;

    // 0x141116b69: or r10, qword ptr [rbp - 0x60]
    r10 = v4169;

    // 0x141116b71: mov r15, qword ptr [rbp - 0x48]
    r15 = v3837;

    // 0x141116b75: or r10, r15
    r10 = v5436;

    // 0x141116b78: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x141116b7f: sub rdi, rax
    rdi = t122;

    // 0x141116b82: mov rcx, rdi
    rcx = v5447;

    // 0x141116b85: imul rcx, r10
    rcx = t123;

    // 0x141116b89: add rax, rcx
    rax = t124;

    // 0x141116b8c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4656;

    // 0x141116b90: or r14, qword ptr [rbp - 0x40]
    r14 = v4619;

    // 0x141116b94: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3065;

    // 0x141116b9b: sub r9, rax
    r9 = t125;

    // 0x141116ba2: mov r8, qword ptr [rbp - 0x68]
    r8 = v3078;

    // 0x141116ba6: sub r8, rax
    r8 = t126;

    // 0x141116ba9: add rax, r9
    rax = v5461;

    // 0x141116bac: sub r8, r9
    r8 = v5494;

    // 0x141116baf: add r9, rcx
    r9 = v5457;

    // 0x141116bb2: mov rcx, rdi
    rcx = v5447;

    // 0x141116bb5: sub rcx, r9
    rcx = t127;

    // 0x141116bb8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4995;

    // 0x141116bc0: add rax, r8
    rax = v5502;

    // 0x141116bc3: sub rcx, r8
    rcx = v5528;

    // 0x141116bc6: mov rsi, rbx
    rsi = v5102;

    // 0x141116bcd: add rcx, rax
    rcx = v5542;

    // 0x141116bd0: or r12, qword ptr [rbp - 0x80]
    r12 = t128;

    // 0x141116bd4: mov rax, qword ptr [rbp - 0x38]
    rax = v2820;

    // 0x141116bda: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3000;

    // 0x141116be1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2974;

    // 0x141116be8: sub r9, r8
    r9 = t129;

    // 0x141116beb: mov rdx, rbx
    rdx = v5102;

    // 0x141116bee: or rdx, rdi
    rdx = v5536;

    // 0x141116bfc: or r12, qword ptr [rbp - 0x88]
    r12 = t130;

    // 0x141116c03: mov r11, qword ptr [rbp - 0x90]
    r11 = v2673;

    // 0x141116c11: setne cl
    rcx = t131;

    // 0x141116c14: or cl, dil
    rcx = t132;

    // 0x141116c17: and cl, al
    rcx = t133;

    // 0x141116c19: movzx eax, cl
    rax = t134;

    // 0x141116c1c: or rax, rdx
    rax = v5673;

    // 0x141116c1f: mov rcx, r9
    rcx = v5587;

    // 0x141116c22: imul rcx, rax
    rcx = t135;

    // 0x141116c26: add rcx, r8
    rcx = t136;

    // 0x141116c2d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2987;

    // 0x141116c31: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3039;

    // 0x141116c38: sub rdi, rcx
    rdi = t137;

    // 0x141116c3b: imul rdi, rax
    rdi = t138;

    // 0x141116c3f: add rdi, rcx
    rdi = t139;

    // 0x141116c49: mov rcx, r11
    rcx = v5631;

    // 0x141116c56: imul r9, r15
    r9 = t140;

    // 0x141116c64: lea r13, [r9 + rdx]
    r13 = t141;

    // 0x141116c6d: sub r9, r13
    r9 = v5746;

    // 0x141116c7a: add r11, r9
    r11 = t142;

    // 0x141116c7d: mov rax, qword ptr [rbp - 0x40]
    rax = v4619;

    // 0x141116c85: sub r9, r11
    r9 = v5758;

    // 0x141116c88: lea r8, [r9 + rdx]
    r8 = t143;

    // 0x141116c8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4656;

    // 0x141116c94: sub r9, r8
    r9 = v5782;

    // 0x141116ca1: add rdi, r9
    rdi = t144;

    // 0x141116ca4: mov r15, qword ptr [rbp - 0x30]
    r15 = v4995;

    // 0x141116cac: or r15, rax
    r15 = v5776;

    // 0x141116cb3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3091;

    // 0x141116cba: sub rax, r12
    rax = v5831;

    // 0x141116cbd: or r15, rbx
    r15 = v5792;

    // 0x141116cc0: or r15, rsi
    r15 = v5558;

    // 0x141116cc3: or r15, r10
    r15 = v5438;

    // 0x141116cc6: imul r15, rax
    r15 = t145;

    // 0x141116cca: add r15, r12
    r15 = v5862;

    // 0x141116ce2: mov rax, qword ptr [rbp - 0xe8]
    rax = v3106;

    // 0x141116ce9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3078;

    // 0x141116ced: sub rax, rdx
    rax = t146;

    // 0x141116cf0: imul r10, rax
    r10 = t147;

    // 0x141116cf4: sub r15, rdx
    r15 = t148;

    // 0x141116cf7: sub r15, r10
    r15 = t149;

    // 0x141116d04: add r12, r15
    r12 = t150;

    // 0x141116d0b: lea r14, [r10 + rdx]
    r14 = t151;

    // 0x141116d0f: sub rax, r10
    rax = t152;

    // 0x141116d12: add r14, r12
    r14 = v5940;

    // 0x141116d15: sub rax, r12
    rax = v5942;

    // 0x141116d1d: add rax, r14
    rax = v5950;

    // 0x141116d20: mov r12, rcx
    r12 = v5742;

    // 0x141116d2a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2792;

    // 0x141116d2e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3720;

    // 0x141116d35: add rax, r15
    rax = t153;

    // 0x141116d42: mov r10, rdx
    r10 = v6003;

    // 0x141116d45: sub r10, rax
    r10 = t154;

    // 0x141116d4d: add r10, rax
    r10 = v5995;

    // 0x141116d5a: sub r14, r10
    r14 = t155;

    // 0x141116d61: add r14, r10
    r14 = v6019;

    // 0x141116d64: sub rdx, r14
    rdx = t156;

    // 0x141116d71: add r10, r14
    r10 = t157;

    // 0x141116d74: mov rcx, rsi
    rcx = v5558;

    // 0x141116d7b: add r10, rdx
    r10 = v6059;

    // 0x141116d9c: mov rax, qword ptr [rbp - 0x98]
    rax = v4727;

    // 0x141116da3: sub rax, rdx
    rax = v6106;

    // 0x141116db0: add r10, rax
    r10 = t158;

    // 0x141116db7: mov rax, qword ptr [rbp - 0x78]
    rax = v5158;

    // 0x141116dbb: sub rax, rdx
    rax = v6130;

    // 0x141116dbe: sub rax, r10
    rax = v6132;

    // 0x141116dce: add rdx, r15
    rdx = v5991;

    // 0x141116dd1: add rdx, r10
    rdx = v6158;

    // 0x141116de5: add rsi, rbx
    rsi = v6176;

    // 0x141116dfa: imul rdx, qword ptr [rbp - 0x48]
    rdx = t159;

    // 0x141116dff: sub r9, rdi
    r9 = v5798;

    // 0x141116e0c: add r9, rax
    r9 = t160;

    // 0x141116e13: add rdx, qword ptr [rbp - 0xd8]
    rdx = t161;

    // 0x141116e1a: add rdx, r13
    rdx = v6235;

    // 0x141116e1d: add rdx, r11
    rdx = v6243;

    // 0x141116e20: add rdx, r8
    rdx = v6251;

    // 0x141116e23: add rdx, rdi
    rdx = v6259;

    // 0x141116e26: add rdx, r9
    rdx = v6267;

    // 0x141116e33: add rax, rdx
    rax = t162;

    // 0x141116e36: add rax, qword ptr [rbp - 0x28]
    rax = t163;

    // 0x141116e41: pop rbp
    rbp = v2057;

    // 0x1404989d4: mov rsp, r12
    rsp = v5978;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5564;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5688;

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
    r9 = v5723;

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
    rbp = v5866;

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
    rdx = v5970;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025cbc: mov rax, rcx
    rax = v6327;

    // 0x140025cbf: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025cc9: mov r9, rcx
    r9 = v6327;

    // 0x140025ccc: imul r9, r8
    r9 = t164;

    // 0x140025cd0: mov r10, r9
    r10 = v6443;

    // 0x140025cd3: shr r10, 0x20
    r10 = t165;

    // 0x140025cd7: mov rcx, r9
    rcx = v6443;

    // 0x140025cda: shr rcx, 0x3c
    rcx = t166;

    // 0x140025cde: shr r10, cl
    r10 = t167;

    // 0x140025ce1: xor r10, r9
    r10 = t168;

    // 0x140025ce4: imul r10, r8
    r10 = t169;

    // 0x140025ce8: xor r10, rax
    r10 = t170;

    // 0x140025ceb: mov bl, byte ptr [rdx + 8]
    rbx = t171;

    // 0x140025cee: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140025d01: imul rdx, r10
    rdx = t172;

    // 0x140025d0f: xor rcx, rax
    rcx = t173;

    // 0x140025d12: xor rcx, rdx
    rcx = t174;

    // 0x140025d1f: imul rax, r10
    rax = t175;

    // 0x140025d2a: sub rdx, rax
    rdx = t176;

    // 0x140025d2d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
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
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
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
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x14040ed5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b52cb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b52cc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111629a: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411162a9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe3;
    *(uint8_t*)0x7fff001fedc6 = 0xca;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x50;
    *(uint8_t*)0x7fff001fedc3 = 0x1e;
    *(uint8_t*)0x7fff001fedc2 = 0xfb;
    *(uint8_t*)0x7fff001fedc1 = 0x9b;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1411162b2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t261;
    *(uint8_t*)0x7fff001fed6e = t262;
    *(uint8_t*)0x7fff001fed6d = t263;
    *(uint8_t*)0x7fff001fed6c = t264;
    *(uint8_t*)0x7fff001fed6b = t265;
    *(uint8_t*)0x7fff001fed6a = t266;
    *(uint8_t*)0x7fff001fed69 = t267;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1411162e3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9dc6b161a7597540;

    // 0x1411162f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe51a441153367638;

    // 0x1411162fe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x14111630c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe51a441153367637;

    // 0x141116312: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14111635a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t268;
    *(uint8_t*)0x7fff001fed76 = t269;
    *(uint8_t*)0x7fff001fed75 = t270;
    *(uint8_t*)0x7fff001fed74 = t271;
    *(uint8_t*)0x7fff001fed73 = t272;
    *(uint8_t*)0x7fff001fed72 = t273;
    *(uint8_t*)0x7fff001fed71 = t274;
    *(uint64_t*)0x7fff001fed70 = v2974;

    // 0x141116366: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x14111636f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t275;
    *(uint8_t*)0x7fff001fed7e = t276;
    *(uint8_t*)0x7fff001fed7d = t277;
    *(uint8_t*)0x7fff001fed7c = t278;
    *(uint8_t*)0x7fff001fed7b = t279;
    *(uint8_t*)0x7fff001fed7a = t280;
    *(uint8_t*)0x7fff001fed79 = t281;
    *(uint64_t*)0x7fff001fed78 = v3000;

    // 0x14111637e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x14111638a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3026;

    // 0x141116399: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v3039;

    // 0x1411163a8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x1411163b4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t296;
    *(uint8_t*)0x7fff001fed8e = t297;
    *(uint8_t*)0x7fff001fed8d = t298;
    *(uint8_t*)0x7fff001fed8c = t299;
    *(uint8_t*)0x7fff001fed8b = t300;
    *(uint8_t*)0x7fff001fed8a = t301;
    *(uint8_t*)0x7fff001fed89 = t302;
    *(uint64_t*)0x7fff001fed88 = v3065;

    // 0x1411163c3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t303;
    *(uint8_t*)0x7fff001fedce = t304;
    *(uint8_t*)0x7fff001fedcd = t305;
    *(uint8_t*)0x7fff001fedcc = t306;
    *(uint8_t*)0x7fff001fedcb = t307;
    *(uint8_t*)0x7fff001fedca = t308;
    *(uint8_t*)0x7fff001fedc9 = t309;
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x1411163cf: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x1411163e6: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v3106;

    // 0x14111643e: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001fed43 = 0xa5;
    *(uint8_t*)0x7fff001fed42 = 0x96;
    *(uint8_t*)0x7fff001fed41 = 0xec;
    *(uint8_t*)0x7fff001fed40 = 0xef;
    *(uint32_t*)0x7fff001fed40 = 0xa596ecef;

    // 0x14111645a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x14111647f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfcf7dc1dbf2b73e6;

    // 0x14111652b: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v3457;

    // 0x14111660c: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t324;
    *(uint8_t*)0x7fff001fed86 = t325;
    *(uint8_t*)0x7fff001fed85 = t326;
    *(uint8_t*)0x7fff001fed84 = t327;
    *(uint8_t*)0x7fff001fed83 = t328;
    *(uint8_t*)0x7fff001fed82 = t329;
    *(uint8_t*)0x7fff001fed81 = t330;
    *(uint64_t*)0x7fff001fed80 = v3720;

    // 0x141116662: cmp r10, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x14111666d: and ecx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x141116672: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t333;
    *(uint8_t*)0x7fff001fedee = t334;
    *(uint8_t*)0x7fff001feded = t335;
    *(uint8_t*)0x7fff001fedec = t336;
    *(uint8_t*)0x7fff001fedeb = t337;
    *(uint8_t*)0x7fff001fedea = t338;
    *(uint8_t*)0x7fff001fede9 = t339;
    *(uint64_t*)0x7fff001fede8 = v3837;

    // 0x141116777: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4141;

    // 0x14111678f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4169;

    // 0x1411167c2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x68;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0xc2;
    *(uint8_t*)0x7fff001fed92 = 0x65;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v4240;

    // 0x141116876: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t340;
    *(uint8_t*)0x7fff001fedb6 = t341;
    *(uint8_t*)0x7fff001fedb5 = t342;
    *(uint8_t*)0x7fff001fedb4 = t343;
    *(uint8_t*)0x7fff001fedb3 = t344;
    *(uint8_t*)0x7fff001fedb2 = t345;
    *(uint8_t*)0x7fff001fedb1 = t346;
    *(uint64_t*)0x7fff001fedb0 = v4449;

    // 0x1411168b9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t347;
    *(uint8_t*)0x7fff001fedae = t348;
    *(uint8_t*)0x7fff001fedad = t349;
    *(uint8_t*)0x7fff001fedac = t350;
    *(uint8_t*)0x7fff001fedab = t351;
    *(uint8_t*)0x7fff001fedaa = t352;
    *(uint8_t*)0x7fff001feda9 = t353;
    *(uint64_t*)0x7fff001feda8 = v4529;

    // 0x1411168ca: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1411168e6: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0xb2;
    *(uint8_t*)0x7fff001fedfd = 0xd5;
    *(uint8_t*)0x7fff001fedfc = 0x7a;
    *(uint8_t*)0x7fff001fedfb = 0xe5;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0xa1;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x1411168fa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4619;

    // 0x141116918: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4656;

    // 0x14111694b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v4727;

    // 0x141116a36: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4995;

    // 0x141116a81: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x28f74bb53c92af97;

    // 0x141116abe: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x65;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0x23;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0xe9;
    *(uint8_t*)0x7fff001fedba = 0xd7;
    *(uint8_t*)0x7fff001fedb9 = 0x26;
    *(uint64_t*)0x7fff001fedb8 = v5158;

    // 0x141116afc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v5250;

    // 0x141116b45: and edi, 0x5773e35
    *(bytes<0>*)<sym> = t368;

    // 0x141116b4b: cmp rdx, r9
    *(bytes<0>*)<sym> = t369;

    // 0x141116b4e: adc eax, 0
    *(bytes<0>*)<sym> = t370;

    // 0x141116b54: cmp rdx, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x141116b57: sbb eax, edi
    *(bytes<0>*)<sym> = t372;

    // 0x141116b59: add eax, 0x2bb9f1a
    *(bytes<0>*)<sym> = t373;

    // 0x141116b6d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5418;

    // 0x141116bf1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5597;

    // 0x141116c0a: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v5258;

    // 0x141116c0d: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v5564;

    // 0x141116c19: movzx eax, cl
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x141116c29: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v5688;

    // 0x141116c42: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v5723;

    // 0x141116ccd: mov qword ptr [rcx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
    *(uint64_t*)0x7fff001fef60 = v5866;

    // 0x141116d23: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v5970;

    // 0x141116d7e: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v6073;

    // 0x141116de8: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x4d;
    *(uint8_t*)0x7fff001fefe6 = 0x96;
    *(uint8_t*)0x7fff001fefe5 = 0x77;
    *(uint8_t*)0x7fff001fefe4 = 0x77;
    *(uint8_t*)0x7fff001fefe3 = 0x2d;
    *(uint8_t*)0x7fff001fefe2 = 0xe6;
    *(uint8_t*)0x7fff001fefe1 = 0x77;
    *(uint64_t*)0x7fff001fefe0 = v6188;

    // 0x1404989d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1404989dc;

    // 0x1404989e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404989e8;

    // 0x140025cb6: push rsi
    *(uint8_t*)0x7fff001feff7 = t425;
    *(uint8_t*)0x7fff001feff6 = t426;
    *(uint8_t*)0x7fff001feff5 = t427;
    *(uint8_t*)0x7fff001feff4 = t428;
    *(uint8_t*)0x7fff001feff3 = t429;
    *(uint8_t*)0x7fff001feff2 = t430;
    *(uint8_t*)0x7fff001feff1 = t431;
    *(uint64_t*)0x7fff001feff0 = v6347;

    // 0x140025cb7: push rbx
    *(uint8_t*)0x7fff001fefef = t432;
    *(uint8_t*)0x7fff001fefee = t433;
    *(uint8_t*)0x7fff001fefed = t434;
    *(uint8_t*)0x7fff001fefec = t435;
    *(uint8_t*)0x7fff001fefeb = t436;
    *(uint8_t*)0x7fff001fefea = t437;
    *(uint8_t*)0x7fff001fefe9 = t438;
    *(uint64_t*)0x7fff001fefe8 = v6377;

    // 0x140025d2d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x5d;
    *(uint64_t*)0x7fff001fefb8 = 0x140025d2f;

    // 0xec6eba895e86c840: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t439;
    *(uint8_t*)0x6e002bbe4c53370c = t439;

    // 0xec6eba895e86c842: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t440;
    *(uint8_t*)0x6e002bbe4c53370c = t440;

    // 0xec6eba895e86c844: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t441;
    *(uint8_t*)0x6e002bbe4c53370c = t441;

    // 0xec6eba895e86c846: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t442;
    *(uint8_t*)0x6e002bbe4c53370c = t442;

    // 0xec6eba895e86c848: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t443;
    *(uint8_t*)0x6e002bbe4c53370c = t443;

    // 0xec6eba895e86c84a: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t444;
    *(uint8_t*)0x6e002bbe4c53370c = t444;

    // 0xec6eba895e86c84c: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t445;
    *(uint8_t*)0x6e002bbe4c53370c = t445;

    // 0xec6eba895e86c84e: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t446;
    *(uint8_t*)0x6e002bbe4c53370c = t446;

    // 0xec6eba895e86c850: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t447;
    *(uint8_t*)0x6e002bbe4c53370c = t447;

    // 0xec6eba895e86c852: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t448;
    *(uint8_t*)0x6e002bbe4c53370c = t448;

    // 0xec6eba895e86c854: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t449;
    *(uint8_t*)0x6e002bbe4c53370c = t449;

    // 0xec6eba895e86c856: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t450;
    *(uint8_t*)0x6e002bbe4c53370c = t450;

    // 0xec6eba895e86c858: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t451;
    *(uint8_t*)0x6e002bbe4c53370c = t451;

    // 0xec6eba895e86c85a: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t452;
    *(uint8_t*)0x6e002bbe4c53370c = t452;

    // 0xec6eba895e86c85c: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t453;
    *(uint8_t*)0x6e002bbe4c53370c = t453;

    // 0xec6eba895e86c85e: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t454;
    *(uint8_t*)0x6e002bbe4c53370c = t454;

    // 0xec6eba895e86c860: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t455;
    *(uint8_t*)0x6e002bbe4c53370c = t455;

    // 0xec6eba895e86c862: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t456;
    *(uint8_t*)0x6e002bbe4c53370c = t456;

    // 0xec6eba895e86c864: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t457;
    *(uint8_t*)0x6e002bbe4c53370c = t457;

    // 0xec6eba895e86c866: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t458;
    *(uint8_t*)0x6e002bbe4c53370c = t458;

    // 0xec6eba895e86c868: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t459;
    *(uint8_t*)0x6e002bbe4c53370c = t459;

    // 0xec6eba895e86c86a: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t460;
    *(uint8_t*)0x6e002bbe4c53370c = t460;

    // 0xec6eba895e86c86c: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t461;
    *(uint8_t*)0x6e002bbe4c53370c = t461;

    // 0xec6eba895e86c86e: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t462;
    *(uint8_t*)0x6e002bbe4c53370c = t462;

    // 0xec6eba895e86c870: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t463;
    *(uint8_t*)0x6e002bbe4c53370c = t463;

    // 0xec6eba895e86c872: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t464;
    *(uint8_t*)0x6e002bbe4c53370c = t464;

    // 0xec6eba895e86c874: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t465;
    *(uint8_t*)0x6e002bbe4c53370c = t465;

    // 0xec6eba895e86c876: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t466;
    *(uint8_t*)0x6e002bbe4c53370c = t466;

    // 0xec6eba895e86c878: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t467;
    *(uint8_t*)0x6e002bbe4c53370c = t467;

    // 0xec6eba895e86c87a: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t468;
    *(uint8_t*)0x6e002bbe4c53370c = t468;

    // 0xec6eba895e86c87c: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t469;
    *(uint8_t*)0x6e002bbe4c53370c = t469;

    // 0xec6eba895e86c87e: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t470;
    *(uint8_t*)0x6e002bbe4c53370c = t470;

    // 0xec6eba895e86c880: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t471;
    *(uint8_t*)0x6e002bbe4c53370c = t471;

    // 0xec6eba895e86c882: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t472;
    *(uint8_t*)0x6e002bbe4c53370c = t472;

    // 0xec6eba895e86c884: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t473;
    *(uint8_t*)0x6e002bbe4c53370c = t473;

    // 0xec6eba895e86c886: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t474;
    *(uint8_t*)0x6e002bbe4c53370c = t474;

    // 0xec6eba895e86c888: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t475;
    *(uint8_t*)0x6e002bbe4c53370c = t475;

    // 0xec6eba895e86c88a: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t476;
    *(uint8_t*)0x6e002bbe4c53370c = t476;

    // 0xec6eba895e86c88c: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t477;
    *(uint8_t*)0x6e002bbe4c53370c = t477;

    // 0xec6eba895e86c88e: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t478;
    *(uint8_t*)0x6e002bbe4c53370c = t478;

    // 0xec6eba895e86c890: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t479;
    *(uint8_t*)0x6e002bbe4c53370c = t479;

    // 0xec6eba895e86c892: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t480;
    *(uint8_t*)0x6e002bbe4c53370c = t480;

    // 0xec6eba895e86c894: add byte ptr [rax], al
    *(uint8_t*)0x6e002bbe4c53370c = t481;
    *(uint8_t*)0x6e002bbe4c53370c = t481;
```
