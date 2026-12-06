# Devirtualized pseudocode — chain driver_1403dc00c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dc00c` |
| seed | `0x66ac44761de2bec3` |
| insns_emulated | `3550` |
| expected_insns | `958` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb15fc12df076880e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 6402 |
| stmts after lifting | 2316 |
| constant-only writes before fold | 1167 |
| constant-only writes after fold  | 1167 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xb15fc12df076744a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb15fc12df0768810
```

## CSE common sub-expressions

```
    t1 = (v3042 ^ v3040)
    t2 = (v3044 * v3040)
    t3 = (v3055 >> 0x3c)
    t4 = (v3064 >> 0x20)
    t5 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
    t6 = (v3082 ^ v3080)
    t7 = (v3084 * v3080)
    t8 = (v3095 >> 0x3c)
    t9 = (v3104 >> 0x20)
   t10 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t11 = (v3073 ^ v3051)
   t12 = (v3120 * v3040)
   t13 = (v3113 ^ v3091)
   t14 = (v3131 * v3080)
   t15 = (v3138 ^ v3127)
   t16 = (v3149 ^ v3142)
   t17 = (v3186 ^ v3171)
   t18 = (v3188 * v3171)
   t19 = (v3199 >> 0x3c)
   t20 = (v3208 >> 0x20)
   t21 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t22 = (v3217 ^ v3195)
   t23 = (v3224 * v3171)
   t24 = (v3231 ^ v3127)
   t25 = (v3253 ^ v3235)
   t26 = (v3255 | v3158)
   t27 = concat(0x0, ((v3285 == 1) ? 0x1 : 0x0))
   t28 = (v3173 ^ v3289)
   t29 = (v3291 * v3289)
   t30 = (v3302 >> 0x3c)
   t31 = (v3311 >> 0x20)
   t32 = (v3313 >> (zext<64>(extract<7:0>(v3304)) & 0x3f))
   t33 = (v3320 ^ v3298)
   t34 = (v3327 * v3289)
   t35 = (v3334 ^ v3127)
   t36 = (v3345 ^ v3338)
   t37 = concat(0x0, ((v3352 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3369)
   t39 = (v3394 ^ v3392)
   t40 = (v3398 * v3392)
   t41 = (v3409 >> 0x3c)
   t42 = (v3418 >> 0x20)
   t43 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t44 = (v3427 ^ v3405)
   t45 = (v3443 ^ v3441)
   t46 = (v3445 * v3441)
   t47 = (v3456 >> 0x3c)
   t48 = (v3465 >> 0x20)
   t49 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t50 = (v3434 * v3392)
   t51 = (v3474 ^ v3452)
   t52 = (v3485 * v3441)
   t53 = (v3481 ^ v3492)
   t54 = (v3505 ^ v3503)
   t55 = (v3518 * v3503)
   t56 = (v3529 >> 0x3c)
   t57 = (v3538 >> 0x20)
   t58 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t59 = (v3554 ^ v3496)
   t60 = (v3547 ^ v3525)
   t61 = (v3563 * v3503)
   t62 = (v3570 ^ v3492)
   t63 = (v3592 ^ v3574)
   t64 = (v3594 | v3556)
   t65 = (v3610 ^ v3608)
   t66 = (v3612 * v3608)
   t67 = (v3623 >> 0x3c)
   t68 = (v3632 >> 0x20)
   t69 = (v3634 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t70 = (v3641 ^ v3619)
   t71 = (v3648 * v3608)
   t72 = (v3655 ^ v3492)
   t73 = (v3666 ^ v3659)
   t74 = (v3668 | v3601)
   t75 = concat(0x0, ((v3720 == 1) ? 0x1 : 0x0))
   t76 = (v3739 ^ v3737)
   t77 = (v3743 * v3737)
   t78 = (v3754 >> 0x3c)
   t79 = (v3763 >> 0x20)
   t80 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t81 = (v3772 ^ v3750)
   t82 = (v3788 ^ v3786)
   t83 = (v3790 * v3786)
   t84 = (v3801 >> 0x3c)
   t85 = (v3810 >> 0x20)
   t86 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t87 = (v3779 * v3737)
   t88 = (v3819 ^ v3797)
   t89 = (v3830 * v3786)
   t90 = (v3826 ^ v3837)
   t91 = (v3850 ^ v3848)
   t92 = (v3865 * v3848)
   t93 = (v3876 >> 0x3c)
   t94 = (v3885 >> 0x20)
   t95 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t96 = (v3901 ^ v3841)
   t97 = (v3894 ^ v3872)
   t98 = (v3910 * v3848)
   t99 = (v3917 ^ v3837)
  t100 = (v3928 ^ v3921)
  t101 = zext<?>(v3937)
  t102 = (v3930 | v3903)
  t103 = concat(extract<63:8>(v3872), ((v3972 == 1) ? 0x1 : 0x0))
  t104 = (v3978 ^ v3976)
  t105 = (v3980 * v3976)
  t106 = (v3991 >> 0x3c)
  t107 = (v4000 >> 0x20)
  t108 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
  t109 = (v4009 ^ v3987)
  t110 = (v4016 * v3976)
  t111 = concat(extract<63:8>(v3872), (((v3972 == 1) ? 0x1 : 0x0) & 0x1))
  t112 = (v4023 ^ v3837)
  t113 = concat(0x0, ((v4056 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4398)
  t115 = zext<?>(v4403)
  t116 = (v4446 | v4433)
  t117 = (v4466 | v3690)
  t118 = (v4468 | v4404)
  t119 = (v4486 | v4448)
  t120 = (v4549 * v4542)
  t121 = (v4555 + v4551)
  t122 = (v4567 * v4542)
  t123 = (v4573 + v4569)
  t124 = (v4637 | v3151)
  t125 = (v4639 | v3255)
  t126 = concat(0x0, ((v4699 == 0) ? 0x1 : 0x0))
  t127 = (v4710 | v4701)
  t128 = (v4717 | v4404)
  t129 = (v4731 | v4724)
  t130 = (v4747 * v4740)
  t131 = (v4755 * v4753)
  t132 = extract<127:64>((zext<?>(v4755) * 0xd952e11b21e94fc4))
  t133 = (v4764 + v4749)
  t134 = (v4774 * v4740)
  t135 = (v4782 * v4780)
  t136 = extract<127:64>((zext<?>(v4782) * 0x2ccecb420b390b6c))
  t137 = (v4785 + v4776)
  t138 = (v4784 + v4797)
  t139 = ((v4820 + v4789) + zext<?>(v4801))
  t140 = (v4841 + v4762)
  t141 = ((v4864 + v4766) + zext<?>(v4845))
  t142 = (v5544 ^ v5542)
  t143 = (v5546 * v5542)
  t144 = (v5557 >> 0x3c)
  t145 = (v5566 >> 0x20)
  t146 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t147 = (v5575 ^ v5553)
  t148 = (v5595 * v5542)
  t149 = (v5612 ^ v5608)
  t150 = (v5614 * v5608)
  t151 = (v5625 >> 0x3c)
  t152 = (v5634 >> 0x20)
  t153 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t154 = (v5606 ^ v3127)
  t155 = (v5643 ^ v5621)
  t156 = (v5668 * v5608)
  t157 = (v5675 ^ v3492)
  t158 = (v5686 + v5650)
  t159 = (v5688 * v3370)
  t160 = (v5700 - v5696)
  t161 = (v5710 + v5696)
  t162 = (v5679 - v5714)
  t163 = (v5730 + v5722)
  t164 = (v5732 * v4738)
  t165 = (v5753 + v5714)
  t166 = (v5767 ^ v5765)
  t167 = (v5769 * v5765)
  t168 = (v5780 >> 0x3c)
  t169 = (v5789 >> 0x20)
  t170 = (v5791 >> (zext<64>(extract<7:0>(v5782)) & 0x3f))
  t171 = (v5798 ^ v5776)
  t172 = (v5805 * v5765)
  t173 = (v5812 ^ v3837)
  t174 = (v5872 - v5757)
  t175 = (v5888 - v5757)
  t176 = (v5890 - v5884)
  t177 = (v5610 - v5435)
  t178 = (v5929 * v5908)
  t179 = -(v5435)
  t180 = (v5977 * v5435)
  t181 = (v5999 * v5435)
  t182 = (v6016 * v5906)
  t183 = (v5936 + v5906)
  t184 = (v5906 - v6048)
  t185 = (v6058 + v6048)
  t186 = (v6119 + v5898)
  t187 = (v6121 * v4404)
  t188 = (v5884 + v6147)
  t189 = (v6151 + v5757)
  t190 = (v6161 - v5757)
  t191 = (v6163 - v5884)
  t192 = (v6171 - v6147)
  t193 = (v6187 - v6153)
  t194 = (v6209 + v6201)
  t195 = (v6153 + v6219)
  t196 = (v6237 + v6229)
  t197 = (v5942 - v5936)
  t198 = (v6278 - v5936)
  t199 = (v6046 + v6290)
  t200 = (v6280 - v6290)
  t201 = (v6332 | v6334)
  t202 = (v6435 + v5650)
  t203 = (v6437 * v6455)
  t204 = (v6463 - v6457)
  t205 = (v6447 + v6471)
  t206 = (v6489 + v6457)
  t207 = (v5816 - v6493)
  t208 = (v6509 + v6501)
  t209 = (v6521 * v6455)
  t210 = (v6529 + v6525)
  t211 = (v6525 - v6539)
  t212 = (v6562 + v6554)
  t213 = (v6564 * v6334)
  t214 = (v6554 - v6572)
  t215 = (v6595 + v6587)
  t216 = (v6433 * v6622)
  t217 = (v6648 | v6655)
  t218 = (v6655 | v6622)
  t219 = (v6519 * v6622)
  t220 = (v6686 * v6688)
  t221 = (v6587 - v6609)
  t222 = (v6688 + v6694)
  t223 = (v6702 * v6622)
  t224 = (v6741 * v6734)
  t225 = (v6743 + v6294)
  t226 = -(v6853)
  t227 = (v6855 - v6863)
  t228 = (v6873 - v6863)
  t229 = (v6889 + v6853)
  t230 = (v6976 - v6978)
  t231 = (v6988 + v6980)
  t232 = (v6998 * v6990)
  t233 = (v7005 + v7011)
  t234 = (v7060 - v7052)
  t235 = (v6664 * v7062)
  t236 = (v7082 - v7070)
  t237 = (v7098 + v7090)
  t238 = (v7052 + v7070)
  t239 = (v7114 - v7070)
  t240 = (v7158 + v7150)
  t241 = (v7246 * v7244)
  t242 = (v7248 + v5984)
  t243 = (v7244 * v7262)
  t244 = (v7264 + v6031)
  t245 = (v7276 * v7278)
  t246 = (v7284 * v7278)
  t247 = (v7280 + v7268)
  t248 = (v7286 + v7268)
  t249 = (v6140 - v6493)
  t250 = (v6493 + v7410)
  t251 = (v7402 - v7410)
  t252 = (v7422 - v7412)
  t253 = (v7444 + v7436)
  t254 = (v7412 + v7454)
  t255 = (v7472 + v7464)
  t256 = (v6694 - v7534)
  t257 = (v7544 + v7536)
  t258 = (v7566 + v7558)
  t259 = (v6690 + v7076)
  t260 = (v7580 + v6539)
  t261 = (v7588 + v6572)
  t262 = (v7596 + v6605)
  t263 = (v7604 + v7534)
  t264 = (v7636 + v7628)
  t265 = (v7638 + v6251)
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
  t350 = extract<63:56>(v3151)
  t351 = extract<55:48>(v3151)
  t352 = extract<47:40>(v3151)
  t353 = extract<39:32>(v3151)
  t354 = extract<31:24>(v3151)
  t355 = extract<23:16>(v3151)
  t356 = extract<15:8>(v3151)
  t357 = extract<63:56>(v2831)
  t358 = extract<55:48>(v2831)
  t359 = extract<47:40>(v2831)
  t360 = extract<39:32>(v2831)
  t361 = extract<31:24>(v2831)
  t362 = extract<23:16>(v2831)
  t363 = extract<15:8>(v2831)
  t364 = extract<63:56>(v3127)
  t365 = extract<55:48>(v3127)
  t366 = extract<47:40>(v3127)
  t367 = extract<39:32>(v3127)
  t368 = extract<31:24>(v3127)
  t369 = extract<23:16>(v3127)
  t370 = extract<15:8>(v3127)
  t371 = extract<63:56>(v3255)
  t372 = extract<55:48>(v3255)
  t373 = extract<47:40>(v3255)
  t374 = extract<39:32>(v3255)
  t375 = extract<31:24>(v3255)
  t376 = extract<23:16>(v3255)
  t377 = extract<15:8>(v3255)
  t378 = extract<63:56>(v3347)
  t379 = extract<55:48>(v3347)
  t380 = extract<47:40>(v3347)
  t381 = extract<39:32>(v3347)
  t382 = extract<31:24>(v3347)
  t383 = extract<23:16>(v3347)
  t384 = extract<15:8>(v3347)
  t385 = (extract<31:0>(v3367) & extract<31:0>(v3287))
  t386 = extract<63:56>(v3370)
  t387 = extract<55:48>(v3370)
  t388 = extract<47:40>(v3370)
  t389 = extract<39:32>(v3370)
  t390 = extract<31:24>(v3369)
  t391 = extract<23:16>(v3369)
  t392 = extract<15:8>(v3369)
  t393 = extract<63:56>(v3396)
  t394 = extract<55:48>(v3396)
  t395 = extract<47:40>(v3396)
  t396 = extract<39:32>(v3396)
  t397 = extract<31:24>(v3396)
  t398 = extract<23:16>(v3396)
  t399 = extract<15:8>(v3396)
  t400 = extract<63:56>(v3492)
  t401 = extract<55:48>(v3492)
  t402 = extract<47:40>(v3492)
  t403 = extract<39:32>(v3492)
  t404 = extract<31:24>(v3492)
  t405 = extract<23:16>(v3492)
  t406 = extract<15:8>(v3492)
  t407 = extract<63:56>(v3741)
  t408 = extract<55:48>(v3741)
  t409 = extract<47:40>(v3741)
  t410 = extract<39:32>(v3741)
  t411 = extract<31:24>(v3741)
  t412 = extract<23:16>(v3741)
  t413 = extract<15:8>(v3741)
  t414 = (extract<31:0>(v3722) & 0x1)
  t415 = (v4034 - v4041)
  t416 = (((v3972 == 1) ? 0x1 : 0x0) & 0x1)
  t417 = zext<?>(v4397)
  t418 = (extract<31:0>(v4401) & v4398)
  t419 = extract<63:56>(v4448)
  t420 = extract<55:48>(v4448)
  t421 = extract<47:40>(v4448)
  t422 = extract<39:32>(v4448)
  t423 = extract<31:24>(v4448)
  t424 = extract<23:16>(v4448)
  t425 = extract<15:8>(v4448)
  t426 = extract<63:56>(v4468)
  t427 = extract<55:48>(v4468)
  t428 = extract<47:40>(v4468)
  t429 = extract<39:32>(v4468)
  t430 = extract<31:24>(v4468)
  t431 = extract<23:16>(v4468)
  t432 = extract<15:8>(v4468)
  t433 = extract<63:56>(v4404)
  t434 = extract<55:48>(v4404)
  t435 = extract<47:40>(v4404)
  t436 = extract<39:32>(v4404)
  t437 = extract<31:24>(v4403)
  t438 = extract<23:16>(v4403)
  t439 = extract<15:8>(v4403)
  t440 = extract<63:56>(v4504)
  t441 = extract<55:48>(v4504)
  t442 = extract<47:40>(v4504)
  t443 = extract<39:32>(v4504)
  t444 = extract<31:24>(v4504)
  t445 = extract<23:16>(v4504)
  t446 = extract<15:8>(v4504)
  t447 = extract<63:56>(v4799)
  t448 = extract<55:48>(v4799)
  t449 = extract<47:40>(v4799)
  t450 = extract<39:32>(v4799)
  t451 = extract<31:24>(v4799)
  t452 = extract<23:16>(v4799)
  t453 = extract<15:8>(v4799)
  t454 = extract<63:56>(v4822)
  t455 = extract<55:48>(v4822)
  t456 = extract<47:40>(v4822)
  t457 = extract<39:32>(v4822)
  t458 = extract<31:24>(v4822)
  t459 = extract<23:16>(v4822)
  t460 = extract<15:8>(v4822)
  t461 = extract<63:56>(v4843)
  t462 = extract<55:48>(v4843)
  t463 = extract<47:40>(v4843)
  t464 = extract<39:32>(v4843)
  t465 = extract<31:24>(v4843)
  t466 = extract<23:16>(v4843)
  t467 = extract<15:8>(v4843)
  t468 = extract<63:56>(v4866)
  t469 = extract<55:48>(v4866)
  t470 = extract<47:40>(v4866)
  t471 = extract<39:32>(v4866)
  t472 = extract<31:24>(v4866)
  t473 = extract<23:16>(v4866)
  t474 = extract<15:8>(v4866)
  t475 = extract<63:56>(v5409)
  t476 = extract<55:48>(v5409)
  t477 = extract<47:40>(v5409)
  t478 = extract<39:32>(v5409)
  t479 = extract<31:24>(v5409)
  t480 = extract<23:16>(v5409)
  t481 = extract<15:8>(v5409)
  t482 = extract<63:56>(v5650)
  t483 = extract<55:48>(v5650)
  t484 = extract<47:40>(v5650)
  t485 = extract<39:32>(v5650)
  t486 = extract<31:24>(v5650)
  t487 = extract<23:16>(v5650)
  t488 = extract<15:8>(v5650)
  t489 = extract<63:56>(v4738)
  t490 = extract<55:48>(v4738)
  t491 = extract<47:40>(v4738)
  t492 = extract<39:32>(v4738)
  t493 = extract<31:24>(v3937)
  t494 = extract<23:16>(v3937)
  t495 = extract<15:8>(v3937)
  t496 = extract<63:56>(v5908)
  t497 = extract<55:48>(v5908)
  t498 = extract<47:40>(v5908)
  t499 = extract<39:32>(v5908)
  t500 = extract<31:24>(v5908)
  t501 = extract<23:16>(v5908)
  t502 = extract<15:8>(v5908)
  t503 = extract<63:56>(v5984)
  t504 = extract<55:48>(v5984)
  t505 = extract<47:40>(v5984)
  t506 = extract<39:32>(v5984)
  t507 = extract<31:24>(v5984)
  t508 = extract<23:16>(v5984)
  t509 = extract<15:8>(v5984)
  t510 = extract<63:56>(v6001)
  t511 = extract<55:48>(v6001)
  t512 = extract<47:40>(v6001)
  t513 = extract<39:32>(v6001)
  t514 = extract<31:24>(v6001)
  t515 = extract<23:16>(v6001)
  t516 = extract<15:8>(v6001)
  t517 = extract<63:56>(v6031)
  t518 = extract<55:48>(v6031)
  t519 = extract<47:40>(v6031)
  t520 = extract<39:32>(v6031)
  t521 = extract<31:24>(v6031)
  t522 = extract<23:16>(v6031)
  t523 = extract<15:8>(v6031)
  t524 = extract<63:56>(v6062)
  t525 = extract<55:48>(v6062)
  t526 = extract<47:40>(v6062)
  t527 = extract<39:32>(v6062)
  t528 = extract<31:24>(v6062)
  t529 = extract<23:16>(v6062)
  t530 = extract<15:8>(v6062)
  t531 = extract<63:56>(v6251)
  t532 = extract<55:48>(v6251)
  t533 = extract<47:40>(v6251)
  t534 = extract<39:32>(v6251)
  t535 = extract<31:24>(v6251)
  t536 = extract<23:16>(v6251)
  t537 = extract<15:8>(v6251)
  t538 = extract<63:56>(v6294)
  t539 = extract<55:48>(v6294)
  t540 = extract<47:40>(v6294)
  t541 = extract<39:32>(v6294)
  t542 = extract<31:24>(v6294)
  t543 = extract<23:16>(v6294)
  t544 = extract<15:8>(v6294)
  t545 = extract<63:56>(v6313)
  t546 = extract<55:48>(v6313)
  t547 = extract<47:40>(v6313)
  t548 = extract<39:32>(v6313)
  t549 = extract<31:24>(v6313)
  t550 = extract<23:16>(v6313)
  t551 = extract<15:8>(v6313)
  t552 = extract<63:56>(v6539)
  t553 = extract<55:48>(v6539)
  t554 = extract<47:40>(v6539)
  t555 = extract<39:32>(v6539)
  t556 = extract<31:24>(v6539)
  t557 = extract<23:16>(v6539)
  t558 = extract<15:8>(v6539)
  t559 = extract<63:56>(v6572)
  t560 = extract<55:48>(v6572)
  t561 = extract<47:40>(v6572)
  t562 = extract<39:32>(v6572)
  t563 = extract<31:24>(v6572)
  t564 = extract<23:16>(v6572)
  t565 = extract<15:8>(v6572)
  t566 = extract<63:56>(v6605)
  t567 = extract<55:48>(v6605)
  t568 = extract<47:40>(v6605)
  t569 = extract<39:32>(v6605)
  t570 = extract<31:24>(v6605)
  t571 = extract<23:16>(v6605)
  t572 = extract<15:8>(v6605)
  t573 = extract<63:56>(v6624)
  t574 = extract<55:48>(v6624)
  t575 = extract<47:40>(v6624)
  t576 = extract<39:32>(v6624)
  t577 = extract<31:24>(v6624)
  t578 = extract<23:16>(v6624)
  t579 = extract<15:8>(v6624)
  t580 = extract<63:56>(v6671)
  t581 = extract<55:48>(v6671)
  t582 = extract<47:40>(v6671)
  t583 = extract<39:32>(v6671)
  t584 = extract<31:24>(v6671)
  t585 = extract<23:16>(v6671)
  t586 = extract<15:8>(v6671)
  t587 = extract<63:56>(v6710)
  t588 = extract<55:48>(v6710)
  t589 = extract<47:40>(v6710)
  t590 = extract<39:32>(v6710)
  t591 = extract<31:24>(v6710)
  t592 = extract<23:16>(v6710)
  t593 = extract<15:8>(v6710)
  t594 = extract<63:56>(v6757)
  t595 = extract<55:48>(v6757)
  t596 = extract<47:40>(v6757)
  t597 = extract<39:32>(v6757)
  t598 = extract<31:24>(v6757)
  t599 = extract<23:16>(v6757)
  t600 = extract<15:8>(v6757)
  t601 = extract<63:56>(v6747)
  t602 = extract<55:48>(v6747)
  t603 = extract<47:40>(v6747)
  t604 = extract<39:32>(v6747)
  t605 = extract<31:24>(v6747)
  t606 = extract<23:16>(v6747)
  t607 = extract<15:8>(v6747)
  t608 = extract<63:56>(v6931)
  t609 = extract<55:48>(v6931)
  t610 = extract<47:40>(v6931)
  t611 = extract<39:32>(v6931)
  t612 = extract<31:24>(v6931)
  t613 = extract<23:16>(v6931)
  t614 = extract<15:8>(v6931)
  t615 = extract<63:56>(v7019)
  t616 = extract<55:48>(v7019)
  t617 = extract<47:40>(v7019)
  t618 = extract<39:32>(v7019)
  t619 = extract<31:24>(v7019)
  t620 = extract<23:16>(v7019)
  t621 = extract<15:8>(v7019)
  t622 = extract<63:56>(v7172)
  t623 = extract<55:48>(v7172)
  t624 = extract<47:40>(v7172)
  t625 = extract<39:32>(v7172)
  t626 = extract<31:24>(v7172)
  t627 = extract<23:16>(v7172)
  t628 = extract<15:8>(v7172)
  t629 = extract<63:56>(v7330)
  t630 = extract<55:48>(v7330)
  t631 = extract<47:40>(v7330)
  t632 = extract<39:32>(v7330)
  t633 = extract<31:24>(v7330)
  t634 = extract<23:16>(v7330)
  t635 = extract<15:8>(v7330)
  t636 = extract<63:56>(v7486)
  t637 = extract<55:48>(v7486)
  t638 = extract<47:40>(v7486)
  t639 = extract<39:32>(v7486)
  t640 = extract<31:24>(v7486)
  t641 = extract<23:16>(v7486)
  t642 = extract<15:8>(v7486)
  t643 = extract<7:0>(v7712)
  t644 = (0x2 * extract<7:0>(v7712))
  t645 = (0x3 * extract<7:0>(v7712))
  t646 = (0x4 * extract<7:0>(v7712))
  t647 = (0x5 * extract<7:0>(v7712))
  t648 = (0x6 * extract<7:0>(v7712))
  t649 = (0x7 * extract<7:0>(v7712))
  t650 = (0x8 * extract<7:0>(v7712))
  t651 = (0x9 * extract<7:0>(v7712))
  t652 = (0xa * extract<7:0>(v7712))
  t653 = (0xb * extract<7:0>(v7712))
  t654 = (0xc * extract<7:0>(v7712))
  t655 = (0xd * extract<7:0>(v7712))
  t656 = (0xe * extract<7:0>(v7712))
  t657 = (0xf * extract<7:0>(v7712))
  t658 = (0x10 * extract<7:0>(v7712))
  t659 = (0x11 * extract<7:0>(v7712))
  t660 = (0x12 * extract<7:0>(v7712))
  t661 = (0x13 * extract<7:0>(v7712))
  t662 = (0x14 * extract<7:0>(v7712))
  t663 = (0x15 * extract<7:0>(v7712))
  t664 = (0x16 * extract<7:0>(v7712))
  t665 = (0x17 * extract<7:0>(v7712))
  t666 = (0x18 * extract<7:0>(v7712))
  t667 = (0x19 * extract<7:0>(v7712))
  t668 = (0x1a * extract<7:0>(v7712))
  t669 = (0x1b * extract<7:0>(v7712))
  t670 = (0x1c * extract<7:0>(v7712))
  t671 = (0x1d * extract<7:0>(v7712))
  t672 = (0x1e * extract<7:0>(v7712))
  t673 = (0x1f * extract<7:0>(v7712))
  t674 = (0x20 * extract<7:0>(v7712))
  t675 = (0x21 * extract<7:0>(v7712))
  t676 = (0x22 * extract<7:0>(v7712))
  t677 = (0x23 * extract<7:0>(v7712))
  t678 = (0x24 * extract<7:0>(v7712))
  t679 = (0x25 * extract<7:0>(v7712))
  t680 = (0x26 * extract<7:0>(v7712))
  t681 = (0x27 * extract<7:0>(v7712))
  t682 = (0x28 * extract<7:0>(v7712))
  t683 = (0x29 * extract<7:0>(v7712))
  t684 = (0x2a * extract<7:0>(v7712))
  t685 = (0x2b * extract<7:0>(v7712))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005fc26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404e824c: mov rbp, rsp
    rbp = v2809;

    // 0x1404e8256: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1404e825e: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x1404e829b: mov rdx, rcx
    rdx = v2833;

    // 0x1404e82a2: mov r9, rdi
    r9 = v2893;

    // 0x1404e82a5: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1404e82cf: imul rcx, r9
    rcx = v2941;

    // 0x1404e82d3: mov rbx, r9
    rbx = v2895;

    // 0x1404e8304: mov r14, rdx
    r14 = v2891;

    // 0x1404e8318: mov rdx, r8
    rdx = v2831;

    // 0x1404e831b: xor rdx, rax
    rdx = t1;

    // 0x1404e831e: imul rdx, rax
    rdx = t2;

    // 0x1404e8322: mov rcx, rdx
    rcx = v3051;

    // 0x1404e8325: shr rcx, 0x3c
    rcx = t3;

    // 0x1404e8329: mov r10, rdx
    r10 = v3051;

    // 0x1404e832c: shr r10, 0x20
    r10 = t4;

    // 0x1404e8330: shr r10, cl
    r10 = t5;

    // 0x1404e833d: mov rdi, r8
    rdi = v2831;

    // 0x1404e8340: xor rdi, rsi
    rdi = t6;

    // 0x1404e8343: imul rdi, rsi
    rdi = t7;

    // 0x1404e8347: mov rcx, rdi
    rcx = v3091;

    // 0x1404e834a: shr rcx, 0x3c
    rcx = t8;

    // 0x1404e834e: mov r9, rdi
    r9 = v3091;

    // 0x1404e8351: shr r9, 0x20
    r9 = t9;

    // 0x1404e8355: shr r9, cl
    r9 = t10;

    // 0x1404e8358: xor r10, rdx
    r10 = t11;

    // 0x1404e835b: imul r10, rax
    r10 = t12;

    // 0x1404e835f: xor r9, rdi
    r9 = t13;

    // 0x1404e8362: imul r9, rsi
    r9 = t14;

    // 0x1404e8366: xor r9, r10
    r9 = t15;

    // 0x1404e8373: xor rax, r9
    rax = t16;

    // 0x1404e8376: mov r9, rax
    r9 = v3151;

    // 0x1404e838a: mov rdi, r8
    rdi = v2831;

    // 0x1404e8391: mov rax, r8
    rax = v2831;

    // 0x1404e8394: xor rax, rsi
    rax = t17;

    // 0x1404e8397: imul rax, rsi
    rax = t18;

    // 0x1404e839b: mov rcx, rax
    rcx = v3195;

    // 0x1404e839e: shr rcx, 0x3c
    rcx = t19;

    // 0x1404e83a2: mov rdx, rax
    rdx = v3195;

    // 0x1404e83a5: shr rdx, 0x20
    rdx = t20;

    // 0x1404e83a9: shr rdx, cl
    rdx = t21;

    // 0x1404e83ac: xor rdx, rax
    rdx = t22;

    // 0x1404e83af: imul rdx, rsi
    rdx = t23;

    // 0x1404e83b3: xor rdx, r10
    rdx = t24;

    // 0x1404e83c4: xor rcx, rdx
    rcx = t25;

    // 0x1404e83cd: or rcx, r9
    rcx = t26;

    // 0x1404e83d0: sete al
    rax = t27;

    // 0x1404e83dd: xor rdi, rdx
    rdi = t28;

    // 0x1404e83e0: imul rdi, rdx
    rdi = t29;

    // 0x1404e83e4: mov rcx, rdi
    rcx = v3298;

    // 0x1404e83e7: shr rcx, 0x3c
    rcx = t30;

    // 0x1404e83eb: mov r9, rdi
    r9 = v3298;

    // 0x1404e83ee: shr r9, 0x20
    r9 = t31;

    // 0x1404e83f2: shr r9, cl
    r9 = t32;

    // 0x1404e83f5: xor r9, rdi
    r9 = t33;

    // 0x1404e83f8: imul r9, rdx
    r9 = t34;

    // 0x1404e83fc: xor r9, r10
    r9 = t35;

    // 0x1404e8409: xor rcx, r9
    rcx = t36;

    // 0x1404e8418: sete cl
    rcx = t37;

    // 0x1404e841b: and ecx, eax
    rcx = t38;

    // 0x1404e8421: mov r10, r12
    r10 = v2673;

    // 0x1404e8424: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404e8433: mov r9, rax
    r9 = v3390;

    // 0x1404e8436: mov rdx, rax
    rdx = v3390;

    // 0x1404e8439: xor r9, rdi
    r9 = t39;

    // 0x1404e843c: imul r9, rdi
    r9 = t40;

    // 0x1404e8440: mov rcx, r9
    rcx = v3405;

    // 0x1404e8443: shr rcx, 0x3c
    rcx = t41;

    // 0x1404e8447: mov rax, r9
    rax = v3405;

    // 0x1404e844a: shr rax, 0x20
    rax = t42;

    // 0x1404e844e: shr rax, cl
    rax = t43;

    // 0x1404e8451: xor rax, r9
    rax = t44;

    // 0x1404e845e: mov r11, rdx
    r11 = v3396;

    // 0x1404e8461: xor r11, r9
    r11 = t45;

    // 0x1404e8464: imul r11, r9
    r11 = t46;

    // 0x1404e8468: mov rcx, r11
    rcx = v3452;

    // 0x1404e846b: shr rcx, 0x3c
    rcx = t47;

    // 0x1404e846f: mov r8, r11
    r8 = v3452;

    // 0x1404e8472: shr r8, 0x20
    r8 = t48;

    // 0x1404e8476: shr r8, cl
    r8 = t49;

    // 0x1404e8479: imul rax, rdi
    rax = t50;

    // 0x1404e847d: xor r8, r11
    r8 = t51;

    // 0x1404e8480: imul r8, r9
    r8 = t52;

    // 0x1404e8484: xor rax, r8
    rax = t53;

    // 0x1404e8491: mov r9, rdx
    r9 = v3396;

    // 0x1404e8498: xor r9, rdi
    r9 = t54;

    // 0x1404e849b: imul r9, rdi
    r9 = t55;

    // 0x1404e849f: mov rcx, r9
    rcx = v3525;

    // 0x1404e84a2: shr rcx, 0x3c
    rcx = t56;

    // 0x1404e84a6: mov r11, r9
    r11 = v3525;

    // 0x1404e84a9: shr r11, 0x20
    r11 = t57;

    // 0x1404e84ad: shr r11, cl
    r11 = t58;

    // 0x1404e84ba: xor rcx, rax
    rcx = t59;

    // 0x1404e84bd: xor r11, r9
    r11 = t60;

    // 0x1404e84c0: imul r11, rdi
    r11 = t61;

    // 0x1404e84c4: xor r11, r8
    r11 = t62;

    // 0x1404e84d5: xor rax, r11
    rax = t63;

    // 0x1404e84d8: or rax, rcx
    rax = t64;

    // 0x1404e84e5: mov r9, rdx
    r9 = v3396;

    // 0x1404e84e8: xor r9, rdi
    r9 = t65;

    // 0x1404e84eb: imul r9, rdi
    r9 = t66;

    // 0x1404e84ef: mov rcx, r9
    rcx = v3619;

    // 0x1404e84f2: shr rcx, 0x3c
    rcx = t67;

    // 0x1404e84f6: mov r11, r9
    r11 = v3619;

    // 0x1404e84f9: shr r11, 0x20
    r11 = t68;

    // 0x1404e84fd: shr r11, cl
    r11 = t69;

    // 0x1404e8500: xor r11, r9
    r11 = t70;

    // 0x1404e8503: imul r11, rdi
    r11 = t71;

    // 0x1404e8507: xor r11, r8
    r11 = t72;

    // 0x1404e8514: xor rcx, r11
    rcx = t73;

    // 0x1404e851a: mov r8, rbx
    r8 = v2953;

    // 0x1404e852e: or rcx, rax
    rcx = t74;

    // 0x1404e8531: sete r12b
    r12 = t75;

    // 0x1404e8535: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x1404e854d: mov r9, rax
    r9 = v3724;

    // 0x1404e8550: mov rdx, rax
    rdx = v3724;

    // 0x1404e8553: xor r9, rdi
    r9 = t76;

    // 0x1404e8556: imul r9, rdi
    r9 = t77;

    // 0x1404e855a: mov rcx, r9
    rcx = v3750;

    // 0x1404e855d: shr rcx, 0x3c
    rcx = t78;

    // 0x1404e8561: mov rax, r9
    rax = v3750;

    // 0x1404e8564: shr rax, 0x20
    rax = t79;

    // 0x1404e8568: shr rax, cl
    rax = t80;

    // 0x1404e856b: xor rax, r9
    rax = t81;

    // 0x1404e8578: mov r13, rdx
    r13 = v3741;

    // 0x1404e857b: xor r13, r9
    r13 = t82;

    // 0x1404e857e: imul r13, r9
    r13 = t83;

    // 0x1404e8582: mov rcx, r13
    rcx = v3797;

    // 0x1404e8585: shr rcx, 0x3c
    rcx = t84;

    // 0x1404e8589: mov r15, r13
    r15 = v3797;

    // 0x1404e858c: shr r15, 0x20
    r15 = t85;

    // 0x1404e8590: shr r15, cl
    r15 = t86;

    // 0x1404e8593: imul rax, rdi
    rax = t87;

    // 0x1404e8597: xor r15, r13
    r15 = t88;

    // 0x1404e859a: imul r15, r9
    r15 = t89;

    // 0x1404e859e: xor rax, r15
    rax = t90;

    // 0x1404e85ab: mov r9, rdx
    r9 = v3741;

    // 0x1404e85ae: mov rbx, rdx
    rbx = v3741;

    // 0x1404e85b8: xor r9, rdi
    r9 = t91;

    // 0x1404e85bb: imul r9, rdi
    r9 = t92;

    // 0x1404e85bf: mov rcx, r9
    rcx = v3872;

    // 0x1404e85c2: shr rcx, 0x3c
    rcx = t93;

    // 0x1404e85c6: mov r13, r9
    r13 = v3872;

    // 0x1404e85c9: shr r13, 0x20
    r13 = t94;

    // 0x1404e85cd: shr r13, cl
    r13 = t95;

    // 0x1404e85da: xor rcx, rax
    rcx = t96;

    // 0x1404e85dd: xor r13, r9
    r13 = t97;

    // 0x1404e85e0: imul r13, rdi
    r13 = t98;

    // 0x1404e85e4: xor r13, r15
    r13 = t99;

    // 0x1404e85f1: xor rax, r13
    rax = t100;

    // 0x1404e85f4: and r12d, r8d
    r12 = t101;

    // 0x1404e85f7: mov r8, r14
    r8 = v3025;

    // 0x1404e85fe: mov rdi, qword ptr [rbp - 8]
    rdi = v3027;

    // 0x1404e8605: or rax, rcx
    rax = t102;

    // 0x1404e8608: sete r9b
    r9 = t103;

    // 0x1404e8616: mov rax, rbx
    rax = v3852;

    // 0x1404e8619: xor rax, rdx
    rax = t104;

    // 0x1404e861c: imul rax, rdx
    rax = t105;

    // 0x1404e8620: mov rcx, rax
    rcx = v3987;

    // 0x1404e8623: shr rcx, 0x3c
    rcx = t106;

    // 0x1404e8627: mov r13, rax
    r13 = v3987;

    // 0x1404e862a: shr r13, 0x20
    r13 = t107;

    // 0x1404e862e: shr r13, cl
    r13 = t108;

    // 0x1404e8631: xor r13, rax
    r13 = t109;

    // 0x1404e8634: imul r13, rdx
    r13 = t110;

    // 0x1404e8638: and r9b, dil
    r9 = t111;

    // 0x1404e863b: xor r13, r15
    r13 = t112;

    // 0x1404e864d: sete cl
    rcx = t113;

    // 0x1404e8654: mov rdi, qword ptr [r10 + 0x1a0]
    rdi = v2742;

    // 0x1404e865b: mov rax, rdi
    rax = v4071;

    // 0x1404e8665: mov rcx, rax
    rcx = v4082;

    // 0x1404e866c: mov rdx, rax
    rdx = v4082;

    // 0x1404e867d: mov rsi, rdx
    rsi = v4118;

    // 0x1404e868a: mov rdx, rdi
    rdx = v4071;

    // 0x1404e8694: mov rcx, rdx
    rcx = v4135;

    // 0x1404e869b: mov r13, rdx
    r13 = v4135;

    // 0x1404e86b9: mov r10, rsi
    r10 = v4122;

    // 0x1404e86d9: mov rax, rdi
    rax = v4071;

    // 0x1404e86ea: mov rcx, rax
    rcx = v4236;

    // 0x1404e86f1: mov r13, rax
    r13 = v4236;

    // 0x1404e872e: mov rcx, rdi
    rcx = v4315;

    // 0x1404e8735: mov rdx, rdi
    rdx = v4315;

    // 0x1404e8763: movzx edx, r9b
    rdx = t114;

    // 0x1404e8767: mov r10, qword ptr [rbp - 0x40]
    r10 = v4058;

    // 0x1404e876b: and r10d, edx
    r10 = t115;

    // 0x1404e8773: mov r9, rax
    r9 = v4413;

    // 0x1404e8785: mov rax, r12
    rax = v3938;

    // 0x1404e8788: or rax, rdx
    rax = t116;

    // 0x1404e8792: mov r8, qword ptr [rbp - 0x18]
    r8 = v3370;

    // 0x1404e8796: or r8, qword ptr [rbp - 0x48]
    r8 = t117;

    // 0x1404e87a1: or r8, r10
    r8 = t118;

    // 0x1404e87a8: or r8, rax
    r8 = t119;

    // 0x1404e87bc: or rax, r9
    rax = v4420;

    // 0x1404e87bf: or rax, r8
    rax = v4504;

    // 0x1404e87cc: imul rdx, rax
    rdx = t120;

    // 0x1404e87da: add rdi, rdx
    rdi = t121;

    // 0x1404e87dd: mov r8, rdi
    r8 = v4557;

    // 0x1404e87ea: imul rdx, rax
    rdx = t122;

    // 0x1404e87f8: add rax, rdx
    rax = t123;

    // 0x1404e87fb: mov rdx, rax
    rdx = v4575;

    // 0x1404e87fe: mov r9, qword ptr [rbp - 0x10]
    r9 = v3025;

    // 0x1404e8821: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3347;

    // 0x1404e8828: or r14, qword ptr [rbp - 0xb0]
    r14 = t124;

    // 0x1404e882f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3388;

    // 0x1404e8854: mov rdx, qword ptr [rbp - 8]
    rdx = v3027;

    // 0x1404e885d: or r14, qword ptr [rbp - 0x28]
    r14 = t125;

    // 0x1404e8861: setne cl
    rcx = t126;

    // 0x1404e8864: or rax, rdi
    rax = v4605;

    // 0x1404e886a: or rax, rcx
    rax = t127;

    // 0x1404e886d: or rax, r10
    rax = t128;

    // 0x1404e8870: or rsi, r12
    rsi = v3938;

    // 0x1404e8873: mov r10, r12
    r10 = v3938;

    // 0x1404e8876: or rsi, rax
    rsi = t129;

    // 0x1404e8883: imul rdi, rsi
    rdi = t130;

    // 0x1404e8891: mov rax, rsi
    rax = v4740;

    // 0x1404e8894: mul rcx
    rax = t131;
    rdx = t132;

    // 0x1404e8897: mov r8, rax
    r8 = v4757;

    // 0x1404e889a: mov rcx, rdx
    rcx = v4758;

    // 0x1404e889d: add rcx, rdi
    rcx = t133;

    // 0x1404e88aa: imul rdi, rsi
    rdi = t134;

    // 0x1404e88b8: mov rax, rsi
    rax = v4740;

    // 0x1404e88bb: mul rdx
    rax = t135;
    rdx = t136;

    // 0x1404e88be: add rdx, rdi
    rdx = t137;

    // 0x1404e88cb: add rax, rsi
    rax = t138;

    // 0x1404e88ce: mov rdi, rax
    rdi = v4799;

    // 0x1404e88e2: adc rax, rdx
    rax = t139;

    // 0x1404e88f6: add rax, r8
    rax = t140;

    // 0x1404e88f9: mov r8, rax
    r8 = v4843;

    // 0x1404e890d: adc rax, rcx
    rax = t141;

    // 0x1404e8924: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2912;

    // 0x1404e8979: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x1404e8980: mov rcx, rax
    rcx = v4981;

    // 0x1404e8983: mov r9, rax
    r9 = v4981;

    // 0x1404e8998: mov rax, rcx
    rax = v4998;

    // 0x1404e899e: mov r8, rax
    r8 = v5009;

    // 0x1404e89a1: add rsi, rdi
    rsi = v4973;

    // 0x1404e89c6: add rax, r8
    rax = v5014;

    // 0x1404e89f6: mov rdi, rax
    rdi = v5052;

    // 0x1404e8a03: mov r14, rax
    r14 = v5052;

    // 0x1404e8a38: mov r13, rax
    r13 = v5052;

    // 0x1404e8a4b: mov r9, rax
    r9 = v5052;

    // 0x1404e8a80: mov rdi, r11
    rdi = v4646;

    // 0x1404e8a83: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x1404e8a8a: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1404e8a95: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x1404e8ab1: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1404e8ac3: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x1404e8ae2: mov rax, qword ptr [rbp - 0x80]
    rax = v2963;

    // 0x1404e8b0e: mov rdi, rax
    rdi = v5522;

    // 0x1404e8b1f: mov rax, qword ptr [rbp - 0x60]
    rax = v2831;

    // 0x1404e8b23: xor rax, rdx
    rax = t142;

    // 0x1404e8b26: imul rax, rdx
    rax = t143;

    // 0x1404e8b2a: mov rcx, rax
    rcx = v5553;

    // 0x1404e8b2d: shr rcx, 0x3c
    rcx = t144;

    // 0x1404e8b31: mov r8, rax
    r8 = v5553;

    // 0x1404e8b34: shr r8, 0x20
    r8 = t145;

    // 0x1404e8b38: shr r8, cl
    r8 = t146;

    // 0x1404e8b49: xor r8, rax
    r8 = t147;

    // 0x1404e8b4c: imul r8, rdx
    r8 = t148;

    // 0x1404e8b50: mov rdi, r8
    rdi = v5602;

    // 0x1404e8b5d: mov rax, qword ptr [rbp - 0x20]
    rax = v3396;

    // 0x1404e8b61: mov rsi, rax
    rsi = v5610;

    // 0x1404e8b64: xor rsi, rdx
    rsi = t149;

    // 0x1404e8b67: imul rsi, rdx
    rsi = t150;

    // 0x1404e8b6b: mov rcx, rsi
    rcx = v5621;

    // 0x1404e8b6e: shr rcx, 0x3c
    rcx = t151;

    // 0x1404e8b72: mov r8, rsi
    r8 = v5621;

    // 0x1404e8b75: shr r8, 0x20
    r8 = t152;

    // 0x1404e8b79: shr r8, cl
    r8 = t153;

    // 0x1404e8b7c: xor rdi, qword ptr [rbp - 0x68]
    rdi = t154;

    // 0x1404e8b84: xor r8, rsi
    r8 = t155;

    // 0x1404e8b87: imul r8, rdx
    r8 = t156;

    // 0x1404e8b8b: xor r8, qword ptr [rbp - 0x58]
    r8 = t157;

    // 0x1404e8b99: add rcx, rdi
    rcx = t158;

    // 0x1404e8b9c: imul rcx, qword ptr [rbp - 0x18]
    rcx = t159;

    // 0x1404e8bab: sub rdx, rcx
    rdx = t160;

    // 0x1404e8bae: imul rdx, qword ptr [rbp - 0x48]
    rdx = v5702;

    // 0x1404e8bb3: add rdx, rcx
    rdx = t161;

    // 0x1404e8bb6: sub r8, rdx
    r8 = t162;

    // 0x1404e8bc3: add rbx, r8
    rbx = t163;

    // 0x1404e8bc6: mov r14, r10
    r14 = v4738;

    // 0x1404e8bd0: imul rbx, r10
    rbx = t164;

    // 0x1404e8bd4: add rbx, rdx
    rbx = t165;

    // 0x1404e8be1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3741;

    // 0x1404e8be8: xor rsi, rdx
    rsi = t166;

    // 0x1404e8beb: imul rsi, rdx
    rsi = t167;

    // 0x1404e8bef: mov rcx, rsi
    rcx = v5776;

    // 0x1404e8bf2: shr rcx, 0x3c
    rcx = t168;

    // 0x1404e8bf6: mov r10, rsi
    r10 = v5776;

    // 0x1404e8bf9: shr r10, 0x20
    r10 = t169;

    // 0x1404e8bfd: shr r10, cl
    r10 = t170;

    // 0x1404e8c00: xor r10, rsi
    r10 = t171;

    // 0x1404e8c03: imul r10, rdx
    r10 = t172;

    // 0x1404e8c07: xor r10, r15
    r10 = t173;

    // 0x1404e8c14: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3025;

    // 0x1404e8c36: or r13, qword ptr [rbp - 0xb8]
    r13 = v2861;

    // 0x1404e8c47: sub r8, rbx
    r8 = t174;

    // 0x1404e8c4a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4433;

    // 0x1404e8c4e: imul r8, rdi
    r8 = v5874;

    // 0x1404e8c52: mov r9, r10
    r9 = v5816;

    // 0x1404e8c55: sub r9, rbx
    r9 = t175;

    // 0x1404e8c58: sub r9, r8
    r9 = t176;

    // 0x1404e8c5b: mov r15, r11
    r15 = v5435;

    // 0x1404e8c5e: sub rax, r11
    rax = t177;

    // 0x1404e8c65: mov rdx, r13
    rdx = v5865;

    // 0x1404e8c68: or rdx, r14
    rdx = v5740;

    // 0x1404e8c6b: imul rdx, rax
    rdx = t178;

    // 0x1404e8c6f: mov r14, qword ptr [rbp - 0x50]
    r14 = v5052;

    // 0x1404e8c73: sub r14, r11
    r14 = t179;

    // 0x1404e8c92: imul rcx, r11
    rcx = t180;

    // 0x1404e8c9d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4504;

    // 0x1404e8ca4: imul rcx, r11
    rcx = t181;

    // 0x1404e8cc1: imul rcx, r15
    rcx = t182;

    // 0x1404e8cc9: lea rax, [rdx + r15]
    rax = t183;

    // 0x1404e8ccd: mov r11, qword ptr [rbp - 0x90]
    r11 = v4071;

    // 0x1404e8cd4: sub r15, r11
    r15 = t184;

    // 0x1404e8cd7: imul r15, r12
    r15 = v6050;

    // 0x1404e8cdb: add r15, r11
    r15 = t185;

    // 0x1404e8cf6: mov rcx, r11
    rcx = v6090;

    // 0x1404e8cfd: mov r15, r11
    r15 = v6090;

    // 0x1404e8d11: add rcx, r9
    rcx = t186;

    // 0x1404e8d22: imul rcx, qword ptr [rbp - 0x40]
    rcx = t187;

    // 0x1404e8d27: lea r9, [r8 + rcx]
    r9 = t188;

    // 0x1404e8d2b: add r9, rbx
    r9 = t189;

    // 0x1404e8d2e: mov r11, r15
    r11 = v6140;

    // 0x1404e8d31: sub r11, rbx
    r11 = t190;

    // 0x1404e8d34: sub r11, r8
    r11 = t191;

    // 0x1404e8d37: sub r11, rcx
    r11 = t192;

    // 0x1404e8d44: sub rcx, r9
    rcx = t193;

    // 0x1404e8d4f: sub r11, rcx
    r11 = v6179;

    // 0x1404e8d5c: add rbx, r11
    rbx = t194;

    // 0x1404e8d5f: mov r12, qword ptr [rbp - 0x28]
    r12 = v5383;

    // 0x1404e8d63: add r9, r12
    r9 = t195;

    // 0x1404e8d66: add r9, rcx
    r9 = v6221;

    // 0x1404e8d73: add rcx, r9
    rcx = t196;

    // 0x1404e8d7e: add rcx, rbx
    rcx = v6239;

    // 0x1404e8d85: sub r14, rdx
    r14 = t197;

    // 0x1404e8d88: mov r8, qword ptr [rbp - 0x20]
    r8 = v5908;

    // 0x1404e8d8c: sub r8, rdx
    r8 = t198;

    // 0x1404e8d8f: mov rdx, rdi
    rdx = v5882;

    // 0x1404e8d92: imul r14, rdi
    r14 = v6270;

    // 0x1404e8d96: add rax, r14
    rax = t199;

    // 0x1404e8da0: sub r8, r14
    r8 = t200;

    // 0x1404e8da7: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4468;

    // 0x1404e8dae: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4738;

    // 0x1404e8db5: or r8, rdi
    r8 = t201;

    // 0x1404e8db8: mov r11, qword ptr [rbp - 0x30]
    r11 = v4981;

    // 0x1404e8dca: mov r9, r8
    r9 = v6345;

    // 0x1404e8dee: add r9, r8
    r9 = v6376;

    // 0x1404e8df1: mov rbx, qword ptr [rbp - 8]
    rbx = v5522;

    // 0x1404e8df5: add rbx, r9
    rbx = v6388;

    // 0x1404e8df8: imul rbx, rdx
    rbx = v6390;

    // 0x1404e8e07: add r8, rcx
    r8 = v6417;

    // 0x1404e8e0a: mov rax, r8
    rax = v6425;

    // 0x1404e8e17: add rcx, qword ptr [rbp - 0x68]
    rcx = t202;

    // 0x1404e8e28: mov r8, qword ptr [rbp - 0x18]
    r8 = v3370;

    // 0x1404e8e2c: imul rcx, r8
    rcx = t203;

    // 0x1404e8e30: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5396;

    // 0x1404e8e37: sub rsi, rcx
    rsi = t204;

    // 0x1404e8e3a: add r14, rsi
    r14 = t205;

    // 0x1404e8e3d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3690;

    // 0x1404e8e41: imul r14, rsi
    r14 = v6479;

    // 0x1404e8e45: add r14, rcx
    r14 = t206;

    // 0x1404e8e48: sub r10, r14
    r10 = t207;

    // 0x1404e8e55: add rcx, r10
    rcx = t208;

    // 0x1404e8e58: mov r11, rcx
    r11 = v6511;

    // 0x1404e8e65: mov rcx, r8
    rcx = v6455;

    // 0x1404e8e68: imul rbx, r8
    rbx = t209;

    // 0x1404e8e76: add r8, rbx
    r8 = t210;

    // 0x1404e8e79: imul r8, rsi
    r8 = v6531;

    // 0x1404e8e84: sub rbx, r8
    rbx = t211;

    // 0x1404e8e91: add rsi, rbx
    rsi = t212;

    // 0x1404e8e94: imul rsi, rdi
    rsi = t213;

    // 0x1404e8e9f: sub rbx, rsi
    rbx = t214;

    // 0x1404e8eac: add rsi, rbx
    rsi = t215;

    // 0x1404e8eaf: imul rsi, rdx
    rsi = v6597;

    // 0x1404e8eb3: mov rdx, rsi
    rdx = v6605;

    // 0x1404e8eba: mov r8, qword ptr [rbp - 0x40]
    r8 = v4404;

    // 0x1404e8ebe: imul rax, r8
    rax = t216;

    // 0x1404e8ec9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4522;

    // 0x1404e8ed0: or r13, r10
    r13 = v6639;

    // 0x1404e8ed3: or r13, r8
    r13 = v6622;

    // 0x1404e8ed6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4448;

    // 0x1404e8edd: or r13, rsi
    r13 = t217;

    // 0x1404e8ee0: or rsi, r8
    rsi = t218;

    // 0x1404e8ee3: imul r11, r8
    r11 = t219;

    // 0x1404e8eee: mov r11, rcx
    r11 = v6523;

    // 0x1404e8efb: imul r11, rcx
    r11 = t220;

    // 0x1404e8eff: sub rbx, rdx
    rbx = t221;

    // 0x1404e8f02: add rcx, rbx
    rcx = t222;

    // 0x1404e8f05: imul rcx, r8
    rcx = t223;

    // 0x1404e8f0d: or r8, r10
    r8 = v6622;

    // 0x1404e8f10: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4413;

    // 0x1404e8f17: or r8, rdi
    r8 = v6725;

    // 0x1404e8f1a: mov rax, qword ptr [rbp - 0x20]
    rax = v6313;

    // 0x1404e8f1e: imul rax, r8
    rax = t224;

    // 0x1404e8f22: add rax, qword ptr [rbp - 0x100]
    rax = t225;

    // 0x1404e8f29: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3388;

    // 0x1404e8f30: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6251;

    // 0x1404e8f4b: mov rax, qword ptr [rbp - 0x30]
    rax = v4981;

    // 0x1404e8f53: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6353;

    // 0x1404e8f5a: add rcx, r8
    rcx = v6787;

    // 0x1404e8f5d: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5450;

    // 0x1404e8f67: imul rax, qword ptr [rbp - 0x108]
    rax = v6803;

    // 0x1404e8f80: mov rdx, rax
    rdx = v6815;

    // 0x1404e8f91: add r8, r9
    r8 = v6380;

    // 0x1404e8f94: add rax, r9
    rax = v6380;

    // 0x1404e8f97: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6624;

    // 0x1404e8f9e: sub r8, r9
    r8 = t226;

    // 0x1404e8fa1: mov rdx, qword ptr [rbp - 8]
    rdx = v6398;

    // 0x1404e8fa5: sub r8, rdx
    r8 = t227;

    // 0x1404e8fa8: sub rax, r9
    rax = t226;

    // 0x1404e8fab: sub rax, rdx
    rax = t228;

    // 0x1404e8fae: add rdx, rcx
    rdx = v6863;

    // 0x1404e8fb1: add rdx, r9
    rdx = t229;

    // 0x1404e8fb8: sub rax, r8
    rax = v6881;

    // 0x1404e8fbb: add rdx, r8
    rdx = v6897;

    // 0x1404e8fbe: mov r8, rdi
    r8 = v6732;

    // 0x1404e8fc5: add rdx, rax
    rdx = v6917;

    // 0x1404e8fd0: mov rax, qword ptr [rbp - 0xa0]
    rax = v4648;

    // 0x1404e8fdf: mov rax, qword ptr [rbp - 0x98]
    rax = v4663;

    // 0x1404e8fee: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5409;

    // 0x1404e8ff5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5827;

    // 0x1404e8ff9: sub rdx, rdi
    rdx = t230;

    // 0x1404e9006: add rax, rdx
    rax = t231;

    // 0x1404e9009: or r13, r8
    r13 = v6657;

    // 0x1404e900c: imul r13, rax
    r13 = t232;

    // 0x1404e901d: add r13, rax
    r13 = t233;

    // 0x1404e9028: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5469;

    // 0x1404e902c: sub rax, rdx
    rax = v7011;

    // 0x1404e902f: imul rax, qword ptr [rbp - 0x48]
    rax = v7040;

    // 0x1404e9034: add rax, rdx
    rax = v7048;

    // 0x1404e9037: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3741;

    // 0x1404e903e: sub rdx, rax
    rdx = t234;

    // 0x1404e9041: imul rsi, rdx
    rsi = t235;

    // 0x1404e904f: mov r9, qword ptr [rbp - 0x38]
    r9 = v5396;

    // 0x1404e905a: sub rdx, rsi
    rdx = t236;

    // 0x1404e9067: add rdi, rdx
    rdi = t237;

    // 0x1404e907b: add rax, rsi
    rax = t238;

    // 0x1404e907e: sub rdx, rsi
    rdx = t239;

    // 0x1404e9085: add rax, rdi
    rax = v7122;

    // 0x1404e9088: sub rdx, rdi
    rdx = v7130;

    // 0x1404e9095: add rdi, rdx
    rdi = t240;

    // 0x1404e909c: add rdi, rax
    rdi = v7142;

    // 0x1404e90a7: mov rax, qword ptr [rbp - 0x130]
    rax = v4843;

    // 0x1404e90ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5422;

    // 0x1404e90b8: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4866;

    // 0x1404e90c3: add rdx, rsi
    rdx = v7202;

    // 0x1404e90c6: add rdx, qword ptr [rbp - 0x138]
    rdx = v4916;

    // 0x1404e90dd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6001;

    // 0x1404e90e4: mov rax, qword ptr [rbp - 0x50]
    rax = v6018;

    // 0x1404e90e8: imul rax, rdi
    rax = t241;

    // 0x1404e90ec: add rax, qword ptr [rbp - 0xb8]
    rax = t242;

    // 0x1404e90f3: mov rsi, rax
    rsi = v7252;

    // 0x1404e9100: imul rdi, rax
    rdi = t243;

    // 0x1404e9104: add rdi, qword ptr [rbp - 0x58]
    rdi = t244;

    // 0x1404e9112: mov r13, qword ptr [rbp - 0x110]
    r13 = v6062;

    // 0x1404e9119: imul rax, r13
    rax = t245;

    // 0x1404e9127: imul rdx, r13
    rdx = t246;

    // 0x1404e912b: add rax, rdi
    rax = t247;

    // 0x1404e912e: add rdx, rdi
    rdx = t248;

    // 0x1404e9135: sub rdx, rax
    rdx = v7298;

    // 0x1404e9138: add rax, rsi
    rax = v7260;

    // 0x1404e913f: add rax, rdx
    rax = v7318;

    // 0x1404e914a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4822;

    // 0x1404e9151: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5437;

    // 0x1404e9159: mov rax, qword ptr [rbp - 0x148]
    rax = v4799;

    // 0x1404e9163: add rdx, rsi
    rdx = v7353;

    // 0x1404e9166: add rdx, qword ptr [rbp - 0x150]
    rdx = v4933;

    // 0x1404e917d: sub r15, r14
    r15 = t249;

    // 0x1404e9180: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6671;

    // 0x1404e9187: lea rax, [r14 + rdx]
    rax = t250;

    // 0x1404e918b: sub r15, rdx
    r15 = t251;

    // 0x1404e9198: sub rdx, rax
    rdx = t252;

    // 0x1404e919f: sub r15, rdx
    r15 = v7414;

    // 0x1404e91ac: add rdi, r15
    rdi = t253;

    // 0x1404e91af: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5383;

    // 0x1404e91b3: add rax, rsi
    rax = t254;

    // 0x1404e91b6: add rax, rdx
    rax = v7456;

    // 0x1404e91c3: add rdx, rax
    rdx = t255;

    // 0x1404e91ca: add rdx, rdi
    rdx = v7474;

    // 0x1404e91ed: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6710;

    // 0x1404e91f1: sub rbx, rsi
    rbx = t256;

    // 0x1404e91fe: add rax, rbx
    rax = t257;

    // 0x1404e9205: sub rbx, rax
    rbx = v7536;

    // 0x1404e9212: add rdx, rbx
    rdx = t258;

    // 0x1404e9219: add r11, r9
    r11 = t259;

    // 0x1404e921c: add r11, qword ptr [rbp - 0x90]
    r11 = t260;

    // 0x1404e9223: add r11, qword ptr [rbp - 0x88]
    r11 = t261;

    // 0x1404e922a: add r11, qword ptr [rbp - 0x70]
    r11 = t262;

    // 0x1404e922e: add r11, rsi
    r11 = t263;

    // 0x1404e9231: add r11, rax
    r11 = v7612;

    // 0x1404e9234: add r11, rdx
    r11 = v7620;

    // 0x1404e9241: add rax, r11
    rax = t264;

    // 0x1404e9244: add rax, qword ptr [rbp - 0x10]
    rax = t265;

    // 0x1404e924f: pop rbp
    rbp = v2057;

    // 0x140481e9d: mov rsp, r12
    rsp = v6755;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6747;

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
    rax = v6931;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6950;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6963;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7019;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7172;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140481ead: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x1403dc023: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005fc37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005fc45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14005fc57: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14005fc69: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x73;
    *(uint8_t*)0x7fff001fefee = 0xa0;
    *(uint8_t*)0x7fff001fefed = 0xa0;
    *(uint8_t*)0x7fff001fefec = 0x80;
    *(uint8_t*)0x7fff001fefeb = 0x9e;
    *(uint8_t*)0x7fff001fefea = 0xb7;
    *(uint8_t*)0x7fff001fefe9 = 0xda;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14005fc7e: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xa7;
    *(uint8_t*)0x7fff001feff6 = 0x6d;
    *(uint8_t*)0x7fff001feff5 = 0x10;
    *(uint8_t*)0x7fff001feff4 = 0xc2;
    *(uint8_t*)0x7fff001feff3 = 0x58;
    *(uint8_t*)0x7fff001feff2 = 0xee;
    *(uint8_t*)0x7fff001feff1 = 0x3e;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1404e824b: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404e827f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2d04d498188550c5;

    // 0x1404e8285: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2861;

    // 0x1404e8298: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2d04d498188550c6;

    // 0x1404e82ad: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1404e82bb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x1404e82dc: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2963;

    // 0x1404e82ec: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xca050db7faae5d8c;

    // 0x1404e82f2: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1404e8301: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x142fa3c1b3a92f8;

    // 0x1404e830a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3027;

    // 0x1404e8379: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t350;
    *(uint8_t*)0x7fff001fed86 = t351;
    *(uint8_t*)0x7fff001fed85 = t352;
    *(uint8_t*)0x7fff001fed84 = t353;
    *(uint8_t*)0x7fff001fed83 = t354;
    *(uint8_t*)0x7fff001fed82 = t355;
    *(uint8_t*)0x7fff001fed81 = t356;
    *(uint64_t*)0x7fff001fed80 = v3151;

    // 0x1404e838d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t357;
    *(uint8_t*)0x7fff001fedd6 = t358;
    *(uint8_t*)0x7fff001fedd5 = t359;
    *(uint8_t*)0x7fff001fedd4 = t360;
    *(uint8_t*)0x7fff001fedd3 = t361;
    *(uint8_t*)0x7fff001fedd2 = t362;
    *(uint8_t*)0x7fff001fedd1 = t363;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1404e83b6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t364;
    *(uint8_t*)0x7fff001fedce = t365;
    *(uint8_t*)0x7fff001fedcd = t366;
    *(uint8_t*)0x7fff001fedcc = t367;
    *(uint8_t*)0x7fff001fedcb = t368;
    *(uint8_t*)0x7fff001fedca = t369;
    *(uint8_t*)0x7fff001fedc9 = t370;
    *(uint64_t*)0x7fff001fedc8 = v3127;

    // 0x1404e83c7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v3255;

    // 0x1404e840c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v3347;

    // 0x1404e841b: and ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x1404e841d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v3370;

    // 0x1404e8494: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v3396;

    // 0x1404e84c7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v3492;

    // 0x1404e851d: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2953;

    // 0x1404e8527: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3690;

    // 0x1404e853c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3388;

    // 0x1404e85b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t407;
    *(uint8_t*)0x7fff001fed4e = t408;
    *(uint8_t*)0x7fff001fed4d = t409;
    *(uint8_t*)0x7fff001fed4c = t410;
    *(uint8_t*)0x7fff001fed4b = t411;
    *(uint8_t*)0x7fff001fed4a = t412;
    *(uint8_t*)0x7fff001fed49 = t413;
    *(uint64_t*)0x7fff001fed48 = v3741;

    // 0x1404e85f4: and r12d, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x1404e85fa: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x1404e864a: cmp r13, rax
    *(bytes<0>*)<sym> = t415;

    // 0x1404e8650: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4058;

    // 0x1404e86c8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x768fb6dd58916d32;

    // 0x1404e86dc: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4071;

    // 0x1404e8705: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4193;

    // 0x1404e8716: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd3d64ee78715528;

    // 0x1404e875d: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x10209f3879e6073;

    // 0x1404e8763: movzx edx, r9b
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x1404e876b: and r10d, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1404e8776: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4413;

    // 0x1404e8781: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4433;

    // 0x1404e878b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t419;
    *(uint8_t*)0x7fff001fed8e = t420;
    *(uint8_t*)0x7fff001fed8d = t421;
    *(uint8_t*)0x7fff001fed8c = t422;
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint64_t*)0x7fff001fed88 = v4448;

    // 0x1404e879a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint8_t*)0x7fff001fed73 = t430;
    *(uint8_t*)0x7fff001fed72 = t431;
    *(uint8_t*)0x7fff001fed71 = t432;
    *(uint64_t*)0x7fff001fed70 = v4468;

    // 0x1404e87a4: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t433;
    *(uint8_t*)0x7fff001fedf6 = t434;
    *(uint8_t*)0x7fff001fedf5 = t435;
    *(uint8_t*)0x7fff001fedf4 = t436;
    *(uint8_t*)0x7fff001fedf3 = t437;
    *(uint8_t*)0x7fff001fedf2 = t438;
    *(uint8_t*)0x7fff001fedf1 = t439;
    *(uint64_t*)0x7fff001fedf0 = v4404;

    // 0x1404e87ab: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t440;
    *(uint8_t*)0x7fff001fed6e = t441;
    *(uint8_t*)0x7fff001fed6d = t442;
    *(uint8_t*)0x7fff001fed6c = t443;
    *(uint8_t*)0x7fff001fed6b = t444;
    *(uint8_t*)0x7fff001fed6a = t445;
    *(uint8_t*)0x7fff001fed69 = t446;
    *(uint64_t*)0x7fff001fed68 = v4504;

    // 0x1404e87b5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4522;

    // 0x1404e883e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4648;

    // 0x1404e884d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4663;

    // 0x1404e88d1: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t447;
    *(uint8_t*)0x7fff001fecee = t448;
    *(uint8_t*)0x7fff001feced = t449;
    *(uint8_t*)0x7fff001fecec = t450;
    *(uint8_t*)0x7fff001feceb = t451;
    *(uint8_t*)0x7fff001fecea = t452;
    *(uint8_t*)0x7fff001fece9 = t453;
    *(uint64_t*)0x7fff001fece8 = v4799;

    // 0x1404e88e5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t454;
    *(uint8_t*)0x7fff001fed86 = t455;
    *(uint8_t*)0x7fff001fed85 = t456;
    *(uint8_t*)0x7fff001fed84 = t457;
    *(uint8_t*)0x7fff001fed83 = t458;
    *(uint8_t*)0x7fff001fed82 = t459;
    *(uint8_t*)0x7fff001fed81 = t460;
    *(uint64_t*)0x7fff001fed80 = v4822;

    // 0x1404e88fc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t461;
    *(uint8_t*)0x7fff001fed06 = t462;
    *(uint8_t*)0x7fff001fed05 = t463;
    *(uint8_t*)0x7fff001fed04 = t464;
    *(uint8_t*)0x7fff001fed03 = t465;
    *(uint8_t*)0x7fff001fed02 = t466;
    *(uint8_t*)0x7fff001fed01 = t467;
    *(uint64_t*)0x7fff001fed00 = v4843;

    // 0x1404e8910: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t468;
    *(uint8_t*)0x7fff001fecf6 = t469;
    *(uint8_t*)0x7fff001fecf5 = t470;
    *(uint8_t*)0x7fff001fecf4 = t471;
    *(uint8_t*)0x7fff001fecf3 = t472;
    *(uint8_t*)0x7fff001fecf2 = t473;
    *(uint8_t*)0x7fff001fecf1 = t474;
    *(uint64_t*)0x7fff001fecf0 = v4866;

    // 0x1404e8943: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4916;

    // 0x1404e8955: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4933;

    // 0x1404e8966: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x142fa3c1b3a92f7;

    // 0x1404e8986: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4981;

    // 0x1404e8a06: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5052;

    // 0x1404e8a18: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e8a1f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x76744a;

    // 0x1404e8a5c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e8a6a: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e8a7d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x3f04b7c;

    // 0x1404e8a86: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x62;
    *(uint8_t*)0x7fff001fee0e = 0x6b;
    *(uint8_t*)0x7fff001fee0d = 0x43;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xec;
    *(uint8_t*)0x7fff001fee0a = 0x7a;
    *(uint8_t*)0x7fff001fee09 = 0x94;
    *(uint64_t*)0x7fff001fee08 = v5383;

    // 0x1404e8a91: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v5396;

    // 0x1404e8a9c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t475;
    *(uint8_t*)0x7fff001fed16 = t476;
    *(uint8_t*)0x7fff001fed15 = t477;
    *(uint8_t*)0x7fff001fed14 = t478;
    *(uint8_t*)0x7fff001fed13 = t479;
    *(uint8_t*)0x7fff001fed12 = t480;
    *(uint8_t*)0x7fff001fed11 = t481;
    *(uint64_t*)0x7fff001fed10 = v5409;

    // 0x1404e8aaa: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5422;

    // 0x1404e8abf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5437;

    // 0x1404e8aca: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xdd;
    *(uint8_t*)0x7fff001fed1e = 0xe6;
    *(uint8_t*)0x7fff001fed1d = 0x3f;
    *(uint8_t*)0x7fff001fed1c = 0x28;
    *(uint8_t*)0x7fff001fed1b = 0xca;
    *(uint8_t*)0x7fff001fed1a = 0x6;
    *(uint8_t*)0x7fff001fed19 = 0x2e;
    *(uint64_t*)0x7fff001fed18 = v5450;

    // 0x1404e8aea: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5469;

    // 0x1404e8b11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5522;

    // 0x1404e8b45: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb1;
    *(uint8_t*)0x7fff001ff00e = 0x5f;
    *(uint8_t*)0x7fff001ff00d = 0xc1;
    *(uint8_t*)0x7fff001ff00c = 0x2d;
    *(uint8_t*)0x7fff001ff00b = 0xf0;
    *(uint8_t*)0x7fff001ff00a = 0x76;
    *(uint8_t*)0x7fff001ff009 = 0x74;
    *(uint64_t*)0x7fff001ff008 = v5529;

    // 0x1404e8b80: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t482;
    *(uint8_t*)0x7fff001fedce = t483;
    *(uint8_t*)0x7fff001fedcd = t484;
    *(uint8_t*)0x7fff001fedcc = t485;
    *(uint8_t*)0x7fff001fedcb = t486;
    *(uint8_t*)0x7fff001fedca = t487;
    *(uint8_t*)0x7fff001fedc9 = t488;
    *(uint64_t*)0x7fff001fedc8 = v5650;

    // 0x1404e8bc9: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t489;
    *(uint8_t*)0x7fff001fed46 = t490;
    *(uint8_t*)0x7fff001fed45 = t491;
    *(uint8_t*)0x7fff001fed44 = t492;
    *(uint8_t*)0x7fff001fed43 = t493;
    *(uint8_t*)0x7fff001fed42 = t494;
    *(uint8_t*)0x7fff001fed41 = t495;
    *(uint64_t*)0x7fff001fed40 = v4738;

    // 0x1404e8c1b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x69;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0xe4;
    *(uint8_t*)0x7fff001fedd4 = 0x95;
    *(uint8_t*)0x7fff001fedd3 = 0x55;
    *(uint8_t*)0x7fff001fedd2 = 0x9f;
    *(uint8_t*)0x7fff001fedd1 = 0x97;
    *(uint64_t*)0x7fff001fedd0 = v5827;

    // 0x1404e8c61: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t496;
    *(uint8_t*)0x7fff001fee16 = t497;
    *(uint8_t*)0x7fff001fee15 = t498;
    *(uint8_t*)0x7fff001fee14 = t499;
    *(uint8_t*)0x7fff001fee13 = t500;
    *(uint8_t*)0x7fff001fee12 = t501;
    *(uint8_t*)0x7fff001fee11 = t502;
    *(uint64_t*)0x7fff001fee10 = v5908;

    // 0x1404e8c7e: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5957;

    // 0x1404e8c96: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t503;
    *(uint8_t*)0x7fff001fed7e = t504;
    *(uint8_t*)0x7fff001fed7d = t505;
    *(uint8_t*)0x7fff001fed7c = t506;
    *(uint8_t*)0x7fff001fed7b = t507;
    *(uint8_t*)0x7fff001fed7a = t508;
    *(uint8_t*)0x7fff001fed79 = t509;
    *(uint64_t*)0x7fff001fed78 = v5984;

    // 0x1404e8ca8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t510;
    *(uint8_t*)0x7fff001fed6e = t511;
    *(uint8_t*)0x7fff001fed6d = t512;
    *(uint8_t*)0x7fff001fed6c = t513;
    *(uint8_t*)0x7fff001fed6b = t514;
    *(uint8_t*)0x7fff001fed6a = t515;
    *(uint8_t*)0x7fff001fed69 = t516;
    *(uint64_t*)0x7fff001fed68 = v6001;

    // 0x1404e8cbd: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0x6b;
    *(uint8_t*)0x7fff001fede5 = 0x2b;
    *(uint8_t*)0x7fff001fede4 = 0x45;
    *(uint8_t*)0x7fff001fede3 = 0x47;
    *(uint8_t*)0x7fff001fede2 = 0x2d;
    *(uint8_t*)0x7fff001fede1 = 0x7e;
    *(uint64_t*)0x7fff001fede0 = v6018;

    // 0x1404e8cc5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v6031;

    // 0x1404e8cde: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t524;
    *(uint8_t*)0x7fff001fed26 = t525;
    *(uint8_t*)0x7fff001fed25 = t526;
    *(uint8_t*)0x7fff001fed24 = t527;
    *(uint8_t*)0x7fff001fed23 = t528;
    *(uint8_t*)0x7fff001fed22 = t529;
    *(uint8_t*)0x7fff001fed21 = t530;
    *(uint64_t*)0x7fff001fed20 = v6062;

    // 0x1404e8d81: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v6251;

    // 0x1404e8d99: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t538;
    *(uint8_t*)0x7fff001fed36 = t539;
    *(uint8_t*)0x7fff001fed35 = t540;
    *(uint8_t*)0x7fff001fed34 = t541;
    *(uint8_t*)0x7fff001fed33 = t542;
    *(uint8_t*)0x7fff001fed32 = t543;
    *(uint8_t*)0x7fff001fed31 = t544;
    *(uint64_t*)0x7fff001fed30 = v6294;

    // 0x1404e8da3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v6313;

    // 0x1404e8dd1: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6353;

    // 0x1404e8dfc: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0xb1;
    *(uint8_t*)0x7fff001fee2e = 0x5f;
    *(uint8_t*)0x7fff001fee2d = 0xc1;
    *(uint8_t*)0x7fff001fee2c = 0x2d;
    *(uint8_t*)0x7fff001fee2b = 0xf0;
    *(uint8_t*)0x7fff001fee2a = 0x76;
    *(uint8_t*)0x7fff001fee29 = 0x74;
    *(uint64_t*)0x7fff001fee28 = v6398;

    // 0x1404e8e7d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t552;
    *(uint8_t*)0x7fff001feda6 = t553;
    *(uint8_t*)0x7fff001feda5 = t554;
    *(uint8_t*)0x7fff001feda4 = t555;
    *(uint8_t*)0x7fff001feda3 = t556;
    *(uint8_t*)0x7fff001feda2 = t557;
    *(uint8_t*)0x7fff001feda1 = t558;
    *(uint64_t*)0x7fff001feda0 = v6539;

    // 0x1404e8e98: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t559;
    *(uint8_t*)0x7fff001fedae = t560;
    *(uint8_t*)0x7fff001fedad = t561;
    *(uint8_t*)0x7fff001fedac = t562;
    *(uint8_t*)0x7fff001fedab = t563;
    *(uint8_t*)0x7fff001fedaa = t564;
    *(uint8_t*)0x7fff001feda9 = t565;
    *(uint64_t*)0x7fff001feda8 = v6572;

    // 0x1404e8eb6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t566;
    *(uint8_t*)0x7fff001fedc6 = t567;
    *(uint8_t*)0x7fff001fedc5 = t568;
    *(uint8_t*)0x7fff001fedc4 = t569;
    *(uint8_t*)0x7fff001fedc3 = t570;
    *(uint8_t*)0x7fff001fedc2 = t571;
    *(uint8_t*)0x7fff001fedc1 = t572;
    *(uint64_t*)0x7fff001fedc0 = v6605;

    // 0x1404e8ec2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t573;
    *(uint8_t*)0x7fff001fed76 = t574;
    *(uint8_t*)0x7fff001fed75 = t575;
    *(uint8_t*)0x7fff001fed74 = t576;
    *(uint8_t*)0x7fff001fed73 = t577;
    *(uint8_t*)0x7fff001fed72 = t578;
    *(uint8_t*)0x7fff001fed71 = t579;
    *(uint64_t*)0x7fff001fed70 = v6624;

    // 0x1404e8ee7: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t580;
    *(uint8_t*)0x7fff001fed8e = t581;
    *(uint8_t*)0x7fff001fed8d = t582;
    *(uint8_t*)0x7fff001fed8c = t583;
    *(uint8_t*)0x7fff001fed8b = t584;
    *(uint8_t*)0x7fff001fed8a = t585;
    *(uint8_t*)0x7fff001fed89 = t586;
    *(uint64_t*)0x7fff001fed88 = v6671;

    // 0x1404e8f09: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t587;
    *(uint8_t*)0x7fff001fee1e = t588;
    *(uint8_t*)0x7fff001fee1d = t589;
    *(uint8_t*)0x7fff001fee1c = t590;
    *(uint8_t*)0x7fff001fee1b = t591;
    *(uint8_t*)0x7fff001fee1a = t592;
    *(uint8_t*)0x7fff001fee19 = t593;
    *(uint64_t*)0x7fff001fee18 = v6710;

    // 0x1404e8f34: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t594;
    *(uint8_t*)0x7fff001fee46 = t595;
    *(uint8_t*)0x7fff001fee45 = t596;
    *(uint8_t*)0x7fff001fee44 = t597;
    *(uint8_t*)0x7fff001fee43 = t598;
    *(uint8_t*)0x7fff001fee42 = t599;
    *(uint8_t*)0x7fff001fee41 = t600;
    *(uint64_t*)0x7fff001fee40 = v6757;

    // 0x1404e8f38: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t601;
    *(uint8_t*)0x7fff001fee4e = t602;
    *(uint8_t*)0x7fff001fee4d = t603;
    *(uint8_t*)0x7fff001fee4c = t604;
    *(uint8_t*)0x7fff001fee4b = t605;
    *(uint8_t*)0x7fff001fee4a = t606;
    *(uint8_t*)0x7fff001fee49 = t607;
    *(uint64_t*)0x7fff001fee48 = v6747;

    // 0x1404e8fc8: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t608;
    *(uint8_t*)0x7fff001fef36 = t609;
    *(uint8_t*)0x7fff001fef35 = t610;
    *(uint8_t*)0x7fff001fef34 = t611;
    *(uint8_t*)0x7fff001fef33 = t612;
    *(uint8_t*)0x7fff001fef32 = t613;
    *(uint8_t*)0x7fff001fef31 = t614;
    *(uint64_t*)0x7fff001fef30 = v6931;

    // 0x1404e8fd7: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6950;

    // 0x1404e8fe6: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6963;

    // 0x1404e9020: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t615;
    *(uint8_t*)0x7fff001fef96 = t616;
    *(uint8_t*)0x7fff001fef95 = t617;
    *(uint8_t*)0x7fff001fef94 = t618;
    *(uint8_t*)0x7fff001fef93 = t619;
    *(uint8_t*)0x7fff001fef92 = t620;
    *(uint8_t*)0x7fff001fef91 = t621;
    *(uint64_t*)0x7fff001fef90 = v7019;

    // 0x1404e909f: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t622;
    *(uint8_t*)0x7fff001fef9e = t623;
    *(uint8_t*)0x7fff001fef9d = t624;
    *(uint8_t*)0x7fff001fef9c = t625;
    *(uint8_t*)0x7fff001fef9b = t626;
    *(uint8_t*)0x7fff001fef9a = t627;
    *(uint8_t*)0x7fff001fef99 = t628;
    *(uint64_t*)0x7fff001fef98 = v7172;

    // 0x1404e90cd: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7214;

    // 0x1404e90d5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7195;

    // 0x1404e9142: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t629;
    *(uint8_t*)0x7fff001fefb6 = t630;
    *(uint8_t*)0x7fff001fefb5 = t631;
    *(uint8_t*)0x7fff001fefb4 = t632;
    *(uint8_t*)0x7fff001fefb3 = t633;
    *(uint8_t*)0x7fff001fefb2 = t634;
    *(uint8_t*)0x7fff001fefb1 = t635;
    *(uint64_t*)0x7fff001fefb0 = v7330;

    // 0x1404e916d: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7372;

    // 0x1404e9175: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7359;

    // 0x1404e91cd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefde = t637;
    *(uint8_t*)0x7fff001fefdd = t638;
    *(uint8_t*)0x7fff001fefdc = t639;
    *(uint8_t*)0x7fff001fefdb = t640;
    *(uint8_t*)0x7fff001fefda = t641;
    *(uint8_t*)0x7fff001fefd9 = t642;
    *(uint64_t*)0x7fff001fefd8 = v7486;

    // 0x1404e91e5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0x7f;
    *(uint64_t*)0x7fff001fefe0 = v7515;

    // 0x140481ea0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x140481ea5;

    // 0x140481ead: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x140481eb1;

    // 0xb15fc12df076744a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t643;
    *(uint8_t*)0xb15fc12df076744a = t643;

    // 0xb15fc12df076744c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t644;
    *(uint8_t*)0xb15fc12df076744a = t644;

    // 0xb15fc12df076744e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t645;
    *(uint8_t*)0xb15fc12df076744a = t645;

    // 0xb15fc12df0767450: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t646;
    *(uint8_t*)0xb15fc12df076744a = t646;

    // 0xb15fc12df0767452: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t647;
    *(uint8_t*)0xb15fc12df076744a = t647;

    // 0xb15fc12df0767454: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t648;
    *(uint8_t*)0xb15fc12df076744a = t648;

    // 0xb15fc12df0767456: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t649;
    *(uint8_t*)0xb15fc12df076744a = t649;

    // 0xb15fc12df0767458: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t650;
    *(uint8_t*)0xb15fc12df076744a = t650;

    // 0xb15fc12df076745a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t651;
    *(uint8_t*)0xb15fc12df076744a = t651;

    // 0xb15fc12df076745c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t652;
    *(uint8_t*)0xb15fc12df076744a = t652;

    // 0xb15fc12df076745e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t653;
    *(uint8_t*)0xb15fc12df076744a = t653;

    // 0xb15fc12df0767460: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t654;
    *(uint8_t*)0xb15fc12df076744a = t654;

    // 0xb15fc12df0767462: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t655;
    *(uint8_t*)0xb15fc12df076744a = t655;

    // 0xb15fc12df0767464: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t656;
    *(uint8_t*)0xb15fc12df076744a = t656;

    // 0xb15fc12df0767466: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t657;
    *(uint8_t*)0xb15fc12df076744a = t657;

    // 0xb15fc12df0767468: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t658;
    *(uint8_t*)0xb15fc12df076744a = t658;

    // 0xb15fc12df076746a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t659;
    *(uint8_t*)0xb15fc12df076744a = t659;

    // 0xb15fc12df076746c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t660;
    *(uint8_t*)0xb15fc12df076744a = t660;

    // 0xb15fc12df076746e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t661;
    *(uint8_t*)0xb15fc12df076744a = t661;

    // 0xb15fc12df0767470: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t662;
    *(uint8_t*)0xb15fc12df076744a = t662;

    // 0xb15fc12df0767472: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t663;
    *(uint8_t*)0xb15fc12df076744a = t663;

    // 0xb15fc12df0767474: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t664;
    *(uint8_t*)0xb15fc12df076744a = t664;

    // 0xb15fc12df0767476: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t665;
    *(uint8_t*)0xb15fc12df076744a = t665;

    // 0xb15fc12df0767478: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t666;
    *(uint8_t*)0xb15fc12df076744a = t666;

    // 0xb15fc12df076747a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t667;
    *(uint8_t*)0xb15fc12df076744a = t667;

    // 0xb15fc12df076747c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t668;
    *(uint8_t*)0xb15fc12df076744a = t668;

    // 0xb15fc12df076747e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t669;
    *(uint8_t*)0xb15fc12df076744a = t669;

    // 0xb15fc12df0767480: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t670;
    *(uint8_t*)0xb15fc12df076744a = t670;

    // 0xb15fc12df0767482: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t671;
    *(uint8_t*)0xb15fc12df076744a = t671;

    // 0xb15fc12df0767484: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t672;
    *(uint8_t*)0xb15fc12df076744a = t672;

    // 0xb15fc12df0767486: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t673;
    *(uint8_t*)0xb15fc12df076744a = t673;

    // 0xb15fc12df0767488: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t674;
    *(uint8_t*)0xb15fc12df076744a = t674;

    // 0xb15fc12df076748a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t675;
    *(uint8_t*)0xb15fc12df076744a = t675;

    // 0xb15fc12df076748c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t676;
    *(uint8_t*)0xb15fc12df076744a = t676;

    // 0xb15fc12df076748e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t677;
    *(uint8_t*)0xb15fc12df076744a = t677;

    // 0xb15fc12df0767490: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t678;
    *(uint8_t*)0xb15fc12df076744a = t678;

    // 0xb15fc12df0767492: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t679;
    *(uint8_t*)0xb15fc12df076744a = t679;

    // 0xb15fc12df0767494: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t680;
    *(uint8_t*)0xb15fc12df076744a = t680;

    // 0xb15fc12df0767496: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t681;
    *(uint8_t*)0xb15fc12df076744a = t681;

    // 0xb15fc12df0767498: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t682;
    *(uint8_t*)0xb15fc12df076744a = t682;

    // 0xb15fc12df076749a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t683;
    *(uint8_t*)0xb15fc12df076744a = t683;

    // 0xb15fc12df076749c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t684;
    *(uint8_t*)0xb15fc12df076744a = t684;

    // 0xb15fc12df076749e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t685;
    *(uint8_t*)0xb15fc12df076744a = t685;
```
