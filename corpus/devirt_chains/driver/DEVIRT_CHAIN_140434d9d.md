# Devirtualized pseudocode — chain driver_140434d9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434d9d` |
| seed | `0x1847a9c3c1becf7c` |
| insns_emulated | `3517` |
| expected_insns | `881` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 6266 |
| stmts after lifting | 2146 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e6
```

## CSE common sub-expressions

```
    t1 = (v3445 ^ v3443)
    t2 = (v3447 * v3443)
    t3 = (v3458 >> 0x3c)
    t4 = (v3467 >> 0x20)
    t5 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
    t6 = (v3476 ^ v3454)
    t7 = (v3492 ^ v3490)
    t8 = (v3496 * v3490)
    t9 = (v3507 >> 0x3c)
   t10 = (v3516 >> 0x20)
   t11 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t12 = (v3483 * v3443)
   t13 = (v3525 ^ v3503)
   t14 = (v3536 * v3490)
   t15 = (v3549 ^ v3547)
   t16 = (v3551 * v3547)
   t17 = (v3562 >> 0x3c)
   t18 = (v3571 >> 0x20)
   t19 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t20 = (v3580 ^ v3558)
   t21 = (v3587 * v3547)
   t22 = (v3647 ^ v3532)
   t23 = (v3667 + v3649)
   t24 = (v3594 ^ v3532)
   t25 = (v3684 ^ v3677)
   t26 = concat(0x0, ((v3698 == 0) ? 0x1 : 0x0))
   t27 = (v3726 ^ v3713)
   t28 = (v3728 * v3713)
   t29 = (v3739 >> 0x3c)
   t30 = (v3759 >> 0x20)
   t31 = (v3761 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t32 = (v3768 ^ v3735)
   t33 = (v3775 * v3713)
   t34 = (v3782 ^ v3532)
   t35 = (v3793 ^ v3786)
   t36 = concat(0x0, ((v3807 == 0) ? 0x1 : 0x0))
   t37 = (v3802 | v3693)
   t38 = concat(0x0, ((v3834 == 1) ? 0x1 : 0x0))
   t39 = (v3840 ^ v3838)
   t40 = (v3842 * v3838)
   t41 = (v3853 >> 0x3c)
   t42 = (v3862 >> 0x20)
   t43 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t44 = (v3871 ^ v3849)
   t45 = (v3878 * v3838)
   t46 = (v3885 ^ v3532)
   t47 = concat(0x0, ((v3911 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3911 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3930)
   t50 = (v3669 * v3931)
   t51 = (v3978 ^ v3974)
   t52 = (v3980 * v3974)
   t53 = (v3991 >> 0x3c)
   t54 = (v4000 >> 0x20)
   t55 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t56 = (v4018 ^ v4016)
   t57 = (v4020 * v4016)
   t58 = (v4031 >> 0x3c)
   t59 = (v4040 >> 0x20)
   t60 = (v4042 >> (zext<64>(extract<7:0>(v4033)) & 0x3f))
   t61 = (v4009 ^ v3987)
   t62 = (v4056 * v3974)
   t63 = (v4049 ^ v4027)
   t64 = (v4067 * v4016)
   t65 = (v4063 ^ v4074)
   t66 = (v4085 ^ v4078)
   t67 = (v4098 ^ v4094)
   t68 = (v4100 * v4094)
   t69 = (v4111 >> 0x3c)
   t70 = (v4120 >> 0x20)
   t71 = (v4122 >> (zext<64>(extract<7:0>(v4113)) & 0x3f))
   t72 = (v4129 ^ v4107)
   t73 = (v4136 * v4094)
   t74 = (v4143 ^ v4074)
   t75 = (v4154 ^ v4147)
   t76 = (v4185 - v3949)
   t77 = (v4156 | v4087)
   t78 = concat(extract<63:8>(v4087), ((v4204 == 1) ? 0x1 : 0x0))
   t79 = (v4210 ^ v4208)
   t80 = (v4214 * v4208)
   t81 = (v4225 >> 0x3c)
   t82 = (v4234 >> 0x20)
   t83 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t84 = (v4243 ^ v4221)
   t85 = (v4250 * v4208)
   t86 = concat(0x0, (0x1 & ((v4204 == 1) ? 0x1 : 0x0)))
   t87 = (v4257 ^ v4074)
   t88 = concat(0x0, ((v4290 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4312)
   t90 = (v4317 ^ v4315)
   t91 = (v4319 * v4315)
   t92 = (v4330 >> 0x3c)
   t93 = (v4339 >> 0x20)
   t94 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t95 = zext<?>(v4355)
   t96 = (v4348 ^ v4326)
   t97 = (v4374 * v4315)
   t98 = (v4381 ^ v4074)
   t99 = (v4195 + v3949)
  t100 = (v4385 - v4392)
  t101 = (v4408 + v4400)
  t102 = (v4410 * v4356)
  t103 = (v4460 + v4392)
  t104 = (v4654 - v4464)
  t105 = (v4881 - v4464)
  t106 = (v4883 - v4681)
  t107 = (v4950 + v4891)
  t108 = (v5120 + v4464)
  t109 = (v5130 - v5122)
  t110 = (v5353 - v4464)
  t111 = (v5355 - v4681)
  t112 = (v5387 + v5379)
  t113 = (v5122 + v3140)
  t114 = (v5413 + v5405)
  t115 = -(v5476)
  t116 = (v5533 * v5476)
  t117 = (v5476 + v5495)
  t118 = (v5525 - v5495)
  t119 = (v5535 - v5495)
  t120 = (v5599 - v5597)
  t121 = -(v5597)
  t122 = (v5626 - v5620)
  t123 = (v5597 + v5646)
  t124 = -(v5646)
  t125 = (v5682 | v3809)
  t126 = (v5691 | v5684)
  t127 = (v5702 * v5704)
  t128 = (v5693 | v4172)
  t129 = (v5710 | v4356)
  t130 = (v5717 | v5488)
  t131 = (v5731 * v5704)
  t132 = (v5737 * v5733)
  t133 = (v5739 + v5706)
  t134 = (v5751 * v5704)
  t135 = (v5733 * v5700)
  t136 = (v5757 + v5753)
  t137 = (v5861 & v5859)
  t138 = (v5849 & v5859)
  t139 = (v5863 >> 0x21)
  t140 = zext<?>(v5897)
  t141 = zext<?>(v5913)
  t142 = zext<?>(v5937)
  t143 = (v5938 << 0x21)
  t144 = -(v5953)
  t145 = (v5955 + v5946)
  t146 = (v6033 - v6043)
  t147 = (v6023 + v6059)
  t148 = -(v6059)
  t149 = (v6180 | v6041)
  t150 = (v6182 * v6172)
  t151 = (v6164 + v6189)
  t152 = (v6199 - v6189)
  t153 = (v6239 * v6241)
  t154 = (v5724 * v6241)
  t155 = (v6251 * v6247)
  t156 = (v6253 + v6243)
  t157 = (v6265 * v6241)
  t158 = (v6247 * v6237)
  t159 = (v6271 + v6267)
  t160 = concat(extract<63:8>(v6257), 0x0)
  t161 = concat(extract<63:8>(v6087), 0x1)
  t162 = concat(extract<63:8>(v6087), 0x0)
  t163 = (v6474 + v3649)
  t164 = (v6486 * v6488)
  t165 = (v6476 * v6494)
  t166 = (v6511 * v6494)
  t167 = (v6517 * v6494)
  t168 = (v6494 * v6488)
  t169 = (v6529 * v6527)
  t170 = (v6531 + v6490)
  t171 = (v6543 * v6488)
  t172 = (v6527 * v6488)
  t173 = (v6574 * v6568)
  t174 = (v6568 & 0xffffffffffffff00)
  t175 = (v6587 | v6580)
  t176 = (v6596 * v6589)
  t177 = (v6598 + v6545)
  t178 = (v6523 * v6484)
  t179 = (v6614 + v6519)
  t180 = (v6519 - v6624)
  t181 = (v6647 + v6639)
  t182 = (v6649 * v4356)
  t183 = (v6639 - v6657)
  t184 = (v6669 + v6661)
  t185 = -(v6683)
  t186 = (v6712 - v6695)
  t187 = (v6661 - v6679)
  t188 = (v6753 + v6745)
  t189 = (v6775 + v6767)
  t190 = (v6791 | v5488)
  t191 = (v6602 + v6610)
  t192 = (v6535 + v6815)
  t193 = (v6610 - v6815)
  t194 = (v6570 + v6827)
  t195 = (v6835 * v6798)
  t196 = (v6576 + v6827)
  t197 = (v6819 + v6843)
  t198 = (v6847 - v6843)
  t199 = (v6683 + v6900)
  t200 = -(v6900)
  t201 = (v6947 - v6949)
  t202 = (v6959 + v6949)
  t203 = (v6971 - v6963)
  t204 = (v6981 + v6973)
  t205 = (v7003 - v6995)
  t206 = (v7013 + v7005)
  t207 = (v6995 + v3140)
  t208 = (v7031 + v7023)
  t209 = (v7072 + v7064)
  t210 = (v6513 + v2792)
  t211 = (v7086 + v6624)
  t212 = (v7094 + v6657)
  t213 = (v7102 + v6679)
  t214 = (v7142 + v7134)
  t215 = (v7144 + v5427)
  t216 = (v7328 * v7326)
  t217 = (v7334 >> 0x20)
  t218 = (v7343 >> 0x3c)
  t219 = (v7336 >> (zext<64>(extract<7:0>(v7345)) & 0x3f))
  t220 = (v7352 ^ v7330)
  t221 = (v7361 * v7326)
  t222 = (v7368 ^ v7322)
  t223 = (v7324 << 0x30)
  t224 = (v7379 | v7218)
  t225 = (v7393 * v7372)
  t226 = -(v7395)
  t227 = (v7411 * v7372)
  t228 = (v7417 ^ v7322)
  t229 = (v7419 ^ v7413)
  t230 = (v7433 * v7372)
  t231 = (v7439 - v7435)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v2403)
  t296 = extract<55:48>(v2403)
  t297 = extract<47:40>(v2403)
  t298 = extract<39:32>(v2403)
  t299 = extract<31:24>(v2403)
  t300 = extract<23:16>(v2403)
  t301 = extract<15:8>(v2403)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v3153)
  t317 = extract<55:48>(v3153)
  t318 = extract<47:40>(v3153)
  t319 = extract<39:32>(v3153)
  t320 = extract<31:24>(v3153)
  t321 = extract<23:16>(v3153)
  t322 = extract<15:8>(v3153)
  t323 = extract<63:56>(v3166)
  t324 = extract<55:48>(v3166)
  t325 = extract<47:40>(v3166)
  t326 = extract<39:32>(v3166)
  t327 = extract<31:24>(v3166)
  t328 = extract<23:16>(v3166)
  t329 = extract<15:8>(v3166)
  t330 = extract<63:56>(v3179)
  t331 = extract<55:48>(v3179)
  t332 = extract<47:40>(v3179)
  t333 = extract<39:32>(v3179)
  t334 = extract<31:24>(v3179)
  t335 = extract<23:16>(v3179)
  t336 = extract<15:8>(v3179)
  t337 = extract<63:56>(v3194)
  t338 = extract<55:48>(v3194)
  t339 = extract<47:40>(v3194)
  t340 = extract<39:32>(v3194)
  t341 = extract<31:24>(v3194)
  t342 = extract<23:16>(v3194)
  t343 = extract<15:8>(v3194)
  t344 = extract<63:56>(v3220)
  t345 = extract<55:48>(v3220)
  t346 = extract<47:40>(v3220)
  t347 = extract<39:32>(v3220)
  t348 = extract<31:24>(v3220)
  t349 = extract<23:16>(v3220)
  t350 = extract<15:8>(v3220)
  t351 = extract<63:56>(v3233)
  t352 = extract<55:48>(v3233)
  t353 = extract<47:40>(v3233)
  t354 = extract<39:32>(v3233)
  t355 = extract<31:24>(v3233)
  t356 = extract<23:16>(v3233)
  t357 = extract<15:8>(v3233)
  t358 = extract<63:56>(v3246)
  t359 = extract<55:48>(v3246)
  t360 = extract<47:40>(v3246)
  t361 = extract<39:32>(v3246)
  t362 = extract<31:24>(v3246)
  t363 = extract<23:16>(v3246)
  t364 = extract<15:8>(v3246)
  t365 = extract<63:56>(v3259)
  t366 = extract<55:48>(v3259)
  t367 = extract<47:40>(v3259)
  t368 = extract<39:32>(v3259)
  t369 = extract<31:24>(v3259)
  t370 = extract<23:16>(v3259)
  t371 = extract<15:8>(v3259)
  t372 = extract<63:56>(v3272)
  t373 = extract<55:48>(v3272)
  t374 = extract<47:40>(v3272)
  t375 = extract<39:32>(v3272)
  t376 = extract<31:24>(v3272)
  t377 = extract<23:16>(v3272)
  t378 = extract<15:8>(v3272)
  t379 = extract<63:56>(v3649)
  t380 = extract<55:48>(v3649)
  t381 = extract<47:40>(v3649)
  t382 = extract<39:32>(v3649)
  t383 = extract<31:24>(v3649)
  t384 = extract<23:16>(v3649)
  t385 = extract<15:8>(v3649)
  t386 = extract<63:56>(v3494)
  t387 = extract<55:48>(v3494)
  t388 = extract<47:40>(v3494)
  t389 = extract<39:32>(v3494)
  t390 = extract<31:24>(v3494)
  t391 = extract<23:16>(v3494)
  t392 = extract<15:8>(v3494)
  t393 = (v3889 - v3896)
  t394 = (extract<31:0>(v3928) & extract<31:0>(v3836))
  t395 = extract<63:56>(v3931)
  t396 = extract<55:48>(v3931)
  t397 = extract<47:40>(v3931)
  t398 = extract<39:32>(v3931)
  t399 = extract<31:24>(v3930)
  t400 = extract<23:16>(v3930)
  t401 = extract<15:8>(v3930)
  t402 = (v4268 - v4275)
  t403 = (0x1 & ((v4204 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v4311)
  t405 = (extract<31:0>(v4309) & v4312)
  t406 = extract<63:56>(v4356)
  t407 = extract<55:48>(v4356)
  t408 = extract<47:40>(v4356)
  t409 = extract<39:32>(v4356)
  t410 = extract<31:24>(v4355)
  t411 = extract<23:16>(v4355)
  t412 = extract<15:8>(v4355)
  t413 = extract<63:56>(v4681)
  t414 = extract<55:48>(v4681)
  t415 = extract<47:40>(v4681)
  t416 = extract<39:32>(v4681)
  t417 = extract<31:24>(v4681)
  t418 = extract<23:16>(v4681)
  t419 = extract<15:8>(v4681)
  t420 = extract<63:56>(v5427)
  t421 = extract<55:48>(v5427)
  t422 = extract<47:40>(v5427)
  t423 = extract<39:32>(v5427)
  t424 = extract<31:24>(v5427)
  t425 = extract<23:16>(v5427)
  t426 = extract<15:8>(v5427)
  t427 = extract<31:0>(v5888)
  t428 = (v5872 - v5865)
  t429 = (extract<31:0>(v5888) + zext<?>(v5907))
  t430 = (v5913 - (v5897 + zext<?>(v5931)))
  t431 = extract<63:56>(v6336)
  t432 = extract<55:48>(v6336)
  t433 = extract<47:40>(v6336)
  t434 = extract<39:32>(v6336)
  t435 = extract<31:24>(v6336)
  t436 = extract<23:16>(v6336)
  t437 = extract<15:8>(v6336)
  t438 = extract<63:56>(v5589)
  t439 = extract<55:48>(v5589)
  t440 = extract<47:40>(v5589)
  t441 = extract<39:32>(v5589)
  t442 = extract<31:24>(v5589)
  t443 = extract<23:16>(v5589)
  t444 = extract<15:8>(v5589)
  t445 = extract<63:56>(v5674)
  t446 = extract<55:48>(v5674)
  t447 = extract<47:40>(v5674)
  t448 = extract<39:32>(v5674)
  t449 = extract<31:24>(v5674)
  t450 = extract<23:16>(v5674)
  t451 = extract<15:8>(v5674)
  t452 = extract<63:56>(v5795)
  t453 = extract<55:48>(v5795)
  t454 = extract<47:40>(v5795)
  t455 = extract<39:32>(v5795)
  t456 = extract<31:24>(v5795)
  t457 = extract<23:16>(v5795)
  t458 = extract<15:8>(v5795)
  t459 = extract<63:56>(v6087)
  t460 = extract<55:48>(v6087)
  t461 = extract<47:40>(v6087)
  t462 = extract<39:32>(v6087)
  t463 = extract<31:24>(v6087)
  t464 = extract<23:16>(v6087)
  t465 = extract<15:8>(v6087)
  t466 = extract<63:56>(v6229)
  t467 = extract<55:48>(v6229)
  t468 = extract<47:40>(v6229)
  t469 = extract<39:32>(v6229)
  t470 = extract<31:24>(v6229)
  t471 = extract<23:16>(v6229)
  t472 = extract<15:8>(v6229)
  t473 = extract<63:56>(v6287)
  t474 = extract<55:48>(v6287)
  t475 = extract<47:40>(v6287)
  t476 = extract<39:32>(v6287)
  t477 = extract<31:24>(v6287)
  t478 = extract<23:16>(v6287)
  t479 = extract<15:8>(v6287)
  t480 = extract<63:56>(v6496)
  t481 = extract<55:48>(v6496)
  t482 = extract<47:40>(v6496)
  t483 = extract<39:32>(v6496)
  t484 = extract<31:24>(v6496)
  t485 = extract<23:16>(v6496)
  t486 = extract<15:8>(v6496)
  t487 = extract<63:56>(v6624)
  t488 = extract<55:48>(v6624)
  t489 = extract<47:40>(v6624)
  t490 = extract<39:32>(v6624)
  t491 = extract<31:24>(v6624)
  t492 = extract<23:16>(v6624)
  t493 = extract<15:8>(v6624)
  t494 = extract<63:56>(v6695)
  t495 = extract<55:48>(v6695)
  t496 = extract<47:40>(v6695)
  t497 = extract<39:32>(v6695)
  t498 = extract<31:24>(v6695)
  t499 = extract<23:16>(v6695)
  t500 = extract<15:8>(v6695)
  t501 = extract<63:56>(v6877)
  t502 = extract<55:48>(v6877)
  t503 = extract<47:40>(v6877)
  t504 = extract<39:32>(v6877)
  t505 = extract<31:24>(v6877)
  t506 = extract<23:16>(v6877)
  t507 = extract<15:8>(v6877)
  t508 = extract<63:56>(v6928)
  t509 = extract<55:48>(v6928)
  t510 = extract<47:40>(v6928)
  t511 = extract<39:32>(v6928)
  t512 = extract<31:24>(v6928)
  t513 = extract<23:16>(v6928)
  t514 = extract<15:8>(v6928)
  t515 = extract<63:56>(v7045)
  t516 = extract<55:48>(v7045)
  t517 = extract<47:40>(v7045)
  t518 = extract<39:32>(v7045)
  t519 = extract<31:24>(v7045)
  t520 = extract<23:16>(v7045)
  t521 = extract<15:8>(v7045)
  t522 = extract<63:56>(v7200)
  t523 = extract<55:48>(v7200)
  t524 = extract<47:40>(v7200)
  t525 = extract<39:32>(v7200)
  t526 = extract<31:24>(v7200)
  t527 = extract<23:16>(v7200)
  t528 = extract<15:8>(v7200)
  t529 = extract<63:56>(v7208)
  t530 = extract<55:48>(v7208)
  t531 = extract<47:40>(v7208)
  t532 = extract<39:32>(v7208)
  t533 = extract<31:24>(v7208)
  t534 = extract<23:16>(v7208)
  t535 = extract<15:8>(v7208)
  t536 = extract<63:56>(v7240)
  t537 = extract<55:48>(v7240)
  t538 = extract<47:40>(v7240)
  t539 = extract<39:32>(v7240)
  t540 = extract<31:24>(v7240)
  t541 = extract<23:16>(v7240)
  t542 = extract<15:8>(v7240)
  t543 = extract<7:0>(v7386)
  t544 = (0x2 * extract<7:0>(v7386))
  t545 = (0x3 * extract<7:0>(v7386))
  t546 = (0x4 * extract<7:0>(v7386))
  t547 = (0x5 * extract<7:0>(v7386))
  t548 = (0x6 * extract<7:0>(v7386))
  t549 = (0x7 * extract<7:0>(v7386))
  t550 = (0x8 * extract<7:0>(v7386))
  t551 = (0x9 * extract<7:0>(v7386))
  t552 = (0xa * extract<7:0>(v7386))
  t553 = (0xb * extract<7:0>(v7386))
  t554 = (0xc * extract<7:0>(v7386))
  t555 = (0xd * extract<7:0>(v7386))
  t556 = (0xe * extract<7:0>(v7386))
  t557 = (0xf * extract<7:0>(v7386))
  t558 = (0x10 * extract<7:0>(v7386))
  t559 = (0x11 * extract<7:0>(v7386))
  t560 = (0x12 * extract<7:0>(v7386))
  t561 = (0x13 * extract<7:0>(v7386))
  t562 = (0x14 * extract<7:0>(v7386))
  t563 = (0x15 * extract<7:0>(v7386))
  t564 = (0x16 * extract<7:0>(v7386))
  t565 = (0x17 * extract<7:0>(v7386))
  t566 = (0x18 * extract<7:0>(v7386))
  t567 = (0x19 * extract<7:0>(v7386))
  t568 = (0x1a * extract<7:0>(v7386))
  t569 = (0x1b * extract<7:0>(v7386))
  t570 = (0x1c * extract<7:0>(v7386))
  t571 = (0x1d * extract<7:0>(v7386))
  t572 = (0x1e * extract<7:0>(v7386))
  t573 = (0x1f * extract<7:0>(v7386))
  t574 = (0x20 * extract<7:0>(v7386))
  t575 = (0x21 * extract<7:0>(v7386))
  t576 = (0x22 * extract<7:0>(v7386))
  t577 = (0x23 * extract<7:0>(v7386))
  t578 = (0x24 * extract<7:0>(v7386))
  t579 = (0x25 * extract<7:0>(v7386))
  t580 = (0x26 * extract<7:0>(v7386))
  t581 = (0x27 * extract<7:0>(v7386))
  t582 = (0x28 * extract<7:0>(v7386))
  t583 = (0x29 * extract<7:0>(v7386))
  t584 = (0x2a * extract<7:0>(v7386))
  t585 = (0x2b * extract<7:0>(v7386))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422de262: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f83c9a: mov rbp, rsp
    rbp = v2770;

    // 0x140f83ca4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140f83cac: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140f83cdc: mov rax, rcx
    rax = v2792;

    // 0x140f83cdf: mov rbx, rcx
    rbx = v2792;

    // 0x140f83d24: mov rdi, rsi
    rdi = v2902;

    // 0x140f83d27: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f83d53: imul r9, rdi
    r9 = v2938;

    // 0x140f83d57: mov rsi, rdi
    rsi = v2904;

    // 0x140f83d9b: imul r11, rsi
    r11 = v3017;

    // 0x140f83db0: mov rax, rdx
    rax = v2906;

    // 0x140f83dfa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140f83e05: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140f83e11: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f83e1a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140f83e26: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140f83e2e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140f83e3d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f83e49: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140f83e58: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140f83e67: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140f83e76: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140f83e85: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140f83ea2: imul rdi, rsi
    rdi = v3115;

    // 0x140f83eff: add rcx, rdi
    rcx = v3412;

    // 0x140f83f10: mov rdi, r8
    rdi = v3192;

    // 0x140f83f13: xor rdi, rax
    rdi = t1;

    // 0x140f83f16: imul rdi, rax
    rdi = t2;

    // 0x140f83f1a: mov rcx, rdi
    rcx = v3454;

    // 0x140f83f1d: shr rcx, 0x3c
    rcx = t3;

    // 0x140f83f21: mov r10, rdi
    r10 = v3454;

    // 0x140f83f24: shr r10, 0x20
    r10 = t4;

    // 0x140f83f28: shr r10, cl
    r10 = t5;

    // 0x140f83f2b: xor r10, rdi
    r10 = t6;

    // 0x140f83f38: mov rbx, r8
    rbx = v3192;

    // 0x140f83f3b: mov rsi, r8
    rsi = v3192;

    // 0x140f83f3e: xor rbx, rdi
    rbx = t7;

    // 0x140f83f41: imul rbx, rdi
    rbx = t8;

    // 0x140f83f45: mov rcx, rbx
    rcx = v3503;

    // 0x140f83f48: shr rcx, 0x3c
    rcx = t9;

    // 0x140f83f4c: mov r14, rbx
    r14 = v3503;

    // 0x140f83f4f: shr r14, 0x20
    r14 = t10;

    // 0x140f83f53: shr r14, cl
    r14 = t11;

    // 0x140f83f56: imul r10, rax
    r10 = t12;

    // 0x140f83f5a: xor r14, rbx
    r14 = t13;

    // 0x140f83f5d: imul r14, rdi
    r14 = t14;

    // 0x140f83f6b: mov rdi, r8
    rdi = v3192;

    // 0x140f83f6e: xor rdi, rax
    rdi = t15;

    // 0x140f83f71: imul rdi, rax
    rdi = t16;

    // 0x140f83f75: mov rcx, rdi
    rcx = v3558;

    // 0x140f83f78: shr rcx, 0x3c
    rcx = t17;

    // 0x140f83f7c: mov r15, rdi
    r15 = v3558;

    // 0x140f83f7f: shr r15, 0x20
    r15 = t18;

    // 0x140f83f83: shr r15, cl
    r15 = t19;

    // 0x140f83f86: xor r15, rdi
    r15 = t20;

    // 0x140f83f89: imul r15, rax
    r15 = t21;

    // 0x140f83f91: mov r8, qword ptr [rbp - 0x20]
    r8 = v2979;

    // 0x140f83f99: mov rax, qword ptr [rbp - 0x10]
    rax = v3077;

    // 0x140f83fad: mov rax, r14
    rax = v3543;

    // 0x140f83fb0: xor rax, r10
    rax = t22;

    // 0x140f83fc4: add r14, rax
    r14 = t23;

    // 0x140f83fc7: xor r15, r10
    r15 = t24;

    // 0x140f83fd6: xor rbx, r15
    rbx = t25;

    // 0x140f83fd9: setne al
    rax = t26;

    // 0x140f83ff4: mov r15, rsi
    r15 = v3494;

    // 0x140f83ff7: xor r15, rax
    r15 = t27;

    // 0x140f83ffa: imul r15, rax
    r15 = t28;

    // 0x140f83ffe: mov rcx, r15
    rcx = v3735;

    // 0x140f84001: shr rcx, 0x3c
    rcx = t29;

    // 0x140f8400c: mov r12, r15
    r12 = v3735;

    // 0x140f8400f: shr r12, 0x20
    r12 = t30;

    // 0x140f84013: shr r12, cl
    r12 = t31;

    // 0x140f84016: xor r12, r15
    r12 = t32;

    // 0x140f84019: imul r12, rax
    r12 = t33;

    // 0x140f8401d: xor r12, r10
    r12 = t34;

    // 0x140f8402c: xor rcx, r12
    rcx = t35;

    // 0x140f8402f: setne al
    rax = t36;

    // 0x140f8403b: or rcx, rbx
    rcx = t37;

    // 0x140f8403e: sete al
    rax = t38;

    // 0x140f8404b: mov r15, rsi
    r15 = v3494;

    // 0x140f8404e: xor r15, rbx
    r15 = t39;

    // 0x140f84051: imul r15, rbx
    r15 = t40;

    // 0x140f84055: mov rcx, r15
    rcx = v3849;

    // 0x140f84058: shr rcx, 0x3c
    rcx = t41;

    // 0x140f8405c: mov r12, r15
    r12 = v3849;

    // 0x140f8405f: shr r12, 0x20
    r12 = t42;

    // 0x140f84063: shr r12, cl
    r12 = t43;

    // 0x140f84066: xor r12, r15
    r12 = t44;

    // 0x140f84069: imul r12, rbx
    r12 = t45;

    // 0x140f8406d: xor r12, r10
    r12 = t46;

    // 0x140f8407f: setne dl
    rdx = t47;

    // 0x140f8408e: sete cl
    rcx = t48;

    // 0x140f84091: and ecx, eax
    rcx = t49;

    // 0x140f8409a: imul r14, rcx
    r14 = t50;

    // 0x140f840ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x140f840c0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3259;

    // 0x140f840c7: mov r15, rsi
    r15 = v3976;

    // 0x140f840ca: xor r15, rbx
    r15 = t51;

    // 0x140f840cd: imul r15, rbx
    r15 = t52;

    // 0x140f840d1: mov rcx, r15
    rcx = v3987;

    // 0x140f840d4: shr rcx, 0x3c
    rcx = t53;

    // 0x140f840d8: mov rax, r15
    rax = v3987;

    // 0x140f840db: shr rax, 0x20
    rax = t54;

    // 0x140f840df: shr rax, cl
    rax = t55;

    // 0x140f840ec: mov r13, rsi
    r13 = v3976;

    // 0x140f840ef: xor r13, r12
    r13 = t56;

    // 0x140f840f2: imul r13, r12
    r13 = t57;

    // 0x140f840f6: mov rcx, r13
    rcx = v4027;

    // 0x140f840f9: shr rcx, 0x3c
    rcx = t58;

    // 0x140f840fd: mov rdx, r13
    rdx = v4027;

    // 0x140f84100: shr rdx, 0x20
    rdx = t59;

    // 0x140f84104: shr rdx, cl
    rdx = t60;

    // 0x140f84107: xor rax, r15
    rax = t61;

    // 0x140f8410a: imul rax, rbx
    rax = t62;

    // 0x140f8410e: xor rdx, r13
    rdx = t63;

    // 0x140f84111: imul rdx, r12
    rdx = t64;

    // 0x140f84115: xor rax, rdx
    rax = t65;

    // 0x140f84122: xor rbx, rax
    rbx = t66;

    // 0x140f8412f: mov r13, rsi
    r13 = v3976;

    // 0x140f84132: mov r15, rsi
    r15 = v3976;

    // 0x140f84135: xor r15, rax
    r15 = t67;

    // 0x140f84138: imul r15, rax
    r15 = t68;

    // 0x140f8413c: mov rcx, r15
    rcx = v4107;

    // 0x140f8413f: shr rcx, 0x3c
    rcx = t69;

    // 0x140f84143: mov r12, r15
    r12 = v4107;

    // 0x140f84146: shr r12, 0x20
    r12 = t70;

    // 0x140f8414a: shr r12, cl
    r12 = t71;

    // 0x140f8414d: xor r12, r15
    r12 = t72;

    // 0x140f84150: imul r12, rax
    r12 = t73;

    // 0x140f84154: xor r12, rdx
    r12 = t74;

    // 0x140f84161: xor rcx, r12
    rcx = t75;

    // 0x140f8417a: sub rax, r14
    rax = t76;

    // 0x140f8417d: imul rax, rsi
    rax = v4187;

    // 0x140f84181: or rcx, rbx
    rcx = t77;

    // 0x140f84184: sete bl
    rbx = t78;

    // 0x140f84191: mov r12, r13
    r12 = v4096;

    // 0x140f84194: mov rdi, r13
    rdi = v4096;

    // 0x140f84197: xor r12, r15
    r12 = t79;

    // 0x140f8419a: imul r12, r15
    r12 = t80;

    // 0x140f8419e: mov rcx, r12
    rcx = v4221;

    // 0x140f841a1: shr rcx, 0x3c
    rcx = t81;

    // 0x140f841a5: mov r13, r12
    r13 = v4221;

    // 0x140f841a8: shr r13, 0x20
    r13 = t82;

    // 0x140f841ac: shr r13, cl
    r13 = t83;

    // 0x140f841af: xor r13, r12
    r13 = t84;

    // 0x140f841b2: imul r13, r15
    r13 = t85;

    // 0x140f841b6: and r10b, bl
    r10 = t86;

    // 0x140f841b9: xor r13, rdx
    r13 = t87;

    // 0x140f841d3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3617;

    // 0x140f841db: sete bl
    rbx = t88;

    // 0x140f841de: movzx esi, r10b
    rsi = t89;

    // 0x140f841ec: mov r9, rdi
    r9 = v4212;

    // 0x140f841ef: xor r9, r8
    r9 = t90;

    // 0x140f841f2: imul r9, r8
    r9 = t91;

    // 0x140f841f6: mov rcx, r9
    rcx = v4326;

    // 0x140f841f9: shr rcx, 0x3c
    rcx = t92;

    // 0x140f841fd: mov r10, r9
    r10 = v4326;

    // 0x140f84200: shr r10, 0x20
    r10 = t93;

    // 0x140f84204: shr r10, cl
    r10 = t94;

    // 0x140f84207: and ebx, esi
    rbx = t95;

    // 0x140f8420d: xor r10, r9
    r10 = t96;

    // 0x140f84210: imul r10, r8
    r10 = t97;

    // 0x140f84214: xor r10, rdx
    r10 = t98;

    // 0x140f84217: add rax, r14
    rax = t99;

    // 0x140f8421a: sub r10, rax
    r10 = t100;

    // 0x140f84227: add r13, r10
    r13 = t101;

    // 0x140f84234: mov r9, qword ptr [rbp - 0x78]
    r9 = v3207;

    // 0x140f84238: mov r8, r9
    r8 = v4420;

    // 0x140f8423b: xor r8, rsi
    r8 = v4418;

    // 0x140f84242: mov rcx, r8
    rcx = v4431;

    // 0x140f84249: mov rdx, r8
    rdx = v4431;

    // 0x140f84253: imul r13, rbx
    r13 = t102;

    // 0x140f84257: add r13, rax
    r13 = t103;

    // 0x140f8426b: mov r8, r9
    r8 = v4420;

    // 0x140f8426e: xor r8, rsi
    r8 = v4483;

    // 0x140f84275: mov rcx, r8
    rcx = v4494;

    // 0x140f8427c: mov rax, r8
    rax = v4494;

    // 0x140f8429a: mov r8, r9
    r8 = v4420;

    // 0x140f8429d: mov r10, r9
    r10 = v4420;

    // 0x140f842a0: xor r8, rsi
    r8 = v4541;

    // 0x140f842a7: mov rcx, r8
    rcx = v4554;

    // 0x140f842ae: mov r9, r8
    r9 = v4554;

    // 0x140f842ea: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2950;

    // 0x140f842f0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x140f84301: sub r8, r13
    r8 = t104;

    // 0x140f8430b: imul r8, rax
    r8 = v4656;

    // 0x140f8430f: mov r14, r8
    r14 = v4677;

    // 0x140f84312: mov rax, rcx
    rax = v4585;

    // 0x140f84328: mov r8, r10
    r8 = v4545;

    // 0x140f8432b: xor r8, rsi
    r8 = v4701;

    // 0x140f84332: mov rcx, r8
    rcx = v4712;

    // 0x140f84339: mov r9, r8
    r9 = v4712;

    // 0x140f84366: mov rdi, rcx
    rdi = v4786;

    // 0x140f84373: mov r8, r10
    r8 = v4545;

    // 0x140f84376: xor r8, rsi
    r8 = v4790;

    // 0x140f8437d: mov rcx, r8
    rcx = v4801;

    // 0x140f84384: mov r9, r8
    r9 = v4801;

    // 0x140f84393: mov rbx, rdi
    rbx = v4832;

    // 0x140f843ab: mov rax, r9
    rax = v4863;

    // 0x140f843ae: sub rax, r13
    rax = t105;

    // 0x140f843b1: sub rax, r14
    rax = t106;

    // 0x140f843c5: mov r8, r12
    r8 = v4307;

    // 0x140f843c8: xor r8, rsi
    r8 = v4910;

    // 0x140f843cf: mov rcx, r8
    rcx = v4921;

    // 0x140f843d6: mov r9, r8
    r9 = v4921;

    // 0x140f843ea: add rdi, rax
    rdi = t107;

    // 0x140f843fe: mov r8, r12
    r8 = v4307;

    // 0x140f84401: xor r8, rax
    r8 = v4971;

    // 0x140f84408: mov rcx, r8
    rcx = v4982;

    // 0x140f8440f: mov rsi, r8
    rsi = v4982;

    // 0x140f8443a: mov r9, r12
    r9 = v4307;

    // 0x140f8443d: xor r9, rax
    r9 = v5038;

    // 0x140f84444: mov rcx, r9
    rcx = v5049;

    // 0x140f8444b: mov r10, r9
    r10 = v5049;

    // 0x140f84473: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2813;

    // 0x140f84479: lea rax, [r14 + rdi]
    rax = v4681;

    // 0x140f8447d: add rax, r13
    rax = t108;

    // 0x140f8448a: sub r9, rax
    r9 = t109;

    // 0x140f844a9: mov r10, r12
    r10 = v4307;

    // 0x140f844b0: xor r10, r8
    r10 = v5166;

    // 0x140f844b7: mov rcx, r10
    rcx = v5188;

    // 0x140f844be: mov r14, r10
    r14 = v5188;

    // 0x140f844c8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3318;

    // 0x140f844cc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3424;

    // 0x140f844d0: mov r11, qword ptr [rbp - 0x68]
    r11 = v3632;

    // 0x140f84501: mov r14, r8
    r14 = v5275;

    // 0x140f8450e: mov r10, r12
    r10 = v4307;

    // 0x140f84511: xor r10, r8
    r10 = v5284;

    // 0x140f84518: mov rcx, r10
    rcx = v5295;

    // 0x140f8451f: mov rbx, r10
    rbx = v5295;

    // 0x140f84537: mov rcx, rbx
    rcx = v5335;

    // 0x140f8453a: sub rcx, r13
    rcx = t110;

    // 0x140f8453d: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t111;

    // 0x140f84544: sub rcx, rdi
    rcx = v5363;

    // 0x140f84547: sub rcx, r9
    rcx = v5371;

    // 0x140f84554: add rdx, rcx
    rdx = t112;

    // 0x140f84557: add rax, qword ptr [rbp - 0xa0]
    rax = t113;

    // 0x140f8455e: add rax, r9
    rax = v5397;

    // 0x140f8456b: add rcx, rax
    rcx = t114;

    // 0x140f84572: add rcx, rdx
    rcx = v5415;

    // 0x140f84579: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x140f84585: mov r10, qword ptr [rbp - 0x50]
    r10 = v4292;

    // 0x140f84589: mov rax, r10
    rax = v5465;

    // 0x140f8458f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3153;

    // 0x140f84596: sub rax, rsi
    rax = t115;

    // 0x140f84599: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4832;

    // 0x140f8459d: or rdi, qword ptr [rbp - 0x80]
    rdi = v4664;

    // 0x140f845a1: imul rax, rdi
    rax = v5478;

    // 0x140f845ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3285;

    // 0x140f845b4: sub rdx, rsi
    rdx = t115;

    // 0x140f845c1: imul r12, rsi
    r12 = t116;

    // 0x140f845c5: add rsi, rax
    rsi = t117;

    // 0x140f845c8: sub rdx, rax
    rdx = t118;

    // 0x140f845cb: sub r12, rax
    r12 = t119;

    // 0x140f845ce: mov r13, qword ptr [rbp - 0x70]
    r13 = v5140;

    // 0x140f845d6: add rsi, rdx
    rsi = v5539;

    // 0x140f845d9: sub r12, rdx
    r12 = v5555;

    // 0x140f845e0: add r12, rsi
    r12 = v5569;

    // 0x140f845e3: mov rax, qword ptr [rbp - 0x38]
    rax = v3166;

    // 0x140f845e7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3220;

    // 0x140f845ee: sub rcx, rax
    rcx = t120;

    // 0x140f845f5: imul rcx, rdi
    rcx = v5601;

    // 0x140f845f9: mov r11, qword ptr [rbp - 0x10]
    r11 = v4307;

    // 0x140f845fd: sub r11, rax
    r11 = t121;

    // 0x140f84600: sub r11, rcx
    r11 = t122;

    // 0x140f84607: add r11, rcx
    r11 = v5620;

    // 0x140f8460a: add rax, r11
    rax = t123;

    // 0x140f8460d: neg r11
    r11 = t124;

    // 0x140f84614: add r11, rax
    r11 = v5654;

    // 0x140f84617: mov rax, qword ptr [rbp - 0xc8]
    rax = v3913;

    // 0x140f8461e: or rax, qword ptr [rbp - 0xd0]
    rax = t125;

    // 0x140f84625: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3700;

    // 0x140f8462c: or rcx, rax
    rcx = t126;

    // 0x140f8463d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3494;

    // 0x140f84644: imul rdx, r9
    rdx = t127;

    // 0x140f84648: or rcx, qword ptr [rbp - 0x20]
    rcx = t128;

    // 0x140f8464c: or rcx, qword ptr [rbp - 0x58]
    rcx = t129;

    // 0x140f84650: or rcx, rdi
    rcx = t130;

    // 0x140f84653: mov rsi, rcx
    rsi = v5724;

    // 0x140f84656: imul rsi, r9
    rsi = t131;

    // 0x140f84664: imul r8, rsi
    r8 = t132;

    // 0x140f84668: add r8, rdx
    r8 = t133;

    // 0x140f84675: imul rdx, r9
    rdx = t134;

    // 0x140f84679: imul rsi, rax
    rsi = t135;

    // 0x140f8467d: add rsi, rdx
    rsi = t136;

    // 0x140f84680: mov rdi, r14
    rdi = v5282;

    // 0x140f84683: mov rax, r14
    rax = v5282;

    // 0x140f84686: or rax, r13
    rax = v5563;

    // 0x140f84691: add rsi, r8
    rsi = v5743;

    // 0x140f8469e: mov rax, qword ptr [rbp - 0x108]
    rax = v2906;

    // 0x140f846b1: add r9, rax
    r9 = v5805;

    // 0x140f846b4: mov r15, r10
    r15 = v5465;

    // 0x140f846b7: mov rax, r10
    rax = v5465;

    // 0x140f846ba: mov r14, qword ptr [rbp - 0x100]
    r14 = v3179;

    // 0x140f846c1: or rax, r14
    rax = v5838;

    // 0x140f846c4: lea r8, [r10 + r14]
    r8 = v5838;

    // 0x140f846c8: mov r10, r8
    r10 = v5847;

    // 0x140f846d8: mov rbx, r14
    rbx = v5838;

    // 0x140f846db: mov rax, r14
    rax = v5838;

    // 0x140f846de: and rbx, rdx
    rbx = t137;

    // 0x140f846e1: and r10, rdx
    r10 = t138;

    // 0x140f846e4: mov r14, r15
    r14 = v5834;

    // 0x140f846eb: shr rax, 0x21
    rax = t139;

    // 0x140f846f2: or r15d, eax
    r15 = t140;

    // 0x140f846f8: adc r14d, eax
    r14 = t141;

    // 0x140f84701: sbb r14d, r15d
    r14 = t142;

    // 0x140f84704: shl r14, 0x21
    r14 = t143;

    // 0x140f84708: mov r15, qword ptr [rbp - 0x110]
    r15 = v3194;

    // 0x140f8470f: sub r8, r15
    r8 = t144;

    // 0x140f84712: add r8, r14
    r8 = t145;

    // 0x140f8471f: mov r10, qword ptr [rbp - 0x48]
    r10 = v3285;

    // 0x140f8473f: mov rbx, r15
    rbx = v5953;

    // 0x140f84742: sub rax, r15
    rax = t144;

    // 0x140f84745: add rax, r10
    rax = v6025;

    // 0x140f84748: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5488;

    // 0x140f8474c: imul r8, rdx
    r8 = v5963;

    // 0x140f84750: sub rax, r8
    rax = t146;

    // 0x140f84757: add rax, r8
    rax = v6043;

    // 0x140f8475a: add rbx, rax
    rbx = t147;

    // 0x140f8475d: neg rax
    rax = t148;

    // 0x140f84764: add rax, rbx
    rax = v6067;

    // 0x140f84767: mov r8, qword ptr [rbp - 0x90]
    r8 = v3931;

    // 0x140f8476e: mov r15, qword ptr [rbp - 0x78]
    r15 = v3207;

    // 0x140f8479c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x140f847a3: sub r8, r15
    r8 = v6119;

    // 0x140f847b3: add r10, r15
    r10 = v6097;

    // 0x140f847b6: add r14, rbx
    r14 = v6136;

    // 0x140f847b9: imul r14, qword ptr [rbp - 0x20]
    r14 = v6152;

    // 0x140f847be: add r10, r14
    r10 = v6160;

    // 0x140f847c4: mov r14, qword ptr [rbp - 0x58]
    r14 = v4356;

    // 0x140f847c8: or r14, rdx
    r14 = t149;

    // 0x140f847cb: imul r14, rbx
    r14 = t150;

    // 0x140f847dd: add r8, rbx
    r8 = v6172;

    // 0x140f847e0: add r10, r14
    r10 = t151;

    // 0x140f847e3: sub r8, r14
    r8 = t152;

    // 0x140f847e6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5773;

    // 0x140f847ee: add r8, r10
    r8 = v6207;

    // 0x140f847ff: mov r13, qword ptr [rbp - 0x118]
    r13 = v3233;

    // 0x140f84806: imul rbx, r13
    rbx = t153;

    // 0x140f8480a: imul rcx, r13
    rcx = t154;

    // 0x140f84818: imul r14, rcx
    r14 = t155;

    // 0x140f8481c: add r14, rbx
    r14 = t156;

    // 0x140f84829: imul rbx, r13
    rbx = t157;

    // 0x140f8482d: imul rcx, r10
    rcx = t158;

    // 0x140f84831: add rcx, rbx
    rcx = t159;

    // 0x140f84838: add rcx, r14
    rcx = v6257;

    // 0x140f8483b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4768;

    // 0x140f84849: mov r13, qword ptr [rbp - 0x120]
    r13 = v3246;

    // 0x140f84850: sub r13, r15
    r13 = v6304;

    // 0x140f84857: mov r14b, byte ptr [rbp - 1]
    r14 = t160;

    // 0x140f84865: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x140f8486c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5427;

    // 0x140f8489e: setne al
    rax = t161;

    // 0x140f848a1: or al, r14b
    rax = t161;

    // 0x140f848a4: and al, bl
    rax = t162;

    // 0x140f848a9: or rax, qword ptr [rbp - 0x38]
    rax = v5773;

    // 0x140f848b1: add rax, r15
    rax = v6097;

    // 0x140f848c5: add rcx, qword ptr [rbp - 0x128]
    rcx = t163;

    // 0x140f848da: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3259;

    // 0x140f848e1: imul rax, rsi
    rax = t164;

    // 0x140f848e5: mov r11, qword ptr [rbp - 0x90]
    r11 = v3931;

    // 0x140f848ec: imul rcx, r11
    rcx = t165;

    // 0x140f848fe: imul rdi, r11
    rdi = t166;

    // 0x140f8490c: imul rdx, r11
    rdx = t167;

    // 0x140f84910: imul r11, rsi
    r11 = t168;

    // 0x140f8491e: mov r9, r11
    r9 = v6523;

    // 0x140f84921: imul r9, r8
    r9 = t169;

    // 0x140f84925: add r9, rax
    r9 = t170;

    // 0x140f8492c: imul r10, rsi
    r10 = t171;

    // 0x140f84930: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x140f84938: mov rcx, rax
    rcx = v6558;

    // 0x140f8493b: mov rax, rsi
    rax = v6488;

    // 0x140f8493e: imul r8, rsi
    r8 = t172;

    // 0x140f8494c: imul rsi, rax
    rsi = t173;

    // 0x140f84950: and rax, 0xffffffffffffff00
    rax = t174;

    // 0x140f84959: or rbx, rax
    rbx = t175;

    // 0x140f84966: imul rcx, rbx
    rcx = t176;

    // 0x140f8496a: add rcx, r10
    rcx = t177;

    // 0x140f8496d: imul r11, r14
    r11 = t178;

    // 0x140f8497b: add rax, rdx
    rax = t179;

    // 0x140f8497e: imul rax, qword ptr [rbp - 0x20]
    rax = v6616;

    // 0x140f84987: sub rdx, rax
    rdx = t180;

    // 0x140f84994: add r13, rdx
    r13 = t181;

    // 0x140f84997: imul r13, qword ptr [rbp - 0x58]
    r13 = t182;

    // 0x140f8499c: sub rdx, r13
    rdx = t183;

    // 0x140f849a9: add r12, rdx
    r12 = t184;

    // 0x140f849ac: imul r12, qword ptr [rbp - 0x80]
    r12 = v6671;

    // 0x140f849b1: mov r15, qword ptr [rbp - 0x130]
    r15 = v3272;

    // 0x140f849b8: mov r10, qword ptr [rbp - 0x10]
    r10 = v4307;

    // 0x140f849bc: sub r10, r15
    r10 = t185;

    // 0x140f849bf: imul r10, qword ptr [rbp - 0x28]
    r10 = v6687;

    // 0x140f849c8: mov rax, qword ptr [rbp - 0x50]
    rax = v4292;

    // 0x140f849cc: sub rax, r15
    rax = t185;

    // 0x140f849cf: sub rax, r10
    rax = t186;

    // 0x140f849d2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5140;

    // 0x140f849de: sub rdx, r12
    rdx = t187;

    // 0x140f849eb: add r14, rdx
    r14 = t188;

    // 0x140f849f3: sub rdx, r14
    rdx = v6745;

    // 0x140f84a00: add r10, rdx
    r10 = t189;

    // 0x140f84a07: mov rax, rbx
    rax = v6728;

    // 0x140f84a0a: or rax, qword ptr [rbp - 0x58]
    rax = v4356;

    // 0x140f84a0e: or rax, qword ptr [rbp - 0x28]
    rax = t190;

    // 0x140f84a12: add rcx, r11
    rcx = t191;

    // 0x140f84a15: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4172;

    // 0x140f84a19: imul rcx, rbx
    rcx = v6805;

    // 0x140f84a1d: add r9, rcx
    r9 = t192;

    // 0x140f84a20: sub r11, rcx
    r11 = t193;

    // 0x140f84a23: add r8, r11
    r8 = t194;

    // 0x140f84a26: imul r8, rax
    r8 = t195;

    // 0x140f84a2a: add rsi, r11
    rsi = t196;

    // 0x140f84a2d: add r9, r8
    r9 = t197;

    // 0x140f84a30: sub rsi, r8
    rsi = t198;

    // 0x140f84a33: mov r8, qword ptr [rbp - 0x60]
    r8 = v5282;

    // 0x140f84a3b: add rsi, r9
    rsi = v6855;

    // 0x140f84a3e: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x140f84a4c: mov rax, qword ptr [rbp - 0x50]
    rax = v6730;

    // 0x140f84a50: add rax, qword ptr [rbp - 0x10]
    rax = v6695;

    // 0x140f84a54: add r15, rax
    r15 = t199;

    // 0x140f84a57: neg rax
    rax = t200;

    // 0x140f84a5e: add rax, r15
    rax = v6908;

    // 0x140f84a72: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6496;

    // 0x140f84a76: sub rax, rcx
    rax = t201;

    // 0x140f84a79: imul rax, rbx
    rax = v6951;

    // 0x140f84a7d: add rax, rcx
    rax = t202;

    // 0x140f84a80: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4863;

    // 0x140f84a87: sub rsi, rax
    rsi = t203;

    // 0x140f84a94: add rcx, rsi
    rcx = t204;

    // 0x140f84a9c: add rcx, rax
    rcx = v6963;

    // 0x140f84a9f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5335;

    // 0x140f84aa3: sub rsi, rcx
    rsi = t205;

    // 0x140f84ab0: add rax, rsi
    rax = t206;

    // 0x140f84ab3: add rcx, qword ptr [rbp - 0xa0]
    rcx = t207;

    // 0x140f84ac4: add rsi, rcx
    rsi = t208;

    // 0x140f84acb: add rsi, rax
    rsi = v7033;

    // 0x140f84ad5: sub rdx, r10
    rdx = v6767;

    // 0x140f84ae2: add rax, rdx
    rax = t209;

    // 0x140f84ae9: add rdi, qword ptr [rbp - 0x138]
    rdi = t210;

    // 0x140f84af0: add rdi, qword ptr [rbp - 0x18]
    rdi = t211;

    // 0x140f84af4: add rdi, r13
    rdi = t212;

    // 0x140f84af7: add rdi, r12
    rdi = t213;

    // 0x140f84afa: add rdi, r14
    rdi = v7110;

    // 0x140f84afd: add rdi, r10
    rdi = v7118;

    // 0x140f84b00: add rdi, rax
    rdi = v7126;

    // 0x140f84b0d: add rax, rdi
    rax = t214;

    // 0x140f84b10: add rax, qword ptr [rbp - 0x40]
    rax = t215;

    // 0x140f84b14: mov r12, r9
    r12 = v6885;

    // 0x140f84b1e: pop rbp
    rbp = v2057;

    // 0x14049a7c1: mov rsp, r12
    rsp = v7160;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5589;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5674;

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
    rsi = v5795;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6087;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6229;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6287;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6455;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6928;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7194;

    // 0x14014ff7b: mov rax, rcx
    rax = v7188;

    // 0x14014ff88: mov r10, rsi
    r10 = v7322;

    // 0x14014ff8b: imul r10, r8
    r10 = t216;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7330;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t217;

    // 0x14014ff96: mov rcx, r10
    rcx = v7330;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t218;

    // 0x14014ff9d: shr rbx, cl
    rbx = t219;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7244;

    // 0x14014ffa3: xor rbx, r10
    rbx = t220;

    // 0x14014ffa6: imul rbx, r8
    rbx = t221;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t222;

    // 0x14014ffad: shl rax, 0x30
    rax = t223;

    // 0x14014ffb1: or rax, r9
    rax = t224;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t225;

    // 0x14014ffc9: neg rcx
    rcx = t226;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t227;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t228;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t229;

    // 0x14014fff8: imul rdx, rbx
    rdx = t230;

    // 0x140150003: sub r9, rdx
    r9 = t231;

    // 0x140150006: mov rdx, rax
    rdx = v7386;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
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
    *(uint8_t*)0x7fff001fee97 = t246;
    *(uint8_t*)0x7fff001fee96 = t247;
    *(uint8_t*)0x7fff001fee95 = t248;
    *(uint8_t*)0x7fff001fee94 = t249;
    *(uint8_t*)0x7fff001fee93 = t250;
    *(uint8_t*)0x7fff001fee92 = t251;
    *(uint8_t*)0x7fff001fee91 = t252;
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
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001fef2f = t267;
    *(uint8_t*)0x7fff001fef2e = t268;
    *(uint8_t*)0x7fff001fef2d = t269;
    *(uint8_t*)0x7fff001fef2c = t270;
    *(uint8_t*)0x7fff001fef2b = t271;
    *(uint8_t*)0x7fff001fef2a = t272;
    *(uint8_t*)0x7fff001fef29 = t273;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t281;
    *(uint8_t*)0x7fff001fef46 = t282;
    *(uint8_t*)0x7fff001fef45 = t283;
    *(uint8_t*)0x7fff001fef44 = t284;
    *(uint8_t*)0x7fff001fef43 = t285;
    *(uint8_t*)0x7fff001fef42 = t286;
    *(uint8_t*)0x7fff001fef41 = t287;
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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef97 = t295;
    *(uint8_t*)0x7fff001fef96 = t296;
    *(uint8_t*)0x7fff001fef95 = t297;
    *(uint8_t*)0x7fff001fef94 = t298;
    *(uint8_t*)0x7fff001fef93 = t299;
    *(uint8_t*)0x7fff001fef92 = t300;
    *(uint8_t*)0x7fff001fef91 = t301;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t302;
    *(uint8_t*)0x7fff001fef9e = t303;
    *(uint8_t*)0x7fff001fef9d = t304;
    *(uint8_t*)0x7fff001fef9c = t305;
    *(uint8_t*)0x7fff001fef9b = t306;
    *(uint8_t*)0x7fff001fef9a = t307;
    *(uint8_t*)0x7fff001fef99 = t308;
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
    *(uint8_t*)0x7fff001fefb7 = t309;
    *(uint8_t*)0x7fff001fefb6 = t310;
    *(uint8_t*)0x7fff001fefb5 = t311;
    *(uint8_t*)0x7fff001fefb4 = t312;
    *(uint8_t*)0x7fff001fefb3 = t313;
    *(uint8_t*)0x7fff001fefb2 = t314;
    *(uint8_t*)0x7fff001fefb1 = t315;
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

    // 0x140434db4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422de273: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422de284: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f83c99: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f83cc1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xec7dc5af73fc3e1c;

    // 0x140f83ce2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x140f83d0a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x222785a4c39fe8ad;

    // 0x140f83d0d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f83d1d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x222785a4c39fe8ae;

    // 0x140f83d2f: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2906;

    // 0x140f83d7a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x140f83d9f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2950;

    // 0x140f83dc9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3077;

    // 0x140f83dfe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x78;
    *(uint8_t*)0x7fff001fed96 = 0xe1;
    *(uint8_t*)0x7fff001fed95 = 0x4;
    *(uint8_t*)0x7fff001fed94 = 0xc6;
    *(uint8_t*)0x7fff001fed93 = 0xd4;
    *(uint8_t*)0x7fff001fed92 = 0xae;
    *(uint8_t*)0x7fff001fed91 = 0x99;
    *(uint64_t*)0x7fff001fed90 = v3140;

    // 0x140f83e0a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t316;
    *(uint8_t*)0x7fff001fed4e = t317;
    *(uint8_t*)0x7fff001fed4d = t318;
    *(uint8_t*)0x7fff001fed4c = t319;
    *(uint8_t*)0x7fff001fed4b = t320;
    *(uint8_t*)0x7fff001fed4a = t321;
    *(uint8_t*)0x7fff001fed49 = t322;
    *(uint64_t*)0x7fff001fed48 = v3153;

    // 0x140f83e16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t323;
    *(uint8_t*)0x7fff001fedfe = t324;
    *(uint8_t*)0x7fff001fedfd = t325;
    *(uint8_t*)0x7fff001fedfc = t326;
    *(uint8_t*)0x7fff001fedfb = t327;
    *(uint8_t*)0x7fff001fedfa = t328;
    *(uint8_t*)0x7fff001fedf9 = t329;
    *(uint64_t*)0x7fff001fedf8 = v3166;

    // 0x140f83e1f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t330;
    *(uint8_t*)0x7fff001fed36 = t331;
    *(uint8_t*)0x7fff001fed35 = t332;
    *(uint8_t*)0x7fff001fed34 = t333;
    *(uint8_t*)0x7fff001fed33 = t334;
    *(uint8_t*)0x7fff001fed32 = t335;
    *(uint8_t*)0x7fff001fed31 = t336;
    *(uint64_t*)0x7fff001fed30 = v3179;

    // 0x140f83e36: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t337;
    *(uint8_t*)0x7fff001fed26 = t338;
    *(uint8_t*)0x7fff001fed25 = t339;
    *(uint8_t*)0x7fff001fed24 = t340;
    *(uint8_t*)0x7fff001fed23 = t341;
    *(uint8_t*)0x7fff001fed22 = t342;
    *(uint8_t*)0x7fff001fed21 = t343;
    *(uint64_t*)0x7fff001fed20 = v3194;

    // 0x140f83e45: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3207;

    // 0x140f83e51: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t344;
    *(uint8_t*)0x7fff001fed46 = t345;
    *(uint8_t*)0x7fff001fed45 = t346;
    *(uint8_t*)0x7fff001fed44 = t347;
    *(uint8_t*)0x7fff001fed43 = t348;
    *(uint8_t*)0x7fff001fed42 = t349;
    *(uint8_t*)0x7fff001fed41 = t350;
    *(uint64_t*)0x7fff001fed40 = v3220;

    // 0x140f83e60: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t351;
    *(uint8_t*)0x7fff001fed1e = t352;
    *(uint8_t*)0x7fff001fed1d = t353;
    *(uint8_t*)0x7fff001fed1c = t354;
    *(uint8_t*)0x7fff001fed1b = t355;
    *(uint8_t*)0x7fff001fed1a = t356;
    *(uint8_t*)0x7fff001fed19 = t357;
    *(uint64_t*)0x7fff001fed18 = v3233;

    // 0x140f83e6f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t358;
    *(uint8_t*)0x7fff001fed16 = t359;
    *(uint8_t*)0x7fff001fed15 = t360;
    *(uint8_t*)0x7fff001fed14 = t361;
    *(uint8_t*)0x7fff001fed13 = t362;
    *(uint8_t*)0x7fff001fed12 = t363;
    *(uint8_t*)0x7fff001fed11 = t364;
    *(uint64_t*)0x7fff001fed10 = v3246;

    // 0x140f83e7e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t365;
    *(uint8_t*)0x7fff001fedae = t366;
    *(uint8_t*)0x7fff001fedad = t367;
    *(uint8_t*)0x7fff001fedac = t368;
    *(uint8_t*)0x7fff001fedab = t369;
    *(uint8_t*)0x7fff001fedaa = t370;
    *(uint8_t*)0x7fff001feda9 = t371;
    *(uint64_t*)0x7fff001feda8 = v3259;

    // 0x140f83e8d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t372;
    *(uint8_t*)0x7fff001fed06 = t373;
    *(uint8_t*)0x7fff001fed05 = t374;
    *(uint8_t*)0x7fff001fed04 = t375;
    *(uint8_t*)0x7fff001fed03 = t376;
    *(uint8_t*)0x7fff001fed02 = t377;
    *(uint8_t*)0x7fff001fed01 = t378;
    *(uint64_t*)0x7fff001fed00 = v3272;

    // 0x140f83e98: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3285;

    // 0x140f83ea9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3318;

    // 0x140f83ec7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x140f83f02: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3424;

    // 0x140f83f8d: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2813;

    // 0x140f83fa1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3617;

    // 0x140f83fa9: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3632;

    // 0x140f83fb3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t379;
    *(uint8_t*)0x7fff001fed0e = t380;
    *(uint8_t*)0x7fff001fed0d = t381;
    *(uint8_t*)0x7fff001fed0c = t382;
    *(uint8_t*)0x7fff001fed0b = t383;
    *(uint8_t*)0x7fff001fed0a = t384;
    *(uint8_t*)0x7fff001fed09 = t385;
    *(uint64_t*)0x7fff001fed08 = v3649;

    // 0x140f83fdc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3700;

    // 0x140f83fed: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t386;
    *(uint8_t*)0x7fff001fed5e = t387;
    *(uint8_t*)0x7fff001fed5d = t388;
    *(uint8_t*)0x7fff001fed5c = t389;
    *(uint8_t*)0x7fff001fed5b = t390;
    *(uint8_t*)0x7fff001fed5a = t391;
    *(uint8_t*)0x7fff001fed59 = t392;
    *(uint64_t*)0x7fff001fed58 = v3494;

    // 0x140f84005: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140f84032: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3809;

    // 0x140f8407c: cmp r12, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x140f84082: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3913;

    // 0x140f84091: and ecx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140f84093: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v3931;

    // 0x140f840af: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4f463370436672ce;

    // 0x140f8416c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4172;

    // 0x140f841c8: cmp r13, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x140f841cf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4292;

    // 0x140f841de: movzx esi, r10b
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x140f84207: and ebx, esi
    *(bytes<0>*)<sym> = t405;

    // 0x140f84209: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t406;
    *(uint8_t*)0x7fff001fedde = t407;
    *(uint8_t*)0x7fff001feddd = t408;
    *(uint8_t*)0x7fff001feddc = t409;
    *(uint8_t*)0x7fff001feddb = t410;
    *(uint8_t*)0x7fff001fedda = t411;
    *(uint8_t*)0x7fff001fedd9 = t412;
    *(uint64_t*)0x7fff001fedd8 = v4356;

    // 0x140f842c5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x55;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0x39;
    *(uint8_t*)0x7fff001fed7c = 0xde;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v4585;

    // 0x140f842e3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xa7;
    *(uint8_t*)0x7fff001fed76 = 0xa0;
    *(uint8_t*)0x7fff001fed75 = 0x39;
    *(uint8_t*)0x7fff001fed74 = 0x34;
    *(uint8_t*)0x7fff001fed73 = 0x7c;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0x88;
    *(uint64_t*)0x7fff001fed70 = v4623;

    // 0x140f84307: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4664;

    // 0x140f8435c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x99;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0x17;
    *(uint8_t*)0x7fff001fed84 = 0xf;
    *(uint8_t*)0x7fff001fed83 = 0xe7;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v4768;

    // 0x140f84396: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4832;

    // 0x140f843a4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x3b;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0x96;
    *(uint8_t*)0x7fff001fed3c = 0x5a;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0x98;
    *(uint8_t*)0x7fff001fed39 = 0x64;
    *(uint64_t*)0x7fff001fed38 = v4863;

    // 0x140f843b4: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v4681;

    // 0x140f84491: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5140;

    // 0x140f844ac: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4307;

    // 0x140f844d4: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5219;

    // 0x140f844ee: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6e9957f101edffaf;

    // 0x140f84533: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x4e;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xa3;
    *(uint8_t*)0x7fff001fedcc = 0x34;
    *(uint8_t*)0x7fff001fedcb = 0xd;
    *(uint8_t*)0x7fff001fedca = 0x60;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = v5335;

    // 0x140f84575: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v5427;

    // 0x140f845f1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5488;

    // 0x140f84689: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5773;

    // 0x140f846ad: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5282;

    // 0x140f846f2: or r15d, eax
    *(bytes<0>*)<sym> = t427;

    // 0x140f846f5: cmp r10, rbx
    *(bytes<0>*)<sym> = t428;

    // 0x140f846f8: adc r14d, eax
    *(bytes<0>*)<sym> = t429;

    // 0x140f846fe: cmp r10, r8
    *(bytes<0>*)<sym> = v5872;

    // 0x140f84701: sbb r14d, r15d
    *(bytes<0>*)<sym> = t430;

    // 0x140f84870: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t431;
    *(uint8_t*)0x7fff001fee46 = t432;
    *(uint8_t*)0x7fff001fee45 = t433;
    *(uint8_t*)0x7fff001fee44 = t434;
    *(uint8_t*)0x7fff001fee43 = t435;
    *(uint8_t*)0x7fff001fee42 = t436;
    *(uint8_t*)0x7fff001fee41 = t437;
    *(uint64_t*)0x7fff001fee40 = v6336;

    // 0x140f84873: mov qword ptr [r10 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v5589;

    // 0x140f84877: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v5674;

    // 0x140f8487b: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
    *(uint64_t*)0x7fff001feec8 = v5795;

    // 0x140f84882: mov qword ptr [r10 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5826;

    // 0x140f84889: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v6087;

    // 0x140f84890: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
    *(uint64_t*)0x7fff001fef30 = v6229;

    // 0x140f84897: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
    *(uint64_t*)0x7fff001fef60 = v6287;

    // 0x140f848b4: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v6455;

    // 0x140f848f0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t480;
    *(uint8_t*)0x7fff001fedee = t481;
    *(uint8_t*)0x7fff001feded = t482;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint8_t*)0x7fff001fedeb = t484;
    *(uint8_t*)0x7fff001fedea = t485;
    *(uint8_t*)0x7fff001fede9 = t486;
    *(uint64_t*)0x7fff001fede8 = v6496;

    // 0x140f84983: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v6624;

    // 0x140f849c4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v6695;

    // 0x140f849da: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6730;

    // 0x140f84a45: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v6877;

    // 0x140f84a61: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v6928;

    // 0x140f84ace: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v7045;

    // 0x14049a7c4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x14049a7c9;

    // 0x14049a7d1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x14049a7d5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t522;
    *(uint8_t*)0x7fff001feff6 = t523;
    *(uint8_t*)0x7fff001feff5 = t524;
    *(uint8_t*)0x7fff001feff4 = t525;
    *(uint8_t*)0x7fff001feff3 = t526;
    *(uint8_t*)0x7fff001feff2 = t527;
    *(uint8_t*)0x7fff001feff1 = t528;
    *(uint64_t*)0x7fff001feff0 = v7200;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t529;
    *(uint8_t*)0x7fff001fefee = t530;
    *(uint8_t*)0x7fff001fefed = t531;
    *(uint8_t*)0x7fff001fefec = t532;
    *(uint8_t*)0x7fff001fefeb = t533;
    *(uint8_t*)0x7fff001fefea = t534;
    *(uint8_t*)0x7fff001fefe9 = t535;
    *(uint64_t*)0x7fff001fefe8 = v7208;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v7240;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7238;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;
```
