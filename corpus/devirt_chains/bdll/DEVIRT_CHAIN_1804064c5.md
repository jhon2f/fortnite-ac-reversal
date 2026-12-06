# Devirtualized pseudocode — chain bdll_1804064c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804064c5` |
| seed | `0xa58ff61f0b2a7fb9` |
| insns_emulated | `965` |
| expected_insns | `810` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 872 |
| raw mem_writes | 1072 |
| stmts after lifting | 1944 |
| constant-only writes before fold | 1020 |
| constant-only writes after fold  | 1020 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 517 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xfcf5b5687199eb9c
   r13 = 0x18f2e14
   rsp = 0x7fff001fef80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3424 ^ v3422)
    t2 = (v3426 * v3422)
    t3 = (v3437 >> 0x3c)
    t4 = (v3446 >> 0x20)
    t5 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
    t6 = (v3455 ^ v3433)
    t7 = (v3470 * v3422)
    t8 = (v3483 ^ v3481)
    t9 = (v3485 * v3481)
   t10 = (v3496 >> 0x3c)
   t11 = (v3505 >> 0x20)
   t12 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t13 = (v3514 ^ v3492)
   t14 = (v3521 * v3481)
   t15 = (v3528 ^ v3477)
   t16 = (v3539 ^ v3532)
   t17 = (v3550 ^ v3548)
   t18 = (v3552 * v3548)
   t19 = (v3563 >> 0x3c)
   t20 = (v3572 >> 0x20)
   t21 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t22 = (v3581 ^ v3559)
   t23 = (v3588 * v3548)
   t24 = (v3595 ^ v3477)
   t25 = (v3608 ^ v3606)
   t26 = (v3610 * v3606)
   t27 = (v3621 >> 0x3c)
   t28 = (v3630 >> 0x20)
   t29 = (v3632 >> (zext<64>(extract<7:0>(v3623)) & 0x3f))
   t30 = (v3646 ^ v3599)
   t31 = (v3648 | v3541)
   t32 = (v3639 ^ v3617)
   t33 = (v3662 * v3606)
   t34 = (v3669 ^ v3477)
   t35 = (v3680 ^ v3673)
   t36 = (v3682 | v3655)
   t37 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3734)
   t39 = (v3755 ^ v3753)
   t40 = (v3757 * v3753)
   t41 = (v3768 >> 0x3c)
   t42 = (v3777 >> 0x20)
   t43 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t44 = (v3786 ^ v3764)
   t45 = (v3793 * v3753)
   t46 = (v3800 ^ v3477)
   t47 = (v3824 - v3719)
   t48 = (v3840 + v3832)
   t49 = (v3852 ^ v3850)
   t50 = (v3854 * v3850)
   t51 = (v3865 >> 0x3c)
   t52 = (v3874 >> 0x20)
   t53 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
   t54 = (v3892 ^ v3890)
   t55 = (v3894 * v3890)
   t56 = (v3905 >> 0x3c)
   t57 = (v3914 >> 0x20)
   t58 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t59 = (v3883 ^ v3861)
   t60 = (v3930 * v3850)
   t61 = (v3923 ^ v3901)
   t62 = (v3941 * v3890)
   t63 = (v3948 ^ v3937)
   t64 = (v3959 ^ v3952)
   t65 = (v3970 ^ v3968)
   t66 = (v3972 * v3968)
   t67 = (v3983 >> 0x3c)
   t68 = (v3992 >> 0x20)
   t69 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t70 = (v4001 ^ v3979)
   t71 = (v4008 * v3968)
   t72 = (v4015 ^ v3937)
   t73 = (v4026 ^ v4019)
   t74 = (v4037 ^ v4035)
   t75 = (v4039 * v4035)
   t76 = (v4050 >> 0x3c)
   t77 = (v4059 >> 0x20)
   t78 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
   t79 = (v4028 | v3961)
   t80 = (v4068 ^ v4046)
   t81 = (v4082 * v4035)
   t82 = (v4089 ^ v3937)
   t83 = (v4100 ^ v4093)
   t84 = (v3842 * v3735)
   t85 = (v3719 + v4109)
   t86 = (v4158 - v4150)
   t87 = (v4102 | v4075)
   t88 = concat(0x0, ((v4197 == 1) ? 0x1 : 0x0))
   t89 = (v3420 ^ v4205)
   t90 = (v4207 * v4205)
   t91 = (v4218 >> 0x3c)
   t92 = (v4227 >> 0x20)
   t93 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t94 = (v4236 ^ v4214)
   t95 = (v4243 * v4205)
   t96 = (v4250 ^ v3937)
   t97 = (v4274 - v3719)
   t98 = (v4282 - v4109)
   t99 = (v4306 + v4298)
  t100 = (v4374 & v4372)
  t101 = (v4383 + v4359)
  t102 = (v4387 & v4372)
  t103 = (v4359 >> 0x22)
  t104 = zext<?>(v4418)
  t105 = (v4419 << 0x22)
  t106 = (v4427 | v4389)
  t107 = (v4443 ^ v4441)
  t108 = (v4445 * v4441)
  t109 = (v4456 >> 0x3c)
  t110 = (v4465 >> 0x20)
  t111 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
  t112 = (v4474 ^ v4452)
  t113 = (v4481 * v4441)
  t114 = (v4494 ^ v4492)
  t115 = (v4496 * v4492)
  t116 = (v4507 >> 0x3c)
  t117 = (v4516 >> 0x20)
  t118 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
  t119 = (v4525 ^ v4503)
  t120 = (v4532 * v4492)
  t121 = (v4488 ^ v4539)
  t122 = (v4550 ^ v4543)
  t123 = (v4561 ^ v4559)
  t124 = (v4563 * v4559)
  t125 = (v4574 >> 0x3c)
  t126 = (v4583 >> 0x20)
  t127 = (v4585 >> (zext<64>(extract<7:0>(v4576)) & 0x3f))
  t128 = (v4592 ^ v4570)
  t129 = (v4599 * v4559)
  t130 = (v4606 ^ v4539)
  t131 = (v4617 ^ v4610)
  t132 = (v4619 | v4552)
  t133 = concat(0x11d453894733ba, ((v4631 == 1) ? 0x1 : 0x0))
  t134 = (v4637 ^ v4635)
  t135 = (v4639 * v4635)
  t136 = (v4650 >> 0x3c)
  t137 = (v4659 >> 0x20)
  t138 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
  t139 = (v4668 ^ v4646)
  t140 = (v4675 * v4635)
  t141 = (v4682 ^ v4539)
  t142 = concat(0x0, ((v4715 == 1) ? 0x1 : 0x0))
  t143 = (v4872 ^ v4870)
  t144 = (v4874 * v4870)
  t145 = (v4885 >> 0x3c)
  t146 = (v4894 >> 0x20)
  t147 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
  t148 = (v4903 ^ v4881)
  t149 = (v4917 * v4870)
  t150 = (v4924 ^ v4539)
  t151 = (v4928 - v4150)
  t152 = (v4959 + v4951)
  t153 = (v4150 + v4717)
  t154 = (v4993 + v4985)
  t155 = (v5205 * v5198)
  t156 = (v5232 - v5234)
  t157 = (v5236 + v5223)
  t158 = (v5252 + v5244)
  t159 = (v5268 - v5275)
  t160 = (v5285 + v5277)
  t161 = (v5306 - v5234)
  t162 = (v5275 + v5335)
  t163 = (v5347 - v5335)
  t164 = -(v5355)
  t165 = (v5371 * v5169)
  t166 = (v5339 + v5379)
  t167 = (v5363 - v5379)
  t168 = (v5405 ^ v5403)
  t169 = (v5407 * v5403)
  t170 = (v5418 >> 0x3c)
  t171 = (v5427 >> 0x20)
  t172 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t173 = (v4434 ^ v5451)
  t174 = (v5453 * v5451)
  t175 = (v5464 >> 0x3c)
  t176 = (v5473 >> 0x20)
  t177 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
  t178 = (v5436 ^ v5414)
  t179 = (v5489 * v5403)
  t180 = (v5482 ^ v5460)
  t181 = (v5500 * v5451)
  t182 = (v5507 ^ v5496)
  t183 = (v5518 ^ v5511)
  t184 = (v5527 + v5520)
  t185 = (v5529 + v5230)
  t186 = (v5576 & v5554)
  t187 = (v5529 >> 0x22)
  t188 = zext<?>(v5620)
  t189 = (v5621 << 0x22)
  t190 = (v5578 - v5443)
  t191 = (v5647 + v5640)
  t192 = (v5688 - v5690)
  t193 = (v5824 + v5816)
  t194 = (v5826 * v3735)
  t195 = (v5838 ^ v5511)
  t196 = (v5840 + v5816)
  t197 = (v5857 - v5834)
  t198 = (v5847 - v5834)
  t199 = (v5895 + v5887)
  t200 = (v5927 + v5885)
  t201 = (v6004 * v5198)
  t202 = concat(extract<63:8>(v6016), 0x1)
  t203 = concat(0x71e13f, ((v4197 == 0) ? 0x1 : 0x0))
  t204 = concat(0x71e13f, (((v4197 == 0) ? 0x1 : 0x0) | 0x1))
  t205 = concat(0x71e13f, ((((v4197 == 0) ? 0x1 : 0x0) | 0x1) & 0xcd))
  t206 = (v6064 - v6062)
  t207 = zext<?>(v6075)
  t208 = (v6078 * v6066)
  t209 = (v6085 + v6062)
  t210 = (v6163 | v6165)
  t211 = (v6184 * v6167)
  t212 = (v6212 ^ v5511)
  t213 = (v6221 + v6214)
  t214 = (v6231 + v6223)
  t215 = (v6233 & v6241)
  t216 = (v6254 - v6192)
  t217 = (v6223 >> 0x22)
  t218 = zext<?>(v6293)
  t219 = (v6176 - v6192)
  t220 = (v6310 + v6250)
  t221 = (v6294 << 0x22)
  t222 = (v6318 + v6326)
  t223 = (v6347 + v6192)
  t224 = (v6420 + v6412)
  t225 = (v6422 * v6161)
  t226 = (v6453 - v6439)
  t227 = (v6463 - v6461)
  t228 = (v6479 + v6471)
  t229 = (v6493 + v6439)
  t230 = (v6509 + v6501)
  t231 = (v6538 + v4254)
  t232 = (v6643 * v6161)
  t233 = (v6633 - v6651)
  t234 = (v6663 + v6655)
  t235 = (v6685 + v6677)
  t236 = (v6699 + v6603)
  t237 = (v6735 + v6651)
  t238 = (v6775 + v6767)
  t239 = (v6777 + v5009)
  t240 = (v6995 * v6993)
  t241 = (v7001 >> 0x20)
  t242 = (v7010 >> 0x3c)
  t243 = zext<?>(v7021)
  t244 = (v7019 >> (zext<64>(extract<7:0>(v7012)) & 0x3f))
  t245 = (v7024 ^ v6997)
  t246 = (v7031 * v6993)
  t247 = (v7038 ^ v6991)
  t248 = (v6989 << 0x9)
  t249 = (v7049 | v6825)
  t250 = zext<?>(v7064)
  t251 = (v7003 >> (zext<64>(extract<7:0>(v7012)) & 0x3f))
  t252 = (v6997 ^ v7067)
  t253 = (v7074 * v6993)
  t254 = (v7081 ^ v6991)
  t255 = (v7092 * v7042)
  t256 = -(v7094)
  t257 = (v7110 * v7042)
  t258 = -(v7112)
  t259 = (v7128 * v7042)
  t260 = -(v7130)
  t261 = (v7146 * v7042)
  t262 = -(v7148)
  t263 = (v7164 * v7085)
  t264 = (v7170 ^ v6991)
  t265 = (v7172 ^ v7166)
  t266 = (v7186 * v7042)
  t267 = (v7192 - v7188)
  t268 = (v7256 * v7254)
  t269 = (v7262 >> 0x20)
  t270 = (v7271 >> 0x3c)
  t271 = (v7264 >> (zext<64>(extract<7:0>(v7273)) & 0x3f))
  t272 = (v7280 ^ v7258)
  t273 = (v7287 * v7254)
  t274 = (v7294 ^ v7179)
  t275 = (v7305 * v7298)
  t276 = (v7311 ^ v7307)
  t277 = (v7320 * v7298)
  t278 = (v7326 ^ v7322)
  t279 = (v7335 * v7298)
  t280 = (v7341 ^ v7337)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2247)
  t338 = extract<55:48>(v2247)
  t339 = extract<47:40>(v2247)
  t340 = extract<39:32>(v2247)
  t341 = extract<31:24>(v2247)
  t342 = extract<23:16>(v2247)
  t343 = extract<15:8>(v2247)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = (extract<31:0>(v3732) & 0x1)
  t366 = extract<63:56>(v3735)
  t367 = extract<55:48>(v3735)
  t368 = extract<47:40>(v3735)
  t369 = extract<39:32>(v3735)
  t370 = extract<31:24>(v3734)
  t371 = extract<23:16>(v3734)
  t372 = extract<15:8>(v3734)
  t373 = extract<63:56>(v3804)
  t374 = extract<55:48>(v3804)
  t375 = extract<47:40>(v3804)
  t376 = extract<39:32>(v3804)
  t377 = extract<31:24>(v3804)
  t378 = extract<23:16>(v3804)
  t379 = extract<15:8>(v3804)
  t380 = ((v4197 == 0) ? 0x1 : 0x0)
  t381 = extract<63:56>(v4254)
  t382 = extract<55:48>(v4254)
  t383 = extract<47:40>(v4254)
  t384 = extract<39:32>(v4254)
  t385 = extract<31:24>(v4254)
  t386 = extract<23:16>(v4254)
  t387 = extract<15:8>(v4254)
  t388 = extract<63:56>(v4359)
  t389 = extract<55:48>(v4359)
  t390 = extract<47:40>(v4359)
  t391 = extract<39:32>(v4359)
  t392 = extract<31:24>(v4359)
  t393 = extract<23:16>(v4359)
  t394 = extract<15:8>(v4359)
  t395 = (v4389 - v4376)
  t396 = ((0x3b94ecf7 + extract<31:0>(v4396)) + zext<?>(v4412))
  t397 = (v4693 - v4700)
  t398 = extract<63:56>(v4730)
  t399 = extract<55:48>(v4730)
  t400 = extract<47:40>(v4730)
  t401 = extract<39:32>(v4730)
  t402 = extract<31:24>(v4730)
  t403 = extract<23:16>(v4730)
  t404 = extract<15:8>(v4730)
  t405 = extract<63:56>(v4756)
  t406 = extract<55:48>(v4756)
  t407 = extract<47:40>(v4756)
  t408 = extract<39:32>(v4756)
  t409 = extract<31:24>(v4756)
  t410 = extract<23:16>(v4756)
  t411 = extract<15:8>(v4756)
  t412 = extract<63:56>(v4769)
  t413 = extract<55:48>(v4769)
  t414 = extract<47:40>(v4769)
  t415 = extract<39:32>(v4769)
  t416 = extract<31:24>(v4769)
  t417 = extract<23:16>(v4769)
  t418 = extract<15:8>(v4769)
  t419 = extract<63:56>(v4782)
  t420 = extract<55:48>(v4782)
  t421 = extract<47:40>(v4782)
  t422 = extract<39:32>(v4782)
  t423 = extract<31:24>(v4782)
  t424 = extract<23:16>(v4782)
  t425 = extract<15:8>(v4782)
  t426 = extract<63:56>(v4795)
  t427 = extract<55:48>(v4795)
  t428 = extract<47:40>(v4795)
  t429 = extract<39:32>(v4795)
  t430 = extract<31:24>(v4795)
  t431 = extract<23:16>(v4795)
  t432 = extract<15:8>(v4795)
  t433 = extract<63:56>(v5009)
  t434 = extract<55:48>(v5009)
  t435 = extract<47:40>(v5009)
  t436 = extract<39:32>(v5009)
  t437 = extract<31:24>(v5009)
  t438 = extract<23:16>(v5009)
  t439 = extract<15:8>(v5009)
  t440 = extract<63:56>(v5537)
  t441 = extract<55:48>(v5537)
  t442 = extract<47:40>(v5537)
  t443 = extract<39:32>(v5537)
  t444 = extract<31:24>(v5537)
  t445 = extract<23:16>(v5537)
  t446 = extract<15:8>(v5537)
  t447 = (v5578 - v5563)
  t448 = ((extract<31:0>(v5605) + 0x1fff) + zext<?>(v5614))
  t449 = extract<63:56>(v5211)
  t450 = extract<55:48>(v5211)
  t451 = extract<47:40>(v5211)
  t452 = extract<39:32>(v5211)
  t453 = extract<31:24>(v5211)
  t454 = extract<23:16>(v5211)
  t455 = extract<15:8>(v5211)
  t456 = extract<63:56>(v5667)
  t457 = extract<55:48>(v5667)
  t458 = extract<47:40>(v5667)
  t459 = extract<39:32>(v5667)
  t460 = extract<31:24>(v5667)
  t461 = extract<23:16>(v5667)
  t462 = extract<15:8>(v5667)
  t463 = extract<63:56>(v5981)
  t464 = extract<55:48>(v5981)
  t465 = extract<47:40>(v5981)
  t466 = extract<39:32>(v5981)
  t467 = extract<31:24>(v5981)
  t468 = extract<23:16>(v5981)
  t469 = extract<15:8>(v5981)
  t470 = extract<63:56>(v6016)
  t471 = extract<55:48>(v6016)
  t472 = extract<47:40>(v6016)
  t473 = extract<39:32>(v6016)
  t474 = extract<31:24>(v6016)
  t475 = extract<23:16>(v6016)
  t476 = extract<15:8>(v6016)
  t477 = ((((v4197 == 0) ? 0x1 : 0x0) | 0x1) & 0xcd)
  t478 = zext<?>(v6074)
  t479 = extract<63:56>(v6089)
  t480 = extract<55:48>(v6089)
  t481 = extract<47:40>(v6089)
  t482 = extract<39:32>(v6089)
  t483 = extract<31:24>(v6089)
  t484 = extract<23:16>(v6089)
  t485 = extract<15:8>(v6089)
  t486 = (v6250 - v5556)
  t487 = ((extract<31:0>(v6278) + 0x1fff) + zext<?>(v6287))
  t488 = extract<63:56>(v6375)
  t489 = extract<55:48>(v6375)
  t490 = extract<47:40>(v6375)
  t491 = extract<39:32>(v6375)
  t492 = extract<31:24>(v6375)
  t493 = extract<23:16>(v6375)
  t494 = extract<15:8>(v6375)
  t495 = extract<63:56>(v6519)
  t496 = extract<55:48>(v6519)
  t497 = extract<47:40>(v6519)
  t498 = extract<39:32>(v6519)
  t499 = extract<31:24>(v6519)
  t500 = extract<23:16>(v6519)
  t501 = extract<15:8>(v6519)
  t502 = extract<63:56>(v6841)
  t503 = extract<55:48>(v6841)
  t504 = extract<47:40>(v6841)
  t505 = extract<39:32>(v6841)
  t506 = extract<31:24>(v6841)
  t507 = extract<23:16>(v6841)
  t508 = extract<15:8>(v6841)
  t509 = extract<63:56>(v6845)
  t510 = extract<55:48>(v6845)
  t511 = extract<47:40>(v6845)
  t512 = extract<39:32>(v6845)
  t513 = extract<31:24>(v6845)
  t514 = extract<23:16>(v6845)
  t515 = extract<15:8>(v6845)
  t516 = extract<63:56>(v6865)
  t517 = extract<55:48>(v6865)
  t518 = extract<47:40>(v6865)
  t519 = extract<39:32>(v6865)
  t520 = extract<31:24>(v6865)
  t521 = extract<23:16>(v6865)
  t522 = extract<15:8>(v6865)
  t523 = extract<63:56>(v6861)
  t524 = extract<55:48>(v6861)
  t525 = extract<47:40>(v6861)
  t526 = extract<39:32>(v6861)
  t527 = extract<31:24>(v6861)
  t528 = extract<23:16>(v6861)
  t529 = extract<15:8>(v6861)
  t530 = extract<63:56>(v6819)
  t531 = extract<55:48>(v6819)
  t532 = extract<47:40>(v6819)
  t533 = extract<39:32>(v6819)
  t534 = extract<31:24>(v6819)
  t535 = extract<23:16>(v6819)
  t536 = extract<15:8>(v6819)
  t537 = extract<63:56>(v6853)
  t538 = extract<55:48>(v6853)
  t539 = extract<47:40>(v6853)
  t540 = extract<39:32>(v6853)
  t541 = extract<31:24>(v6853)
  t542 = extract<23:16>(v6853)
  t543 = extract<15:8>(v6853)
  t544 = extract<31:0>(v7012)
  t545 = extract<63:56>(v7056)
  t546 = extract<55:48>(v7056)
  t547 = extract<47:40>(v7056)
  t548 = extract<39:32>(v7056)
  t549 = extract<31:24>(v7056)
  t550 = extract<23:16>(v7056)
  t551 = extract<15:8>(v7056)
  t552 = extract<63:56>(v6991)
  t553 = extract<55:48>(v6991)
  t554 = extract<47:40>(v6991)
  t555 = extract<39:32>(v6991)
  t556 = extract<31:24>(v6991)
  t557 = extract<23:16>(v6991)
  t558 = extract<15:8>(v6991)
  t559 = (v7328 & v7313)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bbe679: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18155e303: mov rbp, rsp
    rbp = v2809;

    // 0x18155e30d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18155e319: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2755;

    // 0x18155e321: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x18155e329: mov r14, r12
    r14 = v2673;

    // 0x18155e3b2: add rcx, rax
    rcx = v2870;

    // 0x18155e3c3: mov rdi, r11
    rdi = v2844;

    // 0x18155e3cd: mov rcx, rdi
    rcx = v3018;

    // 0x18155e3d4: mov r10, rdi
    r10 = v3018;

    // 0x18155e3e8: mov r9, r11
    r9 = v2844;

    // 0x18155e3f2: mov rcx, r9
    rcx = v3058;

    // 0x18155e3f9: mov rax, r9
    rax = v3058;

    // 0x18155e41b: mov r8, r11
    r8 = v2844;

    // 0x18155e425: mov rcx, r8
    rcx = v3120;

    // 0x18155e42c: mov rdx, r8
    rdx = v3120;

    // 0x18155e44a: mov r8, r11
    r8 = v2844;

    // 0x18155e454: mov rcx, r8
    rcx = v3178;

    // 0x18155e45b: mov r9, r8
    r9 = v3178;

    // 0x18155e4b2: mov r9, r11
    r9 = v2844;

    // 0x18155e4bc: mov rcx, r9
    rcx = v3298;

    // 0x18155e4c3: mov r10, r9
    r10 = v3298;

    // 0x18155e50c: sub rax, rdi
    rax = v3406;

    // 0x18155e513: mov rdx, qword ptr [r14 + 0xb8]
    rdx = v2054;

    // 0x18155e524: mov r10, rdx
    r10 = v3420;

    // 0x18155e527: xor r10, r9
    r10 = t1;

    // 0x18155e52a: imul r10, r9
    r10 = t2;

    // 0x18155e52e: mov rcx, r10
    rcx = v3433;

    // 0x18155e531: shr rcx, 0x3c
    rcx = t3;

    // 0x18155e535: mov r8, r10
    r8 = v3433;

    // 0x18155e538: shr r8, 0x20
    r8 = t4;

    // 0x18155e53c: shr r8, cl
    r8 = t5;

    // 0x18155e53f: add rax, rdi
    rax = v3377;

    // 0x18155e542: xor r8, r10
    r8 = t6;

    // 0x18155e545: imul r8, r9
    r8 = t7;

    // 0x18155e553: mov r9, rdx
    r9 = v3420;

    // 0x18155e556: xor r9, rdi
    r9 = t8;

    // 0x18155e559: imul r9, rdi
    r9 = t9;

    // 0x18155e55d: mov rcx, r9
    rcx = v3492;

    // 0x18155e560: shr rcx, 0x3c
    rcx = t10;

    // 0x18155e564: mov r10, r9
    r10 = v3492;

    // 0x18155e567: shr r10, 0x20
    r10 = t11;

    // 0x18155e56b: shr r10, cl
    r10 = t12;

    // 0x18155e56e: xor r10, r9
    r10 = t13;

    // 0x18155e571: imul r10, rdi
    r10 = t14;

    // 0x18155e575: xor r10, r8
    r10 = t15;

    // 0x18155e582: xor rdi, r10
    rdi = t16;

    // 0x18155e58f: mov r11, rdx
    r11 = v3420;

    // 0x18155e592: xor r11, r10
    r11 = t17;

    // 0x18155e595: imul r11, r10
    r11 = t18;

    // 0x18155e599: mov rcx, r11
    rcx = v3559;

    // 0x18155e59c: shr rcx, 0x3c
    rcx = t19;

    // 0x18155e5a0: mov r9, r11
    r9 = v3559;

    // 0x18155e5a3: shr r9, 0x20
    r9 = t20;

    // 0x18155e5a7: shr r9, cl
    r9 = t21;

    // 0x18155e5aa: xor r9, r11
    r9 = t22;

    // 0x18155e5ad: imul r9, r10
    r9 = t23;

    // 0x18155e5b1: xor r9, r8
    r9 = t24;

    // 0x18155e5be: mov r11, rdx
    r11 = v3420;

    // 0x18155e5c1: xor r11, r10
    r11 = t25;

    // 0x18155e5c4: imul r11, r10
    r11 = t26;

    // 0x18155e5c8: mov rcx, r11
    rcx = v3617;

    // 0x18155e5cb: shr rcx, 0x3c
    rcx = t27;

    // 0x18155e5cf: mov rbx, r11
    rbx = v3617;

    // 0x18155e5d2: shr rbx, 0x20
    rbx = t28;

    // 0x18155e5d6: shr rbx, cl
    rbx = t29;

    // 0x18155e5e3: xor rcx, r9
    rcx = t30;

    // 0x18155e5e6: or rcx, rdi
    rcx = t31;

    // 0x18155e5e9: xor rbx, r11
    rbx = t32;

    // 0x18155e5ec: imul rbx, r10
    rbx = t33;

    // 0x18155e5f0: xor rbx, r8
    rbx = t34;

    // 0x18155e5fd: xor r9, rbx
    r9 = t35;

    // 0x18155e614: sub rdi, rax
    rdi = v3709;

    // 0x18155e617: imul rdi, r10
    rdi = v3711;

    // 0x18155e61b: or r9, rcx
    r9 = t36;

    // 0x18155e624: sete r14b
    r14 = t37;

    // 0x18155e628: and r14d, esi
    r14 = t38;

    // 0x18155e639: mov r9, rdx
    r9 = v3420;

    // 0x18155e63c: xor r9, rsi
    r9 = t39;

    // 0x18155e63f: imul r9, rsi
    r9 = t40;

    // 0x18155e643: mov rcx, r9
    rcx = v3764;

    // 0x18155e646: shr rcx, 0x3c
    rcx = t41;

    // 0x18155e64a: mov r10, r9
    r10 = v3764;

    // 0x18155e64d: shr r10, 0x20
    r10 = t42;

    // 0x18155e651: shr r10, cl
    r10 = t43;

    // 0x18155e654: xor r10, r9
    r10 = t44;

    // 0x18155e657: imul r10, rsi
    r10 = t45;

    // 0x18155e65b: xor r10, r8
    r10 = t46;

    // 0x18155e665: mov rcx, r10
    rcx = v3804;

    // 0x18155e668: sub rcx, rax
    rcx = v3822;

    // 0x18155e66b: sub rcx, rdi
    rcx = t47;

    // 0x18155e678: add r9, rcx
    r9 = t48;

    // 0x18155e685: mov r8, rdx
    r8 = v3420;

    // 0x18155e688: xor r8, rsi
    r8 = t49;

    // 0x18155e68b: imul r8, rsi
    r8 = t50;

    // 0x18155e68f: mov rcx, r8
    rcx = v3861;

    // 0x18155e692: shr rcx, 0x3c
    rcx = t51;

    // 0x18155e696: mov r10, r8
    r10 = v3861;

    // 0x18155e699: shr r10, 0x20
    r10 = t52;

    // 0x18155e69d: shr r10, cl
    r10 = t53;

    // 0x18155e6aa: mov rbx, rdx
    rbx = v3420;

    // 0x18155e6ad: xor rbx, r11
    rbx = t54;

    // 0x18155e6b0: imul rbx, r11
    rbx = t55;

    // 0x18155e6b4: mov rcx, rbx
    rcx = v3901;

    // 0x18155e6b7: shr rcx, 0x3c
    rcx = t56;

    // 0x18155e6bb: mov r15, rbx
    r15 = v3901;

    // 0x18155e6be: shr r15, 0x20
    r15 = t57;

    // 0x18155e6c2: shr r15, cl
    r15 = t58;

    // 0x18155e6c5: xor r10, r8
    r10 = t59;

    // 0x18155e6c8: imul r10, rsi
    r10 = t60;

    // 0x18155e6cc: xor r15, rbx
    r15 = t61;

    // 0x18155e6cf: imul r15, r11
    r15 = t62;

    // 0x18155e6d3: xor r15, r10
    r15 = t63;

    // 0x18155e6e0: xor r8, r15
    r8 = t64;

    // 0x18155e6ed: mov r11, rdx
    r11 = v3420;

    // 0x18155e6f0: xor r11, rsi
    r11 = t65;

    // 0x18155e6f3: imul r11, rsi
    r11 = t66;

    // 0x18155e6f7: mov rcx, r11
    rcx = v3979;

    // 0x18155e6fa: shr rcx, 0x3c
    rcx = t67;

    // 0x18155e6fe: mov rbx, r11
    rbx = v3979;

    // 0x18155e701: shr rbx, 0x20
    rbx = t68;

    // 0x18155e705: shr rbx, cl
    rbx = t69;

    // 0x18155e708: xor rbx, r11
    rbx = t70;

    // 0x18155e70b: imul rbx, rsi
    rbx = t71;

    // 0x18155e70f: xor rbx, r10
    rbx = t72;

    // 0x18155e71c: xor rsi, rbx
    rsi = t73;

    // 0x18155e729: mov rbx, rdx
    rbx = v3420;

    // 0x18155e72c: xor rbx, r11
    rbx = t74;

    // 0x18155e72f: imul rbx, r11
    rbx = t75;

    // 0x18155e733: mov rcx, rbx
    rcx = v4046;

    // 0x18155e736: shr rcx, 0x3c
    rcx = t76;

    // 0x18155e73a: mov r15, rbx
    r15 = v4046;

    // 0x18155e73d: shr r15, 0x20
    r15 = t77;

    // 0x18155e741: shr r15, cl
    r15 = t78;

    // 0x18155e744: or rsi, r8
    rsi = t79;

    // 0x18155e747: xor r15, rbx
    r15 = t80;

    // 0x18155e74a: imul r15, r11
    r15 = t81;

    // 0x18155e74e: xor r15, r10
    r15 = t82;

    // 0x18155e75b: xor rcx, r15
    rcx = t83;

    // 0x18155e75e: imul r9, r14
    r9 = t84;

    // 0x18155e76e: mov r14, r13
    r14 = v2846;

    // 0x18155e778: lea r11, [rdi + r9]
    r11 = t85;

    // 0x18155e77c: add r11, rax
    r11 = v4148;

    // 0x18155e789: sub r15, r11
    r15 = t86;

    // 0x18155e79a: or rcx, rsi
    rcx = t87;

    // 0x18155e79d: sete bl
    rbx = t88;

    // 0x18155e7ae: xor rdx, rsi
    rdx = t89;

    // 0x18155e7b1: imul rdx, rsi
    rdx = t90;

    // 0x18155e7b5: mov rcx, rdx
    rcx = v4214;

    // 0x18155e7b8: shr rcx, 0x3c
    rcx = t91;

    // 0x18155e7bc: mov r8, rdx
    r8 = v4214;

    // 0x18155e7bf: shr r8, 0x20
    r8 = t92;

    // 0x18155e7c3: shr r8, cl
    r8 = t93;

    // 0x18155e7c6: xor r8, rdx
    r8 = t94;

    // 0x18155e7c9: imul r8, rsi
    r8 = t95;

    // 0x18155e7cd: xor r8, r10
    r8 = t96;

    // 0x18155e7d7: mov rcx, r8
    rcx = v4254;

    // 0x18155e7da: sub rcx, rax
    rcx = v4272;

    // 0x18155e7dd: sub rcx, rdi
    rcx = t97;

    // 0x18155e7e0: sub rcx, r9
    rcx = t98;

    // 0x18155e7e3: sub rcx, r15
    rcx = v4290;

    // 0x18155e7f0: add r13, rcx
    r13 = t99;

    // 0x18155e818: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x18155e81c: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2058;

    // 0x18155e834: mov rax, rdx
    rax = v4359;

    // 0x18155e837: and rax, rsi
    rax = t100;

    // 0x18155e83f: lea rcx, [r8 + rdx]
    rcx = t101;

    // 0x18155e843: and rcx, rsi
    rcx = t102;

    // 0x18155e846: shr rdx, 0x22
    rdx = t103;

    // 0x18155e851: adc r8d, edx
    r8 = t104;

    // 0x18155e854: shl r8, 0x22
    r8 = t105;

    // 0x18155e858: or r8, rcx
    r8 = t106;

    // 0x18155e865: mov rsi, r8
    rsi = v4434;

    // 0x18155e868: xor rsi, rax
    rsi = t107;

    // 0x18155e86b: imul rsi, rax
    rsi = t108;

    // 0x18155e86f: mov rcx, rsi
    rcx = v4452;

    // 0x18155e872: shr rcx, 0x3c
    rcx = t109;

    // 0x18155e876: mov rdx, rsi
    rdx = v4452;

    // 0x18155e879: shr rdx, 0x20
    rdx = t110;

    // 0x18155e87d: shr rdx, cl
    rdx = t111;

    // 0x18155e880: xor rdx, rsi
    rdx = t112;

    // 0x18155e883: imul rdx, rax
    rdx = t113;

    // 0x18155e891: mov r9, r8
    r9 = v4434;

    // 0x18155e894: xor r9, rsi
    r9 = t114;

    // 0x18155e897: imul r9, rsi
    r9 = t115;

    // 0x18155e89b: mov rcx, r9
    rcx = v4503;

    // 0x18155e89e: shr rcx, 0x3c
    rcx = t116;

    // 0x18155e8a2: mov rax, r9
    rax = v4503;

    // 0x18155e8a5: shr rax, 0x20
    rax = t117;

    // 0x18155e8a9: shr rax, cl
    rax = t118;

    // 0x18155e8ac: xor rax, r9
    rax = t119;

    // 0x18155e8af: imul rax, rsi
    rax = t120;

    // 0x18155e8b3: xor rdx, rax
    rdx = t121;

    // 0x18155e8c0: xor rsi, rdx
    rsi = t122;

    // 0x18155e8cd: mov r9, r8
    r9 = v4434;

    // 0x18155e8d0: xor r9, rdx
    r9 = t123;

    // 0x18155e8d3: imul r9, rdx
    r9 = t124;

    // 0x18155e8d7: mov rcx, r9
    rcx = v4570;

    // 0x18155e8da: shr rcx, 0x3c
    rcx = t125;

    // 0x18155e8de: mov r10, r9
    r10 = v4570;

    // 0x18155e8e1: shr r10, 0x20
    r10 = t126;

    // 0x18155e8e5: shr r10, cl
    r10 = t127;

    // 0x18155e8e8: xor r10, r9
    r10 = t128;

    // 0x18155e8eb: imul r10, rdx
    r10 = t129;

    // 0x18155e8ef: xor r10, rax
    r10 = t130;

    // 0x18155e8fc: xor rcx, r10
    rcx = t131;

    // 0x18155e8ff: or rcx, rsi
    rcx = t132;

    // 0x18155e902: sete dl
    rdx = t133;

    // 0x18155e90f: mov r9, r8
    r9 = v4434;

    // 0x18155e912: xor r9, rsi
    r9 = t134;

    // 0x18155e915: imul r9, rsi
    r9 = t135;

    // 0x18155e919: mov rcx, r9
    rcx = v4646;

    // 0x18155e91c: shr rcx, 0x3c
    rcx = t136;

    // 0x18155e920: mov r10, r9
    r10 = v4646;

    // 0x18155e923: shr r10, 0x20
    r10 = t137;

    // 0x18155e927: shr r10, cl
    r10 = t138;

    // 0x18155e92a: xor r10, r9
    r10 = t139;

    // 0x18155e92d: imul r10, rsi
    r10 = t140;

    // 0x18155e934: xor r10, rax
    r10 = t141;

    // 0x18155e946: mov r9, qword ptr [r14]
    r9 = v2710;

    // 0x18155e950: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x18155e958: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x18155e963: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x18155e96b: mov rcx, qword ptr [r14 + 0x80]
    rcx = v2049;

    // 0x18155e979: mov rcx, qword ptr [r14 + 0xc8]
    rcx = v2051;

    // 0x18155e987: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2247;

    // 0x18155e995: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2411;

    // 0x18155e9a3: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x18155e9b1: mov rcx, qword ptr [r14 + 0x1a0]
    rcx = v2742;

    // 0x18155e9c6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2988;

    // 0x18155e9d5: sete dil
    rdi = t142;

    // 0x18155e9d9: mov rdx, rdi
    rdx = v4864;

    // 0x18155e9ea: mov rdi, r8
    rdi = v4434;

    // 0x18155e9ed: xor rdi, r10
    rdi = t143;

    // 0x18155e9f0: imul rdi, r10
    rdi = t144;

    // 0x18155e9f4: mov rcx, rdi
    rcx = v4881;

    // 0x18155e9f7: shr rcx, 0x3c
    rcx = t145;

    // 0x18155e9fb: mov r14, rdi
    r14 = v4881;

    // 0x18155e9fe: shr r14, 0x20
    r14 = t146;

    // 0x18155ea02: shr r14, cl
    r14 = t147;

    // 0x18155ea07: xor r14, rdi
    r14 = t148;

    // 0x18155ea0a: imul r14, r10
    r14 = t149;

    // 0x18155ea0e: xor r14, rax
    r14 = t150;

    // 0x18155ea11: sub r14, r11
    r14 = t151;

    // 0x18155ea14: sub r14, r15
    r14 = v4935;

    // 0x18155ea17: sub r14, r13
    r14 = v4943;

    // 0x18155ea24: add rax, r14
    rax = t152;

    // 0x18155ea27: add r11, r9
    r11 = t153;

    // 0x18155ea2a: add r11, r15
    r11 = v4969;

    // 0x18155ea2d: add r11, r13
    r11 = v4977;

    // 0x18155ea3a: add rcx, r11
    rcx = t154;

    // 0x18155ea41: mov r13, rdx
    r13 = v4910;

    // 0x18155ea44: add rcx, rax
    rcx = v4995;

    // 0x18155ea52: mov rax, rcx
    rax = v5028;

    // 0x18155ea55: or rax, rsi
    rax = v5030;

    // 0x18155ea58: add rsi, rcx
    rsi = v5030;

    // 0x18155ea5e: lea rdi, [rcx + rax]
    rdi = v5049;

    // 0x18155ea88: or rax, rcx
    rax = v5086;

    // 0x18155ea9b: or r14, qword ptr [rbp - 0x18]
    r14 = v2962;

    // 0x18155ea9f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4730;

    // 0x18155eaa3: sub rsi, rax
    rsi = v5150;

    // 0x18155eaa6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4335;

    // 0x18155eaaa: or rcx, qword ptr [rbp - 0x70]
    rcx = v4168;

    // 0x18155eaae: mov r10, qword ptr [rbp - 0x40]
    r10 = v3735;

    // 0x18155eab2: or r14, r10
    r14 = v5169;

    // 0x18155eab5: or r14, rcx
    r14 = v5171;

    // 0x18155eab8: mov rdx, rcx
    rdx = v5162;

    // 0x18155eabf: or r14, r13
    r14 = v5178;

    // 0x18155eac2: mov r9, rsi
    r9 = v5152;

    // 0x18155eac5: imul r9, r14
    r9 = t155;

    // 0x18155eac9: add r9, rax
    r9 = v5207;

    // 0x18155ead6: mov r12, qword ptr [rbp - 0x58]
    r12 = v2846;

    // 0x18155eadd: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x18155eae1: mov rsi, r15
    rsi = v5230;

    // 0x18155eae4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4756;

    // 0x18155eae8: sub rsi, rbx
    rsi = t156;

    // 0x18155eaeb: add rsi, rax
    rsi = t157;

    // 0x18155eaf8: add rcx, rsi
    rcx = t158;

    // 0x18155eb0d: lea rax, [rcx + rbx]
    rax = v5234;

    // 0x18155eb11: sub rsi, rax
    rsi = t159;

    // 0x18155eb1e: add rdi, rsi
    rdi = t160;

    // 0x18155eb3f: sub r11, rbx
    r11 = t161;

    // 0x18155eb42: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3691;

    // 0x18155eb46: imul rdi, rbx
    rdi = v5287;

    // 0x18155eb4a: add rax, rdi
    rax = t162;

    // 0x18155eb4d: sub r11, rcx
    r11 = v5325;

    // 0x18155eb50: add rcx, rdi
    rcx = v5335;

    // 0x18155eb53: sub r11, rdi
    r11 = t163;

    // 0x18155eb56: neg rcx
    rcx = t164;

    // 0x18155eb59: imul rcx, r10
    rcx = t165;

    // 0x18155eb5d: add rax, rcx
    rax = t166;

    // 0x18155eb60: sub r11, rcx
    r11 = t167;

    // 0x18155eb71: mov r10, r8
    r10 = v4434;

    // 0x18155eb74: xor r10, rdi
    r10 = t168;

    // 0x18155eb77: imul r10, rdi
    r10 = t169;

    // 0x18155eb7b: mov rcx, r10
    rcx = v5414;

    // 0x18155eb7e: shr rcx, 0x3c
    rcx = t170;

    // 0x18155eb82: mov rsi, r10
    rsi = v5414;

    // 0x18155eb85: shr rsi, 0x20
    rsi = t171;

    // 0x18155eb89: shr rsi, cl
    rsi = t172;

    // 0x18155eb8c: add r11, rax
    r11 = v5383;

    // 0x18155eb99: xor r8, rax
    r8 = t173;

    // 0x18155eb9c: imul r8, rax
    r8 = t174;

    // 0x18155eba0: mov rcx, r8
    rcx = v5460;

    // 0x18155eba3: shr rcx, 0x3c
    rcx = t175;

    // 0x18155eba7: mov rdx, r8
    rdx = v5460;

    // 0x18155ebaa: shr rdx, 0x20
    rdx = t176;

    // 0x18155ebae: shr rdx, cl
    rdx = t177;

    // 0x18155ebb1: xor rsi, r10
    rsi = t178;

    // 0x18155ebb4: imul rsi, rdi
    rsi = t179;

    // 0x18155ebb8: xor rdx, r8
    rdx = t180;

    // 0x18155ebbb: imul rdx, rax
    rdx = t181;

    // 0x18155ebbf: xor rdx, rsi
    rdx = t182;

    // 0x18155ebcc: xor rax, rdx
    rax = t183;

    // 0x18155ebd9: add rcx, rax
    rcx = t184;

    // 0x18155ebdc: mov rax, qword ptr [rbp - 0x20]
    rax = v5009;

    // 0x18155ebe0: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x18155ebe7: mov rax, r15
    rax = v5230;

    // 0x18155ebf7: mov r10, rax
    r10 = v5556;

    // 0x18155ebfe: lea rax, [rcx + r15]
    rax = t185;

    // 0x18155ec02: and rax, rsi
    rax = t186;

    // 0x18155ec05: mov rsi, r15
    rsi = v5230;

    // 0x18155ec10: shr rcx, 0x22
    rcx = t187;

    // 0x18155ec17: adc ecx, esi
    rcx = t188;

    // 0x18155ec1d: shl rcx, 0x22
    rcx = t189;

    // 0x18155ec21: sub rax, r11
    rax = t190;

    // 0x18155ec24: add rax, rcx
    rax = t191;

    // 0x18155ec2b: add rax, r11
    rax = v5443;

    // 0x18155ec32: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4769;

    // 0x18155ec39: mov rax, rcx
    rax = v5686;

    // 0x18155ec3c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4834;

    // 0x18155ec40: sub rax, rdi
    rax = t192;

    // 0x18155ec43: mov r9, qword ptr [rbp - 0x28]
    r9 = v3388;

    // 0x18155ec4b: lea rsi, [rax + rdi]
    rsi = v5690;

    // 0x18155ec5d: mov r8, rdi
    r8 = v5710;

    // 0x18155ec68: add r11, r8
    r11 = v5714;

    // 0x18155eca8: sub r11, rdi
    r11 = v5722;

    // 0x18155ecb2: sub r11, r15
    r11 = v5776;

    // 0x18155ecb8: imul rax, rbx
    rax = v5804;

    // 0x18155ecbf: mov r8, rcx
    r8 = v5686;

    // 0x18155ecc2: add r8, r11
    r8 = t193;

    // 0x18155ecc5: imul r8, qword ptr [rbp - 0x40]
    r8 = t194;

    // 0x18155ecd4: xor r9, rdx
    r9 = t195;

    // 0x18155ecd7: add r9, r11
    r9 = t196;

    // 0x18155ecda: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5306;

    // 0x18155ece1: sub r11, r8
    r11 = t197;

    // 0x18155ece9: sub r9, r8
    r9 = t198;

    // 0x18155ecec: mov r10, r8
    r10 = v5834;

    // 0x18155ecef: sub r9, r11
    r9 = v5877;

    // 0x18155ecfc: add r8, r9
    r8 = t199;

    // 0x18155ed0d: add r9, rdi
    r9 = v5907;

    // 0x18155ed10: add r9, r15
    r9 = v5911;

    // 0x18155ed16: add r9, r10
    r9 = t200;

    // 0x18155ed19: add r9, r11
    r9 = v5935;

    // 0x18155ed29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4851;

    // 0x18155ed33: add r9, r8
    r9 = v5943;

    // 0x18155ed36: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x18155ed42: mov rax, qword ptr [rbp - 0xa8]
    rax = v4782;

    // 0x18155ed49: sub rax, rdi
    rax = v6002;

    // 0x18155ed4c: imul rax, r14
    rax = t201;

    // 0x18155ed50: add rax, rdi
    rax = v6012;

    // 0x18155ed5b: mov al, byte ptr [rbp - 2]
    rax = t202;

    // 0x18155ed5e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5123;

    // 0x18155ed68: mov cl, byte ptr [rbp - 1]
    rcx = t203;

    // 0x18155ed6b: or cl, al
    rcx = t204;

    // 0x18155ed6d: and cl, sil
    rcx = t205;

    // 0x18155ed70: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4359;

    // 0x18155ed77: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4795;

    // 0x18155ed7e: sub r8, rdi
    r8 = t206;

    // 0x18155ed81: movzx eax, cl
    rax = t207;

    // 0x18155ed84: or eax, r13d
    rax = t207;

    // 0x18155ed87: imul rax, r8
    rax = t208;

    // 0x18155ed8b: add rax, rdi
    rax = t209;

    // 0x18155ed96: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4808;

    // 0x18155ed9d: mov rax, r10
    rax = v6108;

    // 0x18155eda0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4821;

    // 0x18155edaa: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3388;

    // 0x18155edb2: lea rcx, [rax + rbx]
    rcx = v6112;

    // 0x18155edc8: mov r14, qword ptr [rbp - 0x78]
    r14 = v3359;

    // 0x18155edcc: mov rdi, r14
    rdi = v6138;

    // 0x18155edcf: or rdi, rsi
    rdi = v6122;

    // 0x18155edde: mov r11, qword ptr [rbp - 0x40]
    r11 = v3735;

    // 0x18155ede2: mov rax, r11
    rax = v6161;

    // 0x18155ede5: mov r15, qword ptr [rbp - 0x60]
    r15 = v3691;

    // 0x18155ede9: or rax, r15
    rax = t210;

    // 0x18155edec: lea r9, [r8 + rbx]
    r9 = v6153;

    // 0x18155edf0: sub r9, rdi
    r9 = v6174;

    // 0x18155edf3: add r10, r9
    r10 = v6176;

    // 0x18155edf6: imul r10, rax
    r10 = t211;

    // 0x18155edfe: add rbx, r8
    rbx = v6196;

    // 0x18155ee0b: xor rax, rdx
    rax = t212;

    // 0x18155ee18: add rdx, rax
    rdx = t213;

    // 0x18155ee1b: mov rax, qword ptr [rbp - 0x50]
    rax = v2831;

    // 0x18155ee1f: add rax, rdx
    rax = t214;

    // 0x18155ee2c: and rax, rsi
    rax = t215;

    // 0x18155ee2f: mov rsi, rax
    rsi = v6243;

    // 0x18155ee32: mov rax, rbx
    rax = v6204;

    // 0x18155ee35: sub rax, rdi
    rax = v6252;

    // 0x18155ee38: sub rax, r10
    rax = t216;

    // 0x18155ee3b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5162;

    // 0x18155ee43: mov r8, rax
    r8 = v6272;

    // 0x18155ee46: shr rdx, 0x22
    rdx = t217;

    // 0x18155ee4e: adc edx, dword ptr [rbp - 0x38]
    rdx = t218;

    // 0x18155ee51: sub r9, r10
    r9 = t219;

    // 0x18155ee54: sub r9, rax
    r9 = v6302;

    // 0x18155ee57: add r9, rsi
    r9 = t220;

    // 0x18155ee5a: shl rdx, 0x22
    rdx = t221;

    // 0x18155ee5e: add r9, rdx
    r9 = t222;

    // 0x18155ee6f: add rax, rdi
    rax = v6343;

    // 0x18155ee72: add rax, r10
    rax = t223;

    // 0x18155ee75: add rax, r8
    rax = v6355;

    // 0x18155ee7c: add rax, r9
    rax = v6363;

    // 0x18155ee98: mov rdi, r14
    rdi = v6138;

    // 0x18155ee9f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3804;

    // 0x18155eea6: sub rdx, rax
    rdx = v6410;

    // 0x18155eeb3: add rcx, rdx
    rcx = t224;

    // 0x18155eec4: imul rcx, r11
    rcx = t225;

    // 0x18155eec8: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4743;

    // 0x18155eed2: sub rdx, rax
    rdx = v6445;

    // 0x18155eed5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4717;

    // 0x18155eedc: sub rdx, rcx
    rdx = t226;

    // 0x18155eedf: sub rdx, r8
    rdx = t227;

    // 0x18155eeec: add rsi, rdx
    rsi = t228;

    // 0x18155eef3: add rax, r8
    rax = v6461;

    // 0x18155eef6: add rax, rcx
    rax = t229;

    // 0x18155ef03: add rcx, rax
    rcx = t230;

    // 0x18155ef06: add rcx, rsi
    rcx = v6511;

    // 0x18155ef1b: add rax, qword ptr [rbp - 0xd8]
    rax = t231;

    // 0x18155ef22: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4335;

    // 0x18155ef3a: add rcx, rax
    rcx = v6564;

    // 0x18155ef6b: lea rdx, [rcx + rdi]
    rdx = v6603;

    // 0x18155ef74: sub rcx, rdx
    rcx = v6599;

    // 0x18155ef81: add rsi, rcx
    rsi = v6619;

    // 0x18155ef84: imul rsi, r15
    rsi = v6621;

    // 0x18155ef98: imul r8, r11
    r8 = t232;

    // 0x18155ef9c: sub rcx, r8
    rcx = t233;

    // 0x18155efa9: add r9, rcx
    r9 = t234;

    // 0x18155efb1: sub rcx, r9
    rcx = v6655;

    // 0x18155efbe: add r10, rcx
    r10 = t235;

    // 0x18155efc5: sub rcx, r10
    rcx = v6677;

    // 0x18155efc8: add rcx, rdi
    rcx = t236;

    // 0x18155efcf: add rax, r14
    rax = v6443;

    // 0x18155efd2: add rax, rdx
    rax = v6719;

    // 0x18155efd8: add rax, r8
    rax = t237;

    // 0x18155efdb: add rax, r9
    rax = v6743;

    // 0x18155efde: add rax, r10
    rax = v6751;

    // 0x18155efe1: add rax, rcx
    rax = v6759;

    // 0x18155efee: add rcx, rax
    rcx = t238;

    // 0x18155eff1: add rcx, qword ptr [rbp - 0x20]
    rcx = t239;

    // 0x18155effc: pop rbp
    rbp = v2057;

    // 0x18039777a: mov rsp, r12
    rsp = v5989;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5211;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5667;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5981;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6016;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6089;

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
    rax = v6375;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v6847;

    // 0x180185f4a: mov rdi, rcx
    rdi = v6833;

    // 0x180185f57: mov r15, rcx
    r15 = v6833;

    // 0x180185f5a: imul r15, r14
    r15 = t240;

    // 0x180185f5e: mov r13, r15
    r13 = v6997;

    // 0x180185f61: shr r13, 0x20
    r13 = t241;

    // 0x180185f65: mov rbx, r15
    rbx = v6997;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t242;

    // 0x180185f6c: mov r12, r13
    r12 = v7003;

    // 0x180185f6f: mov ecx, ebx
    rcx = t243;

    // 0x180185f71: shr r12, cl
    r12 = t244;

    // 0x180185f74: xor r12, r15
    r12 = t245;

    // 0x180185f77: imul r12, r14
    r12 = t246;

    // 0x180185f7b: xor r12, rdi
    r12 = t247;

    // 0x180185f7e: shl rsi, 9
    rsi = t248;

    // 0x180185f82: or rsi, r8
    rsi = t249;

    // 0x180185f97: mov ecx, ebx
    rcx = t250;

    // 0x180185f99: shr r13, cl
    r13 = t251;

    // 0x180185f9c: xor r15, r13
    r15 = t252;

    // 0x180185f9f: imul r15, r14
    r15 = t253;

    // 0x180185fa3: xor r15, rdi
    r15 = t254;

    // 0x180185fb0: imul rax, r12
    rax = t255;

    // 0x180185fbb: neg rax
    rax = t256;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t257;

    // 0x180185fd7: neg rax
    rax = t258;

    // 0x180185fe8: imul rax, r12
    rax = t259;

    // 0x180185ff3: neg rax
    rax = t260;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t261;

    // 0x18018600f: neg rax
    rax = t262;

    // 0x180186020: imul rax, r15
    rax = t263;

    // 0x18018602e: xor r8, rdi
    r8 = t264;

    // 0x180186031: xor r8, rax
    r8 = t265;

    // 0x18018603e: imul rax, r12
    rax = t266;

    // 0x180186049: sub r9, rax
    r9 = t267;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef80;

    // 0x18000fb79: mov r11, rdx
    r11 = v7162;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7126;

    // 0x18000fb89: mov rdx, r8
    rdx = v7179;

    // 0x18000fb8c: imul rdx, rax
    rdx = t268;

    // 0x18000fb90: mov r10, rdx
    r10 = v7258;

    // 0x18000fb93: shr r10, 0x20
    r10 = t269;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7258;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t270;

    // 0x18000fb9e: shr r10, cl
    r10 = t271;

    // 0x18000fba1: xor r10, rdx
    r10 = t272;

    // 0x18000fba4: imul r10, rax
    r10 = t273;

    // 0x18000fba8: xor r10, r8
    r10 = t274;

    // 0x18000fbb5: imul rax, r10
    rax = t275;

    // 0x18000fbc3: xor rcx, rax
    rcx = t276;

    // 0x18000fbd0: imul rax, r10
    rax = t277;

    // 0x18000fbde: xor r8, rax
    r8 = t278;

    // 0x18000fbeb: imul rax, r10
    rax = t279;

    // 0x18000fbf9: xor rsi, rax
    rsi = t280;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7313;

    // 0x18000fc04: mov rax, r10
    rax = v7350;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee7f = t288;
    *(uint8_t*)0x7fff001fee7e = t289;
    *(uint8_t*)0x7fff001fee7d = t290;
    *(uint8_t*)0x7fff001fee7c = t291;
    *(uint8_t*)0x7fff001fee7b = t292;
    *(uint8_t*)0x7fff001fee7a = t293;
    *(uint8_t*)0x7fff001fee79 = t294;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001feebf = t302;
    *(uint8_t*)0x7fff001feebe = t303;
    *(uint8_t*)0x7fff001feebd = t304;
    *(uint8_t*)0x7fff001feebc = t305;
    *(uint8_t*)0x7fff001feebb = t306;
    *(uint8_t*)0x7fff001feeba = t307;
    *(uint8_t*)0x7fff001feeb9 = t308;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t309;
    *(uint8_t*)0x7fff001feec6 = t310;
    *(uint8_t*)0x7fff001feec5 = t311;
    *(uint8_t*)0x7fff001feec4 = t312;
    *(uint8_t*)0x7fff001feec3 = t313;
    *(uint8_t*)0x7fff001feec2 = t314;
    *(uint8_t*)0x7fff001feec1 = t315;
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
    *(uint8_t*)0x7fff001feee7 = t316;
    *(uint8_t*)0x7fff001feee6 = t317;
    *(uint8_t*)0x7fff001feee5 = t318;
    *(uint8_t*)0x7fff001feee4 = t319;
    *(uint8_t*)0x7fff001feee3 = t320;
    *(uint8_t*)0x7fff001feee2 = t321;
    *(uint8_t*)0x7fff001feee1 = t322;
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
    *(uint8_t*)0x7fff001feeff = t323;
    *(uint8_t*)0x7fff001feefe = t324;
    *(uint8_t*)0x7fff001feefd = t325;
    *(uint8_t*)0x7fff001feefc = t326;
    *(uint8_t*)0x7fff001feefb = t327;
    *(uint8_t*)0x7fff001feefa = t328;
    *(uint8_t*)0x7fff001feef9 = t329;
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
    *(uint8_t*)0x7fff001fef0f = t330;
    *(uint8_t*)0x7fff001fef0e = t331;
    *(uint8_t*)0x7fff001fef0d = t332;
    *(uint8_t*)0x7fff001fef0c = t333;
    *(uint8_t*)0x7fff001fef0b = t334;
    *(uint8_t*)0x7fff001fef0a = t335;
    *(uint8_t*)0x7fff001fef09 = t336;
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
    *(uint8_t*)0x7fff001fef37 = t337;
    *(uint8_t*)0x7fff001fef36 = t338;
    *(uint8_t*)0x7fff001fef35 = t339;
    *(uint8_t*)0x7fff001fef34 = t340;
    *(uint8_t*)0x7fff001fef33 = t341;
    *(uint8_t*)0x7fff001fef32 = t342;
    *(uint8_t*)0x7fff001fef31 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef7f = t351;
    *(uint8_t*)0x7fff001fef7e = t352;
    *(uint8_t*)0x7fff001fef7d = t353;
    *(uint8_t*)0x7fff001fef7c = t354;
    *(uint8_t*)0x7fff001fef7b = t355;
    *(uint8_t*)0x7fff001fef7a = t356;
    *(uint8_t*)0x7fff001fef79 = t357;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t358;
    *(uint8_t*)0x7fff001fefbe = t359;
    *(uint8_t*)0x7fff001fefbd = t360;
    *(uint8_t*)0x7fff001fefbc = t361;
    *(uint8_t*)0x7fff001fefbb = t362;
    *(uint8_t*)0x7fff001fefba = t363;
    *(uint8_t*)0x7fff001fefb9 = t364;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804064dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bbe68a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bbe698: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180bbe6aa: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180bbe6bc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180bbe6d1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18155e302: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18155e315: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x18155e32c: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x18155e361: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf1dcc057525566d;

    // 0x18155e364: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18155e375: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf1dcc057525566e;

    // 0x18155e388: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5ec4ea209487c5b6;

    // 0x18155e399: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5ec4ea209487c5b5;

    // 0x18155e3a4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2962;

    // 0x18155e3b5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x18155e48c: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x12;
    *(uint8_t*)0x7fff001fed4e = 0x45;
    *(uint8_t*)0x7fff001fed4d = 0xa1;
    *(uint8_t*)0x7fff001fed4c = 0x91;
    *(uint8_t*)0x7fff001fed4b = 0x82;
    *(uint8_t*)0x7fff001fed4a = 0x7a;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v3243;

    // 0x18155e4e1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe5a94fd7e68dd020;

    // 0x18155e4ee: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3359;

    // 0x18155e4fe: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3388;

    // 0x18155e606: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3691;

    // 0x18155e628: and r14d, esi
    *(bytes<0>*)<sym> = t365;

    // 0x18155e62b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v3735;

    // 0x18155e65e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t373;
    *(uint8_t*)0x7fff001fed56 = t374;
    *(uint8_t*)0x7fff001fed55 = t375;
    *(uint8_t*)0x7fff001fed54 = t376;
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint64_t*)0x7fff001fed50 = v3804;

    // 0x18155e771: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xaf;
    *(uint8_t*)0x7fff001fedde = 0xc1;
    *(uint8_t*)0x7fff001feddd = 0x12;
    *(uint8_t*)0x7fff001feddc = 0x86;
    *(uint8_t*)0x7fff001feddb = 0x71;
    *(uint8_t*)0x7fff001fedda = 0xe1;
    *(uint8_t*)0x7fff001fedd9 = 0x3f;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x18155e790: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4168;

    // 0x18155e7a0: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t380;
    *(uint8_t*)0x7fff001fee2f = t380;

    // 0x18155e7d0: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v4254;

    // 0x18155e810: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4335;

    // 0x18155e823: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v4359;

    // 0x18155e84e: cmp rcx, rax
    *(bytes<0>*)<sym> = t395;

    // 0x18155e851: adc r8d, edx
    *(bytes<0>*)<sym> = t396;

    // 0x18155e943: cmp r10, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x18155e949: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x76;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0x18;
    *(uint8_t*)0x7fff001fed74 = 0x20;
    *(uint8_t*)0x7fff001fed73 = 0xa1;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0x34;
    *(uint64_t*)0x7fff001fed70 = v4717;

    // 0x18155e954: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t398;
    *(uint8_t*)0x7fff001fee06 = t399;
    *(uint8_t*)0x7fff001fee05 = t400;
    *(uint8_t*)0x7fff001fee04 = t401;
    *(uint8_t*)0x7fff001fee03 = t402;
    *(uint8_t*)0x7fff001fee02 = t403;
    *(uint8_t*)0x7fff001fee01 = t404;
    *(uint64_t*)0x7fff001fee00 = v4730;

    // 0x18155e95c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4743;

    // 0x18155e967: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t409;
    *(uint8_t*)0x7fff001fedfa = t410;
    *(uint8_t*)0x7fff001fedf9 = t411;
    *(uint64_t*)0x7fff001fedf8 = v4756;

    // 0x18155e972: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t412;
    *(uint8_t*)0x7fff001fedae = t413;
    *(uint8_t*)0x7fff001fedad = t414;
    *(uint8_t*)0x7fff001fedac = t415;
    *(uint8_t*)0x7fff001fedab = t416;
    *(uint8_t*)0x7fff001fedaa = t417;
    *(uint8_t*)0x7fff001feda9 = t418;
    *(uint64_t*)0x7fff001feda8 = v4769;

    // 0x18155e980: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t419;
    *(uint8_t*)0x7fff001fed8e = t420;
    *(uint8_t*)0x7fff001fed8d = t421;
    *(uint8_t*)0x7fff001fed8c = t422;
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint64_t*)0x7fff001fed88 = v4782;

    // 0x18155e98e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
    *(uint64_t*)0x7fff001fed80 = v4795;

    // 0x18155e99c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4808;

    // 0x18155e9aa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xbe;
    *(uint8_t*)0x7fff001fed96 = 0x83;
    *(uint8_t*)0x7fff001fed95 = 0x68;
    *(uint8_t*)0x7fff001fed94 = 0xda;
    *(uint8_t*)0x7fff001fed93 = 0x2d;
    *(uint8_t*)0x7fff001fed92 = 0xf0;
    *(uint8_t*)0x7fff001fed91 = 0x7b;
    *(uint64_t*)0x7fff001fed90 = v4821;

    // 0x18155e9b8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xa5;
    *(uint8_t*)0x7fff001fedb6 = 0x46;
    *(uint8_t*)0x7fff001fedb5 = 0x4b;
    *(uint8_t*)0x7fff001fedb4 = 0xc;
    *(uint8_t*)0x7fff001fedb3 = 0x46;
    *(uint8_t*)0x7fff001fedb2 = 0x2c;
    *(uint8_t*)0x7fff001fedb1 = 0xd9;
    *(uint64_t*)0x7fff001fedb0 = v4834;

    // 0x18155e9ce: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4851;

    // 0x18155ea47: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x18155ea6b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18155ea7e: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5041;

    // 0x18155ea90: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5123;

    // 0x18155eabb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5162;

    // 0x18155eb3b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0xb6;
    *(uint8_t*)0x7fff001fee26 = 0xec;
    *(uint8_t*)0x7fff001fee25 = 0xb6;
    *(uint8_t*)0x7fff001fee24 = 0x96;
    *(uint8_t*)0x7fff001fee23 = 0xf4;
    *(uint8_t*)0x7fff001fee22 = 0x6b;
    *(uint8_t*)0x7fff001fee21 = 0x28;
    *(uint64_t*)0x7fff001fee20 = v5306;

    // 0x18155ebe4: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v5537;

    // 0x18155ebfa: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x3;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v5556;

    // 0x18155ec0c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x1f;
    *(uint64_t*)0x7fff001fedf8 = v5587;

    // 0x18155ec14: cmp rax, r10
    *(bytes<0>*)<sym> = t447;

    // 0x18155ec17: adc ecx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x18155ec19: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t449;
    *(uint8_t*)0x7fff001fee7e = t450;
    *(uint8_t*)0x7fff001fee7d = t451;
    *(uint8_t*)0x7fff001fee7c = t452;
    *(uint8_t*)0x7fff001fee7b = t453;
    *(uint8_t*)0x7fff001fee7a = t454;
    *(uint8_t*)0x7fff001fee79 = t455;
    *(uint64_t*)0x7fff001fee78 = v5211;

    // 0x18155ec2e: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t456;
    *(uint8_t*)0x7fff001feebe = t457;
    *(uint8_t*)0x7fff001feebd = t458;
    *(uint8_t*)0x7fff001feebc = t459;
    *(uint8_t*)0x7fff001feebb = t460;
    *(uint8_t*)0x7fff001feeba = t461;
    *(uint8_t*)0x7fff001feeb9 = t462;
    *(uint64_t*)0x7fff001feeb8 = v5667;

    // 0x18155ed3a: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t463;
    *(uint8_t*)0x7fff001feec6 = t464;
    *(uint8_t*)0x7fff001feec5 = t465;
    *(uint8_t*)0x7fff001feec4 = t466;
    *(uint8_t*)0x7fff001feec3 = t467;
    *(uint8_t*)0x7fff001feec2 = t468;
    *(uint8_t*)0x7fff001feec1 = t469;
    *(uint64_t*)0x7fff001feec0 = v5981;

    // 0x18155ed53: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t470;
    *(uint8_t*)0x7fff001fef0e = t471;
    *(uint8_t*)0x7fff001fef0d = t472;
    *(uint8_t*)0x7fff001fef0c = t473;
    *(uint8_t*)0x7fff001fef0b = t474;
    *(uint8_t*)0x7fff001fef0a = t475;
    *(uint8_t*)0x7fff001fef09 = t476;
    *(uint64_t*)0x7fff001fef08 = v6016;

    // 0x18155ed81: movzx eax, cl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x18155ed8e: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v6089;

    // 0x18155ee4a: cmp rsi, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t486;

    // 0x18155ee4e: adc edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t487;

    // 0x18155ee7f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v6375;

    // 0x18155ef09: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t495;
    *(uint8_t*)0x7fff001fefde = t496;
    *(uint8_t*)0x7fff001fefdd = t497;
    *(uint8_t*)0x7fff001fefdc = t498;
    *(uint8_t*)0x7fff001fefdb = t499;
    *(uint8_t*)0x7fff001fefda = t500;
    *(uint8_t*)0x7fff001fefd9 = t501;
    *(uint64_t*)0x7fff001fefd8 = v6519;

    // 0x18155ef3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6572;

    // 0x18039777d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x180397782;

    // 0x18039778a: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x18039778f;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t502;
    *(uint8_t*)0x7fff001feff6 = t503;
    *(uint8_t*)0x7fff001feff5 = t504;
    *(uint8_t*)0x7fff001feff4 = t505;
    *(uint8_t*)0x7fff001feff3 = t506;
    *(uint8_t*)0x7fff001feff2 = t507;
    *(uint8_t*)0x7fff001feff1 = t508;
    *(uint64_t*)0x7fff001feff0 = v6841;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t509;
    *(uint8_t*)0x7fff001fefee = t510;
    *(uint8_t*)0x7fff001fefed = t511;
    *(uint8_t*)0x7fff001fefec = t512;
    *(uint8_t*)0x7fff001fefeb = t513;
    *(uint8_t*)0x7fff001fefea = t514;
    *(uint8_t*)0x7fff001fefe9 = t515;
    *(uint64_t*)0x7fff001fefe8 = v6845;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t516;
    *(uint8_t*)0x7fff001fefe6 = t517;
    *(uint8_t*)0x7fff001fefe5 = t518;
    *(uint8_t*)0x7fff001fefe4 = t519;
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint64_t*)0x7fff001fefe0 = v6865;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6855;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t523;
    *(uint8_t*)0x7fff001fefd6 = t524;
    *(uint8_t*)0x7fff001fefd5 = t525;
    *(uint8_t*)0x7fff001fefd4 = t526;
    *(uint8_t*)0x7fff001fefd3 = t527;
    *(uint8_t*)0x7fff001fefd2 = t528;
    *(uint8_t*)0x7fff001fefd1 = t529;
    *(uint64_t*)0x7fff001fefd0 = v6861;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t530;
    *(uint8_t*)0x7fff001fefce = t531;
    *(uint8_t*)0x7fff001fefcd = t532;
    *(uint8_t*)0x7fff001fefcc = t533;
    *(uint8_t*)0x7fff001fefcb = t534;
    *(uint8_t*)0x7fff001fefca = t535;
    *(uint8_t*)0x7fff001fefc9 = t536;
    *(uint64_t*)0x7fff001fefc8 = v6819;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t537;
    *(uint8_t*)0x7fff001fefc6 = t538;
    *(uint8_t*)0x7fff001fefc5 = t539;
    *(uint8_t*)0x7fff001fefc4 = t540;
    *(uint8_t*)0x7fff001fefc3 = t541;
    *(uint8_t*)0x7fff001fefc2 = t542;
    *(uint8_t*)0x7fff001fefc1 = t543;
    *(uint64_t*)0x7fff001fefc0 = v6853;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef97 = t545;
    *(uint8_t*)0x7fff001fef96 = t546;
    *(uint8_t*)0x7fff001fef95 = t547;
    *(uint8_t*)0x7fff001fef94 = t548;
    *(uint8_t*)0x7fff001fef93 = t549;
    *(uint8_t*)0x7fff001fef92 = t550;
    *(uint8_t*)0x7fff001fef91 = t551;
    *(uint64_t*)0x7fff001fef90 = v7056;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef8f = t552;
    *(uint8_t*)0x7fff001fef8e = t553;
    *(uint8_t*)0x7fff001fef8d = t554;
    *(uint8_t*)0x7fff001fef8c = t555;
    *(uint8_t*)0x7fff001fef8b = t556;
    *(uint8_t*)0x7fff001fef8a = t557;
    *(uint8_t*)0x7fff001fef89 = t558;
    *(uint64_t*)0x7fff001fef88 = v6991;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7108;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t559;
```
